from pathlib import Path
import queue

from aoclib.io import read_lines

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]

MOVES = {"^": (0, -1), ">": (1, 0), "v": (0, 1), "<": (-1, 0)}


def parse(lines):
    i_empty = lines.index("")
    grid = [list(line) for line in lines[:i_empty]]
    moves = "".join(lines[i_empty + 1:]).strip()
    return grid, moves


def part1(lines: list[str]) -> int:
    storage, moves = parse(lines)
    x, y = next((x, y) for y, row in enumerate(storage) for x, c in enumerate(row) if c == "@")
    for m in moves:
        dx, dy = MOVES[m]
        nx, ny = x + dx, y + dy
        if storage[ny][nx] == "#":
            continue
        elif storage[ny][nx] == "O":
            ex, ey = nx, ny
            while storage[ey][ex] == "O": 
                ex, ey = ex + dx, ey + dy
            if storage[ey][ex] != ".":
                continue
            storage[ey][ex] = "O" # just update theempty space behind the boxes, the first box in the row will be overwritten by the robot
        storage[ny][nx] = "@"
        storage[y][x] = "."
        x, y = nx, ny
    return sum(100 * y + x for y, row in enumerate(storage) for x, c in enumerate(row) if c == "O")


def part2(lines: list[str]) -> int:
    storage, moves = parse(lines)
    storage = [list("".join({"#": "##", "O": "[]", ".": "..", "@": "@."}[c] for c in row)) for row in storage]
    x, y = next((x, y) for y, row in enumerate(storage) for x, c in enumerate(row) if c == "@")
    for m in moves:
        dx, dy = MOVES[m]
        to_be_moved = [(x, y)]
        visited = {(x, y)}
        blocked = False
        for mx, my in to_be_moved:
            tx, ty = mx + dx, my + dy
            c = storage[ty][tx]
            if c == "#":
                blocked = True
                break
            if c in "[]" and (tx, ty) not in visited:
                px = tx + 1 if c == "[" else tx - 1  # other half of box
                for bx in (tx, px):
                    visited.add((bx, ty))
                    to_be_moved.append((bx, ty))
        if blocked:
            continue
        for mx, my in reversed(to_be_moved):
            storage[my + dy][mx + dx] = storage[my][mx]
            storage[my][mx] = "."
        x, y = x + dx, y + dy
    return sum(100 * y + x for y, row in enumerate(storage) for x, c in enumerate(row) if c == "[")


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
