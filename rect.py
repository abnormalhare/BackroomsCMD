from vec2 import Vec2
from enum import Enum

class Rect:
    x: int
    y: int
    w: int
    h: int

    def __init__(self, x: int = None, y: int = None, pos: Vec2 = None, w: int = None, h: int = None, size: Vec2 = None):
        if pos is not None:
            self.x, self.y = pos.tup()
        else:
            if x is not None:
                self.x = x
            if y is not None:
                self.y = y
        
        if size is not None:
            self.w, self.h = size.tup()
        else:
            if w is not None:
                self.w = w
            if h is not None:
                self.h = h
    
    def get_pos(self) -> Vec2:
        return Vec2(self.x, self.y)
    
    def get_size(self) -> Vec2:
        return Vec2(self.w, self.h)

    def right(self) -> int:
        return self.x + self.w

    def bottom(self) -> int:
        return self.y + self.h