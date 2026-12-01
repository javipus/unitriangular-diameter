"""Checks for PROOF_01i.md (Cayley graph of A_n, generators (0 1 i), no inverses).

  python3 check_01i.py bfs 3 9     for every element of A_n: BFS distance ==
                                   formula of Theorem 1; diameter == closed form
  python3 check_01i.py types 3 80  maximum of the formula over all types
                                   (path lengths, cycle lengths) == closed form

An arrangement is a tuple p (p[j] = item at place j).  The move at position
i (2 <= i < n) sends p to q with q[0] = p[i], q[1] = p[0], q[i] = p[1].
"""
import sys

def closed_form(n):
    if n % 2: return (3 * n - 5) // 2
    return (3 * n - 4) // 2 if n % 4 == 0 else (3 * n - 6) // 2

def balanced(la, lb, weights):
    """Is there a set S of cycles with la + sum_S w - lb - sum_{not S} w in {0, 1}?"""
    sums = {la - lb}
    for w in weights:
        sums = {s + w for s in sums} | {s - w for s in sums}
    return 0 in sums or 1 in sums

def formula(p):
    """Theorem 1: m + c + eps."""
    n = len(p)
    def path_len(item):                 # hand holds `item`
        l = 0
        while item >= 2:                # item >= 2 has a home position
            l += 1; item = p[item]
        return l
    la, lb = path_len(p[1]), path_len(p[0])
    on_path = set()
    for item in (p[1], p[0]):
        while item >= 2: on_path.add(item); item = p[item]
    seen, cycles = set(), []
    for s in range(2, n):
        if s in seen or s in on_path or p[s] == s: continue
        L, x = 0, s
        while x not in seen: seen.add(x); L += 1; x = p[x]
        cycles.append(L)
    m = la + lb + sum(cycles)
    assert m == sum(1 for i in range(2, n) if p[i] != i)
    eps = 0 if balanced(la, lb, [L + 1 for L in cycles]) else 1
    return m + len(cycles) + eps

def bfs_all(n):
    start = tuple(range(n)); dist = {start: 0}; fr = [start]; d = 0
    while fr:
        d += 1; nx = []
        for p in fr:
            for i in range(2, n):
                # predecessor of p under the move at i (we search backwards
                # from the identity, so dist[q] = number of moves to sort q)
                q = list(p); q[i] = p[0]; q[0] = p[1]; q[1] = p[i]; q = tuple(q)
                if q not in dist: dist[q] = d; nx.append(q)
        fr = nx
    return dist

def partitions(total, smallest):
    """Multisets of parts >= smallest with sum <= total (as tuples)."""
    yield ()
    for first in range(smallest, total + 1):
        for rest in partitions(total - first, first):
            yield (first,) + rest

def max_over_types(n):
    best = 0
    for cyc in partitions(n - 2, 2):
        free = n - 2 - sum(cyc)
        w = [L + 1 for L in cyc]
        base = sum(cyc) + len(cyc)
        # only the extreme path totals can matter for the maximum, but we
        # enumerate all (la, lb) anyway
        for la in range(free + 1):
            for lb in range(free - la + 1):
                v = base + la + lb + (0 if balanced(la, lb, w) else 1)
                if v > best: best = v
    return best

if __name__ == "__main__":
    mode, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for n in range(lo, hi + 1):
        if mode == "bfs":
            dist = bfs_all(n)
            fact = 1
            for k in range(3, n + 1): fact *= k
            assert len(dist) == fact, "not A_n"
            bad = sum(1 for p, d in dist.items() if formula(p) != d)
            diam = max(dist.values())
            print(f"n={n} |A_n|={len(dist)} diameter={diam} closed form={closed_form(n)} "
                  f"elements where formula != BFS: {bad}", flush=True)
            assert bad == 0 and diam == closed_form(n)
        else:
            v = max_over_types(n)
            print(f"n={n} max of formula over types={v} closed form={closed_form(n)}", flush=True)
            assert v == closed_form(n)
