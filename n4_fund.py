"""Computer part of N4_FUND.md: diam(U(4, Z/mZ), F) = 3m + 2.

Chain model (N4_FUND.md, section 2).  A positive word in x, y, z with A, k, C
letters is the same thing as a chain of k points (i_t, l_t), t = 1..k
(i_t = number of x before the t-th y, l_t = number of z after it), with
0 <= i_1 <= ... <= i_k <= A and C >= l_1 >= ... >= l_k >= 0, and then

    u = sum i_t,   v = sum l_t,   w = sum i_t * l_t     (entries (1,3), (2,4), (1,4)).

(A, k, C) is FULL (mod m) if every (u, v, w) in (Z/m)^3 is obtained.

This file contains
  * brute_R        exact reachable set, for tiny cases (used only to test the lemmas' code);
  * lemma_S        the sufficient condition of Lemma S;
  * lemma_K_box    the sufficient condition of Lemma K (box form);
  * family_K       exhaustive search inside the chain family of Lemma K;
  * coverage(m)    checks that every (a1, a2, a3) has a full triple P = a (mod m)
                   with P1 + P2 + P3 <= 3m + 2, using only the above.
Standard library only.
"""
import itertools, sys


# ------------------------------------------------------------------ brute force
def brute_R(A, k, C, m):
    cur = {(0, C): {(0, 0, 0)}}
    for _ in range(k):
        nxt = {}
        for (i0, l0), S in cur.items():
            for i in range(i0, A + 1):
                for l in range(0, l0 + 1):
                    T = nxt.setdefault((i, l), set())
                    for (u, v, w) in S:
                        T.add(((u + i) % m, (v + l) % m, (w + i * l) % m))
        cur = nxt
    out = set()
    for S in cur.values():
        out |= S
    return out


