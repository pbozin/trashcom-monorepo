# main.py
import time
class CoffeeSipCoolDown:
    def __init__(self):
        self.last_sip_time = None

    def can_sip(self, user_id):
        if self.last_sip_time is None or (time.time() - self.last_sip_time) >= 300:
            self.last_sip_time = time.time()
            return True
        else:
            print(f'User {user_id} must wait. Impatient users will be reported!')
            return False
