from machine import Pin, PWM, UART
import time

uart = UART(
    0,
    baudrate=115200,
    tx=Pin(0),
    rx=Pin(1),
    timeout=20
)

M1_IN1 = Pin(2, Pin.OUT)
M1_IN2 = Pin(3, Pin.OUT)
M1_PWM = PWM(Pin(12))

M2_IN3 = Pin(21, Pin.OUT)
M2_IN4 = Pin(14, Pin.OUT)
M2_PWM = PWM(Pin(15))

LED_IZQ = PWM(Pin(17))
LED_DER = PWM(Pin(18))

BUZZER1 = PWM(Pin(19))
BUZZER2 = PWM(Pin(20))

M1_PWM.freq(1000)
M2_PWM.freq(1000)
LED_IZQ.freq(1000)
LED_DER.freq(1000)
BUZZER1.freq(2000)
BUZZER2.freq(2000)

NORMAL = 0
EMERGENCIA = 1
estado_sistema = NORMAL

motor1_estado = 0
motor2_estado = 0
luz_izq_estado = False
luz_der_estado = False
buzzer1_estado = False
buzzer2_estado = False
velocidad_motor1 = 50
velocidad_motor2 = 50

def porcentaje_pwm(porcentaje):
    porcentaje = max(0, min(100, porcentaje))
    return int(porcentaje * 65535 / 100)

def actualizar_salidas():
    
    if estado_sistema == EMERGENCIA:
        M1_PWM.duty_u16(0)
        M1_IN1.value(0)
        M1_IN2.value(0)
        M2_PWM.duty_u16(0)
        M2_IN3.value(0)
        M2_IN4.value(0)
        LED_IZQ.duty_u16(0)
        LED_DER.duty_u16(0)
        BUZZER1.duty_u16(0)
        BUZZER2.duty_u16(0)
        return

    if motor1_estado == 1:
        M1_IN1.value(1)
        M1_IN2.value(0)
        M1_PWM.duty_u16(porcentaje_pwm(velocidad_motor1))
    elif motor1_estado == -1:
        M1_IN1.value(0)
        M1_IN2.value(1)
        M1_PWM.duty_u16(porcentaje_pwm(velocidad_motor1))
    else:
        M1_PWM.duty_u16(0)
        M1_IN1.value(0)
        M1_IN2.value(0)


    if motor2_estado == 1:
        M2_IN3.value(1)
        M2_IN4.value(0)
        M2_PWM.duty_u16(porcentaje_pwm(velocidad_motor2))
    elif motor2_estado == -1:
        M2_IN3.value(0)
        M2_IN4.value(1)
        M2_PWM.duty_u16(porcentaje_pwm(velocidad_motor2))
    else:
        M2_PWM.duty_u16(0)
        M2_IN3.value(0)
        M2_IN4.value(0)


    if luz_izq_estado: LED_IZQ.duty_u16(65535)
    else: LED_IZQ.duty_u16(0)

    if luz_der_estado: LED_DER.duty_u16(65535)
    else: LED_DER.duty_u16(0)


    if buzzer1_estado: BUZZER1.duty_u16(32768)
    else: BUZZER1.duty_u16(0)

    if buzzer2_estado: BUZZER2.duty_u16(32768)
    else: BUZZER2.duty_u16(0)


def emergency_stop():
    global estado_sistema
    if estado_sistema == NORMAL:
        estado_sistema = EMERGENCIA
        actualizar_salidas()
        uart.write("OK:ESTOP:ON\n")
        print("!!! EMERGENCIA ACTIVADA !!!")
    else:
        estado_sistema = NORMAL
        actualizar_salidas()
        uart.write("OK:ESTOP:OFF\n")
        print("Sistema restaurado")

def obtener_txt_motor(estado):
    if estado == 1: return "FWD"
    elif estado == -1: return "REV"
    else: return "OFF"


def enviar_estado():
    estado = "NORMAL" if estado_sistema == NORMAL else "EMERGENCIA"
    mensaje = (
        "STATE:{},M1:{},M2:{},S1:{},S2:{},L1:{},L2:{},B1:{},B2:{}\n"
    ).format(
        estado,
        obtener_txt_motor(motor1_estado),
        obtener_txt_motor(motor2_estado),
        velocidad_motor1,
        velocidad_motor2,
        "ON" if luz_izq_estado else "OFF",
        "ON" if luz_der_estado else "OFF",
        "ON" if buzzer1_estado else "OFF",
        "ON" if buzzer2_estado else "OFF"
    )
    uart.write(mensaje)


