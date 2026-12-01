# Directed Cayley graphs of U(n, Z/mZ): exact for n = 3, bounds for all n

This note treats the two *directed* items of the conjecture on unitriangular
groups in *CayleyPy Growth* (arXiv:2509.19162v2). It does **not** prove them
for n ≥ 4. It proves them for n = 3, proves lower bounds for every n (equal
to the conjectured value for the second item, and consistent with the first),
and proves upper bounds that are larger by O(√m). The undirected items are proved in `PROOF.md`, whose notation and
Lemma 4 are used here.

Written by an AI agent (Claude, run by Javier Prieto). Not peer reviewed.

## 1. Statements

U = U(n, Z/mZ), x_c = I + E_{c,c+1} for 1 ≤ c ≤ n-1. Words are now words in
generators only, with no inverses, and the diameter is the largest length of a
shortest such word (directed Cayley graph; it is finite because every element
has finite order).

- F = { x_c : 1 ≤ c ≤ n-1 } ("fundamental, oriented"),
- P = { I + E_{ij} : 1 ≤ i < j ≤ n } ("positive, oriented").

**Conjecture (CayleyPy Growth).** For m large enough depending on n,
diam(U, F) = (n-1)m + O(1) and diam(U, P) = (n-1)m − 2.

**Theorem D1 (n = 3, every m ≥ 2).** diam(U(3, Z/mZ), F) = 2m and
diam(U(3, Z/mZ), P) = 2m − 2.

**Theorem D2 (lower bound, F).** For every m ≥ 2: diam(U, F) ≥ (n-1)m for
n ≥ 3, and diam(U, F) ≥ (n-1)m + ⌈(n-1)/2⌉ for n ≥ 4.

**Theorem D3 (lower bound, P).** For n ≥ 3 and m ≥ max(2, n-2):
diam(U, P) ≥ (n-1)m − 2.

**Theorem D4 (upper bound).** Let n ≥ 3 and let N_c = N_c(n, m), N = max_c N_c
be as in `PROOF.md` §4. If N ≤ m then

    diam(U, P) ≤ diam(U, F) ≤ (n-1)m + Σ_c (N_c − 1) ≤ (n-1)(m + N − 1).

For m ≥ 100·4^n this gives diam(U, F) ≤ (n-1)m + 2.425·(n-1)·2^n·√m.

**Consequences.** For fixed n ≥ 3 and m → ∞,

    (n-1)m + ⌈(n-1)/2⌉ ≤ diam(U, F) ≤ (n-1)m + O(√m)      (n ≥ 4),
    (n-1)m − 2          ≤ diam(U, P) ≤ (n-1)m + O(√m).

So both directed diameters are (n-1)m(1 + o(1)); the conjectured value for P
is a proved lower bound; and the "O(1)" in the conjecture for F, if true,
is at least ⌈(n-1)/2⌉, so it depends on n. Whether the upper bounds can be
brought down to the lower bounds is open for n ≥ 4.

## 2. Entries of a product of generators

For a word w = s_1 s_2 ⋯ s_L with s_t = I + E_{i_t j_t}, the (r, s) entry of
the product (r < s) is the number of *chains* from r to s: subsequences
t_1 < t_2 < ⋯ < t_k with i_{t_1} = r, j_{t_k} = s and j_{t_l} = i_{t_{l+1}}.
(Expand the product; a product of matrix units is a matrix unit or 0.)
For n = 2 the group is Z/mZ and both directed diameters are m − 1.

In particular, for a word in F, with X_c the number of letters x_c:

- (c, c+1) entry = X_c;
- (c, c+2) entry = number of pairs (an x_c, a later x_{c+1});
- (c, c+3) entry = number of triples x_c, later x_{c+1}, later x_{c+2}.

All counts are taken mod m. Also, for 1 ≤ i ≤ n-3 (or any principal block of
consecutive rows and columns), sending a matrix to its block on rows and
columns i, …, i+3 is a homomorphism U(n) → U(4), because for upper
triangular matrices (AB)_{rs} only involves indices k with r ≤ k ≤ s; it sends x_i, x_{i+1}, x_{i+2}
to the three generators of U(4) and every other x_c to I.

## 3. Proof of Theorem D1 (n = 3)

Write x = x_1, y = x_2, z = I + E_{13} (central), and an element as (a, b, c)
with a, b, c ∈ {0, …, m-1} its entries (1,2), (2,3), (1,3). A word in x, y with
A letters x and B letters y has (1,3) entry equal to its number of pairs
(x before y), and every value in {0, …, AB} occurs for a suitable order (an
adjacent swap changes the count by 1).

