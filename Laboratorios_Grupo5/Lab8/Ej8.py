import cv2

camara = cv2.VideoCapture(0)

fondo = cv2.createBackgroundSubtractorMOG2()

while True:

    ret, frame = camara.read()

    if not ret:
        break

    # Detectar movimiento
    mascara = fondo.apply(frame)

    # Limpiar imagen
    mascara = cv2.medianBlur(mascara, 5)

    # Encontrar contornos
    contornos, jerarquia = cv2.findContours(
        mascara,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    objetos = 0

    for contorno in contornos:

        area = cv2.contourArea(contorno)

        if area > 1000:

            objetos += 1

            # Dibujar contorno
            cv2.drawContours(
                frame, [contorno], -1, (0, 255, 0), 2
            )

    # Mostrar cantidad
    cv2.putText(
        frame,
        "Objetos: " + str(objetos),
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Objetos detectados", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camara.release()
cv2.destroyAllWindows()