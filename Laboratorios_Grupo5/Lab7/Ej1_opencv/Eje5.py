import cv2

camara = cv2.VideoCapture(2)

modo = "rgb"

while True:
    check, frame = camara.read()

    if modo == "gris":
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Camara", frame)

    tecla = cv2.waitKey(1)

    if tecla == 97:
        modo = "gris"

    elif tecla == ord("r"):
        modo = "rgb"

    elif tecla == 27:
        break

camara.release()
cv2.destroyAllWindows()