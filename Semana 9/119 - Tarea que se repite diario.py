import time
from datetime import datetime

def recordatorio():
    print("Recordatorio ‼: Imprimir 60 piezas 3D")
    print("Hora: ", datetime.now().strftime("%H:%M:%S"))

hora_objetivo = "20:52"

print(f"Recordatorio programado para las {hora_objetivo} diario")

while True:
    hora_actual = datetime.now().strftime("%H:%M")

    if hora_actual == hora_objetivo:
        recordatorio()
        print("Esperando hasta mañana")
        time.sleep(8600)

    time.sleep(30)
