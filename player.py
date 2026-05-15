from vec2 import Vec2
from maze import Maze
import curses
from enum import Enum
from maze_chunk import Structure, Collision, Direction

class Player:
    pos: Vec2
    
    def __init__(self, x: int, y: int):
        self.pos = Vec2(x, y)

    def detect_input(self, screen: curses.window, maze: Maze):
        key = screen.getch()
        if key == -1:
            return

        if key == ord('w') and not self.check_struc_coll(maze, Direction.UP):
            self.pos.y -= 1
        if key == ord('s') and not self.check_struc_coll(maze, Direction.DOWN):
            self.pos.y += 1
        if key == ord('a') and not self.check_struc_coll(maze, Direction.LEFT):
            self.pos.x -= 1
        if key == ord('d') and not self.check_struc_coll(maze, Direction.RIGHT):
            self.pos.x += 1
    
    def check_struc_coll(self, maze: Maze, dir: Direction) -> bool:
        coll = self.struc_in_direction(maze, dir).collision

        if (coll & Collision.LEFT) != 0 and dir == Direction.RIGHT:
            return True
        if (coll & Collision.RIGHT) != 0 and dir == Direction.LEFT:
            return True
        if (coll & Collision.TOP) != 0 and dir == Direction.DOWN:
            return True
        if (coll & Collision.BOTTOM) != 0 and dir == Direction.UP:
            return True
        return False

    def struc_in_direction(self, maze: Maze, dir: Direction) -> Structure:
        return maze.get_struc_at(self.pos + dir.value)