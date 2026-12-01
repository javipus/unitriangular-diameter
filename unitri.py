"""Words of length <= (n-1)*floor(m/2) for every element of U(n, Z/mZ).

U(n, Z/mZ) is the group of n x n upper unitriangular matrices over Z/mZ.
Generators: x_i^{+1}, x_i^{-1} with x_i = E + E_{i,i+1}, i = 0..n-2 (0-based).
A word is a list of (i, s) with s in {+1, -1}; it is evaluated left to right.

Everything here is exact integer arithmetic, standard library only.
"""
from math import isqrt


# ---------------------------------------------------------------- matrices
def identity(n):
    return [[1 if r == c else 0 for c in range(n)] for r in range(n)]


def mul(A, B, m):
    n = len(A)
    return [[sum(A[r][k] * B[k][c] for k in range(r, c + 1)) % m if c >= r else 0
             for c in range(n)] for r in range(n)]


def inverse(A, m):
    """Inverse of an upper unitriangular matrix mod m (A = I + T, T nilpotent)."""
    n = len(A)
    I = identity(n)
    T = [[(A[r][c] - I[r][c]) % m for c in range(n)] for r in range(n)]
    result, power, sign = identity(n), identity(n), 1
    for _ in range(1, n):
        power = mul(power, T, m)
        sign = -sign
        result = [[(result[r][c] + sign * power[r][c]) % m for c in range(n)] for r in range(n)]
    return result


def apply_letter(M, i, s, m):
    """M := M * x_i^s in place: column i+1 += s * column i."""
    for r in range(i + 1):
        M[r][i + 1] = (M[r][i + 1] + s * M[r][i]) % m


def evaluate(word, n, m):
    M = identity(n)
    for i, s in word:
        apply_letter(M, i, s, m)
    return M


# ----------------------------------------------------------------- gadgets
def num_bits(m):
    """J with 2^J >= m, so subset sums of 1, 2, ..., 2^(J-1) cover 0..m-1."""
    return max(1, (m - 1).bit_length())


