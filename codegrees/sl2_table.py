"""Codegrees of G = SL(2, q), q = 2^f, f >= 2, from the classical degree list.

Irr(G): degrees 1 (once), q (once), q+1 ((q-2)/2 times), q-1 (q/2 times).
G is simple, so every non-trivial character is faithful and
cod(chi) = |G| / chi(1); cod(1_G) = 1.
For each f we list the distinct codegrees, the primes dividing |G|, and for
each prime the number of distinct codegrees it divides.
"""
import sys
from math import gcd

def factor(n):
    fs, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            fs.add(d); n //= d
        d += 1 if d == 2 else 2
    if n > 1: fs.add(n)
    return sorted(fs)

def row(f):
    q = 2 ** f
    order = q * (q - 1) * (q + 1)
    degs = [1, q, q + 1, q - 1]
    mult = [1, 1, (q - 2) // 2, q // 2]
    assert sum(m * d * d for m, d in zip(mult, degs)) == order
    cods = sorted({1} | {order // d for d in degs[1:]})
    primes = sorted(set([2]) | set(factor(q - 1)) | set(factor(q + 1)))
    worst = max(sum(1 for c in cods if c % p == 0) for p in primes)
    return q, cods, primes, worst

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for f in range(lo, hi + 1):
        q, cods, primes, worst = row(f)
        print(f"f={f:2d} |cod|={len(cods)} max #codegrees divisible by one prime={worst} "
              f"#primes dividing |G|={len(primes)}")
        assert len(cods) == 4 and worst == 2
