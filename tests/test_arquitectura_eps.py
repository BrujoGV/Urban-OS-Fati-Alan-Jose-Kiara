import os
import unittest

from main import ejecutar_orquestacion_batch
from src.core.eps_contratos import (
    construir_paquete_salida,
    leer_entrada_json_eps,
    verificar_estado_integracion,
)


class TestArquitecturaEPS(unittest.TestCase):
    def test_validacion_sample_data_json(self):
        data = leer_entrada_json_eps("data/sample_data.json")
        self.assertIn("nodos", data)
        self.assertIn("calles", data)
        self.assertIn("suministros", data)

    def test_paquete_salida_eps(self):
        paq = construir_paquete_salida("modulo_1", "Trie", {"n": 4}, {"ok": True}, 0.12)
        self.assertEqual(paq["modulo"], "modulo_1")
        self.assertEqual(paq["tiempo_ms"], 0.12)

    def test_orquestador_no_colapsa_con_modulos_pendientes(self):
        estado = verificar_estado_integracion()
        self.assertIn("modulos", estado)
        salida = "output/test_eps_report.json"
        rep = ejecutar_orquestacion_batch("data/sample_data.json", ruta_salida=salida)
        self.assertTrue(os.path.exists(salida))
        self.assertEqual(set(rep["resultados"].keys()), {"modulo_1", "modulo_2", "modulo_3", "modulo_4"})


if __name__ == "__main__":
    unittest.main()
