import time
from sense_hat import SenseHat


class BreathingTracker:
    """Pure timing logic to track inhales and detect 10-second breathing pauses."""

    def __init__(self, timeout_seconds=10):
        self.timeout_seconds = timeout_seconds
        self.last_breath_time = time.time()
        self.breath_count = 0

    def record_breath(self):
        self.last_breath_time = time.time()
        self.breath_count += 1

    def seconds_since_last_breath(self):
        return time.time() - self.last_breath_time

    def is_breathing_paused(self):
        return self.seconds_since_last_breath() >= self.timeout_seconds


class SenseHatDashboard:
    """Hardware abstraction for the Sense HAT 8x8 RGB LED matrix."""

    GREEN = (0, 180, 0)
    RED = (220, 0, 0)
    ORANGE = (255, 110, 0)

    def __init__(self):
        self.sense = SenseHat()
        self.current_state = "INIT"

    def show_ok(self):
        if self.current_state != "OK":
            self.sense.clear(*self.GREEN)
            self.current_state = "OK"

    def show_breath_alert(self):
        if self.current_state != "BREATH_ALERT":
            self.sense.clear(*self.RED)
            self.current_state = "BREATH_ALERT"

    def show_turn_alert(self):
        if self.current_state != "TURN_ALERT":
            self.sense.clear(*self.ORANGE)
            self.current_state = "TURN_ALERT"

    def clear(self):
        """Explicitly forces all 64 LEDs to black (0, 0, 0) on exit."""
        self.sense.clear(0, 0, 0)
        time.sleep(0.1)


class DeskMonitorApp:
    """Main controller connecting inputs, BreathingTracker, and SenseHatDashboard."""

    def __init__(self, timeout_seconds=10, tilt_threshold=0.6):
        self.tracker = BreathingTracker(timeout_seconds=timeout_seconds)
        self.dashboard = SenseHatDashboard()
        self.tilt_threshold = tilt_threshold
        self.running = True

    def check_simulated_breath(self):
        """Uses the Sense HAT joystick to simulate inhales or exit cleanly."""
        for event in self.dashboard.sense.stick.get_events():
            if event.action == "pressed":
                if event.direction == "down":
                    print("Down pressed — exiting cleanly...")
                    self.running = False
                else:
                    self.tracker.record_breath()
                    print(f"Breath #{self.tracker.breath_count} recorded!")

    def check_simulated_tilt(self):
        """Uses the Sense HAT's built-in accelerometer to simulate the MPU-6050."""
        accel = self.dashboard.sense.get_accelerometer_raw()
        return abs(accel["x"]) > self.tilt_threshold or abs(accel["y"]) > self.tilt_threshold

    def run(self):
        print("Desk Monitor v2.5 Started! Click joystick for breath, tilt Pi for movement, press DOWN to exit.")
        try:
            while self.running:
                self.check_simulated_breath()
                is_tilted = self.check_simulated_tilt()
                is_paused = self.tracker.is_breathing_paused()

                if is_paused:
                    self.dashboard.show_breath_alert()
                elif is_tilted:
                    self.dashboard.show_turn_alert()
                else:
                    self.dashboard.show_ok()

                time.sleep(0.2)
        except KeyboardInterrupt:
            print("Interrupted — closing...")
        finally:
            self.dashboard.clear()
            print("LEDs turned off cleanly.")


if __name__ == "__main__":
    app = DeskMonitorApp(timeout_seconds=10, tilt_threshold=0.6)
    app.run()
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    

    
