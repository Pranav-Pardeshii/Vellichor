def classify_vertical_movement(current_y: float, baseline_y: float, threshold: float = 0.05) -> str:
    diff = current_y - baseline_y
    if diff <- threshold:
        return "jump"
    elif diff > threshold:
        return "duck"
    else:
        return "neutral"
    
def classify_horizontal_movement(current_x: float, baseline_x: float, threshold:float = 0.05) -> str:
    pass