from machine import Pin, PWM
import time

# Pines del L298N
IN1 = Pin(11, Pin.OUT)
IN2 = Pin(16, Pin.OUT)
ENA = PWM(Pin(10))

# Frecuencia PWM
ENA.freq(1000)

# Dirección del motor
IN1.value(1)
IN2.value(0)

print("EJERCICIO 6 - PWM MOTOR")

try:
    while True:

        # Subir de 0% a 100%
        for duty in range(0, 101):

            valor_pwm = int((duty / 100) * 65535)

            ENA.duty_u16(valor_pwm)

            print("PWM:", duty, "%")

            time.sleep(0.5)

        # Volver a 0%
        ENA.duty_u16(0)

        print("PWM: 0 %")
        print("Reiniciando secuencia...")

        time.sleep(0.5)

except KeyboardInterrupt:

    ENA.duty_u16(0)
    IN1.value(0)
    IN2.value(0)

    print("Motor detenido")
