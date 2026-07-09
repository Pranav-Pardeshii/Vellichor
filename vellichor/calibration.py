import time
from vellichor.capture import run_loop

class Calibrator:
    def __init__(self, duration_seconds: float = 3):
        self.duration_seconds = duration_seconds
        self.start_time = None
        self.samples = []
        self.baseline_y = None

    def is_calibrating(self) -> bool:
        if self.start_time is None :
            self.start_time = time.time()
        elapsed = time.time() - self.start_time
        if elapsed < self.duration_seconds:
            return True
        else:
            return False

    def add_sample(self, hip_y: float) -> None:
        if self.is_calibrating():
            self.samples.append(hip_y)
    
    def finalize(self)-> None:
        self.baseline_y = sum(self.samples)/ len(self.samples)
