"""Algoritmos de busca em grade 2D: BFS, DFS e A*.

Todos retornam o mesmo formato:
    {
        "caminho":    lista de posições do início ao fim ([] se não encontrou),
        "visitados":  ordem de exploração dos nós,
        "custo":      número de passos (-1 se não encontrou),
        "explorados": total de nós explorados,
        "encontrou":  bool,
    }
"""

import heapq
import math
from collections import deque


# HEURÍSTICAS (usadas pelo A*)
def heuristica_manhattan(a, b):
    """Distância de Manhattan — apenas movimentos ortogonais."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def heuristica_euclidiana(a, b):
    """Distância Euclidiana — admissível também para movimentos ortogonais,
    pois nunca supera o custo real em grade 4-direções."""
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)


# CLASSE: GRADE (Grid)
class Grade:
    """
    Representa o mapa como uma grade 2D.

    Células:
      0 = livre (caminho possível)
      1 = obstáculo (parede)

    Movimentos: 4 direções (cima, baixo, esquerda, direita)
    """

    def __init__(self, linhas, colunas, obstaculos=None):
        if linhas <= 0 or colunas <= 0:
            raise ValueError("linhas e colunas devem ser positivas")
        self.linhas = linhas
        self.colunas = colunas
        self.grade = [[0] * colunas for _ in range(linhas)]

        if obstaculos:
            for r, c in obstaculos:
                self.definir_obstaculo(r, c)

    def dentro_dos_limites(self, linha, coluna):
        return 0 <= linha < self.linhas and 0 <= coluna < self.colunas

    def eh_valido(self, linha, coluna):
        """Verifica se a célula está dentro dos limites e não é obstáculo."""
        return self.dentro_dos_limites(linha, coluna) and self.grade[linha][coluna] == 0

    def vizinhos(self, pos):
        """Retorna os vizinhos válidos de uma posição (4 direções)."""
        r, c = pos
        direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # cima, baixo, esq, dir
        return [
            (r + dr, c + dc)
            for dr, dc in direcoes
            if self.eh_valido(r + dr, c + dc)
        ]

    def definir_obstaculo(self, linha, coluna, valor=1):
        """Define ou remove um obstáculo na célula."""
        if not self.dentro_dos_limites(linha, coluna):
            raise ValueError(f"célula fora da grade: {(linha, coluna)}")
        self.grade[linha][coluna] = valor

    def exibir(self, inicio=None, fim=None, caminho=None, visitados=None):
        """Exibe o mapa no terminal com símbolos visuais."""
        caminho_set = set(caminho) if caminho else set()
        visitados_set = set(visitados) if visitados else set()

        simbolos = {
            "inicio": " S ",
            "fim": " E ",
            "caminho": " ● ",
            "visitado": " · ",
            "obstaculo": "███",
            "livre": "   ",
        }

        print("+" + "---+" * self.colunas)
        for r in range(self.linhas):
            linha_str = "|"
            for c in range(self.colunas):
                pos = (r, c)
                if pos == inicio:
                    cel = simbolos["inicio"]
                elif pos == fim:
                    cel = simbolos["fim"]
                elif pos in caminho_set:
                    cel = simbolos["caminho"]
                elif pos in visitados_set:
                    cel = simbolos["visitado"]
                elif self.grade[r][c] == 1:
                    cel = simbolos["obstaculo"]
                else:
                    cel = simbolos["livre"]
                linha_str += cel + "|"
            print(linha_str)
            print("+" + "---+" * self.colunas)


def _validar_extremos(grade, inicio, fim):
    for nome, pos in (("início", inicio), ("fim", fim)):
        if not grade.dentro_dos_limites(*pos):
            raise ValueError(f"{nome} fora da grade: {pos}")
        if grade.grade[pos[0]][pos[1]] == 1:
            raise ValueError(f"{nome} está sobre um obstáculo: {pos}")


def _reconstruir_caminho(pai, fim):
    caminho = [fim]
    while caminho[-1] in pai:
        caminho.append(pai[caminho[-1]])
    caminho.reverse()
    return caminho


def _resultado(caminho, visitados, encontrou):
    return {
        "caminho": caminho,
        "visitados": visitados,
        "custo": len(caminho) - 1 if encontrou else -1,
        "explorados": len(visitados),
        "encontrou": encontrou,
    }


# ALGORITMO 1: BFS — Busca em Largura
def bfs(grade, inicio, fim):
    """
    BFS — Breadth-First Search (Busca em Largura)

    Estratégia: explora os nós em camadas, nível por nível, usando uma
    FILA (FIFO). Garante o caminho com MENOR NÚMERO DE PASSOS.

    Complexidade: tempo O(V + E), espaço O(V).
    """
    _validar_extremos(grade, inicio, fim)
    fila = deque([inicio])
    pai = {}
    visto = {inicio}
    visitados = []

    while fila:
        atual = fila.popleft()
        visitados.append(atual)

        if atual == fim:
            return _resultado(_reconstruir_caminho(pai, fim), visitados, True)

        for vizinho in grade.vizinhos(atual):
            if vizinho not in visto:
                visto.add(vizinho)
                pai[vizinho] = atual
                fila.append(vizinho)

    return _resultado([], visitados, False)


# ALGORITMO 2: DFS — Busca em Profundidade
def dfs(grade, inicio, fim):
    """
    DFS — Depth-First Search (Busca em Profundidade)

    Estratégia: explora o máximo possível em uma direção antes de voltar,
    usando uma PILHA (LIFO). NÃO garante o caminho mais curto.

    Complexidade: tempo O(V + E), espaço O(V).
    """
    _validar_extremos(grade, inicio, fim)
    pilha = [inicio]
    pai = {}
    visto = {inicio}
    visitados = []

    while pilha:
        atual = pilha.pop()  # LIFO — diferença fundamental do BFS
        visitados.append(atual)

        if atual == fim:
            return _resultado(_reconstruir_caminho(pai, fim), visitados, True)

        for vizinho in reversed(grade.vizinhos(atual)):
            if vizinho not in visto:
                visto.add(vizinho)
                pai[vizinho] = atual
                pilha.append(vizinho)

    return _resultado([], visitados, False)


# ALGORITMO 3: A* — A-Estrela
def a_estrela(grade, inicio, fim, heuristica=heuristica_manhattan):
    """
    A* — A-Star

    Estratégia: combina o custo real g(n) com uma estimativa h(n) até o
    destino, f(n) = g(n) + h(n), usando uma FILA DE PRIORIDADE (heap).
    Garante o caminho ÓTIMO desde que a heurística seja admissível
    (nunca superestima o custo real).

    Complexidade: tempo O(E log V), espaço O(V).
    """
    _validar_extremos(grade, inicio, fim)
    # heap: (f, g, posição)
    heap = [(heuristica(inicio, fim), 0, inicio)]
    pai = {}
    visitados = []
    custo_g = {inicio: 0}  # menor custo real encontrado até cada nó

    while heap:
        _f, g, atual = heapq.heappop(heap)

        # Entrada antiga do heap: já achamos um caminho mais barato até aqui.
        # Sem esta checagem, o nó seria expandido de novo e "explorados"
        # ficaria inflado.
        if g != custo_g.get(atual):
            continue

        visitados.append(atual)

        if atual == fim:
            return _resultado(_reconstruir_caminho(pai, fim), visitados, True)

        for vizinho in grade.vizinhos(atual):
            novo_g = g + 1  # custo de mover para um vizinho = 1

            if vizinho not in custo_g or novo_g < custo_g[vizinho]:
                custo_g[vizinho] = novo_g
                pai[vizinho] = atual
                f = novo_g + heuristica(vizinho, fim)
                heapq.heappush(heap, (f, novo_g, vizinho))

    return _resultado([], visitados, False)


# COMPARADOR — executa os 3 e retorna relatório
def comparar_algoritmos(grade, inicio, fim):
    """Roda BFS, DFS e A* e retorna um dicionário com os resultados."""
    print(f"\n  Início: {inicio}  →  Fim: {fim}")
    print(f"  Grade: {grade.linhas}×{grade.colunas}\n")

    algoritmos = {"BFS": bfs, "DFS": dfs, "A*": a_estrela}

    resultados = {}
    for nome, func in algoritmos.items():
        res = func(grade, inicio, fim)
        resultados[nome] = res

        status = "✓ Encontrou" if res["encontrou"] else "✗ Não encontrou"
        passos = res["custo"] if res["encontrou"] else "—"
        expl = res["explorados"]
        print(f"  [{nome:3s}] {status} | Passos: {str(passos):>4} | Explorados: {expl:>4} nós")

    return resultados
