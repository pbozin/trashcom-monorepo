# test_main.py
import pytest
class TestCoffeeSipCoolDown:
    def test_can_sip_first_time(self):
        sip_cooldown = CoffeeSipCoolDown()
        assert sip_cooldown.can_sip('user1') == True

    def test_cannot_sip_too_early(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 290
        assert sip_cooldown.can_sip('user1') == False

    def test_can_sip_after_wait(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 305
        assert sip_cooldown.can_sip('user1') == True

    def test_multiple_users(self):
        sip_cooldown = CoffeeSipCoolDown()
        assert sip_cooldown.can_sip('user1') == True
        assert sip_cooldown.can_sip('user2') == True

    def test_cannot_sip_too_early_for_multiple_users(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 290
        assert sip_cooldown.can_sip('user1') == False
        assert sip_cooldown.can_sip('user2') == False

    def test_can_sip_after_wait_for_multiple_users(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 305
        assert sip_cooldown.can_sip('user1') == True
        assert sip_cooldown.can_sip('user2') == True

    def test_cannot_sip_too_early_for_same_user(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 290
        assert sip_cooldown.can_sip('user1') == False
        assert sip_cooldown.can_sip('user1') == False

    def test_can_sip_after_wait_for_same_user(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 305
        assert sip_cooldown.can_sip('user1') == True
        assert sip_cooldown.can_sip('user1') == True

    def test_cannot_sip_too_early_for_different_users(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 290
        assert sip_cooldown.can_sip('user1') == False
        assert sip_cooldown.can_sip('user2') == False

    def test_can_sip_after_wait_for_different_users(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 305
        assert sip_cooldown.can_sip('user1') == True
        assert sip_cooldown.can_sip('user2') == True

    def test_cannot_sip_too_early_for_all_users(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 290
        assert sip_cooldown.can_sip('user1') == False
        assert sip_cooldown.can_sip('user2') == False
        assert sip_cooldown.can_sip('user3') == False

    def test_can_sip_after_wait_for_all_users(self):
        sip_cooldown = CoffeeSipCoolDown()
        sip_cooldown.last_sip_time = time.time() - 305
        assert sip_cooldown.can_sip('user1') == True
        assert sip_cooldown.can_sip('user2') == True
        assert sip_cooldown.can_sip('user3') == True
