import curses

from typing import Callable

from vec2 import Vec2
from rect import Rect

from maze_chunk import *

def to_screen_position(x: int, y: int, screen_size: Vec2, player_pos: Vec2) -> Vec2:
    return Vec2(
        x - (player_pos.x - screen_size.x // 2),
        y - (player_pos.y - screen_size.y // 2)
    )

def tup_to_vec2(tup: tuple) -> Vec2:
    return Vec2(tup[0], tup[1])

class Maze:
    chunks: dict[Vec2, MazeChunk]
    mazes: dict[str, MazeType]
    curr_maze: str
    maze_data: dict

    def __init__(self):
        self.chunks = {}
        self.mazes = {}
        self.curr_maze = ""
        self.maze_data = {}

    def add_maze_type(self, name: str, enum: type, structures: dict, gen_func: Callable, fix_edges: Callable, to_set: bool = False) -> None:
        self.mazes[name] = MazeType(enum, structures, gen_func, fix_edges)
        if to_set: self.curr_maze = name
    
    def set_maze(self, name: str) -> None:
        self.curr_maze = name
    
    def print_chunk(self, curr_chunk: Vec2, chunk_text: str, screen: curses.window, screen_rect: Rect, player_pos: Vec2):
        curr_chunk.scale(32)

        offset_left, offset_right, offset_top, offset_bottom = 0, 0, 0, 0

        if curr_chunk.x < screen_rect.x:
            offset_left   = screen_rect.x - curr_chunk.x
        if curr_chunk.x > screen_rect.right() - CHUNK_SIZE:
            offset_right  = curr_chunk.x - screen_rect.right() + CHUNK_SIZE
        if curr_chunk.y < screen_rect.y:
            offset_top    = screen_rect.y - curr_chunk.y
        if curr_chunk.y > screen_rect.bottom() - CHUNK_SIZE:
            offset_bottom = curr_chunk.y - screen_rect.bottom() + CHUNK_SIZE

        for y, line in enumerate(chunk_text[offset_top:]):
            # for some reason, curses can't print the bottom line of the terminal?
            if offset_bottom != 0 and y >= MAX_CHUNK_LINE - offset_bottom: break

            index_offset_right = len(line) - offset_right
            line_str = line[offset_left:index_offset_right]
            screen_pos = to_screen_position(curr_chunk.x + offset_left, curr_chunk.y + offset_top + y, screen_rect.get_size(), player_pos)

            if screen_pos.y == screen_rect.h - 1: break

            try:
                screen.addstr(screen_pos.y, screen_pos.x, line_str)
            except: pass
    
    def output_small_maze(self, screen: curses.window, screen_rect: Rect, player_pos: Vec2):
        curr_chunk = Vec2(0, 0)
        chunk_index = curr_chunk.tup()

        if self.chunks.get(chunk_index) is None:
            self.chunks[chunk_index] = MazeChunk(self.mazes[self.curr_maze], curr_chunk.copy())
            self.chunks[chunk_index].generate(self.chunks[chunk_index], self.maze_data)

        self.print_chunk(curr_chunk, self.chunks[chunk_index].output(), screen, screen_rect, player_pos)


    def output_maze(self, screen: curses.window, screen_rect: Rect, player_pos: Vec2):
        topleft = screen_rect.get_pos()
        topleft.reduce(CHUNK_SIZE)

        bottomright = (screen_rect.get_size() - 1) + screen_rect.get_pos()
        bottomright.reduce(CHUNK_SIZE)

        curr_chunk = topleft.copy()

        all_chunk_text: dict = {}

        while curr_chunk.y <= bottomright.y:
            while curr_chunk.x <= bottomright.x:
                chunk_index = curr_chunk.tup()
                if self.chunks.get(chunk_index) is None:
                    self.chunks[chunk_index] = MazeChunk(self.mazes[self.curr_maze], curr_chunk.copy())
                    self.maze_data = self.chunks[chunk_index].generate(self.chunks[chunk_index], self.maze_data)
                elif self.chunks[chunk_index].stage == 1:
                    self.chunks[chunk_index].fix_edges(self.chunks[chunk_index], self.get_struc_index_at)
                else:
                    all_chunk_text[chunk_index] = self.chunks[chunk_index].output()

                curr_chunk.x += 1
            curr_chunk.y += 1
            curr_chunk.x = topleft.x
        
        for chunk_pos, chunk_text in all_chunk_text.items():
            self.print_chunk(tup_to_vec2(chunk_pos), chunk_text, screen, screen_rect, player_pos)
    
    def get_struc_index_at(self, pos: Vec2) -> Structure | None:
        og_pos = pos.copy()
        pos.reduce(CHUNK_SIZE)
        if self.chunks.get(pos.tup()) is None:
            return None
        chunk = self.chunks[pos.tup()]
        struc_index = chunk.enum(chunk.at(og_pos.x % 32, og_pos.y % 32))
        return struc_index

    def get_struc_at(self, pos: Vec2) -> Structure | None:
        og_pos = pos.copy()
        pos.reduce(CHUNK_SIZE)
        if self.chunks.get(pos.tup()) is None:
            return None
        chunk = self.chunks[pos.tup()]
        struc_index = chunk.enum(chunk.at(og_pos.x % 32, og_pos.y % 32))
        return chunk.structures[struc_index]