"""
--------------------------------------------------------------------------------
11. EXERCÍCIO PROPOSTO 2 (PRODUÇÃO X ENERGIA POR MÁQUINA)
--------------------------------------------------------------------------------
Tabela de Dados:
Máquina   | Produção (peças/turno) | Energia (kWh/turno)
----------+------------------------+--------------------
Máquina A | 1250                   | 420
Máquina B | 1380                   | 465
Máquina C | 1190                   | 390
Máquina D | 1450                   | 510
Máquina E | 1320                   | 405

Questões do Exercício 2:
a) Qual máquina produziu mais?
b) Qual máquina consome menos energia?
c) Qual foi a produção média das máquinas?
d) Qual foi o consumo médio de energia?
e) Ordene as máquinas da maior para a menor produção.
f) Crie uma nova coluna chamada eficiencia (producao / energia).
g) Qual máquina apresentou a melhor relação entre produção e consumo de energia?
================================================================================
"""

import pandas as pd

# Criação do DataFrame com os dados do exercício
dados = {
    "maquina": ["Máquina A", "Máquina B", "Máquina C", "Máquina D", "Máquina E"],
    "producao": [1250, 1380, 1190, 1450, 1320],
    "energia": [420, 465, 390, 510, 405]
}

df = pd.DataFrame(dados)

# Dica para a questão (f): Criação da coluna de eficiência
df["eficiencia"] = df["producao"] / df["energia"]


