# =========================================
#  LECCIÓN 7 - INVENTAR ÓRDENES (funciones)
# =========================================
# Una función es una orden NUEVA que inventamos nosotros
# y le ponemos un nombre. Después la usamos cuando queramos.

import turtle

tortu = turtle.Turtle()
tortu.color("orange")

# Inventamos la orden "cuadrado"
def cuadrado():
    for lado in range(4):
        tortu.forward(60)
        tortu.left(90)

# Ahora usamos nuestra orden 3 veces, girando un poco cada vez
cuadrado()
tortu.left(30)
cuadrado()
tortu.left(30)
cuadrado()

turtle.done()

# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Llama a cuadrado() más veces para hacer una flor.
# 2) Inventa una orden nueva llamada "triangulo" y úsala.
#
#  Las funciones son geniales: escribes la orden una vez
#  y la reutilizas todas las veces que quieras. ¡Como un truco de magia!
