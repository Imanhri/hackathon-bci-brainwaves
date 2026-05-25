#!/usr/bin/env python3
"""Interaktives CLI zum Senden von Werten an den Arduino."""

import argparse

from arduino.Arduino import ArduinoInterface


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Liest Werte aus der Konsole und sendet sie an den Arduino.",
    )
    parser.add_argument("--port", default=None, help="Serieller Port, z. B. /dev/tty.usbmodemXXXX")
    parser.add_argument("--baudrate", type=int, default=9600, help="Baudrate (Standard: 9600)")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    try:
        arduino = ArduinoInterface(port=args.port, baudrate=args.baudrate)
    except Exception as error:
        print(f"❌ Verbindung fehlgeschlagen: {error}")
        return 1

    print(f"✅ Verbunden mit Arduino auf {arduino.serial_connection.port}")
    print("Gib einen Wert von 0-100 ein und drücke Enter.")
    print("Befehle: status, quit")

    try:
        while True:
            user_input = input("> ").strip().lower()

            if user_input in {"quit", "q", "exit"}:
                break

            if user_input == "status":
                status = arduino.get_status()
                if status.get("communication_ok"):
                    print(
                        "STATUS "
                        f"speed={status.get('speed')} "
                        f"errors={status.get('errors')} "
                        f"uptime={status.get('uptime')}"
                    )
                else:
                    print(f"⚠️ Status konnte nicht gelesen werden: {status.get('error_message', 'Unbekannter Fehler')}")
                continue

            try:
                value = int(user_input)
            except ValueError:
                print("⚠️ Ungültige Eingabe. Bitte Zahl 0-100, 'status' oder 'quit' eingeben.")
                continue

            if not 0 <= value <= 100:
                print("⚠️ Wert muss zwischen 0 und 100 liegen.")
                continue

            sent_bytes = arduino.set_signal_rate(value)
            print(f"➡️ Gesendet: {value} ({sent_bytes} Bytes)")

    except KeyboardInterrupt:
        print("\n⏹️ Abbruch durch Benutzer")
    finally:
        arduino.close()
        print("🔌 Verbindung geschlossen")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
