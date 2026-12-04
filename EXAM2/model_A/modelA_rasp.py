import cv2
import numpy as np
import serial
import time

from ai_edge_litert.interpreter import Interpreter

# CONEXION CON PICO
pico= serial.Serial("/dev/serial0",9600,timeout=0.1)

time.sleep(2)

# CARGAR MODELO
interpreter = Interpreter(
    model_path="../modelos/modelo_botellas.tflite"
)

interpreter.allocate_tensors()

entrada = interpreter.get_input_details()
salida = interpreter.get_output_details()

print("Modelo cargado")

# CLASES
clases = ["Coca-Cola", "Fanta", "Salvietti", "Sprite"]

# CAMARA
camara = cv2.VideoCapture(0)

if not camara.isOpened():
    print("Error al abrir camara")
    exit()

print("Camara conectada")
print("Presiona B para guardar el fondo vacio")
print("Presiona Q para salir")

fondo = None

tiempo_sin_botella = None

ultimo_led = ""
ultimo_motor = ""

# BUCLE PRINCIPAL
while True:

    correcto, imagen = camara.read()

    if not correcto:
        break

    ahora = time.time()

    # SI NO TENEMOS FONDO
    if fondo is None:

        cv2.putText(imagen,"Presiona B con el fondo vacio",(20, 40),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0, 255, 255),2)

    else:

        # COMPARAR CON EL FONDO
        gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

        diferencia = cv2.absdiff(gris, fondo)

        _, mascara = cv2.threshold(
            diferencia, 25, 255, cv2.THRESH_BINARY
        )

        porcentaje = cv2.countNonZero(mascara) / mascara.size

        if porcentaje > 0.01:

            tiempo_sin_botella = None

            # PREPARAR IMAGEN
            img = cv2.resize(imagen, (224, 224))

            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            img = img.astype("float32") / 255.0

            img = np.expand_dims(img, axis=0)

            # CLASIFICAR
            interpreter.set_tensor(
                entrada[0]["index"], img
            )

            interpreter.invoke()

            resultado = interpreter.get_tensor(
                salida[0]["index"]
            )[0]

            indice = np.argmax(resultado)

            nombre = clases[indice]

            confianza = resultado[indice] * 100

            # ACCIONES
            if confianza >= 60:

                if nombre == "Coca-Cola":
                    comando = "C"

                elif nombre == "Fanta":
                    comando = "F"

                else:
                    comando = "O"

            else:
                comando = "O"

            if comando != ultimo_led:
                pico.write((comando + "\n").encode())
                ultimo_led = comando

            # APAGAR MOTOR
            if ultimo_motor != "M0":
                pico.write(b"M0\n")
                ultimo_motor = "M0"

            texto = nombre + " " + str(round(confianza, 1)) + "%"

            cv2.putText(
                imagen,
                texto,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        else:

            # NO HAY BOTELLA
            if tiempo_sin_botella is None:
                tiempo_sin_botella = ahora

            # CAMBIAR LEDS A 3 SEGUNDOS
            if ultimo_led != "O":
                pico.write(b"O\n")
                ultimo_led = "O"

            # ESPERAR 3 SEGUNDOS
            if ahora - tiempo_sin_botella >= 3:

                if ultimo_motor != "M50":
                    pico.write(b"M50\n")
                    ultimo_motor = "M50"

                texto = "SIN BOTELLA - MOTOR 50%"

            else:

                if ultimo_motor != "M0":
                    pico.write(b"M0\n")
                    ultimo_motor = "M0"

                texto = "ESPERANDO BOTELLA"

            cv2.putText(
                imagen,
                texto,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

    cv2.imshow("CLASIFICADOR MODEL A", imagen)

    tecla = cv2.waitKey(1) & 0xFF

    # CAPTURAR FONDO
    if tecla == ord("b"):

        fondo = cv2.cvtColor(
            imagen.copy(),
            cv2.COLOR_BGR2GRAY
        )

        tiempo_sin_botella = None

        pico.write(b"M0\n")
        ultimo_motor = "M0"

        print("Fondo guardado")

    # SALIR
    elif tecla == ord("q"):
        break


# FINALIZAR
pico.write(b"M0\n")
pico.write(b"OFF\n")

camara.release()

cv2.destroyAllWindows()

pico.close()

print("Sistema finalizado")