from gpiozero import Motor, PWMOutputDevice
from time import sleep

# Define motors (direction control)
motor_a = Motor(forward=17, backward=27)  # Motor A: IN1 and IN2
motor_b = Motor(forward=22, backward=23)  # Motor B: IN3 and IN4

# Define enable pins using GPIO 24 and GPIO 25
enable_a = PWMOutputDevice(24)  # ENA for Motor A
enable_b = PWMOutputDevice(25)  # ENB for Motor B

# Set enable pins to half speed
enable_a.value = 0.5  # 50% duty cycle for Motor A
enable_b.value = 0.5  # 50% duty cycle for Motor B

def move_forward():
    motor_a.forward()
    motor_b.forward()

def stop_motors():
    motor_a.stop()
    motor_b.stop()

print("Moving forward for 2 seconds...")
move_forward()
sleep(2)

print("Stopping motors.")
stop_motors()
