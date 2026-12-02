from pathlib import Path
from collections import Counter

from aoclib.io import read_lines

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def mix(secret_no, no): return secret_no^no

def prune(secret_no): return secret_no%16777216

def next_sec_no(sec_no):
    sec_no = mix(sec_no, sec_no*64)
    sec_no = prune(sec_no)
    sec_no = mix(sec_no, sec_no//32)
    sec_no = prune(sec_no)
    sec_no = mix(sec_no, sec_no*2048)
    sec_no = prune(sec_no)
    return sec_no   

def part1(lines: list[str]) -> int:
    sum_sec_nos = 0
    for s in lines:
        sec_no = int(s)
        [sec_no := next_sec_no(sec_no) for _ in range(2000)]
        sum_sec_nos += sec_no
    return sum_sec_nos

def part2(lines: list[str]) -> int:
    seqs = Counter()
    for s in lines:
        sec_no = int(s)
        prices = [sec_no%10] + [(sec_no := next_sec_no(sec_no))%10 for _ in range(2000)]
        diffs = [prices[i] - prices[i - 1] for i in range(1, len(prices))]
        used_seqs = {}  
        for i in range(3, len(diffs)):
            seq = tuple(diffs[i-3:i+1])
            if seq not in used_seqs:
                used_seqs[seq] = prices[i + 1]  # price are shifted -> need adjust by +1
        seqs.update(used_seqs)                  # using Counter -> update does not overwrite, it accumulates   
    return max(seqs.values())

if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))