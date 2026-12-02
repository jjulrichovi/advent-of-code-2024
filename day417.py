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


def parse(lines):
    nums = ints("\n".join(lines))
    return nums[0], nums[1], nums[2], nums[3:]    # A, B, C, instructions


def combo(s, op): return op if op < 4 else (s["A"], s["B"], s["C"])[op - 4]
def adv(s, op): s["A"] = s["A"] >> combo(s, op)
def bxl(s, op): s["B"] ^= op
def bst(s, op): s["B"] = combo(s, op) % 8
def jnz(s, op): s["IP"] = op if s["A"] != 0 else s["IP"]
def bxc(s, op): s["B"] ^= s["C"]
def out(s, op): s["out"].append(combo(s, op) % 8)
def bdv(s, op): s["B"] = s["A"] >> combo(s, op)
def cdv(s, op): s["C"] = s["A"] >> combo(s, op)

INSTRUCTIONS = {0: adv, 1: bxl, 2: bst, 3: jnz, 4: bxc, 5: out, 6: bdv, 7: cdv}


def run(A, B, C, prog):
    s = {"A": A, "B": B, "C": C, "IP": 0, "out": []}
    while s["IP"] < len(prog) - 1:
        instr, op = prog[s["IP"]], prog[s["IP"] + 1]
        s["IP"] += 2
        INSTRUCTIONS[instr](s, op)
    return s


def part1(lines: list[str]) -> str:
    A, B, C, prog = parse(lines)
    s = run(A, B, C, prog)
    return ",".join(map(str, s['out']))


def part2(lines: list[str]) -> int:
    old_A, B, C, prog = parse(lines)

    # !!! DEPENDS ON THE INPUT PROGRAM !!!
    # Assumption for this find_a: output depends on tripples of low bits of A
    def find_A(a: int, i: int):
        if i == len(prog):
            return a if run(a, B, C, prog)["out"] == prog else None
        for low_bits in range(8):
            next_A = (a << 3) | low_bits
            o = run(next_A, B, C, prog)["out"]
            #print(f"i={i}, low_bits={low_bits}, next_a={next_a}, o={o}")
            if o[-(i + 1):] == prog[-(i + 1):]:
                r = find_A(next_A, i + 1)
                if r is not None:
                    return r
        return None
    
    return find_A(0, 0)


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
