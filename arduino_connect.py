import serial
import time

arduino = serial.Serial('COM3', 9600)

time.sleep(2)

print("Arduino подключен!")

while True:
    data = arduino.readline().decode().strip()

    if data:
        print("Получено:", data)