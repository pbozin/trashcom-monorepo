from datetime import datetime, timedelta

class CoffeeCup:
    def __init__(self):
        self.last_sip_time = None

    def sip(self):
        if self.last_sip_time is not None and (datetime.now() - self.last_sip_time) < timedelta(minutes=5):
            raise Exception('Cooldown period not over. Wait 5 minutes.')
        self.last_sip_time = datetime.now()
