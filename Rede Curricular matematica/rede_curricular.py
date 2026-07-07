"""
Rede Curricular de Matemática (6º ao 9º ano) — Análise de Grafos
------------------------------------------------------------------
Modela os conteúdos de Matemática do 6º ao 9º ano (base BNCC) como um grafo
direcionado de pré-requisitos, e aplica métricas de análise de redes para
identificar:

- Tópicos "base" (hubs): conteúdos fundamentais que abrem caminho para
  muitos outros tópicos futuros (maior grau de saída).
- Gargalos pedagógicos: conteúdos que funcionam como pontes obrigatórias
  entre diferentes trilhas de aprendizagem (maior centralidade de
  intermediação).
- Importância global de cada tópico na malha curricular (PageRank).

Ao final, exporta o grafo em formato .graphml (para visualização avançada
no Gephi) e gera uma visualização rápida com Matplotlib.

Uso:
    python rede_curricular.py
"""

import networkx as nx
import matplotlib.pyplot as plt


# ==========================================
# 1. Inicialização do Grafo Direcionado
# ==========================================
def criar_grafo_curricular():
    """Cria e retorna o grafo direcionado de pré-requisitos curriculares."""
    grafo = nx.DiGraph()

    # 2. Definição dos Nós (Tópicos do 6º ao 9º ano - Amostra dos 50 tópicos)
    topicos_matematica = [
        'Numeros_Naturais', 'Fracoes', 'Decimais', 'Porcentagem',
        'Numeros_Inteiros', 'Equacoes_1_Grau', 'Expressoes_Algebricas',
        'Geometria_Plana', 'Area_Perimetro', 'Teorema_Pitagoras',
        'Trigonometria_Basica', 'Estatistica_Basica', 'Probabilidade',
        'Sistemas_Equacoes', 'Equacoes_2_Grau', 'Funcoes_Afim', 'Funcoes_Quadraticas'
        # A lista completa conteria os 50 conteúdos estruturados
    ]
    grafo.add_nodes_from(topicos_matematica)

    # 3. Criação das Arestas (Interdependências e progressão da BNCC)
    # O formato é: (Pré-requisito, Conteúdo Avançado)
    dependencias = [
        ('Numeros_Naturais', 'Fracoes'),
        ('Numeros_Naturais', 'Numeros_Inteiros'),
        ('Fracoes', 'Decimais'),
        ('Decimais', 'Porcentagem'),
        ('Numeros_Inteiros', 'Equacoes_1_Grau'),
        ('Equacoes_1_Grau', 'Sistemas_Equacoes'),
        ('Expressoes_Algebricas', 'Equacoes_1_Grau'),
        ('Equacoes_1_Grau', 'Equacoes_2_Grau'),
        ('Geometria_Plana', 'Area_Perimetro'),
        ('Area_Perimetro', 'Teorema_Pitagoras'),
        ('Teorema_Pitagoras', 'Trigonometria_Basica'),
        ('Sistemas_Equacoes', 'Funcoes_Afim'),
        ('Equacoes_2_Grau', 'Funcoes_Quadraticas')
    ]
    grafo.add_edges_from(dependencias)

    return grafo


# ==========================================
# 4. Cálculo de Métricas Topológicas da Rede Curricular
# ==========================================
def calcular_metricas(grafo):
    """Calcula grau de entrada/saída, centralidade de intermediação e PageRank."""
    in_degree = dict(grafo.in_degree())
    out_degree = dict(grafo.out_degree())
    betweenness = nx.betweenness_centrality(grafo)
    pagerank = nx.pagerank(grafo)

    return {
        'in_degree': in_degree,
        'out_degree': out_degree,
        'betweenness': betweenness,
        'pagerank': pagerank,
    }


# ==========================================
# 5. Exibição dos Resultados Analíticos
# ==========================================
def exibir_resultados(metricas, top_n=5):
    """Imprime no terminal os tópicos base mais críticos e os gargalos pedagógicos."""
    print('--- Tópicos Base mais Críticos (Maior Grau de Saída) ---')
    top_bases = sorted(metricas['out_degree'].items(), key=lambda x: x[1], reverse=True)[:top_n]
    for no, grau in top_bases:
        print(f'{no}: Conecta para {grau} tópicos futuros.')

    print('\n--- Gargalos Pedagógicos (Maior Intermediação) ---')
    top_gargalos = sorted(metricas['betweenness'].items(), key=lambda x: x[1], reverse=True)[:top_n]
    for no, valor in top_gargalos:
        print(f'{no}: {valor:.4f}')

    print('\n--- Importância Global na Malha de Ensino (PageRank) ---')
    top_pagerank = sorted(metricas['pagerank'].items(), key=lambda x: x[1], reverse=True)[:top_n]
    for no, valor in top_pagerank:
        print(f'{no}: {valor:.4f}')


# ==========================================
# 6. Exportação para visualização avançada (Gephi)
# ==========================================
def exportar_graphml(grafo, caminho='rede_curricular_matematica.graphml'):
    """Exporta o grafo em formato .graphml para análise/visualização no Gephi."""
    nx.write_graphml(grafo, caminho)
    print(f'\nArquivo {caminho} exportado com sucesso.')


# ==========================================
# 7. Visualização Rápida no Matplotlib
# ==========================================
def visualizar_grafo(grafo):
    """Gera uma visualização rápida da rede curricular com Matplotlib."""
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(grafo, seed=42)
    nx.draw(
        grafo, pos, with_labels=True, node_color='lightblue',
        node_size=2500, font_size=9, font_weight='bold',
        edge_color='gray', arrows=True
    )
    plt.title('Rede Complexa de Conteúdos Matemáticos (6º ao 9º ano)')
    plt.show()


# ==========================================
# Execução Principal
# ==========================================
if __name__ == "__main__":
    G = criar_grafo_curricular()
    metricas = calcular_metricas(G)
    exibir_resultados(metricas)
    exportar_graphml(G)
    visualizar_grafo(G)
