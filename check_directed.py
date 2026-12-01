"""Machine checks for DIRECTED.md (directed Cayley graphs of U(n, Z/mZ)).

1. Theorem D1 (n = 3): BFS diameters are 2m (fund) and 2m-2 (pos), m = 2..M3.
2. Theorems D2, D3 (lower bounds): the BFS distance of the witness elements is
   at least the proved bound, for small (n, m); and the BFS diameter for n = 4.
3. Theorem D4 (upper bound): positive_word(g) is a positive word for g of
   length <= (n-1)(m+N-1), on extreme and random g.
Usage: python3 check_directed.py [quick]
"""
import random, sys
from unitri import *
from bfs_directed import run


def fund_witness(n):
    """a = (1,0,1,0,...), second superdiagonal 0, third superdiagonal 1."""
    t = {(c, c + 1): (1 if c % 2 == 0 else 0) for c in range(n - 1)}
    t.update({(i, i + 3): 1 for i in range(n - 3)})
    return t


def pos_witness(n, m):
    """a = (m-1,0,...,0,m-1), second superdiagonal m-1."""
    t = {(c, c + 1): 0 for c in range(n - 1)}
    t[(0, 1)] = t[(n - 2, n - 1)] = m - 1
    t.update({(i, i + 2): m - 1 for i in range(n - 2)})
    return t


def check_n3(M):
    for m in range(2, M + 1):
        assert run("fund", 3, m)[0] == 2 * m, m
        assert run("pos", 3, m)[0] == 2 * m - 2, m
    print(f"D1 ok: n=3, m=2..{M}: fund diameter 2m, pos diameter 2m-2")


def check_lower(cases_fund, cases_pos):
    for n, m in cases_fund:
        diam, dist = run("fund", n, m, target=fund_witness(n))
        bound = (n - 1) * m + n // 2          # n//2 = ceil((n-1)/2)
        assert dist >= bound, (n, m, dist, bound)
        print(f"D2 ok: fund n={n} m={m}: witness at distance {dist} >= {bound}; diameter {diam}")
    for n, m in cases_pos:
        assert m >= n - 2
        diam, dist = run("pos", n, m, target=pos_witness(n, m))
        bound = (n - 1) * m - 2
        assert dist >= bound, (n, m, dist, bound)
        print(f"D3 ok: pos  n={n} m={m}: witness at distance {dist} >= {bound}; diameter {diam}")


def check_upper(samples):
    rng = random.Random(7)
    for n in [3, 4, 5]:
        m = 2
        while max(gadget_usage(n, m)) > m:
            m += 1
        for mm in [m, 2 * m + 3, 5 * m + 1]:
            while max(gadget_usage(n, mm)) > mm:
                mm += 1
            use = gadget_usage(n, mm)
            bound = (n - 1) * (mm + max(use) - 1)
            worst = 0
            for kind in range(4):
                for _ in range(samples):
                    g = identity(n)
                    for r in range(n):
                        for c in range(r + 1, n):
                            g[r][c] = rng.randrange(mm)
                    for c in range(n - 1):
                        if kind == 0:
                            g[c][c + 1] = 0
                        elif kind == 1:
                            g[c][c + 1] = rng.choice([0, 1, use[c] - 1, use[c], mm - 1]) % mm
                        elif kind == 2:
                            g[c][c + 1] = (use[c] - 1) % mm
                    w = positive_word(g, mm)
                    assert all(s == 1 for _, s in w)
                    assert evaluate(w, n, mm) == g
                    assert len(w) <= bound, (n, mm, len(w), bound)
                    worst = max(worst, len(w))
            print(f"D4 ok: n={n} m={mm}: N={max(use)}, longest word {worst} <= (n-1)(m+N-1) = {bound}")


if __name__ == "__main__":
    quick = len(sys.argv) > 1
    check_n3(20 if quick else 40)
    check_lower([(4, m) for m in range(2, 7 if quick else 9)] + [(5, 2), (5, 3)] + ([] if quick else [(5, 4)]),
                [(4, m) for m in range(2, 7 if quick else 9)] + [(5, 3)] + ([] if quick else [(5, 4)]))
    assert run("pos", 5, 2)[0] == 6 and run("fund", 2, 5)[0] == 4 and run("pos", 2, 5)[0] == 4
    print("extra ok: pos n=5 m=2 diameter 6; n=2 m=5 diameters 4")
    check_upper(2 if quick else 4)
    print("ALL DIRECTED CHECKS PASSED")
