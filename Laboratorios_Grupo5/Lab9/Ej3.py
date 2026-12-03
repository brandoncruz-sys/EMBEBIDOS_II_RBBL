
import cv2

# Abrir video
video = cv2.VideoCapture("bouncing.mp4")

# Crear detector de fondo
fondo = cv2.createBackgroundSubtractorMOG2()

while True:

    # Leer video
    ret, frame = video.read()

    if not ret:
        break

    # Eliminar fondo
    mascara = fondo.apply(frame)

    # Buscar contornos
    contornos, _ = cv2.findContours(
        mascara,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Dibujar contornos
    for c in contornos:

        area = cv2.contourArea(c)

        if area > 500:
            cv2.drawContours(
                frame, [c], -1,
                (0, 255, 0), 2
            )

    # Mostrar resultados
    cv2.imshow("Video con contornos", frame)
    cv2.imshow("Fondo eliminado", mascara)

    # Salir con ESC
    if cv2.waitKey(30) == 27:
        break

video.release()
cv2.destroyAllWindows()
