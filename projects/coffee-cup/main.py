class CoffeeCup:
    def __init__(self, cooldown_minutes=5):
        self.cooldown_minutes = cooldown_minutes
        self.last_sip_time = None

    def sip(self, timestamp):
        if self.last_sip_time is None:
            self.last_sip_time = timestamp
            return True

        time_since_last_sip = timestamp - self.last_sip_time
        cooldown_seconds = self.cooldown_minutes * 60

        if time_since_last_sip >= cooldown_seconds:
            self.last_sip_time = timestamp
            return True
        else:
            return False