def procesar_comando(comando):
    global motor1_estado, motor2_estado
    global luz_izq_estado, luz_der_estado
    global buzzer1_estado, buzzer2_estado
    global velocidad_motor1, velocidad_motor2

    comando = comando.strip().upper()
    print("RX:", comando)

    if comando == "ESTOP":
        emergency_stop()
        return

    if comando == "STATUS":
        enviar_estado()
        return

    if estado_sistema == EMERGENCIA:
        uart.write("ERROR:EMERGENCIA_ACTIVA\n")
        return

    if comando == "MOTOR1:FWD":
        motor1_estado = 1
        actualizar_salidas()
        uart.write("OK:MOTOR1:FWD\n")
    elif comando == "MOTOR1:REV":
        motor1_estado = -1
        actualizar_salidas()
        uart.write("OK:MOTOR1:REV\n")
    elif comando == "MOTOR1:OFF":
        motor1_estado = 0
        actualizar_salidas()
        uart.write("OK:MOTOR1:OFF\n")

    elif comando == "MOTOR2:FWD":
        motor2_estado = 1
        actualizar_salidas()
        uart.write("OK:MOTOR2:FWD\n")
    elif comando == "MOTOR2:REV":
        motor2_estado = -1
        actualizar_salidas()
        uart.write("OK:MOTOR2:REV\n")
    elif comando == "MOTOR2:OFF":
        motor2_estado = 0
        actualizar_salidas()
        uart.write("OK:MOTOR2:OFF\n")
        
    elif comando == "LIGHT_ALL:ON":
        luz_izq_estado = True
        luz_der_estado = True
        actualizar_salidas() 
        uart.write("OK:LIGHT_ALL:ON\n")
    elif comando == "LIGHT_ALL:OFF":
        luz_izq_estado = False
        luz_der_estado = False
        actualizar_salidas()
        uart.write("OK:LIGHT_ALL:OFF\n")

    elif comando == "LIGHT1:ON":
        luz_izq_estado = True
        actualizar_salidas()
        uart.write("OK:LIGHT1:ON\n")
    elif comando == "LIGHT1:OFF":
        luz_izq_estado = False
        actualizar_salidas()
        uart.write("OK:LIGHT1:OFF\n")
    elif comando == "LIGHT2:ON":
        luz_der_estado = True
        actualizar_salidas()
        uart.write("OK:LIGHT2:ON\n")
    elif comando == "LIGHT2:OFF":
        luz_der_estado = False
        actualizar_salidas()
        uart.write("OK:LIGHT2:OFF\n")

    elif comando == "BUZZER1:ON":
        buzzer1_estado = True
        actualizar_salidas()
        uart.write("OK:BUZZER1:ON\n")
    elif comando == "BUZZER1:OFF":
        buzzer1_estado = False
        actualizar_salidas()
        uart.write("OK:BUZZER1:OFF\n")

    elif comando.startswith("SPEED1:"):
        try:
            valor = int(comando.split(":", 1)[1])
            if 0 <= valor <= 100:
                velocidad_motor1 = valor
                actualizar_salidas()
                uart.write("OK:SPEED1:{}\n".format(valor))
            else:
                uart.write("ERROR:SPEED1:RANGO\n")
        except (ValueError, IndexError):
            uart.write("ERROR:SPEED1:FORMATO\n")

    elif comando.startswith("SPEED2:"):
        try:
            valor = int(comando.split(":", 1)[1])
            if 0 <= valor <= 100:
                velocidad_motor2 = valor
                actualizar_salidas()
                uart.write("OK:SPEED2:{}\n".format(valor))
            else:
                uart.write("ERROR:SPEED2:RANGO\n")
        except (ValueError, IndexError):
            uart.write("ERROR:SPEED2:FORMATO\n")
    else:
        uart.write("ERROR:COMANDO_DESCONOCIDO\n")

actualizar_salidas()
print("==============================")
print("       ROBOT - PI PICO W")
print("==============================")
print("Estado inicial: NORMAL")

while True:
    if uart.any():
        mensaje = uart.readline()
        if mensaje:
            try:
                comando = mensaje.decode().strip()
                if comando: procesar_comando(comando)
            except Exception as error:
                print("Error UART:", error)
                uart.write("ERROR:UART\n")
    time.sleep_ms(5)