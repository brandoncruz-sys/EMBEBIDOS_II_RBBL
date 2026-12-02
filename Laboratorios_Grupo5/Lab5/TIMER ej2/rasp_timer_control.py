import serial
import time

ser = serial.Serial('/dev/serial0', 9600, timeout=1)

time.sleep(1)

print("EJERCICIO 2 - CONTROL DEL TIMER")

while True:

    tiempo = input("Ingrese tiempo en segundos (0 para salir): ")

    if tiempo == "0":
        break

    try:
        segundos = float(tiempo)

        if segundos <= 0:
            print("Ingrese un valor mayor a 0")
            continue

        ser.write((str(segundos) + "\n").encode())

        print("Tiempo enviado:", segundos, "s")

    except ValueError:
        print("Valor no valido")

ser.close()
