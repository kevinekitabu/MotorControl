import pygame
from gpiozero import Motor, PWMOutputDevice
from time import sleep

# Motor and enable pin setup
motor_a = Motor(forward=17, backward=27)
motor_b = Motor(forward=22, backward=23)
enable_a = PWMOutputDevice(24)
enable_b = PWMOutputDevice(25)
enable_a.value = 1.0  # Full speed
enable_b.value = 1.0  # Full speed

def stop_motors():
    motor_a.stop()
    motor_b.stop()

def move_forward():
    motor_a.forward()
    motor_b.forward()

def move_backward():
    motor_a.backward()
    motor_b.backward()


def turn_left():
    motor_a.backward()
    motor_b.forward()

def turn_right():
    motor_a.forward()
    motor_b.backward()

def main():

    pygame.init()
    pygame.joystick.init()

    if pygame.joystick.get_count() < 1:
        print("No joystick detected!")
        return
    joystick = pygame.joystick.Joystick(0)
    joystick.init()
    print(f"Joystick connected: {joystick.get_name()}")
    print(f"Axes: {joystick.get_numaxes()}, Buttons: {joystick.get_numbuttons()}, Hats: {joystick.get_numhats()}")

    try:
        while True:
            pygame.event.pump()
            y_axis = joystick.get_axis(1)  # Left stick Y-axis
            x_axis = joystick.get_axis(0)  # Left stick X-axis
            # Print all axis values for debugging
            axis_values = [joystick.get_axis(i) for i in range(joystick.get_numaxes())]
            print(f"Axis values: {axis_values}", end='\r')
            lt = joystick.get_axis(5)      # LT trigger (usually axis 2)
            rt = joystick.get_axis(4)      # RT trigger (usually axis 5)
            # Axis value: -1 (up/left) to 1 (down/right), triggers: -1 (released) to 1 (pressed)
            # Determine movement direction
            moving = False
            if rt > 0.5:
                moving = True
                if x_axis < -0.5:
                    print("Forward + Left")
                    motor_a.backward()
                    motor_b.forward()
                elif x_axis > 0.5:
                    print("Forward + Right")
                    motor_a.forward()
                    motor_b.backward()
                else:
                    print("Forward")
                    move_forward()
            elif lt > 0.5:
                moving = True
                if x_axis < -0.5:
                    print("Backward + Left")
                    motor_a.backward()
                    motor_b.forward()
                elif x_axis > 0.5:
                    print("Backward + Right")
                    motor_a.forward()
                    motor_b.backward()
                else:
                    print("Backward")
                    move_backward()
            elif abs(x_axis) > 0.5:
                moving = True
                if x_axis < -0.5:
                    print("Left")
                    turn_left()
                elif x_axis > 0.5:
                    print("Right")
                    turn_right()
            if not moving:
                stop_motors()
            sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        stop_motors()
        pygame.quit()

if __name__ == "__main__":
    main()
