# n = 4, all positive-root generators: the directed diameter is 3m − 2

**Theorem N4P.** Let P = {I + E_{ij} : 1 ≤ i < j ≤ 4} in U(4, Z/mZ). The
directed diameter of U(4, Z/mZ) with respect to P (words without inverses) is
exactly 3m − 2 for every m ≥ 2.

This is the item "positive, oriented: (n-1)m − 2" of the conjecture in
*CayleyPy Growth* (arXiv:2509.19162v2) for n = 4, and for every m rather than
only for large m.

The proof is computer-assisted and builds on `N4_FUND.md`:

- the lower bound is Theorem D3 of `DIRECTED.md` (hand proof, n = 4, m ≥ 2);
- for 2 ≤ m ≤ 12 the diameter was computed by breadth-first search over the
  whole group (`bfs_directed.py pos 4 2 12`; logs `check_directed.log` for
  m ≤ 8 and `bfs_directed_pos_n4.log` for 9 ≤ m ≤ 12): it is 3m − 2;
- for m ≥ 11 the upper bound follows from full triples (as in `N4_FUND.md`)
  for most residue classes, and from explicit words using the three extra
  generators for the others (§3). The full triples are provided by the hand
  proof of `N4_FUND.md` §6 for m ≥ 100 and by `n4_pos.py main` for
  7 ≤ m ≤ 99.

Written by an AI agent (Claude, run by Javier Prieto). Not peer reviewed.

## 1. Entries of a word

