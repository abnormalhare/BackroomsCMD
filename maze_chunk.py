from enum import Enum
from typing import Callable
from copy import deepcopy
import curses
from vec2 import Vec2
from rect import Rect

CHUNK_SIZE: int = 32
MAX_CHUNK_LINE: int = CHUNK_SIZE - 1

class Collision(Enum):
    NONE = 0
    LEFT   = 1
    RIGHT  = 2
    TOP    = 4
    BOTTOM = 8
    ALL = 15

    def __and__(self, value: 'Collision'):
        return self.value & value.value

class Structure:
    char: str
    collision: Collision

    def __init__(self, char: str, collision: Collision):
        self.char = char
        self.collision = collision

class Direction(Enum):
    LEFT   = Vec2(-1, 0)
    RIGHT  = Vec2(1, 0)
    UP     = Vec2(0, -1)
    DOWN   = Vec2(0, 1)

class MazeType:
    structures: dict[Enum | int, str]
    enum: type
    generate: Callable
    fix_edges: Callable

    def __init__(self, enum: type, structures: dict[Enum | int, str], gen_func: Callable, fix_edges: Callable):
        self.position = Vec2
        self.structures = structures
        self.enum = enum
        self.generate = gen_func
        self.fix_edges = fix_edges

def default_gen_func(self: 'MazeChunk', data: dict):
    self.area = [1] * (CHUNK_SIZE ** 2)

class MazeChunk:
    area: list[int]
    structures: dict[Enum | int, Structure]
    enum: type
    generate: Callable[['MazeChunk', dict], dict]
    fix_edges: Callable[['MazeChunk', Callable]]
    pos: Vec2
    stage: int

    output_cache: list[list[str]]
    update: bool

    def __init__(self, mtype: MazeType, pos: Vec2) -> None:
        self.area = []
        self.structures = mtype.structures
        self.enum = mtype.enum
        self.generate = mtype.generate or default_gen_func
        self.fix_edges = mtype.fix_edges
        self.update = True
        self.pos = pos
        self.stage = 0
    
    def output(self) -> list[list[str]]:
        if not self.update:
            return self.output_cache

        out = []
        for y in range(CHUNK_SIZE):
            line = ""
            for x in range(CHUNK_SIZE):
                line += self.structures[self.enum(self.at(x, y))].char
            out.append(line)
        
        self.update = False
        self.output_cache = deepcopy(out)
        
        return out
    
    def at(self, x: int, y: int) -> int:
        return self.area[y * CHUNK_SIZE + x]

    def atv(self, pos: Vec2) -> int:
        return self.area[pos.y * CHUNK_SIZE + pos.x]

    def put(self, x: int, y: int, val: int):
        self.area[y * CHUNK_SIZE + x] = val
    
    def putv(self, pos: Vec2, val: int):
        if self.not_in_chunk(pos): return
        self.area[pos.y * CHUNK_SIZE + pos.x] = val
    
    def not_in_chunk(self, pos: Vec2) -> bool:
        return pos.x < 0 or pos.x >= CHUNK_SIZE or pos.y < 0 or pos.y >= CHUNK_SIZE

    def to_global_position(self, pos: Vec2) -> Vec2:
        global_chunk_pos = self.pos.copy().scale(CHUNK_SIZE)
        return global_chunk_pos + pos

    def to_local_position(self, pos: Vec2) -> Vec2 | None:
        chunk_pos = self.pos.copy().reduce(CHUNK_SIZE)
        if chunk_pos != pos: return None
        return pos % CHUNK_SIZE