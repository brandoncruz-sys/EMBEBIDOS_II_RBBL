
import cv2
import numpy as np

# Abrir imagen
img = cv2.imread("monedas_2.jpg")

# Convertir a escala de grises
gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Suavizar imagen
gris = cv2.medianBlur(gris, 5)

# Detectar circulos
monedas = cv2.HoughCircles(
    gris,
    cv2.HOUGH_GRADIENT,
    1.2,
    250,
    param1=100,
    param2=55,
    minRadius=130,
    maxRadius=210
)

# Contar monedas
cantidad = 0

if monedas is not None:

    monedas = np.uint16(np.around(monedas))

    for x, y, r in monedas[0]:

        cantidad += 1

        # Dibujar circulo
        cv2.circle(img, (x, y), r, (0, 255, 0), 3)

        # Mostrar numero
        cv2.putText(
            img, str(cantidad),
            (x, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            1, (0, 0, 255), 2
        )

# Mostrar resultado
cv2.putText(
    img, "Monedas: " + str(cantidad),
    (30, 50),
    cv2.FONT_HERSHEY_SIMPLEX,
    1, (255, 0, 0), 2
)

cv2.imshow("Conteo de monedas", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
