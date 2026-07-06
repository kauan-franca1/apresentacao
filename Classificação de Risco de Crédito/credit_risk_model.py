"""
Classificação de Risco de Crédito
Kauan Silva França — github.com/kauan-franca

Objetivo: prever inadimplência de clientes com base em dados cadastrais
e histórico financeiro, usando Random Forest com scikit-learn e Pandas.

Dataset: sintético com 1.000 registros, gerado com base em distribuições
realistas de variáveis de crédito (renda, valor do empréstimo, histórico etc.)
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. Carregamento e exploração ───────────────────────────────────────────────

df = pd.read_csv('credit_data.csv')

print("=== Visão geral do dataset ===")
print(f"Registros: {len(df)} | Colunas: {df.shape[1]}")
print(f"\nDistribuição da variável alvo:")
print(df['inadimplente'].value_counts().rename({0: 'adimplente', 1: 'inadimplente'}))
print(f"\nTaxa de inadimplência: {df['inadimplente'].mean():.1%}")
print(f"\nEstatísticas descritivas:")
print(df.describe().round(1))

# ── 2. Pré-processamento ───────────────────────────────────────────────────────

# Codificar variável categórica (histórico de crédito)
le = LabelEncoder()
df['historico_credito_enc'] = le.fit_transform(df['historico_credito'])

# Separar features e alvo
features = [
    'idade', 'renda_mensal', 'valor_emprestimo', 'duracao_meses',
    'num_creditos_anteriores', 'anos_emprego', 'possui_poupanca',
    'historico_credito_enc'
]
X = df[features]
y = df['inadimplente']

# Dividir em treino (80%) e teste (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"\n=== Divisão treino/teste ===")
print(f"Treino: {len(X_train)} registros | Teste: {len(X_test)} registros")

# ── 3. Treinamento ─────────────────────────────────────────────────────────────

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=6,
    random_state=42,
    class_weight='balanced'
)
model.fit(X_train, y_train)
print("\nModelo treinado com sucesso.")

# ── 4. Avaliação ───────────────────────────────────────────────────────────────

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

print("\n=== Métricas de avaliação ===")
print(classification_report(y_test, y_pred, target_names=['Adimplente', 'Inadimplente']))
print(f"AUC-ROC: {roc_auc_score(y_test, y_prob):.4f}")

# ── 5. Visualizações ───────────────────────────────────────────────────────────

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Classificação de Risco de Crédito — Random Forest', fontsize=14)

# Matriz de confusão
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[0],
            xticklabels=['Adimplente', 'Inadimplente'],
            yticklabels=['Adimplente', 'Inadimplente'])
axes[0].set_title('Matriz de Confusão')
axes[0].set_ylabel('Real')
axes[0].set_xlabel('Previsto')

# Importância das features
importances = pd.Series(model.feature_importances_, index=features).sort_values()
importances.plot(kind='barh', ax=axes[1], color='#2a78d6')
axes[1].set_title('Importância das Variáveis')
axes[1].set_xlabel('Importância')

plt.tight_layout()
plt.savefig('resultado_modelo.png', dpi=150, bbox_inches='tight')
print("\nGráfico salvo em resultado_modelo.png")

# ── 6. Exemplo de predição ─────────────────────────────────────────────────────

novo_cliente = pd.DataFrame([{
    'idade': 32,
    'renda_mensal': 3500,
    'valor_emprestimo': 12000,
    'duracao_meses': 36,
    'num_creditos_anteriores': 2,
    'anos_emprego': 4,
    'possui_poupanca': 1,
    'historico_credito_enc': le.transform(['bom'])[0]
}])

prob_inadimplencia = model.predict_proba(novo_cliente)[0][1]
print(f"\n=== Exemplo de predição ===")
print(f"Cliente: renda R$3.500, empréstimo R$12.000, histórico bom")
print(f"Probabilidade de inadimplência: {prob_inadimplencia:.1%}")
print(f"Classificação: {'RISCO ALTO' if prob_inadimplencia > 0.5 else 'RISCO BAIXO'}")