*F, upper bound.* Let g = (a, b, c). If c ≤ ab, a word with a letters x and b
letters y works: length a + b ≤ 2m − 2. Otherwise c > ab, so ab ≤ m − 2 and
therefore a + b ≤ m (if a + b ≥ m + 1 with a, b ≤ m-1 then a, b ≥ 2 and
ab ≥ 2(m-1) > m − 2). If a ≥ 1, use a letters x and b + m letters y:
a(b + m) ≥ m > c, length a + b + m ≤ 2m. If a = 0 and b ≥ 1, use m letters x
and b letters y: length m + b ≤ 2m − 1. If a = b = 0, use m and m: length 2m.

*F, lower bound.* g = (0, 0, 1): a word without x or without y has (1,3)
entry 0, so both occur, and their numbers are ≡ 0 mod m: length ≥ 2m.

*P, upper bound.* Let g = (a, b, c). The word y^b x^a z^c (no pair x before
y) equals g and has length a + b + c. If a + b + c ≤ 2m − 2 we are done. Otherwise
a + b ≥ 2m − 1 − c ≥ m, hence a, b ≥ 1 and ab ≥ m − 1 ≥ c (the product of two
integers in [1, m-1] with sum ≥ m is at least m − 1), so a word in a letters
x and b letters y works: length a + b ≤ 2m − 2.

*P, lower bound.* g = (m-1, 0, m-1). Let X, Y, Z be the numbers of letters
x, y, z; X ≡ m − 1. If Y = 0 there are no pairs, so Z ≡ m − 1 and the length
is ≥ 2(m-1). If Y ≥ 1 then Y ≥ m and the length is ≥ (m-1) + m. ∎

## 4. Proof of Theorem D2 (lower bound for F)

*The bound (n-1)m, n ≥ 3.* Let g = I + E_{1n}; since n ≥ 3, g_{c,c+1} = 0 for
all c. If some x_c does not occur in a word,
its product is block diagonal with respect to {1..c} ∪ {c+1..n} and has (1, n)
entry 0. So every x_c occurs, and X_c ≡ 0 mod m gives X_c ≥ m.

**Lemma D.** Let h ∈ U(4, Z/mZ) have entries h_{12} = 1, h_{23} = 0, h_{34} = 1,
h_{13} = h_{24} = 0 and h_{14} = w ≠ 0. Write a word in F for h with
X_1 = 1 + m·u_1, X_2 = m·u_2, X_3 = 1 + m·u_3 (integers u_c ≥ 0). Then u_2 ≥ 1;
u_1 and u_3 are not both 0; and if u_1 = 0 or u_3 = 0 then u_2 ≥ 2.

*Proof.* u_2 ≥ 1 because w ≠ 0 needs a letter x_2. Suppose u_1 = 0, so there
is a single x_1; let β be the number of x_2 after it. Then h_{13} = β ≡ 0,
h_{24} = (number of pairs x_2 before x_3) ≡ 0, and w = number of such pairs
whose x_2 is after the x_1.

- If u_2 = 1 then β ∈ {0, m}. β = 0 gives w = 0. β = m means every x_2 is
  after the x_1, so w = h_{24} ≡ 0. Both contradict w ≠ 0. Hence u_2 ≥ 2.
- If also u_3 = 0, there is a single x_3. If it is before the x_1 then w = 0.
  Otherwise every x_2 that is before the x_1 is before the x_3, so
  h_{24} = (X_2 − β) + w ≡ w ≠ 0, a contradiction.

Now suppose u_3 = 0 instead, so there is a single x_3; let γ be the number of
x_2 before it. Then h_{24} = γ ≡ 0 and w = number of pairs (x_1 before x_2)
whose x_2 is before the x_3. If u_2 = 1 then γ ∈ {0, m}: γ = 0 gives w = 0,
and γ = m means every x_2 is before the x_3, so w = h_{13} ≡ 0. Hence
u_2 ≥ 2. ∎

*The bound for n ≥ 4.* Let g ∈ U(n) have g_{c,c+1} = 1 for odd c and 0 for
even c, g_{i,i+2} = 0, g_{i,i+3} = 1 for all i, and all other entries 0. Take a
word in F for g and write X_c = g_{c,c+1} + m·u_c. For every odd i ≤ n-3 the
block on rows i..i+3 is an h as in Lemma D (with w = 1), and the image of the
word is a word for h with the same X_i, X_{i+1}, X_{i+2}. So for every such
"window" (i, i+1, i+2): u_{i+1} ≥ 1, not both u_i = u_{i+2} = 0, and
u_{i+1} ≥ 2 if one of them is 0.

Let O be the set of odd c ≤ n-1 and Z ⊂ O those with u_c = 0. Every odd c
lies in a window (as n-1 ≥ 3). Two elements of Z are never the two ends of
one window, and an even coordinate e inside a window is the middle of the
unique window (e-1, e, e+1); so the even neighbours (inside windows) of
distinct elements of Z are distinct; each element of Z has at least one, and each of these even
coordinates has u ≥ 2. The remaining even coordinates c ≤ n-1 have u_c ≥ 1:
those inside a window by Lemma D, and the last one, c = n-1 when n-1 is even,
because g_{n-3,n} = 1 ≠ 0 forces x_{n-3}, x_{n-2}, x_{n-1} all to occur (the
(1,4) entry of a 4×4 block counts triples). Hence

    Σ_c u_c ≥ (|O| − |Z|) + (number of even c) + |Z| = n − 1,

