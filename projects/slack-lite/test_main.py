# test_main.py

import pytest
from main import authenticate_user, send_message, receive_messages, create_channel, cli_interface
import sys
import io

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

def test_cli_interface_send(monkeypatch, capsys):
    monkeypatch.setattr(sys, 'argv', ['script.py', 'send', 'general', 'Hello'])
    cli_interface()
    captured = capsys.readouterr()
    assert 'Message sent to general: Hello' in captured.out

def test_cli_interface_receive(monkeypatch, capsys):
    monkeypatch.setattr(sys, 'argv', ['script.py', 'receive', 'general'])
    cli_interface()
    captured = capsys.readouterr()
    assert 'Message in general' in captured.out

def test_cli_interface_create_channel(monkeypatch, capsys):
    monkeypatch.setattr(sys, 'argv', ['script.py', 'create_channel', 'new-channel'])
    cli_interface()
    captured = capsys.readouterr()
    assert 'Channel created: new-channel' in captured.out

def test_cli_interface_invalid_command(capsys):
    monkeypatch.setattr(sys, 'argv', ['script.py', 'invalid'])
    cli_interface()
    captured = capsys.readouterr()
    assert 'Invalid command' in captured.err

def test_cli_interface_missing_args(capsys):
    monkeypatch.setattr(sys, 'argv', ['script.py', 'send'])
    cli_interface()
    captured = capsys.readouterr()
    assert 'Please provide all required arguments.' in captured.err
