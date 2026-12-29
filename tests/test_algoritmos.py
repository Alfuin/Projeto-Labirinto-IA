"""Testes básicos dos algoritmos de busca e dos geradores de labirinto.

Rodar com:  python -m pytest tests/   (ou: python -m unittest discover tests)
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from algoritmos import Grade, a_estrela, bfs, dfs  # noqa: E402
from gerador_labirintos import GERADORES, gerar_labirinto  # noqa: E402


class TestBuscas(unittest.TestCase):
    def test_caminho_reto(self):
        grade = Grade(1, 5)
        for busca in (bfs, dfs, a_estrela):
            res = busca(grade, (0, 0), (0, 4))
            self.assertTrue(res["encontrou"])
            self.assertEqual(res["custo"], 4)
            self.assertEqual(res["caminho"][0], (0, 0))
            self.assertEqual(res["caminho"][-1], (0, 4))

    def test_sem_caminho(self):
        grade = Grade(3, 3, obstaculos=[(0, 1), (1, 1), (2, 1)])
        for busca in (bfs, dfs, a_estrela):
            res = busca(grade, (1, 0), (1, 2))
            self.assertFalse(res["encontrou"])
            self.assertEqual(res["custo"], -1)
            self.assertEqual(res["caminho"], [])

    def test_inicio_igual_ao_fim(self):
        grade = Grade(3, 3)
        for busca in (bfs, dfs, a_estrela):
            res = busca(grade, (1, 1), (1, 1))
            self.assertTrue(res["encontrou"])
            self.assertEqual(res["custo"], 0)

    def test_bfs_e_a_estrela_sao_otimos(self):
        grade, inicio, fim = gerar_labirinto("Kruskal", tamanho=15, seed=42)
        self.assertEqual(
            bfs(grade, inicio, fim)["custo"],
            a_estrela(grade, inicio, fim)["custo"],
        )

    def test_a_estrela_nao_explora_no_repetido(self):
        grade, inicio, fim = gerar_labirinto("Prim", tamanho=20, seed=7)
        visitados = a_estrela(grade, inicio, fim)["visitados"]
        self.assertEqual(len(visitados), len(set(visitados)))

    def test_extremo_invalido(self):
        grade = Grade(3, 3, obstaculos=[(0, 0)])
        with self.assertRaises(ValueError):
            bfs(grade, (0, 0), (2, 2))
        with self.assertRaises(ValueError):
            bfs(grade, (0, 1), (9, 9))


class TestGeradores(unittest.TestCase):
    def test_todo_labirinto_tem_solucao(self):
        for metodo in GERADORES:
            grade, inicio, fim = gerar_labirinto(metodo, tamanho=12, seed=123)
            self.assertTrue(bfs(grade, inicio, fim)["encontrou"], metodo)

    def test_seed_reproduzivel(self):
        g1, _, _ = gerar_labirinto("DFS (Backtracker)", tamanho=10, seed=99)
        g2, _, _ = gerar_labirinto("DFS (Backtracker)", tamanho=10, seed=99)
        self.assertEqual(g1.grade, g2.grade)

    def test_metodo_desconhecido(self):
        with self.assertRaises(ValueError):
            gerar_labirinto("Inexistente")


if __name__ == "__main__":
    unittest.main()
