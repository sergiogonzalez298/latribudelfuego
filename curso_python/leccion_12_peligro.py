# ==================================================
#  LECCIÓN 12 - ¡PELIGRO! (un enemigo que persigue)
#  ⭐ Esta lección LA CONSTRUYES TÚ, fase a fase ⭐
# ==================================================
# Empezamos con el juego de la lección 11 YA MONTADO
# (con sus animaciones). Tu misión: ¡añadir un LEÓN! 🦁
#
#   FASE 1 - El león aparece en la sabana
#   FASE 2 - El león te persigue
#   FASE 3 - Sus patas se mueven al andar
#   FASE 4 - Si te pilla, ¡te roba una fruta!
#
# LA REGLA DE ORO de los enemigos: el león debe ser MÁS
# LENTO que tú (2 contra 4). Así puedes escapar... si no
# te despistas. Un enemigo más rápido que el jugador =
# juego imposible = juego aburrido.
#
# Recuerda: escribe una fase, dale a Play, haz la PRUEBA.
# Si te atascas: solucion_leccion_12.py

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

# ==================================================
#  FASE 1 (primera parte) - NACE EL LEÓN 🦁
# ==================================================
# Crea al león como un Actor más, lejos, en una esquina,
# y con su velocidad (¡más lento que tú!). Escribe debajo:
#
#    leon = Actor("leon")
#    leon.x = 750
#    leon.y = 450
#    VELOCIDAD_LEON = 2



# ==================================================
#  FASE 3 (primera parte) - SU CONTADOR DE PATAS
# ==================================================
# Como el contador de pasos del jugador, pero para el
# león. Escribe debajo:
#
#    contador_leon = 0



def draw():
    screen.blit("fondo", (0, 0))

    if frutas < META:
        fruta.draw()
    # --- FASE 1 (segunda parte) ---
    # Pinta aquí al león (antes que el jugador, para que
    # el jugador pase por delante):
    #
    #    leon.draw()
    #
    # PRUEBA: Play -> el león espera en su esquina.
    jugador.draw()

    screen.draw.text("Frutas: " + str(frutas) + " / " + str(META), (10, 10), color="black", fontsize=36)
    screen.draw.text("¡Cuidado con el león!", (10, 48), color="darkred", fontsize=26)

    if frutas >= META:
        screen.draw.text("¡HAS GANADO!", (240, 210), color="darkred", fontsize=70)


def update():
    # FASE 3: añade contador_leon a esta lista, así:
    #    global frutas, agachado, contador, lado, contador_leon
    global frutas, agachado, contador, lado

    # --- Todo esto ya lo construiste en la lección 11 ---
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

    # ==================================================
    #  FASE 2 - LA PERSECUCIÓN
    # ==================================================
    # En cada foto, el león da un pasito hacia ti. Te
    # regalamos las dos líneas de la x; las de la y las
    # escribes tú (son iguales pero con .y):
    #
    #    if leon.x < jugador.x:
    #        leon.x = leon.x + VELOCIDAD_LEON
    #    if leon.x > jugador.x:
    #        leon.x = leon.x - VELOCIDAD_LEON
    #
    # PRUEBA: Play -> el león viene a por ti... ¡pero
    # puedes escaparte porque eres más rápido!



    # ==================================================
    #  FASE 3 (segunda parte) - ¡QUE MUEVA LAS PATAS!
    # ==================================================
    # Igual que los pasos del jugador, pero el león nunca
    # se cansa: su contador avanza SIEMPRE. Escribe debajo:
    #
    #    contador_leon = contador_leon + 1
    #    if contador_leon == 20:
    #        contador_leon = 0
    #    if contador_leon < 10:
    #        leon.image = "leon_paso1"
    #    else:
    #        leon.image = "leon_paso2"
    #
    # (¿ya añadiste contador_leon a la lista global de arriba?)
    # PRUEBA: Play -> el león trota moviendo las patas.



    # ==================================================
    #  FASE 4 - ¡EL ROBO!
    # ==================================================
    # Si el león te toca, te roba una fruta (si tienes) y
    # vuelve corriendo a su esquina. Escribe debajo:
    #
    #    if leon.colliderect(jugador):
    #        if frutas > 0:
    #            frutas = frutas - 1
    #        leon.x = random.randint(600, 780)
    #        leon.y = random.randint(400, 480)
    #
    # PRUEBA: déjate pillar a propósito y mira el marcador.
    # Luego gana la partida sin que te pille. 🏆 ¡COMPLETADA!



# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala al final. ---
pgzrun.go()


# -----------------------------------------
#  TU TURNO 🎮  (cuando acabes las 4 fases)
# -----------------------------------------
# 1) ¿Demasiado fácil? Sube VELOCIDAD_LEON a 3.
#    ¿Imposible? Bájala a 1.
# 2) Haz que el león robe DOS frutas en vez de una.
# 3) Reto jefe: añade un SEGUNDO león (leon2 = Actor("leon")...).
#    Tendrás que crearlo, pintarlo, moverlo y mirar si te pilla.
# 4) Reto jefazo: ¿y si al lado de un árbol estuvieras a salvo?
#    Pista: un Actor("arbol") quieto y un if con colliderect
#    para que el león no te robe si estás tocándolo.
#
#  Estos trucos son los que lleva el león de juego/juego.py.
#  ¡Ya sabes construir enemigos! 🦁
