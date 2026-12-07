"""
Capa de presentación - componente INTERFAZ.

Responsabilidad (AA1, Tabla 6): leer la jugada del jugador (a) y mostrar el
resultado de cada ronda y los puntos.

Requisitos que cubre: RF-02 (leer jugada) y RF-07 (mostrar resultado y puntos).
Casos de uso: CU-02 "Jugar ronda" (entrada) y CU-06 "Mostrar resultado y puntos".
Diagrama de flujo: diagramas/02_leer_jugada.mmd
"""

from reglas import (
    NOMBRES_JUGADAS,
    EMPATE,
    GANA_JUGADOR,
    GANA_MAQUINA,
    es_jugada_valida,
)

LINEA = "-" * 44


def mostrar_bienvenida():
    """Muestra el nombre del juego y la clave numérica de las jugadas."""
    print("=" * 44)
    print("        PIEDRA, PAPEL O TIJERA")
    print("=" * 44)
    print("Juegas contra la computadora.")
    print("Clave de jugadas:")
    # Bucle for: recorre el diccionario de jugadas para mostrar la clave.
    for clave, nombre in NOMBRES_JUGADAS.items():
        print(f"  {clave} = {nombre}")


def leer_jugada(numero_ronda):
    """
    RF-02: pide la jugada al jugador y la valida.

    Bucle while: se repite hasta que el jugador escriba 1, 2 o 3.
    Así el programa no se cierra con error si el jugador escribe una letra,
    un número fuera de rango o deja la respuesta vacía.
    """
    while True:
        texto = input(f"\nRonda {numero_ronda}. Elige tu jugada (1, 2 o 3): ").strip()

        # Condición 1: el texto debe ser un número entero.
        if not texto.isdigit():
            print("  Entrada no válida: escribe solo el número 1, 2 o 3.")
            continue  # vuelve al inicio del bucle y pide otra vez

        jugada = int(texto)

        # Condición 2: el número debe ser una de las claves permitidas.
        if es_jugada_valida(jugada):
            return jugada  # jugada correcta: termina el bucle

        print(f"  El número {jugada} no es una jugada. Usa 1, 2 o 3.")


def mostrar_resultado(a, b, resultado, marcador):
    """RF-07 / CU-06: muestra ambas jugadas, quién ganó la ronda y el marcador."""
    print(LINEA)
    print(f"  Tú elegiste:       {NOMBRES_JUGADAS[a]}")
    print(f"  La máquina eligió: {NOMBRES_JUGADAS[b]}")

    # Estructura condicional múltiple para elegir el mensaje de la ronda.
    if resultado == EMPATE:
        print("  Resultado: ¡EMPATE!")
    elif resultado == GANA_JUGADOR:
        print("  Resultado: ¡GANASTE la ronda!")
    else:
        print("  Resultado: la MÁQUINA gana la ronda.")

    mostrar_marcador(marcador)


def mostrar_marcador(marcador):
    """Muestra los puntos acumulados del jugador, la máquina y los empates."""
    print(
        f"  Marcador -> Jugador: {marcador[GANA_JUGADOR]} | "
        f"Máquina: {marcador[GANA_MAQUINA]} | "
        f"Empates: {marcador[EMPATE]}"
    )
    print(LINEA)


def preguntar_otra_ronda():
    """
    RF-08 / CU-07: pregunta si se juega otra ronda.

    Bucle while: se repite hasta recibir una respuesta válida (s o n).
    Devuelve True para seguir jugando y False para terminar.
    """
    while True:
        respuesta = input("¿Jugar otra ronda? (s/n): ").strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        elif respuesta in ("n", "no"):
            return False
        else:
            print("  Responde s (sí) o n (no).")


def mostrar_despedida(marcador, rondas):
    """CU-08 "Finalizar juego": muestra el marcador final y el ganador de la partida."""
    print("\n" + "=" * 44)
    print("              FIN DEL JUEGO")
    print("=" * 44)
    print(f"  Rondas jugadas: {rondas}")
    mostrar_marcador(marcador)

    # Condicional: compara los puntos totales para decidir el ganador final.
    if marcador[GANA_JUGADOR] > marcador[GANA_MAQUINA]:
        print("  ¡Ganaste la partida! Felicitaciones.")
    elif marcador[GANA_JUGADOR] < marcador[GANA_MAQUINA]:
        print("  La máquina ganó la partida. ¡Inténtalo otra vez!")
    else:
        print("  La partida terminó empatada.")
    print("  Gracias por jugar.")
