import serial
import time


class ESP32:

    def __init__(self, port):

        # New serial connection to the ESP32 using the respective USB port
        self.serial = serial.Serial(port, 115200)

        time.sleep(2)


    def send_message(self, message):

        # Encode the string into bytes and append a newline character so the ESP32 knows when the complete message has been received
        self.serial.write(f"{message}\n".encode())


    def close(self):

        self.serial.close()