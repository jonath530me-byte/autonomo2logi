"""
Piedra, papel o tijera - punto de entrada del programa.

Ejecutar con:  python main.py
"""

from control import jugar

if __name__ == "__main__":
    try:
        jugar()
    except (KeyboardInterrupt, EOFError):
        # Si el jugador cierra con Ctrl+C se termina sin mostrar un error técnico.
        print("\n\nJuego interrumpido. ¡Hasta pronto!")
