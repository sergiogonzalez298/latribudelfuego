# CLAUDE.md — Proyecto "Evolución" 🦴🐒🔥🏹🧑‍🌾

Este archivo guía a Claude Code cuando trabaje en este proyecto. Léelo antes de proponer cambios.

## Qué es este proyecto

Un proyecto **familiar y educativo**: un padre y sus hijos (6-9 años) aprenden a programar en
**Python** y, a la vez, construyen juntos un **juego 2D** sobre la evolución humana, desde los
primeros homínidos hasta el *Homo sapiens*.

Hay dos partes:
1. **Un mini-curso de Python** (8 lecciones) que enseña las bases paso a paso.
2. **El juego de la evolución**, que se irá construyendo poco a poco reutilizando lo aprendido.

> El objetivo no es solo que el juego funcione: es que los NIÑOS entiendan y puedan modificar
> el código. La claridad y la sencillez están por encima de la elegancia técnica.

## Quién lo usa

- **Los niños (6-9 años):** escriben y modifican el código. Leen español, no inglés.
- **El padre:** acompaña, revisa y colabora en remoto.

## Estructura del proyecto

```
latribudelfuego/              <- raíz del proyecto
├── CLAUDE.md                 <- este archivo
├── curso_python/             <- las 13 lecciones (.py) que se abren en Thonny
│   ├── leccion_1_hola.py        (print)
│   ├── leccion_2_cajas.py       (variables)
│   ├── leccion_3_preguntas.py   (input)
│   ├── leccion_4_dibujar.py     (turtle)
│   ├── leccion_5_repetir.py     (bucle for)
│   ├── leccion_6_decisiones.py  (if)
│   ├── leccion_7_ordenes.py     (funciones)
│   ├── repaso_lecciones_1_a_7.py  (prueba de repaso: todo lo anterior junto)
│   ├── leccion_8_juego.py       (Pygame Zero: primera pieza del juego)
│   ├── leccion_9_varios_archivos.py  (arquitectura e import de archivos propios)
│   ├── caja_de_herramientas.py  (archivo ayudante que importa la lección 9)
│   ├── leccion_10_imagenes.py   (POR FASES: sprites PNG, Actor, blit, colliderect)
│   ├── leccion_11_animacion.py  (POR FASES: animar andar, agacharse y el espejo)
│   ├── leccion_12_peligro.py    (POR FASES: el león que persigue y roba frutas)
│   ├── solucion_leccion_10.py   (soluciones de las lecciones por fases:
│   ├── solucion_leccion_11.py    los niños las miran solo si se atascan)
│   ├── solucion_leccion_12.py
│   ├── leccion_13_sonidos.py    (teclado musical: crear y tocar sonidos)
│   ├── fabrica_de_sonidos.py    (archivo ayudante que fabrica los WAV)
│   ├── images/               <- sprites que usan las lecciones 10 a 12
│   └── sounds/               <- sonidos de la lección 13 (intro.wav = voz narradora)
├── diseno/                   <- documentos de referencia
│   ├── Mini-curso_Python_para_ninos.docx
│   ├── Juego_Evolucion_Guion_y_Diseno.docx   (el "guion" del juego)
│   ├── Chuleta_Imports_Python.docx
│   └── arquitectura_del_juego.md  (cómo organizar los archivos del juego)
└── juego/                    <- el juego completo, construido paso a paso
    ├── juego.py              <- etapa 1 jugable: Australopithecus recoge frutas
    ├── images/               <- sprites PNG (fondo, arbol, australopithecus, fruta...)
    └── sounds/               <- efectos WAV (fruta = ñam, trabajo = fanfarria)
```

## Stack técnico

- **Python 3.12+**
- **Thonny** como editor (los niños ejecutan con el botón verde de Play).
- **turtle** (viene con Python) para las lecciones de dibujo.
- **Pygame Zero** (`pgzero`) para el juego. Se instala desde Thonny:
  Herramientas ▸ Gestionar paquetes ▸ buscar `pgzero` ▸ Instalar.
- Sin frameworks ni build. Todo debe ejecutarse con "abrir archivo y darle a Play".

## Cómo ejecutar

