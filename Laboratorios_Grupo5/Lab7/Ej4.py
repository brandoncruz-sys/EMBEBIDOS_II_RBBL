import cv2

img = cv2.imread("imagen.jpg")

cv2.imshow("Original", img)
#cambia de tamaño
img_resize = cv2.resize(img, (400, 600))
#muestra ese cambio
cv2.imshow("Resize", img_resize)
#obtiene alto y ancho
alto, ancho = img_resize.shape[:2]
# los divide
mitad_alto = alto // 2
mitad_ancho = ancho // 2

arriba = img_resize[0:mitad_alto, 0:ancho]
abajo = img_resize[mitad_alto:alto, 0:ancho]

izquierda = img_resize[0:alto, 0:mitad_ancho]
derecha = img_resize[0:alto, mitad_ancho:ancho]

cv2.imshow("Horizontal 1", arriba)
cv2.imshow("Horizontal 2", abajo)

cv2.imshow("Vertical 1", izquierda)
cv2.imshow("Vertical 2", derecha)

cuadrante1 = img_resize[0:mitad_alto, 0:mitad_ancho]
cuadrante2 = img_resize[0:mitad_alto, mitad_ancho:ancho]
cuadrante3 = img_resize[mitad_alto:alto, 0:mitad_ancho]
cuadrante4 = img_resize[mitad_alto:alto, mitad_ancho:ancho]

cv2.imshow("Quadrant 1", cuadrante1)
cv2.imshow("Quadrant 2", cuadrante2)
cv2.imshow("Quadrant 3", cuadrante3)
cv2.imshow("Quadrant 4", cuadrante4)

cv2.waitKey(0)