# '07 - Etapa 3.py'

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

print("=" * 60)
print(" ETAPA 3: MODELOS DE MACHINE LEARNING SUPERVISIONADO ")
print("=" * 60)
input("Pressione [Enter] para carregar o dataset tratado...")

# 1. Carregamento do dataset tratado
caminho_ficheiro = '../01 - Dados # Datasets originais e ampliados (ex: CSV de manutenção, base PySpark)/02 - manutencao_preditiva_tratada.csv'
df = pd.read_csv(caminho_ficheiro)

print(f"\n[Info] Dataset tratado carregado com sucesso. Dimensões: {df.shape}")
input("Pressione [Enter] para definir as variáveis preditoras (features) e a variável alvo (target)...")

# 2. Definição de Features (X) e Target (y)
features = ['temperatura_c', 'vibracao_mm_s', 'pressao_bar', 'corrente_a', 'horas_operacao']
X = df[features]
y = df['falha']

print(f"-> Variáveis preditoras selecionadas: {features}")
print(f"-> Variável alvo: 'falha'")
input("Pressione [Enter] para dividir os dados em conjuntos de treino e teste (80/20)...")

# 3. Divisão em Treino e Teste (com estratificação para manter a proporção de falhas)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"-> Registos para Treino: {X_train.shape[0]}")
print(f"-> Registos para Teste: {X_test.shape[0]}")
input("Pressione e segure/pressione [Enter] para treinar o modelo Random Forest...")

# 4. Treinamento do Modelo
modelo = RandomForestClassifier(random_state=42)
modelo.fit(X_train, y_train)
print("\n[Sucesso] Modelo Random Forest treinado com sucesso!")
input("Pressione [Enter] para avaliar a performance do modelo no conjunto de teste...")

# 5. Avaliação do Modelo
y_pred = modelo.predict(X_test)
acuracia = accuracy_score(y_test, y_pred)

print(f"\n--- Métricas de Avaliação ---")
print(f"Acurácia Global: {acuracia * 100:.2f}%\n")

print("Matriz de Confusão:")
print(confusion_matrix(y_test, y_pred))
print("\nRelatório de Classificação:")
print(classification_report(y_test, y_pred))

print("\n" + "=" * 60)
print(" FIM DA ETAPA 3 - Machine Learning Supervisionado concluído com sucesso! ")
print("=" * 60)
