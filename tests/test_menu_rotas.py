import runpy
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from ucs import UniformCostSearch


rota = runpy.run_path("trab-parte2.py")


class TestMenuERotas(unittest.TestCase):
    def test_texto_no_menu(self):
        with patch("builtins.input", return_value="texto"):
            self.assertIsNone(rota["ler_opcao"]())

    def test_indices_invalidos_e_ponto_ausente(self):
        menu = SimpleNamespace(show_menu_dot=lambda: None)
        grafo = SimpleNamespace(tags={})
        for escolha in ("-1", "0", "999", "1"):
            with self.subTest(escolha=escolha), patch("builtins.input", return_value=escolha):
                self.assertIsNone(rota["selecionar_ponto"](menu, grafo))

    def test_multiplas_paradas_e_origem_repetida(self):
        grafo = SimpleNamespace(distances={"a": {"b": 1}, "b": {"c": 1}, "c": {}})
        pontos = [(nome, nome) for nome in ("a", "a", "b", "c")]
        self.assertEqual(rota["calcular_rota"](grafo, pontos, UniformCostSearch()), ["a", "b", "c"])

    def test_trecho_inalcancavel(self):
        grafo = SimpleNamespace(distances={"a": {"b": 1}, "b": {}, "c": {}})
        pontos = [(nome, nome) for nome in ("a", "b", "c")]
        with self.assertRaisesRegex(ValueError, "b → c"):
            rota["calcular_rota"](grafo, pontos, UniformCostSearch())
