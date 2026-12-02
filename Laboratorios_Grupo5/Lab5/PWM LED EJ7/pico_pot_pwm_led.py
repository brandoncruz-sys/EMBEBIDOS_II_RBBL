from machine import Pin, ADC, PWM
import time

pot = ADC(26)

led = PWM(Pin(15))
led.freq(1000)

print("EJERCICIO 7 - POTENCIOMETRO + PWM LED")

try:
    while True:
        valor_adc = pot.read_u16()

        led.duty_u16(valor_adc)

        porcentaje = int((valor_adc / 65535) * 100)

        print("ADC:", valor_adc, "PWM:", porcentaje, "%")

        time.sleep(0.5)

except KeyboardInterrupt:
    led.duty_u16(0)
    print("LED apagado")
