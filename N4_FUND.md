# n = 4, generators I + E_{i,i+1} only: the directed diameter is 3m + 2

**Theorem N4.** Let F = {x_1, x_2, x_3}, x_c = I + E_{c,c+1}, in U(4, Z/mZ).
The directed diameter of U(4, Z/mZ) with respect to F (words without inverses)
is exactly 3m + 2 for every m ≥ 7, and also for m = 2 and m = 5. For
m = 3, 4, 6 it is 12, 16, 21.

This settles, for n = 4, the item "fundamental, oriented: (n-1)m + O(1)" of
the conjecture in *CayleyPy Growth* (arXiv:2509.19162v2): the O(1) is 2. The
item on all positive roots (3m − 2 for n = 4) is proved in `N4_POS.md`.

The proof is computer-assisted:

- the lower bound 3m + 2 is Theorem D2 of `DIRECTED.md` (hand proof, all m ≥ 2);
- the upper bound for m ≥ 100 is a hand proof (§§1–6);
- the upper bound for 7 ≤ m ≤ 99 is obtained by evaluating the hypotheses of
  the same lemmas by computer (`n4_fund.py`), and, for four exceptional
  triples, by an exhaustive search inside an explicit family of words;
- m ≤ 13 is also covered by breadth-first search over the whole group
  (`bfs_directed.py`), which gives the values for m = 2, …, 6 and agrees for
  7 ≤ m ≤ 13.

Written by an AI agent (Claude, run by Javier Prieto). Not peer reviewed.

## 1. Reduction

Write x, y, z for x_1, x_2, x_3. By `DIRECTED.md` §2, a word in x, y, z with
A, k, C letters x, y, z evaluates to the matrix with

- superdiagonal (A, k, C),
- (1,3) entry u = number of pairs (x before y),
- (2,4) entry v = number of pairs (y before z),
- (1,4) entry w = number of triples (x before y before z),

all mod m. Call a triple (A, k, C) of non-negative integers **full** (mod m)
if every (u, v, w) ∈ (Z/mZ)³ arises from some word with these letter counts.
Then an element g with superdiagonal residues a = (a_1, a_2, a_3),
0 ≤ a_c ≤ m − 1, has length at most A + k + C for every full triple
(A, k, C) ≡ a (mod m). So:

> **Upper bound = Claim.** For every a ∈ {0, …, m-1}³ there is a full triple
> P ≡ a (mod m) with P_1 + P_2 + P_3 ≤ 3m + 2.

## 2. The chain model, monotonicity, symmetry

Fix a word and list its letters y in order, y_1, …, y_k. Let i_t be the
number of x before y_t and l_t the number of z after y_t. Then

    0 ≤ i_1 ≤ … ≤ i_k ≤ A,   C ≥ l_1 ≥ … ≥ l_k ≥ 0,                      (1)
    u = Σ i_t,   v = Σ l_t,   w = Σ i_t·l_t.                              (2)

Conversely every pair of sequences as in (1) comes from a word: x and z
commute with respect to all three counts, so only the numbers of x and of z
in each gap between consecutive y matter, and these are the differences of
the i_t and of the l_t. We call the sequence of points (i_t, l_t) a *chain*.

