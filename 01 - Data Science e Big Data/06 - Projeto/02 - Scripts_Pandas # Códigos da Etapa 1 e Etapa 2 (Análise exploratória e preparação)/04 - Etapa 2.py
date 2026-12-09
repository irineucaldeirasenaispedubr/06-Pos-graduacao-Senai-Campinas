# '04 - Etapa 2.py'

import pandas as pd
import numpy as np

print("=" * 60)
print(" ETAPA 2: PREPARAÇÃO E MINERAÇÃO DE DADOS ")
print("=" * 60)
input("Pressione [Enter] para carregar o dataset original...")

# 1. Carregamento dos dados
caminho_ficheiro = '../01 - Dados # Datasets originais e ampliados (ex: CSV de manutenção, base PySpark)/01 - manutencao_preditiva_alunos.csv'
df = pd.read_csv(caminho_ficheiro)

print(f"\n[Info] Dataset carregado com sucesso. Linhas: {df.shape[0]}, Colunas: {df.shape[1]}")
input("Pressione [Enter] para verificar valores ausentes e registos duplicados...")

# 2. Verificação de valores ausentes e duplicados
nulos = df.isnull().sum()
duplicados = df.duplicated().sum()

print("\n--- Valores Ausentes por Atributo ---")
print(nulos[nulos > 0] if nulos.sum() > 0 else "Nenhum valor ausente encontrado.")
print(f"\nRegistos duplicados encontrados: {duplicados}")
input("Pressione [Enter] para aplicar o tratamento de nulos e outliers...")

# 3. Tratamento de valores ausentes (preenchimento com a mediana)
colunas_numericas = ['temperatura_c', 'vibracao_mm_s', 'pressao_bar', 'corrente_a', 'horas_operacao']
for col in colunas_numericas:
    if df[col].isnull().sum() > 0:
        mediana = df[col].median()
        df[col].fillna(mediana, inplace=True)
        print(f"-> Valores ausentes em '{col}' preenchidos com a mediana: {mediana:.2f}")

# Tratamento do outlier evidente na temperatura (valores > 100°C)
outliers_temp = df[df['temperatura_c'] > 100].shape[0]
if outliers_temp > 0:
    print(f"\n[Aviso] Identificados {outliers_temp} registos de temperatura > 100°C (outliers). Ajustando para a mediana operacional...")
    mediana_temp = df['temperatura_c'].median()
    df.loc[df['temperatura_c'] > 100, 'temperatura_c'] = mediana_temp

input("Pressione [Enter] para calcular a matriz de correlação com a falha...")

# 4. Matriz de correlação com a variável alvo
print("\n--- Correlação das Variáveis Operacionais com a Falha ---")
correlacoes = df[colunas_numericas + ['falha']].corr()['falha'].sort_values(ascending=False)
print(correlacoes)

input("Pressione [Enter] para exportar o dataset limpo e tratado...")

# 5. Exportação do dataset tratado para a pasta de dados
caminho_saida = '../01 - Dados # Datasets originais e ampliados (ex: CSV de manutenção, base PySpark)/02 - manutencao_preditiva_tratada.csv'
df.to_csv(caminho_saida, index=False)
print(f"\n[Sucesso] Dataset tratado exportado para:\n{caminho_saida}")
print("\n" + "=" * 60)
print(" FIM DA ETAPA 2 - Preparação e Mineração concluídas com sucesso! ")
print("=" * 60)
