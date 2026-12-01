"""Machine check of the constructive proof (PROOF.md, Theorem 1).

1. Lemmas 2 and 3: for every block and gadget, A*B^{-1} is in gamma_k with a single entry 2^j
   on the k-th superdiagonal.
2. Lemma 4, exhaustively for small (n, m): the 2^(#slots) toggle choices reach
   the whole coset of [U,U]  (checked through solve_choice on every element).
3. Theorem 1: short_word(g) evaluates to g and has length <= (n-1)*floor(m/2),
   for extreme and random g, at the first m passing the hypothesis and beyond.
4. The explicit bound: the hypothesis holds for every m >= 100 * 4^n
   (checked on a grid; the proof is in PROOF.md).
"""
import itertools, random, sys
from unitri import *


def check_usage_formula():
    for n, m in [(3, 7), (4, 12), (5, 30), (6, 64), (7, 101), (8, 5)]:
        use = [0] * (n - 1)
        for i in range(n - 2):
            for v in (0, m - 1, block_size(m)[0] * block_size(m)[1]):
                assert sorted(block(i, v, m)) == sorted(block(i, 0, m))
            for c, _ in block(i, 0, m):
                use[c] += 1
        for slot in slots(n, m):
            for c, _ in gadget(*slot)[0]:
                use[c] += 1
        assert use == gadget_usage(n, m), (n, m)
    print("usage formula ok")


def check_blocks():
    for n, m in [(3, 2), (3, 3), (3, 7), (3, 20), (4, 12), (5, 30)]:
        p, q = block_size(m)
        assert p * q >= m - 1
        for i in range(n - 2):
            base = evaluate(block(i, 0, m), n, m)
            for v in range(p * q + 1):
                d = mul(evaluate(block(i, v, m), n, m), inverse(base, m), m)
                e = identity(n)
                e[i][i + 2] = v % m
                assert d == e, (n, m, i, v)
    print("blocks ok")


def check_gadgets():
    for n, m in [(4, 12), (5, 30), (6, 64), (7, 101)]:
        for k, i, j in slots(n, m):
            A, B = gadget(k, i, j)
            assert sorted(A) == sorted(B)
            d = mul(evaluate(A, n, m), inverse(evaluate(B, n, m), m), m)
            for r in range(n):
                for c in range(r + 1, n):
                    if c - r < k:
                        assert d[r][c] == 0, (n, m, k, i, j)
                    elif c - r == k:
                        assert d[r][c] == ((1 << j) % m if r == i else 0), (n, m, k, i, j)
    print("gadgets ok")


def check_coset_exhaustive():
    for n, m in [(3, 2), (3, 5), (3, 16), (4, 2), (4, 3), (4, 4), (4, 5), (5, 2), (5, 3)]:
        base = evaluate(gadget_word(n, m, {}), n, m)
        pos = [(r, c) for r in range(n) for c in range(r + 2, n)]
        count = 0
        for vals in itertools.product(range(m), repeat=len(pos)):
            t = [row[:] for row in base]
            for (r, c), v in zip(pos, vals):
                t[r][c] = v
            tog = solve_choice(t, n, m)
            assert evaluate(gadget_word(n, m, tog), n, m) == t
            count += 1
        assert count == m ** len(pos)
        print(f"coset exhaustive ok n={n} m={m} ({count} elements)")


def first_ok(n):
    m = 2
    while not threshold_ok(n, m):
        m += 1
    return m


def stable_from(n):
    """Smallest M such that the hypothesis holds for every m in [M, 100*4^n].
    (For m >= 100*4^n it holds by the Corollary.)"""
    M = 100 * 4 ** n
    while threshold_ok(n, M - 1):
        M -= 1
    return M


def random_element(n, m, rng, kind):
    h = m // 2
    g = identity(n)
    for r in range(n):
        for c in range(r + 1, n):
            g[r][c] = rng.randrange(m)
    for c in range(n - 1):
        if kind == "extreme":
            g[c][c + 1] = rng.choice([h, m - h])
        elif kind == "zero":
            g[c][c + 1] = 0
        elif kind == "small":
            g[c][c + 1] = rng.choice([0, 1, m - 1, 2, m - 2])
    return g


def check_theorem(samples):
    rng = random.Random(20261201)
    for n in [3, 4, 5]:
        m0, m1 = first_ok(n), stable_from(n)
        worst = 0
        for m in [m0, m1, m1 + 1, 2 * m1 + 1, 100 * 4 ** n, 100 * 4 ** n + 1][: 6 if n <= 3 else 3]:
            assert threshold_ok(n, m)
            bound = (n - 1) * (m // 2)
            for kind in ["extreme", "zero", "small", "uniform"]:
                for _ in range(samples):
                    g = random_element(n, m, rng, kind)
                    w = short_word(g, m)
                    assert evaluate(w, n, m) == g, (n, m, kind)
                    assert len(w) <= bound, (n, m, kind, len(w), bound)
                    worst = max(worst, len(w) / bound)
        print(f"theorem ok n={n}: hypothesis first holds at m={m0}, holds for all m >= {m1}; "
              f"max length/bound = {worst:.4f}")
    # n = 3, exhaustive over the whole group for some m
    for m in [16, 17, 20, 21, 24, 31, 32]:
        assert threshold_ok(3, m)
        for a in range(m):
            for b in range(m):
                for z in range(m):
                    g = [[1, a, z], [0, 1, b], [0, 0, 1]]
                    w = short_word(g, m)
                    assert evaluate(w, 3, m) == g and len(w) <= 2 * (m // 2)
        print(f"theorem ok n=3 m={m}: all {m**3} elements")


def check_explicit_bound():
    for n in range(3, 13):
        m0 = 100 * 4 ** n
        for m in list(range(m0, m0 + 50)) + [m0 * t + s for t in (2, 3, 7, 50, 1000) for s in (0, 1)] \
                + [(1 << e) + s for e in range(1, 80) for s in (-1, 0, 1) if (1 << e) + s >= m0]:
            assert threshold_ok(n, m), (n, m)
        print(f"explicit bound ok n={n}: hypothesis holds on the grid from m = 100*4^n = {m0}; "
              f"hypothesis holds for all m >= {stable_from(n) if n <= 6 else 'not searched'}")


if __name__ == "__main__":
    samples = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    check_usage_formula()
    check_blocks()
    check_gadgets()
    check_coset_exhaustive()
    check_theorem(samples)
    check_explicit_bound()
    print("ALL CHECKS PASSED")
