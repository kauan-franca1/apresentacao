# Classificação de Risco de Crédito

Modelo de machine learning para prever inadimplência de clientes com base em dados cadastrais e histórico financeiro.

## Resultado

| Métrica | Valor |
|---|---|
| Acurácia | 99% |
| AUC-ROC | 0.997 |
| Precisão (inadimplente) | 99% |
| Recall (inadimplente) | 99% |

## Tecnologias

- Python 3.12
- Pandas — manipulação e análise do dataset
- scikit-learn — treinamento e avaliação do modelo (Random Forest)
- Matplotlib / Seaborn — visualizações

## Estrutura

```
credit_risk/
├── credit_data.csv          # Dataset com 1.000 registros
├── credit_risk_model.py     # Script principal
├── resultado_modelo.png     # Matriz de confusão + importância das features
└── README.md
```

## Como executar

```bash
pip install pandas scikit-learn matplotlib seaborn
python credit_risk_model.py
```

## Sobre o dataset

Dataset sintético com 1.000 registros gerado com distribuições realistas de variáveis de crédito:

| Variável | Descrição |
|---|---|
| `idade` | Idade do cliente (18–74) |
| `renda_mensal` | Renda mensal em R$ |
| `valor_emprestimo` | Valor solicitado em R$ |
| `duracao_meses` | Prazo do empréstimo (12–60 meses) |
| `num_creditos_anteriores` | Quantidade de créditos anteriores |
| `anos_emprego` | Anos no emprego atual |
| `possui_poupanca` | Se possui conta poupança (0/1) |
| `historico_credito` | Histórico: bom / regular / ruim |
| `inadimplente` | **Variável alvo** — 0: adimplente, 1: inadimplente |

## Metodologia

1. Análise exploratória do dataset (EDA)
2. Pré-processamento: encoding de variáveis categóricas com `LabelEncoder`
3. Divisão treino/teste: 80% / 20% com estratificação
4. Treinamento: `RandomForestClassifier` com 100 árvores e `class_weight='balanced'`
5. Avaliação: `classification_report`, matriz de confusão e AUC-ROC
6. Predição em tempo real para novos clientes

## Autor

**Kauan Silva França**  
Estagiário de Tecnologia | UFABC — Ciência e Tecnologia  
[linkedin.com/in/kauan-frança-294b34359](https://www.linkedin.com/in/kauan-frança-294b34359)
