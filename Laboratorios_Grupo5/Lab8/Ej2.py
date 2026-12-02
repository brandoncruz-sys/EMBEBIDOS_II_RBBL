import cv2

class Camara:

    def iniciar(self):

        camara = cv2.VideoCapture(2)

        while True:

            ret, img = camara.read()

            if ret == False:
                break

            tecla = cv2.waitKey(1)

            if tecla == ord('1'):
                resultado = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            elif tecla == ord('2'):
                resultado = cv2.Canny(img, 100, 200)

            elif tecla == ord('3'):
                resultado = cv2.GaussianBlur(img, (15, 15), 0)

            else:
                resultado = img

            cv2.imshow("Camara con filtros", resultado)

            if tecla == 27:
                break

        camara.release()
        cv2.destroyAllWindows()


programa = Camara()
programa.iniciar()