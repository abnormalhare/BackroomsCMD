from enum import Enum
import random
from maze_chunk import MazeChunk, CHUNK_SIZE, Collision, Structure, Direction
from rect import Rect
from vec2 import Vec2
from typing import Callable

class Maze0(Enum):
    EMPTY = 0
    HORIZ = 1
    VERT = 2
    BLOCK = 3
    DIAG = 4
    BDIAG = 5
    CROSS = 6

maze_0_strucs: dict[Maze0, dict] = {
    Maze0.EMPTY: Structure(" ", Collision.NONE),
    Maze0.HORIZ: Structure("-", Collision.ALL),
    Maze0.VERT: Structure("|", Collision.ALL),
    Maze0.BLOCK: Structure("0", Collision.ALL),
    Maze0.DIAG: Structure("/", Collision.ALL),
    Maze0.BDIAG: Structure("\\", Collision.ALL),
    Maze0.CROSS: Structure("X", Collision.ALL),
}

# changes BLOCK into other struc type based on
# the empty tiles around
# looks like this
#    248
# -> 1X1
#    842
maze_0_block_to_struc: list[Maze0] = [
    Maze0.BLOCK, Maze0.HORIZ, Maze0.BDIAG, Maze0.VERT,  Maze0.VERT,  Maze0.HORIZ, Maze0.VERT,  Maze0.DIAG,  # 0000 0xxx
    Maze0.DIAG,  Maze0.DIAG,  Maze0.HORIZ, Maze0.DIAG,  Maze0.HORIZ, Maze0.DIAG,  Maze0.HORIZ, Maze0.DIAG,  # 0000 1xxx
    Maze0.HORIZ, Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, # 0001 0xxx
    Maze0.VERT,  Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, # 0001 1xxx
    Maze0.BDIAG, Maze0.BDIAG, Maze0.BDIAG, Maze0.BDIAG, Maze0.BDIAG, Maze0.CROSS, Maze0.BDIAG, Maze0.CROSS, # 0010 0xxx
    Maze0.VERT,  Maze0.CROSS, Maze0.BDIAG, Maze0.VERT,  Maze0.BDIAG, Maze0.CROSS, Maze0.BDIAG, Maze0.CROSS, # 0010 1xxx
    Maze0.VERT,  Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, # 0011 0xxx
    Maze0.VERT,  Maze0.HORIZ, Maze0.HORIZ, Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, Maze0.BDIAG, Maze0.HORIZ, # 0011 1xxx
    Maze0.VERT,  Maze0.BDIAG, Maze0.BDIAG, Maze0.BDIAG, Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  # 0100 0xxx
    Maze0.DIAG,  Maze0.CROSS, Maze0.VERT,  Maze0.CROSS, Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  # 0100 1xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.VERT,  Maze0.CROSS, Maze0.CROSS, Maze0.CROSS, # 0101 0xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.VERT,  Maze0.HORIZ, Maze0.VERT,  Maze0.CROSS, Maze0.VERT,  Maze0.CROSS, # 0101 1xxx
    Maze0.HORIZ, Maze0.BDIAG, Maze0.BDIAG, Maze0.BDIAG, Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  # 0110 0xxx
    Maze0.VERT,  Maze0.CROSS, Maze0.VERT,  Maze0.CROSS, Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.HORIZ, # 0110 1xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.VERT,  Maze0.CROSS, Maze0.VERT,  Maze0.BDIAG, # 0111 0xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.VERT,  Maze0.HORIZ, Maze0.VERT,  Maze0.CROSS, Maze0.VERT,  Maze0.BDIAG, # 0111 1xxx
    Maze0.DIAG,  Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.DIAG,  Maze0.DIAG,  Maze0.DIAG,  Maze0.DIAG,  # 1000 0xxx
    Maze0.DIAG,  Maze0.DIAG,  Maze0.CROSS, Maze0.DIAG,  Maze0.HORIZ, Maze0.DIAG,  Maze0.CROSS, Maze0.DIAG,  # 1000 1xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, # 1001 0xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, # 1001 1xxx
    Maze0.HORIZ, Maze0.BDIAG, Maze0.CROSS, Maze0.BDIAG, Maze0.CROSS, Maze0.CROSS, Maze0.CROSS, Maze0.CROSS, # 1010 0xxx
    Maze0.CROSS, Maze0.CROSS, Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.DIAG,  Maze0.CROSS, Maze0.CROSS, # 1010 1xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, # 1011 0xxx
    Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, # 1011 1xxx
    Maze0.HORIZ, Maze0.BDIAG, Maze0.BDIAG, Maze0.BDIAG, Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  # 1100 0xxx
    Maze0.DIAG,  Maze0.CROSS, Maze0.CROSS, Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  # 1100 1xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.VERT,  Maze0.CROSS, Maze0.VERT,  Maze0.CROSS, # 1101 0xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.VERT,  Maze0.DIAG,  Maze0.HORIZ, Maze0.DIAG,  # 1101 1xxx
    Maze0.HORIZ, Maze0.BDIAG, Maze0.BDIAG, Maze0.BDIAG, Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  # 1110 0xxx
    Maze0.DIAG,  Maze0.CROSS, Maze0.CROSS, Maze0.CROSS, Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  Maze0.VERT,  # 1110 1xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.VERT,  Maze0.CROSS, Maze0.VERT,  Maze0.BDIAG, # 1111 0xxx
    Maze0.DIAG,  Maze0.HORIZ, Maze0.CROSS, Maze0.HORIZ, Maze0.VERT,  Maze0.DIAG,  Maze0.VERT,  Maze0.BLOCK, # 1111 1xxx
]

