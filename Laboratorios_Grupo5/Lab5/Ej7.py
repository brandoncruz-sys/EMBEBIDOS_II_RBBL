import machine
import sys
import select

leds = [
    machine.Pin(14, machine.Pin.OUT),
    machine.Pin(15, machine.Pin.OUT),
    machine.Pin(16, machine.Pin.OUT),
    machine.Pin(17, machine.Pin.OUT)
]

for led in leds:
    led.value(0)

acciones = {
    "LED1_ON": (0, 1), "LED1_OFF": (0, 0),
    "LED2_ON": (1, 1), "LED2_OFF": (1, 0),
    "LED3_ON": (2, 1), "LED3_OFF": (2, 0),
    "LED4_ON": (3, 1), "LED4_OFF": (3, 0)
}

print("Pico 2W: ")

while True:
    if select.select([sys.stdin], [], [], 0.1)[0]:
        cmd = sys.stdin.readline().strip()
        if cmd in acciones:
            idx, estado = acciones[cmd]
            leds[idx].value(estado)
            print(f"Pico: LED {idx + 1} {'Encendido' if estado else 'Apagado'}")
        else:
            print("Pico: Comando no reconocido ->", cmd)