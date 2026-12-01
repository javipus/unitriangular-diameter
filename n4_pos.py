"""Computer part of N4_POS.md: diam(U(4, Z/mZ), P) = 3m - 2  (all positive roots).

Uses n4_fund.py.  Two checks:
  * main(m): every a whose residue sum S = a1+a2+a3 is in [3, m-2], [m+3, 2m-2]
    or >= 2m+3 has a full triple P = a (mod m) with sum(P) <= 3m - 2;
  * bands(m): for every a with S <= 2, S in [m-1, m+2] or S in [2m-1, 2m+2] and
    every (u, v, w), the explicit word described in N4_POS.md section 3 is
    built as a list of generators, multiplied out, and has length <= 3m - 2.
Standard library only.
"""
import itertools, sys
from n4_fund import S1_cost, lemma_S, K_shapes


def main_ranges(m):
    shapes = K_shapes(m)
    shapes += [(c, k, a) for a, k, c in shapes]
    memo = {}
    ts = list(itertools.product(range(3), repeat=3))
    n = 0
    for a in itertools.product(range(m), repeat=3):
        S = sum(a)
        if not (3 <= S <= m - 2 or m + 3 <= S <= 2 * m - 2 or S >= 2 * m + 3):
            continue
        n += 1
        Ps = [P for P in (tuple(a[c] + m * t[c] for c in range(3)) for t in ts) if sum(P) <= 3 * m - 2]
        if any(P[1] >= S1_cost(P[0], P[2], m) or P[1] >= S1_cost(P[2], P[0], m) for P in Ps):
            continue
        ok = False
        for P in Ps:
            if P not in memo:
                memo[P] = (lemma_S(*P, m) or lemma_S(P[2], P[1], P[0], m)
                           or any(all(P[c] >= Q[c] for c in range(3)) for Q in shapes))
            if memo[P]:
                ok = True
                break
        assert ok, (m, a)
    return n


# ---- explicit words for the bands.  Letters: 'x','y','z' = E12,E23,E34; 'p','q','r' = E13,E24,E14.
IDX = {'x': (0, 1), 'y': (1, 2), 'z': (2, 3), 'p': (0, 2), 'q': (1, 3), 'r': (0, 3)}


def evaluate(word, m):
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for ch in word:
        i, j = IDX[ch]
        for r in range(i + 1):
            M[r][j] = (M[r][j] + M[r][i]) % m
    return (M[0][1], M[1][2], M[2][3], M[0][2], M[1][3], M[0][3])


def chain_word(i_seq, l_seq, A, C):
    """word in x, y, z for the chain (i_t, l_t): A letters x, C letters z."""
    w, pi, pl = [], 0, C
    for i, l in zip(i_seq, l_seq):
        w += ['x'] * (i - pi) + ['z'] * (pl - l) + ['y']
        pi, pl = i, l
    return w + ['x'] * (A - pi) + ['z'] * pl


def spread(total, k, cap):
    """k integers in [0, cap], non-decreasing, with the given sum (0 <= total <= k*cap)."""
    assert 0 <= total <= k * cap
    out, rest = [], total
    for t in range(k):
        val = min(cap, rest)          # fill from the end
        out.append(val)
        rest -= val
    return sorted(out)


def mirror(word):
    """reverse and exchange x<->z, p<->q: the element (a1,a2,a3;u,v;w) becomes (a3,a2,a1;v,u;w)."""
    sw = {'x': 'z', 'z': 'x', 'p': 'q', 'q': 'p', 'y': 'y', 'r': 'r'}
    return [sw[c] for c in reversed(word)]


