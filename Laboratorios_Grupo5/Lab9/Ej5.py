
import cv2
import serial
import time

# Comunicacion con Pico
pico = serial.Serial('/dev/serial0', 115200)
time.sleep(2)

# Abrir camara
camara = cv2.VideoCapture(0)

# Detector de fondo
fondo = cv2.createBackgroundSubtractorMOG2()

while True:

    ret, frame = camara.read()

    if not ret:
        break

    mascara = fondo.apply(frame)

    contornos, _ = cv2.findContours(
        mascara,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    alto, ancho = frame.shape[:2]

    objeto = False

    for c in contornos:

        area = cv2.contourArea(c)

        if area > 1500:

            x, y, w, h = cv2.boundingRect(c)

            cx = x + w // 2

            objeto = True

            cv2.rectangle(
                frame, (x,y), (x+w,y+h),
                (0,255,0), 2
            )

            # Decidir direccion
            if cx < ancho // 3:
                pico.write(b'L\n')

            elif cx > 2 * ancho // 3:
                pico.write(b'R\n')

            else:
                pico.write(b'F\n')

            break

    if not objeto:
        pico.write(b'S\n')

    cv2.imshow("Robot seguidor", frame)

    if cv2.waitKey(30) == 27:
        break

camara.release()
pico.close()
cv2.destroyAllWindows()
