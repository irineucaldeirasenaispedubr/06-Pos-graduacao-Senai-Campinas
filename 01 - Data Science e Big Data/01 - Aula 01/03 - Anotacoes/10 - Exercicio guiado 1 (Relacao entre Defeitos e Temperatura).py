"""

'10 - Exercicio guiado 1 (Relacao entre Defeitos e Temperatura).txt'

--------------------------------------------------------------------------------
10. EXERCÍCIO GUIADO 1 (RELAÇÃO ENTRE DEFEITOS E TEMPERATURA)
--------------------------------------------------------------------------------

Este exercício faz parte do contexto de análise de dados industriais (comum em projetos de manutenção preditiva e qualidade na indústria). O objetivo é utilizar a biblioteca Pandas do Python para analisar dados de produção de motores e descobrir se existe alguma relação entre as variáveis (por exemplo, se o aumento da temperatura influencia no número de defeitos).

Abaixo está a explicação detalhada de cada parte do exercício:

1. A Tabela de Dados.

A tabela apresenta registros de diferentes motores (A, B e C) contendo quatro colunas principais:

produto: O tipo de motor fabricado (Motor A, B ou C).

producao: A quantidade total de unidades produzidas.

defeitos: A quantidade de unidades que apresentaram defeito.

temperatura: A temperatura de operação registrada durante o processo.

Tabela de Dados:

produto   | producao | defeitos | temperatura
----------+----------+----------+------------
Motor A   | 100      | 5        | 70
Motor B   | 120      | 12       | 82
Motor A   | 110      | 6        | 73
Motor C   | 90       | 3        | 68
Motor B   | 130      | 15       | 85

2. Explicação do Código Python Passo a Passo

Importação e Criação do DataFrame

import pandas as pd

dados = { ... }
df = pd.DataFrame(dados)

import pandas as pd: Importa a biblioteca Pandas, que é a principal ferramenta em Python para manipulação e análise de tabelas de dados.

df = pd.DataFrame(dados): Transforma um dicionário de dados brutos em um DataFrame (uma estrutura que se assemelha a uma tabela de Excel ou SQL, organizada em linhas e colunas).

Cálculo da Taxa de Defeitos

df["taxa_defeitos"] = (df["defeitos"] / df["producao"]) * 100

Cria uma nova coluna chamada taxa_defeitos.

O cálculo pega a quantidade de defeitos, divide pela produção total e multiplica por 100 para transformar o resultado em uma porcentagem (%) de falhas/defeitos por lote/produto.

Matriz de Correlação

matriz_corr = df[["producao", "defeitos", "temperatura"]].corr()

Seleciona apenas as colunas numéricas (producao, defeitos e temperatura).

A função .corr() calcula a correlação estatística entre essas variáveis.

Para que serve? Ela mostra se há relação direta entre elas (por exemplo, se quando a temperatura sobe, os defeitos também sobem de forma proporcional). O valor da correlação varia de -1 a 1:

Próximo de 1: Forte relação positiva (quando um sobe, o outro também sobe).

Próximo de -1: Forte relação negativa (quando um sobe, o outro desce).

Próximo de 0: Não há correlação linear evidente.


Código Python de Exemplo:
-------------------------
"""

import pandas as pd

dados = {
    "produto": ["Motor A", "Motor B", "Motor A", "Motor C", "Motor B"],
    "producao": [100, 120, 110, 90, 130],
    "defeitos": [5, 12, 6, 3, 15],
    "temperatura": [70, 82, 73, 68, 85]
}

df = pd.DataFrame(dados)

# Cálculo de Taxa de Defeitos (%) e Correlação
df["taxa_defeitos"] = (df["defeitos"] / df["producao"]) * 100
matriz_corr = df[["producao", "defeitos", "temperatura"]].corr()