- Lecciones normales: abrir el `.py` en Thonny y pulsar Play.
- Lección 8 / juego (Pygame Zero): necesita `pgzero` instalado. El archivo incluye
  `import pgzrun` al principio y `pgzrun.go()` al final para que arranque con el botón Play.
  **No borrar esas dos líneas.**

## Convenciones de código (IMPORTANTES)

Cuando escribas o edites código en este proyecto:

1. **Todo en español**: nombres de variables, comentarios y textos en pantalla.
   Ej.: `jugador_x`, `puntos`, `tamaño`, `comida_x`.
2. **Comentarios sencillos y abundantes**, dirigidos a un niño. Explica el "porqué", no solo el "qué".
3. **Mantén el nivel bajo a propósito.** Usa solo conceptos ya vistos en el curso:
   variables, `input`, `print`, `if/else`, bucles `for`, funciones sencillas, y lo básico de
   Pygame Zero (`draw`, `update`, `keyboard`, `screen`, `Actor`).
   Evita: clases, comprehensions, decoradores, async, type hints, f-strings complejas,
   o cualquier truco "avanzado" que un niño de 6-9 no pueda leer.
4. **Nada de dependencias nuevas** salvo que se pida. El proyecto vive con Python + pgzero.
5. **Cambios pequeños y explicados.** Al terminar, explica en lenguaje muy simple qué cambiaste,
   como si se lo contaras a los niños.
6. **Conserva el estilo de las lecciones**: cabecera con el título de la lección y, al final,
   un bloque `# TU TURNO 🎮` con 2-3 retos para que los niños modifiquen el código.
   Las lecciones de juego (10-12) son **POR FASES**: los niños escriben el código siguiendo
   instrucciones numeradas (FASE 1, FASE 2...), cada una con su receta exacta y una PRUEBA
   para comprobar en el Play. Cada lección por fases tiene su `solucion_leccion_N.py` al lado
   (solo para desatascarse). Las lecciones nuevas de juego deben seguir este formato.
7. Prefiere formas dibujadas (círculos, rectángulos) o sprites PNG simples. Sin arte complejo.

## El juego: diseño en una frase

Empiezas como homínido primitivo y **evolucionas completando trabajos/misiones** (recoger comida,
fabricar herramientas, dominar el fuego, cazar en equipo, crear arte...). Cada set de trabajos
completado te sube de especie. Las 5 etapas:

| Etapa | Especie | Mundo | Mejora que desbloquea |
|-------|---------|-------|-----------------------|
| 1 | Australopithecus | Sabana | Caminar erguido (manos libres) |
| 2 | Homo habilis | Orilla del río | Primeras herramientas de piedra |
| 3 | Homo erectus | Cuevas / migración | Dominar el fuego y cocinar |
| 4 | Neandertal | Europa helada | Ropa y caza en equipo |
| 5 | Homo sapiens | Cuevas con arte → aldea | Lenguaje, arte y agricultura |

Se gana al fundar la primera aldea como *Homo sapiens*.
El diseño completo (mundos, trabajos por especie, HUD) está en
`diseno/Juego_Evolucion_Guion_y_Diseno.docx`.

## Hoja de ruta (construir el juego por pasos)

1. Una especie (Australopithecus) que se mueve y recoge frutas. (Casi la Lección 8.)
2. Añadir los 3 trabajos por nivel y una barra de progreso.
3. Al completar los trabajos: cambiar dibujo y texto a la siguiente especie.
4. Segunda especie completa (Homo habilis) con su mundo y trabajos.
5. Repetir para las demás especies, una cada semana.
6. Pantalla final "¡Has fundado la aldea!".

Trabaja de un paso cada vez; cada paso debe quedar jugable antes de pasar al siguiente.

## Notas

- Todavía **no hay repositorio git**. Si el padre lo pide, se puede inicializar para colaborar
  en familia (GitHub + GitHub Desktop; regla: "pull antes de empezar, push al terminar").
- Los `.py` de `curso_python/` a veces los editan los niños (¡bien!). No revertir sus cambios
  ni "corregir" su estilo salvo que lo pidan; si acaso, sugerir con cariño.
- Al añadir gráficos, guardar los PNG en `juego/images/` y cargarlos con `Actor("nombre")`.
