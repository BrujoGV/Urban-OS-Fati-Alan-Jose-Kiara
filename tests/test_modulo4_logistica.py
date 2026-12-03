import itertools
import json
import random
import unittest

from src.modules.modulo4_logistica import mochila_dp


def sumin(id_, peso, valor):
    return {"id": id_, "nombre": id_, "peso": peso, "valor": valor}


def mochila_fuerza_bruta(suministros, capacidad):
    """Oraculo: prueba todos los subconjuntos posibles."""
    mejor = 0
    for r in range(len(suministros) + 1):
        for combo in itertools.combinations(suministros, r):
            if sum(s["peso"] for s in combo) <= capacidad:
                mejor = max(mejor, sum(s["valor"] for s in combo))
    return mejor


class TestMochila(unittest.TestCase):
    def test_sample_data(self):
        with open("data/sample_data.json", encoding="utf-8") as f:
            datos = json.load(f)
        res = mochila_dp(datos["suministros"], datos["capacidad_camion"])
        self.assertEqual(res["valor_total"], 140)
        self.assertEqual(res["seleccion"], ["S1", "S3"])
        self.assertEqual(res["peso_total"], 30)

    def test_voraz_por_razon_falla(self):
        # por valor/kg tomaria A y B (105); lo optimo es A y C (140)
        items = [sumin("A", 10, 60), sumin("B", 5, 45), sumin("C", 20, 80)]
        self.assertEqual(mochila_dp(items, 30)["valor_total"], 140)

    def test_cada_uno_solo_una_vez(self):
        res = mochila_dp([sumin("R", 5, 45)], 30)
        self.assertEqual(res["valor_total"], 45)
        self.assertEqual(res["seleccion"], ["R"])

    def test_nada_cabe(self):
        res = mochila_dp([sumin("X", 50, 100)], 30)
        self.assertEqual(res["valor_total"], 0)
        self.assertEqual(res["seleccion"], [])

    def test_casos_vacios(self):
        self.assertEqual(mochila_dp([], 30)["valor_total"], 0)
        self.assertEqual(mochila_dp([sumin("A", 1, 10)], 0)["seleccion"], [])

    def test_contra_fuerza_bruta(self):
        rng = random.Random(4)
        for _ in range(150):
            items = [sumin(f"S{k}", rng.randint(1, 15), rng.randint(1, 50)) for k in range(rng.randint(1, 9))]
            cap = rng.randint(0, 40)
            res = mochila_dp(items, cap)
            self.assertEqual(res["valor_total"], mochila_fuerza_bruta(items, cap))
            # la seleccion tiene que cuadrar con lo reportado
            elegidos = [s for s in items if s["id"] in res["seleccion"]]
            self.assertLessEqual(res["peso_total"], cap)
            self.assertEqual(sum(s["valor"] for s in elegidos), res["valor_total"])

    def test_estres(self):
        rng = random.Random(9)
        items = [sumin(f"S{k}", rng.randint(1, 100), rng.randint(1, 500)) for k in range(300)]
        res = mochila_dp(items, 2000)
        self.assertLessEqual(res["peso_total"], 2000)


if __name__ == "__main__":
    unittest.main()
