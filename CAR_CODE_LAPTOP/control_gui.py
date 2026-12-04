import tkinter as tk
import socket
import threading

from xbox_robot import iniciar_xbox

MAC_ADDRESS = "D8:3A:DD:1D:C3:91"
PORT = 1

cliente_bt = None
bluetooth_conectado = False

modo_xbox = False
emergencia_activa = False

motor1_activo = False
motor2_activo = False
luces_activas = False
buzzer_activo = False

memoria_velocidad = 50


def conectar_bluetooth():
    global cliente_bt, bluetooth_conectado

    if bluetooth_conectado:
        lbl_estado.config(text="Bluetooth ya conectado")
        return

    try:
        cliente_bt = socket.socket(socket.AF_BLUETOOTH, socket.SOCK_STREAM, socket.BTPROTO_RFCOMM)
        cliente_bt.connect((MAC_ADDRESS, PORT))
        bluetooth_conectado = True
        lbl_estado.config(text="Bluetooth conectado")

    except Exception as error:
        bluetooth_conectado = False
        lbl_estado.config(text="Error Bluetooth")
        print("Error:", error)


def enviar_comando(comando):
    global bluetooth_conectado

    if not bluetooth_conectado:
        return False

    try:
        mensaje = comando + "\n"
        cliente_bt.sendall(mensaje.encode("utf-8"))
        return True

    except Exception:
        bluetooth_conectado = False
        return False


def obtener_modo():
    return modo_xbox


def obtener_emergencia():
    return emergencia_activa


def actualizar_estado_xbox(conectado):
    def actualizar():
        if conectado:
            lbl_estado_xbox.config(text="Mando XBOX: Conectado", fg="green")
        else:
            lbl_estado_xbox.config(text="Mando XBOX: Desconectado", fg="red")

    ventana.after(0, actualizar)


def cambiar_modo():
    global modo_xbox, motor1_activo, motor2_activo

    if emergencia_activa:
        lbl_info.config(text="Emergencia activa")
        return

    enviar_comando("STOP1\nSTOP2")

    motor1_activo = False
    motor2_activo = False

    actualizar_botones_motores()

    modo_xbox = not modo_xbox

    if modo_xbox:
        btn_modo.config(text="Modo: XBOX")
        lbl_info.config(text="Control mediante Xbox")
    else:
        btn_modo.config(text="Modo: INTERFAZ")
        lbl_info.config(text="Control mediante interfaz")


def control_disponible():
    if emergencia_activa:
        lbl_info.config(text="Emergencia activa")
        return False

    if modo_xbox:
        lbl_info.config(text="El Xbox tiene el control")
        return False

    return True


def adelante():
    global motor1_activo, motor2_activo

    if not control_disponible():
        return

    enviar_comando("DIR1:ADELANTE\nDIR2:ADELANTE\nMOTOR1\nMOTOR2")

    motor1_activo = True
    motor2_activo = True

    actualizar_botones_motores()
    lbl_info.config(text="Robot avanzando")


def atras():
    global motor1_activo, motor2_activo

    if not control_disponible():
        return

    enviar_comando("DIR1:ATRAS\nDIR2:ATRAS\nMOTOR1\nMOTOR2")

    motor1_activo = True
    motor2_activo = True

    actualizar_botones_motores()
    lbl_info.config(text="Robot retrocediendo")


def izquierda():
    global motor1_activo, motor2_activo

    if not control_disponible():
        return

    enviar_comando("DIR1:ATRAS\nDIR2:ADELANTE\nMOTOR1\nMOTOR2")

    motor1_activo = True
    motor2_activo = True

    actualizar_botones_motores()
    lbl_info.config(text="Girando izquierda")


def derecha():
    global motor1_activo, motor2_activo

    if not control_disponible():
        return

    enviar_comando("DIR1:ADELANTE\nDIR2:ATRAS\nMOTOR1\nMOTOR2")

    motor1_activo = True
    motor2_activo = True

    actualizar_botones_motores()
    lbl_info.config(text="Girando derecha")