**Lemma M (monotonicity).** If (A, k, C) is full and A' ≥ A, k' ≥ k, C' ≥ C,
then (A', k', C') is full.

*Proof.* An extra x placed at the end of the word, or an extra z placed at the
beginning, changes none of u, v, w. An extra y placed at the beginning adds C
to v and changes nothing else (no x is before it). So the new set of reachable
(u, v, w) contains the old one, or its translate by (0, C, 0). ∎

**Lemma R (symmetry).** (A, k, C) is full if and only if (C, k, A) is.

*Proof.* Reverse the word and exchange the names x and z: u and v are
exchanged, w is unchanged. ∎

## 3. Lemma S

For j ≥ 1 put e_j = ⌈(m-1)/j⌉.

**Lemma S.** Let A, C ≥ 1. Suppose that for every residue v there are integers
j ≥ 1, r ≥ 1, n ≥ 0 with

    A > e_j,   r(A − e_j) ≥ m − 1,   n ≥ ⌈t/C⌉ where t = (v − j) mod m ∈ [0, m-1],
    n + j + r ≤ k.

Then (A, k, C) is full.

*Proof.* Fix a target (u, v, w) and j, r, n for this v; let W ∈ [0, m-1] be the
representative of w. Build a chain of k points, in this order:

1. n' = ⌈t/C⌉ *start points* (0, s_1), …, (0, s_{n'}) with
   C ≥ s_1 ≥ … ≥ s_{n'} ≥ 1 and s_1 + … + s_{n'} = t. This is possible because
   the sums of n' integers in [1, C] are exactly the integers in [n', n'C],
   and n' ≤ t ≤ n'C. (If t = 0 there are no start points.) Note n' ≤ n.
2. j points with l = 1 and i-values ⌊W/j⌋ or ⌈W/j⌉, in non-decreasing order,
   with sum W. Their largest i-value is ⌈W/j⌉ ≤ e_j.
3. r points with l = 0 and i-values in [⌈W/j⌉, A], chosen below.
4. the remaining k − (number of points so far) *parked points* (A, 0).

The sequences are monotone as required by (1). By (2): w ≡ W (only the points
of step 2 have i·l ≠ 0); v ≡ t + j ≡ v; and u ≡ W + Σ_{step 3} i + (number of
parked points)·A. The sums of r integers in [⌈W/j⌉, A] are all the integers
of an interval of length r(A − ⌈W/j⌉) ≥ r(A − e_j) ≥ m − 1, so they contain
every residue; choose the one that gives u. ∎

**Corollary S1.** If A > e_j and k ≥ ⌈(m-1)/C⌉ + j + ⌈(m-1)/(A − e_j)⌉ for
some j ≥ 1, then (A, k, C) is full. (In Lemma S, t ≤ m − 1.)

We shall use the following instances of S1, valid for m ≥ 60
(from here to the end of §6, m ≥ 60 is assumed, and m ≥ 100 where Lemma K′ is used). Write
c(A) for the least value of j + ⌈(m-1)/(A − e_j)⌉.

- (H1) A ≥ m ⟹ c(A) ≤ 4. (j = 2: e_2 ≤ m/2, A − e_2 ≥ m/2, r ≤ 2.)
- (H2) A ≥ m − 8 ⟹ c(A) ≤ 5. (j = 2: A − e_2 ≥ m/2 − 8 ≥ (m-1)/3, r ≤ 3.)
- (H3) A ≥ (m+4)/2 ⟹ c(A) ≤ 8. (j = 4: e_4 ≤ (m+2)/4, A − e_4 ≥ (m+6)/4, r ≤ 4.)
- (H4) A > m/4 ⟹ c(A) ≤ 17. (j = 8: e_8 ≤ (m+6)/8, A − e_8 ≥ (m-6)/8, and
  9(m-6)/8 ≥ m − 1, so r ≤ 9.)

## 4. Seven base triples

**Lemma B.** For m ≥ 60 the following triples are full:

    B1 (m, m+1, 1)     B2 (m+1, m, 2)     B3 (m, m, 3)     B4 (m-1, m+2, 2)
    B5 (m+2, m-1, 2)   B6 (m-6, m+3, 1)   B7 (m-1, 6, m-2)

*Proof.* Lemma S; for each v we give j, a bound for r, and n = ⌈t/C⌉. In every
row "j = v" we have t = 0, n = 0, e_j ≤ e_2 ≤ m/2.

- B1: v ∈ [2, m-1]: j = v, r ≤ 2, total ≤ m + 1. v = 1: j = 1, e = m − 1,
  r = m − 1, n = 0, total m. v = 0: j = m, e = 1, r = 1, n = 0, total m + 1.
