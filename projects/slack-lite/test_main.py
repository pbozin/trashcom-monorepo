# test_main.py

import pytest
from main import authenticate_user, send_message, receive_messages, create_channel

def test_authenticate_user():
    assert authenticate_user('admin', 'password') == True
    assert authenticate_user('user', 'pass') == False

def test_send_message(capsys):
    send_message('general', 'Hello, world!')
    captured = capsys.readouterr()
    assert 'Message sent to general: Hello, world!' in captured.out

def test_receive_messages():
    messages = receive_messages('general')
    assert isinstance(messages, list)
    assert len(messages) == 1
    assert 'Message in general' in messages[0]

def test_create_channel(capsys):
    create_channel('new-channel')
    captured = capsys.readouterr()
    assert 'Channel created: new-channel' in captured.out
