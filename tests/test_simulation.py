import pytest
import numpy as np
from src.simulation import calculate_et, water_balance_step

def test_et_calculation():
    # Test with project formula: ET = max(0, 0.12*25 + 0.35*2 + 2.4*0.8 - 0.025*60)
    # T=25, W=2, Solar=0.8, H=60 -> 3.0 + 0.7 + 1.92 - 1.5 = 4.12
    result = calculate_et(25, 2, 0.8, 60)
    assert pytest.approx(result, 0.01) == 4.12

def test_water_balance_physics():
    # S_t+1 = 30 + 5 + 0 - 2 - 1 = 32
    result = water_balance_step(30, 5, 0, 2, 1)
    assert result == 32.0