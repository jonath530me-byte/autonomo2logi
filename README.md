# Piedra, papel o tijera

Juego de consola en **Python** donde el jugador se enfrenta a la computadora.
Proyecto de la asignatura **Lógica de Programación** (Carrera de Ingeniería en Software, Universidad Internacional del Ecuador).

- **Estudiante:** Jonathan Isaac Morales Espinoza
- **Docente:** Aman Ramos Lilian Marlene
- **Tarea:** Aprendizaje Autónomo 2 (continúa el análisis y diseño del Aprendizaje Autónomo 1)

---

## 1. Qué hace el programa

1. Pone el marcador en cero (jugador, máquina y empates).
2. Pide la jugada del jugador con la clave **1 = piedra, 2 = papel, 3 = tijera** y la valida.
3. La máquina elige su jugada al azar.
4. Aplica las reglas: piedra rompe tijera, tijera corta papel y papel envuelve piedra. Si ambos eligen lo mismo, es empate.
5. Suma el punto y muestra el resultado de la ronda y el marcador.
6. Pregunta si se juega otra ronda. Al terminar muestra el marcador final y quién ganó la partida.

## 2. Cómo ejecutarlo

Requisitos: **Python 3.10 o superior** (no necesita librerías externas).

```bash
git clone https://github.com/jonath530me-byte/autonomo2logi.git
cd autonomo2logi
python main.py
```

Pruebas automáticas:

```bash
python -m unittest discover -s pruebas -v
```

## 3. Entorno de desarrollo

| Elemento | Herramienta | Uso |
|---|---|---|
| Lenguaje | Python 3.13 | Código del juego (biblioteca estándar: `random`, `unittest`) |
| IDE | Visual Studio Code + extensión Python | Edición, ejecución y depuración |
| Control de versiones | Git | Historial de cambios por pasos (commits) |
| Repositorio remoto | GitHub | Publicación del código y de los diagramas |
| Diagramas | Mermaid (texto) + PNG | Diagramas de flujo que GitHub dibuja automáticamente |

## 4. Estructura del repositorio

La estructura sigue la **arquitectura en capas** definida en el AA1: un archivo por componente.

```
autonomo2logi/
├── main.py          # Punto de entrada
├── control.py       # Capa de control: bucle de rondas (RF-08, CU-02, CU-07, CU-08)
├── interfaz.py      # Capa de presentación: leer jugada y mostrar resultados (RF-02, RF-07)
├── generador.py     # Lógica: jugada aleatoria de la máquina (RF-03)
├── reglas.py        # Lógica: empate, gana jugador o gana máquina (RF-04, RF-05, RF-06)
├── marcador.py      # Datos: puntos del jugador, máquina y empates (RF-01, CU-05)
├── pruebas/
│   └── test_juego.py
└── diagramas/       # Diagramas de flujo (.mmd = fuente, .png = imagen)
```

| Capa (AA1) | Componente | Archivo | Requisitos |
|---|---|---|---|
| Presentación | Interfaz | `interfaz.py` | RF-02, RF-07 |
| Control | Control | `control.py` | RF-08 (coordina RF-01 a RF-08) |
| Lógica del juego | Generador aleatorio | `generador.py` | RF-03 |
| Lógica del juego | Reglas | `reglas.py` | RF-04, RF-05, RF-06 |
| Datos | Marcador | `marcador.py` | RF-01, CU-05 |

## 5. Diagramas de flujo

Todos están en [`diagramas/`](diagramas/README.md). Cada diagrama corresponde a una función del código.

| Diagrama | Función en el código |
|---|---|
| [01 Flujo general](diagramas/01_flujo_general.png) | Todo el programa |
| [02 Leer y validar jugada](diagramas/02_leer_jugada.png) | `interfaz.leer_jugada()` |
| [03 Generar jugada de la máquina](diagramas/03_generar_jugada_maquina.png) | `generador.generar_jugada_maquina()` |
| [04 Determinar resultado](diagramas/04_determinar_resultado.png) | `reglas.determinar_resultado()` |
| [05 Actualizar marcador](diagramas/05_actualizar_marcador.png) | `marcador.actualizar_marcador()` |
| [06 Otra ronda o fin](diagramas/06_otra_ronda.png) | `control.jugar()` |

Diagrama general:

