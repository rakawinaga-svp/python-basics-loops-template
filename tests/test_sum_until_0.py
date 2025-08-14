import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from sum_until_0 import main

def test_sum_until_0(monkeypatch, capsys):
    # Simulate user input
    inputs = iter([5, 10, 15, 0])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    
    main()
    
    captured = capsys.readouterr()
    expected_output = "The sum of the numbers entered until 0 is: 30\n"
    assert captured.out == expected_output, "Sum of numbers until 0 is incorrect"