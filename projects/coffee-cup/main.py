# main.py
import time

def sip_coffee(cool_down=False):
    if cool_down:
        print('Please wait for the cooldown period to finish.')
        return False
    else:
        print('Enjoy your coffee!')
        time.sleep(300)  # 5 minutes in seconds
        return True
