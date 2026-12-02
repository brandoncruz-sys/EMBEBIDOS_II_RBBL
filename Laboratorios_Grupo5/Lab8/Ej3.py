import cv2
import os

class Camara:
    def __init__(self):
        self.camara = cv2.VideoCapture(3)
        self.contador = 1
        os.makedirs("Captures", exist_ok=True)

    def capturar(self):
        while True:
            check, frame = self.camara.read()

            cv2.imshow("Camara", frame)

            tecla = cv2.waitKey(1)

            if tecla == ord("c"):
                nombre = "Captures/image" + str(self.contador) + ".jpg"
                cv2.imwrite(nombre, frame)
                print("Imagen guardada:", nombre)
                self.contador = self.contador + 1

            elif tecla == 27:
                break

        self.camara.release()
        cv2.destroyAllWindows()

    def procesar(self):
        img = cv2.imread("Captures/image1.jpg")

        gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        alto, ancho = gris.shape[:2]

        mitad_alto = alto // 2
        mitad_ancho = ancho // 2

        q1 = gris[0:mitad_alto, 0:mitad_ancho]
        q2 = gris[0:mitad_alto, mitad_ancho:ancho]
        q3 = gris[mitad_alto:alto, 0:mitad_ancho]
        q4 = gris[mitad_alto:alto, mitad_ancho:ancho]

        cv2.imshow("Quadrant 1", q1)
        cv2.imshow("Quadrant 2", q2)
        cv2.imshow("Quadrant 3", q3)
        cv2.imshow("Quadrant 4", q4)

        cv2.waitKey(0)

camara = Camara()

camara.capturar()
camara.procesar()