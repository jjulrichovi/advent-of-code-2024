import heapq
from pathlib import Path

from aoclib.grid import DIRS4
from aoclib.io import read_lines
from aoclib.parsing import ints

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def search(sx, sy, ex, ey, ram):
    dim = len(ram)
    q, shortest = [(sx, sy, 0)], dim*dim + 1
    while q:
        x, y, dist = heapq.heappop(q)
        
        if ram[y][x][0] == "#" or dist >= ram[y][x][1] or dist + abs(ex - x) + abs(ey - y) >= shortest:
            continue
        ram[y][x][1] = dist
        
        if x == ex and y == ey:
            shortest = dist
            continue

        for dx, dy in DIRS4:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < dim and 0 <= ny < dim): 
                continue
            if ram[ny][nx][0] == "#" or ram[ny][nx][1] <= dist + 1:
                continue
            if dist + 1 + abs(ex - nx) + abs(ey - ny) <= shortest:
                heapq.heappush(q, (nx, ny, dist + 1))

    return shortest

def part1(lines: list[str]) -> int:
    coords = [tuple(ints(line)) for line in lines]
    dim, inp_cnt = (7, 12) if len(coords) < 100 else (71, 1024)

    ram = [[['.', dim*dim + 1] for _ in range(dim)] for _ in range(dim)]
    for x, y in coords[:inp_cnt]:
        ram[y][x][0] = "#"

    return search(0, 0, dim - 1, dim - 1, ram)


def part2(lines: list[str]):

    coords = [tuple(ints(line)) for line in lines]
    dim = 7 if len(coords) < 100 else 71

    inp_ok = 0                  # safe to assume
    inp_fail = len(coords) - 1  # almost safe to assume the last one fails 
    inp = (inp_ok + inp_fail) // 2

    while inp_ok != inp_fail - 1:
        print(f"inp_ok: {inp_ok}, inp_fail: {inp_fail}, inp: {inp}")

        ram = [[['.', dim*dim + 1] for _ in range(dim)] for _ in range(dim)]
        for x, y in coords[:inp + 1]:
            ram[y][x][0] = "#"

        if search(0, 0, dim - 1, dim - 1, ram) < dim*dim + 1:
            inp_ok = inp
        else:
            inp_fail = inp
        
        inp = (inp_ok + inp_fail) // 2

    return coords[inp_fail]


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
