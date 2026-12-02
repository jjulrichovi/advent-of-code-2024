from collections import deque
from itertools import product
from pathlib import Path

from aoclib.grid import DIRS4
from aoclib.io import read_lines

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def part1and2(lines: list[str]) -> tuple[int, int]:

    track = [[(c, None, None) for c in line] for line in lines]
    start = next((x, y) for y, row in enumerate(track) for x, (c, _, _) in enumerate(row) if c == "S")
    end = next((x, y) for y, row in enumerate(track) for x, (c, _, _) in enumerate(row) if c == "E")

    # BFS the shortest distance
    sx, sy = start
    track[sy][sx] = ("S", 0, None)
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        if (x, y) == end:
            break
        dist = track[y][x][1]
        for dx, dy in DIRS4:
            nx, ny = x + dx, y + dy
            c, ndist, _ = track[ny][nx]
            if c != "#" and ndist is None:
                track[ny][nx] = (c, dist + 1, (x, y))
                queue.append((nx, ny))

    path_dict = {}
    pos = end
    while pos is not None:
        _, dist, prev = track[pos[1]][pos[0]]
        path_dict[pos] = dist
        pos = prev
    
    MIN_SAVED_CHEATING = 2 if len(track) < 20 else 100
    cheats = {}
    for ((x, y), dist) in path_dict.items():
        for dx, dy in product(range(-2, 3), repeat=2):
            cheat_length = abs(dx) + abs(dy)
            if cheat_length != 2:
                continue
            if (x + dx, y + dy) in path_dict and path_dict[(x + dx, y + dy)] - dist - cheat_length >= MIN_SAVED_CHEATING:
                cheats[(x, y, x + dx, y + dy)] = path_dict[(x + dx, y + dy)] - dist - cheat_length
    
    MIN_SAVED_CHEATING_P2 = 50 if len(track) < 20 else 100
    path = list(reversed(path_dict.items()))
    cheats2 = 0
    for i, ((x, y), dist) in enumerate(path):
        for j in range(i + 1, len(path)):
            (nx, ny), ndist = path[j]
            cheat_length = abs(nx - x) + abs(ny - y)
            if cheat_length <= 20 and ndist - dist - cheat_length >= MIN_SAVED_CHEATING_P2:
                cheats2 += 1
    return len(cheats), cheats2


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        p1, p2 = part1and2(data)
        print("Part 1:", p1)
        print("Part 2:", p2)