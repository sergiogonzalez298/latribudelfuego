# ==================================================
#  EVOLUCIÓN 🦴 - ETAPA 1: AUSTRALOPITHECUS
# ==================================================
# ¡Esta es la PRIMERA VERSIÓN de nuestro juego de verdad!
#
# Eres un Australopithecus en la sabana de África.
# Muévete con las FLECHAS y recoge frutas 🍎 para la tribu.
# Cuando juntes 10 frutas... ¡trabajo completado!
#
# ¡CUIDADO! Un león 🦁 ronda por la sabana (lección 12).
# Si te pilla, te roba una fruta. Pero tienes un truco:
# los Australopithecus trepan MUY bien. Acércate a un
# árbol, pulsa ESPACIO ¡y a las ramas! Ahí arriba el
# león no te alcanza y se vuelve aburrido a su rincón.
# Para bajar del árbol, pulsa la flecha de ABAJO.
#
# Y si el león te pilla en el suelo... ¡PELEA! Todo se
# tapa con una nube de polvo con puños, garras y estrellas,
# como en los dibujos animados. Cuando el polvo se despeja,
# el león escapa corriendo con tu fruta.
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

# ¿Está subido a un árbol?  0 = en el suelo, 1 = trepado.
en_arbol = 0

# --- Los árboles (antes eran solo dibujos, ahora son Actores) ---
# Los convertimos en Actores para poder preguntar si el
# jugador los está tocando con colliderect (lección 10).
arbol1 = Actor("arbol")
arbol1.topleft = (80, 110)      # topleft = su esquina de arriba-izquierda
arbol2 = Actor("arbol")
arbol2.topleft = (540, 90)
arbol3 = Actor("arbol")
arbol3.topleft = (300, 170)

# --- La fruta, en un sitio al azar de la hierba ---
fruta = Actor("fruta")
fruta.x = random.randint(40, 760)
fruta.y = random.randint(190, 460)

# --- El león (¡el peligro de la lección 12!) ---
leon = Actor("leon")
RINCON_X = 750       # el rincón donde descansa el león
RINCON_Y = 450
leon.x = RINCON_X
leon.y = RINCON_Y
VELOCIDAD_LEON = 1   # más lento que tú (¡regla de oro!)
contador_leon = 0    # para animar sus patas

# --- La nube de pelea (¡como en los dibujos animados!) ---
# Mientras dura la pelea no se ve ni al mono ni al león:
# solo la nube, que cambia de dibujo muy deprisa y tiembla.
nube = Actor("pelea1")
pelea = 0            # fotos que le quedan a la pelea (0 = no hay pelea)
contador_nube = 0    # para alternar los dos dibujos de la nube

# --- El trabajo de esta etapa ---
frutas = 0
META = 10            # frutas que hay que recoger para completar el trabajo


# ==================================================
#  ÓRDENES PARA DIBUJAR (funciones, como en la lección 7)
# ==================================================

def dibujar_marcador():
    # El HUD: lo que el jugador ve arriba a la izquierda
    screen.draw.text("Australopithecus", (10, 10), color="black", fontsize=36)
    screen.draw.text("Trabajo: recoger frutas para la tribu", (10, 45), color="black", fontsize=24)
    screen.draw.text("Frutas: " + str(frutas) + " / " + str(META), (10, 72), color="black", fontsize=28)
    # La barra de progreso: se llena 20 puntitos por cada fruta
    screen.draw.rect(Rect((10, 105), (200, 20)), "black")
    screen.draw.filled_rect(Rect((10, 105), (frutas * 20, 20)), "green")
    # La pista para escapar del león
    screen.draw.text("¡Cuidado con el león! Trepa a un árbol con ESPACIO", (10, 130), color="darkred", fontsize=22)


# ==================================================
#  EL JUEGO (draw y update, como en la lección 8)
# ==================================================

def draw():
    screen.blit("fondo", (0, 0))     # la sabana entera, de un dibujo
    arbol1.draw()
    arbol2.draw()
    arbol3.draw()

    if frutas < META:
        fruta.draw()

    if pelea > 0:
        nube.draw()      # ¡la nube de pelea lo tapa todo!
    else:
        leon.draw()
        jugador.draw()   # el jugador el último: se ve encima del árbol
    dibujar_marcador()

    if frutas >= META:
        # ¡Trabajo completado! Mensaje de victoria de esta etapa
        screen.draw.text("¡TRABAJO COMPLETADO!", (170, 200), color="darkred", fontsize=60)
        screen.draw.text("Tus manos quedan libres... ¡listo para EVOLUCIONAR!", (140, 270), color="black", fontsize=30)


def update():
    # El corazón del juego late 60 veces por segundo.
    # Si hay una pelea, solo movemos la nube de pelea.
    # Si no, el juego funciona normal (¡funciones, lección 7!).
    if pelea > 0:
        actualizar_pelea()
    else:
        actualizar_juego()


