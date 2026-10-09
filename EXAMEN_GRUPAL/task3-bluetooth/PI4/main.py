import serial
import socket
import time
from datetime import datetime

uart = serial.Serial("/dev/ttyAMA0", 115200, timeout=0.1)

bluetooth = socket.socket(socket.AF_BLUETOOTH, socket.SOCK_STREAM, socket.BTPROTO_RFCOMM)
bluetooth.bind(("00:00:00:00:00:00", 1))
bluetooth.listen(1)

print("Esperando conexion Bluetooth...")
cliente, direccion = bluetooth.accept()
print("Bluetooth conectado")

fallas = 0
inicio = time.time()
ultimo_envio = 0

while True:
    if uart.in_waiting > 0:
        dato = uart.readline().decode().strip()

        if dato == "FAULT":
            fallas += 1

            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            mensaje = fecha + " FALLA_BOTON CRITICAL"

            archivo = open("system_log.txt", "a")
            archivo.write(mensaje + "\n")
            archivo.close()

            cliente.send((mensaje + "\n").encode())

            print(mensaje)

    if time.time() - ultimo_envio >= 5:
        ultimo_envio = time.time()

        tiempo = int(time.time() - inicio)
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        mensaje = fecha + " FALLAS=" + str(fallas) + " UPTIME=" + str(tiempo) + " INFO"

        archivo = open("system_log.txt", "a")
        archivo.write(mensaje + "\n")
        archivo.close()

        cliente.send((mensaje + "\n").encode())

        print(mensaje)

    time.sleep(0.1)