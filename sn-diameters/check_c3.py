"""Checks for PROOF_c3.md: consecutive 3-cycles without inverses.

Arrangement p = (p_0, ..., p_{n-1}).  Move at position i:
    (p_i, p_{i+1}, p_{i+2}) -> (p_{i+1}, p_{i+2}, p_i)     ("p_i jumps").

    python3 check_c3.py bfs LO HI     exact distances by BFS; checks
                                      Phi <= d <= F for every even
                                      permutation and diameter == n^2 // 4
    python3 check_c3.py rules LO HI   for every even permutation != id the
                                      move chosen by the proof (Lemma 3)
                                      lowers F by at least 1; max F, max Phi
    python3 check_c3.py random T N    T random even permutations of size
                                      <= N sorted by the rule, F checked at
                                      every step
Pure Python 3.
"""
import random
import sys
from collections import Counter
from itertools import permutations


def code(p):
    """e_i = number of j > i with p_j < p_i."""
    n = len(p)
    return [sum(1 for j in range(i + 1, n) if p[j] < p[i]) for i in range(n)]


def phi(p):
    return sum((x + 1) // 2 for x in code(p))


def gsum(p):
    """G: blockers of the consecutive pairs of odd positions."""
    n = len(p)
    e = code(p)
    odd = [i for i in range(n) if e[i] % 2]
    assert len(odd) % 2 == 0
    s = 0
    for a, b in zip(odd[0::2], odd[1::2]):
        if p[a] < p[b]:
            s += sum(1 for k in range(a + 1, b) if p[a] < p[k] < p[b])
    return s


def F(p):
    return phi(p) + gsum(p)


def move(p, i):
    return p[:i] + (p[i + 1], p[i + 2], p[i]) + p[i + 3:]


def rule(p):
    """The move of Lemma 3: returns (case label, position)."""
    n = len(p)
    e = code(p)
    r = max(i for i in range(n) if e[i])
    if e[r] % 2 == 0:
        return "A", r
    q = r                                   # position of y
    ip = max(i for i in range(q) if e[i] % 2)   # position of y'
    y, yp = p[q], p[ip]
    Z = list(range(ip + 1, q))
    k = len(Z)
    big = [i for i in Z if p[i] > y]
    if big:
        return "B", big[-1]
    if yp > y:
        return "C", ip
    if k == 0:
        return "D0", ip
    small = lambda i: p[i] < yp             # "non-blocker"
    if k == 1 and small(Z[0]):
        return "D1", ip
    if k >= 2 and small(Z[0]) != small(Z[1]):
        return "D2", ip
    if k >= 2 and small(Z[0]) and small(Z[1]):
        return "D3", ip
    for i in Z[:-2]:
        if p[i] > p[i + 1] and p[i] > p[i + 2]:
            return "D4", i
    s0 = p[q + 1]
    zk = Z[-1]
    if p[zk] > s0 and (small(zk) or s0 < yp):
        return "D5", zk
    if k >= 2 and p[zk - 1] > p[zk]:
        return "D6", zk - 1
    for i in Z[1:-1]:
        if small(i) and not small(i - 1) and not small(i + 1) \
                and p[i - 1] < p[i + 1]:
            return "D7", i - 1
    return "FAIL", None


def bfs(n):
    """Sorting distance of every even arrangement (backward search)."""
    start = tuple(range(n))
    d = {start: 0}
    frontier = [start]
    k = 0
    while frontier:
        k += 1
        nxt = []
        for p in frontier:
            for i in range(n - 2):
                q = p[:i] + (p[i + 2], p[i], p[i + 1]) + p[i + 3:]
                if q not in d:
                    d[q] = k
                    nxt.append(q)
        frontier = nxt
    return d


def fact(n):
    return 1 if n < 2 else n * fact(n - 1)


def main():
    mode = sys.argv[1]
    if mode == "bfs":
        for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            d = bfs(n)
            assert len(d) == fact(n) // 2
            diam = max(d.values())
            tight = 0
            for p, dp in d.items():
                lo, hi = phi(p), F(p)
                assert lo <= dp <= hi <= n * n // 4, (p, lo, dp, hi)
                tight += (dp == hi)
            assert diam == n * n // 4
            print(f"bfs n={n}: {len(d)} even permutations, "
                  f"Phi <= d <= F everywhere, d == F for {tight}, "
                  f"diameter {diam} == floor(n^2/4)", flush=True)
    elif mode == "rules":
        for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            C = Counter()
            maxF = maxPhi = 0
            for p in permutations(range(n)):
                e = code(p)
                if sum(e) % 2 or not any(e):
                    continue
                c, i = rule(p)
                assert c != "FAIL", p
                f = F(p)
                assert F(move(p, i)) <= f - 1, (p, c, i)
                C[c] += 1
                maxF = max(maxF, f)
                maxPhi = max(maxPhi, phi(p))
            assert maxF == maxPhi == n * n // 4
            print(f"rules n={n}: every move lowers F; max F = max Phi = "
                  f"{maxF} == floor(n^2/4); cases {dict(sorted(C.items()))}",
                  flush=True)
    elif mode == "random":
        T, N = int(sys.argv[2]), int(sys.argv[3])
        random.seed(12345)
        C = Counter()
        for _ in range(T):
            n = random.randint(3, N)
            p = list(range(n))
            random.shuffle(p)
            if sum(code(p)) % 2:
                p[0], p[1] = p[1], p[0]
            p = tuple(p)
            f = F(p)
            assert phi(p) <= f <= n * n // 4
            steps = 0
            while any(code(p)):
                c, i = rule(p)
                assert c != "FAIL", p
                p = move(p, i)
                g = F(p)
                assert g <= f - 1
                f = g
                C[c] += 1
                steps += 1
            assert f == 0
        print(f"random: {T} permutations of size <= {N} sorted, F decreased "
              f"at every step; cases {dict(sorted(C.items()))}")


if __name__ == "__main__":
    main()
