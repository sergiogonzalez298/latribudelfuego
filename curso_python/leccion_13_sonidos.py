# ==================================================
#  LECCIÓN 13 - ¡SONIDO! (crear y tocar sonidos)
# ==================================================
# Los sonidos en Pygame Zero funcionan como las imágenes:
#   1) Viven en una carpeta llamada  sounds  (archivos WAV)
#   2) Se tocan por su nombre, sin el ".wav":
#        sounds.bip.play()   toca   sounds/bip.wav
#
# ¿Y de dónde salen los WAV? ¡Hoy los FABRICAMOS NOSOTROS!
# Un sonido es una onda que hace vibrar el aire. Si la onda
# vibra rápido suena AGUDO, si vibra lento suena GRAVE.
# Ese número es la FRECUENCIA:
#
#   DO   RE   MI   FA   SOL  LA   SI   DO agudo
#   523  587  659  698  784  880  988  1046
#
# Este programa es un TECLADO MUSICAL: pulsa Play y luego
# aprieta estas teclas en la ventana del juego:
#   B = bip      T = tambor      M = melodía
#   V = ¡la voz que cuenta la historia del juego!
#   H = una narración que fabricamos NOSOTROS con Python

# --- PARTE 1: fabricar los sonidos ---
# (usamos la fábrica, igual que la caja de herramientas
#  de la lección 9: import + punto + orden)
import fabrica_de_sonidos

fabrica_de_sonidos.crear_nota("bip", 880, 0.2)       # nota LA, cortita
fabrica_de_sonidos.crear_nota("tambor", 120, 0.3)    # grave = suena a golpe
fabrica_de_sonidos.crear_melodia("cancion", [523, 659, 784, 1046, 784, 1046])

# ¡Y una VOZ! Escribe el texto que quieras entre las comillas:
fabrica_de_sonidos.crear_narracion("habla", "¡Bienvenido al teclado musical de la tribu del fuego!")

# --- PARTE 2: el teclado musical ---
import pgzrun

WIDTH = 650
HEIGHT = 400

def draw():
    screen.fill("midnightblue")
    screen.draw.text("TECLADO MUSICAL", (150, 40), color="gold", fontsize=50)
    screen.draw.text("B  =  bip", (200, 130), color="white", fontsize=35)
    screen.draw.text("T  =  tambor", (200, 175), color="white", fontsize=35)
    screen.draw.text("M  =  melodía", (200, 220), color="white", fontsize=35)
    screen.draw.text("V  =  la voz de la historia", (200, 265), color="white", fontsize=35)
    screen.draw.text("H  =  tu narración", (200, 310), color="white", fontsize=35)


# Esta orden especial la llama Pygame Zero ÉL SOLO,
# una vez cada vez que aprietas una tecla.
# (keyboard, el de la lección 8, era para teclas MANTENIDAS;
#  on_key_down es para PULSACIONES, mejor para sonidos)
def on_key_down(key):
    if key == keys.B:
        sounds.bip.play()
    if key == keys.T:
        sounds.tambor.play()
    if key == keys.M:
        sounds.cancion.play()
    if key == keys.V:
        sounds.intro.play()      # sounds/intro.wav: la voz del juego
    if key == keys.H:
        sounds.habla.play()      # ¡la narración que acabas de fabricar!


# --- ¡IMPORTANTE! Esta línea enciende el juego. Déjala al final. ---
pgzrun.go()


# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Cambia el texto de crear_narracion por una frase tuya
#    y pulsa H para escucharla. ¡Python habla lo que escribas!
# 2) Fabrica tu propia nota: copia una línea de crear_nota,
#    ponle otro nombre y otra frecuencia (prueba 200... ¡o 2000!)
#    y tócala con una tecla nueva en on_key_down.
# 3) Compón tu melodía: cambia los números de la lista de
#    crear_melodia usando la tabla de notas de arriba.
# 4) Reto jefe: cambia la voz de la narración:
#      crear_narracion("habla", "tu texto", voz="Grandpa (Español (España))")
#    ¡y te hablará un abuelo! 👴 (Prueba también "Rocko".)
# 5) Reto jefazo: ¡pon TU voz de verdad! Graba con la app
#    Notas de Voz y pide ayuda para guardarla en sounds.
#
# --- ¿QUIÉN ES LA VOZ? 🎙️ ---
# La voz de la historia (intro.wav) NO es una persona: la
# fabricó el Mac, que sabe leer textos en voz alta. La orden
# crear_narracion de nuestra fábrica se lo pide y guarda el
# resultado en sounds, listo para usarlo en cualquier juego.
