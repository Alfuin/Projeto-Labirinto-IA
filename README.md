# Busca de Caminhos em Mapas — BFS, DFS e A*

Trabalho de ponto extra — Disciplina de Inteligência Artificial
**UNIP — Universidade Paulista**

---

## Descrição

Implementação e comparação de três algoritmos clássicos de busca em IA aplicados à
navegação em grades 2D com obstáculos, incluindo labirintos gerados algoritmicamente
por três métodos diferentes (DFS backtracker, Kruskal e Prim):

| Algoritmo | Estratégia | Garante ótimo? |
|-----------|-----------|---------------|
| **BFS** (Busca em Largura) | Fila — explora nível a nível | ✅ Sim |
| **DFS** (Busca em Profundidade) | Pilha — explora até o fundo | ❌ Não |
| **A\*** (A-Estrela) | Heap + heurística Manhattan | ✅ Sim |

| Gerador de labirinto | Característica |
|----------------------|----------------|
| **DFS (Backtracker)** | Corredores longos e sinuosos, poucos becos |
| **Kruskal** | Uniformemente aleatório, muito ramificado |
| **Prim** | Árvore "arbustiva", muitos becos curtos |

---

## Como Executar

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Rodar o demo de labirintos (gera gráficos em `graficos/`)
```bash
python demo_labirintos.py
```

### 3. Rodar o app interativo
```bash
python -m streamlit run app.py
```

### 4. Rodar os testes
```bash
python -m unittest discover tests
```

---

## Estrutura

```
Projeto-Labirinto-IA/
├── algoritmos.py          # Grade + BFS, DFS, A* (mesmo formato de retorno)
├── gerador_labirintos.py  # Geradores DFS, Kruskal e Prim (com seed)
├── demo_labirintos.py     # Demo com cenários + gráficos comparativos
├── app.py                 # Interface interativa (Streamlit)
├── tests/
│   └── test_algoritmos.py # Testes de otimalidade, solução e reprodutibilidade
├── requirements.txt
└── README.md
```

---

## Conceitos Aplicados

- **BFS**: usa `collections.deque` como fila FIFO
- **DFS**: usa lista Python como pilha LIFO
- **A\***: usa `heapq` como fila de prioridade; f(n) = g(n) + h(n), com descarte de
  entradas antigas do heap para não expandir o mesmo nó duas vezes
- **Heurística**: distância de Manhattan |Δrow| + |Δcol| (admissível em grade 4-direções)
- **Reconstrução de caminho**: dicionário de pais, em vez de copiar o caminho a cada nó
- **Kruskal**: Union-Find com compressão de caminho e union by rank
- **Reprodutibilidade**: geradores usam `random.Random(seed)` próprio, sem alterar o
  estado global do módulo `random`

---

## Grupo

> Mateus da Silva Lopes
> Eduardo Ferreira Silva dos Santos
