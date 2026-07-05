🦴 ➜ 🐟 ➜ 🐒 ➜ 🧑

**Mini-curso de Python**

Aprende a programar y crea tu juego de la evolución

*Para exploradores de 6 a 9 años*

**8 lecciones · 8 archivos para jugar · 1 juego al final**

# 👋 Antes de empezar (para papá/mamá)

Este curso está pensado para hacerlo juntos, en sesiones cortas de 15-20 minutos. La idea: primero las bases de Python con dibujos y juegos sencillos, y en la última lección montamos la primera pieza del juego de la evolución humana.

## Qué instalar (solo una vez)

* Thonny: editor de Python ideal para niños. Descárgalo en thonny.org. Ya trae Python dentro.
* Para la Lección 8 (el juego): dentro de Thonny, menú Herramientas ▸ Gestionar paquetes ▸ busca "pgzero" ▸ Instalar.

## Cómo abrir cada lección

* Abre Thonny, pulsa Archivo ▸ Abrir y elige el archivo de la lección (por ejemplo leccion\_1\_hola.py).
* Pulsa el botón verde de Play (o la tecla F5) para ejecutarlo.
* Lo que el programa escribe aparece abajo, en la zona de la "Consola".

|  |
| --- |
| **Consejo de oro**  Deja que se equivoquen y prueben cosas. Romper el código y arreglarlo es la mejor forma de aprender. ¡Nada se estropea! |

# 🗺️ El camino de la evolución

Cada lección es un paso más en la evolución de pequeño programador. ¡Marca una casilla al terminar cada una!

| **✔** | **Lección** | **Aventura** | **Idea mágica** |
| --- | --- | --- | --- |
| ☐ | **1** | El ordenador habla | print |
| ☐ | **2** | Cajas con nombre | variables |
| ☐ | **3** | El ordenador pregunta | input |
| ☐ | **4** | ¡A dibujar! | turtle |
| ☐ | **5** | Repetir sin cansarse | bucle for |
| ☐ | **6** | Tomar decisiones | if |
| ☐ | **7** | Inventar órdenes | funciones |
| ☐ | **8** | ¡Nuestro primer juego! | Pygame Zero |

# 🗣️ Lección 1: El ordenador habla

**Archivo para abrir:** leccion\_1\_hola.py

## ¿Qué aprendemos?

La orden print hace que el ordenador escriba en la pantalla. Todo lo que pongas entre comillas aparecerá tal cual.

## El código por dentro

|  |
| --- |
| print("¡Hola! Soy tu ordenador.")  print("Vamos a crear un juego juntos.") |

|  |
| --- |
| **🎮 Tu turno (reto)**  Cambia las palabras por las tuyas y añade una línea nueva que diga tu comida favorita. |

# 📦 Lección 2: Cajas con nombre

**Archivo para abrir:** leccion\_2\_cajas.py

## ¿Qué aprendemos?

Una variable es como una caja donde guardamos algo y le ponemos un nombre. El texto va entre comillas; los números, sin comillas. ¡Y con los números podemos hacer cuentas!

## El código por dentro

|  |
| --- |
| nombre = "Leo"  edad = 7  print(nombre)  print(edad + 1) |

|  |
| --- |
| **🎮 Tu turno (reto)**  Crea una caja nueva llamada mascota con el nombre de un animal y escríbela con un print. |

# ❓ Lección 3: El ordenador pregunta

**Archivo para abrir:** leccion\_3\_preguntas.py

## ¿Qué aprendemos?

La orden input hace una pregunta y guarda tu respuesta en una caja. Con el signo + podemos pegar trozos de texto para responder al jugador.

## El código por dentro

|  |
| --- |
| nombre = input("¿Cómo te llamas? ")  print("¡Hola " + nombre + "!") |

|  |
| --- |
| **🎮 Tu turno (reto)**  Añade una pregunta nueva: ¿cuál es tu animal favorito? Y responde usando su respuesta. |

# 🐢 Lección 4: ¡A dibujar!

**Archivo para abrir:** leccion\_4\_dibujar.py

## ¿Qué aprendemos?

turtle es una tortuga que dibuja por donde camina. Le damos órdenes como forward (avanza) y left (gira). Con cuatro lados iguales sale un cuadrado.

## El código por dentro

