import serial
import time
import os

uart = serial.Serial("/dev/ttyAMA0", 115200)

archivo = "config.txt"
ultima_modificacion = os.path.getmtime(archivo)

while True:
    modificacion = os.path.getmtime(archivo)

    if modificacion != ultima_modificacion:
        ultima_modificacion = modificacion

        f = open(archivo, "r")

        for linea in f:
            linea = linea.strip()

            if linea.startswith("LED_BLINK_FREQ="):
                valor = linea.split("=")[1]

                if valor == "1":
                    uart.write(b"L1\n")

                elif valor == "2":
                    uart.write(b"L2\n")

                elif valor == "5":
                    uart.write(b"L3\n")

                print("Frecuencia enviada:", valor)

        f.close()

    time.sleep(0.5)