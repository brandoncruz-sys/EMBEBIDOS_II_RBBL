import cv2

img = cv2.imread("imagen.png")

gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

_, umbral = cv2.threshold(gris, 127, 255, cv2.THRESH_BINARY)

contornos, jerarquia = cv2.findContours(
    umbral, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

cv2.drawContours(img, contornos, -1, (0, 255, 0), 2)

cv2.imshow("Imagen original", img)
cv2.imshow("Umbral", umbral)

print("Objetos encontrados:", len(contornos))

cv2.waitKey(0)
cv2.destroyAllWindows()