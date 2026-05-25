import serial
import serial.tools.list_ports
import time
import socket
import numpy as np

class ArduinoInterface:
    @staticmethod
    def find_arduino_port():
        """Findet automatisch den Arduino-Port"""
        ports = serial.tools.list_ports.comports()

        # Suche nach Arduino
        for port in ports:
            if ('2341' in port.hwid or 
                'usbmodem' in port.device.lower() or 
                'usbserial' in port.device.lower() or 
                any(keyword in port.description.lower() for keyword in ['arduino', 'ch340', 'ch341', 'usb-serial'])):
                try:
                    if 'bluetooth' in port.device.lower() or 'debug-console' in port.device.lower():
                        continue
                    
                    test = serial.Serial(port.device, 9600, timeout=0.1)
                    test.close()
                    return port.device
                except:
                    continue

        # Fallback
        for port in ports:
            if 'bluetooth' not in port.device.lower() and 'debug' not in port.device.lower():
                try:
                    test = serial.Serial(port.device, 9600, timeout=0.1)
                    test.close()
                    return port.device
                except:
                    continue

        raise serial.SerialException("Kein Arduino gefunden!")

    def __init__(self, port=None, baudrate=9600, initial_speed=0):
        if port is None:
            port = self.find_arduino_port()

        self.serial_connection = serial.Serial(port, baudrate, timeout=0.1, write_timeout=0)
        time.sleep(2) 

        self.serial_connection.reset_input_buffer()
        self.serial_connection.reset_output_buffer()
        
        if initial_speed > 0:
            self.set_signal_rate(initial_speed)

    def set_signal_rate(self, speed) -> None | int:
        if not 0 <= speed <= 100:
            raise ValueError("Geschwindigkeit muss zwischen 0 und 100 liegen")

        try:
            command = f"{int(speed)}\n"
            bytes = self.serial_connection.write(command.encode())
            return bytes
        except Exception as e:
            print(f"⚠️ Fehler beim Senden an Arduino: {e}")

    def close(self):
        if self.serial_connection and self.serial_connection.is_open:
            self.set_signal_rate(0)
            self.serial_connection.close()


# ==========================================
# BCI UDP STEUERUNG (Hier passiert die Magie)
# ==========================================
if __name__ == "__main__":
    # --- EINSTELLUNGEN ---
    UDP_IP = "127.0.0.1"
    UDP_PORT = 1234       # Checke diesen Port in der Unicorn Suite!
    SCALE_FACTOR = 50     # Empfindlichkeit: Anpassen je nach Signalstärke!
    MAX_SPEED = 80        # Sicherheits-Limit
    
    try:
        # 1. Hardware initialisieren (Nutzt deine Klasse!)
        print("Starte BCI-Carrera Controller...")
        arduino = ArduinoInterface()
        print(f"✅ Arduino bereit auf {arduino.serial_connection.port}")

        # 2. UDP Socket für Unicorn initialisieren
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.bind((UDP_IP, UDP_PORT))
        sock.settimeout(1.0)
        print(f"🧠 Höre auf Gehirnwellen (UDP Port {UDP_PORT})...")
        print("   -> (Denk daran, in der Unicorn Suite auf START zu drücken!)")

        # 3. Die Hauptschleife
        while True:
            try:
                # Paket vom Unicorn empfangen
                data, addr = sock.recvfrom(2048)
                
                # Brute-Force Analyse: Wir wandeln die Bytes in einfache Zahlen um
                # und berechnen die Aktivität (Standardabweichung)
                raw_values = np.frombuffer(data, dtype=np.uint8)
                power = np.std(raw_values.astype(float))
                
                # Wenn das Signal komplett flach ist (0.0), ignorieren wir es
                if power < 0.1:
                    arduino.set_signal_rate(0)
                    print("⚠️ Signalstärke ist 0. Schlechter Kontakt oder Stream pausiert?", end="\r")
                    continue

                # Mapping: Signal-Power -> Geschwindigkeit (0-100)
                speed = int((power / SCALE_FACTOR) * 100)
                
                # Limits anwenden
                speed = max(0, min(speed, MAX_SPEED))
                
                # Geschwindigkeit an deine Arduino-Klasse senden
                if speed > 15: # Kleiner Totbereich
                    arduino.set_signal_rate(speed)
                    bar = "█" * (speed // 4)
                    print(f"⚡ Power: {power:6.2f} | Speed: {speed:3}% | {bar}".ljust(60), end="\r")
                else:
                    arduino.set_signal_rate(0)
                    print(f"💤 Power: {power:6.2f} | Speed:   0% | (zu schwach)          ", end="\r")
                    
            except socket.timeout:
                arduino.set_signal_rate(0)
                print("\n⏳ Warte auf Daten... Hast du START im Unicorn-Tool gedrückt?")

    except KeyboardInterrupt:
        print("\n\n🛑 Programm vom Benutzer beendet. Bremse Auto...")
    except Exception as e:
        print(f"\n❌ Schwerer Fehler: {e}")
    finally:
        try:
            arduino.close()
            print("✅ Hardware sicher getrennt.")
        except:
            pass