Write x, y, z for I + E_{12}, I + E_{23}, I + E_{34} and p, q, r for I + E_{13},
I + E_{24}, I + E_{14}. By `DIRECTED.md` §2, a word in these six letters
evaluates to the matrix with superdiagonal (#x, #y, #z) and

    u = (1,3) entry = #p + #pairs(x before y),
    v = (2,4) entry = #q + #pairs(y before z),
    w = (1,4) entry = #r + #triples(x, y, z in this order)
                         + #pairs(p before z) + #pairs(x before q),

all mod m. Reversing a word and exchanging x ↔ z and p ↔ q exchanges
a_1 ↔ a_3 and u ↔ v and fixes a_2 and w ("mirror").

An element is given by a = (a_1, a_2, a_3) and (u, v, w), all in
{0, …, m-1}; Σ = a_1 + a_2 + a_3. We must write every element as a word of
length ≤ 3m − 2.

## 2. Residue sums for which full triples suffice

If P = (A, k, C) ≡ a is a full triple (`N4_FUND.md` §1) then the element is a
word in x, y, z of length A + k + C. The case analysis of `N4_FUND.md` §6
produces a full triple of cost

- Σ + 2m when 3 ≤ Σ ≤ m + 2 (case II),
- Σ + m when m + 3 ≤ Σ ≤ 2m + 2 (case III),
- Σ when Σ ≥ 2m + 3 (case IV).

This is ≤ 3m − 2 when 3 ≤ Σ ≤ m − 2, or m + 3 ≤ Σ ≤ 2m − 2, or Σ ≥ 2m + 3.
(For 7 ≤ m ≤ 99, `n4_pos.py main` checks directly that every such a has a
full triple of cost ≤ 3m − 2, using Lemma S, Corollary S1 and the four triples
of Lemma K′, as in `N4_FUND.md` §7; the four triples themselves are verified
in `n4_K.log`. Output: `n4_pos_main.log`.) The case analysis of `N4_FUND.md`
§6 uses its budget 3m + 2 only in the cost lines, so it applies here.

There remain three *bands*: Σ ≤ 2; m − 1 ≤ Σ ≤ m + 2; 2m − 1 ≤ Σ ≤ 2m + 2.

## 3. The bands (m ≥ 11)

We use chains (`N4_FUND.md` §2) for the letters x, y, z, and add letters p, q,
r. A letter p placed so that exactly c letters z come after it adds 1 to u and
c to w; a letter q placed so that exactly d letters x come before it adds 1
to v and d to w; a letter r adds 1 to w. For a chain with k points, i-values
in [0, A] and l-values in [0, C], the sums Σ i_t and Σ l_t can be prescribed
independently, as any integers in [0, kA] and [0, kC].

**Band 2m − 1 ≤ Σ ≤ 2m + 2.** Write Σ = 2m − 1 + δ, 0 ≤ δ ≤ 3. Any two of the
a_c sum to ≥ m, so every a_c ≥ 1, a_1 a_2 ≥ m − 1 and a_2 a_3 ≥ m − 1. By the
mirror symmetry let a_3 ≥ a_1; then a_3 ≥ (m + δ)/2 ≥ δ + 1. Take a chain with
letter counts a (no boost), Σ i_t ≡ u − 1, Σ l_t ≡ v, and let
ω ∈ [0, m-1] be the residue of w − Σ i_t l_t. Add one p with c = min(ω, a_3)
letters z after it, and ω − c letters r. The word has length
Σ + 1 + max(0, ω − a_3) ≤ Σ + m − a_3 ≤ 3m − 2, because a_3 ≥ δ + 1.

**Band m − 1 ≤ Σ ≤ m + 2.** Write Σ = m − 1 + δ.

- (X) a_2 ≥ 1 and a_1 a_2 ≥ 4. Boost a_3: counts (a_1, a_2, a_3 + m). Choose
  n_p ∈ [1, m − 1 − δ] such that the residue of u − n_p lies in [0, a_1 a_2]:
  the residues u − n_p are all residues except u, u + 1, …, u + δ, and
  [0, a_1 a_2] has more than δ + 1 elements (or is everything). Take a chain
  with Σ i_t ≡ u − n_p and Σ l_t ≡ v (possible: a_2(a_3 + m) ≥ m − 1). Add
  n_p letters p, one of them with c ≡ w − Σ i_t l_t letters z after it
  (0 ≤ c ≤ m − 1 < a_3 + m) and the others after all z. Length
  Σ + m + n_p ≤ 3m − 2.
- (X′) a_2 ≥ 1 and a_2 a_3 ≥ 4: mirror image of (X).
- (Y) a_2 = 0. If a_1, a_3 ≥ 1, let a_3 ≥ a_1 (mirror); a_3 ≥ (m − 1 + δ)/2 ≥ δ + 1.
  Boost the middle: counts (a_1, m, a_3); take a chain with Σ i_t ≡ u − 1,
  Σ l_t ≡ v, one p with c = min(ω, a_3) letters z after it and ω − c letters r,
  as in the first band. Length ≤ Σ + m + m − a_3 ≤ 3m − 2.
  If a_1 = 0 then a = (0, 0, m − 1) (as a_3 ≤ m − 1 and Σ ≥ m − 1): use
  z^{m-1}, q^v, p^u and, if u ≥ 1, place one p with exactly w letters z after
  it and the other p after all z (length m − 1 + u + v ≤ 3m − 3); if u = 0 add
  r^w (length m − 1 + v + w ≤ 3m − 3). The case a_3 = 0 is the mirror image.
- (Z) a_2 ≥ 1, a_1 a_2 ≤ 3 and a_2 a_3 ≤ 3. Then a_1, a_3 ≤ 3, so
  a_2 ≥ m − 7 ≥ 4, which forces a_1 = a_3 = 0 and a = (0, m − 1, 0). Boost
  a_1: counts (m, m − 1, 0), a chain with Σ i_t ≡ u (all l_t = 0). If v ≥ 1
  add q^v, one q with exactly w letters x before it and the others before all
  x: length 2m − 1 + v ≤ 3m − 2. If v = 0 add r^w: length 2m − 1 + w ≤ 3m − 2.

**Band Σ ≤ 2.** The *naive word* z^{a_3} y^{a_2} q^v p^u r^w x^{a_1} has no
pair (x before y), (y before z), (p before z) or (x before q), so it equals
the element; its length is Σ + u + v + w ≤ Σ + 3m − 3. This is ≤ 3m − 2 if
Σ ≤ 1, or if Σ = 2 and (u, v, w) ≠ (m-1, m-1, m-1). In the remaining cases
Σ = 2 and u = v = w = m − 1:

- a_1 ≥ 1: the word z^{a_3} y^{a_2} x q^{m-1} p^{m-1} x^{a_1 - 1} (one x moved
  immediately in front of the q, after the z and y): this adds m − 1 to w, so
  the letters r are dropped. Length 2 + 2(m − 1).
- a_3 ≥ 1: mirror image.
- a = (0, 2, 0): the word q^{m-2} y x^{m-1} q y x has m letters x, two y,
  m − 1 letters q; u = m − 1 (the second y has m − 1 letters x before it),
  v = m − 1, w = m − 1 (the last q has m − 1 letters x before it). Length
  2m + 1.

(The cases a = (1, 1, 0) and a = (0, 1, 1) are covered by the first two
items.) ∎

`n4_pos.py bands m` builds, for every element whose a lies in a band, the
word described above as a list of generators, multiplies it out, and checks
its length. This has been run for 11 ≤ m ≤ 16 (`n4_pos_bands.log`). For the
two bands with Σ ≥ m − 1 the program builds the words of this section; for
the band Σ ≤ 2 it uses slight variants (for instance x before only
min(v, w) of the q). The section itself is a hand proof valid for all m ≥ 11
(case (Z) is the only place where m ≥ 11 is used; the conclusion of (Z) holds
from m = 9).

## 4. Summary of what covers which m

| m | lower bound | upper bound |
|---|---|---|
| 2 – 12 | BFS (and Theorem D3) | BFS |
| 11 – 99 | Theorem D3 | §2 by `n4_pos.py main` + §3 |
| ≥ 100 | Theorem D3 | §2 by `N4_FUND.md` §6 + §3 |

## 5. Not done

- n ≥ 5 (the conjectured value (n-1)m − 2 is a proved lower bound, see
  `DIRECTED.md`).
- No formal (Lean) proof.
