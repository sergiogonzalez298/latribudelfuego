# ==================================================
#  CAJA DE HERRAMIENTAS 🧰 (compañera de la lección 9)
# ==================================================
# Este archivo NO se ejecuta con Play (bueno, puedes,
# pero no hace nada solo). Es una CAJA llena de órdenes
# que otros archivos pueden usar.
#
# Es como el almacén de la tribu: aquí guardamos las
# herramientas, y quien las necesita viene a buscarlas.

# Herramienta 1: saludar a alguien por su nombre
def saludar(nombre):
    print("¡Hola " + nombre + "! Bienvenido a la tribu del fuego. 🔥")


# Herramienta 2: decir qué especie eres según tus puntos
def decir_especie(puntos):
    if puntos < 3:
        print("Eres un Australopithecus. ¡Aún caminas a cuatro patas!")
    else:
        if puntos < 6:
            print("Eres un Homo habilis. ¡Ya fabricas herramientas!")
        else:
            print("Eres un Homo sapiens. ¡Has llegado al final!")


# Herramienta 3: el grito de guerra de la tribu
def grito_de_guerra():
    print("¡¡UUUUUH UUUUUH!! 🦍🔥")


# -----------------------------------------
#  TU TURNO 🎮  (pero mejor empieza por leccion_9)
# -----------------------------------------
# Este archivo se usa desde  leccion_9_varios_archivos.py.
# ¡Ábrelo y ejecútalo para ver la magia!