```mermaid
flowchart TD
    A(["Inicio"]) --> B["Marcador en cero<br/>RF-01"]
    B --> C[/"Leer jugada del jugador (a)<br/>RF-02"/]
    C --> D{"¿a es 1, 2 o 3?"}
    D -- No --> E[/"Mostrar: jugada inválida"/]
    E --> C
    D -- Sí --> F["Generar jugada de la máquina (b)<br/>RF-03"]
    F --> G{"¿a = b?"}
    G -- Sí --> H["Empate +1<br/>RF-04"]
    G -- No --> I{"¿(a, b) es 1-3, 2-1 o 3-2?"}
    I -- Sí --> J["Gana jugador +1<br/>RF-05"]
    I -- No --> K["Gana máquina +1<br/>RF-06"]
    H --> L[/"Mostrar resultado y puntos<br/>RF-07"/]
    J --> L
    K --> L
    L --> M{"¿Otra ronda?<br/>RF-08"}
    M -- Sí --> C
    M -- No --> N[/"Marcador final y ganador"/]
    N --> O(["Fin"])
```

## 6. Estructuras lógicas usadas

| Estructura | Dónde | Para qué |
|---|---|---|
| `if / elif / else` | `reglas.determinar_resultado()` | Decidir empate, gana jugador o gana máquina |
| `if / elif / else` | `marcador.actualizar_marcador()` | Sumar el punto al contador correcto |
| `if / elif / else` | `interfaz.mostrar_despedida()` | Decidir quién ganó la partida |
| `while` | `control.jugar()` | Repetir rondas mientras el jugador quiera |
| `while` + `continue` | `interfaz.leer_jugada()` | Volver a pedir la jugada si es inválida |
| `while` | `interfaz.preguntar_otra_ronda()` | Volver a preguntar si la respuesta no es s/n |
| `for` | `marcador.total_rondas()`, `interfaz.mostrar_bienvenida()` | Recorrer contadores y opciones |

## 7. Posición, alternativas y conclusiones

**Posición.** El valor de este proyecto no está en el juego en sí, que es pequeño, sino en demostrar que el diseño del AA1 (requisitos, casos de uso y capas) se puede traducir casi uno a uno a código. Cada requisito funcional tiene una función que lo cumple y un diagrama que lo explica. El límite de esta posición es que en un programa de este tamaño la separación en cinco archivos puede parecer excesiva. Se mantiene porque facilita probar las reglas por separado y cambiar la consola por una interfaz gráfica sin tocar la lógica.

**Alternativa considerada y descartada: una máquina "inteligente".** En un experimento de laboratorio, Wang et al. (2014) observaron que las personas no juegan al azar: eligen su siguiente jugada según si ganaron, perdieron o empataron la ronda anterior (respuesta condicional). Una máquina que aprovechara ese patrón ganaría más rondas, y sería un reto técnico más interesante. Sin embargo, eso contradice el requisito no funcional de **equidad** del AA1, que exige que la jugada de la máquina no dependa de la del jugador. Se decidió respetar el requisito: la máquina usa `random.randint(1, 3)`, porque, según la teoría del equilibrio de Nash que describen los mismos autores, elegir completamente al azar (1/3 por opción) es la forma de no ser explotado. La versión predictiva queda como posible modo opcional "difícil" en una versión futura, siempre advirtiendo al jugador.

**Conclusiones.**
1. El orden de las condiciones importa: revisar primero el empate simplifica la regla de victoria a solo tres combinaciones.
2. Validar la entrada con un bucle evita que el programa se cierre con un error ante una letra o un número fuera de rango, lo que cumple el requisito de usabilidad.
3. Separar las reglas en su propio módulo permitió probar automáticamente las 9 combinaciones posibles (`pruebas/test_juego.py`).

## 8. Referencias

- Chacon, S., & Straub, B. (2014). *Pro Git* (2.ª ed.). Apress. https://git-scm.com/book/es/v2
- Mermaid. (s. f.). *Flowcharts syntax*. https://mermaid.js.org/syntax/flowchart.html
- Python Software Foundation. (s. f.-a). *Más herramientas para control de flujo*. https://docs.python.org/es/3/tutorial/controlflow.html
- Python Software Foundation. (s. f.-b). *random — Generate pseudo-random numbers*. https://docs.python.org/es/3/library/random.html
- Python Software Foundation. (s. f.-c). *unittest — Unit testing framework*. https://docs.python.org/es/3/library/unittest.html
- van Rossum, G., Warsaw, B., & Coghlan, A. (2001). *PEP 8 – Style guide for Python code*. https://peps.python.org/pep-0008/
- Wang, Z., Xu, B., & Zhou, H.-J. (2014). Social cycling and conditional responses in the Rock-Paper-Scissors game. *Scientific Reports, 4*, 5830. https://doi.org/10.1038/srep05830
