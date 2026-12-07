"""
Capa de datos - componente MARCADOR.

Responsabilidad (AA1, Tabla 6): iniciar con los puntos en cero y guardar los
puntos del jugador, de la máquina y los empates.

Requisitos que cubre: RF-01 y la suma de puntos de RF-04, RF-05 y RF-06.
Casos de uso: CU-01 "Iniciar juego" y CU-05 "Actualizar marcador".
Diagrama de flujo: diagramas/05_actualizar_marcador.mmd
"""

from reglas import EMPATE, GANA_JUGADOR, GANA_MAQUINA


def crear_marcador():
    """RF-01 / CU-01: crea el marcador con los tres contadores en cero."""
    return {
        GANA_JUGADOR: 0,   # puntos del jugador
        GANA_MAQUINA: 0,   # puntos de la máquina
        EMPATE: 0,         # rondas empatadas
    }


def actualizar_marcador(marcador, resultado):
    """
    CU-05: suma un punto al contador que corresponde al resultado de la ronda.

    Cada contador es una variable acumuladora: su valor anterior más uno.
    """
    if resultado == EMPATE:
        marcador[EMPATE] += 1          # RF-04
    elif resultado == GANA_JUGADOR:
        marcador[GANA_JUGADOR] += 1    # RF-05
    elif resultado == GANA_MAQUINA:
        marcador[GANA_MAQUINA] += 1    # RF-06
    else:
        # Protección: si llegara un resultado desconocido es un error de
        # programación, así que se avisa en lugar de sumar mal los puntos.
        raise ValueError(f"Resultado desconocido: {resultado}")
    return marcador


def total_rondas(marcador):
    """Devuelve cuántas rondas se han jugado (suma de los tres contadores)."""
    total = 0
    # Bucle for: recorre los tres contadores y los acumula.
    for puntos in marcador.values():
        total += puntos
    return total
