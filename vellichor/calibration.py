import time
from vellichor.capture import run_loop

class Calibrator:
    def __init__(self, duration_seconds: float = 3):
        self.duration_seconds = duration_seconds
        self.start_time = None
        self.samples = []
        self.baseline_y = None
        self.baseline_x = None

    def is_calibrating(self) -> bool:
        if self.start_time is None :
            self.start_time = time.time()
        elapsed = time.time() - self.start_time
        if elapsed < self.duration_seconds:
            return True
        else:
            return False

    def add_sample(self, shoulder_x: float, hip_y: float) -> None:
        if self.is_calibrating():
            self.samples.append((shoulder_x, hip_y))
    
    def finalize(self)-> None:
        x_coords, y_coords = zip(*self.samples)
        self.baseline_x = sum(x_coords)/len(x_coords)
        self.baseline_y = sum(y_coords)/ len(y_coords)

class GestureDebouncer:
    def __init__(self, cooldown_seconds: float = 0.3):
        self.cooldown_seconds = cooldown_seconds
        self.last_fired = {}
    def should_fire(self, gesture: str)->bool:
        if gesture == 'neutral':
            return False
        if gesture not in self.last_fired:
            self.last_fired[gesture] = time.time()
            return True
        elapsed = time.time() - self.last_fired[gesture] 
        if elapsed < self.cooldown_seconds:
            return False
        else:
            self.last_fired[gesture] = time.time()
            return True