- B2: v ∈ [2, m-2]: j = v, r ≤ 2, total ≤ m. v = m − 1: j = m − 3, r ≤ 2,
  t = 2, n = 1, total ≤ m. v = 1: j = 1, e = m − 1, A − e = 2,
  r = ⌈(m-1)/2⌉, total ≤ m. v = 0: j = m − 4, r ≤ 2, t = 4, n = 2, total ≤ m.
- B3: v ∈ [2, m-2]: j = v, r ≤ 2 (A − e ≥ m − ⌈(m-1)/2⌉ ≥ m/2), total ≤ m.
  v = m − 1: j = m − 3, r ≤ 2, t = 2, n = 1. v = 1: j = 1, r = m − 1, n = 0.
  v = 0: j = m − 3, r ≤ 2, t = 3, n = 1. Totals ≤ m.
- B4: v ∈ [2, m-1]: j = v, A − e ≥ ⌊(m-1)/2⌋, r ≤ 3, total ≤ m + 2. v = 1:
  j = m − 3, e = 2, r = 2, t = 4, n = 2, total m + 1. v = 0: j = m − 2, e = 2,
  r = 2, t = 2, n = 1, total m + 1.
- B5: v ∈ [2, m-3]: j = v, r ≤ 2, total ≤ m − 1. v = m − 2: j = m − 4, e = 2,
  A − e = m, r = 1, t = 2, n = 1, total m − 2. v = m − 1: j = m − 5, e = 2,
  r = 1, t = 4, n = 2, total m − 2. v = 1: j = 1, e = m − 1, A − e = 3,
  r = ⌈(m-1)/3⌉, total ≤ m − 1. v = 0: j = m − 6, e = 2, r = 1, t = 6, n = 3,
  total m − 2.
- B6 (C = 1, so n = t): v ∈ [2, m-1]: j = v, A − e ≥ m/2 − 6, r ≤ 3 (as
  3(m/2 − 6) ≥ m − 1), total ≤ m + 2. v = 0: j = m, e = 1, A − e = m − 7,
  r = 2, total m + 2. v = 1: j = m + 1, e = 1, r = 2, t = 0, total m + 3.
- B7: v ≠ 1: j = 2, A − e = ⌊(m-1)/2⌋, r ≤ 3, t = (v − 2) mod m ≤ m − 2 = C,
  n ≤ 1, total ≤ 6. v = 1: j = 3, e ≤ (m+1)/3, A − e ≥ (2m-4)/3, r ≤ 2,
  t = m − 2, n = 1, total ≤ 6. ∎

(`n4_fund.py base` re-evaluates the hypothesis of Lemma S for these seven
triples, and of Lemma K for the four triples of Lemma K′; it has been run for
100 ≤ m ≤ 400, see `n4_tests.log`. The seven triples alone also pass for
60 ≤ m < 100.)

## 5. Lemma K (few letters y)

**Lemma K.** Let a, b ≥ 0, k = a + b + 3, and A, C ≥ 1. For an integer D ≥ 1
put T = ⌈m/D⌉ − 1 and τ_0 = 2T + 2D − 2, and call D *admissible* if

    (U)   τ_0 ≤ A   and   (b + 2)(A − τ_0) ≥ m − 1.

For admissible D let V(D) be the set of residues of the integers
3λ + D + 1 + s with 0 ≤ λ ≤ C − D and a(λ + D) ≤ s ≤ aC (empty if D > C). If the sets V(D), D
admissible, cover Z/mZ, then (A, k, C) is full.

*Proof.* Fix (u, v, w), an admissible D with v ∈ V(D), and λ, s as in the
definition of V(D) with 3λ + D + 1 + s ≡ v. Consider chains of the form

- a start points (0, s_1), …, (0, s_a), C ≥ s_1 ≥ … ≥ s_a ≥ λ + D, with sum s;
- three core points (δ_1, λ+D), (β + δ_2, λ+1), (τ − δ_1 − δ_2, λ);
- b end points (ε_1, 0), …, (ε_b, 0) with τ ≤ ε_1 ≤ … ≤ ε_b ≤ A;

