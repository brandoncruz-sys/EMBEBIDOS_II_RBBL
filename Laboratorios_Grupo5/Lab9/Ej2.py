
import cv2

# Abrir camara
camara = cv2.VideoCapture(2)

# Crear detector de fondo
fondo = cv2.createBackgroundSubtractorMOG2()

while True:

    # Capturar imagen
    ret, img = camara.read()

    if not ret:
        break

    # Eliminar fondo
    mascara = fondo.apply(img)

    # Buscar contornos
    contornos, _ = cv2.findContours(
        mascara,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    alto, ancho = img.shape[:2]

    # Revisar objetos
    for c in contornos:

        area = cv2.contourArea(c)

        if area > 1000:

            x, y, w, h = cv2.boundingRect(c)

            # Centro del objeto
            cx = x + w // 2
            cy = y + h // 2

            # Comprobar si esta en el centro
            if (ancho//3 < cx < 2*ancho//3 and
                alto//3 < cy < 2*alto//3):

                cv2.putText(
                    img,
                    "Object Detected",
                    (ancho-250, alto-20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0,255,0),
                    2
                )

    # Mostrar imagenes
    cv2.imshow("Camara", img)
    cv2.imshow("Fondo eliminado", mascara)

    # Salir con ESC
    if cv2.waitKey(30) == 27:
        break

camara.release()
cv2.destroyAllWindows()
