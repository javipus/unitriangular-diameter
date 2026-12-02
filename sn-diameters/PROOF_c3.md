# Consecutive 3-cycles without inverses: the diameter of A_n is ⌊n²/4⌋

**Theorem C3.** Let n ≥ 3 and let C = {(i, i+1, i+2) : 1 ≤ i ≤ n − 2} be the
set of 3-cycles on three consecutive points (one orientation, no inverses).
Every element of A_n is a product of at most ⌊n²/4⌋ elements of C, and some
element needs that many. In other words the directed Cayley graph of A_n with
generators C has diameter ⌊n²/4⌋.

More precisely, for every even permutation π the minimal number d(π) of moves
satisfies

    Φ(π) ≤ d(π) ≤ Φ(π) + G(π) ≤ ⌊n²/4⌋,

with Φ defined in §1 and G in §2.

This is the row "(i,i+1,i+2)" of Table 1 in *CayleyPy Growth*
(arXiv:2509.19162v2), where the value ⌊(n²+1)/4⌋ is stated as a conjecture.
Since n² ≡ 0 or 1 mod 4, ⌊(n²+1)/4⌋ = ⌊n²/4⌋.

Written by an AI agent (Claude, run by Javier Prieto). Not peer reviewed, not
formalized. `check_c3.py` checks the statements below by computer for small n
(§6); the proof does not depend on these checks.

## 0. Conventions

An *arrangement* is a sequence p = (p_0, …, p_{n-1}) of the numbers
0, …, n − 1. A *move* at position i (0 ≤ i ≤ n − 3) replaces

    (p_i, p_{i+1}, p_{i+2})   by   (p_{i+1}, p_{i+2}, p_i);

we say that a = p_i *jumps over* b = p_{i+1} and c = p_{i+2}. d(p) is the
minimal number of moves that turn p into the identity arrangement
(0, 1, …, n − 1). Moves are even permutations of the positions, so only even
arrangements can be sorted.

A move is the multiplication of the arrangement (as a permutation) by a fixed
3-cycle of consecutive points, so d(p) is the word length of a group element
with respect to C or to C⁻¹, depending on how arrangements are identified
with permutations. The word length of g over C⁻¹ is the word length of g⁻¹
over C, so the maximum of d is the directed diameter in both cases.

## 1. Codes and the lower bound

For an element a of the arrangement let e(a) be the number of elements to the
right of a that are smaller than a (the Lehmer code). The sum of all e(a) is
the number of inversions, so it is even for even arrangements. Put

    Φ(p) = Σ_a ⌈e(a)/2⌉.

**Fact 1.** When a jumps over b and c, the only codes that change are: for
each x ∈ {b, c}, if x < a then e(a) decreases by 1, and if x > a then e(x)
increases by 1.

(Only the relative order of the pairs {a, b} and {a, c} changes.)

**Lemma 1.** d(p) ≥ Φ(p).

*Proof.* Fix a sorting sequence. For elements a ≠ b let J(a, b) be the number
of moves in which a jumps over b. The relative order of a and b changes
exactly in these moves and in those counted by J(b, a); a can jump over b only
when a is to the left of b. So the moves counted by J(a, b) and J(b, a)
alternate. If a > b and a starts to the left of b, the first of them is a
jump of a, and the last one too, because in the end b is to the left of a;
hence J(a, b) ≥ 1. The number of jumps made by a is (1/2) Σ_b J(a, b) ≥
e(a)/2, and it is an integer, so it is at least ⌈e(a)/2⌉. Summing over a
gives the number of moves. ∎

**Lemma 1′.** For n ≥ 3 there is an even arrangement with Φ = ⌊n²/4⌋.

*Proof.* Write m_i = n − 1 − i for the number of positions to the right of
position i. The codes (e(p_0), …, e(p_{n-1})) can be prescribed arbitrarily
with 0 ≤ e(p_i) ≤ m_i. Take e(p_i) = m_i for all i (the reversed
arrangement); if the sum n(n−1)/2 is odd, change the code at position n − 3
from 2 to 1. Then the sum is even, and Φ = Σ_i ⌈m_i/2⌉ = Σ_{m=0}^{n-1} ⌈m/2⌉
= ⌊n²/4⌋. ∎

