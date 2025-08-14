import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from multiplication_table_5 import main

def test_multiplication_table_5(capsys):
    main()
    captured = capsys.readouterr()
    expected_output = "\n".join(f"5 x {i} = {5 * i}" for i in range(1, 11)) + "\n"
    assert captured.out == expected_output, "Multiplication table of 5 is incorrect"