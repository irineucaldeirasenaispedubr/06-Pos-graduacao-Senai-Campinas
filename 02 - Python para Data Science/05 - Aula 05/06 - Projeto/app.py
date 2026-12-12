import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

st.set_page_config(
    page_title="S&M Industry Analytics",
    page_icon="🏭",
    layout="wide",
)

st.title("S&M Industry Analytics")
st.subheader("Monitoramento inteligente de máquinas industriais")

arquivo_upload = st.file_uploader(
    "Carregue a base de dados CSV (ou use maquinas_industriais_100.csv da pasta)",
    type=["csv"],
)

if arquivo_upload is not None:
    df = pd.read_csv(arquivo_upload, encoding="utf-8")
else:
    df = pd.read_csv("maquinas_industriais_100.csv", encoding="utf-8")

st.divider()
st.header("Indicadores de Desempenho (KPIs)")

total_maquinas = len(df)
status_limpo = df["status"].astype(str).str.strip().str.lower()
qtd_defeituosas = int((status_limpo == "defeituosa").sum())
pct_defeituosas = (qtd_defeituosas / total_maquinas * 100) if total_maquinas > 0 else 0.0

temp_media = df["temperatura_c"].mean()
corrente_media = df["corrente_a"].mean()
vibracao_media = df["vibracao_mm_s"].mean()

col1, col2, col3 = st.columns(3)
col1.metric("Quantidade total de máquinas", f"{total_maquinas}")
col2.metric("Máquinas defeituosas", f"{qtd_defeituosas}")
col3.metric("Percentual de defeituosas", f"{pct_defeituosas:.1f}%")

col4, col5, col6 = st.columns(3)
col4.metric("Temperatura média (°C)", f"{temp_media:.2f}")
col5.metric("Corrente elétrica média (A)", f"{corrente_media:.2f}")
col6.metric("Vibração média (mm/s)", f"{vibracao_media:.2f}")

st.divider()
st.header("Registros da Base de Dados")
st.dataframe(df, use_container_width=True)

st.divider()
st.header("Análise Exploratória (Plotly)")

df_status_counts = df["status"].value_counts().reset_index()
df_status_counts.columns = ["status", "quantidade"]
fig_pizza_status = px.pie(
    df_status_counts,
    names="status",
    values="quantidade",
    title="Distribuição das máquinas por status",
)

df_producao_turno = df.groupby("turno", as_index=False)["producao_unidades"].sum()
fig_barras_turno = px.bar(
    df_producao_turno,
    x="turno",
    y="producao_unidades",
    title="Produção total por turno",
    labels={"producao_unidades": "Produção total (unidades)", "turno": "Turno"},
)

df_turno_status = df.groupby(["turno", "status"], as_index=False).size()
df_turno_status.rename(columns={"size": "quantidade"}, inplace=True)
fig_barras_turno_status = px.bar(
    df_turno_status,
    x="turno",
    y="quantidade",
    color="status",
    barmode="group",
    title="Quantidade de máquinas por turno e status",
    labels={"quantidade": "Quantidade de máquinas", "turno": "Turno"},
)

fig_disp_status = px.scatter(
    df,
    x="vibracao_mm_s",
    y="temperatura_c",
    color="status",
    hover_data=["maquina", "turno", "corrente_a", "producao_unidades"],
    title="Relação entre vibração e temperatura por status",
    labels={
        "vibracao_mm_s": "Vibração (mm/s)",
        "temperatura_c": "Temperatura (°C)",
    },
)

g1, g2 = st.columns(2)
with g1:
    st.plotly_chart(fig_pizza_status, use_container_width=True)
with g2:
    st.plotly_chart(fig_barras_turno, use_container_width=True)

g3, g4 = st.columns(2)
with g3:
    st.plotly_chart(fig_barras_turno_status, use_container_width=True)
with g4:
    st.plotly_chart(fig_disp_status, use_container_width=True)

st.divider()
st.header("Agrupamento com K-Means")

k_clusters = st.slider(
    "Selecione a quantidade de clusters (K)",
    min_value=2,
    max_value=6,
    value=3,
    step=1,
)

features_kmeans = [
    "producao_unidades",
    "vibracao_mm_s",
    "corrente_a",
    "temperatura_c",
]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[features_kmeans])

modelo_kmeans = KMeans(n_clusters=k_clusters, random_state=42, n_init=10)
df_resultado = df.copy()
df_resultado["cluster"] = modelo_kmeans.fit_predict(X_scaled).astype(str)

st.subheader("Características operacionais médias por cluster")
medias_cluster = (
    df_resultado.groupby("cluster", as_index=False)[features_kmeans]
    .mean()
    .sort_values("cluster")
)
st.dataframe(medias_cluster.round(2), use_container_width=True)

fig_disp_cluster = px.scatter(
    df_resultado,
    x="vibracao_mm_s",
    y="temperatura_c",
    color="cluster",
    hover_data=["maquina", "turno", "status", "corrente_a", "producao_unidades"],
    title=f"Relação entre vibração e temperatura por cluster (K = {k_clusters})",
    labels={
        "vibracao_mm_s": "Vibração (mm/s)",
        "temperatura_c": "Temperatura (°C)",
        "cluster": "Cluster",
    },
)

df_cluster_status = (
    df_resultado.groupby(["cluster", "status"], as_index=False)
    .size()
    .rename(columns={"size": "quantidade"})
    .sort_values("cluster")
)
fig_barras_cluster_status = px.bar(
    df_cluster_status,
    x="cluster",
    y="quantidade",
    color="status",
    barmode="group",
    title=f"Quantidade de máquinas defeituosas e não defeituosas por cluster (K = {k_clusters})",
    labels={"quantidade": "Quantidade de máquinas", "cluster": "Cluster"},
)

c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(fig_disp_cluster, use_container_width=True)
with c2:
    st.plotly_chart(fig_barras_cluster_status, use_container_width=True)