# ==================================================
#  FÁBRICA DE SONIDOS 🎵 (compañera de la lección 13)
# ==================================================
# Este archivo es como la caja de herramientas de la
# lección 9, pero para FABRICAR sonidos.
#
# Puedes usar sus órdenes sin entender lo de dentro:
#   crear_nota("bip", 659, 0.2)   -> crea sounds/bip.wav
#   crear_melodia("cancion", [523, 659, 784])
#   crear_narracion("saludo", "¡Hola tribu!")  -> ¡una VOZ!
#
# Lo de dentro es el "taller del padre": usa matemáticas
# de ondas (los sonidos SON ondas que hacen vibrar el aire).
# Puedes leerlo por curiosidad, ¡pero no hace falta tocarlo!

import wave
import math
import os
import subprocess

# Los sonidos se guardan siempre en la carpeta sounds,
# al lado de este archivo (la misma que usa Pygame Zero).
CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sounds")
os.makedirs(CARPETA, exist_ok=True)

VELOCIDAD = 22050    # trocitos de sonido por segundo


def crear_nota(nombre, frecuencia, duracion):
    # frecuencia = lo agudo que suena (número grande = más agudo)
    # duracion = segundos que dura
    total = int(VELOCIDAD * duracion)
    datos = bytearray()
    for i in range(total):
        t = i / VELOCIDAD
        onda = math.sin(2 * math.pi * frecuencia * t)       # la onda pura
        brillo = 0.3 * math.sin(2 * math.pi * frecuencia * 2 * t)
        apagado = 1 - (i / total)                            # se va apagando
        valor = int((onda + brillo) * apagado * 11000)
        datos = datos + valor.to_bytes(2, "little", signed=True)
    _guardar(nombre, datos)
    print("🎵 creado sounds/" + nombre + ".wav")


def crear_melodia(nombre, lista_de_frecuencias):
    # Junta varias notas seguidas (0.2 segundos cada una)
    datos = bytearray()
    for frecuencia in lista_de_frecuencias:
        total = int(VELOCIDAD * 0.2)
        for i in range(total):
            t = i / VELOCIDAD
            onda = math.sin(2 * math.pi * frecuencia * t)
            apagado = 1 - (i / total)
            valor = int(onda * apagado * 11000)
            datos = datos + valor.to_bytes(2, "little", signed=True)
    _guardar(nombre, datos)
    print("🎵 creada la melodía sounds/" + nombre + ".wav")


def crear_narracion(nombre, texto, voz="Mónica"):
    # ¡Convierte tu texto en una VOZ que habla! (solo en Mac)
    # Por dentro le pide al Mac que lea el texto y lo guarda
    # como WAV en la carpeta sounds, listo para el juego.
    # Voces divertidas para probar:
    #   "Mónica"  ·  "Grandpa (Español (España))"  ·  "Rocko (Español (España))"
    aiff = os.path.join(CARPETA, nombre + ".aiff")
    onda = os.path.join(CARPETA, nombre + ".wav")
    subprocess.run(["say", "-v", voz, "-o", aiff, texto])
    subprocess.run(["afconvert", "-f", "WAVE", "-d", "LEI16@22050", "-c", "1", aiff, onda])
    os.remove(aiff)
    print("🎙️ creada la narración sounds/" + nombre + ".wav")


def _guardar(nombre, datos):
    archivo = wave.open(os.path.join(CARPETA, nombre + ".wav"), "wb")
    archivo.setnchannels(1)      # un solo altavoz (mono)
    archivo.setsampwidth(2)      # 2 bytes por trocito
    archivo.setframerate(VELOCIDAD)
    archivo.writeframes(bytes(datos))
    archivo.close()
