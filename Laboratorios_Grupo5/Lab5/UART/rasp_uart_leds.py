import serial
import time

ser = serial.Serial('/dev/serial0', 9600, timeout=1)

time.sleep(1)

while True:
    print("\n--- CONTROL DE LEDS ---")
    print("1 - Encender LED1")
    print("2 - Apagar LED1")
    print("3 - Encender LED2")
    print("4 - Apagar LED2")
    print("5 - Encender LED3")
    print("6 - Apagar LED3")
    print("0 - Salir")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        comando = "LED1 ON"

    elif opcion == "2":
        comando = "LED1 OFF"

    elif opcion == "3":
        comando = "LED2 ON"

    elif opcion == "4":
        comando = "LED2 OFF"

    elif opcion == "5":
        comando = "LED3 ON"

    elif opcion == "6":
        comando = "LED3 OFF"

    elif opcion == "0":
        print("Programa terminado")
        break

    else:
        print("Opcion no valida")
        continue

    ser.write((comando + "\n").encode())

    print("Enviado:", comando)

ser.close()



