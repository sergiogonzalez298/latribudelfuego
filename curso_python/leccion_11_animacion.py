# ==================================================
#  LECCIÓN 11 - ¡QUE SE MUEVA! (animación)
#  ⭐ Esta lección LA CONSTRUYES TÚ, fase a fase ⭐
# ==================================================
# Empezamos con el juego de la lección 10 YA MONTADO
# (de regalo, con una meta de 10 frutas). Tu misión es
# darle VIDA con tres fases:
#
#   FASE 1 - Agacharse a coger la fruta
#   FASE 2 - Animar el caminar (¡pasos de verdad!)
#   FASE 3 - Mirar hacia donde caminas (el espejo)
#
# EL GRAN SECRETO DE LA ANIMACIÓN: el juego dibuja 60
# fotos por segundo. Si cambias el disfraz del muñeco
# (jugador.image = "otro_dibujo") en el momento justo,
# ¡parece que se mueve! Así funcionan los dibujos animados.
#
# Recuerda: escribe una fase, dale a Play, haz la PRUEBA.
# Si te atascas: solucion_leccion_11.py

import pgzrun
import random

WIDTH = 800
HEIGHT = 500

# --- El jugador (de la lección 10) ---
jugador = Actor("australopithecus")
jugador.x = 400
jugador.y = 300
VELOCIDAD = 4

# ==================================================
#  FASE 1 (primera parte) - LA CAJA DEL AGACHADO
# ==================================================
# Esta caja contará las fotos que le quedan agachado
# (0 significa "de pie"). Escribe debajo:
#
#    agachado = 0



# ==================================================
#  FASE 2 (primera parte) - LA CAJA CONTADORA
# ==================================================
# Para animar los pasos hace falta contar fotos (del 0
# al 19). Escribe debajo:
#
#    contador = 0



# ==================================================
#  FASE 3 (primera parte) - LA CAJA DEL ESPEJO
# ==================================================
# En la carpeta images hay dibujos gemelos que miran a la
# izquierda: acaban en _izq. Esta caja guarda el "apellido"
# que pegaremos al nombre del dibujo: "" mira a la derecha,
# "_izq" mira a la izquierda. Escribe debajo:
#
#    lado = ""



# --- La fruta (de la lección 10) ---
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
    # FASE 1: añade agachado a esta lista, así:
    #    global frutas, agachado
    # FASE 2: añade también contador · FASE 3: añade lado
    global frutas

    # ==================================================
    #  FASE 1 (segunda parte) - LA CUENTA ATRÁS
    # ==================================================
    # Escribe debajo de estas líneas (respeta las sangrías):
    #
    #    if agachado > 0:
    #        agachado = agachado - 1
    #        if agachado == 0:
    #            jugador.image = "australopithecus"
    #
    # Cada foto le quita 1 a la cuenta. Al llegar a 0...
    # ¡se pone otra vez el disfraz de estar de pie!



    # --- Moverse con las flechas (de la lección 10) ---
    # FASE 2 (segunda parte): escribe  andando = 0  justo
    # debajo de esta línea, y dentro de CADA uno de los
    # 4 ifs añade una línea que diga  andando = 1
    # (así el juego sabe si estás caminando o parado)
    #
    # FASE 3 (segunda parte): dentro del if de left añade
    #    lado = "_izq"
    # y dentro del if de right añade
    #    lado = ""
    if keyboard.left:
        jugador.x = jugador.x - VELOCIDAD
    if keyboard.right:
        jugador.x = jugador.x + VELOCIDAD
    if keyboard.up:
        jugador.y = jugador.y - VELOCIDAD
    if keyboard.down:
        jugador.y = jugador.y + VELOCIDAD

    # ==================================================
    #  FASE 2 (tercera parte) - ¡LOS PASOS!
    # ==================================================
    # Escribe debajo este bloque enterito. Qué hace: si está
    # andando, cuenta fotos; las 10 primeras toca el dibujo
    # paso1 y las 10 siguientes el paso2. Si está parado,
    # el disfraz normal de pie.
    #
    #    if agachado == 0:
    #        if andando == 1:
    #            contador = contador + 1
    #            if contador == 20:
    #                contador = 0
    #            if contador < 10:
    #                jugador.image = "australopithecus_paso1"
    #            else:
    #                jugador.image = "australopithecus_paso2"
    #        else:
    #            jugador.image = "australopithecus"
    #            contador = 0
    #
    # (el  if agachado == 0  de arriba del todo es para no
    #  cambiarle el disfraz mientras está agachado)
    # PRUEBA: Play -> ¡camina moviendo las piernas!



    # --- Coger la fruta (de la lección 10) ---
    # FASE 1 (tercera parte): añade DENTRO del if de abajo,
    # debajo de  frutas = frutas + 1 , estas dos líneas:
    #
    #            jugador.image = "australopithecus_agachado"
    #            agachado = 25
    #
    # PRUEBA: al coger una fruta se agacha un momento.
    # (¿Has visto que puede caminar agachado? Es gracioso...
    #  cuando hagas la fase 2 el disfraz se quedará bien.)
    if frutas < META:
        if jugador.colliderect(fruta):
            frutas = frutas + 1
            fruta.x = random.randint(40, 760)
            fruta.y = random.randint(190, 460)


# ==================================================
#  FASE 3 (tercera parte) - PEGAR EL APELLIDO
# ==================================================
# Último toque: busca en TU código las 5 líneas que cambian
# el disfraz y pégales el apellido  + lado  al final:
#
#    jugador.image = "australopithecus" + lado          (hay DOS)
#    jugador.image = "australopithecus_paso1" + lado
#    jugador.image = "australopithecus_paso2" + lado
#    jugador.image = "australopithecus_agachado" + lado
#
# PRUEBA: camina a la izquierda y a la derecha.
# ¡El australopithecus mira a donde va! 🏆 ¡LECCIÓN COMPLETADA!


# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala al final. ---
pgzrun.go()


# -----------------------------------------
#  TU TURNO 🎮  (cuando acabes las 3 fases)
# -----------------------------------------
# 1) Cambia el 25 de  agachado = 25  por 60.
#    ¡Ahora coger frutas da hasta cosita, de lo lento!
# 2) En los pasos, cambia los DOS 20 por 8 y el 10 por 4.
#    ¿Ves qué deprisa mueve las piernas?
# 3) Reto jefe: ¿sabrías hacer que MIENTRAS está agachado
#    tampoco pueda moverse? Pista: hay que meter lo de las
#    flechas dentro de un else del if agachado.
#
#  En la LECCIÓN 12 este juego se pone emocionante:
#  ¡aparece un león que te persigue! 🦁
