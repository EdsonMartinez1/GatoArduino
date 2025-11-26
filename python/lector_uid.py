import serial

arduino = serial.Serial('COM3', 9600)   # Cambia COM3 si tu Arduino usa otro puerto

while True:
    linea = arduino.readline().decode().strip()
    if linea.startswith("UID:"):
        uid = linea[4:]
        print("Tarjeta detectada:", uid)
