#!/usr/bin/env python
# coding: utf-8

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# ==========================================
# 1. CRIAÇÃO DO CONJUNTO DE DADOS
# ==========================================
dados = {
    "maquina": ["M01", "M02", "M03",
                "M04", "M05", "M06",
                "M07", "M08", "M09"],

    "producao": [100, 120, 110, 500, 520, 490,
                 900, 920, 880],

    "energia": [50, 55, 52, 200, 210, 195,
                400, 410, 390]
}

df = pd.DataFrame(dados)

print("Dados das máquinas:")
print(df)

# ==========================================
# 2. PADRONIZAÇÃO DOS DADOS
# ==========================================
scaler = StandardScaler()
X = scaler.fit_transform(df[["producao", "energia"]])

print("\nDados padronizados:")
print(X)

# ==========================================
# 3. CRIAÇÃO DO MODELO K-MEANS
# ==========================================
modelo = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["grupo"] = modelo.fit_predict(X)

# ==========================================
# 4. CÁLCULO DA EFICIÊNCIA ENERGÉTICA
# ==========================================
df["eficiencia"] = df["producao"] / df["energia"]

print("\nResultado dos agrupamentos:")
print(df.sort_values("grupo"))

# ==========================================
# 5. GRÁFICO DE DISPERSÃO NO TERMINAL (ASCII)
# ==========================================
print("\n" + "="*50)
print("AGRUPAMENTO DE MÁQUINAS (Gráfico no Terminal)")
print("="*50)

prod_min, prod_max = df["producao"].min(), df["producao"].max()
eng_min, eng_max = df["energia"].min(), df["energia"].max()

linhas = 10
colunas = 30

grid = [[" " for _ in range(colunas)] for _ in range(linhas)]

for i, row in df.iterrows():
    p = row["producao"]
    e = row["energia"]
    g = row["grupo"]
    
    c_idx = int((p - prod_min) / (prod_max - prod_min) * (colunas - 1)) if prod_max > prod_min else 0
    r_idx = linhas - 1 - int((e - eng_min) / (eng_max - eng_min) * (linhas - 1)) if eng_max > eng_min else 0
    
    grid[r_idx][c_idx] = str(g)

print("Legenda: Números indicam o Grupo (0, 1, 2)")
for r in range(linhas):
    val_e = eng_max - r * (eng_max - eng_min) / (linhas - 1)
    linha_str = "".join(grid[r])
    print(f"{val_e:5.1f} | {linha_str}")

print("      +" + "-" * colunas)
print(f"      {prod_min} {' ' * (colunas - 10)} {prod_max}")
print("                     Produção")


# ==========================================
# 6. MÉTODO DO COTOVELO (ELBOW METHOD)
# ==========================================
inercias = []
for k in range(1, 9):
    modelo_k = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    modelo_k.fit(X)
    inercias.append(modelo_k.inertia_)

print("\n" + "="*50)
print("MÉTODO DO COTOVELO (Gráfico de Linha no Terminal)")
print("="*50)

wcss_min, wcss_max = min(inercias), max(inercias)
h_linhas = 10

print("Inércia (WCSS)")
for r in range(h_linhas):
    nivel = wcss_max - r * (wcss_max - wcss_min) / (h_linhas - 1) if wcss_max > wcss_min else wcss_max
    linha_pts = []
    for k_val, wcss in enumerate(inercias, 1):
        pos_r = h_linhas - 1 - int((wcss - wcss_min) / (wcss_max - wcss_min) * (h_linhas - 1)) if wcss_max > wcss_min else 0
        if pos_r == r:
            linha_pts.append("●")
        else:
            linha_pts.append(".")
    print(f"{nivel:5.1f} | " + "   ".join(linha_pts))

print("      +" + "---" * len(inercias) + "-")
print("        " + "   ".join([str(k) for k in range(1, 9)]))
print("           Número de clusters (K)")

print("\nAnálise: O ponto de inflexão nítido (cotovelo) ocorre em K = 3.")