def band_word(a, u, v, w, m):
    """The word of N4_POS.md section 3 for the element (a; u, v; w).  None if a is not in a band."""
    a1, a2, a3 = a
    S = a1 + a2 + a3
    if S <= 2:
        # order "z, y, q, p, r, x": no pair (x,y), (y,z), (p,z), (x,q) at all
        naive = ['z'] * a3 + ['y'] * a2 + ['q'] * v + ['p'] * u + ['r'] * w + ['x'] * a1
        if a == (1, 1, 0) and u >= 1:                # x before y replaces one p
            return ['q'] * v + ['p'] * (u - 1) + ['r'] * w + ['x', 'y']
        if a == (0, 1, 1) and v >= 1:                # y before z replaces one q
            return ['y', 'z'] + ['q'] * (v - 1) + ['p'] * u + ['r'] * w
        if a1 >= 1 and v >= 1 and w >= 1:            # one x in front of j of the q replaces j letters r
            j = min(w, v)
            return (['z'] * a3 + ['y'] * a2 + ['q'] * (v - j) + ['x'] + ['q'] * j + ['p'] * u
                    + ['r'] * (w - j) + ['x'] * (a1 - 1))
        if a3 >= 1 and u >= 1 and w >= 1:            # mirror image of the previous case
            return mirror(band_word((a3, a2, a1), v, u, w, m))
        if a == (0, 2, 0) and u == v == w == m - 1:
            return (['q'] * (m - 2) + ['y'] + ['x'] * (m - 1) + ['q'] + ['y'] + ['x'])
        return naive
    if m - 1 <= S <= m + 2:
        d = S - (m - 1)
        if a2 >= 1 and a1 * a2 >= 4:                 # (X): boost a3, use p
            C = a3 + m
            n_p = next(n for n in range(1, m - d) if (u - n) % m <= a1 * a2)
            i_seq = spread((u - n_p) % m, a2, a1)
            l_seq = sorted(spread(v, a2, C), reverse=True)
            base = chain_word(i_seq, l_seq, a1, C)
            w0 = sum(i * l for i, l in zip(i_seq, l_seq))
            c = (w - w0) % m                         # one p before exactly c of the z, the others after all z
            # insert a p so that exactly c letters z come after it
            out, seen, placed = [], 0, False
            total_z = C
            for ch in base:
                if not placed and total_z - seen == c:
                    out.append('p'); placed = True
                out.append(ch)
                if ch == 'z':
                    seen += 1
            if not placed:
                out.append('p')
            return out + ['p'] * (n_p - 1)
        if a2 >= 1 and a3 * a2 >= 4:                 # (X'): mirror
            return mirror(band_word((a3, a2, a1), v, u, w, m))
        if a2 == 0 and a1 >= 1 and a3 >= 1:          # (Y): boost the middle, one p (one q arises through the mirror)
            if a3 < a1:
                return mirror(band_word((a3, a2, a1), v, u, w, m))
            C = a3
            i_seq = spread((u - 1) % m, m, a1)
            l_seq = sorted(spread(v, m, C), reverse=True)
            base = chain_word(i_seq, l_seq, a1, C)
            w0 = sum(i * l for i, l in zip(i_seq, l_seq))
            om = (w - w0) % m
            c = min(om, C)
            out, seen, placed = [], 0, False
            for ch in base:
                if not placed and C - seen == c:
                    out.append('p'); placed = True
                out.append(ch)
                if ch == 'z':
                    seen += 1
            if not placed:
                out.append('p')
            return out + ['r'] * (om - c)
        if a2 == 0 and a1 == 0:                      # (0, 0, m-1)
            if u >= 1:
                return ['q'] * v + ['z'] * (a3 - w) + ['p'] + ['z'] * w + ['p'] * (u - 1)
            return ['q'] * v + ['z'] * a3 + ['r'] * w
        if a2 == 0 and a3 == 0:
            return mirror(band_word((a3, a2, a1), v, u, w, m))
        # (Z): a = (0, m-1, 0): boost a1, use q
        assert a == (0, m - 1, 0), a
        i_seq = spread(u, m - 1, m)
        base = chain_word(i_seq, [0] * (m - 1), m, 0)
        if v == 0:
            return base + ['r'] * w
        # one q after exactly w of the x, the other q before all x
        out, seen, placed = ['q'] * (v - 1), 0, False
        for ch in base:
            if not placed and seen == w:
                out.append('q'); placed = True
            out.append(ch)
            if ch == 'x':
                seen += 1
        if not placed:
            out.append('q')
        return out
    if 2 * m - 1 <= S <= 2 * m + 2:
        if a3 < a1:
            return mirror(band_word((a3, a2, a1), v, u, w, m))
        C = a3
        i_seq = spread((u - 1) % m, a2, a1)
        l_seq = sorted(spread(v, a2, C), reverse=True)
        base = chain_word(i_seq, l_seq, a1, C)
        w0 = sum(i * l for i, l in zip(i_seq, l_seq))
        om = (w - w0) % m
        c = min(om, C)
        out, seen, placed = [], 0, False
        for ch in base:
            if not placed and C - seen == c:
                out.append('p'); placed = True
            out.append(ch)
            if ch == 'z':
                seen += 1
        if not placed:
            out.append('p')
        return out + ['r'] * (om - c)
    return None


def bands(m):
    n = worst = 0
    for a in itertools.product(range(m), repeat=3):
        S = sum(a)
        if not (S <= 2 or m - 1 <= S <= m + 2 or 2 * m - 1 <= S <= 2 * m + 2):
            continue
        for u, v, w in itertools.product(range(m), repeat=3):
            word = band_word(a, u, v, w, m)
            assert word is not None, (m, a, u, v, w)
            assert evaluate(word, m) == (a[0], a[1], a[2], u, v, w), (m, a, u, v, w, ''.join(word))
            assert len(word) <= 3 * m - 2, (m, a, u, v, w, len(word))
            worst = max(worst, len(word))
            n += 1
    return n, worst


if __name__ == "__main__":
    if sys.argv[1] == "main":
        for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            print(f"m={m}: all {main_ranges(m)} triples a of the main ranges have a full triple within 3m-2", flush=True)
    elif sys.argv[1] == "bands":
        for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            n, worst = bands(m)
            print(f"m={m}: {n} band elements: explicit words correct, longest {worst} <= 3m-2 = {3*m-2}", flush=True)