def detener_motores():
    global motor1_activo, motor2_activo

    if emergencia_activa:
        return

    enviar_comando("STOP1\nSTOP2")

    motor1_activo = False
    motor2_activo = False

    actualizar_botones_motores()
    lbl_info.config(text="Motores detenidos")


def toggle_motor1():
    global motor1_activo

    if not control_disponible():
        return

    motor1_activo = not motor1_activo

    if motor1_activo:
        enviar_comando("DIR1:ADELANTE\nMOTOR1")
    else:
        enviar_comando("STOP1")

    actualizar_botones_motores()


def toggle_motor2():
    global motor2_activo

    if not control_disponible():
        return

    motor2_activo = not motor2_activo

    if motor2_activo:
        enviar_comando("DIR2:ADELANTE\nMOTOR2")
    else:
        enviar_comando("STOP2")

    actualizar_botones_motores()


def actualizar_botones_motores():
    if motor1_activo:
        btn_motor1.config(text="Motor 1: ON", bg="green", fg="white")
    else:
        btn_motor1.config(text="Motor 1: OFF", bg="gray", fg="black")

    if motor2_activo:
        btn_motor2.config(text="Motor 2: ON", bg="green", fg="white")
    else:
        btn_motor2.config(text="Motor 2: OFF", bg="gray", fg="black")


def cambiar_velocidad(valor):
    global memoria_velocidad

    if emergencia_activa:
        return

    velocidad = int(float(valor))
    memoria_velocidad = velocidad

    enviar_comando("SPEED1:" + str(velocidad) + "\nSPEED2:" + str(velocidad))
    lbl_info.config(text="Velocidad: " + str(velocidad) + "%")


def subir_velocidad_xbox():
    if emergencia_activa:
        return

    nueva_velocidad = memoria_velocidad + 5

    if nueva_velocidad > 100:
        nueva_velocidad = 100

    ventana.after(0, lambda: slider_velocidad.set(nueva_velocidad))


def bajar_velocidad_xbox():
    if emergencia_activa:
        return

    nueva_velocidad = memoria_velocidad - 5

    if nueva_velocidad < 0:
        nueva_velocidad = 0

    ventana.after(0, lambda: slider_velocidad.set(nueva_velocidad))


def toggle_luces():
    global luces_activas

    if not control_disponible():
        return

    luces_activas = not luces_activas

    if luces_activas:
        enviar_comando("LIGHT_ALL:ON")
        btn_luces.config(text="Luces: ON", bg="green", fg="white")
    else:
        enviar_comando("LIGHT_ALL:OFF")
        btn_luces.config(text="Luces: OFF", bg="gray", fg="black")


def toggle_buzzer():
    global buzzer_activo

    if not control_disponible():
        return

    buzzer_activo = not buzzer_activo

    if buzzer_activo:
        enviar_comando("BUZZER1:ON")
        btn_buzzer.config(text="Bocina: ON", bg="green", fg="white")
    else:
        enviar_comando("BUZZER1:OFF")
        btn_buzzer.config(text="Bocina: OFF", bg="gray", fg="black")


def toggle_estop():
    global emergencia_activa

    if not bluetooth_conectado:
        lbl_info.config(text="Primero conecta Bluetooth")
        return

    enviar_comando("ESTOP")
    emergencia_activa = not emergencia_activa

    if emergencia_activa:
        btn_estop.config(text="REANUDAR SISTEMA", bg="yellow", fg="black")
        slider_velocidad.config(state="disabled")
        lbl_info.config(text="EMERGENCIA ACTIVADA")
    else:
        btn_estop.config(text="EMERGENCY STOP", bg="red", fg="white")
        slider_velocidad.config(state="normal")
        lbl_info.config(text="Sistema reanudado")


def toggle_estop_xbox():
    ventana.after(0, toggle_estop)


def cerrar_programa():
    global cliente_bt

    try:
        if cliente_bt is not None:
            cliente_bt.close()
    except Exception:
        pass

    ventana.destroy()


ventana = tk.Tk()
ventana.title("Control del Robot")
ventana.geometry("800x750")
ventana.resizable(False, False)