where 0 ≤ δ_1 ≤ T, 0 ≤ δ_2 ≤ D − 1, β ≥ T and β + T + 2D − 2 ≤ τ ≤ A. These
conditions give δ_1 ≤ β + δ_2 ≤ τ − δ_1 − δ_2 ≤ τ, so (1) holds. By (2),

    v ≡ s + 3λ + D + 1,    u ≡ β + τ + Σ ε,
    w ≡ λ(β + τ) + β + D·δ_1 + δ_2.

The numbers β + τ + Σ ε fill an interval of integers: start from β = T,
τ = ε_1 = … = ε_b = τ_0 and raise first the ε's, then τ, then β, one unit at a
time, up to ε = τ = A and β = A − T − 2D + 2. Its length is (b + 2)(A − τ_0) ≥
m − 1, so we can choose β, τ, ε with the right u. Then D·δ_1 + δ_2 runs over all
integers in [0, D(T + 1) − 1], and D(T + 1) ≥ m, so we can choose δ_1, δ_2 with
the right w. ∎

**Lemma K′ (four triples).** For m ≥ 100 the triples

    (m, 3, m),   (m, 4, m-1),   (m, 5, m-2),   (m-1, 5, m-1)

are full.

*Proof.* Lemma K with (a, b) = (0, 0), (1, 0), (2, 0), (1, 1). Let
D_0 = ⌈√m⌉ and D ∈ {D_0, D_0 + 1, D_0 + 2}; then T ≤ m/D ≤ √m and
τ_0 ≤ 4√m + 4. Since A ≥ m − 1 and b ≥ 0, (U) follows from
2(m − 1 − 4√m − 4) ≥ m − 1, i.e. m − 8√m − 9 ≥ 0, true for √m ≥ 9. So these
three D are admissible (m ≥ 100 gives √m ≥ 10). Note D < √m + 3 ≤ m/7, so
2D ≤ m + 2 and D ≤ C.

- (0, 0), C = m: V(D) ∋ 3λ + D + 1 for 0 ≤ λ ≤ m − D. Given v, the three
  integers v − D − 1 + m (D = D_0, D_0+1, D_0+2) are consecutive, so one is a
  multiple 3λ of 3; it is ≥ 0 and ≤ 2m − 2 − D ≤ 3(m − D). So v ∈ V(D).
- (1, 0) and (1, 1), C = m − 1: take D = D_0. For λ = 0, s ∈ [D, m − 1] gives
  the integers in [2D + 1, D + m], hence all residues except those in
  [D + 1, 2D]. For λ = ⌈D/3⌉, the integers 3λ + D + 1 + s, s ∈ [λ + D, m − 1],
  fill [4λ + 2D + 1, 3λ + D + m], which contains [m + D + 1, m + 2D] because
  3λ ≥ D and 4λ + D ≤ (7D + 8)/3 ≤ m (as D < √m + 1); the latter also gives
  λ ≤ C − D.
- (2, 0), C = m − 2: D = D_0, λ = 0: s ∈ [2D, 2m − 4] gives an interval of
  length 2m − 4 − 2D ≥ m − 1. ∎

For 7 ≤ m ≤ 99 these four triples are shown to be full by computer
(`n4_fund.py K`): either the hypothesis of Lemma K holds, or the program
searches the larger family of chains

    a start points (0, s_t), s_t ≥ λ + d;   core (i_1, λ+d), (i_2, λ+1), (i_3, λ);
    b end points (ε_t, 0), ε_t ≥ i_3

over a subset of the pairs (d, λ) (up to 40 per v, with d among the 8 values
closest to √m), all i_1 ≤ i_2 ≤ i_3 and all admissible start and end points,
and checks that for every (u, v) the values of w = Σ i·l obtained are all of
Z/mZ. In fact the hypothesis of Lemma K holds for all four triples from
m = 51 on (`n4_K.log`). (For m = 6 the triple (6, 3, 6) is *not* full, by
brute force: it misses (u, v, w) = (3, 3, 2). For a = (0, 3, 0) every other
triple of cost ≤ 20 has A = 0 or C = 0, hence u = 0 or v = 0; so that element
needs 21 = 3m + 3 letters.)

