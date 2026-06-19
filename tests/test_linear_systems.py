import numpy as np
from src.numerical_methods import gaussian_elimination

def test_gaussian_elimination():
    A = np.array([[3, 1], [1, 2]])
    b = np.array([9, 8])
    # x should be [2, 3]
    x = gaussian_elimination(A, b)
    assert np.allclose(x, [2.0, 3.0])