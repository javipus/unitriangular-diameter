"""Independent construction of Irr(SL(2, q)), q = 2^f, for small f.

Nothing about the character table is assumed.  We build the group as 2x2
matrices over GF(q), compute its conjugacy classes by brute force, and build
class functions:

  1                      trivial
  St  = pi - 1           pi = permutation character on the projective line
  R_a = Ind_B^G(alpha^a) B = upper triangular subgroup, alpha^a a character of
                         the diagonal torus, a = 1 .. (q-2)/2
  X_j = Ind_U^G(psi) - Ind_T'^G(theta^j)
                         U = upper unitriangular, psi a non-trivial character,
                         T' cyclic of order q+1, j = 1 .. q/2

We then check <chi, chi'> = delta for all pairs and that the number of
characters equals the number of classes; so the list is Irr(G).  (A class
function that is a Z-combination of characters, has norm 1 and positive value
at 1 is an irreducible character.)  Finally we compute kernels and codegrees
directly from the definitions.

Floating-point complex arithmetic; all tests use tolerance 1e-6.
Usage: python3 sl2_chars.py f [f ...]
"""
import sys, cmath
from itertools import product

IRRED = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101}

def field(f):
    mod, q = IRRED[f], 1 << f
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if a & q: a ^= mod
            b >>= 1
        return r
    table = [[mul(a, b) for b in range(q)] for a in range(q)]
    inv = [0] * q
    for a in range(1, q):
        inv[a] = table[a].index(1)
    return q, table, inv

def run(f):
    q, M, inv = field(f)
    def mm(g, h):
        a, b, c, d = g; e, f_, g_, h_ = h
        return (M[a][e] ^ M[b][g_], M[a][f_] ^ M[b][h_],
                M[c][e] ^ M[d][g_], M[c][f_] ^ M[d][h_])
    def minv(g):
        a, b, c, d = g
        return (d, b, c, a)            # det 1, characteristic 2
    G = [g for g in product(range(q), repeat=4)
         if M[g[0]][g[3]] ^ M[g[1]][g[2]] == 1]
    order = len(G)
    assert order == q * (q - 1) * (q + 1)
    ident = (1, 0, 0, 1)
    # conjugacy classes by brute force
    cls, reps, sizes = {}, [], []
    for g in G:
        if g in cls: continue
        idx = len(reps); reps.append(g); n = 0
        for x in G:
            y = mm(mm(x, g), minv(x))
            if y not in cls:
                cls[y] = idx; n += 1
        sizes.append(n)
    ncl = len(reps)
    assert sum(sizes) == order

    def induce(H):                      # H: dict element -> value
        out = []
        for g in reps:
            s = 0
            for x in G:
                y = mm(mm(x, g), minv(x))
                v = H.get(y)
                if v is not None: s += v
            out.append(s / len(H))
        return out
    def ip(u, v):
        return sum(sz * a * b.conjugate() for sz, a, b in zip(sizes, u, v)) / order

    # multiplicative generator of GF(q)^*
    def mord(a):
        n, x = 1, a
        while x != 1: x = M[x][a]; n += 1
        return n
    w = next(a for a in range(2, q) if mord(a) == q - 1) if q > 2 else 1
    log, x = {}, 1
    for i in range(q - 1):
        log[x] = i; x = M[x][w]

    chars = [[1.0 + 0j] * ncl]
    # Steinberg from the permutation character on the projective line
    points = [(1, t) for t in range(q)] + [(0, 1)]
    def fixes(g, p):
        a, b, c, d = g; x, y = p
        X, Y = M[a][x] ^ M[b][y], M[c][x] ^ M[d][y]
        return M[X][y] == M[Y][x]       # proportional
    chars.append([sum(fixes(g, p) for p in points) - 1 + 0j for g in reps])
    # principal series
    for a in range(1, (q - 2) // 2 + 1):
        H = {}
        for t in range(1, q):
            val = cmath.exp(2j * cmath.pi * a * log[t] / (q - 1))
            for b in range(q):
                H[(t, b, 0, inv[t])] = val
        chars.append(induce(H))
    # cuspidal characters
    U = {(1, b, 0, 1): (-1.0) ** (b & 1) + 0j for b in range(q)}
    indU = induce(U)
    def gorder(g):
        n, x = 1, g
        while x != ident: x = mm(x, g); n += 1
        return n
    t0 = next(g for g in G if gorder(g) == q + 1)
    for j in range(1, q // 2 + 1):
        H, x = {}, ident
        for i in range(q + 1):
            H[x] = cmath.exp(2j * cmath.pi * i * j / (q + 1)); x = mm(x, t0)
        indT = induce(H)
        chars.append([u - v for u, v in zip(indU, indT)])

    assert len(chars) == ncl, (len(chars), ncl)
    for i, u in enumerate(chars):
        for j, v in enumerate(chars):
            assert abs(ip(u, v) - (1 if i == j else 0)) < 1e-6, (i, j, ip(u, v))
    i0 = cls[ident]
    degs = [round(c[i0].real) for c in chars]
    assert all(abs(c[i0] - d) < 1e-6 and d > 0 for c, d in zip(chars, degs))
    assert sum(d * d for d in degs) == order
    cods = set()
    for c, d in zip(chars, degs):
        ker = sum(sz for sz, v in zip(sizes, c) if abs(v - d) < 1e-6)
        assert (order // ker) % d == 0
        cods.add(order // ker // d)
    cods = sorted(cods)
    assert cods == sorted({1, q * q - 1, q * (q - 1), q * (q + 1)})
    primes = [p for p in range(2, order + 1)
              if order % p == 0 and all(p % r for r in range(2, int(p ** .5) + 1))]
    per = {p: sum(1 for c in cods if c % p == 0) for p in primes}
    assert max(per.values()) == 2
    print(f"q={q}: |G|={order}, classes={ncl}, degrees={sorted(set(degs))}, "
          f"cod(G)={cods}, codegrees per prime={per}")

if __name__ == "__main__":
    for f in map(int, sys.argv[1:]):
        run(f)
