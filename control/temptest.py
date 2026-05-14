from machine import Pin
import time
import sys

# --- Configuration ---
STEPS_PER_REV = 400 
JOG_DEGREE = 5.0 # Degrees to move per keypress

class ManualMotor:
    def __init__(self, name, s_pin, d_pin, e_pin, ratio):
        self.name = name
        self.step_pin = Pin(s_pin, Pin.OUT)
        self.dir_pin = Pin(d_pin, Pin.OUT)
        self.en_pin = Pin(e_pin, Pin.OUT)
        self.ratio = ratio
        self.en_pin.value(0) # Keep enabled for holding torque

    def jog(self, direction, delay_us):
        self.dir_pin.value(direction)
        # Convert JOG_DEGREE to steps for this specific gear ratio
        steps = abs(int((JOG_DEGREE / 360) * STEPS_PER_REV * self.ratio))
        
        for _ in range(steps):
            self.step_pin.value(1)
            time.sleep_us(delay_us)
            self.step_pin.value(0)
            time.sleep_us(delay_us)

# Initialize Motors
base = ManualMotor("Base", 15, 14, 13, 6.0)
shoulder = ManualMotor("Shoulder", 12, 11, 10, 13.33)
elbow = ManualMotor("Elbow", 9, 8, 7, 8.88)

current_delay = 1000 # Starting pulse delay (speed)

print("--- MANUAL JOGGING READY ---")
print("A/D: Base | W/S: Shoulder | Q/E: Elbow | +/-: Speed")

while True:
    # Read single character from Thonny Shell
    key = sys.stdin.read(1)
    
    if key == 'a': base.jog(1, current_delay)
    elif key == 'd': base.jog(0, current_delay)
    elif key == 'w': shoulder.jog(1, current_delay)
    elif key == 's': shoulder.jog(0, current_delay)
    elif key == 'q': elbow.jog(1, current_delay)
    elif key == 'e': elbow.jog(0, current_delay)
    elif key == '+': 
        current_delay = max(200, current_delay - 100)
        print(f"Speed Increased (Delay: {current_delay}us)")
    elif key == '-': 
        current_delay = min(5000, current_delay + 100)
        print(f"Speed Decreased (Delay: {current_delay}us)")