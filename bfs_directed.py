"""Exact directed diameters of U(n, Z/mZ) by breadth-first search.

Usage: python3 bfs_directed.py MODE N M_FROM M_TO [--far]
  MODE = fund : generators I + E_{i,i+1}            (monoid generators)
  MODE = pos  : generators I + E_{ij}, i < j
Prints the largest distance from the identity (= directed diameter, the graph
is vertex-transitive) and, with --far, the elements at that distance, written
as the list of entries (r,c) -> value in row order (0-based).
Standard library only.
"""
import sys


def run(mode, n, m, far=False, target=None):
    """target: dict {(r, c): value} (0-based); then also returns its distance."""
    pos = [(r, c) for r in range(n) for c in range(r + 1, n)]
    idx = {p: t for t, p in enumerate(pos)}
    w = [m ** t for t in range(len(pos))]
    size = m ** len(pos)
    gens = [(i, i + 1) for i in range(n - 1)] if mode == "fund" else pos
    # right multiplication by I + E_{ij}: column j += column i
    moves = [(w[idx[(i, j)]], [(w[idx[(r, j)]], w[idx[(r, i)]]) for r in range(i)]) for i, j in gens]
    tcode = None if target is None else sum((v % m) * w[idx[p]] for p, v in target.items())
    tdist = 0 if tcode == 0 else None
    seen = bytearray(size)
    seen[0] = 1
    frontier, depth, reached = [0], 0, 1
    while reached < size:
        nxt = []
        for s in frontier:
            for wd, pairs in moves:
                d = (s // wd) % m
                t = s + (wd if d < m - 1 else -d * wd)
                for wt, ws in pairs:
                    src = (s // ws) % m
                    if src:
                        d = (s // wt) % m
                        t += ((d + src) % m - d) * wt
                if not seen[t]:
                    seen[t] = 1
                    nxt.append(t)
        assert nxt
        frontier = nxt
        reached += len(nxt)
        depth += 1
        if tcode is not None and tdist is None and seen[tcode]:
            tdist = depth
    if target is not None:
        return depth, tdist
    out = None
    if far:
        out = [[(s // w[t]) % m for t in range(len(pos))] for s in frontier]
    return depth, len(frontier), out


if __name__ == "__main__":
    mode, n, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    far = "--far" in sys.argv
    for m in range(lo, hi + 1):
        d, k, out = run(mode, n, m, far)
        print(f"mode={mode} n={n} m={m} diameter={d} (n-1)*m={(n-1)*m} diff={d-(n-1)*m} farthest={k}", flush=True)
        if far:
            for e in out[:12]:
                print("   ", e)
