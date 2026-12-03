from machine import UART, Pin
import time

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

led1 = Pin(15, Pin.OUT)
led2 = Pin(14, Pin.OUT)
led3 = Pin(13, Pin.OUT)
led4 = Pin(12, Pin.OUT)

leds = [led1, led2, led3, led4]

def apagar_todos():
    for led in leds:
        led.value(0)

def encender_cantidad(n):
    apagar_todos()

    for i in range(n):
        leds[i].value(1)

print("Pico W esperando distancia...")

while True:
    if uart.any():
        dato = uart.readline()

        if dato:
            try:
                distancia = float(dato.decode().strip())

                print("Distancia recibida:", distancia, "cm")

                if distancia > 10:
                    encender_cantidad(0)

                elif distancia >= 8:
                    encender_cantidad(1)

                elif distancia >= 6:
                    encender_cantidad(2)

                elif distancia >= 4:
                    encender_cantidad(3)

                else:
                    encender_cantidad(4)

            except:
                print("Dato no valido")

    time.sleep(0.05)