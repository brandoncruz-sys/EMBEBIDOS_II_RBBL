
from machine import Pin, PWM, UART
import time

# Motores
ena = PWM(Pin(10))
in1 = Pin(6, Pin.OUT)
in2 = Pin(7, Pin.OUT)

enb = PWM(Pin(11))
in3 = Pin(8, Pin.OUT)
in4 = Pin(9, Pin.OUT)

ena.freq(1000)
enb.freq(1000)

velocidad = 40000

# Comunicacion UART
uart = UART(0, baudrate=115200, tx=Pin(0), rx=Pin(1))

def motor_izquierdo(a, b):
    in1.value(a)
    in2.value(b)
    ena.duty_u16(velocidad)

def motor_derecho(a, b):
    in3.value(a)
    in4.value(b)
    enb.duty_u16(velocidad)

def avanzar():
    motor_izquierdo(1, 0)
    motor_derecho(1, 0)

def izquierda():
    motor_izquierdo(0, 0)
    motor_derecho(1, 0)

def derecha():
    motor_izquierdo(1, 0)
    motor_derecho(0, 0)

def detener():
    ena.duty_u16(0)
    enb.duty_u16(0)

while True:

    if uart.any():

        orden = uart.readline()

        if orden:
            orden = orden.decode().strip()

            if orden == "F":
                avanzar()

            elif orden == "L":
                izquierda()

            elif orden == "R":
                derecha()

            elif orden == "S":
                detener()

    time.sleep(0.02)
