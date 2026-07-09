def classify_vertical_movement(current_y: float, baseline_y: float, threshold: float = 0.20) -> str:
    diff = current_y - baseline_y
    if diff < -threshold + 0.10:
        return "jump"
    elif diff > threshold:
        return "duck"
    else:
        return "neutral"
    
def classify_horizontal_movement(current_x: float, baseline_x: float, threshold:float = 0.20) -> str:
    diff = current_x - baseline_x
    if diff < -threshold:
        return "lean_left"
    elif diff > threshold:
        return "lean_right"
    else:
        return "neutral"