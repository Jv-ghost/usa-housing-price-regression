# USA Housing Price Regression

Projeto de **Ciência de Dados e Machine Learning** desenvolvido com Python para estimar preços de imóveis a partir de características socioeconômicas e estruturais das regiões analisadas.

O projeto percorre um fluxo completo de modelagem preditiva, incluindo análise exploratória, preparação dos dados, treinamento de Regressão Linear, avaliação de desempenho, análise de resíduos, interpretação de coeficientes e comparação entre modelos.

---

## 📌 Visão geral

A base utilizada contém **5.000 registros** e **7 variáveis**, incluindo informações sobre:

- renda média da região;
- idade média dos imóveis;
- número médio de cômodos;
- número médio de dormitórios;
- população da região;
- preço dos imóveis;
- endereço.

A variável `Price` foi utilizada como alvo do modelo.

---

## 🎯 Objetivo

O objetivo principal do projeto é desenvolver um modelo capaz de estimar o preço de imóveis com base nas características disponíveis na base.

Entre as principais perguntas analisadas estão:

- quais variáveis possuem maior relação com o preço;
- quais características mais contribuem para as previsões;
- qual é o desempenho de uma Regressão Linear nesse conjunto de dados;
- os resíduos apresentam comportamento adequado;
- é possível simplificar o modelo sem perder desempenho;
- como o modelo pode ser utilizado para prever novos casos.

---

## 🧹 Qualidade dos dados

Durante a inspeção inicial foram identificados:

- **5.000 registros**;
- **7 colunas**;
- **0 valores ausentes**;
- **0 registros duplicados**.

A variável `Price` apresentou distribuição aproximadamente simétrica.

Pelo método do intervalo interquartil (IQR), foram identificados **35 possíveis valores extremos**, correspondentes a aproximadamente **0,70% da base**.

Como não havia evidência de que esses registros representassem erros, eles foram mantidos na análise e no treinamento do modelo.

---

## 📊 Análise exploratória

A análise das correlações mostrou diferentes níveis de associação linear entre as variáveis explicativas e `Price`.

As correlações observadas foram aproximadamente:

| Variável                     | Correlação com Price |
| ---------------------------- | -------------------: |
| Avg. Area Income             |            **0,640** |
| Avg. Area House Age          |            **0,453** |
| Area Population              |            **0,409** |
| Avg. Area Number of Rooms    |            **0,336** |
| Avg. Area Number of Bedrooms |            **0,171** |

A renda média da região apresentou a maior associação linear com o preço dos imóveis.

---

## 📈 Visualizações

As principais visualizações do projeto ajudam a compreender a distribuição dos dados, o desempenho preditivo e o comportamento do modelo.

### Distribuição dos preços

A Variável `Price` apresenta distribuição aproximadamente simétrica, com maior concentração dos imóveis em torno da região central dos valores observados.

![Distribuição dos preços](images/distribuicao_price.png)

---

### Preços reais x preços previsto

A proximidade dos pontos em relação à linhaa de referência demonstra a boa concordância entre os preços observados e as estimativas geradas pelo modelo.

![Preços reais e previstos](images/real_vs_previsto.png)

---

### Distribuição dos resíduos do modelo final

Os resíduos apresentam distribuição aproximadamente centrada em zero, comportamento esperado para um modelo linear adequadamente ajustado.

![Distribuição dos resíduos](images/distribuicao_residuos_final.png)

---

### Resíduos x valores previstos 

A ausência de um padrão visual sistemático forte nos resíduos reforça a adequação da especificação linear para o conjunto analisado.

![Resíduos e valores previstos](images/residuos_vs_previsto_final.png)

### Coeficientes padronizados

A padronização permite comparar de forma mais adequada a contruibuição relativa das variáveis utilizadas na modelagem.

![Coeficientes padronizados](images/coeficientes_pradronizados.png)

---

## 🤖 Construção do modelo

Inicialmente, foi construído um modelo de **Regressão Linear Múltipla** utilizando cinco variáveis explicativas:

- `Avg. Area Income`;
- `Avg. Area House Age`;
- `Avg. Area Number of Rooms`;
- `Avg. Area Number of Bedrooms`;
- `Area Population`.

A base foi dividida em:

- **80% para treinamento**;
- **20% para teste**.

Foi utilizado `random_state=42` para garantir reprodutibilidade.

---

## 📈 Desempenho do modelo completo

O primeiro modelo apresentou:

| Métrica |          Resultado |
| ------- | -----------------: |
| MAE     |  **US$ 80.879,10** |
| RMSE    | **US$ 100.444,06** |
| R²      |         **0,9180** |

O MAE correspondeu a aproximadamente **6,51% do preço médio** observado no conjunto de teste.

O coeficiente de determinação indica que aproximadamente **91,8% da variabilidade dos preços** foi explicada pelas variáveis utilizadas.

---

## 🔬 Análise dos resíduos

A análise dos resíduos mostrou:

- média próxima de zero;
- distribuição aproximadamente simétrica;
- ausência de padrão visual forte entre resíduos e valores previstos;
- comportamento compatível com um modelo linear bem ajustado.

No modelo completo, a média dos resíduos foi de aproximadamente **US$ 349,90**.

Esses resultados reforçaram a adequação da Regressão Linear para o conjunto analisado.

---

## 🧠 Interpretação dos coeficientes

Os coeficientes originais mostraram efeitos positivos para todas as variáveis.

Entretanto, como as variáveis estavam em escalas diferentes, foi realizada uma análise complementar com coeficientes padronizados.

A ordem de contribuição relativa observada foi:

1. **Avg. Area Income**;
2. **Avg. Area House Age**;
3. **Area Population**;
4. **Avg. Area Number of Rooms**;
5. **Avg. Area Number of Bedrooms**.

