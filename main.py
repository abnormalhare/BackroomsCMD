import curses, time

from player import Player
from vec2 import Vec2
from maze import Maze
from rect import Rect
import maze_structures as ms

running = True
player = Player(16, 16)
maze = Maze()
screen_size: Vec2 = Vec2(0, 0)
fps = 60
max_delta = 1 / fps

def get_screen_rect(player: Player, scr_size: Vec2) -> Rect:
    rect = Rect(
        x=(player.pos.x - scr_size.x // 2),
        y=(player.pos.y - scr_size.y // 2),
        w=(scr_size.x),
        h=(scr_size.y)
    )

    return rect

def run(screen: curses.window):
    screen.nodelay(True)
    curses.curs_set(False)

    maze.add_maze_type("basic", ms.Maze0, ms.maze_0_strucs, ms.maze_0_generate, ms.maze_0_fix_edges, True)

    while running:
        time_start = time.time()
        screen_size.y, screen_size.x = screen.getmaxyx()

        player.detect_input(screen, maze)
        screen_rect = get_screen_rect(player, screen_size)

        screen.clear()

        maze.output_maze(screen, screen_rect, player.pos)
        screen.addch(screen_size.y // 2, screen_size.x // 2, '1')
        
        screen.refresh()
        delta = time.time() - time_start
        time.sleep(max(0, max_delta - delta))

if __name__ == "__main__":
    curses.wrapper(run)