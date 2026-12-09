import pandas as pd
import plotext as plt

dados = {
    "maquina": ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10"],
    "consumo": [120, 150, 100, 200, 250, 300, 350, 400, 450, 500]
}

df = pd.DataFrame(dados)

# Utiliza scatter com marcador em bloco para desenhar os pontos/barras no terminal
plt.scatter(df["maquina"].tolist(), df["consumo"].tolist(), marker="█")

plt.title("Consumo energético por máquina")
plt.ylabel("Consumo (kWh)")
plt.show()
