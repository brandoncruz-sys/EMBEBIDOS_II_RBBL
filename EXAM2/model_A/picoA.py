from machine import UART, Pin, PWM, Timer
import time


uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))
led_coca  = Pin(22, Pin.OUT)
led_fanta = Pin(26, Pin.OUT)

in1 = Pin(6, Pin.OUT)
in2 = Pin(7, Pin.OUT)
in3 = Pin(8, Pin.OUT)
in4 = Pin(9, Pin.OUT)

ena = PWM(Pin(10))
enb = PWM(Pin(11))
ena.freq(1000)
enb.freq(1000)

VELOCIDAD = 52428  


comando = ""
encendido = False

def apagar_salidas():
    led_coca.value(0)
    led_fanta.value(0)
    ena.duty_u16(0)
    enb.duty_u16(0)
    in1.value(0)
    in2.value(0)
    in3.value(0)
    in4.value(0)


def parpadear(timer):
    global encendido
    
    apagar_salidas()
    



    encendido = not encendido
    
    if encendido:
        if comando == "C":
            led_coca.value(1)
        elif comando == "F":
            led_fanta.value(1)
        elif comando == "S":
            in1.value(1)
            ena.duty_u16(VELOCIDAD)
        elif comando == "V" or comando == "0":
            in3.value(1)
            enb.duty_u16(VELOCIDAD)


reloj = Timer()
reloj.init(period=500, mode=Timer.PERIODIC, callback=parpadear)

apagar_salidas()

while True:
    if uart.any():
        dato = uart.readline()
        if dato:
            letra = dato.decode().strip().upper()
            
            if letra in ("C", "F", "S", "V", "0"):
                comando = letra
            else:
                comando = ""
                apagar_salidas()
                
    time.sleep(0.05)