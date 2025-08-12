#!/usr/bin/python3

import asyncio
from evdev import InputDevice, ecodes
from gpiozero import Motor, PWMOutputDevice

class GamepadGPIOControl:
    def __init__(self, device_path='/dev/input/event5'):
        self.device = InputDevice(device_path)
        self.power_on = True

        # Motors and enable PWM
        self.motor_left = Motor(forward=17, backward=27, pwm=True)
        self.motor_right = Motor(forward=22, backward=23, pwm=True)
        self.enable_left = PWMOutputDevice(24)
        self.enable_right = PWMOutputDevice(25)
        self.enable_left.value = 0.3
        self.enable_right.value = 0.3

    async def handle_events(self):
        async for event in self.device.async_read_loop():
            if not self.power_on:
                break
            if event.type == ecodes.EV_ABS:
                # Use ecodes.ABS_Y for left stick Y-axis
                if event.code == ecodes.ABS_Y:
                    value = event.value
                    print(f"Left stick Y value: {value}")  # Debug print
                    # Adjust thresholds as needed after observing printed values
                    if value < 12000:  # Forward
                        self.motor_left.forward()
                        self.motor_right.forward()
                    elif value > 53000:  # Backward
                        self.motor_left.backward()
                        self.motor_right.backward()
                    else:
                        self.motor_left.stop()
                        self.motor_right.stop()
            elif event.type == ecodes.EV_KEY:
                if event.code == 304 and event.value == 1:  # Button A
                    print("Button A pressed")
                elif event.code == 304 and event.value == 0:  # Button A released
                    print("Button A released")

    def stop(self):
        self.power_on = False
        self.motor_left.stop()
        self.motor_right.stop()

def main():
    controller = GamepadGPIOControl()
    try:
        asyncio.run(controller.handle_events())
    except KeyboardInterrupt:
        controller.stop()
        print("Exiting...")

if __name__ == "__main__":
    main()