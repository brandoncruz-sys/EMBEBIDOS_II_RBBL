import cv2
import os

class Captura:

    def iniciar(self):

        os.makedirs("Captures", exist_ok=True)

        camara = cv2.VideoCapture(0)

        numero = 1

        while True:

            ret, img = camara.read()

            if ret == False:
                break

            cv2.imshow("F para capturar", img)

            tecla = cv2.waitKey(1)

            if tecla == ord('f'):

                cv2.imwrite("Captures/image" + str(numero) + ".jpg", img)

                print("Imagen guardada")

                numero = numero + 1

            if tecla == 27:
                break

        camara.release()
        cv2.destroyAllWindows()

        # Procesar la ultima imagen
        if numero > 1:

            img = cv2.imread("Captures/image" + str(numero-1) + ".jpg")

            gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            alto, ancho = gris.shape

            parte1 = gris[:alto//2, :ancho//2]
            parte2 = gris[:alto//2, ancho//2:]
            parte3 = gris[alto//2:, :ancho//2]
            parte4 = gris[alto//2:, ancho//2:]

            fila1 = cv2.hconcat([parte1, parte2])
            fila2 = cv2.hconcat([parte3, parte4])

            resultado = cv2.vconcat([fila1, fila2])

            cv2.imshow("Imagen procesada", resultado)

            cv2.waitKey(0)
            cv2.destroyAllWindows()


programa = Captura()
programa.iniciar()