## 6. The Claim for m ≥ 100

Let a = (a_1, a_2, a_3) and Σ = a_1 + a_2 + a_3. A *boost* of a coordinate
replaces a_c by a_c + m. By Lemmas M and R it is enough to find P ≡ a with
P_1 + P_2 + P_3 ≤ 3m + 2 such that P or its reverse dominates a triple known
to be full.

**I. Σ ≤ 2.** Boost all three: P ≥ (m, m, m), cost ≤ 3m + 2. By (H1) and S1:
1 + 4 ≤ m.

**II. 3 ≤ Σ ≤ m + 2.** Boost two coordinates; cost Σ + 2m ≤ 3m + 2.

- II.1: a_2 ≥ 1 and an end, say a_3, is ≥ 1 (Lemma R). P = (a_1+m, a_2+m, a_3)
  ≥ B1.
- II.2: a_2 ≥ 1, a_1 = a_3 = 0. Then a_2 ≥ 3 and P = (m, a_2, m) ≥ (m, 3, m).
- II.3: a_2 = 0, so a_1 + a_3 ≥ 3. If both are ≥ 1, one of them, say a_3, is
  ≥ 2: P = (a_1+m, m, a_3) ≥ B2. If a_1 = 0 then a_3 ≥ 3: P = (m, m, a_3) ≥ B3.

**III. m + 3 ≤ Σ ≤ 2m + 2.** Boost one coordinate; cost Σ + m ≤ 3m + 2.

*III.A: a_2 ≤ a_1, a_3.* Boost the middle: P = (a_1, a_2 + m, a_3). Let
h ≥ ℓ be the two ends; by Lemma R we apply S1 with A = h, C = ℓ. Note
h + ℓ ≥ m + 3 − a_2 and ℓ ≥ a_2.

- ℓ ≥ 3, a_2 ≤ m/4: h ≥ 3m/8 + 3/2. With j = 6: e_6 ≤ (m+4)/6,
  h − e_6 ≥ 5m/24, r ≤ 5. So k ≥ ⌈(m-1)/3⌉ + 11 suffices, and
  (m+1)/3 + 11 ≤ m.
- ℓ ≥ 3, a_2 > m/4: both ends are > m/4, so ⌈(m-1)/ℓ⌉ ≤ 4 and by (H4)
  k ≥ 21 suffices.
- ℓ ≤ 2: then a_2 ≤ 2 and h ≥ m + 3 − a_2 − ℓ ≥ m − 1, which forces
  h = m − 1, a_2 = ℓ = 2. P or its reverse is (m-1, m+2, 2) = B4.

*III.B: an end is strictly smaller than a_2;* say a_3 = s < a_2 and a_1 ≥ s
(Lemma R). From Σ ≥ m + 3: 2a_1 + a_2 ≥ m + 3 and a_1 + 2a_2 ≥ m + 4.

- B1: a_1 ≥ 3 and a_2 ≥ 6. Boost a_3: the reverse of P is (m+s, a_2, a_1).
  By (H1) and S1 it is full if ⌈(m-1)/a_1⌉ + 4 ≤ a_2, which holds if
  a_1(a_2 − 4) ≥ m − 1. With p = a_1 ≥ 3, q = a_2 − 4 ≥ 2 we have
  2p + q ≥ m − 1 and p + 2q ≥ m − 4; since pq increases in each variable,
  its minimum on this region is on the lower-left boundary, which consists of
  two rays (on which pq increases) and segments of negative slope (on which
  pq is concave); so it is attained at a vertex, (3, m−7), (m−8, 2) or
  ((m+2)/3, (m−7)/3), where pq ≥ m − 1.
- B2: a_1 ≤ 2. Then s ≤ 2 and a_2 ≥ m + 3 − 4, so a_2 = m − 1, a_1 = s = 2.
  Boost a_3: the reverse of P is (m+2, m-1, 2) = B5.
