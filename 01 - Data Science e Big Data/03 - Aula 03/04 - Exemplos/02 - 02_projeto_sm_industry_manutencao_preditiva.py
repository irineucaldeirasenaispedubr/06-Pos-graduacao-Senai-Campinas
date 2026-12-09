import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import classification_report, confusion_matrix, silhouette_score

print("=" * 70)
print("S&M INDUSTRY TECH - PROJETO INTEGRADOR DE MANUTENÇÃO PREDITIVA")
print("=" * 70)

# Localização do arquivo
DATA_PATH = "../01 - Arquivos/manutencao_preditiva_alunos.csv"
if not os.path.exists(DATA_PATH):
    DATA_PATH = "01 - Arquivos/manutencao_preditiva_alunos.csv"

# --- ETAPA 1: ANÁLISE EXPLORATÓRIA ---
print("\n[ETAPA 1] COMPREENSÃO E EXPLORAÇÃO DOS DADOS")
print("-" * 50)
df = pd.read_csv(DATA_PATH)
print(f"Registros: {df.shape[0]} | Colunas: {df.shape[1]}")

total_falhas = df['falha'].sum()
pct_falhas = df['falha'].mean() * 100
print(f"Ocorrências de Falha: {total_falhas} ({pct_falhas:.2f}%)")


# --- ETAPA 2: PREPARAÇÃO DE DADOS ---
print("\n[ETAPA 2] PREPARAÇÃO E MINERAÇÃO DE DADOS")
print("-" * 50)
df = df.drop_duplicates()

features_num = ['temperatura_c', 'vibracao_mm_s', 'pressao_bar', 'corrente_a', 'horas_operacao']
for col in features_num:
    df[col] = df[col].fillna(df[col].median())


# --- ETAPA 3: MACHINE LEARNING SUPERVISIONADO ---
print("\n[ETAPA 3] MACHINE LEARNING SUPERVISIONADO (SCIKIT-LEARN)")
print("-" * 50)
X = df[features_num]
y = df['falha']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc = scaler.transform(X_test)

rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
print("Random Forest - Relatório de Classificação:")
print(classification_report(y_test, y_pred_rf))


# --- ETAPA 4: MACHINE LEARNING NÃO SUPERVISIONADO (K-MEANS) ---
print("\n[ETAPA 4] MACHINE LEARNING NÃO SUPERVISIONADO (K-MEANS)")
print("-" * 50)
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df['cluster'] = kmeans.fit_predict(X_scaled)

score = silhouette_score(X_scaled, df['cluster'])
print(f"Coeficiente de Silhueta (K=3): {score:.4f}\n")

print("--- PERFIL OPERACIONAL MÉDIO POR CLUSTER ---")
profile = df.groupby('cluster')[features_num + ['falha']].mean()
print(profile.round(2))

print("\n--- DISTRIBUIÇÃO DE FALHAS POR CLUSTER ---")
cluster_summary = df.groupby('cluster')['falha'].agg(['count', 'sum', 'mean'])
cluster_summary['pct_falha'] = cluster_summary['mean'] * 100
cluster_summary.columns = ['Total Registros', 'Qtd Falhas', 'Taxa Média', '% Falha']
print(cluster_summary.round(2))

# --- ETAPA 5: BIG DATA & PROCESSAMENTO DISTRIBUÍDO COM PYSPARK ---
print("\n\n[ETAPA 5] PROCESSAMENTO DISTRIBUÍDO E ML EM BIG DATA (PYSPARK)")
print("-" * 50)

from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.classification import RandomForestClassifier as SparkRF
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

# 1. Inicializar SparkSession
spark = SparkSession.builder \
    .appName("SM_Industry_Manutencao_Preditiva") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# 2. Carregar Dataset no Spark DataFrame e remover linhas/duplicados com valores ausentes
spark_df = spark.read.csv(DATA_PATH, header=True, inferSchema=True)
spark_df = spark_df.dropDuplicates().dropna(subset=features_num + ['falha'])
print(f"PySpark DataFrame Limpo Carregado: {spark_df.count()} linhas")

# 3. Agregação Distribuída de Exemplo (Spark SQL)
print("\nMédia das Variáveis por Status de Falha (PySpark Aggregation):")
spark_df.groupBy("falha").mean(*features_num).show()

# 4. Preparar Vetor de Features para PySpark MLlib (com handleInvalid="skip")
assembler = VectorAssembler(inputCols=features_num, outputCol="features", handleInvalid="skip")
spark_data = assembler.transform(spark_df).select("features", "falha")

# 5. Divisão Treino/Teste Distribuída
train_data, test_data = spark_data.randomSplit([0.8, 0.2], seed=42)

# 6. Treinar Modelo RandomForest Distribuído
spark_rf = SparkRF(labelCol="falha", featuresCol="features", numTrees=100, seed=42)
spark_model = spark_rf.fit(train_data)

# 7. Predições e Avaliação
predictions = spark_model.transform(test_data)

evaluator_acc = MulticlassClassificationEvaluator(labelCol="falha", predictionCol="prediction", metricName="accuracy")
evaluator_f1 = MulticlassClassificationEvaluator(labelCol="falha", predictionCol="prediction", metricName="f1")

acc = evaluator_acc.evaluate(predictions)
f1 = evaluator_f1.evaluate(predictions)

print(f"Acurácia do Modelo PySpark RF: {acc:.4f}")
print(f"F1-Score do Modelo PySpark RF: {f1:.4f}")

spark.stop()

print("\n" + "=" * 70)
print("Execução de todas as Etapas (1 a 5) concluída com sucesso!")
print("=" * 70)
