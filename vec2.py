import math, random

class Vec2:
    x: int
    y: int

    def __init__(self, x: int = 0, y: int = 0) -> None:
        self.x = x
        self.y = y

    def __add__(self, other) -> 'Vec2':
        if type(other) is int:
            return Vec2(self.x + other, self.y + other)
        if type(other) is Vec2:
            return Vec2(self.x + other.x, self.y + other.y)
    
    def __iadd__(self, other) -> 'Vec2':
        if type(other) is int:
            self.x += other
            self.y += other
        if type(other) is Vec2:
            self.x += other.x
            self.y += other.y
        
        return self

    def __sub__(self, other) -> 'Vec2':
        if type(other) is int:
            return Vec2(self.x - other, self.y - other)
        if type(other) is Vec2:
            return Vec2(self.x - other.x, self.y - other.y)

    def __mul__(self, other) -> 'Vec2':
        if type(other) is int:
            return Vec2(self.x * other, self.y * other)
        if type(other) is Vec2:
            mag_a = math.sqrt(self.x ** 2 + self.y ** 2)
            mag_b = math.sqrt(other.x ** 2 + other.y ** 2)
            theta = math.atan((self.y + other.y) / (self.x + other.x))

            return mag_a * mag_b * math.cos(theta)

    def __mod__(self, other) -> 'Vec2':
        if type(other) is int:
            return Vec2(self.x % other, self.y % other)

    def __eq__(self, value: 'Vec2') -> bool:
        return self.x == value.x and self.y == value.y

    def __ne__(self, value: 'Vec2') -> bool:
        return self.x != value.x or self.y != value.y
    
    def __lt__(self, other) -> bool:
        return self.x < self.x and self.y < self.y

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def tup(self) -> tuple:
        return self.x, self.y

    @staticmethod
    def from_tup(val: tuple) -> 'Vec2':
        return Vec2(val[0], val[1])

    @staticmethod
    def random(min: int, max: int) -> 'Vec2':
        return Vec2(random.randint(min, max), random.randint(min, max))

    def scale(self, factor: int) -> 'Vec2':
        self.x *= factor
        self.y *= factor

        return self.copy()
    
    def reduce(self, factor: int) -> 'Vec2':
        self.x //= factor
        self.y //= factor

        return self.copy()
    
    def copy(self) -> 'Vec2':
        return Vec2(self.x, self.y)
    
    def rot_left(self) -> 'Vec2':
        x = -self.y
        y = self.x
        self.x = x
        self.y = y

        return self
    
    def rot_right(self) -> 'Vec2':
        x = self.y
        y = -self.x
        self.x = x
        self.y = y

        return self