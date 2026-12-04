import serial
import time


class ControladorUART:

    def __init__(self):

        self.puerto = "/dev/serial0"
        self.baudrate = 115200

        self.conexion = serial.Serial(
            self.puerto,
            self.baudrate,
            timeout=1
        )

        time.sleep(1)

        print(
            "UART inicializado en",
            self.puerto,
            "a",
            self.baudrate,
            "baudios"
        )


    def enviar(self, comando):

        if not self.conexion.is_open:
            return

        comandos = comando.split("\n")

        for cmd in comandos:

            cmd = cmd.strip()

            if cmd == "":
                continue

            mensaje = cmd + "\r\n"

            self.conexion.write(
                mensaje.encode("utf-8")
            )

            self.conexion.flush()

            time.sleep(0.001)


    def cerrar(self):

        if self.conexion.is_open:

            self.conexion.close()

            print("Puerto UART cerrado")