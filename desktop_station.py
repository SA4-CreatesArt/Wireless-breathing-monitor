import time
from sense_hat import SenseHat


class BreathingTracker:
    """Tracks breathing timestamps and detects pauses."""

    def __init__(self, timeout_seconds=10):
        self.timeout_seconds = timeout_seconds
        self.last_breath_time = time.time()
        self.breath_count = 0

    def record_breath(self):
        """Updates the last breath timestamp and increments the counter."""
        self.last_breath_time = time.time()
        self.breath_count += 1

    def seconds_since_last_breath(self):
        """Returns how many seconds have passed since the last inhale."""
        return time.time() - self.last_breath_time

    def is_breathing_paused(self):
        """Returns True if the user has gone longer than timeout_seconds without breathing."""
        return self.seconds_since_last_breath() > self.timeout_seconds


class SenseHatDashboard:
    """Controls the 8x8 LED matrix display on the classroom Sense HAT."""

    GREEN = (0, 180, 0)
    RED = (220, 0, 0)

    def __init__(self):
        self.sense = SenseHat()
        self.sense.clear()
        self.current_state = "INIT"

    def show_ok(self):
        """Displays solid green when breathing is normal."""
        if self.current_state != "OK":
            self.sense.clear(self.GREEN)
            self.current_state = "OK"

    def show_alert(self):
        """Displays solid red when a breathing pause is detected."""
        if self.current_state != "ALERT":
            self.sense.clear(self.RED)
            self.current_state = "ALERT"

    def clear(self):
        """Turns off all LEDs safely on exit."""
        self.sense.clear(0,0, 0)
        time.sleep(0.1)

class DeskMonitorApp:
    """Main application coordinating input, breathing logic, and LED alerts."""

    def __init__(self, timeout_seconds=10):
        self.tracker = BreathingTracker(timeout_seconds=timeout_seconds)
        self.dashboard = SenseHatDashboard()
        self.running = True

    def check_simulated_breath(self):
        """Checks the Sense HAT joystick to simulate an inhale or exit cleanly."""
        try:
            for event in self.dashboard.sense.stick.get_events():
                if event.action == "pressed":
                    if event.direction == "down":
                        print("Down pressed — exiting cleanly...")
                        self.running = False
                    else:
                        self.tracker.record_breath()
                        print(f"Breath #{self.tracker.breath_count} recorded!")
        except Exception as e:
            print(f"Input read error: {e}")

    def run(self):
        """Main monitoring loop."""
        print("Milestone 1 Started! Press the Sense HAT joystick every few seconds to simulate breathing.")
        print("Press Ctrl+C to stop.")

        try:
            while self.running:
                self.check_simulated_breath()

                if self.tracker.is_breathing_paused():
                    self.dashboard.show_alert()
                    elapsed = int(self.tracker.seconds_since_last_breath())
                    print(f"ALERT: No breath detected for {elapsed}s!")
                else:
                    self.dashboard.show_ok()

                time.sleep(0.2)
        except KeyboardInterrupt:
            print("\nStopping monitor...")
        finally:
            self.dashboard.clear()


if __name__ == "__main__":
    app = DeskMonitorApp(timeout_seconds=10)
    app.run()
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    

    