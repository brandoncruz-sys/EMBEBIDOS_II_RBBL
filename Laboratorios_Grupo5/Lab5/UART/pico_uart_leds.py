from machine import UART, Pin
import time

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

led1 = Pin(15, Pin.OUT)
led2 = Pin(14, Pin.OUT)
led3 = Pin(13, Pin.OUT)

print("Pico W lista para recibir comandos...")

while True:
    if uart.any():
        dato = uart.readline()

        if dato:
            comando = dato.decode().strip().upper()
            print("Comando recibido:", comando)

            if comando == "LED1 ON":
                led1.value(1)

            elif comando == "LED1 OFF":
                led1.value(0)

            elif comando == "LED2 ON":
                led2.value(1)

            elif comando == "LED2 OFF":
                led2.value(0)

            elif comando == "LED3 ON":
                led3.value(1)

            elif comando == "LED3 OFF":
                led3.value(0)

            else:
                print("Comando no valido")

    time.sleep(0.05)
