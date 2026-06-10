# services/serial_reader.py
import serial

class SerialReader:
    def __init__(self):
        self.ser = None

    def connect(self, port, baudrate=115200):
        try:
            if self.ser and self.ser.is_open:
                self.ser.close()

            self.ser = serial.Serial(port, baudrate, timeout=1)
            return True
        except:
            self.ser = None
            return False

    def read_data(self):
        if not self.ser:
            return None

        try:
            line = self.ser.readline().decode().strip()

            data = {}
            parts = line.split(",")

            for part in parts:
                key, value = part.split(":")
                data[key] = float(value)

            return data

        except:
            return None