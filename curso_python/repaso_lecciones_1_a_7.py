# ==================================================
#  REPASO - LA PRUEBA DE LA TRIBU 🔥
# ==================================================
# ¡Ya has hecho las lecciones 1 a 7! Esta prueba sirve para
# comprobar que recuerdas todo antes de construir el juego.
#
# Hay 4 pruebas. Si las pasas todas, estás listo para
# la Lección 8 y para el juego de la evolución. 💪
#
# Cómo se juega: pulsa Play y responde a las preguntas.
# Al final, la tortuga dibujará tu tótem de la tribu.

print("🔥 LA PRUEBA DE LA TRIBU 🔥")
print("Vamos a ver cuánto recuerdas...")
print("")

# Esta caja guarda tus puntos. Empieza en cero.
puntos = 0

# --------------------------------------------------
#  PRUEBA 1 - print y variables (lecciones 1 y 2)
# --------------------------------------------------
nombre = input("¿Cómo te llamas, cazador o cazadora? ")
print("¡Bienvenido a la prueba, " + nombre + "!")
print("")

respuesta = input("Pregunta 1: ¿Qué orden usa Python para ESCRIBIR en pantalla? ")
if respuesta == "print":
    print("¡CORRECTO! 🎉 print escribe cosas en la pantalla.")
    puntos = puntos + 1
else:
    print("Casi... era print. ¡Sigue, que aún quedan pruebas!")
print("")

# --------------------------------------------------
#  PRUEBA 2 - input (lección 3)
# --------------------------------------------------
respuesta = input("Pregunta 2: ¿Qué orden usa Python para PREGUNTAR cosas? ")
if respuesta == "input":
    print("¡CORRECTO! 🎉 input pregunta y guarda tu respuesta en una caja.")
    puntos = puntos + 1
else:
    print("Casi... era input. ¡No te rindas!")
print("")

# --------------------------------------------------
#  PRUEBA 3 - bucles (lección 5)
# --------------------------------------------------
respuesta = input("Pregunta 3: ¿Qué palabra sirve para REPETIR cosas? ")
if respuesta == "for":
    print("¡CORRECTO! 🎉 for repite por nosotros sin cansarse.")
    puntos = puntos + 1
else:
    print("Casi... era for. ¡Última prueba!")
print("")

# --------------------------------------------------
#  PRUEBA 4 - decisiones (lección 6)
# --------------------------------------------------
respuesta = input("Pregunta 4: ¿Qué palabra usa Python para DECIDIR (significa 'si...')? ")
if respuesta == "if":
    print("¡CORRECTO! 🎉 if decide qué hacer según lo que pase.")
    puntos = puntos + 1
else:
    print("Casi... era if.")
print("")

# --------------------------------------------------
#  RESULTADO
# --------------------------------------------------
print("=================================")
print("Has conseguido puntos:")
print(puntos)

if puntos == 4:
    print("¡PERFECTO, " + nombre + "! Eres el jefe de la tribu. 🏆")
else:
    print("¡Muy bien! Puedes repetir la prueba cuando quieras.")

print("Ahora mira: la tortuga va a dibujar TU TÓTEM...")
print("(Cierra la ventana del dibujo cuando termines de mirarlo)")

# --------------------------------------------------
#  EL TÓTEM - turtle y funciones (lecciones 4 y 7)
# --------------------------------------------------
# El tótem tiene un piso por cada punto que has ganado
# (y uno de regalo, para que siempre haya algo que ver).

import turtle

tortu = turtle.Turtle()
tortu.color("brown")

# Inventamos la orden "piso": dibuja un cuadrado del tótem
def piso():
    for lado in range(4):
        tortu.forward(50)
        tortu.left(90)

# Dibujamos un piso por cada punto, uno encima de otro
pisos = puntos + 1
for numero in range(pisos):
    piso()
    tortu.left(90)       # mirar hacia arriba
    tortu.forward(50)    # subir al siguiente piso
    tortu.right(90)      # mirar otra vez hacia delante

turtle.done()

# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Añade una PREGUNTA 5 tuya: copia una prueba entera
#    y cambia la pregunta y la respuesta correcta.
#    Pista: la pregunta de las funciones sería... ¡def!
# 2) Cambia el color del tótem por tu color favorito.
# 3) Haz el tótem más gordo: cambia los 50 por 80
#    (¡cuidado, hay que cambiarlos TODOS!).
#
#  Si has entendido todo este archivo, enhorabuena:
#  ya sabes usar print, variables, input, if, for,
#  turtle y funciones. ¡Todo lo del curso junto! 🔥
