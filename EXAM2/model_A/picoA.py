from machine import UART, Pin, PWM, Timer
import time


uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))
led_coca  = Pin(22, Pin.OUT)
led_fanta = Pin(26, Pin.OUT)

in1 = Pin(6, Pin.OUT)
in2 = Pin(7, Pin.OUT)
ena = PWM(Pin(10))
ena.freq(1000)

VELOCIDAD_50 = 32768  


modo_led = ""
encendido = False

def apagar_leds():
    led_coca.value(0)
    led_fanta.value(0)


def parpadear(timer):
    global encendido
    apagar_leds()
    
    if modo_led == "":
        return

    encendido = not encendido
    
    if encendido:
        if modo_led == "C":
            led_coca.value(1)
        elif modo_led == "F":
            led_fanta.value(1)
        elif modo_led == "O":
            
            led_coca.value(1)
            led_fanta.value(1)

reloj = Timer()


def cambiar_velocidad(ms):
    reloj.init(period=ms, mode=Timer.PERIODIC, callback=parpadear)


cambiar_velocidad(500)


while True:
    if uart.any():
        dato = uart.readline()
        if dato:
            orden = dato.decode().strip().upper()
            
            
            if orden == "C" or orden == "F":
                modo_led = orden
                cambiar_velocidad(500)  
                
            elif orden == "O":
                modo_led = "O"
                cambiar_velocidad(200)  
                
            
            elif orden == "M50":
                in1.value(1)
                in2.value(0)
                ena.duty_u16(VELOCIDAD_50)
                
            elif orden == "M0":
                in1.value(0)
                in2.value(0)
                ena.duty_u16(0)
                
            elif orden == "OFF":
                modo_led = ""
                apagar_leds()
                ena.duty_u16(0)
                
    time.sleep(0.05)