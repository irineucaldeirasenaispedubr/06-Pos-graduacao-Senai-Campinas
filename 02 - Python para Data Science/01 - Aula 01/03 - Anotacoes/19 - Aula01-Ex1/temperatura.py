# temperatura.py

'''

Uma Industria utiliza sensores para monitorar a temperatura de uma maquina durante seu funcionamento. Os registradores sao coletados em intervalos de uma hora.

Desenvolva um programa em python que organize os dados em um dataframe e apresente um grafico de linhas.

* dados         : (dataframe)

dados={
"tempo"         :["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00"],
"temperatura    :[25,28,32,35,38,42,45,41,37,33]
}

Perguntas:

A) Em qual horario foi registrada a maior temperatura ?

B) Qual foi a menor temperatura registrada ?

C) Em qual intervalo ocorreu a maior elevacao de temperatura ?

D) Como calcular a temperatura media utilizando df["temperatura"].mean() ?

Resposta: Aqui estao as perguntas detalhadas para as perguntas baseadas nos dados, seguidas de um script completo em python com pandas que processa os dados, responde a todas as questoes automaticamente e desenha um grafico de linhas diretamente no terminal (compativel com ambientes sem interface grafica).

Respotas as perguntas:

A) Em qual horario foi registrada a maior temperatura ?
R: As 14:00, com 45°C.

B) Qual foi a menor temperatura registrada ?
R: 25°C, registrada no horario inicial (08:00).

C) Em qual intervalo aconteceu a maior elevacao de temperatura ?
R: Ocorreu em dois momentos com elevacao de 4°C. Das 09:00 as 10:00 (Subiu de 28 para 32°C). Das 12:00 as 13:00 (Subiu de 38 para 42°C).

D) Como calcular a temperatura media utilizando df["temperatura"].mean() ?
R: O comando df["temperatura"].mean() soma todos os valores da coluna de temperatura e divide pelo numero total de registros (10), resultando em 35.6°C.

Codigo em python para o terminal (sem interface grafica)

Como estou utilizando um terminal sem interface grafica, o codigo abaixo utiliza o pandas para manipular os dados e faz a plotagem de um grafico de linhas estilizado em texto (caracteres) para exibicao imediata na tela:

Codigo:

'''

import pandas as pd

# Dados fornecidos

dados = {
        "tempo": ["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00"],
        "temperatura": [25,28,32,35,38,42,45,41,37,33]
        }

# Organizando em um Dataframe

df = pd.DataFrame(dados)

print ("=" * 50)
print ("     Monitoramento de temperatura da maquina")
print ("=" * 50)
print (df)
print ("-" * 50)

# A) Maior temperatura e horario

max_temp = df["temperatura"].max()
hora_max = df.loc[df["temperatura"] == max_temp, "tempo"].values [0]
print (f"A) Maior temperatura: {max_temp}°C as {hora_max}")

# B) Menor temperatura e horario

min_temp = df["temperatura"].min()
hora_min = df.loc[df["temperatura"] == min_temp, "tempo"].values[0]
print (f"B) Menor temperatura: {min_temp}°C as {hora_min}")

# C) Maior elevacao de temperatura 
df["diferenca"] = df["temperatura"].diff()
max_elevacao = df["diferenca"].max()
indices_elevacao = df[df["diferenca"] == max_elevacao].index
print (f"C) Maior elevacao: +{int(max_elevacao)}°C nos intervalos:")
for idx in indices_elevacao:
    t_fim = df.loc[idx - 1, "tempo"]
    t_inicio = df.loc[idx -1, "tempo"]
    print (f"       --> de {t_inicio} para {t_fim}")

# D) Temperatura media usando mean()
media = df["temperatura"].mean()
print (f"D) Temperatura media (df[\"temperatura\"].mean()): {media:.1f}°C")

print ("=" * 50)
print ("        GRAFICO DE LINHAS (TERMINAL)")
print ("=" * 50)

# Grafico de linhas em modo texto proporcional

min_t = df["temperatura"].min()
max_t = df["temperatura"].max()
escala = 20 # Largura maxima do grafico no terminal

for _, row in df.iterrows():
    # Calcula a posicao do ponto no grafico
    pos = int((row["temperatura"] - min_t) / (max_t - min_t)) * escala
    linha = " " * pos + "."
    print(f"{row['tempo']} | {row['temperatura']:2}°C |{linha}")

print("=" * 50)






