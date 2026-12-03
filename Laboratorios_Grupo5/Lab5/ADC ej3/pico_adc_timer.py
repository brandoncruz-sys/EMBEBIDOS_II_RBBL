from machine import Pin, ADC, Timer
import time

#  GP26  ADC0
pot = ADC(26)

led1 = Pin(15, Pin.OUT)
led2 = Pin(14, Pin.OUT)
led3 = Pin(13, Pin.OUT)
led4 = Pin(12, Pin.OUT)

leds = [led1, led2, led3, led4]

# Apagar 
for led in leds:
    led.value(0)

timer = Timer()

estado = 0
periodo_ms = 1000


def secuencia(timer):
    global estado

    
    for led in leds:
        led.value(0)

    leds[estado].value(1)

    # Siguiente estado
    estado = (estado + 1) % 4


def configurar_timer(periodo):
    timer.deinit()

    timer.init(
        period=periodo,
        mode=Timer.PERIODIC,
        callback=secuencia
    )


configurar_timer(periodo_ms)

print("Ejercicio 3 - ADC + Timer")
print("Gira el potenciometro para cambiar la velocidad")

while True:

    valor_adc = pot.read_u16()

    # Convertir ADC a periodo entre 100 y 2000 ms
    nuevo_periodo = int(
        100 + (valor_adc / 65535) * 1900
    )

    if abs(nuevo_periodo - periodo_ms) > 50:
        periodo_ms = nuevo_periodo
        configurar_timer(periodo_ms)

        print(
            "ADC:", valor_adc,
            "Periodo:", periodo_ms, "ms"
        )

    time.sleep(0.1)
