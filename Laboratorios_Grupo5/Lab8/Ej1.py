import cv2

video = cv2.VideoCapture("video.avi")

while True:

    ret, img = video.read()

    if ret == False:
        break

    img = cv2.resize(img, (400, 600))

    # Detectar bordes
    gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    bordes = cv2.Canny(gris, 100, 200)

    # Dividir en dos mitades
    mitad1 = img[:, :200]
    mitad2 = img[:, 200:]

    dos = cv2.hconcat([mitad1, mitad2])

    # Dividir en cuatro cuadrantes
    arriba1 = img[:300, :200]
    arriba2 = img[:300, 200:]
    abajo1 = img[300:, :200]
    abajo2 = img[300:, 200:]

    fila1 = cv2.hconcat([arriba1, arriba2])
    fila2 = cv2.hconcat([abajo1, abajo2])

    cuatro = cv2.vconcat([fila1, fila2])

    cv2.imshow("Video original", img)
    cv2.imshow("Bordes", bordes)
    cv2.imshow("Dos mitades", dos)
    cv2.imshow("Cuatro cuadrantes", cuatro)

    if cv2.waitKey(25) == 27:
        break

video.release()
cv2.destroyAllWindows()