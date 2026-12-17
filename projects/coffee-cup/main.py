# main.py
import time
from datetime import timedelta

class CoffeeCup:
    def __init__(self):
        self.last_sip_time = None

    def sip(self):
        if self.last_sip_time is not None and (time.time() - self.last_sip_time) < 300:
            raise Exception('Please wait 5 minutes before sipping again.')
        else:
            self.last_sip_time = time.time()
            return 'Sip successful! Enjoy your coffee.'
