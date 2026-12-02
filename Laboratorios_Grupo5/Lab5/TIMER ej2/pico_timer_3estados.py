from machine import Pin, Timer, UART
import time

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

led1 = Pin(15, Pin.OUT)
led2 = Pin(14, Pin.OUT)
led3 = Pin(13, Pin.OUT)

timer = Timer()

estado = 0
periodo_ms = 1000

def secuencia(timer):
    global estado

    led1.value(0)
    led2.value(0)
    led3.value(0)

    if estado == 0:
        led1.value(1)

    elif estado == 1:
        led2.value(1)

    elif estado == 2:
        led3.value(1)

    estado = (estado + 1) % 3

def configurar_timer(periodo):
    timer.deinit()

    timer.init(
        period=periodo,
        mode=Timer.PERIODIC,
        callback=secuencia
    )

configurar_timer(periodo_ms)

print("Ejercicio 2 - Timer de 3 estados")
print("Periodo inicial: 1 segundo")

while True:

    if uart.any():

        dato = uart.readline()

        if dato:
            try:
                segundos = float(dato.decode().strip())

                if segundos > 0:
                    periodo_ms = int(segundos * 1000)

                    configurar_timer(periodo_ms)

                    print("Nuevo periodo:", segundos, "s")

            except:
                print("Dato no valido")

    time.sleep(0.05)
