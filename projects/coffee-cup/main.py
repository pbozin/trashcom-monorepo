# main.py
import time
class CoffeeCup:
    def __init__(self):
        self.last_sip_time = None

    def sip(self):
        current_time = time.time()
        if self.last_sip_time is not None and (current_time - self.last_sip_time) < 300:
            return 'Please wait a bit before sipping again. You are too impatient!'
        else:
            self.last_sip_time = current_time
            return 'Enjoy your sip!'
