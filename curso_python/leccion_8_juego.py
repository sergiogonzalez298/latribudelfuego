# ==================================================
#  LECCIÓN 8 - ¡NUESTRO PRIMER JUEGO! (Pygame Zero)
# ==================================================
# Esta es la PRIMERA PIEZA del juego de la evolución humana.
# Mueve al personaje con las FLECHAS y recoge la comida 🍖.
# Cada comida te hace EVOLUcionar (¡y crecer!).
#
# CÓMO EJECUTARLO (es distinto a las otras lecciones):
#   1) Instala Pygame Zero una sola vez. En Thonny:
#      menú  Herramientas > Gestionar paquetes > buscar "pgzero" > Instalar
#   2) Pulsa el botón verde de Play para jugar.
#
# No necesitas dibujos ni imágenes: lo pintamos con formas.

import pgzrun        # enciende el "motor" del juego (crea screen, keyboard, etc.)
import random

WIDTH = 600          # ancho de la ventana
HEIGHT = 400         # alto de la ventana

# --- Nuestro personaje (empieza siendo muy pequeño) ---
jugador_x = 300
jugador_y = 200
tamaño = 15
puntos = 0

# --- La comida, en un sitio al azar ---
comida_x = random.randint(20, 580)
comida_y = random.randint(20, 380)

# Los niveles de la evolución según los puntos
NIVELES = ["Célula", "Pez", "Mono", "Cavernícola", "Humano"]


def nivel_actual():
    # Cada 3 puntos subimos de nivel (sin pasarnos de la lista)
    n = puntos // 3
    if n > 4:
        n = 4
    return NIVELES[n]


def draw():
    screen.fill("skyblue")                       # fondo del cielo
    screen.draw.filled_circle((comida_x, comida_y), 10, "red")    # comida
    screen.draw.filled_circle((jugador_x, jugador_y), tamaño, "green")  # personaje
    screen.draw.text("Puntos: " + str(puntos), (10, 10), color="black", fontsize=30)
    screen.draw.text("Eres un: " + nivel_actual(), (10, 40), color="black", fontsize=30)


def update():
    global jugador_x, jugador_y, comida_x, comida_y, puntos, tamaño

    # Mover con las flechas del teclado
    if keyboard.left:
        jugador_x = jugador_x - 4
    if keyboard.right:
        jugador_x = jugador_x + 4
    if keyboard.up:
        jugador_y = jugador_y - 4
    if keyboard.down:
        jugador_y = jugador_y + 4

    # ¿Ha tocado la comida? (si están muy cerca)
    distancia_x = jugador_x - comida_x
    distancia_y = jugador_y - comida_y
    if abs(distancia_x) < 25 and abs(distancia_y) < 25:
        puntos = puntos + 1            # ¡un punto más!
        tamaño = tamaño + 3            # crecemos un poquito
        comida_x = random.randint(20, 580)   # comida nueva
        comida_y = random.randint(20, 380)


# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala siempre al final. ---
pgzrun.go()


# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Cambia los colores "green" y "red" por otros.
# 2) Cambia el 4 por 6 para moverte MÁS RÁPIDO.
# 3) Añade tu nombre al juego con un screen.draw.text dentro de draw().
# 4) ¿Y si la comida valiera 2 puntos? Cambia el  + 1  por  + 2.
