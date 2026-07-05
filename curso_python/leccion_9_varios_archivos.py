# ==================================================
#  LECCIÓN 9 - LA TRIBU SE ORGANIZA (varios archivos)
# ==================================================
# Hasta ahora, cada programa vivía en UN solo archivo.
# Pero los juegos de verdad son grandes, y meterlo todo
# en un archivo sería como meter TODA la tribu en una
# sola cueva: ¡un lío enorme!
#
# ¿QUÉ ES LA ARQUITECTURA?
# Es decidir cuántas "cuevas" (archivos) tiene tu programa
# y qué se guarda en cada una:
#   - una cueva para dormir
#   - otra para guardar las herramientas
#   - otra para la comida...
# En un juego es igual:
#   - un archivo que MANDA (el jefe): este que estás leyendo
#   - un archivo con HERRAMIENTAS: caja_de_herramientas.py
#
# LA PALABRA MÁGICA ES "import".
# Ya la conoces: la usamos con turtle y con random.
# ¡Pues también sirve para traer NUESTROS propios archivos!
#
# IMPORTANTE: los dos archivos tienen que estar en la
# MISMA CARPETA. Si no, Python no encuentra la caja.

import caja_de_herramientas    # trae el archivo entero (sin el .py)

# Ahora usamos sus herramientas escribiendo:
#   nombre_del_archivo.nombre_de_la_orden()
# El punto es como decir: "de esa caja, dame esta herramienta".

caja_de_herramientas.saludar("Leo")
caja_de_herramientas.grito_de_guerra()

print("")
print("Vamos a ver cómo evolucionas según tus puntos:")

caja_de_herramientas.decir_especie(1)
caja_de_herramientas.decir_especie(4)
caja_de_herramientas.decir_especie(10)

# --------------------------------------------------
#  ¿POR QUÉ MOLA ESTO?
# --------------------------------------------------
# 1) Si la caja de herramientas se rompe, sabes DÓNDE mirar.
# 2) Papá puede trabajar en un archivo y tú en otro,
#    ¡sin pisaros el código!
# 3) La misma herramienta se puede usar desde muchos
#    archivos, sin copiarla mil veces.
#
# Nuestro juego de la evolución usará esta idea:
# un archivo jefe (juego.py) y archivos ayudantes
# (especies.py, trabajos.py, dibujos.py).
# Está explicado en  diseno/arquitectura_del_juego.md

# -----------------------------------------
#  TU TURNO 🎮
# -----------------------------------------
# 1) Cambia "Leo" por tu nombre.
# 2) Abre caja_de_herramientas.py y añade una herramienta
#    nueva llamada  despedirse  que escriba "¡Adiós tribu!".
#    Después úsala desde AQUÍ, escribiendo abajo:
#       caja_de_herramientas.despedirse()
#    (Guarda los DOS archivos antes de pulsar Play.)
# 3) Reto jefe: crea tu propio archivo  mi_caja.py  con una
#    orden dentro, y tráelo aquí con  import mi_caja
#
#  Truco: si escribir caja_de_herramientas es muy largo,
#  puedes ponerle un mote al importarla:
#      import caja_de_herramientas as caja
#  y entonces escribes  caja.saludar("Leo")  ¡Más corto!
