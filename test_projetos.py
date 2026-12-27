"""Execute com python -m unittest na raiz do repositório."""
import csv
import unittest
from datetime import date
from pathlib import Path

from prazos.fila import classificar, pendencias
from producao.plano import semana


class TestProjetos(unittest.TestCase):
    def test_volume(self):
        self.assertEqual(semana(2), (125, 80))
        self.assertEqual(semana(3), (75, 50))
        self.assertEqual(sum(sum(semana(i)) for i in range(1, 5)), 660)
        self.assertEqual(sum(semana(1, 3)), 123)

    def test_limites(self):
        with self.assertRaises(ValueError):
            semana(5)
        with self.assertRaises(ValueError):
            semana(1, 0)

    def test_janela(self):
        self.assertEqual([classificar(i) for i in [-1, 0, 6, 7]],
                         ["Em atraso", "Hoje", "Próximos 6 dias", "Futura"])

    def test_fila(self):
        with Path("prazos/exemplo.csv").open(encoding="utf-8") as arquivo:
            fila = pendencias(csv.DictReader(arquivo), date(2026, 12, 2))
        self.assertEqual([item[0] for item in fila], [-1, 0, 1, 7])
