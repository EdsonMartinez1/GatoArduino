import serial
import time

def obtener_uid():
    print("Pasa la tarjeta para jugar...")

    arduino = serial.Serial("COM6", 9600, timeout=1)
    time.sleep(2)  # Esperar que Arduino inicialice

    while True:
        linea = arduino.readline().decode(errors="ignore").strip()

        if linea.startswith("UID:"):
            uid = linea[4:]
            return uid.upper()
