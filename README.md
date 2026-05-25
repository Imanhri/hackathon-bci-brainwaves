# Hackathon Project: BCI Brainwave Racer (EEG‑Controlled Racing Game)

## Project Overview

An innovative brain‑computer interface (BCI) racing game developed during the BCI Hackathon. The project enables players to control a vehicle **using only their brain activity** captured through EEG signals.

**BCI Brainwave Racer** bridges neurotechnology and gaming by processing real‑time EEG data and translating it into in‑game control commands.

### Key Features
- **Thought‑based control:** Accelerate or steer through focused attention or specific mental patterns.  
- **Real‑time processing:** Ultra‑low latency between brain activity and in‑game actions.  
- **Cross‑platform compatibility:** Works with common EEG headsets such as OpenBCI, Muse, and Emotiv.  
- **Gamified calibration:** A short tutorial level trains the model on each user’s individual EEG patterns.

---

## Tech Stack

- **Hardware:** OpenBCI Cyton / Muse S or similar EEG headsets  
- **Signal Processing:** Python (MNE‑Python, Scikit‑learn) or OpenViBE  
- **Communication Layer:** Lab Streaming Layer (LSL) for real‑time data transfer  
- **Game Engine:** Unicorn Suite Hybrid Black  
- **Machine Learning:** CSP (Common Spatial Patterns) and LDA (Linear Discriminant Analysis) for EEG signal classification  
