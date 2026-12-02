from pathlib import Path

from aoclib.io import read_lines
from aoclib.parsing import ints

# days/day411.py (2024 day 11) -> inputs/day411.small.txt (small) and inputs/day411.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def part1() -> int:
    stones = ints("125 17");
 
    for b in range(0, 25):
        new_stones = []
        for i, s in enumerate(stones):
            # If the stone is engraved with the number 0, it is replaced by a stone engraved with the number 1.
            if s == 0:
                stones[i] = 1
            elif len(str(s)) % 2 == 0:
                sstr = str(s)
                mid = len(sstr)//2
                left, right = int(sstr[:mid]), int(sstr[mid:])  # note: int() uses base 10, so leading zeros are dropped
                stones[i] = left
                new_stones += [right]
            else:
                stones[i] *= 2024
        stones += new_stones
        #print(f"blink {b + 1} stone: {stones}")
    return len(stones)


def part2() -> int:
    #stones_dict = {s: 1 for s in ints("125 17")}
    stones_dict = {s: 1 for s in ints("4189 413 82070 61 655813 7478611 0 8")}
     
    def ins_into_dict(d, s, s_cnt=1): d[s] = d[s] + s_cnt if s in d else s_cnt

    for b in range(0, 75):
        new_stones_dict = {}         
        for s in stones_dict:
            if s == 0:
                ins_into_dict(new_stones_dict, 1, stones_dict[s])
            elif len(str(s)) % 2 == 0:
                sstr = str(s)
                mid = len(sstr)//2
                left, right = int(sstr[:mid]), int(sstr[mid:])  # note: int() uses base 10, so leading zeros are dropped
                ins_into_dict(new_stones_dict, left, stones_dict[s])
                ins_into_dict(new_stones_dict, right, stones_dict[s])
            else:
                ins_into_dict(new_stones_dict, s * 2024, stones_dict[s])
        stones_dict = new_stones_dict
        #print(f"blink {b + 1} stone: {stones_dict}")
    return sum(stones_dict.values())


if __name__ == "__main__":
    print("Part 1:", part1())
    print("Part 2:", part2())