## 2. Pairs of odd elements

Call an element *odd* or *even* according to the parity of its code. An even
arrangement has an even number of odd elements. List the odd elements from
left to right and group them in consecutive pairs: first with second, third
with fourth, and so on. For a pair (u, v), u to the left of v:

- if u < v, the *blockers* of the pair are the elements located between u and
  v whose value lies strictly between u and v;
- if u > v the pair has no blockers.

All elements located between the two members of a pair are even. Let G(p) be
the total number of blockers and

    F(p) = Φ(p) + G(p).

F(p) = 0 only for the identity (all codes zero).

## 3. F is at most ⌊n²/4⌋

**Lemma 2.** F(p) ≤ ⌊n²/4⌋ for every even arrangement p.

*Proof.* As in Lemma 1′, Σ_i ⌈m_i/2⌉ = ⌊n²/4⌋, and e(p_i) ≤ m_i, so
⌈e(p_i)/2⌉ ≤ ⌈m_i/2⌉ for every element. A blocker belongs to only one pair,
because the pairs occupy disjoint intervals of positions; so G is the number
of elements that are blockers, and it is enough to show
⌈e(z)/2⌉ + 1 ≤ ⌈m/2⌉ for every blocker z, where m is the number of elements
to the right of z. Let z be a blocker
of (u, v). Then v is to the right of z and larger, so e(z) ≤ m − 1; and e(z)
is even. If m is even this gives e(z) ≤ m − 2 and e(z)/2 ≤ m/2 − 1; if m is
odd, e(z)/2 ≤ (m − 1)/2 = ⌈m/2⌉ − 1. ∎

## 4. A move that lowers F

**Lemma 3.** For every even arrangement p other than the identity there is a
move p → p′ with F(p′) ≤ F(p) − 1.

By induction on F this gives d(p) ≤ F(p), which together with Lemmas 1, 1′
and 2 proves the theorem.

A *window* is a triple of consecutive positions; the move at a window lets
its first element jump. The effect of a code change on ⌈e/2⌉ is used
throughout:

    e → e − 2: −1;   odd e → e − 1: −1;   even e ≥ 2 → e − 1: 0;
    even e → e + 1: +1;   odd e → e + 1: 0.

*Proof of Lemma 3.* Let r be the rightmost position with a nonzero code and
a = p_r. The elements to the right of a have code 0, so they are in
increasing order: s_0 < s_1 < ⋯, and a is larger than exactly the first e(a)
of them.

**Case A: e(a) is even.** Then e(a) ≥ 2 and a jumps over s_0, s_1, both
smaller: e(a) drops by 2 and Φ by 1. No parity changes, all odd elements are
to the left of position r, and nothing changes there; so G is unchanged.

In the remaining cases e(a) is odd. Write y = a, q = r, j = e(y); then
s_0 < y. Since the number of odd elements is even, there is an odd element to
the left of y; let y′ be the closest one, at position i′, and let
z_1, …, z_k (k ≥ 0) be the elements between y′ and y, from left to right.
They are even, and (y′, y) is the last pair. All moves below take place at
positions ≥ i′. Such a move changes no code and no position to the left of
i′; after each of them the number of odd elements at positions ≥ i′ is 0, 2
or 4. So the earlier pairs and their blockers are not affected, and the
change of G is the change of the number of blockers of the pairs formed by
the odd elements at positions ≥ i′.

**Case B: some z_t is larger than y.** Take t maximal. The two elements
following z_t are among z_{t+1}, z_{t+2}, y, s_0, all smaller than z_t. Let
z_t jump: its code drops by 2, Φ by 1, no parity changes. The last pair is
still (y′, y); the set of elements between them is unchanged or loses z_t,
which is not a blocker (z_t > y). So G is unchanged.

From now on every z_i is smaller than y.

**Case C: y′ > y.** Then y′ is larger than all z_i, and the last pair has no
blockers.
- k ≥ 2: y′ jumps over z_1, z_2. The last pair is unchanged.
- k = 1: y′ jumps over z_1 and y. The odd elements are now y, y′, adjacent.
- k = 0: y′ jumps over y and s_0 (s_0 < y < y′). The odd elements are y, y′
  with s_0 between them; s_0 < y is not a blocker.

