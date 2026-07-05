# Arquitectura del juego "Evolución" 🦴🐒🔥🏹🧑‍🌾

Este documento explica **cómo organizar los archivos del juego** cuando crezca.
Está pensado para el padre, pero con analogías que se pueden contar a los niños.

## La idea en una frase

> Un archivo **jefe** que manda (el bucle del juego) y varios archivos
> **ayudantes** que saben hacer una sola cosa cada uno.

Para los niños: la tribu no vive toda en una cueva. Hay una cueva para dormir,
otra para las herramientas y otra para la comida. Cada archivo es una cueva.

## Estructura recomendada

```
juego/
├── juego.py          <- EL JEFE: draw(), update(), pgzrun.go(). Se ejecuta ESTE.
├── especies.py       <- Los DATOS de las 5 especies (nombres, colores, velocidad...)
├── trabajos.py       <- Las misiones de cada etapa y cuándo se completan
├── dibujos.py        <- Funciones que dibujan cosas (jugador, comida, barra de progreso)
├── images/           <- Sprites PNG (se cargan con Actor("nombre"))
└── sounds/           <- Efectos y narraciones WAV (se tocan con sounds.nombre.play())
```

Qué vive en cada archivo:

| Archivo | Qué contiene | Regla para saber si algo va aquí |
|---|---|---|
| `juego.py` | Variables del jugador, `draw()`, `update()`, teclado | "¿Es el bucle del juego?" |
| `especies.py` | Listas con datos: `NOMBRES`, `COLORES`, `MUNDOS`... | "¿Es un dato que no cambia jugando?" |
| `trabajos.py` | Funciones tipo `trabajo_completado(puntos)` | "¿Es una regla del juego?" |
| `dibujos.py` | Funciones tipo `dibujar_jugador(screen, x, y, tamaño)` | "¿Pinta algo en pantalla?" |

## Por qué esta arquitectura y no otra

Para un juego "de verdad" se usarían clases, escenas, o un patrón
entidad-componente. **Aquí no**, y es una decisión consciente:

1. **Los niños solo conocen variables, listas, `if`, `for` y funciones.**
   La arquitectura debe usar exactamente eso: módulos con funciones y listas.
2. **Módulos con funciones ya enseñan lo importante**: separar responsabilidades,
   nombrar bien las cosas y reutilizar código. Es la misma lección que las
   clases, sin la sintaxis nueva.
3. **Cada archivo se puede leer entero en 5 minutos.** Ese es el límite real:
   cuando un archivo ya no se lee de una sentada, se parte en dos.
4. **Permite trabajar en paralelo**: un niño toca `dibujos.py` mientras el
   padre toca `trabajos.py`, y los conflictos de git son mínimos.

## Cómo crece el juego con esta arquitectura

Sigue la hoja de ruta de CLAUDE.md sin reorganizar nada:

- **Paso 1-3** (una especie, trabajos, evolución): todo cabe en `juego.py`.
  No crear archivos "por si acaso".
- **Paso 4** (segunda especie): es el momento de sacar `especies.py`,
  porque los datos duplicados empiezan a molestar.
- **Paso 5** (más especies): sacar `trabajos.py` y `dibujos.py` cuando
  `juego.py` supere ~150 líneas.
- **Pantalla final**: una función `dibujar_final(screen)` en `dibujos.py`
  y un `if` en `draw()`. No hace falta un gestor de escenas: con un
  `estado = "jugando"` / `"final"` y un `if` basta.

Regla de oro: **partir un archivo solo cuando duela no hacerlo**, nunca antes.

## Sonido y narración

Regla central: **el juego solo REPRODUCE sonidos; nunca los fabrica al arrancar.**
Los WAV son un recurso más, como los PNG.

- **Dónde viven**: `juego/sounds/`. Pygame Zero los toca por nombre:
  `sounds.fruta.play()` → `sounds/fruta.wav`. Una línea; no hace falta
  ningún módulo `sonidos.py`.
- **Cómo se fabrican**: con `curso_python/fabrica_de_sonidos.py`
  (lección 13), que tiene tres órdenes: `crear_nota` (efectos),
  `crear_melodia` (fanfarrias) y `crear_narracion` (voz del Mac vía
  `say`, sin pasar por la Terminal). Se fabrican una vez y el WAV
  resultante se copia a `juego/sounds/`.
- **Por qué así**: el juego arranca rápido, funciona aunque cambie de
  ordenador (los WAV ya están hechos; `crear_narracion` solo funciona
  en Mac), y los niños pueden sustituir cualquier WAV por una grabación
  suya sin tocar código.
- **Convención de nombres para las 5 etapas**: una narración por especie,
  `intro_australopithecus.wav`, `intro_habilis.wav`, etc. Al evolucionar,
  el jefe reproduce la de la nueva etapa (un `if` + un `play()`).
  Efectos compartidos entre etapas (fruta, trabajo completado) mantienen
  nombre único: `fruta.wav`, `trabajo.wav`.

## ⚠️ La trampa de Pygame Zero con varios archivos

Pygame Zero regala `screen`, `keyboard` y compañía **solo al archivo
principal** (el que arranca con `pgzrun.go()`). Los archivos ayudantes
NO las ven. Dos soluciones sencillas:

1. **Pasar `screen` como ingrediente** (la recomendada, y encima enseña
   qué son los parámetros):

   ```python
   # en dibujos.py
   def dibujar_jugador(screen, x, y, tamaño):
       screen.draw.filled_circle((x, y), tamaño, "green")

   # en juego.py, dentro de draw()
   dibujos.dibujar_jugador(screen, jugador_x, jugador_y, tamaño)
   ```

2. Para `Actor` en un archivo ayudante, importarlo explícitamente:

   ```python
   from pgzero.builtins import Actor
   ```

Explicación para los niños: "el jefe tiene la pizarra (`screen`);
si un ayudante quiere pintar, el jefe se la tiene que prestar".

## Qué NO hacer (aunque tiente)

- ❌ Clases y objetos — todavía no las han visto.
- ❌ Un archivo por especie (`australopithecus.py`, `habilis.py`...) —
  serían 5 archivos casi iguales; mejor listas en `especies.py`.
- ❌ Carpetas dentro de carpetas (`juego/logica/reglas/...`) — un solo
  nivel es suficiente para este tamaño.
- ❌ Archivos de configuración, JSON, etc. — los datos en Python plano
  se leen y se tocan mejor.

## Requisito previo

Antes de partir el juego en archivos, los niños deben haber hecho la
**Lección 9** (`curso_python/leccion_9_varios_archivos.py`), donde
aprenden `import` con sus propios archivos usando
`caja_de_herramientas.py`.
