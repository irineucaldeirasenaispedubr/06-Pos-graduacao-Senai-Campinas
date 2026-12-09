'''

'20 - Industria utiliza sensores para monitorar de hora em hora a temperatura de uma maquina durante seu funcionamento.py'

Uma indústria utiliza sensores para monitorar a temperatura de uma máquina durante seu funcionamento. Os registros são coletados em intervalos de uma hora.

Desenvolva um programa em Python que organize os dados em um DataFrame e apresente um gráfico de linhas.

Dados:


dados = {
    "tempo": ["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00"],
    "temperatura": [25, 28, 32, 35, 38, 42, 45, 41, 37, 33]
}


Perguntas:

a) Em qual horário foi registrada a maior temperatura?

b) Qual foi a menor temperatura registrada?

c) Em qual intervalo ocorreu a maior elevação de temperatura?

d) Como calcular a temperatura média utilizando df["temperatura"].mean()?

'''

import pandas as pd

# Dados fornecidos
dados = {
    "tempo": ["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00"],
    "temperatura": [25, 28, 32, 35, 38, 42, 45, 41, 37, 33]
}

# Organizando em um DataFrame
df = pd.DataFrame(dados)

print("=" * 50)
print("       MONITORAMENTO DE TEMPERATURA DA MÁQUINA")
print("=" * 50)
print(df)
print("-" * 50)

# a) Maior temperatura e horário
max_temp = df["temperatura"].max()
hora_max = df.loc[df["temperatura"] == max_temp, "tempo"].values[0]
print(f"a) Maior temperatura: {max_temp}°C às {hora_max}")

# b) Menor temperatura e horário
min_temp = df["temperatura"].min()
hora_min = df.loc[df["temperatura"] == min_temp, "tempo"].values[0]
print(f"b) Menor temperatura: {min_temp}°C às {hora_min}")

# c) Maior elevação de temperatura
df["diferenca"] = df["temperatura"].diff()
max_elevacao = df["diferenca"].max()
indices_elevacao = df[df["diferenca"] == max_elevacao].index
print(f"c) Maior elevação: +{int(max_elevacao)}°C nos intervalos:")
for idx in indices_elevacao:
    t_fim = df.loc[idx, "tempo"]
    t_inicio = df.loc[idx - 1, "tempo"]
    print(f"   -> De {t_inicio} para {t_fim}")

# d) Temperatura média usando mean()
media = df["temperatura"].mean()
print(f"d) Temperatura média (df[\"temperatura\"].mean()): {media:.1f}°C")

print("=" * 50)
print("           GRÁFICO DE LINHAS (TERMINAL)")
print("=" * 50)

# Gráfico de linhas em modo texto proporcional
min_t = df["temperatura"].min()
max_t = df["temperatura"].max()
escala = 20  # Largura máxima do gráfico no terminal

for _, row in df.iterrows():
    # Calcula a posição do ponto no gráfico
    pos = int(((row["temperatura"] - min_t) / (max_t - min_t)) * escala) if max_t != min_t else 0
    linha = " " * pos + "•"
    print(f"{row['tempo']} | {row['temperatura']:2}°C |{linha}")

print("=" * 50)
