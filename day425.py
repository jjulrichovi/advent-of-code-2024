from pathlib import Path

from aoclib.io import read_lines

# days/day425.py -> inputs/day425.small.txt (small) and inputs/day425.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]




def part1(lines: list[str]) -> int:
    locks, keys = [], []
    for i in range(0, len(lines), 8):
        block = lines[i:i+7]
        heights = [col.count("#") - 1 for col in zip(*block)]
        (locks if block[0][0] == "#" else keys).append(heights)
    return sum(
        max(a + b for a, b in zip(lock, key)) <= 5
        for lock in locks
        for key in keys
    )


def part2(lines: list[str]) -> int:
    return 0


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