def block_to_struc(self: MazeChunk, pos: Vec2):
    left = pos + Direction.LEFT.value
    right = pos + Direction.RIGHT.value
    up = pos + Direction.UP.value
    down = pos + Direction.DOWN.value

    ul = up + Direction.LEFT.value
    ur = up + Direction.RIGHT.value
    dl = down + Direction.LEFT.value
    dr = down + Direction.RIGHT.value

    index = 0
    if not self.not_in_chunk(left):
        index |= int(self.atv(left ) != Maze0.EMPTY.value) << 0
    if not self.not_in_chunk(ul):
        index |= int(self.atv(ul   ) != Maze0.EMPTY.value) << 1
    if not self.not_in_chunk(up):
        index |= int(self.atv(up   ) != Maze0.EMPTY.value) << 2
    if not self.not_in_chunk(ur):
        index |= int(self.atv(ur   ) != Maze0.EMPTY.value) << 3
    if not self.not_in_chunk(right):
        index |= int(self.atv(right) != Maze0.EMPTY.value) << 4
    if not self.not_in_chunk(dr):
        index |= int(self.atv(dr   ) != Maze0.EMPTY.value) << 5
    if not self.not_in_chunk(down):
        index |= int(self.atv(down ) != Maze0.EMPTY.value) << 6
    if not self.not_in_chunk(dl):
        index |= int(self.atv(dl   ) != Maze0.EMPTY.value) << 7

    self.putv(pos, maze_0_block_to_struc[index].value)

def block_to_struc_glob(self: MazeChunk, pos: Vec2, get_global_struc: Callable[[Vec2], Structure | None]):
    if self.atv(pos) == Maze0.EMPTY.value: return
    
    pos = self.to_global_position(pos)

    left = pos + Direction.LEFT.value
    right = pos + Direction.RIGHT.value
    up = pos + Direction.UP.value
    down = pos + Direction.DOWN.value

    ul = up + Direction.LEFT.value
    ur = up + Direction.RIGHT.value
    dl = down + Direction.LEFT.value
    dr = down + Direction.RIGHT.value

    index = 0
    index |= int(get_global_struc(left ) != Maze0.EMPTY.value) << 0
    index |= int(get_global_struc(ul   ) != Maze0.EMPTY.value) << 1
    index |= int(get_global_struc(up   ) != Maze0.EMPTY.value) << 2
    index |= int(get_global_struc(ur   ) != Maze0.EMPTY.value) << 3
    index |= int(get_global_struc(right) != Maze0.EMPTY.value) << 4
    index |= int(get_global_struc(dr   ) != Maze0.EMPTY.value) << 5
    index |= int(get_global_struc(down ) != Maze0.EMPTY.value) << 6
    index |= int(get_global_struc(dl   ) != Maze0.EMPTY.value) << 7

    self.putv(pos, maze_0_block_to_struc[index].value)

def struc_list(strucs: type) -> list:
    return [s.value for s in strucs]

def append_data_dict(data: dict, end: Vec2, dir: Vec2, width: int, length: int, min_length: int):
    data[end.tup()] = {
        "dir": dir.copy(),
        "width": width,
        "length": length,
        "min_length": min_length
    }