- B3: a_1 ≥ 3 and a_2 ≤ 5. As a_1 ≤ m − 1 we get a_2 + s ≥ 4, and
  a_1 ≥ m + 3 − a_2 − s ≥ m − 6.
  - s ≥ 1: then a_2 ≥ 3 (a_2 = 2 would need s ≥ 2 > a_2 − 1). Boost the
    middle: P = (a_1, a_2 + m, s) ≥ (m-6, m+3, 1) = B6.
  - s = 0: (a_1, a_2) ∈ {(m-1, 4), (m-1, 5), (m-2, 5)}. Boost a_3: the reverse
    of P is (m, a_2, a_1) ≥ (m, 4, m-1) or (m, 5, m-2).

**IV. Σ ≥ 2m + 3.** No boost; P = a, cost ≤ 3m − 3. Every a_c ≥ 5 and any two
of them sum to ≥ m + 4. By Lemma R let A = h ≥ ℓ = C be the ends, k = a_2;
h ≥ (m+4)/2.

- k ≥ 10: by (H3) and S1 it suffices that ⌈(m-1)/ℓ⌉ + 8 ≤ k, i.e.
  ℓ(k − 8) ≥ m − 1. With ℓ ≥ 5, k − 8 ≥ 2, ℓ + (k − 8) ≥ m − 4 the product is
  smallest at a vertex, (5, m−9) or (m−6, 2) (same argument as in III.B),
  where it is ≥ m − 1.
- 7 ≤ k ≤ 9: both ends are ≥ m − 5, so ⌈(m-1)/ℓ⌉ ≤ 2 and by (H2) k ≥ 7
  suffices.
- k = 6: (h, ℓ) = (m-1, m-2) or (m-1, m-1): P ≥ B7.
- k = 5: P = (m-1, 5, m-1). ∎

(`n4_fund.py policy m` takes, for each of the m³ triples a, the triple P chosen
by this case analysis and checks that P or its reverse satisfies the
hypothesis of S1 or of Lemma S, or dominates one of the four triples of
Lemma K′. This tests the choice of P, not the individual inequalities above.
It has been run for m = 60, 61, 100, 101, 128, see `n4_tests.log`.)

## 7. The Claim for 7 ≤ m ≤ 99

`n4_fund.py cover` goes through all a ∈ {0, …, m-1}³ and all P = a + m·t,
t ∈ {0, 1, 2}³, with P_1 + P_2 + P_3 ≤ 3m + 2, and finds one such P for which
P or its reverse satisfies the hypothesis of S1, or of Lemma S, or dominates
one of the four triples of Lemma K′ (verified for these m in §5). This has
been run for 7 ≤ m ≤ 99 (`n4_cover.log`). The program takes the four triples
as given, so this log is to be read together with `n4_K.log`, the output of
`n4_fund.py K` for 7 ≤ m ≤ 120. (The case analysis of §6 uses m ≥ 100 only through Lemma K′;
its other steps need m ≥ 60.)

So the logical structure is: Lemma S and Lemma K are proved by hand for all
m; the computer only evaluates their hypotheses (and, for the four triples
with m < 100, enumerates explicit chains).

## 8. What the program is tested against

`n4_fund.py test` compares, for m = 3, 4 and all triples with
A, k, C ≤ 2m + 1 and A + k + C ≤ 3m + 2, every triple that the program declares full (by Lemma S,
Lemma K, or the family search) with the exact reachable set computed by brute
force over all chains. Independently, breadth-first search (`bfs_directed.py fund 4 2 13`; logs
`check_directed.log` for m ≤ 8 and `bfs_directed_fund_n4.log` for 9 ≤ m ≤ 13)
gives the diameters 8, 12, 16, 17, 21, 23, 26, 29, 32, 35, 38, 41 for m = 2, …, 13.

## 9. Not done

- The positive-root item for n = 4 is treated in `N4_POS.md` (diameter
  3m − 2), using the results of this note.
- n ≥ 5.
- No formal (Lean) proof.
