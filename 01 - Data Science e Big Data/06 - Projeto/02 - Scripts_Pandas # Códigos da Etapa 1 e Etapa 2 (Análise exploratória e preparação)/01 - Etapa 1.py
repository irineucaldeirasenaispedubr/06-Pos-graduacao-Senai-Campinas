# '01 - Etapa 1.py'

import pandas as pd

# 1. Carregamento dos dados com o caminho exato da pasta
caminho_ficheiro = '../01 - Dados # Datasets originais e ampliados (ex: CSV de manutenção, base PySpark)/01 - manutencao_preditiva_alunos.csv'
df = pd.read_csv(caminho_ficheiro)

print("=" * 60)
print(" ETAPA 1: ANÁLISE EXPLORATÓRIA COM PANDAS ")
print("=" * 60)
input("Pressione [Enter] para iniciar a análise das dimensões do dataset...")

# 1. Quantos registos e atributos existem no dataset?[cite: 3]
total_registros, total_atributos = df.shape
print(f"\n1. Total de registos (linhas): {total_registros}")
print(f"   Total de atributos (colunas): {total_atributos}\n")
input("Pressione [Enter] para ver os tipos de variáveis...")

# 2. Quais são as variáveis disponíveis e quais são os respetivos tipos?[cite: 3]
print("\n2. Variáveis disponíveis e tipos de dados:")
print(df.dtypes)
print("\n")
input("Pressione [Enter] para ver as estatísticas descritivas das variáveis operacionais...")

# 3. Qual é a distribuição das principais variáveis operacionais?[cite: 3]
print("\n3. Estatísticas descritivas das principais variáveis operacionais:")
colunas_operacionais = ['temperatura_c', 'vibracao_mm_s', 'pressao_bar', 'corrente_a', 'horas_operacao']
print(df[colunas_operacionais].describe())
print("\n")
input("Pressione [Enter] para analisar a ocorrência e percentual de falhas...")

# 4. Quantos registos apresentam ocorrência de falhas? Qual é o percentual em relação ao total?[cite: 3]
total_falhas = df['falha'].sum()
percentual_falhas = df['falha'].mean() * 100
print(f"\n4. Registos com ocorrência de falhas: {int(total_falhas)}")
print(f"   Percentual em relação ao total: {percentual_falhas:.2f}%\n")
input("Pressione [Enter] para ver a taxa de falhas por equipamento...")

# 5. Qual equipamento apresenta a maior taxa de falhas?[cite: 3]
taxa_falhas_maquina = df.groupby('maquina_id')['falha'].agg(['count', 'sum', 'mean']).reset_index()
taxa_falhas_maquina.columns = ['maquina_id', 'total_registos', 'total_falhas', 'taxa_falha']
taxa_falhas_maquina['taxa_falha_pct'] = taxa_falhas_maquina['taxa_falha'] * 100
taxa_falhas_maquina = taxa_falhas_maquina.sort_values(by='taxa_falha_pct', ascending=False)

print("\n5. Taxa de falhas por equipamento:")
print(taxa_falhas_maquina.to_string(index=False))
print("\n" + "=" * 60)
print(" FIM DA ETAPA 1 - Análise Exploratória concluída com sucesso! ")
print("=" * 60)
