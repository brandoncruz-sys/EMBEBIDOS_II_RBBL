from machine import Pin, PWM
import time

IN1 = Pin(11, Pin.OUT)
IN2 = Pin(16, Pin.OUT)
ENA = PWM(Pin(10))

ENA.freq(1000)

IN1.value(1)
IN2.value(0)

def motor_pwm(porcentaje):
    valor = int((porcentaje / 100) * 65535)
    ENA.duty_u16(valor)
    print("PWM:", porcentaje, "%")

try:
    while True:
        motor_pwm(75)
        time.sleep(4)

        motor_pwm(25)
        time.sleep(4)

        motor_pwm(45)
        time.sleep(4)

        motor_pwm(50)
        time.sleep(4)

except KeyboardInterrupt:
    print("Motor detenido")

finally:
    ENA.duty_u16(0)
    IN1.value(0)
    IN2.value(0)