A variável `Avg. Area Number of Bedrooms` apresentou contribuição relativa substancialmente menor que as demais.

---

## ⚖️ Comparação de modelos

Para avaliar se essa variável realmente agregava valor ao modelo, foi construído um segundo modelo sem `Avg. Area Number of Bedrooms`.

### Modelo completo

- MAE: **US$ 80.879,10**
- RMSE: **US$ 100.444,06**
- R²: **0,9180**

### Modelo reduzido

- MAE: **US$ 80.857,79**
- RMSE: **US$ 100.367,93**
- R²: **0,9181**

As diferenças foram muito pequenas, mas o modelo reduzido apresentou ligeira melhora:

- MAE: **-US$ 21,31**;
- RMSE: **-US$ 76,13**;
- R²: **+0,000124**.

Como o desempenho foi mantido com uma variável a menos, o modelo reduzido foi escolhido como solução final.

---

## ✅ Modelo final

O modelo final utiliza:

- `Avg. Area Income`;
- `Avg. Area House Age`;
- `Avg. Area Number of Rooms`;
- `Area Population`.

### Métricas finais

| Métrica |          Resultado |
| ------- | -----------------: |
| MAE     |  **US$ 80.857,79** |
| RMSE    | **US$ 100.367,93** |
| R²      |         **0,9181** |

A média dos resíduos do modelo final foi de aproximadamente **US$ 285,03**.

---

## 💡 Interpretação do modelo final

Mantendo as demais variáveis constantes:

- cada **US$ 1 adicional na renda média da região** está associado a aproximadamente **US$ 21,66** adicionais no preço previsto;
- cada unidade adicional na idade média dos imóveis está associada a aproximadamente **US$ 164,7 mil** adicionais;
- cada unidade adicional no número médio de cômodos está associada a aproximadamente **US$ 121,0 mil** adicionais;
- cada habitante adicional na população da região está associado a aproximadamente **US$ 15,27** adicionais no preço previsto.

O intercepto final foi de aproximadamente **-US$ 2,64 milhões**, mas sua interpretação prática é limitada por representar uma situação fora do domínio observado nos dados.

---

## 🏠 Exemplo de previsão

Foi criado um exemplo hipotético com:

- renda média da região: **US$ 70.000**;
- idade média dos imóveis: **6,0**;
- número médio de cômodos: **7,0**;
- população da região: **35.000 habitantes**.

O modelo estimou um preço de aproximadamente:

## **US$ 1.250.172,31**

Esse exemplo demonstra como o modelo pode ser utilizado para gerar estimativas para novos casos.

---

## ⚠️ Limitações

Apesar do bom desempenho, algumas limitações devem ser consideradas:

- o modelo foi treinado em um conjunto de dados específico;
- não há informações detalhadas sobre localização exata do imóvel;
- características como metragem, acabamento, garagem, terreno e estado de conservação não estão disponíveis;
- fatores macroeconômicos e condições de mercado não foram considerados;
- a Regressão Linear assume relações lineares entre as variáveis.

Por isso, as previsões devem ser interpretadas como estimativas analíticas e não como avaliações imobiliárias definitivas.

---

## 🚀 Possíveis próximos passos

Como evolução futura, o projeto pode incluir:

- Ridge Regression;
- Lasso Regression;
- Random Forest Regressor;
- Gradient Boosting Regressor;
- validação cruzada;
- engenharia de atributos;
- seleção de variáveis;
- tuning de hiperparâmetros;
- construção de uma aplicação para geração de previsões.

---

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Git
- GitHub

---

## 📁 Estrutura do projeto

```text
usa-housing-price-regression/
│
├── data/
│   └── USA_Housing.csv
│
├── images/
│   ├── distribuicao_price.png
│   ├── real_vs_previsto.png
│   ├── distribuicao_residuos_final.png
│   ├── residuos_vs_previstos_final.png
│   └── coeficientes_padronizados.png
├── notebooks/
│   └── housing_price_regression.ipynb
│
├── src/
│   └── data_processing.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ⚙️ Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/Jv-ghost/usa-housing-price-regression.git
```

Entre na pasta:

```bash
cd usa-housing-price-regression
```

### 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

No Windows:

```bash
.venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Abra o notebook

```text
notebooks/housing_price_regression.ipynb
```

O notebook apresenta todas as etapas de análise, modelagem, validação e interpretação dos resultados.

---

## ✅ Conclusão

O projeto demonstra um fluxo completo de Ciência de Dados aplicado a um problema de regressão.

A análise envolveu desde a inspeção dos dados e análise exploratória até o treinamento, avaliação e simplificação de um modelo de Regressão Linear.

O modelo final apresentou **R² de 0,9181**, indicando elevada capacidade explicativa para o conjunto analisado.

Além do desempenho preditivo, o projeto também mostrou a importância de interpretar coeficientes, avaliar resíduos e comparar modelos antes de definir a solução final.

A redução de cinco para quatro variáveis demonstrou que é possível obter um modelo mais simples sem perda relevante de desempenho.

---

## 👨‍💻 Autor

**João Vitor Duarte de Oliveira**  
Análise de Dados | Ciência de Dados | Python | SQL | Machine Learning

Projeto desenvolvido como parte do meu portfólio profissional, com foco em análise exploratória, modelagem preditiva, avaliação de modelos e interpretação de resultados.

- **GitHub:** [Jv-ghost](https://github.com/Jv-ghost)
- **LinkedIn:** [João Vitor Duarte de Oliveira](https://www.linkedin.com/in/joão-vitor-duarte-de-olliveira)

---

⭐ Se este projeto foi útil ou interessante, fique à vontade para explorar o repositório.
