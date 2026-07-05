# ==================================================
#  LECCIÓN 10 - DIBUJOS DE VERDAD (imágenes y Actor)
#  ⭐ Esta lección LA CONSTRUYES TÚ, fase a fase ⭐
# ==================================================
# CÓMO SE JUEGA A ESTA LECCIÓN:
#   1) Lee una FASE y escribe el código donde te diga.
#   2) Dale a Play y haz la PRUEBA de esa fase.
#   3) ¿Funciona? ¡Pasa a la siguiente fase!
#   4) ¿Sale un error en rojo? Léelo con calma: casi
#      siempre dice en qué línea está el problema.
#   5) Si te atascas del todo: abre solucion_leccion_10.py
#      y compara con lo tuyo. ¡Pero inténtalo primero!
#
# LO QUE VAS A APRENDER:
#   - Los dibujos PNG viven en la carpeta  images
#   - Actor("fruta") carga images/fruta.png (¡sin el .png!)
#   - Un Actor es un MUÑECO de teatro: tiene su disfraz
#     (el dibujo) y su sitio en el escenario (su x y su y)

import pgzrun
import random

WIDTH = 800
HEIGHT = 500

# ==================================================
#  FASE 2 - EL PROTAGONISTA 🐒  (haz antes la fase 1, abajo)
# ==================================================
# Crea al jugador ESCRIBIENDO debajo de estas líneas:
#
#    jugador = Actor("australopithecus")
#    jugador.x = 400
#    jugador.y = 300
#
# (Actor busca images/australopithecus.png él solito)
# Luego ve a la SEGUNDA PARTE de esta fase, dentro de draw().



# ==================================================
#  FASE 4 - LA FRUTA 🍎
# ==================================================
# Igual que el jugador, pero en un sitio al azar. Escribe:
#
#    fruta = Actor("fruta")
#    fruta.x = random.randint(40, 760)
#    fruta.y = random.randint(190, 460)
#
# Luego píntala dentro de draw() (segunda parte, abajo).
# PRUEBA: cada vez que le das a Play, la fruta aparece
# en un sitio distinto. ¡Dale 3 veces para comprobarlo!



# ==================================================
#  FASE 5 - LOS PUNTOS (primera parte)
# ==================================================
# Una caja para contar las frutas comidas. Escribe:
#
#    frutas = 0



def draw():
    # --- FASE 1 - EL ESCENARIO 🌍 ---
    # Ahora mismo el juego pinta todo de azul cielo.
    # BORRA la línea  screen.fill("skyblue")  y escribe:
    #
    #    screen.blit("fondo", (0, 0))
    #
    # blit pinta un dibujo GRANDE en una esquina exacta
    # (busca images/fondo.png).
    # PRUEBA: Play -> ¡la sabana con su sol y sus colinas!
    screen.fill("skyblue")

    # --- FASE 2 (segunda parte) ---
    # Pinta aquí al jugador. Los Actores se pintan solos:
    #
    #    jugador.draw()
    #
    # PRUEBA: Play -> el australopithecus en el centro.

    # --- FASE 4 (segunda parte) ---
    # Pinta aquí la fruta:
    #
    #    fruta.draw()

    # --- FASE 5 (segunda parte) ---
    # El marcador de puntos, arriba a la izquierda:
    #
    #    screen.draw.text("Frutas: " + str(frutas), (10, 10), color="black", fontsize=36)


# ==================================================
#  FASE 3 - ¡QUE SE MUEVA! 🎮
# ==================================================
# Escribe AQUÍ DEBAJO una función update(). Es como las
# funciones de la lección 7, pero esta la llama Pygame Zero
# él solo, ¡60 veces por segundo!
# Te regalamos el primer if; los otros TRES los escribes tú
# (con keyboard.right, keyboard.up y keyboard.down).
# ¡Mucho ojo con las sangrías!
#
#    def update():
#        if keyboard.left:
#            jugador.x = jugador.x - 4
#
# (para right es + 4; para up y down se cambia la  y)
# PRUEBA: Play -> muévete con las 4 flechas.



# ==================================================
#  FASE 5 (tercera parte) - ¡A COMER! 🍽️
# ==================================================
# DENTRO de tu update() de la fase 3:
#   - JUSTO debajo de  def update():  escribe:
#
#        global frutas
#
#     (avisa a Python de que vamos a cambiar esa caja)
#   - y AL FINAL de update(), añade:
#
#        if jugador.colliderect(fruta):
#            frutas = frutas + 1
#            fruta.x = random.randint(40, 760)
#            fruta.y = random.randint(190, 460)
#
# colliderect pregunta: ¿están chocando los dos muñecos?
# PRUEBA: come frutas y mira el marcador subir.
# Si llega a 5... ¡LECCIÓN COMPLETADA! 🏆


# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala al final. ---
pgzrun.go()


# -----------------------------------------
#  TU TURNO 🎮  (cuando acabes las 5 fases)
# -----------------------------------------
# 1) Cambia Actor("fruta") por Actor("leon").
#    ¡Ahora persigues leones! (Luego déjalo como estaba 😄)
# 2) Añade una SEGUNDA fruta: fruta2 = Actor("fruta"),
#    con su sitio, su fruta2.draw() y su colliderect.
# 3) Reto jefe: dibuja TU PROPIO PNG (con Paintbrush o
#    piskelapp.com), guárdalo en la carpeta images como
#    tesoro.png y cámbialo por la fruta: Actor("tesoro")