def generate_intersection(self: MazeChunk, start: Vec2, data: dict):
    direction_decider = random.randint(0, 15)
    directions: list[Vec2] = []
    positions: list[Vec2] = []
    widths: list[Vec2] = []
    min_lengths: list[int] = []
    if direction_decider & 1:
        directions.append(Direction.LEFT.value)
        min_lengths.append(random.randint(4, 10))
        positions.append(start.copy())
        widths.append(random.randint(1, 4))
    if direction_decider & 2:
        directions.append(Direction.RIGHT.value)
        min_lengths.append(random.randint(4, 10))
        positions.append(start.copy())
        widths.append(random.randint(1, 4))
    if direction_decider & 4:
        directions.append(Direction.UP.value)
        min_lengths.append(random.randint(4, 10))
        positions.append(start.copy())
        widths.append(random.randint(1, 4))
    if direction_decider & 8:
        directions.append(Direction.DOWN.value)
        min_lengths.append(random.randint(4, 10))
        positions.append(start.copy())
        widths.append(random.randint(1, 4))
    not_completed: list[bool] = [True] * len(directions)

    edge_hits: int = 0
    ends: list[Vec2] = []

    length = 0

    while any(not_completed):
        for i, direction in enumerate(directions):
            if not not_completed[i]:
                continue

            min_length = min_lengths[i]
            width = widths[i]

            if length < min_length or random.random() < 0.95:
                left_wall = positions[i].copy() + direction.copy().rot_left() * (width // 2)
                opp_dir = direction.copy().rot_right()
                for _ in range(width):
                    self.putv(left_wall, Maze0.EMPTY.value)
                    left_wall += opp_dir
                positions[i] += direction
                if self.not_in_chunk(positions[i]):
                    not_completed[i] = False
                    append_data_dict(data, positions[i], direction, width, length, min_length)
                    edge_hits += 1
                
                length += 1
            else:
                not_completed[i] = False
                ends.append(positions[i])
    return ends, edge_hits

def continue_path(self: MazeChunk, start: Vec2, direction: Vec2, width: int, length: int, min_length: int) -> Vec2 | None:
    curr_pos = start.copy()
    while length < min_length or random.random() < 0.95:
        left_wall = curr_pos.copy() + direction.copy().rot_left() * (width // 2)
        opp_dir = direction.copy().rot_right()
        for _ in range(width):
            self.putv(left_wall, Maze0.EMPTY.value)
            left_wall += opp_dir
        curr_pos += direction
        if self.not_in_chunk(curr_pos):
            return None
        
        length += 1
    return curr_pos

def maze_0_generate(self: MazeChunk, data: dict) -> dict:
    self.area = [Maze0.BLOCK.value] * (CHUNK_SIZE ** 2)

    starts: list[Vec2] = []
    directions: list[Vec2] = []
    widths: list[int] = []
    lengths: list[int] = []
    min_lengths: list[int] = []

    edge_hits: int = 0

    for k, v in data.items():
        if type(k) is not tuple: continue

        pos = self.to_local_position(Vec2.from_tup(k))
        if pos is None: continue

        starts.append(pos)
        directions.append(v["dir"])
        widths.append(v["width"])
        lengths.append(v["length"])
        min_lengths.append(v["min_length"])

    if starts == []:
        starts.append(Vec2(16, 16)) # maybe random if we can figure out moving the player to a safe spot
    else:
        to_remove: list[Vec2] = []
        to_add: list[Vec2] = []
        for i, start in enumerate(starts):
            to_remove.append(start)
            maybe_end = continue_path(self, start, directions[i], widths[i], lengths[i], min_lengths[i])
            if maybe_end is None:
                edge_hits += 1
            else:
                to_add.append(maybe_end)
        for v in to_remove:
            starts.remove(v)
        for v in to_add:
            starts.append(v)

    while edge_hits < 8:
        if len(starts) == 0:
            starts.append(Vec2.random(0, CHUNK_SIZE - 1))
        to_remove: list[Vec2] = []
        to_add: list[Vec2] = []
        for start in starts:
            to_remove.append(start)
            ends, eh_temp = generate_intersection(self, start, data)
            edge_hits += eh_temp
            for e in ends: to_add.append(e)
        for v in to_remove:
            starts.remove(v)
        for v in to_add:
            starts.append(v)
    
    for y in range(CHUNK_SIZE):
        for x in range(CHUNK_SIZE):
            if self.at(x, y) != Maze0.BLOCK.value: continue

            block_to_struc(self, Vec2(x, y))

    self.stage = 1

    return data

def maze_0_fix_edges(self: MazeChunk, get_global_struc: Callable):
    area = self.area.copy()

    for y in range(CHUNK_SIZE):
        for x in range(CHUNK_SIZE):
            block_to_struc_glob(self, Vec2(x, y), get_global_struc)
    # for x in range(CHUNK_SIZE):
    #     block_to_struc_glob(self, Vec2(x, 0), get_global_struc)
    # for x in range(CHUNK_SIZE):
    #     block_to_struc_glob(self, Vec2(x, 31), get_global_struc)
    # for y in range(1, CHUNK_SIZE - 2):
    #     block_to_struc_glob(self, Vec2(0, y), get_global_struc)
    # for y in range(1, CHUNK_SIZE - 2):
    #     block_to_struc_glob(self, Vec2(31, y), get_global_struc)

    self.stage = 2
    
    if area != self.area: self.update = True