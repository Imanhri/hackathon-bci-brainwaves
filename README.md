# Hackathon BCI Brainwaves (A Racing Game)

## Projektübersicht

Ein innovatives BCI-gesteuertes Rennspiel, das im Rahmen des BCI Hackathons entwickelt wurde. Dieses Projekt ermöglicht es Spielern, ein Fahrzeug allein durch ihre Gehirnaktivität (EEG) zu steuern.

**BCI Brainwave Racer** verbindet Neurotechnologie mit Gaming. Echtzeit‑EEG‑Signale werden analysiert und in Steuerbefehle für ein Rennspiel umgewandelt.

### Hauptmerkmale:
- **Gedankensteuerung:** Beschleunigen oder Lenken durch Konzentration oder mentale Muster.
- **Echtzeit-Verarbeitung:** Sehr geringe Verzögerung zwischen Gehirnsignal und Aktion.
- **Cross-Platform:** Kompatibel mit gängigen EEG-Headsets (z.B. OpenBCI, Muse, Emotiv).
- **Gamifizierte Kalibrierung:** Kurzes Tutorial, das das Modell auf die individuellen Signale des Nutzers anpasst.

## Tech Stack

- **Hardware:** OpenBCI Cyton / Muse S (oder vergleichbares EEG-Headset).
- **Signalverarbeitung:** Python (MNE-Python, Scikit-learn) oder OpenViBE.
- **Kommunikation:** LSL (Lab Streaming Layer) zur Datenübertragung.
- **Spiel-Engine:** Unicorn Suitr Hybrid black
- **Machine Learning:** CSP (Common Spatial Patterns) & LDA (Linear Discriminant Analysis) zur Klassifizierung der Signale.

## Installation & Setup

1. **Repository klonen:**
   ```bash
   git clone [https://github.com/username/bci-brainwave-racer.git](https://github.com/username/bci-brainwave-racer.git)
   cd bci-brainwave-racer