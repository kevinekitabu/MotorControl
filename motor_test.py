from gpiozero import Motor
from time import sleep

# Adjust pins to match your wiring
motor_left = Motor(forward=17, backward=27, pwm=True)
motor_right = Motor(forward=22, backward=23, pwm=True)

print("Testing motors: forward for 2 seconds...")
motor_left.forward()
motor_right.forward()
sleep(2)

print("Backward for 2 seconds...")
motor_left.backward()
motor_right.backward()
sleep(2)

print("Stopping motors.")
motor_left.stop()
motor_right.stop()
