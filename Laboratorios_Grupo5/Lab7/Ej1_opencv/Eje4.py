import cv2
import numpy as np

img = cv2.imread("imagen.jpg")

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

rojo_bajo = np.array([0, 100, 100])
rojo_alto = np.array([10, 255, 255])

mascara_rojo = cv2.inRange(hsv, rojo_bajo, rojo_alto)

if cv2.countNonZero(mascara_rojo) > 0:
    print("Rojo detectado")






"""
import cv2
import serial
import time

pico = serial.Serial("/dev/ttyACM0", 115200)
time.sleep(2)

camara = cv2.VideoCapture(0)

while True:
    check, frame = camara.read()

    b, g, r, x = cv2.mean(frame)

    if r > g and r > b:
        print("Rojo")
        pico.write(b"R")

    elif g > r and g > b:
        print("Verde")
        pico.write(b"G")

    elif b > r and b > g:
        print("Azul")
        pico.write(b"B")

    cv2.imshow("Camara", frame)

    if cv2.waitKey(1) == 27:
        break

camara.release()
pico.close()
"""


"""
import sys

while True:
    dato = sys.stdin.read(1)

    if dato == "R":
        print("Rojo")

    elif dato == "G":
        print("Verde")

    elif dato == "B":
        print("Azul")   
"""