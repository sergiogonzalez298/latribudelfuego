# =========================================
#  LECCIÓN 4 - ¡A DIBUJAR! (turtle)
# =========================================
# "turtle" es una tortuga que dibuja por donde camina.
# Le damos órdenes: avanza, gira...

import turtle          # traemos la tortuga al programa

tortu = turtle.Turtle()   # creamos nuestra tortuga
tortu.shape("turtle")     # que tenga forma de tortuga
tortu.color("green")      # de color verde

# Dibujamos un cuadrado (4 lados iguales)
tortu.forward(100)   # avanza 100 pasos
tortu.left(90)       # gira 90 grados a la izquierda
tortu.forward(100)
tortu.left(90)
tortu.forward(100)
tortu.left(90)
tortu.forward(100)

turtle.done()        # deja la ventana abierta

# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Cambia el color "green" por "red" o "blue".
# 2) Cambia los 100 por 150 para hacer el cuadrado más grande.
# 3) ¿Te atreves con un triángulo? (3 lados, gira 120 en vez de 90)
