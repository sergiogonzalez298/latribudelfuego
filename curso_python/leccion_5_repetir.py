# =========================================
#  LECCIÓN 5 - REPETIR SIN CANSARSE (bucle for)
# =========================================
# En la lección 4 escribimos lo mismo muchas veces.
# El bucle "for" repite por nosotros. ¡Mucho más fácil!

import turtle

tortu = turtle.Turtle()
tortu.shape("turtle")
tortu.color("purple")

# Repetir 4 veces: avanzar y girar  =  un cuadrado
for lado in range(4):     # range(4) significa "hazlo 4 veces"
    tortu.forward(100)
    tortu.left(90)

turtle.done()

# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Cambia el 4 por 3 y el 90 por 120  ->  ¡un triángulo!
# 2) Cambia el 4 por 5 y el 90 por 72   ->  ¡una estrella rara!
# 3) Prueba range(8) y left(45). ¿Qué sale?
#
#  IMPORTANTE: las dos líneas de dentro del for llevan
#  un espacio al principio (sangría). Eso le dice a Python
#  qué cosas se repiten.
