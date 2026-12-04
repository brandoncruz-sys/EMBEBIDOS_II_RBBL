import threading
import time
import os

from control_uart import ControladorUART
from servidor_bt import ServidorBluetooth

uart = ControladorUART()
bluetooth = ServidorBluetooth()

ultima_velocidad = None

def mostrar_comando(comando):
    if comando.startswith("DIR1:"):
        return
    if comando.startswith("DIR2:"):
        return
    if comando.startswith("LIGHT1:"):
        return
    if comando.startswith("LIGHT2:"):
        return

    if comando == "MOTOR1":
        print("\n[ESTADO] MOTOR1")
    elif comando == "MOTOR2":
        print("\n[ESTADO] MOTOR2")
    elif comando == "STOP1":
        print("\n[ESTADO] MOTOR1 APAGADO")
    elif comando == "STOP2":
        print("\n[ESTADO] MOTOR2 APAGADO")
    elif comando == "LIGHT_ALL:ON":
        print("\n[ESTADO] LEDS PRENDIDOS")
    elif comando == "LIGHT_ALL:OFF":
        print("\n[ESTADO] LEDS APAGADOS")
    elif comando == "BUZZER1:ON":
        print("\n[ESTADO] BUZZER PRENDIDO")
    elif comando == "BUZZER1:OFF":
        print("\n[ESTADO] BUZZER APAGADO")
    elif comando == "ESTOP":
        print("\n[ESTADO] EMERGENCIA")
    elif comando.startswith("SPEED1:") or comando.startswith("SPEED2:"):
        return
    elif comando == "LOG:POLICIA:ON":
        print("\n[ESTADO] MODO POLICIA")

def leer_velocidad():
    global ultima_velocidad

    nombre_archivo = "velocidad.txt"

    if not os.path.exists(nombre_archivo):
        archivo = open(nombre_archivo, "w")
        archivo.write("50")
        archivo.close()

    while True:
        try:
            archivo = open(nombre_archivo, "r")
            contenido = archivo.read().strip()
            archivo.close()

            if contenido.isdigit():
                velocidad = int(contenido)

                if velocidad >= 0 and velocidad <= 100:
                    if velocidad != ultima_velocidad:
                        uart.enviar("SPEED1:" + str(velocidad))
                        uart.enviar("SPEED2:" + str(velocidad))

                        ultima_velocidad = velocidad

                        print(
                            "\n[VELOCIDAD]",
                            velocidad,
                            "%"
                        )
        except Exception as error:
            print(
                "Error leyendo velocidad.txt:",
                error
            )

        time.sleep(1)

def escuchar_bluetooth():
    while True:
        try:
            cliente = bluetooth.esperar_conexion()

            while True:
                datos = cliente.recv(1024)

                if not datos:
                    break

                texto = datos.decode("utf-8")
                comandos = texto.split("\n")

                for comando in comandos:
                    comando = comando.strip()

                    if comando == "":
                        continue

                    mostrar_comando(comando)

                    if comando == "LOG:POLICIA:ON":
                        continue

                    uart.enviar(comando)

            cliente.close()
            print("\nBluetooth desconectado")

        except Exception as error:
            print("\nError Bluetooth:", error)
            time.sleep(1)

print("============================")
print("SISTEMA DEL VEHICULO")
print("============================")
print("Bluetooth: listo")
print("UART: listo")
print("PWM: velocidad.txt")
print("============================")

hilo_velocidad = threading.Thread(
    target=leer_velocidad,
    daemon=True
)

hilo_velocidad.start()

hilo_bluetooth = threading.Thread(
    target=escuchar_bluetooth,
    daemon=True
)

hilo_bluetooth.start()

try:
    while True:
        comando = input("SSH > ")
        comando = comando.strip().upper()

        if comando == "SALIR":
            break

        if comando != "":
            mostrar_comando(comando)

            if comando != "LOG:POLICIA:ON":
                uart.enviar(comando)

except KeyboardInterrupt:
    print("\nPrograma detenido")

finally:
    uart.cerrar()
    bluetooth.cerrar()
    print("Sistema cerrado")