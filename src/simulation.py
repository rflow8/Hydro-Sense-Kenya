import numpy as np

def calculate_et(temp, wind, solar, humidity):
    """
    Calculates Simplified Evapotranspiration (ET) based on the project formula.
    ET = max(0, 0.12*T + 0.35*W + 2.4*Solar - 0.025*H)
    """
    et = 0.12 * temp + 0.35 * wind + 2.4 * solar - 0.025 * humidity
    return np.maximum(0, et)

def water_balance_step(s_t, r_t, i_t, et_t, d_t):
    """
    Calculates soil moisture for the next time step.
    S_(t+1) = S_t + R_t + I_t - ET_t - D_t
    """
    return s_t + r_t + i_t - et_t - d_t

def simulate_euler(s0, rainfall, irrigation, et_values, drainage_coeffs, days):
    """
    Simulates soil moisture using the Euler method (Level 5).
    """
    results = [s0]
    for t in range(days):
        # Simplified drainage: loss is a coefficient of current moisture above a threshold
        d_t = results[-1] * drainage_coeffs
        s_next = water_balance_step(
            results[-1], rainfall[t], irrigation[t], et_values[t], d_t
        )
        results.append(s_next)
    return np.array(results)

def simulate_rk4(s0, rainfall, irrigation, et_values, drainage_coeffs, days):
    """
    Simulates soil moisture using the Runge-Kutta (RK4) method (Level 5).
    """
    results = [s0]
    dt = 1.0  # 1 day step

    def f(s, t_idx):
        # Rate of change: R + I - ET - D
        # Note: t_idx is cast to int to index arrays
        idx = int(min(t_idx, days - 1))
        return rainfall[idx] + irrigation[idx] - et_values[idx] - (s * drainage_coeffs)

    for t in range(days):
        s = results[-1]
        k1 = dt * f(s, t)
        k2 = dt * f(s + 0.5 * k1, t + 0.5)
        k3 = dt * f(s + 0.5 * k2, t + 0.5)
        k4 = dt * f(s + k3, t + 1)

        s_next = s + (k1 + 2 * k2 + 2 * k3 + k4) / 6
        results.append(s_next)
    return np.array(results)