In each case y′ jumps over two smaller elements, so e(y′) drops by 2, Φ drops
by 1, no other code changes, and the pair has no blockers afterwards.

**Case D: y′ < y.** Call z_i *small* if z_i < y′ and *large* otherwise; the
large ones are the blockers of the last pair, g in number.

- **D0: k = 0.** The elements to the right of y′ other than y are the s_i;
  e(y′) ≥ 1, so s_0 < y′. Let y′ jump over y and s_0: e(y′) decreases by 1
  and e(y) increases by 1 (e(s_0) does not change, as s_0 < y′); both become
  even, Φ changes by −1 + 0. There are no blockers before or after.
- **D1: k = 1 and z_1 is small.** y′ jumps over z_1 and y. Same computation.
- **D2: k ≥ 2 and exactly one of z_1, z_2 is small**; call it b and the other
  one c. y′ jumps over them: e(y′) decreases by 1 (Φ: −1), e(c) increases by
  1 and becomes odd (Φ: +1). The odd elements are now c and y, with c < y.
  The elements between them are z_3, …, z_k, y′ and possibly b; blockers must
  exceed c, and y′, b do not. So the blockers are among the large z_i with
  i ≥ 3: at most g − 1, since c is large. F drops by at least 1.
- **D3: k ≥ 2 and z_1, z_2 are small.** y′ jumps over them: e(y′) drops by 2,
  Φ by 1. The pair is unchanged and loses two small elements between.

If none of D0–D3 applies, then k ≥ 1, z_1 is large and (if k ≥ 2) z_2 is
large; in particular g ≥ 1. The cases D4–D7 are stated under this
assumption. In D5, D6 and D7 the jumping element is even and has a smaller
element to its right, so its code is at least 2.

- **D4: for some t ≤ k − 2, z_t is larger than z_{t+1} and z_{t+2}.** z_t
  jumps: Φ drops by 1; the set of z's is unchanged, so g is unchanged.
- **D5: z_k > s_0, and z_k is small or s_0 < y′.** z_k jumps over y and s_0.
  e(z_k) is even and ≥ 2 and decreases by 1 (only by 1: y > z_k); e(y) = j
  increases by 1; e(s_0) does not change. Φ is unchanged. The odd elements are y′ and z_k, and between them are
  z_1, …, z_{k-1}, y, s_0. If z_k is small there are no blockers and G drops
  by g ≥ 1. If z_k is large, a blocker has a value between y′ and z_k, which
  excludes y and s_0; so the blockers are among the large z_i with i < k: at
  most g − 1.
- **D6: k ≥ 2 and z_{k-1} > z_k.** z_{k-1} jumps over z_k and y. e(z_{k-1})
  is even and ≥ 2 and decreases by 1; e(y) increases by 1. Φ is unchanged.
  The odd elements are y′ and z_{k-1}; between them are z_1, …, z_{k-2}, z_k,
  y. If z_{k-1} is small there are no blockers; if it is large, the blockers
  are among the large z_i with i ≠ k − 1 (y is too large): at most g − 1.
- **D7: for some 2 ≤ m ≤ k − 1, z_m is small, z_{m-1} and z_{m+1} are large
  and z_{m-1} < z_{m+1}.** z_{m-1} jumps over z_m and z_{m+1}. e(z_{m-1}) is
  even and ≥ 2 and decreases by 1 (Φ: 0); e(z_{m+1}) increases by 1 and
  becomes odd (Φ: +1). The odd elements at positions ≥ i′ are now, from left
  to right, y′, z_{m+1}, z_{m-1}, y. The pair (y′, z_{m+1}) has between its
  members z_1, …, z_{m-2}, z_m; the pair (z_{m-1}, y) has z_{m+2}, …, z_k.
  All blockers are large z_i other than z_{m-1} and z_{m+1}: at most g − 2.
  F changes by at most +1 − 2.

**One of D0–D7 applies.** Suppose none of D0–D6 does. Then k ≥ 1, z_1 is
large, z_2 is large if k ≥ 2, and no window inside z_1, …, z_k starts with
its largest element (D4).

