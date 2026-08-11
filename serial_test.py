import serial
import time

esp32 = serial.Serial("/dev/cu.usbserial-0001", 115200)

time.sleep(2)

esp32.write(b"DROWSY\n")

print("Sent DROWSY")

time.sleep(5)

esp32.write(b"AWAKE\n")

print("Sent AWAKE")

esp32.close()