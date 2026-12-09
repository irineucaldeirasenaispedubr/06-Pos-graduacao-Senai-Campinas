import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

print("="*60)
print("REVISÃO AULA 03: PIPELINE DE PRE-PROCESSAMENTO E ML")
print("="*60)

# 1. Dados Sintéticos Simulado de Sensores Industriais
dados = {
    "temperatura": [45.0, np.nan, 88.5, 42.0, 91.1, 78.0, 50.0, 85.0],
    "pressao": [2.1, 3.0, 4.5, 2.0, 4.8, 3.9, np.nan, 4.2],
    "turno": ["Manhã", "Tarde", "Noite", "Manhã", "Noite", "Tarde", "Manhã", "Noite"],
    "falha": [0, 0, 1, 0, 1, 1, 0, 1]
}

df = pd.DataFrame(dados)

X = df.drop(columns=["falha"])
y = df["falha"]

# 2. Definição das colunas numéricas e categóricas
cols_num = ["temperatura", "pressao"]
cols_cat = ["turno"]

# 3. Pipelines de pré-processamento
pipe_num = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

pipe_cat = Pipeline([
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", pipe_num, cols_num),
    ("cat", pipe_cat, cols_cat)
])

# 4. Pipeline completo com o Modelo (Random Forest)
modelo_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(random_state=42))
])

# 5. Treino do Modelo
modelo_pipeline.fit(X, y)
previsoes = modelo_pipeline.predict(X)

print("\nRelatório de Classificação nos Dados de Treino:")
print(classification_report(y, previsoes))
print("="*60)
