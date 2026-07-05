# ==================================================
#  SOLUCIÓN DE LA LECCIÓN 12 - ¡mírala solo si te atascas!
# ==================================================
# Así queda el juego cuando terminas las 4 fases de la
# lección 12. Compara tu código con este si algo falla.

import pgzrun
import random

WIDTH = 800
HEIGHT = 500

# --- El jugador (terminado en la lección 11) ---
jugador = Actor("australopithecus")
jugador.x = 400
jugador.y = 300
VELOCIDAD = 4
agachado = 0
contador = 0
lado = ""

# --- La fruta ---
fruta = Actor("fruta")
fruta.x = random.randint(40, 760)
fruta.y = random.randint(190, 460)

frutas = 0
META = 10

# FASE 1: ¡el león! Empieza lejos, en una esquina
leon = Actor("leon")
leon.x = 750
leon.y = 450
VELOCIDAD_LEON = 2       # más lento que tú (¡regla de oro!)

# FASE 3: contador para animar sus patas
contador_leon = 0


def draw():
    screen.blit("fondo", (0, 0))

    if frutas < META:
        fruta.draw()
    leon.draw()          # FASE 1: pintar al león
    jugador.draw()

    screen.draw.text("Frutas: " + str(frutas) + " / " + str(META), (10, 10), color="black", fontsize=36)
    screen.draw.text("¡Cuidado con el león!", (10, 48), color="darkred", fontsize=26)

    if frutas >= META:
        screen.draw.text("¡HAS GANADO!", (240, 210), color="darkred", fontsize=70)


def update():
    global frutas, agachado, contador, lado, contador_leon

    # --- Todo esto viene de la lección 11 ---
    if agachado > 0:
        agachado = agachado - 1
        if agachado == 0:
            jugador.image = "australopithecus" + lado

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

    if agachado == 0:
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

    if frutas < META:
        if jugador.colliderect(fruta):
            frutas = frutas + 1
            jugador.image = "australopithecus_agachado" + lado
            agachado = 25
            fruta.x = random.randint(40, 760)
            fruta.y = random.randint(190, 460)

    # --- FASE 2: el león te persigue ---
    if leon.x < jugador.x:
        leon.x = leon.x + VELOCIDAD_LEON
    if leon.x > jugador.x:
        leon.x = leon.x - VELOCIDAD_LEON
    if leon.y < jugador.y:
        leon.y = leon.y + VELOCIDAD_LEON
    if leon.y > jugador.y:
        leon.y = leon.y - VELOCIDAD_LEON

    # --- FASE 3: sus patas se alternan siempre ---
    contador_leon = contador_leon + 1
    if contador_leon == 20:
        contador_leon = 0
    if contador_leon < 10:
        leon.image = "leon_paso1"
    else:
        leon.image = "leon_paso2"

    # --- FASE 4: si te pilla, te roba una fruta ---
    if leon.colliderect(jugador):
        if frutas > 0:
            frutas = frutas - 1
        leon.x = random.randint(600, 780)
        leon.y = random.randint(400, 480)


# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala al final. ---
pgzrun.go()