"""

* Resolucao das questoes com explicacoes.

Questao a) Qual máquina produziu mais ?

Explicação:

1. df["producao"].idxmax() encontra o índice (linha) com o valor máximo da coluna 'producao'.

2. df.loc[...] busca toda a linha correspondente a esse índice.

3. .['maquina'] extrai apenas o nome da máquina.

idx_max_prod = df["producao"].idxmax()
maquina_maior_prod = df.loc[idx_max_prod, "maquina"]
val_maior_prod = df.loc[idx_max_prod, "producao"]


Questão b) Qual máquina consome menos energia ?

Explicação:

1. df["energia"].idxmin() encontra o índice da linha com o menor valor na coluna 'energia'.

2. df.loc[...] extrai o nome da máquina e o valor do consumo mínimo.

idx_min_energ = df["energia"].idxmin()
maquina_menor_energ = df.loc[idx_min_energ, "maquina"]
val_menor_energ = df.loc[idx_min_energ, "energia"]


Questão c) Qual foi a produção média das máquinas ?

Explicação:

O método .mean() calcula a média aritmética dos valores de uma coluna numérica.

producao_media = df["producao"].mean()


Questão d) Qual foi o consumo médio de energia ?

Explicação:

Da mesma forma que na produção, usamos .mean() na coluna 'energia'.

energia_media = df["energia"].mean()


Questão e) Ordene as máquinas da maior para a menor produção.

Explicação:

1. df.sort_values(by="producao") ordena as linhas com base na coluna 'producao'.

2. ascending=False garante a ordenação decrescente (do maior para o menor).

df_ordenado_producao = df.sort_values(by="producao", ascending=False)


Questão f) Crie uma nova coluna chamada eficiencia (producao / energia).

Explicação:

No Pandas, operações entre colunas ocorrem elemento por elemento (vetorizadas).

Dividimos a coluna 'producao' pela coluna 'energia' e atribuímos a resultado

a uma nova chave no DataFrame chamada 'eficiencia' (peças por kWh).

df["eficiencia"] = df["producao"] / df["energia"]


Questão g) Qual máquina apresentou a melhor relação entre produção e energia ?

Explicação:

Quanto maior o valor da eficiência (peças produzidas por cada kWh gasto),

melhor é a máquina. Encontramos a linha com maior eficiência usando .idxmax().

idx_max_efic = df["eficiencia"].idxmax()
maquina_melhor_efic = df.loc[idx_max_efic, "maquina"]
val_melhor_efic = df.loc[idx_max_efic, "eficiencia"]

* Impressao organizada dos resultados.

print("=== RESULTADOS DO EXERCÍCIO PROPOSTO 2 ===")
print(f"a) Máquina que mais produziu: {maquina_maior_prod} ({val_maior_prod} peças)")
print(f"b) Máquina que menos consumiu energia: {maquina_menor_energ} ({val_menor_energ} kWh)")
print(f"c) Produção média: {producao_media:.2f} peças/turno")
print(f"d) Consumo médio de energia: {energia_media:.2f} kWh/turno")
print("\ne) Máquinas ordenadas da maior para a menor produção:")
print(df_ordenado_producao[["maquina", "producao"]].to_string(index=False))
print("\nf) Tabela com a nova coluna 'eficiencia' (peças/kWh):")
print(df[["maquina", "producao", "energia", "eficiencia"]])
print(f"\ng) Máquina com melhor eficiência: {maquina_melhor_efic} ({val_melhor_efic:.2f} peças/kWh)")


* Para executar o arquivo e interagir com os resultados e variáveis (df, df_ordenado_producao, etc.) diretamente no terminal do Cloud Shell, execute:

    python3 -i "11 - Exercicio Proposto 2 (Producao X Energia por Maquina).py"

Pode consultar no terminal as variáveis e resultados correspondentes a cada questão que colocámos no script:

df: Visualiza a tabela completa com a nova coluna de eficiência calculada.

df.sort_values(by="producao", ascending=False): Mostra as máquinas ordenadas da maior para a menor produção (alínea e).

df.sort_values(by="eficiencia", ascending=False): Mostra qual máquina apresentou a melhor relação de eficiência global (alínea g).

* Questao a) ("Qual máquina produziu mais?") Para responder de forma interativa diretamente no terminal, você pode usar o Pandas para encontrar a linha onde a produção é máxima.

Com o terminal interativo (>>>) aberto rodando o seu script, digite o seguinte comando:

    df.loc[df["producao"].idxmax()]
    
    Ou, se quiser ver apenas o nome da máquina que produziu mais:

    df.loc[df["producao"].idxmax(), "maquina"]

Como isso funciona?

df["producao"].idxmax(): Encontra o índice da linha que possui o maior valor (max) na coluna producao.

df.loc[...]: Seleciona essa linha específica do DataFrame para mostrarmos todas as informações dela (ou especificando "maquina" para ver apenas o nome).


* Questao b) ("Qual máquina consome menos energia ?") Para responder de forma interativa diretamente no terminal, você pode usar a função oposta à que usámos para o máximo (idxmin()), que serve para encontrar o menor valor da coluna energia.

Com o terminal interativo (>>>) aberto a correr o seu script, digite o seguinte comando:


df.loc[df["energia"].idxmin(), "maquina"]
Se quiser ver todas as informações da linha correspondente (máquina, produção e energia gasta), basta digitar:


df.loc[df["energia"].idxmin()]

Como funciona?

df["energia"].idxmin(): Localiza o índice (a linha) que tem o menor valor (min) na coluna energia.

df.loc[...]: Seleciona essa linha específica no DataFrame para lhe mostrar o resultado (neste caso, revelando qual é a máquina mais eficiente em termos energéticos).


* Questão c) ("Qual foi a produção média das máquinas?") Para responder de forma interativa diretamente no terminal, pode utilizar a função estatística .mean() do Pandas na coluna de produção.   

Com o terminal interativo (>>>) aberto a executar o seu script, digite o seguinte comando:Pythondf["producao"].mean()

Como funciona?

df["producao"]: Seleciona especificamente a coluna dos dados de produção das máquinas.   .mean(): Calcula a média aritmética de todos os valores contidos nessa coluna, devolvendo o valor médio exato por turno.   


Questão d) ("Qual foi o consumo médio de energia?")  Para responder de forma interativa diretamente no terminal, pode utilizar novamente a função .mean() do Pandas, desta vez aplicada à coluna de energia.

Com o terminal interativo (>>>) aberto a executar o seu script, digite o seguinte comando:

df["energia"].mean()

Como funciona?

df["energia"]: Seleciona especificamente a coluna com os dados de consumo de energia de cada máquina.

.mean(): Calcula a média aritmética de todos os valores dessa coluna, devolvendo o consumo médio exato (em kWh/turno) de todo o parque de máquinas.


Questão e) ("Ordene as máquinas da maior para a menor produção.") Para responder de forma interativa diretamente no terminal, pode utilizar a função .sort_values() do Pandas.   

Com o terminal interativo (>>>) aberto a executar o seu script, digite o seguinte comando:

Pythondf.sort_values(by="producao", ascending=False)

Como funciona?

by="producao": Indica que a ordenação deve ser feita com base na coluna de produção.   ascending=False: 

Define que a ordem será decrescente (ou seja, da maior produção para a menor). Se omitisse este parâmetro, o padrão seria do menor para o maior (crescente).


Questão f) ("Crie uma nova coluna chamada eficiencia (producao / energia)") Para responder de forma interativa diretamente no terminal, pode efetuar o cálculo e atribuir a nova coluna diretamente ao DataFrame.  

Com o terminal interativo (>>>) aberto a executar o seu script, digite os seguintes comandos:Pythondf["eficiencia"] = df["producao"] / df["energia"]

df

Como funciona?

df["eficiencia"] = ...: Cria uma nova coluna chamada eficiencia no seu DataFrame df.df["producao"] / df["energia"]: O Pandas faz o cálculo de forma vetorizada, dividindo automaticamente os valores de produção pelos respetivos valores de energia linha a linha.df: Ao chamar o DataFrame logo seguida, consegue visualizar imediatamente a tabela completa com a nova coluna incluída para cada máquina.



Questão g) ("Qual máquina apresentou a melhor relação entre produção e consumo de energia?") Para responder de forma interativa diretamente no terminal, pode utilizar a mesma lógica das questões anteriores, aplicando a função .idxmax() à coluna eficiencia que criou na alínea anterior.   

Com o terminal interativo (>>>) aberto a executar o seu script, digite o seguinte comando:Pythondf.loc[df["eficiencia"].idxmax(), "maquina"]

Se quiser ver todas as métricas detalhadas da máquina com melhor rácio (incluindo o valor exato da eficiência calculada), digite:Pythondf.loc[df["eficiencia"].idxmax()
]

Como funciona?

df["eficiencia"].idxmax(): Localiza o índice da linha que possui o maior valor (max) na coluna de eficiência.df.loc[...]: 

Seleciona essa linha específica ou extrai o nome da máquina ("maquina"), permitindo identificar de imediato qual delas obteve o melhor desempenho energético por unidade produzida.

























