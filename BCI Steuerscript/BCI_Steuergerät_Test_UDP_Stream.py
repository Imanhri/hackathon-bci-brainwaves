import socket
import serial
import time
import numpy as np

# --- KONFIGURATION ---
UDP_IP = "192.168.10.20"  # Lokaler Rechner
UDP_PORT = 1002       # <--- Prüfen, welcher Port im Unicorn eingestellt ist!
SERIAL_PORT = 'COM3'  # <--- Dein Arduino Port
BAUD_RATE = 9600
SCALE_FACTOR = 500    # Musst du experimentell anpassen
MAX_SPEED = 80

# 1. Verbindung zum Arduino
try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
    time.sleep(2)
    print(f"Arduino an {SERIAL_PORT} bereit.")
except:
    print("Arduino nicht gefunden!")
    exit()

# 2. UDP Socket erstellen
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
sock.settimeout(1.0)
print(f"Höre auf UDP Port {UDP_PORT}...")

try:
    while True:
        try:
            # Datenpaket empfangen
            data, addr = sock.recvfrom(1024) 
            
            # Konvertierung der Rohdaten (vereinfacht)
            # Da wir "rohe Gewalt" wollen, nehmen wir einfach die Länge oder 
            # summieren die Byte-Werte als Indikator für Aktivität
            payload = np.frombuffer(data, dtype=np.float32)
            
            if len(payload) > 0:
                # Wir nehmen die Standardabweichung der ersten Kanäle als Power
                power = np.std(payload[:8]) 
                
                # Mapping auf 0-100
                speed = int((power / SCALE_FACTOR) * 100)
                speed = max(0, min(speed, MAX_SPEED))
                
                # Senden an Arduino
                arduino.write(f"{speed}\n".encode())
                
                # Anzeige
                print(f"UDP Power: {power:.2f} -> Speed: {speed}%")
                
        except socket.timeout:
            print("Warte auf UDP Daten...")
            arduino.write(b"0\n")

except KeyboardInterrupt:
    arduino.write(b"0\n")
    print("Stop.")