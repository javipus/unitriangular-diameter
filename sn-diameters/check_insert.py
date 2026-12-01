"""BFS check of Theorem 2 of PROOF_01i.md: diameter n - 1 for three
generating sets of S_n in which every generator moves one element.

  Pref.cyc+I : prefix cycles (0 1 ... i), 1 <= i < n, and their inverses
  Down.cyc   : all cycles (i i+1 ... j), i < j           (no inverses)
  Down.cyc+I : the same with inverses

Usage: python3 check_insert.py lo hi
"""
import sys
from snbfs import bfs, cyc, with_inverses

def families(n):
    pref = [cyc(n, list(range(i + 1))) for i in range(1, n)]
    down = [cyc(n, list(range(i, j + 1))) for i in range(n) for j in range(i + 1, n)]
    return {"Pref.cyc+I": with_inverses(pref), "Down.cyc": down,
            "Down.cyc+I": with_inverses(down)}

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for n in range(lo, hi + 1):
        for name, gens in families(n).items():
            layers, last = bfs(n, gens)
            fact = 1
            for k in range(2, n + 1): fact *= k
            assert sum(layers) == fact
            rev = tuple(range(n - 1, -1, -1))
            print(f"{name} n={n} diameter={len(layers)-1} reversal in last layer: {rev in last}", flush=True)
            assert len(layers) - 1 == n - 1 and rev in last
