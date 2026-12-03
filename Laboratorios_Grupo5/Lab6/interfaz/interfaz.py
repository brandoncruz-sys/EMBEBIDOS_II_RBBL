import tkinter as tk

motor1_estado = False

def motor1():
    global motor1_estado

    motor1_estado = not motor1_estado

    if motor1_estado:
        print("MOTOR1:ON")
    else:
        print("MOTOR1:OFF")

ventana = tk.Tk()

ventana.title("Control del Vehículo")
ventana.geometry("800x600")

boton_motor1 = tk.Button(
    ventana,
    text="MOTOR 1",
    command=motor1
)

boton_motor1.pack()

ventana.mainloop()