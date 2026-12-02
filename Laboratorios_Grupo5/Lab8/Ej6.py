import cv2

camara = cv2.VideoCapture(0)

while True:

    ret, img = camara.read()

    if ret == False:
        break

    gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    bordes = cv2.Canny(gris, 100, 200)

    contornos, _ = cv2.findContours(
        bordes, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    cv2.drawContours(img, contornos, -1, (0, 255, 0), 2)

    cv2.imshow("Camara", img)
    cv2.imshow("Bordes", bordes)

    if cv2.waitKey(1) == 27:
        break

camara.release()
cv2.destroyAllWindows()