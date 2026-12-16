from datetime import datetime, timedelta
import sys
class CoffeeCup:
    def __init__(self):
        self.last_sip_time = None
    def sip(self):
        if self.last_sip_time is not None:
            time_since_last_sip = datetime.now() - self.last_sip_time
            if time_since_last_sip < timedelta(minutes=5):
                remaining_time = timedelta(minutes=5) - time_since_last_sip
                minutes, seconds = divmod(remaining_time.seconds, 60)
                raise Exception(f'Cooldown period not over. Wait {minutes} minutes and {seconds} seconds before sipping again.')
        self.last_sip_time = datetime.now()
    def handle_input(self, command):
        if command == 'sip':
            try:
                self.sip()
                print('Sipped successfully! Enjoy your coffee.')
            except Exception as e:
                print(e)
        else:
            print('Unknown command. Type something valid.')
