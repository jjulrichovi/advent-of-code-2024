from pathlib import Path
import networkx as nx
from aoclib.io import read_lines

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def part1(lines: list[str]) -> int:
    g = nx.Graph()
    for l in lines:
        g.add_edge(*l.strip().split("-"))
    ts = [tuple(sorted(t)) for t in nx.enumerate_all_cliques(g) if len(t) == 3]
    return sum(any(n.startswith("t") for n in t) for t in ts)


def part2(lines: list[str]) -> str:
    g = nx.Graph()
    for l in lines:
        g.add_edge(*l.strip().split("-"))
    t = max(nx.find_cliques(g), key=lambda c: len(c))
    return ",".join(sorted(t))

if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
