import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from factorial import factorial

def test_factorial():
    assert factorial(0) == 1, "Factorial of 0 should be 1"
    assert factorial(1) == 1, "Factorial of 1 should be 1"
    assert factorial(2) == 2, "Factorial of 2 should be 2"
    assert factorial(3) == 6, "Factorial of 3 should be 6"
    assert factorial(4) == 24, "Factorial of 4 should be 24"
    assert factorial(5) == 120, "Factorial of 5 should be 120"