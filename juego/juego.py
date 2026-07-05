# ==================================================
#  EVOLUCIÓN 🦴 - ETAPA 1: AUSTRALOPITHECUS
# ==================================================
# ¡Esta es la PRIMERA VERSIÓN de nuestro juego de verdad!
#
# Eres un Australopithecus en la sabana de África.
# Muévete con las FLECHAS y recoge frutas 🍎 para la tribu.
# Cuando juntes 10 frutas... ¡trabajo completado!
#
# LOS DIBUJOS: están en la carpeta  images/  (son PNG).
# Pygame Zero los carga por su nombre, sin el ".png":
#   Actor("fruta")  busca  images/fruta.png
#
# LOS SONIDOS: igual, pero en la carpeta  sounds/  (son WAV).
#   sounds.fruta.play()  toca  sounds/fruta.wav
#
# CÓMO EJECUTARLO:
#   - Necesitas pgzero instalado (como en la lección 8).
#   - Pulsa el botón de Play. ¡Y a jugar!

import pgzrun        # enciende el motor del juego (¡no borrar!)
import random

WIDTH = 800          # ancho de la ventana
HEIGHT = 500         # alto de la ventana

# Al arrancar, una voz cuenta la historia (sounds/intro.wav).
# La fabricamos con crear_narracion, de la fábrica de sonidos
# de la lección 13 (¡el Mac sabe leer textos en voz alta!).
sounds.intro.play()

# --- Nuestro Australopithecus (un Actor es un dibujo que se mueve) ---
jugador = Actor("australopithecus")
jugador.x = 400
jugador.y = 300
VELOCIDAD = 4        # cuántos pasos da cada vez

# Contador para la animación de andar (va del 0 al 19):
# 10 fotos con el dibujo paso1 y 10 con el paso2 = ¡camina!
contador = 0

# Fotos que le quedan al jugador agachado cogiendo la fruta.
# 0 significa "de pie" (la animación 2 de la lección 11).
agachado = 0

# Hacia dónde mira: "" = derecha, "_izq" = izquierda.
# Es el "apellido" que pegamos al nombre del dibujo
# (los dibujos espejo acaban en _izq en la carpeta images).
lado = ""

# --- La fruta, en un sitio al azar de la hierba ---
fruta = Actor("fruta")
fruta.x = random.randint(40, 760)
fruta.y = random.randint(190, 460)

# --- El trabajo de esta etapa ---
frutas = 0
META = 10            # frutas que hay que recoger para completar el trabajo


# ==================================================
#  ÓRDENES PARA DIBUJAR (funciones, como en la lección 7)
# ==================================================

def dibujar_arbol(x, y):
    # Pinta una acacia con su esquina de arriba-izquierda en (x, y)
    screen.blit("arbol", (x, y))


def dibujar_marcador():
    # El HUD: lo que el jugador ve arriba a la izquierda
    screen.draw.text("Australopithecus", (10, 10), color="black", fontsize=36)
    screen.draw.text("Trabajo: recoger frutas para la tribu", (10, 45), color="black", fontsize=24)
    screen.draw.text("Frutas: " + str(frutas) + " / " + str(META), (10, 72), color="black", fontsize=28)
    # La barra de progreso: se llena 20 puntitos por cada fruta
    screen.draw.rect(Rect((10, 105), (200, 20)), "black")
    screen.draw.filled_rect(Rect((10, 105), (frutas * 20, 20)), "green")


# ==================================================
#  EL JUEGO (draw y update, como en la lección 8)
# ==================================================

def draw():
    screen.blit("fondo", (0, 0))     # la sabana entera, de un dibujo
    dibujar_arbol(80, 110)
    dibujar_arbol(540, 90)
    dibujar_arbol(300, 170)

    if frutas < META:
        fruta.draw()
    jugador.draw()
    dibujar_marcador()

    if frutas >= META:
        # ¡Trabajo completado! Mensaje de victoria de esta etapa
        screen.draw.text("¡TRABAJO COMPLETADO!", (170, 200), color="darkred", fontsize=60)
        screen.draw.text("Tus manos quedan libres... ¡listo para EVOLUCIONAR!", (140, 270), color="black", fontsize=30)


def update():
    global frutas, contador, agachado, lado

    if agachado > 0:
        # Está agachado cogiendo la fruta: no se puede mover
        agachado = agachado - 1
        if agachado == 0:
            jugador.image = "australopithecus" + lado   # ¡se levanta!
    else:
        # Mover con las flechas (y apuntar si está andando)
        andando = 0
        if keyboard.left:
            jugador.x = jugador.x - VELOCIDAD
            andando = 1
            lado = "_izq"        # ahora mira a la izquierda
        if keyboard.right:
            jugador.x = jugador.x + VELOCIDAD
            andando = 1
            lado = ""            # ahora mira a la derecha
        if keyboard.up:
            jugador.y = jugador.y - VELOCIDAD
            andando = 1
        if keyboard.down:
            jugador.y = jugador.y + VELOCIDAD
            andando = 1

        # La animación de andar: alternar los dos dibujos de pasos
        # (la animación 1 de la lección 11)
        if andando == 1:
            contador = contador + 1
            if contador == 20:
                contador = 0
            if contador < 10:
                jugador.image = "australopithecus_paso1" + lado
            else:
                jugador.image = "australopithecus_paso2" + lado
        else:
            jugador.image = "australopithecus" + lado   # quieto = de pie
            contador = 0

    # Que no se escape de la sabana (los bordes de la ventana)
    if jugador.x < 25:
        jugador.x = 25
    if jugador.x > 775:
        jugador.x = 775
    if jugador.y < 190:
        jugador.y = 190       # más arriba está el cielo, ¡no volamos!
    if jugador.y > 465:
        jugador.y = 465

    # ¿Ha tocado la fruta? (solo si el trabajo no está terminado)
    if frutas < META:
        if jugador.colliderect(fruta):       # ¿chocan los dos dibujos?
            frutas = frutas + 1                    # ¡una fruta más!
            jugador.image = "australopithecus_agachado" + lado
            agachado = 25                          # se agacha a cogerla un momento
            if frutas == META:
                sounds.trabajo.play()              # ¡fanfarria de victoria!
            else:
                sounds.fruta.play()                # ñam ñam
            fruta.x = random.randint(40, 760)      # fruta nueva en otro sitio
            fruta.y = random.randint(190, 460)


# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala siempre al final. ---
pgzrun.go()


# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Cambia VELOCIDAD a 7. ¿Se nota al correr?
# 2) Cambia META a 5 para completar el trabajo antes.
# 3) Planta más árboles: añade otro  dibujar_arbol(x, y)
#    dentro de draw() con los números que quieras.
# 4) Reto jefe: abre la carpeta  images/  y mira los dibujos.
#    Si haces tu propio dibujo (por ejemplo con Paintbrush o
#    piskelapp.com) y lo guardas ahí como  fruta.png,
#    ¡el juego usará TU fruta!
# 5) Reto jefazo: ¡graba tu propia voz diciendo "ÑAM"!
#    (con la app Notas de Voz), guárdala en la carpeta
#    sounds/ como  fruta.wav  y el juego sonará con TU voz.
#
#  PRÓXIMO PASO del juego: añadir los 3 trabajos de la
#  etapa (mirar por encima de la hierba, recoger frutas
#  y sacar termitas con un palito). ¡Poco a poco!
