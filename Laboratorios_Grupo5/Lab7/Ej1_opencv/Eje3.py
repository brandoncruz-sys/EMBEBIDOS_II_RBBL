import cv2

class Imagen:
    def __init__(self, img):
        self.img = img

    def mostrar_rgb(self):
        rgb = cv2.cvtColor(self.img, cv2.COLOR_BGR2RGB)
        cv2.imshow("RGB", rgb)

    def mostrar_hsv(self):
        hsv = cv2.cvtColor(self.img, cv2.COLOR_BGR2HSV)
        cv2.imshow("HSV", hsv)

    def mostrar_gris(self):
        gris = cv2.cvtColor(self.img, cv2.COLOR_BGR2GRAY)
        cv2.imshow("Grayscale", gris)

img = cv2.imread("colors/rojo.jpeg")

imagen = Imagen(img)

imagen.mostrar_rgb()
imagen.mostrar_hsv()
imagen.mostrar_gris()

cv2.waitKey(0)