import re
from pathlib import Path

from aoclib.io import read_lines
from aoclib.parsing import ints

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def parse(lines: list[str]) -> list[tuple[int, ...]]:
    machines = []
    nums = ints(''.join(lines))
    for i in range(0, len(nums), 6):
        m = nums[i:i + 6]
        print(f"Machine {i // 6}: {m} (ax, ay, bx, by, px, py)")
        machines.append(tuple(m))  
    return machines

def solve(ax, ay, bx, by, px, py, limit=None):
    # a*ax + b*bx = px
    # a*ay + b*by = py
    det = ax*by - ay*bx
    if det == 0:
        return 0  # parallel buttons: not handled (assumed absent in input)
    a_num, b_num = px*by - py*bx, ax*py - ay*px
    if a_num%det or b_num%det:
        return 0
    a, b = a_num//det, b_num//det
    if a < 0 or b < 0 or (limit is not None and (a > limit or b > limit)):
        return 0
    return 3*a + b


def part1(lines: list[str]) -> int:
    return sum(solve(*m, limit=100) for m in parse(lines))


def parse2(lines: list[str]) -> list[tuple[int, ...]]:
    machines = []
    nums = ints(''.join(lines))
    for i in range(0, len(nums), 6):
        m = nums[i:i + 6]
        m = m[:4] + [10000000000000 + m[4], 10000000000000 + m[5]]
        print(f"Machine {i // 6}: {m} (ax, ay, bx, by, px, py)")
        machines.append(tuple(m))
    return machines


def part2(lines: list[str]) -> int:
    return sum(solve(*m) for m in parse2(lines))


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
