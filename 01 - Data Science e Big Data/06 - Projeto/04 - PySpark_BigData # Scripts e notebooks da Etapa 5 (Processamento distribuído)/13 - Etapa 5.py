# '13 - Etapa 5.py'

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, max, min, when

print("=" * 60)
print(" ETAPA 5: BIG DATA E TOMADA DE DECISÃO COM PYSPARK ")
print("=" * 60)
input("Pressione [Enter] para inicializar a Sessão do Spark...")

# 1. Inicialização da Sessão Spark
spark = SparkSession.builder \
    .appName("Projeto_Manutencao_Preditiva_Spark") \
    .getOrCreate()

print("\n[Info] Sessão Spark inicializada com sucesso.")
input("Pressione [Enter] para importar e carregar o dataset tratado via Spark...")

# 2. Carregamento do dataset tratado em DataFrame do Spark
caminho_ficheiro = '../01 - Dados # Datasets originais e ampliados (ex: CSV de manutenção, base PySpark)/02 - manutencao_preditiva_tratada.csv'
df_spark = spark.read.csv(caminho_ficheiro, header=True, inferSchema=True)

print(f"\n[Info] DataFrame Spark carregado. Total de registos: {df_spark.count()}")
print("Esquema do DataFrame (Spark Schema):")
df_spark.printSchema()

input("Pressione [Enter] para realizar agregações e análises por máquina utilizando PySpark...")

# 3. Agregações e Análises por Máquina (Ex: Média de temperatura e contagem de falhas por máquina)
print("\n--- Estatísticas Operacionais Agrupadas por Máquina (Spark) ---")
resumo_maquinas = df_spark.groupBy("maquina_id").agg(
    avg("temperatura_c").alias("temp_media"),
    avg("vibracao_mm_s").alias("vibracao_media"),
    avg("falha").alias("taxa_falha")
).orderBy(col("taxa_falha").desc())

resumo_maquinas.show()

input("Pressione [Enter] para filtrar registos críticos de alto risco térmico e vibratório...")

# 4. Operações de Filtragem de Alta Criticidade
df_critico = df_spark.filter((col("temperatura_c") > 70) & (col("vibracao_mm_s") > 3.0))
print(f"\n[Alerta] Registos operacionais em condição crítica (Temp > 70°C e Vibração > 3.0): {df_critico.count()}")

input("Pressione [Enter] para consolidar as recomendações técnicas finais...")

# 5. Fecho da Sessão Spark
spark.stop()

print("\n" + "=" * 60)
print(" FIM DA ETAPA 5 E DO PROJETO - Big Data & Decisões Concluídas! ")
print("=" * 60)
