"""
Capa de control - componente CONTROL.

Responsabilidad (AA1, Tabla 6): preguntar si se juega otra ronda y decidir si
el ciclo se repite o el juego termina. Además coordina a los demás componentes
en el orden descrito en el AA1 ("Relación entre los componentes", pasos a-g).

Requisitos que cubre: RF-01 a RF-08 (coordina todo el flujo).
Casos de uso: CU-01, CU-02, CU-07 y CU-08.
Diagramas de flujo: diagramas/01_flujo_general.mmd y diagramas/06_otra_ronda.mmd
"""

from generador import generar_jugada_maquina
from interfaz import (
    leer_jugada,
    mostrar_bienvenida,
    mostrar_despedida,
    mostrar_resultado,
    preguntar_otra_ronda,
)
from marcador import actualizar_marcador, crear_marcador, total_rondas
from reglas import determinar_resultado


def jugar_ronda(numero_ronda, marcador):
    """
    CU-02 "Jugar ronda": ejecuta una ronda completa.

    Incluye (<<include>>) a CU-03, CU-04, CU-05 y CU-06, igual que en el
    diagrama de casos de uso del AA1.
    """
    a = leer_jugada(numero_ronda)                  # b) Interfaz lee la jugada (RF-02)
    b = generar_jugada_maquina()                   # c) Generador produce b (RF-03)
    resultado = determinar_resultado(a, b)         # d) Reglas comparan a y b (RF-04..06)
    actualizar_marcador(marcador, resultado)       # e) Marcador suma el punto
    mostrar_resultado(a, b, resultado, marcador)   # f) Interfaz muestra resultado (RF-07)


def jugar():
    """Bucle principal de la partida."""
    marcador = crear_marcador()  # a) CU-01: puntos en cero (RF-01)
    mostrar_bienvenida()

    numero_ronda = 1
    otra_ronda = True

    # Bucle while principal: cada vuelta es una ronda. Se repite mientras el
    # jugador responda que sí quiere otra ronda (RF-08 / CU-07).
    while otra_ronda:
        jugar_ronda(numero_ronda, marcador)
        otra_ronda = preguntar_otra_ronda()        # g) Control pregunta otra ronda
        numero_ronda += 1

    # CU-08: el jugador dijo que no, se termina la partida.
    mostrar_despedida(marcador, total_rondas(marcador))
