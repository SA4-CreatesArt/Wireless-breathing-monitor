# Wireless Breathing & Posture Monitor (Version 2.5)

An Object-Oriented Python hardware project that monitors real-time breathing patterns and sleeping posture using a wearable chest strap, sending prioritized wireless alerts to a desk-mounted display station. Built for Honors Python II.

---

## Project Overview

This system splits monitoring across two networked Raspberry Pi devices:
1. **Wearable Chest Strap (`strap_controller.py`):** A Raspberry Pi Pico WH mounted on a chest strap measures chest expansion via a conductive rubber stretch cord and tracks turning/tilt via an MPU-6050 accelerometer/gyroscope. A coin vibration motor provides local haptic feedback for alerts.
2. **Desk Monitor Station (`desk_station.py`):** A Raspberry Pi paired with a Sense HAT displays real-time status on an 8×8 RGB LED matrix using clear safety priority:
   * **Red (`BREATH_ALERT` — Highest Priority):** 10-second breathing pause detected.
   * **Orange (`TURN_ALERT` — Medium Priority):** Unsafe turning or tilt detected.
   * **Green (`OK` — Normal):** Breathing regularly and resting flat.

---

## Hardware Architecture

### Wearable Strap (Raspberry Pi Pico WH)
* **Microcontroller:** Raspberry Pi Pico WH (MicroPython)
* **Breathing Sensor:** 4-inch conductive rubber stretch cord wired in a voltage divider with a 10kΩ resistor (`GP26 / ADC0`)
* **Movement / Posture Sensor:** MPU-6050 accelerometer/gyroscope wired over I2C (`GP0 / SDA`, `GP1 / SCL`)
* **Haptic Feedback:** 1030 coin vibration motor driven by a 2N2222 NPN transistor and 1kΩ base resistor (`GP15`)
* **Power:** Portable USB power bank

### Desk Station (Raspberry Pi + Sense HAT)
* **Computer:** Raspberry Pi running Raspberry Pi OS (Python 3)
* **Display & Input:** Sense HAT 8×8 RGB LED matrix, 5-way mini joystick (simulates inhales and clean shutdown), and built-in accelerometer (simulates MPU-6050 tilt alerts during desk testing)

---

## Software Structure (Object-Oriented Design)

Both scripts follow the **Single Responsibility Principle** and use **composition** so hardware drivers remain cleanly separated from timing and alert logic:

### `desk_station.py` (Desk Monitor)
* **`BreathingTracker`:** Pure timing logic that tracks inhale timestamps, increments breath counts, and checks whether elapsed time exceeds the 10-second pause threshold.
* **`SenseHatDashboard`:** Abstracts Sense HAT LED matrix control (`show_ok()`, `show_breath_alert()`, `show_turn_alert()`, `clear()`). Tracks `current_state` to prevent redundant hardware writes and LED flicker.
* **`DeskMonitorApp`:** Coordinates inputs (`check_simulated_breath()`, `check_simulated_tilt()`), queries `BreathingTracker`, and enforces alert priority (`is_paused` overrides `is_tilted`) inside the main loop.

### `strap_controller.py` (Wearable Controller)
* **`StretchSensor`:** Reads analog values from `GP26` using rising-edge detection to identify inhales and track 10-second pauses.
* **`PostureSensor`:** Reads X/Y acceleration from the MPU-6050 over I2C (`0x68`) to detect unsafe turning or tilt beyond the configured limit.
* **`VibrationMotor`:** Controls the coin vibration motor safely through the transistor on `GP15`.
* **`WearableMonitor`:** Combines sensor polling and haptic alerts inside a single control loop.

---

## Development Milestones & Testing Notes

* [x] **Milestone 1 — Desk Prototype (`desk_station.py`):** Built and verified the three-class OOP desk application using the Sense HAT joystick to simulate inhales.
  * *Debugging Note:* Discovered that Thonny's hard stop bypasses `finally:` cleanup and leaves Sense HAT LEDs illuminated. Resolved by explicitly writing `(0, 0, 0)` with a `0.1s` pause in `SenseHatDashboard.clear()` and binding joystick-down to a clean loop exit (`self.running = False`).
* [x] **Version 2.5 Desk Simulation:** Added prioritized orange tilt alerts (`show_turn_alert()`, `check_simulated_tilt()`) using the Sense HAT's built-in accelerometer without modifying `BreathingTracker`.
* [ ] **Milestone 2 — Wearable Circuit Assembly:** Wire the Pico WH, stretch cord voltage divider, MPU-6050, and transistor-driven vibration motor on a mini breadboard.
* [ ] **Milestone 3 — Pico WH Firmware Calibration:** Flash and calibrate `strap_controller.py` thresholds on physical hardware.
* [ ] **Milestone 4 — Wi-Fi Integration:** Replace simulated joystick/accelerometer inputs in `DeskMonitorApp` with live wireless packets from the Pico WH.
