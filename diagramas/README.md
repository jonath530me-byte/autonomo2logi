# Diagramas de flujo

Cada diagrama está en dos formatos: `.mmd` (texto Mermaid, que GitHub dibuja abajo) y `.png` (imagen).

Símbolos: óvalo = inicio/fin, rectángulo = proceso, rombo = decisión, paralelogramo = entrada/salida.

## Flujo general del juego (RF-01 a RF-08)

Imagen: [01_flujo_general.png](01_flujo_general.png)

```mermaid
flowchart TD
    A(["Inicio"]) --> B["Marcador en cero<br/>jugador = 0, máquina = 0, empates = 0<br/>RF-01 · CU-01"]
    B --> C[/"Leer jugada del jugador (a)<br/>1 = piedra, 2 = papel, 3 = tijera<br/>RF-02"/]
    C --> D{"¿a es 1, 2 o 3?"}
    D -- No --> E[/"Mostrar: jugada inválida"/]
    E --> C
    D -- Sí --> F["Generar jugada de la máquina (b) al azar<br/>RF-03 · CU-03"]
    F --> G{"¿a = b?<br/>RF-04"}
    G -- Sí --> H["Empate<br/>empates = empates + 1"]
    G -- No --> I{"¿(a, b) es 1-3, 2-1 o 3-2?<br/>RF-05"}
    I -- Sí --> J["Gana el jugador<br/>jugador = jugador + 1"]
    I -- No --> K["Gana la máquina<br/>máquina = máquina + 1<br/>RF-06"]
    H --> L[/"Mostrar resultado de la ronda y puntos<br/>RF-07 · CU-06"/]
    J --> L
    K --> L
    L --> M{"¿Jugar otra ronda?<br/>RF-08 · CU-07"}
    M -- Sí --> C
    M -- No --> N[/"Mostrar marcador final y ganador<br/>CU-08"/]
    N --> O(["Fin"])
```

## Leer y validar la jugada — interfaz.leer_jugada()

Imagen: [02_leer_jugada.png](02_leer_jugada.png)

```mermaid
flowchart TD
    A(["Inicio: leer_jugada(numero_ronda)"]) --> B[/"Pedir: Ronda N. Elige tu jugada (1, 2 o 3)"/]
    B --> C[/"Leer texto escrito por el jugador"/]
    C --> D{"¿El texto es un número entero?"}
    D -- No --> E[/"Mostrar: escribe solo el número 1, 2 o 3"/]
    E --> B
    D -- Sí --> F["jugada = convertir texto a entero"]
    F --> G{"¿jugada es 1, 2 o 3?"}
    G -- No --> H[/"Mostrar: ese número no es una jugada"/]
    H --> B
    G -- Sí --> I(["Devolver jugada (a)"])
```

## Generar la jugada de la máquina — generador.generar_jugada_maquina()

Imagen: [03_generar_jugada_maquina.png](03_generar_jugada_maquina.png)

```mermaid
flowchart TD
    A(["Inicio: generar_jugada_maquina()"]) --> B["b = número aleatorio entero entre 1 y 3<br/>(cada opción con probabilidad 1/3)"]
    B --> C["No se usa la jugada del jugador<br/>(RNF Equidad)"]
    C --> D(["Devolver b"])
```

## Determinar el resultado — reglas.determinar_resultado()

Imagen: [04_determinar_resultado.png](04_determinar_resultado.png)

```mermaid
flowchart TD
    A(["Inicio: determinar_resultado(a, b)"]) --> B{"¿a = b?"}
    B -- Sí --> C(["Devolver EMPATE<br/>RF-04"])
    B -- No --> D{"¿(a, b) está en<br/>(1, 3), (2, 1), (3, 2)?"}
    D -- Sí --> E(["Devolver GANA_JUGADOR<br/>RF-05"])
    D -- No --> F(["Devolver GANA_MAQUINA<br/>RF-06"])
```

## Actualizar el marcador — marcador.actualizar_marcador()

Imagen: [05_actualizar_marcador.png](05_actualizar_marcador.png)

```mermaid
flowchart TD
    A(["Inicio: actualizar_marcador(marcador, resultado)"]) --> B{"¿resultado = EMPATE?"}
    B -- Sí --> C["empates = empates + 1"]
    B -- No --> D{"¿resultado = GANA_JUGADOR?"}
    D -- Sí --> E["jugador = jugador + 1"]
    D -- No --> F{"¿resultado = GANA_MAQUINA?"}
    F -- Sí --> G["máquina = máquina + 1"]
    F -- No --> H(["Error: resultado desconocido"])
    C --> I(["Devolver marcador"])
    E --> I
    G --> I
```

## Otra ronda o fin del juego — control.jugar()

Imagen: [06_otra_ronda.png](06_otra_ronda.png)

```mermaid
flowchart TD
    A(["Inicio: jugar()"]) --> B["marcador = crear_marcador()<br/>numero_ronda = 1<br/>otra_ronda = verdadero"]
    B --> C{"¿otra_ronda?"}
    C -- Sí --> D["jugar_ronda(numero_ronda, marcador)<br/>CU-02: leer, generar, comparar,<br/>sumar punto y mostrar"]
    D --> E[/"Preguntar: ¿Jugar otra ronda? (s/n)"/]
    E --> F{"¿Respuesta es s o n?"}
    F -- No --> G[/"Mostrar: responde s o n"/]
    G --> E
    F -- s --> H["otra_ronda = verdadero"]
    F -- n --> I["otra_ronda = falso"]
    H --> J["numero_ronda = numero_ronda + 1"]
    I --> J
    J --> C
    C -- No --> K[/"Mostrar marcador final y ganador de la partida<br/>CU-08"/]
    K --> L(["Fin"])
```
