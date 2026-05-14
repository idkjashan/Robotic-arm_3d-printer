from machine import Pin
import time
import sys

# --- Configuration ---
STEPS_PER_REV = 400 # Match your DIP switches (S1:ON, S2:OFF, S3:ON)

class Joint:
    def __init__(self, name, s_pin, d_pin, e_pin, ratio):
        self.name = name
        self.step_pin = Pin(s_pin, Pin.OUT)
        self.dir_pin = Pin(d_pin, Pin.OUT)
        self.en_pin = Pin(e_pin, Pin.OUT)
        self.ratio = ratio
        self.current_link_deg = 0.0
        self.en_pin.value(1) # Start Disabled

    def move_to(self, target_deg, link_rpm):
        # Calculate steps needed
        delta_deg = target_deg - self.current_link_deg
        if delta_deg == 0: return
        
        direction = 1 if delta_deg > 0 else 0
        self.dir_pin.value(direction)
        
        # Total motor steps
        steps = abs(int((delta_deg / 360) * STEPS_PER_REV * self.ratio))
        
        # Calculate pulse timing
        # Motor RPM = Link RPM * Gear Ratio
        motor_rpm = link_rpm * self.ratio
        if motor_rpm > 400: motor_rpm = 400 # Safety cap for NEMA 17 torque
        
        freq = (motor_rpm * STEPS_PER_REV) / 60
        delay = int(1000000 / (2 * freq))
        
        self.en_pin.value(0) # Enable
        for _ in range(steps):
            self.step_pin.value(1)
            time.sleep_us(delay)
            self.step_pin.value(0)
            time.sleep_us(delay)
            
        self.current_link_deg = target_deg
        print(f"[{self.name}] Reached {target_deg} deg.")

# Initialize Joints (GPIOs based on our previous setup)
base = Joint("Base (Z)", 15, 14, 13, 6.0)
shoulder = Joint("Shoulder", 12, 11, 10, 13.33)
elbow = Joint("Elbow", 9, 8, 7, 8.88)

joints = {"1": base, "2": shoulder, "3": elbow}

def print_menu():
    print("\n--- ROBOTIC ARM MANUAL CONTROL ---")
    print(f"1. Base (Z)    [Pos: {base.current_link_deg}]")
    print(f"2. Shoulder    [Pos: {shoulder.current_link_deg}]")
    print(f"3. Elbow       [Pos: {elbow.current_link_deg}]")
    print("Format: [Joint No] [Target Degrees] [Link RPM]")
    print("Example: '1 90 10' (Move Base to 90 degrees at 10 RPM)")

while True:
    print_menu()
    # Wait for serial input
    user_input = sys.stdin.readline().strip()
    if not user_input: continue
    
    try:
        j_idx, target, speed = user_input.split()
        if j_idx in joints:
            joints[j_idx].move_to(float(target), float(speed))
        else:
            print("Invalid Joint Number")
    except ValueError:
        print("Invalid Format. Use: [Motor] [Degrees] [RPM]")