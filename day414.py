from math import prod
from pathlib import Path

from aoclib.io import read_lines
from aoclib.parsing import ints

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def parse_robots(lines: list[str]) -> list[tuple[int, ...]]:
    # x,y, vx,vy
    return [tuple(ints(line)) for line in lines if line.strip()]


def robot_positions_at(robots, w, h, t):
    return [((x + vx * t) % w, (y + vy * t) % h) for x, y, vx, vy in robots]


def part1(lines: list[str]) -> int:
    w, h = 101, 103
    mx, my = w // 2, h // 2
    quadrants = [0, 0, 0, 0]
    for x, y in robot_positions_at(parse_robots(lines), w, h, 100):
        if x == mx or y == my:
            continue
        quadrants[(x > mx) + 2 * (y > my)] += 1
    return prod(quadrants)


def print_grid(positions, w, h):
    grid = [['.' for _ in range(w)] for _ in range(h)]
    for x, y in positions:
        grid[y][x] = '#'
    for row in grid:
        print(''.join(row)) 

def part2(lines: list[str]) -> int:
    robots = parse_robots(lines)
    w, h = 101, 103
    for t in range(w * h):
        pos = robot_positions_at(robots, w, h, t)
        if len(set(pos)) == len(pos):      # Heuristic: no two robots share the same place
            print_grid(pos, w, h)
            return t
    return 0


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