titulo = tk.Label(ventana, text="CONTROL DEL ROBOT", font=("Arial", 18, "bold"))
titulo.pack(pady=15)

frame_superior = tk.Frame(ventana)
frame_superior.pack(pady=5)

btn_conectar = tk.Button(frame_superior, text="Conectar Bluetooth", width=20, height=2, command=conectar_bluetooth)
btn_conectar.grid(row=0, column=0, padx=10)

btn_modo = tk.Button(frame_superior, text="Modo: INTERFAZ", width=20, height=2, command=cambiar_modo)
btn_modo.grid(row=0, column=1, padx=10)

btn_estop = tk.Button(frame_superior, text="EMERGENCY STOP", width=20, height=2, bg="red", fg="white", command=toggle_estop)
btn_estop.grid(row=0, column=2, padx=10)

lbl_estado = tk.Label(ventana, text="Bluetooth desconectado")
lbl_estado.pack(pady=2)

lbl_estado_xbox = tk.Label(ventana, text="Mando XBOX: Buscando...", fg="orange")
lbl_estado_xbox.pack(pady=2)

frame_principal = tk.Frame(ventana)
frame_principal.pack(pady=10)

frame_izquierda = tk.Frame(frame_principal, bd=2, relief="groove")
frame_izquierda.grid(row=0, column=0, padx=15)

tk.Label(frame_izquierda, text="MOVIMIENTO", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=3, pady=10)

tk.Button(frame_izquierda, text="ADELANTE", width=12, height=2, command=adelante).grid(row=1, column=1, pady=5)
tk.Button(frame_izquierda, text="IZQUIERDA", width=12, height=2, command=izquierda).grid(row=2, column=0, padx=5)
tk.Button(frame_izquierda, text="STOP\nMOTORES", width=12, height=2, bg="orange", command=detener_motores).grid(row=2, column=1, padx=5)
tk.Button(frame_izquierda, text="DERECHA", width=12, height=2, command=derecha).grid(row=2, column=2, padx=5)
tk.Button(frame_izquierda, text="ATRAS", width=12, height=2, command=atras).grid(row=3, column=1, pady=10)

frame_derecha = tk.Frame(frame_principal, bd=2, relief="groove")
frame_derecha.grid(row=0, column=1, padx=15)

tk.Label(frame_derecha, text="MOTORES", font=("Arial", 13, "bold")).pack(pady=10)

btn_motor1 = tk.Button(frame_derecha, text="Motor 1: OFF", width=25, height=2, bg="gray", command=toggle_motor1)
btn_motor1.pack(pady=5)

btn_motor2 = tk.Button(frame_derecha, text="Motor 2: OFF", width=25, height=2, bg="gray", command=toggle_motor2)
btn_motor2.pack(pady=5)

btn_luces = tk.Button(frame_derecha, text="Luces: OFF", width=25, height=2, bg="gray", command=toggle_luces)
btn_luces.pack(pady=5)

btn_buzzer = tk.Button(frame_derecha, text="Bocina: OFF", width=25, height=2, bg="gray", command=toggle_buzzer)
btn_buzzer.pack(pady=5)

tk.Label(ventana, text="VELOCIDAD PWM", font=("Arial", 14, "bold")).pack(pady=(10, 0))

slider_velocidad = tk.Scale(ventana, from_=0, to=100, orient="horizontal", length=650, command=cambiar_velocidad)
slider_velocidad.set(memoria_velocidad)
slider_velocidad.pack(pady=5)

lbl_info = tk.Label(ventana, text="Sistema listo")
lbl_info.pack(pady=5)

hilo_xbox = threading.Thread(
    target=iniciar_xbox,
    args=(enviar_comando, obtener_modo, subir_velocidad_xbox, bajar_velocidad_xbox, toggle_estop_xbox, obtener_emergencia, actualizar_estado_xbox),
    daemon=True
)

hilo_xbox.start()

ventana.protocol("WM_DELETE_WINDOW", cerrar_programa)
ventana.mainloop()