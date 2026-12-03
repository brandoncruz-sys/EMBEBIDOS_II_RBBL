
import cv2
import serial
import time

# Comunicacion con Pico
pico = serial.Serial('/dev/serial0', 115200)
time.sleep(2)

# Camara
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

    objetos = []

    for c in contornos:

        area = cv2.contourArea(c)

        if area > 1500:

            x, y, w, h = cv2.boundingRect(c)

            cx = x + w // 2

            objetos.append(cx)

            cv2.rectangle(
                frame, (x,y), (x+w,y+h),
                (0,255,0), 2
            )

    cantidad = len(objetos)

    if cantidad == 0:

        pico.write(b'SEARCH\n')

    elif cantidad >= 2:

        pico.write(b'MULTI\n')

    else:

        cx = objetos[0]

        if cx < ancho // 3:
            pico.write(b'L\n')

        elif cx > 2 * ancho // 3:
            pico.write(b'R\n')

        else:
            pico.write(b'F\n')

    cv2.putText(
        frame,
        "Objetos: " + str(cantidad),
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1, (0,255,0), 2
    )

    cv2.imshow("Seguimiento de objetos", frame)

    if cv2.waitKey(30) == 27:
        break

camara.release()
pico.close()
cv2.destroyAllWindows()
