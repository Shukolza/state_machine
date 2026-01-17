import time
from transitions import Machine

# The transitions library provides a base
# for building state machines


# This is a CLASS. If you don't know what these are, you can read
# https://www.w3schools.com/python/python_classes.asp
class TrafficLight:
    # Defining STATES of a state machine
    states = ["red", "yellow", "green"]

    # This is a class METHOD. It always must take 'self' as the first argument
    # You can read about them at https://www.w3schools.com/PYTHON/python_class_methods.asp
    def on_enter_red(self):
        # this method will be called when state is changed to red
        print("🛑 RED LIGHT - STOP")

    def on_enter_yellow(self):
        print("🟡 YELLOW LIGHT - PREPARE")

    def on_enter_green(self):
        print("🟢 GREEN LIGHT - GO")

    def cycle(self):
        # This is a helper method, it just prints the current state
        print(f"Current state: {self.state}")  # type: ignore
        print("---")


# light is an INSTANCE of class TrafficLight
light = TrafficLight()
machine = Machine(  # Here the magic happens
    light,  # We are creating a machine based on our light
    states=light.states,  # with states of our light
    initial="red",  # initial state is red
    transitions=[  # defining allowed transitions
        ["prepare", "red", "yellow"],  # red -> yellow
        # ^^^^^^ name for the transition method
        ["go", "yellow", "green"],  # yellow -> green
        ["slow_down", "green", "yellow"],  # green -> yellow
        ["stop", "yellow", "red"],  # yellow -> red
    ],
)


# this construction makes the code run only if you run it directly
# learn more: https://stackoverflow.com/questions/419163/
if __name__ == "__main__":
    enable_wait = input("Enable time? (y/[n]) > ")
    if (not enable_wait) or enable_wait == "n":
        WAITING_ENABLED = False
    else:
        WAITING_ENABLED = True

    print("Exit with ^C")
    try:
        while True:
            light.cycle()  # red
            time.sleep(10 if WAITING_ENABLED else 1)
            light.prepare()  # type: ignore
            light.cycle()  # yellow
            time.sleep(3 if WAITING_ENABLED else 1)
            light.go()  # type: ignore
            light.cycle()  # green
            time.sleep(10 if WAITING_ENABLED else 1)
            light.slow_down()  # type: ignore
            light.cycle()  # yellow
            time.sleep(3 if WAITING_ENABLED else 1)
            light.stop()  # back to red # type: ignore
    except KeyboardInterrupt:
        print("\nBye!")
