# '10 - Etapa 4.py'

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

print("=" * 60)
print(" ETAPA 4: MACHINE LEARNING NÃO SUPERVISIONADO (K-MEANS) ")
print("=" * 60)
input("Pressione [Enter] para carregar o dataset tratado...")

# 1. Carregamento do dataset tratado
caminho_ficheiro = '../01 - Dados # Datasets originais e ampliados (ex: CSV de manutenção, base PySpark)/02 - manutencao_preditiva_tratada.csv'
df = pd.read_csv(caminho_ficheiro)

# Seleção das features operacionais
features = ['temperatura_c', 'vibracao_mm_s', 'pressao_bar', 'corrente_a', 'horas_operacao']

# Blindagem de segurança: preenche eventuais NaNs remanescentes com a mediana
df[features] = df[features].fillna(df[features].median())

print(f"\n[Info] Dataset tratado carregado e limpo. Dimensões: {df.shape}")
input("Pressione [Enter] para normalizar as variáveis operacionais para o K-Means...")

# 2. Normalização das Features (essencial para o cálculo de distâncias no K-Means)
X = df[features]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("-> Variáveis operacionais normalizadas com StandardScaler.")
input("Pressione [Enter] para calcular a inércia (Método do Cotovelo) para diferentes valores de K...")

# 3. Método do Cotovelo (Elbow Method) para avaliar a quantidade ideal de clusters
print("\n--- Método do Cotovelo (Inércia por K) ---")
for k in range(1, 9):
    kmeans_temp = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans_temp.fit(X_scaled)
    print(f"K = {k} | Inércia: {kmeans_temp.inertia_:.2f}")

input("\nPressione [Enter] para aplicar o K-Means com K=3 (agrupamento de perfis operacionais)...")

# 4. Aplicação do K-Means com K=3
k_escolhido = 3
kmeans = KMeans(n_clusters=k_escolhido, random_state=42, n_init=10)
df['cluster'] = kmeans.fit_predict(X_scaled)

print(f"\n[Sucesso] K-Means aplicado com K = {k_escolhido}!")
input("Pressione [Enter] para analisar as características operacionais e a taxa de falhas de cada cluster...")

# 5. Análise dos perfis de cada cluster e incidência de falhas
analise_clusters = df.groupby('cluster')[features + ['falha']].mean().reset_index()
analise_clusters['total_registos'] = df['cluster'].value_counts().sort_index().values
analise_clusters['taxa_falha_pct'] = analise_clusters['falha'] * 100

print("\n--- Características Médias e Taxa de Falhas por Cluster ---")
print(analise_clusters.to_string(index=False))

print("\n" + "=" * 60)
print(" FIM DA ETAPA 4 - K-Means e Agrupamentos Concluídos com Sucesso! ")
print("=" * 60)
