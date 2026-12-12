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

2. Quais características operacionais são predominantes nesse grupo ?

As máquinas desse grupo tendem a apresentar vibração (vibracao_mm_s) e temperatura (temperatura_c) mais altas (e frequentemente corrente elétrica (corrente_a) elevada em relação às máquinas em operação normal), indicando maior esforço mecânico ou térmico.

3. Existem máquinas não defeituosas com comportamento semelhante ao das máquinas defeituosas ? Justificativa.

Sim. No gráfico de dispersão (vibracao_mm_s vs. temperatura_c) e na distribuição por cluster, há pontos classificados como Não defeituosa próximos ou dentro da mesma faixa de vibração, temperatura e corrente das máquinas defeituosas. Isso ocorre porque o K-Means agrupa pela semelhança das variáveis operacionais contínuas (sem usar status no treino) e porque uma máquina pode estar operando em regime severo antes de a falha se manifestar ou ser registrada como defeito.

4. Alterar o número de clusters melhora a interpretação dos dados ? Comparando os resultados para K=2, K=3 e K=4.

K = 2: separa os dados em dois grandes perfis gerais (por exemplo, regime mais leve/moderado vs. regime mais severo), oferecendo uma visão ampla, porém agregando comportamentos distintos no mesmo grupo.

K = 3: costuma oferecer um equilíbrio claro entre faixas operacionais (como perfis baixo, intermediário e crítico/alto), facilitando identificar onde se concentram as falhas sem fragmentar demais a base de 100 máquinas.

K = 4: detalha melhor subgrupos intermediários e extremos, mas pode dividir grupos pequenos e exigir mais cuidado para não interpretar pequenas variações como padrões distintos.

5. Como os agrupamentos obtidos podem auxiliar a empresa na elaboração de uma estratégia de manutenção preditiva ?

Permitem priorizar inspeções preventivas e preditivas nas máquinas pertencentes aos clusters com maior incidência de falhas e piores indicadores de vibração, temperatura e corrente, antes da parada não planejada. Além disso, máquinas Não defeituosas situadas nesses grupos de risco podem entrar em monitoramento mais frequente, otimizando recursos da equipe de manutenção.