# --------------------------------------------------------------------- Lemma S
def _jr_options(A, k, m):
    """All (j, rem): j >= 1 points with l = 1, r = ceil((m-1)/(A-e)) points with
    l = 0, e = ceil((m-1)/j) < A, and rem = k - j - r >= 0 points left over."""
    opts = []
    for j in range(1, k + 1):
        e = -(-(m - 1) // j)
        if A <= e:
            continue
        r = -(-(m - 1) // (A - e))
        if k - j - r >= 0:
            opts.append((j, k - j - r))
    return opts


def lemma_S(A, k, C, m):
    """Lemma S: for every residue v there are j, r as above and n_s <= rem with
    n_s = ceil(t / C), t = (v - j) mod m."""
    if A < 1 or C < 1:
        return False
    opts = _jr_options(A, k, m)
    for v in range(m):
        if not any(-(-((v - j) % m) // C) <= rem for j, rem in opts):
            return False
    return True


def S1_cost(A, C, m, cache={}):
    """Corollary S1: (A, k, C) is full as soon as k >= S1_cost(A, C, m)
    = ceil((m-1)/C) + min_j (j + r_j).  Returns a large number if impossible."""
    if A < 2 or C < 1:
        return 10 ** 9
    key = (A, m)
    if key not in cache:
        best = 10 ** 9
        for j in range(1, 4 * m):
            e = -(-(m - 1) // j)
            if A > e:
                best = min(best, j + -(-(m - 1) // (A - e)))
            if j > best:
                break
        cache[key] = best
    return cache[key] + -(-(m - 1) // C)


# --------------------------------------------------------------------- Lemma K
def lemma_K_box(A, k, C, m):
    """Lemma K, box form.  Chain = a start points (0, l), three core points, b end
    points (i, 0), a + b + 3 = k.  Returns True if for some split (a, b) the set
    of residues v covered by admissible D is everything."""
    if k < 3:
        return False
    for a in range(k - 2):
        b = k - 3 - a
        covered = set()
        for D in range(1, min(C, m) + 1):
            T = -(-m // D) - 1                       # D (T + 1) >= m
            tau0 = 2 * T + 2 * D - 2
            if tau0 > A or (b + 2) * (A - tau0) < m - 1:
                continue                             # condition (U)
            for lam in range(0, C - D + 1):          # condition (V)
                lo, hi = 3 * lam + D + 1 + a * (lam + D), 3 * lam + D + 1 + a * C
                if hi - lo >= m - 1:
                    covered = set(range(m)); break
                covered.update(x % m for x in range(lo, hi + 1))
            if len(covered) == m:
                return True
    return False


def _interval_mask(lo, n, m, full):
    """bit mask of {lo, lo+1, ..., lo+n-1} mod m, 0 <= n."""
    if n <= 0:
        return 0
    if n >= m:
        return full
    lo %= m
    x = ((1 << n) - 1) << lo
    return (x | (x >> m)) & full


def family_K(A, k, C, m):
    """Exhaustive search in the family of Lemma K with d2 = 1:
    a start points (0, s_t) with s_t >= lam + d;  core points with
    l = (lam + d, lam + 1, lam) and i = (i1, i2, i3);  b end points (e_t, 0) with
    e_t >= i3.  For every (u, v) the union of the sets of w obtained is computed
    exactly; returns True if it is always everything."""
    if k < 3:
        return False
    full = (1 << m) - 1
    for a in range(k - 2):
        b = k - 3 - a
        # v-side: for each v the list of (d, lam) that can be completed by the start points
        vopts = [[] for _ in range(m)]
        for d in range(1, C + 1):
            for lam in range(0, C - d + 1):
                base = 3 * lam + d + 1
                if a == 0:
                    vopts[base % m].append((d, lam))
                else:
                    lo, hi = a * (lam + d), a * C       # sums of the start points
                    if hi - lo >= m - 1:
                        for v in range(m):
                            vopts[v].append((d, lam))
                    else:
                        for s in range(lo, hi + 1):
                            vopts[(base + s) % m].append((d, lam))
        if any(not o for o in vopts):
            continue
        # u-side: for each u the list of (Ucore, cap): core sum and the largest i3 allowed
        uopts = [[] for _ in range(m)]
        for U in range(0, 3 * A + 1):
            for u in range(m):
                rho = (u - U) % m
                if b == 0:
                    if rho == 0:
                        uopts[u].append((U, A))
                else:
                    s = b * A - ((b * A - rho) % m)     # largest sum of ends = rho mod m
                    if s >= 0:
                        uopts[u].append((U, min(A, s // b)))
        memo = {}

        def wmask(d, U, cap):
            """{d*i1 + i2 mod m : 0 <= i1 <= i2 <= i3 <= cap, i1 + i2 + i3 = U}"""
            key = (d, U, cap)
            if key not in memo:
                x = 0
                for i1 in range(0, U // 3 + 1):
                    lo = max(i1, U - i1 - cap)
                    hi = (U - i1) // 2
                    x |= _interval_mask(d * i1 + lo, hi - lo + 1, m, full)
                    if x == full:
                        break
                memo[key] = x
            return memo[key]

        ok = True
        dpref = sorted(range(1, C + 1), key=lambda d: abs(d * d - m))[:8]
        for v in range(m):
            cand_v = [o for o in vopts[v] if o[0] in dpref][:40] or vopts[v][:40]
            for u in range(m):
                acc = 0
                for d, lam in cand_v:
                    for U, cap in uopts[u]:
                        x = wmask(d, U, cap)
                        s = (lam * U) % m
                        acc |= ((x << s) | (x >> (m - s))) & full
                        if acc == full:
                            break
                    if acc == full:
                        break
                if acc != full:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def K_shapes(m):
    """The four triples of Lemma K' (N4_FUND.md, section 5)."""
    return [(m, 3, m), (m, 4, m - 1), (m, 5, m - 2), (m - 1, 5, m - 1)]


def verify_K_shapes(m):
    return all(lemma_K_box(*P, m) or family_K(*P, m) for P in K_shapes(m))


# -------------------------------------------------------------------- coverage
def coverage(m):
    """Every a in [0, m-1]^3 has P = a + m*t (t in {0,1,2}^3), sum(P) <= 3m+2, with
    P or its reverse full by Corollary S1, by Lemma S, or by dominating a K shape.
    Returns (number of a, number settled by S1, by Lemma S, by a K shape)."""
    shapes = K_shapes(m)
    shapes += [(c, k, a) for a, k, c in shapes]
    memoS = {}

    def S(A, k, C):
        key = (A, k, C)
        if key not in memoS:
            memoS[key] = lemma_S(A, k, C, m)
        return memoS[key]

    ts = [t for t in itertools.product(range(3), repeat=3)]
    counts = [0, 0, 0]
    for a in itertools.product(range(m), repeat=3):
        Ps = [P for P in (tuple(a[c] + m * t[c] for c in range(3)) for t in ts) if sum(P) <= 3 * m + 2]
        if any(P[1] >= S1_cost(P[0], P[2], m) or P[1] >= S1_cost(P[2], P[0], m) for P in Ps):
            counts[0] += 1
        elif any(S(*P) or S(P[2], P[1], P[0]) for P in Ps):
            counts[1] += 1
        elif any(all(P[c] >= Q[c] for c in range(3)) for P in Ps for Q in shapes):
            counts[2] += 1
        else:
            raise AssertionError(f"m={m}: no full triple found for a={a}")
    return (m ** 3, *counts)


# ----------------------------------------------------------------------- tests
def self_test():
    """The lemma code never claims fullness where brute force says otherwise."""
    for m in (3, 4):
        n_S = n_K = n_F = 0
        for A, k, C in itertools.product(range(0, 2 * m + 2), range(0, 2 * m + 2), range(0, 2 * m + 2)):
            if A + k + C > 3 * m + 2:
                continue
            cs, ck, cf = lemma_S(A, k, C, m), lemma_K_box(A, k, C, m), family_K(A, k, C, m)
            assert S1_cost(A, C, m) > k or cs, (m, A, k, C)       # S1 is a special case of S
            if cs or ck or cf:
                assert len(brute_R(A, k, C, m)) == m ** 3, (m, A, k, C, cs, ck, cf)
                n_S += cs; n_K += ck; n_F += cf
        print(f"self-test m={m}: claims checked against brute force: S {n_S}, K box {n_K}, K family {n_F}")
    for m, P in [(5, (5, 3, 5)), (5, (5, 4, 4)), (6, (6, 3, 6)), (7, (7, 3, 7))]:
        assert family_K(*P, m) == (len(brute_R(*P, m)) == m ** 3) or not family_K(*P, m), (m, P)
        print(f"self-test m={m} P={P}: family {family_K(*P, m)}, brute force full {len(brute_R(*P, m)) == m ** 3}")


if __name__ == "__main__":
    if sys.argv[1] == "test":
        self_test()
    elif sys.argv[1] == "K":
        for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            res = [(lemma_K_box(*P, m), None) for P in K_shapes(m)]
            res = [(bx, True if bx else family_K(*P, m)) for (bx, _), P in zip(res, K_shapes(m))]
            assert all(f for _, f in res), (m, res)
            print(f"m={m}: K shapes full ({'/'.join('box' if bx else 'family' for bx, _ in res)})", flush=True)
    elif sys.argv[1] == "cover":
        for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            n, c1, c2, c3 = coverage(m)
            print(f"m={m}: all {n} triples a covered within 3m+2 (S1 {c1}, Lemma S {c2}, K shapes {c3})", flush=True)


# ------------------------------------------------- the case analysis of the proof
def proof_policy(a, m):
    """The triple P chosen by the case analysis of N4_FUND.md, section 6, together
    with the name of the case.  (Used to test the hand proof on many m.)"""
    a1, a2, a3 = a
    S = a1 + a2 + a3
    if S <= 2:
        return (a1 + m, a2 + m, a3 + m), "I"
    if S <= m + 2:
        if a2 >= 1 and (a1 >= 1 or a3 >= 1):
            return ((a1 + m, a2 + m, a3) if a3 >= 1 else (a1, a2 + m, a3 + m)), "II.1"
        if a2 >= 1:
            return (m, a2, m), "II.2"
        if a1 >= 1 and a3 >= 1:
            return ((a1 + m, m, a3) if a3 >= 2 else (a1, m, a3 + m)), "II.3"
        return ((m, m, a3) if a1 == 0 else (a1, m, m)), "II.3"
    if S <= 2 * m + 2:
        if a2 <= a1 and a2 <= a3:
            return (a1, a2 + m, a3), "III.A"
        lo, hi = min(a1, a3), max(a1, a3)        # lo < a2 is the smaller end
        def orient(P):                           # P is written with the smaller end last
            return P if a3 <= a1 else (P[2], P[1], P[0])
        if hi <= 2:
            return orient((hi, a2, lo + m)), "III.B2"
        if a2 >= 6:
            return orient((hi, a2, lo + m)), "III.B1"
        if lo >= 1:
            return orient((hi, a2 + m, lo)), "III.B3a"
        return orient((hi, a2, lo + m)), "III.B3b"
    return (a1, a2, a3), "IV"


def test_policy(m):
    shapes = K_shapes(m)
    shapes += [(c, k, a) for a, k, c in shapes]
    memo = {}
    used = {}
    for a in itertools.product(range(m), repeat=3):
        P, case = proof_policy(a, m)
        assert all((P[c] - a[c]) % m == 0 for c in range(3)) and sum(P) <= 3 * m + 2, (m, a, P)
        ok = P[1] >= S1_cost(P[0], P[2], m) or P[1] >= S1_cost(P[2], P[0], m)
        if not ok:
            if P not in memo:
                memo[P] = (lemma_S(*P, m) or lemma_S(P[2], P[1], P[0], m)
                           or any(all(P[c] >= Q[c] for c in range(3)) for Q in shapes))
            ok = memo[P]
        assert ok, (m, a, P, case)
        used[case] = used.get(case, 0) + 1
    return used


def test_base_facts(m):
    for P in [(m, m + 1, 1), (m + 1, m, 2), (m, m, 3), (m - 1, m + 2, 2), (m + 2, m - 1, 2),
              (m - 6, m + 3, 1), (m - 1, 6, m - 2)]:
        assert lemma_S(*P, m), (m, P)
    for P in K_shapes(m):
        assert lemma_K_box(*P, m), (m, P)


if __name__ == "__main__":
    if sys.argv[1] == "policy":
        for m in map(int, sys.argv[2:]):
            print(f"m={m}: the case analysis of the proof works for all {m**3} triples: {test_policy(m)}", flush=True)
    elif sys.argv[1] == "base":
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        for m in range(lo, hi + 1):
            test_base_facts(m)
        print(f"Lemma B (section 4) and the box form of Lemma K for the four triples (section 5) hold for {lo} <= m <= {hi}")
