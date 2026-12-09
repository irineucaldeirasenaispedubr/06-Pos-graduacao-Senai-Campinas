import pandas as pd

# 1. Criação do DataFrame
dados = {
    'maquina': ['Máquina A', 'Máquina B', 'Máquina C', 'Máquina D', 'Máquina E'],
    'producao': [1250, 1380, 1190, 1450, 1320],
    'energia_kwh': [420, 465, 390, 510, 405]
}

df = pd.DataFrame(dados)

print("--- DATAFRAME ORIGINAL ---")
print(df)
print("\n" + "="*50 + "\n")

# a) Qual máquina produziu mais?
idx_max_prod = df['producao'].idxmax()
maq_max_prod = df.loc[idx_max_prod, 'maquina']
val_max_prod = df.loc[idx_max_prod, 'producao']
print(f"a) Máquina que mais produziu: {maq_max_prod} ({val_max_prod} peças)")

# b) Qual máquina consome menos energia?
idx_min_energ = df['energia_kwh'].idxmin()
maq_min_energ = df.loc[idx_min_energ, 'maquina']
val_min_energ = df.loc[idx_min_energ, 'energia_kwh']
print(f"b) Máquina que menos consumiu energia: {maq_min_energ} ({val_min_energ} kWh)")

# c) Produção média
media_prod = df['producao'].mean()
print(f"c) Produção média: {media_prod:.2f} peças")

# d) Consumo médio de energia
media_energ = df['energia_kwh'].mean()
print(f"d) Consumo médio de energia: {media_energ:.2f} kWh")

# e) Ordenar da maior para a menor produção
df_ordenado = df.sort_values(by='producao', ascending=False)
print("\ne) Máquinas ordenadas por produção (Decrescente):")
print(df_ordenado[['maquina', 'producao']])

# f) Criar coluna 'eficiencia' (produção / energia)
df['eficiencia'] = df['producao'] / df['energia_kwh']
print("\nf) DataFrame com a coluna 'eficiencia':")
print(df)

# g) Qual máquina apresentou a melhor eficiência?
idx_max_efic = df['eficiencia'].idxmax()
maq_max_efic = df.loc[idx_max_efic, 'maquina']
val_max_efic = df.loc[idx_max_efic, 'eficiencia']
print(f"\ng) Máquina com melhor eficiência: {maq_max_efic} ({val_max_efic:.3f} peças/kWh)")
