import socket

MAC_RASPBERRY = "2C:CF:67:0B:5A:C8"
PUERTO = 1

cliente = socket.socket(socket.AF_BLUETOOTH, socket.SOCK_STREAM, socket.BTPROTO_RFCOMM)
cliente.connect((MAC_RASPBERRY, PUERTO))

print("Conectado a Raspberry")

while True:
    dato = cliente.recv(1024)

    if dato:
        print(dato.decode().strip())