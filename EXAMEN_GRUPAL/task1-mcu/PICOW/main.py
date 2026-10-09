from machine import Pin, UART, PWM
import time

leds = [
    Pin(12, Pin.OUT),
    Pin(13, Pin.OUT),
    Pin(14, Pin.OUT),
    Pin(15, Pin.OUT)
]

button = Pin(16, Pin.IN, Pin.PULL_UP)

buzzer = PWM(Pin(17))
buzzer.freq(2000)
buzzer.duty_u16(0)

uart = UART(0, baudrate=115200, tx=Pin(0), rx=Pin(1))

frecuencia = 1
modo_falla = False
pendiente = False
tiempo_falla = 0
ultimo_boton = time.ticks_ms() - 300
estado_led = False
ultimo_cambio = time.ticks_ms()
buffer = b""

def boton_presionado(pin):
    global pendiente, ultimo_boton

    ahora = time.ticks_ms()

    if not modo_falla and not pendiente:
        if time.ticks_diff(ahora, ultimo_boton) > 200:
            ultimo_boton = ahora
            pendiente = True

button.irq(
    trigger=Pin.IRQ_FALLING,
    handler=boton_presionado
)

while True:
    ahora = time.ticks_ms()

    if pendiente:
        pendiente = False
        modo_falla = True
        tiempo_falla = ahora

        for led in leds:
            led.off()

        buzzer.duty_u16(32768)
        uart.write("CRITICAL,EMERGENCY\n")

    if uart.any():
        buffer += uart.read()

        while b"\n" in buffer:
            linea, buffer = buffer.split(b"\n", 1)
            dato = linea.decode().strip()

            if dato == "FREQ=1":
                frecuencia = 1
            elif dato == "FREQ=2":
                frecuencia = 2
            elif dato == "FREQ=5":
                frecuencia = 5

    if modo_falla:
        tiempo = time.ticks_diff(ahora, tiempo_falla)

        if tiempo >= 3000:
            modo_falla = False
            buzzer.duty_u16(0)
            estado_led = True
            ultimo_cambio = ahora

        else:
            for led in leds:
                led.off()

    if not modo_falla:
        intervalo = 500 // frecuencia

        if time.ticks_diff(ahora, ultimo_cambio) >= intervalo:
            ultimo_cambio = ahora
            estado_led = not estado_led

        for led in leds:
            led.value(estado_led)

    time.sleep_ms(5)