def actualizar_pelea():
    global pelea, contador_nube, frutas, agachado

    pelea = pelea - 1

    # La nube tiembla como un flan (¡se están zurrando ahí dentro!)
    nube.x = nube.x + random.randint(-3, 3)
    nube.y = nube.y + random.randint(-2, 2)

    # Y cambia de dibujo muy deprisa: 4 fotos de cada uno
    # (como la animación de andar, pero mucho más rápida)
    contador_nube = contador_nube + 1
    if contador_nube == 8:
        contador_nube = 0
    if contador_nube < 4:
        nube.image = "pelea1"
    else:
        nube.image = "pelea2"

    if pelea == 0:
        # Se despeja el polvo... ¡el león escapa con tu fruta!
        if frutas > 0:
            frutas = frutas - 1
        leon.x = random.randint(600, 780)
        leon.y = random.randint(400, 480)
        # Y tú te quedas un momento en el suelo, mareado
        jugador.image = "australopithecus_agachado" + lado
        agachado = 25


def actualizar_juego():
    global frutas, contador, agachado, lado, en_arbol, contador_leon, pelea

    if agachado > 0:
        # Está agachado cogiendo la fruta: no se puede mover
        agachado = agachado - 1
        if agachado == 0:
            jugador.image = "australopithecus" + lado   # ¡se levanta!
    else:
        if en_arbol == 1:
            # ------ SUBIDO AL ÁRBOL ------
            # Aquí arriba estás a salvo: el león no trepa.
            jugador.image = "australopithecus" + lado
            contador = 0
            if keyboard.down:
                en_arbol = 0                  # ¡abajo!
                jugador.y = jugador.y + 80    # salta al suelo
        else:
            # ------ EN EL SUELO ------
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

            # ¿Quiere trepar? Hay que estar TOCANDO un árbol
            # y pulsar ESPACIO (¡como un mono de verdad!)
            if keyboard.space:
                if jugador.colliderect(arbol1):
                    en_arbol = 1
                    jugador.x = arbol1.x          # se coloca en la copa
                    jugador.y = arbol1.y - 40
                if jugador.colliderect(arbol2):
                    en_arbol = 1
                    jugador.x = arbol2.x
                    jugador.y = arbol2.y - 40
                if jugador.colliderect(arbol3):
                    en_arbol = 1
                    jugador.x = arbol3.x
                    jugador.y = arbol3.y - 40

    # Que no se escape de la sabana (los bordes de la ventana).
    # Solo si está en el suelo: en el árbol está más arriba y no pasa nada.
    if en_arbol == 0:
        if jugador.x < 25:
            jugador.x = 25
        if jugador.x > 775:
            jugador.x = 775
        if jugador.y < 190:
            jugador.y = 190       # más arriba está el cielo, ¡no volamos!
        if jugador.y > 465:
            jugador.y = 465

    # ¿Ha tocado la fruta? (solo en el suelo y si el trabajo no está terminado)
    if frutas < META:
        if en_arbol == 0:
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

    # ------ EL LEÓN (la persecución de la lección 12) ------
    # ¿A dónde quiere ir el león? Normalmente, ¡a por ti!
    objetivo_x = jugador.x
    objetivo_y = jugador.y
    if en_arbol == 1:
        # Estás en el árbol: se aburre y vuelve a su rincón
        objetivo_x = RINCON_X
        objetivo_y = RINCON_Y
    if frutas >= META:
        # Trabajo terminado: el león te deja en paz
        objetivo_x = RINCON_X
        objetivo_y = RINCON_Y

    # Camina paso a paso hacia su objetivo
    if leon.x < objetivo_x:
        leon.x = leon.x + VELOCIDAD_LEON
    if leon.x > objetivo_x:
        leon.x = leon.x - VELOCIDAD_LEON
    if leon.y < objetivo_y:
        leon.y = leon.y + VELOCIDAD_LEON
    if leon.y > objetivo_y:
        leon.y = leon.y - VELOCIDAD_LEON

    # Sus patas se alternan siempre (nunca se queda quieto del todo)
    contador_leon = contador_leon + 1
    if contador_leon == 20:
        contador_leon = 0
    if contador_leon < 10:
        leon.image = "leon_paso1"
    else:
        leon.image = "leon_paso2"

    # Si te pilla en el suelo... ¡PELEA de dibujos animados! 😱
    if en_arbol == 0:
        if frutas < META:
            if leon.colliderect(jugador):
                sounds.leon.play()   # ¡rugido del león!
                pelea = 60           # la nube dura 1 segundo (60 fotos)
                nube.x = jugador.x   # la nube aparece justo donde estás
                nube.y = jugador.y


# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala siempre al final. ---
pgzrun.go()


# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Cambia VELOCIDAD_LEON a 3. ¿Da más miedo? ¿Y a 1?
# 2) Haz que el león robe 2 frutas cada vez que te pilla.
#    (Pista: busca  frutas = frutas - 1  y piensa...)
# 3) Planta un cuarto árbol para tener más escondites:
#    copia las 2 líneas de arbol3, cámbialas por arbol4,
#    dale otro topleft, dibújalo en draw()... ¡y no te
#    olvides de dejarle trepar en update()!
# 4) ¿Peleas más largas? Busca  pelea = 60  y prueba 120.
#    ¿Y si haces que la nube tiemble más fuerte? (Pista:
#    los números de random.randint en actualizar_pelea.)
# 5) Reto jefazo: abre la carpeta  images/  y haz tu propio
#    dibujo (con Paintbrush o piskelapp.com). Si lo guardas
#    como  fruta.png,  ¡el juego usará TU fruta!
