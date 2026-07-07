# Rede Curricular de Matemática (6º ao 9º ano)

Modelagem dos conteúdos de Matemática do 6º ao 9º ano (base BNCC) como um
**grafo direcionado de pré-requisitos**, usando teoria de grafos para revelar
a estrutura de dependências do currículo.

O projeto aplica métricas clássicas de análise de redes para responder três
perguntas:

1. **Quais tópicos são "hubs" fundamentais?** — conteúdos que abrem caminho
   para muitos outros (maior grau de saída).
2. **Onde estão os gargalos pedagógicos?** — tópicos que funcionam como
   ponte obrigatória entre diferentes trilhas de aprendizagem (maior
   centralidade de intermediação / *betweenness centrality*).
3. **Qual a importância global de cada tópico na malha curricular?** —
   calculado via PageRank.

## Funcionalidades

- Construção do grafo direcionado de pré-requisitos com `networkx`
- Cálculo de grau de entrada/saída, centralidade de intermediação e PageRank
- Ranking dos tópicos mais críticos e dos principais gargalos
- Exportação do grafo em `.graphml` para visualização avançada no **Gephi**
- Visualização rápida da rede com `matplotlib`

## Pré-requisitos

- Python 3.9+

## Instalação

```bash
pip install -r requirements.txt
```

## Uso

```bash
python rede_curricular.py
```

A execução imprime no terminal:

```
--- Tópicos Base mais Críticos (Maior Grau de Saída) ---
Numeros_Naturais: Conecta para 2 tópicos futuros.
Equacoes_1_Grau: Conecta para 2 tópicos futuros.
...

--- Gargalos Pedagógicos (Maior Intermediação) ---
Equacoes_1_Grau: 0.XXXX
...

--- Importância Global na Malha de Ensino (PageRank) ---
...
```

E gera dois artefatos:

- `rede_curricular_matematica.graphml` — para abrir no [Gephi](https://gephi.org/)
- Uma janela com o grafo renderizado via Matplotlib

## Estrutura do projeto

```
rede-curricular-matematica/
├── rede_curricular.py   # Script principal
├── requirements.txt      # Dependências
├── .gitignore
└── README.md
```

## Próximos passos

- Expandir a lista de tópicos e dependências para os 50 conteúdos completos
  do 6º ao 9º ano.
- Adicionar pesos nas arestas representando o grau de dificuldade da
  transição entre tópicos.
- Cruzar as métricas com dados reais de desempenho de alunos para validar
  quais gargalos realmente impactam a aprendizagem.

## Licença

MIT
