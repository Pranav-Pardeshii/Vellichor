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






