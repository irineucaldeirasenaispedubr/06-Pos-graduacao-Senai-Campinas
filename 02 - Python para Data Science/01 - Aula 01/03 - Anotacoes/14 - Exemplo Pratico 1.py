# '14 - Exemplo Pratico 1.py'

'''

Criar a pasta: '15 - Aula01-ExemploPython'

Enunciado:

Criar o ambiente venv (python -m venv venv), o arquivo '16 - Exemplo01.py', ativar o venv (source <venv>/bin/activat) e instalar pandas e matplotlib (python -m pip install -r ~/06\ -\ Pos-graduacao\ Senai\ Campinas/requirements.txt).

'''

# Código:

import pandas as pd
import matplotlib.pyplot as plt

dados = {
    "maquina": ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10"],
    "consumo": [120, 150, 100, 200, 250, 300, 350, 400, 450, 500]
}

df = pd.DataFrame(dados)

df.plot(
    x="maquina",
    y="consumo",
    kind="bar",
    legend=False
)

plt.title("Consumo energético por máquina")
plt.ylabel("Consumo (kWh)")
plt.show()


