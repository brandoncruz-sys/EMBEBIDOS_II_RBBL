import pygame
import time

def iniciar_xbox(enviar_comando, obtener_modo, subir_velocidad, bajar_velocidad, toggle_estop_gui, obtener_emergencia, actualizar_estado_xbox):
    pygame.init()
    pygame.joystick.init()

    DEADZONE = 0.15

    while True:
        if pygame.joystick.get_count() == 0:
            actualizar_estado_xbox(False)
            pygame.joystick.quit()
            pygame.joystick.init()
            time.sleep(2)
            continue

        try:
            joystick = pygame.joystick.Joystick(0)
            joystick.init()

            actualizar_estado_xbox(True)

            num_botones = joystick.get_numbuttons()
            num_ejes = joystick.get_numaxes()

            a_anterior = False
            b_anterior = False
            x_anterior = False
            y_anterior = False
            lb_anterior = False
            rb_anterior = False
            select_anterior = False
            lt_anterior = False
            rt_anterior = False

            luces_encendidas = False
            intermitentes = False
            direccional_izquierda = False
            direccional_derecha = False
            modo_policia = False

            estado_motor1_anterior = None
            estado_motor2_anterior = None

            ultimo_parpadeo = time.monotonic()
            estado_parpadeo = False

            def enviar(comando):
                enviar_comando(comando)

            def controlar_motor(numero, valor, estado_anterior):
                if abs(valor) < DEADZONE:
                    estado = "STOP"
                elif valor > 0:
                    estado = "ADELANTE"
                else:
                    estado = "ATRAS"

                if estado != estado_anterior:
                    if estado == "STOP":
                        enviar("STOP" + str(numero))
                    else:
                        enviar("DIR" + str(numero) + ":" + estado + "\nMOTOR" + str(numero))

                    estado_anterior = estado

                return estado_anterior

            def actualizar_luces():
                nonlocal ultimo_parpadeo
                nonlocal estado_parpadeo

                tiempo_actual = time.monotonic()

                if modo_policia:
                    if tiempo_actual - ultimo_parpadeo >= 0.15:
                        ultimo_parpadeo = tiempo_actual
                        estado_parpadeo = not estado_parpadeo

                        if estado_parpadeo:
                            enviar("LIGHT1:ON\nLIGHT2:OFF")
                        else:
                            enviar("LIGHT1:OFF\nLIGHT2:ON")

                    return

                if intermitentes:
                    if tiempo_actual - ultimo_parpadeo >= 0.5:
                        ultimo_parpadeo = tiempo_actual
                        estado_parpadeo = not estado_parpadeo

                        if estado_parpadeo:
                            enviar("LIGHT_ALL:ON")
                        else:
                            enviar("LIGHT_ALL:OFF")

                    return

                if direccional_izquierda:
                    if tiempo_actual - ultimo_parpadeo >= 0.5:
                        ultimo_parpadeo = tiempo_actual
                        estado_parpadeo = not estado_parpadeo

                        if estado_parpadeo:
                            enviar("LIGHT1:ON")
                        else:
                            enviar("LIGHT1:OFF")

                    return

                if direccional_derecha:
                    if tiempo_actual - ultimo_parpadeo >= 0.5:
                        ultimo_parpadeo = tiempo_actual
                        estado_parpadeo = not estado_parpadeo

                        if estado_parpadeo:
                            enviar("LIGHT2:ON")
                        else:
                            enviar("LIGHT2:OFF")

                    return

            while True:
                eventos = pygame.event.get()

                desconectado = False

                for evento in eventos:
                    if hasattr(pygame, "JOYDEVICEREMOVED"):
                        if evento.type == pygame.JOYDEVICEREMOVED:
                            desconectado = True

                if desconectado:
                    break

                if not obtener_modo():
                    estado_motor1_anterior = None
                    estado_motor2_anterior = None
                    time.sleep(0.1)
                    continue

                boton_a = bool(joystick.get_button(0)) if num_botones > 0 else False
                boton_b = bool(joystick.get_button(1)) if num_botones > 1 else False
                boton_x = bool(joystick.get_button(2)) if num_botones > 2 else False
                boton_y = bool(joystick.get_button(3)) if num_botones > 3 else False
                boton_lb = bool(joystick.get_button(4)) if num_botones > 4 else False
                boton_rb = bool(joystick.get_button(5)) if num_botones > 5 else False

                if num_botones > 6:
                    boton_select = bool(joystick.get_button(6))
                else:
                    boton_select = False

                if num_ejes > 4:
                    lt = joystick.get_axis(4)
                else:
                    lt = -1

                if num_ejes > 5:
                    rt = joystick.get_axis(5)
                else:
                    rt = -1

                lt_presionado = lt > 0.5
                rt_presionado = rt > 0.5

                # E-STOP
                if boton_y and not y_anterior:
                    toggle_estop_gui()

                y_anterior = boton_y

                # EL RESTO NO FUNCIONA DURANTE EMERGENCIA
                if not obtener_emergencia():

                    # LT AHORA AUMENTA PWM
                    if lt_presionado and not lt_anterior:
                        subir_velocidad()

                    # RT AHORA DISMINUYE PWM
                    if rt_presionado and not rt_anterior:
                        bajar_velocidad()

                    # A - LUCES
                    if boton_a and not a_anterior:
                        luces_encendidas = not luces_encendidas

                        intermitentes = False
                        direccional_izquierda = False
                        direccional_derecha = False
                        modo_policia = False

                        if luces_encendidas:
                            enviar("LIGHT_ALL:ON")
                        else:
                            enviar("LIGHT_ALL:OFF")

                    # B - BOCINA
                    if boton_b and not b_anterior:
                        enviar("BUZZER1:ON")

                    if not boton_b and b_anterior:
                        enviar("BUZZER1:OFF")

                    # X - INTERMITENTES
                    if boton_x and not x_anterior:
                        intermitentes = not intermitentes

                        direccional_izquierda = False
                        direccional_derecha = False
                        modo_policia = False

                        estado_parpadeo = False
                        ultimo_parpadeo = time.monotonic()

                        if not intermitentes:
                            if luces_encendidas:
                                enviar("LIGHT_ALL:ON")
                            else:
                                enviar("LIGHT_ALL:OFF")

                    # LB - DIRECCIONAL IZQUIERDA
                    if boton_lb and not lb_anterior:
                        direccional_izquierda = not direccional_izquierda

                        direccional_derecha = False
                        intermitentes = False
                        modo_policia = False

                        estado_parpadeo = False
                        ultimo_parpadeo = time.monotonic()

                        if not direccional_izquierda:
                            if luces_encendidas:
                                enviar("LIGHT_ALL:ON")
                            else:
                                enviar("LIGHT_ALL:OFF")

                    # RB - DIRECCIONAL DERECHA
                    if boton_rb and not rb_anterior:
                        direccional_derecha = not direccional_derecha

                        direccional_izquierda = False
                        intermitentes = False
                        modo_policia = False

                        estado_parpadeo = False
                        ultimo_parpadeo = time.monotonic()

                        if not direccional_derecha:
                            if luces_encendidas:
                                enviar("LIGHT_ALL:ON")
                            else:
                                enviar("LIGHT_ALL:OFF")

                    # SELECT - MODO POLICIA
                    if boton_select and not select_anterior:
                        modo_policia = not modo_policia

                        intermitentes = False
                        direccional_izquierda = False
                        direccional_derecha = False

                        estado_parpadeo = False
                        ultimo_parpadeo = time.monotonic()

                        if modo_policia:
                            enviar("LOG:POLICIA:ON")
                        else:
                            if luces_encendidas:
                                enviar("LIGHT_ALL:ON")
                            else:
                                enviar("LIGHT_ALL:OFF")

                    # JOYSTICK
                    if num_ejes > 1:
                        y = -joystick.get_axis(1)
                    else:
                        y = 0

                    if num_ejes > 0:
                        x = joystick.get_axis(0)
                    else:
                        x = 0

                    if abs(y) < DEADZONE:
                        y = 0

                    if abs(x) < DEADZONE:
                        x = 0

                    motor_izquierdo = y + x
                    motor_derecho = y - x

                    maximo = max(1.0, abs(motor_izquierdo), abs(motor_derecho))

                    motor_izquierdo = motor_izquierdo / maximo
                    motor_derecho = motor_derecho / maximo

                    estado_motor1_anterior = controlar_motor(1, motor_izquierdo, estado_motor1_anterior)
                    estado_motor2_anterior = controlar_motor(2, motor_derecho, estado_motor2_anterior)

                    actualizar_luces()

                a_anterior = boton_a
                b_anterior = boton_b
                x_anterior = boton_x
                lb_anterior = boton_lb
                rb_anterior = boton_rb
                select_anterior = boton_select
                lt_anterior = lt_presionado
                rt_anterior = rt_presionado

                time.sleep(0.03)

        except Exception as error:
            print("Error Xbox:", error)

        actualizar_estado_xbox(False)

        pygame.joystick.quit()
        pygame.joystick.init()

        time.sleep(1)