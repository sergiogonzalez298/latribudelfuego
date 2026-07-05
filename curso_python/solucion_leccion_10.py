# ==================================================
#  SOLUCIÓN DE LA LECCIÓN 10 - ¡mírala solo si te atascas!
# ==================================================
# Hasta ahora pintábamos con círculos y cuadrados.
# ¡Los juegos de verdad usan IMÁGENES! (archivos PNG)
#
# LA REGLA DE ORO de Pygame Zero:
#   1) Los dibujos viven en una carpeta llamada  images
#      (al lado de este archivo).
#   2) Se cargan por su nombre, SIN el ".png":
#         Actor("fruta")  busca  images/fruta.png
#
# ¿Y qué es un Actor? Un MUÑECO de teatro:
#   - tiene su disfraz (el dibujo PNG)
#   - y su sitio en el escenario (su x y su y)
# Tú le dices dónde ponerse... ¡y él se pinta solo!
#
# Necesita pgzero (como la lección 8). Pulsa Play y muévete
# con las FLECHAS para coger la fruta.

import pgzrun
import random

WIDTH = 800
HEIGHT = 500

# --- Creamos los muñecos ---
jugador = Actor("australopithecus")   # busca images/australopithecus.png
jugador.x = 400                       # su sitio en el escenario
jugador.y = 300

fruta = Actor("fruta")                # busca images/fruta.png
fruta.x = random.randint(40, 760)
fruta.y = random.randint(190, 460)

frutas = 0


def draw():
    # blit pinta un dibujo GRANDE en una esquina exacta.
    # Aquí pinta la sabana entera (images/fondo.png).
    screen.blit("fondo", (0, 0))

    # Los Actores se pintan solos con .draw()
    fruta.draw()
    jugador.draw()

    screen.draw.text("Frutas: " + str(frutas), (10, 10), color="black", fontsize=36)


def update():
    global frutas

    # Mover al muñeco cambiando su x y su y
    if keyboard.left:
        jugador.x = jugador.x - 4
    if keyboard.right:
        jugador.x = jugador.x + 4
    if keyboard.up:
        jugador.y = jugador.y - 4
    if keyboard.down:
        jugador.y = jugador.y + 4

    # Los Actores saben si CHOCAN entre ellos:
    if jugador.colliderect(fruta):
        frutas = frutas + 1
        fruta.x = random.randint(40, 760)    # fruta nueva en otro sitio
        fruta.y = random.randint(190, 460)


# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala al final. ---
pgzrun.go()


# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Abre la carpeta images y mira los dibujos que hay.
#    Cambia Actor("fruta") por Actor("leon"). ¡Ahora
#    persigues leones! (Vuelve a dejarlo como estaba 😄)
# 2) Añade una segunda fruta:
#      fruta2 = Actor("fruta")  con su x y su y,
#    píntala en draw() con  fruta2.draw()
#    (Reto extra: haz que también se pueda coger.)
# 3) Reto jefe: dibuja TU PROPIO PNG (con Paintbrush o
#    piskelapp.com), guárdalo en la carpeta images como
#    tesoro.png  y cámbialo por la fruta: Actor("tesoro")
#
#  Este mini-juego es el corazón de juego/juego.py.
#  ¡Ábrelo y verás que ya lo entiendes casi todo!
