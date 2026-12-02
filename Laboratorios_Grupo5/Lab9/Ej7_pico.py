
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

# LED
led1 = Pin(22, Pin.OUT)
led2 = Pin(26, Pin.OUT)

# UART
uart = UART(0, baudrate=115200,
            tx=Pin(0), rx=Pin(1))

def avanzar():
    in1.value(1)
    in2.value(0)
    in3.value(1)
    in4.value(0)

    ena.duty_u16(velocidad)
    enb.duty_u16(velocidad)

def izquierda():
    in1.value(0)
    in2.value(0)
    in3.value(1)
    in4.value(0)

    ena.duty_u16(0)
    enb.duty_u16(velocidad)

def derecha():
    in1.value(1)
    in2.value(0)
    in3.value(0)
    in4.value(0)

    ena.duty_u16(velocidad)
    enb.duty_u16(0)

def buscar():
    in1.value(1)
    in2.value(0)
    in3.value(0)
    in4.value(1)

    ena.duty_u16(20000)
    enb.duty_u16(20000)

def detener():
    ena.duty_u16(0)
    enb.duty_u16(0)

while True:

    if uart.any():

        orden = uart.readline()

        if orden:

            orden = orden.decode().strip()

            if orden == "F":
                led1.value(0)
                led2.value(0)
                avanzar()

            elif orden == "L":
                led1.value(0)
                led2.value(0)
                izquierda()

            elif orden == "R":
                led1.value(0)
                led2.value(0)
                derecha()

            elif orden == "MULTI":
                detener()
                led1.value(1)
                led2.value(1)

            elif orden == "SEARCH":
                led1.value(0)
                led2.value(0)
                buscar()

    time.sleep(0.02)
