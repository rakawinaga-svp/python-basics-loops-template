import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from sum_1_until_50 import main

def test_sum_1_until_50(capsys):
    main()
    captured = capsys.readouterr()
    expected_output = "The sum of integers from 1 to 50 is: 1275\n"
    assert captured.out == expected_output, "Sum of integers from 1 to 50 is incorrect"