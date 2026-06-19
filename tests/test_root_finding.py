import pytest
from src.numerical_methods import bisection_method, newton_raphson

def test_bisection_accuracy():
    func = lambda x: x**2 - 9  # Root is 3
    root, iters = bisection_method(func, 0, 5)
    assert pytest.approx(root, 0.001) == 3.0

def test_newton_raphson_accuracy():
    func = lambda x: x**2 - 9
    dfunc = lambda x: 2*x
    root, iters = newton_raphson(func, dfunc, 2)
    assert pytest.approx(root, 0.001) == 3.0