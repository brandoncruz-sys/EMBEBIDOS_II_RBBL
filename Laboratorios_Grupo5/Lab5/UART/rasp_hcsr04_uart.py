import RPi.GPIO as GPIO
import serial
import time

TRIG = 23
ECHO = 24

GPIO.setmode(GPIO.BCM)

GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

ser = serial.Serial('/dev/serial0', 9600, timeout=1)

GPIO.output(TRIG, False)

print("HC-SR04 + UART iniciado")
time.sleep(2)

try:
    while True:

        # Pulso de disparo
        GPIO.output(TRIG, True)
        time.sleep(0.00001)
        GPIO.output(TRIG, False)

        # Esperar inicio del ECHO
        while GPIO.input(ECHO) == 0:
            inicio = time.time()

        # Esperar fin del ECHO
        while GPIO.input(ECHO) == 1:
            fin = time.time()

        duracion = fin - inicio

        # Distancia en cm
        distancia = duracion * 17150
        distancia = round(distancia, 2)

        print("Distancia:", distancia, "cm")

        # Enviar distancia a Pico W
        ser.write((str(distancia) + "\n").encode())

        time.sleep(0.5)

except KeyboardInterrupt:
    print("\nPrograma detenido")

finally:
    GPIO.cleanup()
    ser.close()