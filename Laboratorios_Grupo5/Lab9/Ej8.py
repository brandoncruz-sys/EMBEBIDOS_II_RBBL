
import cv2
import numpy as np

# Abrir imagen
img = cv2.imread("figuras.png")

# Convertir a HSV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Separar las figuras del fondo
mascara = cv2.inRange(
    hsv,
    np.array([0, 60, 50]),
    np.array([180, 255, 255])
)

# Buscar contornos
contornos, _ = cv2.findContours(
    mascara,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

for c in contornos:

    area = cv2.contourArea(c)

    if area > 1000:

        # Aproximar figura
        epsilon = 0.02 * cv2.arcLength(c, True)

        approx = cv2.approxPolyDP(
            c, epsilon, True
        )

        # Cantidad de lados
        lados = len(approx)

        if lados == 3:
            figura = "Triangulo"

        elif lados == 4:

            x, y, w, h = cv2.boundingRect(c)

            if 0.9 < w / h < 1.1:
                figura = "Cuadrado"
            else:
                figura = "Rectangulo"

        elif lados == 5:
            figura = "Pentagono"

        elif lados == 6:
            figura = "Hexagono"

        else:
            figura = "Circulo"

        # Calcular color promedio
        mask = np.zeros(hsv.shape[:2], dtype="uint8")
        cv2.drawContours(mask, [c], -1, 255, -1)

        color = cv2.mean(hsv, mask=mask)

        h = color[0]
        s = color[1]

        if s < 50:
            nombre_color = "Sin color"

        elif h < 10 or h > 170:
            nombre_color = "Rojo"

        elif h < 25:
            nombre_color = "Naranja"

        elif h < 35:
            nombre_color = "Amarillo"

        elif h < 85:
            nombre_color = "Verde"

        elif h < 100:
            nombre_color = "Celeste"

        elif h < 130:
            nombre_color = "Azul"

        else:
            nombre_color = "Morado"

        # Obtener posicion
        x, y, w, h = cv2.boundingRect(c)

        # Dibujar contorno
        cv2.drawContours(
            img, [approx], -1, (0, 0, 0), 2
        )

        # Mostrar resultado
        cv2.putText(
            img,
            figura + " " + nombre_color,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 0),
            2
        )

# Mostrar imagen final
cv2.imshow("Figuras detectadas", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
