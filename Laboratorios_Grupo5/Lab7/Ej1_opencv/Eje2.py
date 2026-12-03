import cv2

def convertir_gris(img):
    gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return gris

img = cv2.imread("colors/rojo.jpeg")
img_gris = convertir_gris(img)

cv2.imshow("Original", img)
cv2.imshow("Gris", img_gris)
cv2.waitKey(0)