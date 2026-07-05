# ==================================================
#  SOLUCIÓN DE LA LECCIÓN 11 - ¡mírala solo si te atascas!
# ==================================================
# Así queda el juego cuando terminas las 3 fases de la
# lección 11. Compara tu código con este si algo falla.

import pgzrun
import random

WIDTH = 800
HEIGHT = 500

# --- El jugador ---
jugador = Actor("australopithecus")
jugador.x = 400
jugador.y = 300
VELOCIDAD = 4

# FASE 1: fotos que le quedan agachado (0 = de pie)
agachado = 0

# FASE 2: contador para la animación de andar (0 a 19)
contador = 0

# FASE 3: hacia dónde mira ("" = derecha, "_izq" = izquierda)
lado = ""

# --- La fruta ---
fruta = Actor("fruta")
fruta.x = random.randint(40, 760)
fruta.y = random.randint(190, 460)

frutas = 0
META = 10


def draw():
    screen.blit("fondo", (0, 0))

    if frutas < META:
        fruta.draw()
    jugador.draw()

    screen.draw.text("Frutas: " + str(frutas) + " / " + str(META), (10, 10), color="black", fontsize=36)

    if frutas >= META:
        screen.draw.text("¡HAS GANADO!", (240, 210), color="darkred", fontsize=70)


def update():
    global frutas, agachado, contador, lado

    # FASE 1: la cuenta atrás del agachado
    if agachado > 0:
        agachado = agachado - 1
        if agachado == 0:
            jugador.image = "australopithecus" + lado   # ¡se levanta!

    # Moverse con las flechas (FASE 2 añade los andando,
    # FASE 3 añade los lado)
    andando = 0
    if keyboard.left:
        jugador.x = jugador.x - VELOCIDAD
        andando = 1
        lado = "_izq"
    if keyboard.right:
        jugador.x = jugador.x + VELOCIDAD
        andando = 1
        lado = ""
    if keyboard.up:
        jugador.y = jugador.y - VELOCIDAD
        andando = 1
    if keyboard.down:
        jugador.y = jugador.y + VELOCIDAD
        andando = 1

    # FASE 2: la animación de andar
    if agachado == 0:              # si está agachado, no tocamos su dibujo
        if andando == 1:
            contador = contador + 1
            if contador == 20:
                contador = 0
            if contador < 10:
                jugador.image = "australopithecus_paso1" + lado
            else:
                jugador.image = "australopithecus_paso2" + lado
        else:
            jugador.image = "australopithecus" + lado
            contador = 0

    # Coger la fruta (FASE 1 añade el agacharse)
    if frutas < META:
        if jugador.colliderect(fruta):
            frutas = frutas + 1
            jugador.image = "australopithecus_agachado" + lado
            agachado = 25
            fruta.x = random.randint(40, 760)
            fruta.y = random.randint(190, 460)


# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala al final. ---
pgzrun.go()
