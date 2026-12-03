import cv2

img = cv2.imread("imagen.jpg")
img_nueva = cv2.resize(img, (1000, 1000))

cv2.imshow ('Con el recorte',img_nueva)
cv2.imshow('Imagen original',img)
print("Original", img.shape)
print("tamaño", img_nueva.shape)
cv2.waitKey(0)
