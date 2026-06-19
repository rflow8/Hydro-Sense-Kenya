import numpy as np
from src.numerical_methods import trapezoidal_rule, simpson_rule

def test_trapezoidal_rule():
    y = np.array([1, 2, 3]) # area under x from 0 to 2
    dx = 1.0
    # (1/2)*(1 + 2*2 + 3) = 4
    assert trapezoidal_rule(y, dx) == 4.0

def test_simpson_rule():
    y = np.array([1, 4, 1])
    dx = 1.0
    # (1/3)*(1 + 4*4 + 1) = 6
    assert simpson_rule(y, dx) == 6.0