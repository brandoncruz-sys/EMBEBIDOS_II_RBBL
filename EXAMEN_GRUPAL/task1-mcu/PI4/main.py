import serial

uart = serial.Serial("/dev/serial0", 115200, timeout=1)

while True:
    dato = input("Comando: ").upper()

    if dato == "L1":
        uart.write(b"FREQ=1\n")

    elif dato == "L2":
        uart.write(b"FREQ=2\n")

    elif dato == "L3":
        uart.write(b"FREQ=5\n")

    elif dato == "SALIR":
        break

uart.close()