import pytest
from main import greet, main
import sys
import io

def test_greet_default():
    assert greet() == 'Hello, Universe!'

def test_greet_custom():
    assert greet('World') == 'Hello, World!'

def test_main_no_args(capsys):
    sys.argv = ['main.py']
    main()
    captured = capsys.readouterr()
    assert captured.out.strip() == 'Hello, Universe!'

def test_main_with_args(capsys):
    sys.argv = ['main.py', 'Alice', 'Bob']
    main()
    captured = capsys.readouterr()
    assert captured.out.strip() == 'Hello, Alice Bob!'
