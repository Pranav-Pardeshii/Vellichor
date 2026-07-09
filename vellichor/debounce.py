import time 
class GestureDebouncer:
    def __init__(self, cooldown_seconds: float = 0.8):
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