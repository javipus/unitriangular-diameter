"""Exact diameters of Cay(U(n, Z/mZ), {x_i^{+-1}}) by breadth-first search.

Usage: python3 bfs.py N M_FROM M_TO      (prints one line per m)
Standard library only.  States are the entries above the diagonal, packed in
base m; x_i^{+-1} acts by  column i+1 += +-column i.
"""
import sys


def diameter(n, m):
    pos = [(r, c) for r in range(n) for c in range(r + 1, n)]
    idx = {p: t for t, p in enumerate(pos)}
    w = [m ** t for t in range(len(pos))]
    size = m ** len(pos)
    # for generator i: list of (weight of target entry (r,i+1), weight of source (r,i)) for r < i
    moves = []
    for i in range(n - 1):
        moves.append((w[idx[(i, i + 1)]], [(w[idx[(r, i + 1)]], w[idx[(r, i)]]) for r in range(i)]))
    seen = bytearray(size)
    seen[0] = 1
    frontier, depth, reached = [0], 0, 1
    while reached < size:
        nxt = []
        for s in frontier:
            for wd, pairs in moves:
                for sign in (1, -1):
                    t = s
                    # diagonal entry is 1: entry (i,i+1) += sign
                    d = (s // wd) % m
                    t += ((d + sign) % m - d) * wd
                    for wt, ws in pairs:
                        src = (s // ws) % m
                        if src:
                            d = (s // wt) % m
                            t += ((d + sign * src) % m - d) * wt
                    if not seen[t]:
                        seen[t] = 1
                        nxt.append(t)
        frontier = nxt
        reached += len(nxt)
        depth += 1
        assert nxt, "generators do not generate?"
    return depth


if __name__ == "__main__":
    n, lo, hi = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for m in range(lo, hi + 1):
        d = diameter(n, m)
        f = (n - 1) * (m // 2)
        print(f"n={n} m={m} diameter={d} (n-1)*floor(m/2)={f} {'EQUAL' if d == f else 'LARGER'}", flush=True)
