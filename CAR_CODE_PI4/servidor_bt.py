import socket

class ServidorBluetooth:

    def __init__(self):
        self.puerto = 1
        self.server = socket.socket(
            socket.AF_BLUETOOTH,
            socket.SOCK_STREAM,
            socket.BTPROTO_RFCOMM
        )
        self.server.bind(("00:00:00:00:00:00", self.puerto))
        self.server.listen(1)
        print("Bluetooth listo. Esperando conexion...")

    def esperar_conexion(self):
        cliente, direccion = self.server.accept()
        print("Dispositivo conectado:", direccion[0])
        return cliente

    def cerrar(self):
        self.server.close()
        print("Servidor Bluetooth cerrado")