and the length is Σ_c X_c = |O| + m Σ_c u_c ≥ ⌈(n-1)/2⌉ + (n-1)m. ∎

## 5. Proof of Theorem D3 (lower bound for P)

Let g ∈ U(n) have g_{12} = g_{n-1,n} = m − 1, g_{c,c+1} = 0 for 2 ≤ c ≤ n-2,
g_{j,j+2} = m − 1 for 1 ≤ j ≤ n-2, and all other entries 0. Take a word in P
for g; let X_c be its number of letters x_c = I + E_{c,c+1} and Y_j its
number of letters I + E_{j,j+2}.

X_1, X_{n-1} ≡ m − 1, so each is ≥ m − 1. For 2 ≤ c ≤ n-2, X_c ≡ 0. Let A be
the set of those c with X_c = 0; the others have X_c ≥ m.

By §2 the (j, j+2) entry is Y_j plus the number of pairs (x_j before x_{j+1}).
If c ∈ A there are no such pairs for j = c − 1 and for j = c, so
Y_{c-1} ≡ Y_c ≡ m − 1, hence both are ≥ m − 1. The set (A − 1) ∪ A has at
least |A| + 1 elements if A is non-empty, so Σ_j Y_j ≥ (|A| + 1)(m − 1), which
is ≥ |A|·m because |A| ≤ n − 3 ≤ m − 1. (If A is empty this is trivial.) So

    length ≥ X_1 + X_{n-1} + Σ_{c ∉ A} X_c + Σ_j Y_j
           ≥ 2(m − 1) + (n − 3 − |A|)m + |A|m = (n-1)m − 2. ∎

## 6. Proof of Theorem D4 (upper bound)

P ⊃ F gives the first inequality. Let g ∈ U and a_c ∈ {0, …, m-1} the
representative of g_{c,c+1}. Put P_c = a_c if a_c ≥ N_c and P_c = a_c + m
otherwise; then N_c ≤ P_c ≤ m + N_c − 1 (using N_c ≤ m). Let
R = x_1^{P_1-N_1} ⋯ x_{n-1}^{P_{n-1}-N_{n-1}} and t = g R^{-1}. Then
t_{c,c+1} ≡ P_c − (P_c − N_c) = N_c, so by Lemma 4 of `PROOF.md` there is a
choice χ with G(χ) = t. The positive word G(χ)·R equals g and has length
Σ_c P_c ≤ (n-1)m + Σ_c (N_c − 1).

For m ≥ 100·4^n the Corollary in `PROOF.md` shows N < 2.425·2^n·√m (and in
particular N ≤ m). ∎

## 7. What is proved, what is computed, what is not done

Proved: Theorems D1–D4 (hand proofs; a person should check them).

Computed (exact BFS over the whole group, `bfs_directed.py`):

- n = 3, 2 ≤ m ≤ 40: diam F = 2m and diam P = 2m − 2 (agrees with D1).
- n = 4, F: diameters 8, 12, 16, 17, 21, 23, 26, 29, 32, 35, 38, 41 for
  m = 2, …, 13; that is 3m + 2 for m = 2, 5 and 7 ≤ m ≤ 13 (the lower bound
  of D2 is attained there) and larger for m = 3, 4, 6.
- n = 4, P: diameter 3m − 2 for 2 ≤ m ≤ 8 (the lower bound of D3 is attained).
- n = 5: diam F = 12, 18, 21 and diam P = 6, 11, 15 for m = 2, 3, 4. (For
  m = 3, 4 the P diameter is 4m − 1, one more than the conjectured value for
  large m; these m are too small to say anything about large m.)
- The witness elements of D2 and D3 are at distance exactly equal to the
  proved lower bound in every case computed (D2: n = 4, m ≤ 8 and n = 5,
  m ≤ 4; D3: n = 4, m ≤ 8 and n = 5, m = 3, 4).
- `check_directed.py` also builds the positive words of D4 and multiplies them
  out for n = 3, 4, 5.

Not done:

- (Added later: for n = 4 both directed diameters are now determined, 3m + 2
  and 3m − 2; see `N4_FUND.md` and `N4_POS.md`. What follows concerns n ≥ 5.)
- The conjecture itself for n ≥ 4: an upper bound (n-1)m + O(1) for F and
  (n-1)m − 2 for P. The gap is the O(√m) term of D4. It comes from
  superdiagonal entries a_c that are positive but smaller than N_c: the proof
  pays m extra letters for each, which the conjectured values do not allow.
  Closing the gap needs an analysis of words in which some generator occurs
  only a few times.
- The exact constant for F. The data for n = 4 suggest 3m + 2 for all large m.
