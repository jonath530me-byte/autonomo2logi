"""
Capa de lógica del juego - componente REGLAS.

Responsabilidad (AA1, Tabla 6): evaluar si a = b y si gana el jugador con las
combinaciones 1-3, 2-1 y 3-2; de lo contrario gana la máquina.

Requisitos que cubre: RF-04, RF-05 y RF-06.
Caso de uso: CU-04 "Determinar resultado".
Diagrama de flujo: diagramas/04_determinar_resultado.mmd
"""

# --- Clave numérica de las jugadas (AA1: 1 = piedra, 2 = papel, 3 = tijera) ---
PIEDRA = 1
PAPEL = 2
TIJERA = 3

# Nombre que se muestra en pantalla para cada clave.
NOMBRES_JUGADAS = {
    PIEDRA: "Piedra",
    PAPEL: "Papel",
    TIJERA: "Tijera",
}

# Combinaciones (a, b) en las que GANA EL JUGADOR.
# a = jugada del jugador, b = jugada de la máquina.
#   (1, 3) piedra rompe tijera
#   (2, 1) papel envuelve piedra
#   (3, 2) tijera corta papel
COMBINACIONES_GANADORAS = (
    (PIEDRA, TIJERA),
    (PAPEL, PIEDRA),
    (TIJERA, PAPEL),
)

# Posibles resultados de una ronda. Se usan las mismas palabras que las
# claves del marcador para que la capa de datos las entienda directamente.
EMPATE = "empates"
GANA_JUGADOR = "jugador"
GANA_MAQUINA = "maquina"


def es_jugada_valida(jugada):
    """Devuelve True si la jugada es una de las tres claves permitidas (1, 2 o 3)."""
    return jugada in NOMBRES_JUGADAS


def determinar_resultado(a, b):
    """
    CU-04: compara la jugada del jugador (a) con la de la máquina (b).

    El orden de las condiciones es el mismo del diagrama de flujo:
      1) primero se revisa el empate,
      2) luego si gana el jugador,
      3) si no se cumple nada de lo anterior, gana la máquina.
    """
    # RF-04: si ambas jugadas son iguales la ronda queda empatada.
    if a == b:
        return EMPATE
    # RF-05: si la pareja (a, b) está en la lista de combinaciones ganadoras,
    # gana el jugador.
    elif (a, b) in COMBINACIONES_GANADORAS:
        return GANA_JUGADOR
    # RF-06: en cualquier otro caso gana la máquina.
    else:
        return GANA_MAQUINA
