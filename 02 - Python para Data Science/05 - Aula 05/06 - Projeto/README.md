\# S\&M Industry Analytics — Monitoramento Inteligente de Máquinas Industriais



Aplicação interativa desenvolvida em \*\*Streamlit\*\* com \*\*pandas\*\*, \*\*Plotly\*\* e \*\*scikit-learn (K-Means)\*\* para análise exploratória e agrupamento operacional de máquinas industriais a partir da base `maquinas\_industriais\_100.csv`.



\## Estrutura da Pasta (`06 - Projeto`)

\- `app.py`: aplicação Streamlit com upload de CSV, KPIs, gráficos Plotly e agrupamento K-Means (`K` de 2 a 6) com `StandardScaler`.

\- `maquinas\_industriais\_100.csv`: base de dados utilizada na análise.

\- `requirements.txt`: dependências Python do ambiente.

\- `README.md`: documentação do projeto e respostas às perguntas de análise.



\## Como Executar

```bash

pip install -r requirements.txt

streamlit run app.py

Análise e Interpretação dos Resultados

1. Qual cluster apresenta a maior concentração de máquinas defeituosas ?

Com base no gráfico de barras agrupadas por cluster e na tabela de médias operacionais no dashboard, o cluster que concentra maior proporção/quantidade de máquinas Defeituosa é aquele que reúne os maiores níveis de estresse operacional (especialmente vibração, temperatura e/ou corrente mais elevadas, conforme o valor de K selecionado).

Por exemplo, para K = 2, o cluster 0 apresenta a maior concentração, reunindo 20 máquinas defeituosas (contra apenas 5 no cluster 1).

Para K = 3, o cluster 1 concentra 24 das 25 máquinas defeituosas da base.

Para K = 4, as máquinas defeituosas distribuem-se entre o cluster 0 (14 máquinas defeituosas) e o cluster 3 (11 máquinas defeituosas), sem defeituosas nos clusters 1 e 2.

2. Quais características operacionais são predominantes nesse grupo ?

As máquinas desse grupo tendem a apresentar vibração (vibracao_mm_s) e temperatura (temperatura_c) mais altas (e frequentemente corrente elétrica (corrente_a) elevada em relação às máquinas em operação normal), indicando maior esforço mecânico ou térmico.

Por exemplo, os grupos com maior incidência de defeitos associam-se a regimes operacionais mais exigentes — em particular temperaturas médias mais elevadas (por exemplo, 69,06 °C no cluster 0 para K = 2, 67,28 °C no cluster 1 para K = 3, e 71,11 °C no cluster 0 / 61,52 °C no cluster 3 para K = 4) combinadas com níveis de vibração e corrente elétrica e faixas de produção distintas conforme o agrupamento.

3. Existem máquinas não defeituosas com comportamento semelhante ao das máquinas defeituosas ? Justificativa.

Sim. No gráfico de dispersão (vibracao_mm_s vs. temperatura_c) e na distribuição por cluster, há pontos classificados como Não defeituosa próximos ou dentro da mesma faixa de vibração, temperatura e corrente das máquinas defeituosas. Isso ocorre porque o K-Means agrupa pela semelhança das variáveis operacionais contínuas (sem usar status no treino) e porque uma máquina pode estar operando em regime severo antes de a falha se manifestar ou ser registrada como defeito.

Como o K-Means é treinado apenas com as variáveis operacionais padronizadas (producao_unidades, vibracao_mm_s, corrente_a e temperatura_c), sem usar a coluna status, há máquinas Não defeituosa que compartilham faixas operacionais semelhantes às das defeituosas (inclusive no mesmo cluster, como as 35 não defeituosas do cluster 0 em K = 2 ou as 39 do cluster 0 em K = 3 com média de 59,06 °C). Na prática, isso indica equipamentos que operam sob esforço semelhante sem que a falha tenha ocorrido ou sido registada até ao momento.

4. Alterar o número de clusters melhora a interpretação dos dados ? Comparando os resultados para K=2, K=3 e K=4.

K = 2: separa os dados em dois grandes perfis gerais (por exemplo, regime mais leve/moderado vs. regime mais severo), oferecendo uma visão ampla, porém agregando comportamentos distintos no mesmo grupo.

K = 2: oferece uma divisão ampla e direta entre dois regimes gerais, mas agrupa um número elevado de máquinas não defeituosas junto às defeituosas no cluster 0 (20 defeituosas e 35 não defeituosas).

K = 3: costuma oferecer um equilíbrio claro entre faixas operacionais (como perfis baixo, intermediário e crítico/alto), facilitando identificar onde se concentram as falhas sem fragmentar demais a base de 100 máquinas.

K = 3: isola melhor o grupo crítico principal (cluster 1 com 24 defeituosas e média de 67,28 °C), separando um grupo de maior produção e menor concentração de falhas (cluster 0, 796,23 unidades em média) e outro de menor temperatura média (45,17 °C no cluster 2).

K = 4: detalha melhor subgrupos intermediários e extremos, mas pode dividir grupos pequenos e exigir mais cuidado para não interpretar pequenas variações como padrões distintos.

K = 4: refina ainda mais os perfis operacionais, dividindo as máquinas defeituosas em dois grupos distintos (cluster 0 a 71,11 °C e 612,50 unidades; cluster 3 a 61,52 °C e 411,55 unidades), o que ajuda a distinguir falhas associadas a maior temperatura/esforço de outras com menor volume de produção.

5. Como os agrupamentos obtidos podem auxiliar a empresa na elaboração de uma estratégia de manutenção preditiva ?

Permitem priorizar inspeções preventivas e preditivas nas máquinas pertencentes aos clusters com maior incidência de falhas e piores indicadores de vibração, temperatura e corrente, antes da parada não planejada. Além disso, máquinas Não defeituosas situadas nesses grupos de risco podem entrar em monitoramento mais frequente, otimizando recursos da equipe de manutenção.

Também permitem direcionar a manutenção preditiva e as inspeções para os clusters com maior concentração de falhas e indicadores operacionais mais severos, antes que ocorram quebras inesperadas. Além disso, máquinas Não defeituosa alocadas nesses mesmos clusters funcionam como sinal de alerta preventivo para acompanhamento mais próximo de vibração, temperatura e corrente elétrica.
