from functools import cache
from pathlib import Path

from aoclib.io import read_lines

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def build_dict(lines):
    pat_dict = {}
    for p in lines[0].split(","):
        p = p.strip()
        pat_dict.setdefault(p[0], []).append(p)
    for p in pat_dict.values():
        p.sort(key=len, reverse=True)
    return pat_dict

def part1(lines: list[str]) -> int:
    
    pat_dict = build_dict(lines)

    @cache
    def composable(s):
        if not s:
            return True
        for p in pat_dict.get(s[0], []):
            if s.startswith(p) and composable(s[len(p):]):
                return True
        return False

    return sum(composable(s) for s in lines[2:] if s)

def part2(lines: list[str]):
    
    pat_dict = build_dict(lines)

    @cache
    def count_options(s):
        if not s:
            return 1
        opts = 0
        for p in pat_dict.get(s[0], []):
            if s.startswith(p):
                opts += count_options(s[len(p):])
        return opts

    return sum(count_options(s) for s in lines[2:] if s)

if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))