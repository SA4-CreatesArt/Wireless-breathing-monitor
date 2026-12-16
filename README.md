# Wireless-breathing-monitor
# Wireless Breathing Monitor (Version 2)

An Object-Oriented Python hardware project that monitors real-time breathing patterns using a wearable chest strap and sends wireless pause alerts to a desk-mounted display station. Built for Honors Python II.

---

## Project Overview

This system splits breathing monitoring across two networked Raspberry Pi devices:
1. **Wearable Chest Strap (`strap_controller.py`):** A Raspberry Pi Pico WH mounted on a chest strap measures chest expansion via a conductive rubber stretch cord. If no inhale is detected within 10 seconds, a local coin vibration motor buzzes to gently prompt the user, and an alert is transmitted over Wi-Fi.
2. **Desk Monitor Station (`desk_station.py`):** A Raspberry Pi paired with a Sense HAT displays real-time breathing status on an 8×8 LED matrix—glowing **green** during normal breathing and flashing **red** during a 10-second pause timeout.

---

## Hardware Architecture

### Wearable Strap (Raspberry Pi Pico WH)
* **Microcontroller:** Raspberry Pi Pico WH (MicroPython)
* **Sensor:** 4-inch conductive rubber stretch cord wired in a voltage divider with a 10kΩ resistor (`GP26 / ADC0`)
* **Haptic Feedback:** 1030 coin vibration motor driven by a 2N2222 NPN transistor and 1kΩ base resistor (`GP15`)
* **Power:** Portable USB power bank

### Desk Station (Raspberry Pi + Sense HAT)
* **Computer:** Raspberry Pi running Raspberry Pi OS (Python 3)
* **Display & Input:** Sense HAT 8×8 RGB LED matrix and 5-way mini joystick (used for local simulation and clean shutdown)

---

## Software Structure (Object-Oriented Design)

Both scripts follow the **Single Responsibility Principle** and use **composition** so hardware drivers remain cleanly separated from timing logic:

### `desk_station.py` (Desk Monitor)
* **`BreathingTracker`:** Tracks inhale timestamps, increments breath counts, and evaluates whether elapsed time exceeds the 10-second pause threshold.
* **`SenseHatDashboard`:** Abstracts Sense HAT LED matrix control (`show_ok()`, `show_alert()`, `clear()`), tracking display state to prevent redundant hardware writes.
* **`DeskMonitorApp`:** Coordinates input events, queries `BreathingTracker`, and updates `SenseHatDashboard` inside a main control loop.

### `strap_controller.py` (Wearable Controller — *In Progress*)
* **`StretchSensor`:** Reads analog voltage changes from the conductive rubber cord and detects inhale peaks.
* **`VibrationMotor`:** Controls haptic pulse alerts via `GP15`.
* **`WearableMonitor`:** Manages sensor polling, local pause detection, and Wi-Fi communication with the desk station.

---

## Development Milestones & Testing Notes

* [x] **Milestone 1 — Desk Prototype (`desk_station.py`):** Built and verified the three-class OOP desk application using the Sense HAT joystick to simulate inhales.
  * *Debugging Note:* Discovered that Thonny's hard stop bypasses `finally:` cleanup and leaves Sense HAT LEDs illuminated. Resolved by explicitly writing `(0, 0, 0)` with a `0.1s` delay in `SenseHatDashboard.clear()` and binding joystick-down to a clean loop exit (`self.running = False`).
* [ ] **Milestone 2 — Wearable Circuit Assembly:** Wire the Pico WH, stretch cord voltage divider, and transistor-driven vibration motor on a mini breadboard.
* [ ] **Milestone 3 — Pico WH Firmware (`strap_controller.py`):** Implement and calibrate MicroPython sensor classes on the wearable strap.
* [ ] **Milestone 4 — Wi-Fi Integration:** Replace simulated joystick inputs in `DeskMonitorApp` with live wireless packets from the Pico WH.
