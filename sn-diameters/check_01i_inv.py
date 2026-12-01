"""Check of Theorem 3 of PROOF_01i.md: generators (0 1 i) and their inverses.

For every element of A_n, BFS distance == m + c (non-fixed positions plus
cycles, in the sense of section 1.2), and the diameter is floor((3n-6)/2).

Usage: python3 check_01i_inv.py lo hi
"""
import sys

def m_plus_c(p):
    n = len(p)
    on_path = set()
    for item in (p[1], p[0]):
        while item >= 2: on_path.add(item); item = p[item]
    seen, c = set(), 0
    for s in range(2, n):
        if s in seen or s in on_path or p[s] == s: continue
        c += 1; x = s
        while x not in seen: seen.add(x); x = p[x]
    return sum(1 for i in range(2, n) if p[i] != i) + c

def bfs_all(n):
    start = tuple(range(n)); dist = {start: 0}; fr = [start]; d = 0
    while fr:
        d += 1; nx = []
        for p in fr:
            for i in range(2, n):
                for a, b in ((0, 1), (1, 0)):      # the 3-cycle and its inverse
                    q = list(p); q[a] = p[i]; q[b] = p[a]; q[i] = p[b]; q = tuple(q)
                    if q not in dist: dist[q] = d; nx.append(q)
        fr = nx
    return dist

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for n in range(lo, hi + 1):
        dist = bfs_all(n)
        fact = 1
        for k in range(3, n + 1): fact *= k
        assert len(dist) == fact
        bad = sum(1 for p, d in dist.items() if m_plus_c(p) != d)
        diam = max(dist.values())
        print(f"n={n} |A_n|={len(dist)} diameter={diam} floor((3n-6)/2)={(3*n-6)//2} "
              f"elements where m+c != BFS: {bad}", flush=True)
        assert bad == 0 and diam == (3 * n - 6) // 2
