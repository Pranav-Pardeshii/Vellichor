from pynput.keyboard import Controller, Key

class KeyController:
    def __init__(self):
        self._keyboard = Controller()
        self._gesture_to_key = {
            "jump"          : Key.up,
            "duck"          : Key.down,
            "lean_left"     : Key.left,
            "lean_right"    : Key.right,
        }
    def press(self, gesture: str) -> None:
        if gesture in self._gesture_to_key:
            key = self._gesture_to_key[gesture]
            self._keyboard.press(key)
            self._keyboard.release(key)
        