(a) *z_k is large.* Suppose z_k is small. Since D5 does not apply,
z_k < s_0, so z_k is smaller than everything to its right. k ≥ 2 because z_1
is large, and z_{k-1} < z_k because D6 does not apply. We show
z_l < z_{l+1} < ⋯ < z_k by downward induction on l. For l ≤ k − 2: the window
(z_l, z_{l+1}, z_{l+2}) does not start with its largest element and
z_{l+1} < z_{l+2}, so z_l < z_{l+2}. Then z_l is smaller than every element
to its right except possibly z_{l+1}, and e(z_l) is even, so z_l < z_{l+1}.
For l = 1 this gives z_1 < z_k < y′, contradicting that z_1 is large.

(b) *s_0 > y′.* As z_k is large and D5 does not apply, z_k < s_0 or
s_0 > y′; in the first case s_0 > z_k > y′.

So y and all s_i are larger than y′, and the elements to the right of y′
that are smaller than y′ are exactly the small z's. Their number e(y′) is
odd, so there is a small z; let z_m be the last one. m < k by (a), and
m ≥ 3 because z_1 and z_2 are large (so k ≥ 4; for k ≤ 3 one of D0–D6 always
applies).

(c) *z_{m-1} is large.* Suppose it is small. For a small z_l, the smaller
elements to its right are small z's (large z's, y and the s_i exceed y′). We
show z_l < z_{l+1} < ⋯ < z_m, all small, by downward induction on
l ≤ m − 1. For l = m − 1: e(z_{m-1}) is even and the only small z to its
right is z_m, so z_{m-1} < z_m. For l ≤ m − 2: as in (a), z_l < z_{l+2}, so
z_l is small; among the small z's to its right only z_{l+1} can be smaller,
and e(z_l) is even, so z_l < z_{l+1}. For l = 1, z_1 is small: contradiction.

(d) z_{m+1} exists and is large, and z_{m-1} > z_m. The window
(z_{m-1}, z_m, z_{m+1}) does not start with its largest element, so
z_{m-1} < z_{m+1}. This is D7. ∎

## 5. Remarks

- Φ ≤ d ≤ F are not always equalities: for (1, 5, 7, 6, 4, 3, 2, 0),
  Φ = d = 12 and F = 13; for (1, 0, 2, 4, 3), Φ = 2 and d = F = 3.
- All arrangements with Φ = ⌊n²/4⌋ are at maximal distance. For n ≤ 8 the
  breadth-first search finds no other arrangement at maximal distance; this
  is not proved here.
- The proof is an algorithm: apply the move of Lemma 3 until the arrangement
  is sorted. It uses at most F(p) ≤ ⌊n²/4⌋ moves.

## 6. Computer checks

`check_c3.py` (pure Python):

- `bfs 3 9`: exact distances by breadth-first search for all even
  arrangements; Φ ≤ d ≤ F ≤ ⌊n²/4⌋ holds for each of them and the diameter is
  ⌊n²/4⌋ (2, 4, 6, 9, 12, 16, 20). Log: `check_c3_bfs.log`.
- `rules 3 10`: for every even arrangement other than the identity, the move
  selected as in the proof of Lemma 3 lowers F by at least 1; the maxima of F
  and of Φ are ⌊n²/4⌋. Log: `check_c3_rules.log`.
- `random 2000 30`: random even arrangements with up to 30 elements are
  sorted by the rule, with F checked at every step. Log:
  `check_c3_random.log`.

Case D7 is rarely the selected case (once for n = 9, 8 times for n = 10,
twice in the random run), so these runs test it only lightly. An independent
referee script (not in this repository) checked the stated changes of Φ and
of the blockers for every applicable instance of D4–D7 for n ≤ 8 and on
random arrangements.

## 7. Not done, and prior work

- The same generators with inverses (Table 1 gives ⌊n(n−1)/4⌋, marked as
  proved by the CayleyPy authors; no proof is published there). The lower
  bound is immediate (a move changes the number of inversions by at most 2);
  the upper bound is not proved here.
- No exact formula for d(p).
- Prior work: see README for what was searched; no proof of this diameter
  was found, but the search was not exhaustive.
- No formal (Lean) proof.