|  |
| --- |
| import turtle  tortu = turtle.Turtle()  tortu.forward(100)  tortu.left(90) |

|  |
| --- |
| **🎮 Tu turno (reto)**  Cambia el color y el tamaño. Y si te atreves: haz un triángulo (3 lados, gira 120 en vez de 90). |

# 🔁 Lección 5: Repetir sin cansarse

**Archivo para abrir:** leccion\_5\_repetir.py

## ¿Qué aprendemos?

Escribir lo mismo muchas veces es aburrido. El bucle for repite por nosotros. range(4) significa "hazlo 4 veces". ¡Ojo a la sangría (el espacio al principio): le dice a Python qué se repite!

## El código por dentro

|  |
| --- |
| for lado in range(4):  tortu.forward(100)  tortu.left(90) |

|  |
| --- |
| **🎮 Tu turno (reto)**  Cambia el 4 por 3 y el 90 por 120 para un triángulo. Luego prueba range(8) con left(45). |

# 🤔 Lección 6: Tomar decisiones

**Archivo para abrir:** leccion\_6\_decisiones.py

## ¿Qué aprendemos?

if significa "si...". El ordenador decide qué hacer según lo que pase, igual que en los videojuegos. Usamos == (dos iguales) para preguntar si dos cosas son iguales.

## El código por dentro

|  |
| --- |
| respuesta = input("Número: ")  if respuesta == "2":  print("¡CORRECTO!")  else:  print("Inténtalo otra vez") |

|  |
| --- |
| **🎮 Tu turno (reto)**  Inventa tu propia pregunta y pon la respuesta correcta en el if. |

# 🪄 Lección 7: Inventar órdenes

**Archivo para abrir:** leccion\_7\_ordenes.py

## ¿Qué aprendemos?

Una función es una orden NUEVA que inventamos y le ponemos nombre. Después la usamos todas las veces que queramos. ¡Como un truco de magia que repites con una sola palabra!

## El código por dentro

|  |
| --- |
| def cuadrado():  for lado in range(4):  tortu.forward(60)  tortu.left(90)    cuadrado()  cuadrado() |

|  |
| --- |
| **🎮 Tu turno (reto)**  Llama a cuadrado() muchas veces girando un poco para hacer una flor. Luego inventa una orden triangulo(). |

# 🎮 Lección 8: ¡Nuestro primer juego!

**Archivo para abrir:** leccion\_8\_juego.py

## ¿Qué aprendemos?

¡Juntamos todo lo aprendido! Esta es la PRIMERA PIEZA del juego de la evolución. Mueves a tu personaje con las flechas y recoges comida. Cada comida te hace evolucionar: Célula ➜ Pez ➜ Mono ➜ Cavernícola ➜ Humano.

## El código por dentro

|  |
| --- |
| if keyboard.right:  jugador\_x = jugador\_x + 4    if abs(distancia\_x) < 25:  puntos = puntos + 1 # ¡comida! |

|  |
| --- |
| **Cómo ejecutarlo**  Esta lección usa Pygame Zero. Instálalo una vez (Herramientas ▸ Gestionar paquetes ▸ pgzero) y pulsa Play. Muévete con las FLECHAS. |

|  |
| --- |
| **🎮 Tu turno (reto)**  Cambia los colores, hazte más rápido (cambia el 4 por 6) y añade tu nombre a la pantalla. |

# 🏆 ¡Lo conseguiste!

Si has llegado hasta aquí ya sabes lo más importante de Python: hablar con el ordenador, guardar datos, repetir cosas, tomar decisiones, dibujar y crear funciones. ¡Y tienes la primera pieza de tu juego!

## ¿Y ahora qué? Ideas para seguir el juego en familia

* Añadir enemigos (dinosaurios) que hay que esquivar.
* Que el personaje cambie de dibujo en cada etapa de la evolución.
* Poner un marcador de tiempo o una meta de puntos para ganar.
* Repartir tareas: uno diseña niveles, otro programa, otro inventa la historia.

|  |
| --- |
| **Truco para trabajar en equipo**  Guardad el juego en un repositorio de GitHub y usad GitHub Desktop. Así cada uno trabaja en su ordenador y luego unís todo. Regla de oro: "pull antes de empezar, push al terminar". |
