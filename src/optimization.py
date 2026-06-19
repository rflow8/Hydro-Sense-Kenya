import numpy as np

def get_irrigation_decision(current_moisture, min_threshold, target_moisture):
    """
    Threshold-based decision: If moisture drops below minimum, 
    return amount needed to reach target.
    """
    if current_moisture < min_threshold:
        return target_moisture - current_moisture
    return 0.0

def apply_smart_irrigation(s0, rainfall, et_values, drainage_coeff, min_s, target_s, days):
    """
    Simulates moisture over time while applying irrigation 
    only when thresholds are met.
    """
    moisture_levels = [s0]
    irrigation_applied = []
    
    for t in range(days):
        current_s = moisture_levels[-1]
        
        # Optimization Decision
        i_t = get_irrigation_decision(current_s, min_s, target_s)
        irrigation_applied.append(i_t)
        
        # Physical Model Step (Using Euler for logic simplicity)
        d_t = current_s * drainage_coeff
        s_next = current_s + rainfall[t] + i_t - et_values[t] - d_t
        moisture_levels.append(s_next)
        
    return np.array(moisture_levels), np.array(irrigation_applied)