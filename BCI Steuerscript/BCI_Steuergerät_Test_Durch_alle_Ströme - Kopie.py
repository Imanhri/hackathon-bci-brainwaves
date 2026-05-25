import serial
import time
import numpy as np
from pylsl import StreamInlet, resolve_stream

# --- EINSTELLUNGEN ---
SERIAL_PORT = 'COM3'  # <--- ANPASSEN (z.B. COM4, COM5 oder /dev/ttyACM0)
BAUD_RATE = 9600
SCALE_FACTOR = 50     # Empfindlichkeit: Kleiner = Auto fährt schneller los
MIN_SPEED = 20        # Mindestgeschwindigkeit, damit der Motor nicht nur summt
MAX_SPEED = 80        # Sicherheitslimit für die Bahn

# 1. Verbindung zum Arduino
try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
    time.sleep(2)
    print(f"Verbunden mit Arduino auf {SERIAL_PORT}")
except Exception as e:
    print(f"Fehler: Arduino nicht gefunden ({e})")
    exit()

# 2. Verbindung zum Unicorn Stream
print("Suche Unicorn LSL Stream (bitte LSL in der Unicorn Suite starten)...")
streams = resolve_stream('type', 'EEG')
inlet = StreamInlet(streams[0])
print("Unicorn Datenstrom empfangen!")

def calculate_raw_power(chunk):
    """Berechnet die 'Energie' des Signals über alle 8 Kanäle"""
    data = np.array(chunk)[:, :8]  # Nur die ersten 8 Kanäle (EEG)
    # Wir nehmen die Standardabweichung als Maß für die Signal-Ausschläge
    std_dev = np.mean(np.std(data, axis=0))
    return std_dev

try:
    print("\nSystem läuft! Spanne die Stirn an oder konzentriere dich, um Gas zu geben.")
    while True:
        # Daten vom BCI abrufen (kleiner Puffer für Echtzeit-Gefühl)
        chunk, timestamps = inlet.pull_chunk(max_samples=25)
        
        if timestamps:
            power = calculate_raw_power(chunk)
            
            # Mapping: Power -> Geschwindigkeit (0-100)
            # Wenn power = SCALE_FACTOR, dann speed = 100
            speed = int((power / SCALE_FACTOR) * 100)
            
            # Begrenzungen anwenden
            if speed < MIN_SPEED:
                speed = 0
            if speed > MAX_SPEED:
                speed = MAX_SPEED
            
            # Befehl an Arduino senden (dein Format: "ZAHL\n")
            command = f"{speed}\n"
            arduino.write(command.encode())
            
            # Feedback in der Konsole
            bar = "█" * (speed // 2)
            print(f"Power: {power:6.2f} | Speed: {speed:3}% | {bar}")

        time.sleep(0.05) # 20 Updates pro Sekunde reichen völlig

except KeyboardInterrupt:
    print("\nProgramm beendet. Bremse...")
    arduino.write(b"0\n")
    arduino.close()