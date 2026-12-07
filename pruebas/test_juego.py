"""
Pruebas automáticas de las reglas, el marcador y el generador.

Ejecutar desde la carpeta del proyecto con:
    python -m unittest discover -s pruebas -v
"""

import os
import sys
import unittest

# Permite importar los módulos del proyecto que están en la carpeta superior.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from generador import generar_jugada_maquina  # noqa: E402
from marcador import actualizar_marcador, crear_marcador, total_rondas  # noqa: E402
from reglas import (  # noqa: E402
    EMPATE,
    GANA_JUGADOR,
    GANA_MAQUINA,
    PAPEL,
    PIEDRA,
    TIJERA,
    determinar_resultado,
    es_jugada_valida,
)


class PruebasReglas(unittest.TestCase):
    def test_las_nueve_combinaciones(self):
        # Tabla con las 9 combinaciones posibles (a, b) y su resultado esperado.
        casos = [
            (PIEDRA, PIEDRA, EMPATE),
            (PIEDRA, PAPEL, GANA_MAQUINA),
            (PIEDRA, TIJERA, GANA_JUGADOR),
            (PAPEL, PIEDRA, GANA_JUGADOR),
            (PAPEL, PAPEL, EMPATE),
            (PAPEL, TIJERA, GANA_MAQUINA),
            (TIJERA, PIEDRA, GANA_MAQUINA),
            (TIJERA, PAPEL, GANA_JUGADOR),
            (TIJERA, TIJERA, EMPATE),
        ]
        for a, b, esperado in casos:
            with self.subTest(a=a, b=b):
                self.assertEqual(determinar_resultado(a, b), esperado)

    def test_validacion_de_jugadas(self):
        for valida in (1, 2, 3):
            self.assertTrue(es_jugada_valida(valida))
        for invalida in (0, 4, -1, 10):
            self.assertFalse(es_jugada_valida(invalida))


class PruebasMarcador(unittest.TestCase):
    def test_inicia_en_cero(self):
        self.assertEqual(crear_marcador(), {GANA_JUGADOR: 0, GANA_MAQUINA: 0, EMPATE: 0})

    def test_suma_un_punto_por_ronda(self):
        marcador = crear_marcador()
        for resultado in (GANA_JUGADOR, GANA_JUGADOR, GANA_MAQUINA, EMPATE):
            actualizar_marcador(marcador, resultado)
        self.assertEqual(marcador[GANA_JUGADOR], 2)
        self.assertEqual(marcador[GANA_MAQUINA], 1)
        self.assertEqual(marcador[EMPATE], 1)
        self.assertEqual(total_rondas(marcador), 4)

    def test_resultado_desconocido_da_error(self):
        with self.assertRaises(ValueError):
            actualizar_marcador(crear_marcador(), "otro")


class PruebasGenerador(unittest.TestCase):
    def test_siempre_genera_1_2_o_3(self):
        jugadas = {generar_jugada_maquina() for _ in range(1000)}
        self.assertEqual(jugadas, {PIEDRA, PAPEL, TIJERA})


if __name__ == "__main__":
    unittest.main()