def block_size(m):
    """(p, q) with p*q >= m-1, p = ceil(sqrt(m-1)), q = ceil((m-1)/p)."""
    if m <= 2:
        return 1, 1
    p = isqrt(m - 2) + 1                      # = ceil(sqrt(m-1))
    return p, -(-(m - 1) // p)


def block(i, v, m):
    """Layer 2.  A positive word in x_i^p, x_{i+1}^q with exactly v pairs
    (x_i before x_{i+1}), 0 <= v <= p*q.  It equals  E_{i,i+2}^v x_{i+1}^q x_i^p."""
    p, q = block_size(m)
    assert 0 <= v <= p * q
    if v == p * q:
        return [(i, 1)] * p + [(i + 1, 1)] * q
    a, r = divmod(v, q)
    return ([(i, 1)] * a + [(i + 1, 1)] * (q - r) + [(i, 1)] + [(i + 1, 1)] * r
            + [(i, 1)] * (p - a - 1))


def gadget(k, i, j):
    """Layers k >= 3.  Positive words (A, B) on letters x_i..x_{i+k-1} with the
    same letter multiset such that A * B^{-1} lies in gamma_k(U) and its only
    entry on the k-th superdiagonal is 2^j at (i, i+k).  (Lemma 3 of PROOF.md.)"""
    p1, p2 = 1 << ((j + 1) // 2), 1 << (j // 2)
    y = [[(i, 1)] * p1, [(i + 1, 1)] * p2] + [[(i + r, 1)] for r in range(2, k)]
    A, B = y[0] + y[1], y[1] + y[0]
    for r in range(2, k):
        A, B = A + y[r] + B, B + y[r] + A
    return A, B


def slots(n, m):
    """Gadget slots (k, i, j) for layers k >= 3, in the order used by the word."""
    J = num_bits(m)
    return [(k, i, j) for k in range(3, n) for i in range(n - k) for j in range(J)]


def gadget_usage(n, m):
    """N_c = number of letters x_c used by all blocks and gadgets, c = 0..n-2.
    Computed by formula: the block at i uses p letters x_i and q letters
    x_{i+1}; in the gadget (k, i, j) the letters x_i and x_{i+1} occur
    2^(k-2) * 2^ceil(j/2) and 2^(k-2) * 2^floor(j/2) times, and x_{i+r}
    (2 <= r < k) occurs 2^(k-1-r) times."""
    J = num_bits(m)
    p, q = block_size(m)
    s1 = sum(1 << ((j + 1) // 2) for j in range(J))
    s2 = sum(1 << (j // 2) for j in range(J))
    use = [0] * (n - 1)
    for i in range(n - 2):
        use[i] += p
        use[i + 1] += q
    for k in range(3, n):
        for i in range(n - k):
            use[i] += (1 << (k - 2)) * s1
            use[i + 1] += (1 << (k - 2)) * s2
            for r in range(2, k):
                use[i + r] += (1 << (k - 1 - r)) * J
    return use


def threshold_ok(n, m):
    """The hypothesis of Theorem 1: 2 * max_c N_c <= floor(m/2)."""
    return n <= 2 or 2 * max(gadget_usage(n, m)) <= m // 2


def gadget_word(n, m, choice):
    """choice[(2, i)] = v in 0..p*q for the blocks (default 0);
    choice[(k, i, j)] = True selects A instead of B in a gadget slot."""
    w = []
    for i in range(n - 2):
        w += block(i, choice.get((2, i), 0), m)
    for slot in slots(n, m):
        A, B = gadget(*slot)
        w += A if choice.get(slot) else B
    return w


def solve_choice(target, n, m):
    """Choose block values and A/B in every slot so that the gadget word
    evaluates to `target`.  `target` must have the same first superdiagonal as
    the gadget word.  Works layer by layer (Lemma 4 of PROOF.md)."""
    J = num_bits(m)
    choice = {}
    cur = evaluate(gadget_word(n, m, choice), n, m)
    diff = mul(target, inverse(cur, m), m)                # in gamma_2
    for i in range(n - 2):
        choice[(2, i)] = diff[i][i + 2]                   # 0 <= v <= m-1 <= p*q
    for k in range(3, n):
        cur = evaluate(gadget_word(n, m, choice), n, m)
        diff = mul(target, inverse(cur, m), m)            # in gamma_k
        for i in range(n - k):
            v = diff[i][i + k]                            # 0 <= v < m <= 2^J
            for j in range(J):
                if (v >> j) & 1:
                    choice[(k, i, j)] = True
    return choice


# ------------------------------------------------------------ main routine
def short_word(g, m):
    """A word of length <= (n-1)*floor(m/2) evaluating to g in U(n, Z/mZ).
    Requires threshold_ok(n, m)."""
    n = len(g)
    if n == 1:
        return []
    h = m // 2
    if n == 2:
        a = g[0][1] % m
        return [(0, 1)] * a if a <= h else [(0, -1)] * (m - a)
    use = gadget_usage(n, m)
    if 2 * max(use) > h:
        raise ValueError("m too small for this construction")
    # 1. signs: conjugate by a diagonal +-1 matrix so that every first
    #    superdiagonal entry has a representative a_c in [0, h].
    delta = [1] * n
    for c in range(n - 1):
        a = (delta[c] * g[c][c + 1]) % m      # entry after fixing delta[0..c]
        if a > h:                             # then m - a is in [0, h]
            delta[c + 1] = -1
    gg = [[(delta[r] * delta[c] * g[r][c]) % m for c in range(n)] for r in range(n)]
    a = [gg[c][c + 1] for c in range(n - 1)]
    assert all(0 <= t <= h for t in a)
    # 2. letter budget per generator: P positive, Q negative, P - Q = a_c.
    W0, pad = [], []
    for c in range(n - 1):
        P = max(a[c], use[c])
        Q = P - a[c]
        assert P + Q <= h
        W0 += [(c, -1)] * Q
        pad += [(c, 1)] * (P - use[c])
    # 3. gadget word must equal W0^{-1} * gg * pad^{-1}.
    target = mul(mul(inverse(evaluate(W0, n, m), m), gg, m), inverse(evaluate(pad, n, m), m), m)
    choice = solve_choice(target, n, m)
    word = W0 + gadget_word(n, m, choice) + pad
    # 4. undo the conjugation: x_c -> x_c^(delta_c * delta_{c+1}).
    return [(c, s * delta[c] * delta[c + 1]) for c, s in word]


# ------------------------------------------------------- directed (monoid) case
def positive_word(g, m):
    """A word in the x_c only (no inverses) evaluating to g in U(n, Z/mZ), of
    length <= (n-1)*(m + N - 1), N = max_c N_c.  Requires N <= m.
    (Theorem D4 of DIRECTED.md.)"""
    n = len(g)
    if n == 1:
        return []
    if n == 2:
        return [(0, 1)] * (g[0][1] % m)
    use = gadget_usage(n, m)
    if max(use) > m:
        raise ValueError("m too small for this construction")
    pad = []
    for c in range(n - 1):
        a = g[c][c + 1] % m
        P = a if a >= use[c] else a + m          # number of letters x_c
        pad += [(c, 1)] * (P - use[c])
    target = mul(g, inverse(evaluate(pad, n, m), m), m)
    return gadget_word(n, m, solve_choice(target, n, m)) + pad
