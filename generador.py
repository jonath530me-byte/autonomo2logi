"""
Capa de lógica del juego - componente GENERADOR ALEATORIO.

Responsabilidad (AA1, Tabla 6): generar la jugada de la máquina (b).

Requisito que cubre: RF-03.
Caso de uso: CU-03 "Generar jugada de la máquina".
Requisito no funcional: Equidad (la jugada NO depende de la jugada del jugador).
Diagrama de flujo: diagramas/03_generar_jugada_maquina.mmd
"""

import random

from reglas import PIEDRA, TIJERA


def generar_jugada_maquina():
    """
    RF-03: elige al azar 1, 2 o 3 con la misma probabilidad (1/3 cada una).

    Esta función no recibe la jugada del jugador como parámetro: así se
    garantiza el requisito de equidad, porque la máquina no puede "ver"
    lo que eligió el jugador.
    """
    return random.randint(PIEDRA, TIJERA)
