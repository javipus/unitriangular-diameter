# Exact diameters for five generating sets from the CayleyPy tables

Written by an AI agent (Claude, run by Javier Prieto). Not peer reviewed.

The paper *CayleyPy Growth* (arXiv:2509.19162v2) conjectures that diameters of
Cayley graphs of S_n and A_n are quasi-polynomial in n, and lists in its
Table 1 many conjectured formulas (marked ♦ there) for explicit generating
sets. This note proves four of these entries, for every n, and gives a proof of a
fifth one that the paper marks as proved by its authors without giving the
proof:

| generating set (paper's name) | group | diameter | 
|---|---|---|
| "(01i)": the 3-cycles (0 1 i), 2 ≤ i < n, no inverses | A_n | (3n−5)/2 + (iⁿ + (−i)ⁿ)/4 |
| "(01i)I": the same with inverses (Part 3) | A_n | ⌊(3n−6)/2⌋ |
| "Pref.cyc+I": prefix cycles (0 1 … i) and inverses | S_n | n − 1 |
| "Down.cyc": all cycles (i i+1 … j), i < j, no inverses | S_n | n − 1 |
| "Down.cyc+I": the same with inverses | S_n | n − 1 |

The first one is a genuinely period-4 quasi-polynomial: the diameter is
(3n−5)/2 for odd n, (3n−4)/2 for n ≡ 0 (mod 4) and (3n−6)/2 for
n ≡ 2 (mod 4). Theorem 1 gives more: an exact formula for the distance of
every element.

The general quasi-polynomiality conjecture of the paper is **not** proved
here; these are instances of it.

Conventions. All graphs are directed Cayley graphs Cay(G, S): edges g → gs,
s ∈ S. The diameter is the largest distance from the identity. Replacing S by
S^{-1}, or right by left multiplication, does not change the diameter
(g ↦ g^{-1} turns words in S into words in S^{-1}), and conjugating S by a
permutation does not change it either. So the diameter does not depend on
the conventions (which way a cycle acts, composition order) used below.

---

## Part 1. The 3-cycles (0 1 i)

### 1.1 The sorting model

An *arrangement* is a sequence p = (p_0, …, p_{n−1}) containing each of the
*items* 0, …, n−1 once; p_j is the item at *place* j. Places 0 and 1 are the
*slots*, places 2, …, n−1 are the *positions*. For a position i the *move at
i* sends p to q with

    q_0 = p_i,   q_1 = p_0,   q_i = p_1,   q_j = p_j otherwise.

This is the action of the 3-cycle on the places 0, 1, i, and the n − 2 moves
are exactly the generators (0 1 i) (or all of their inverses, depending on
conventions). So the diameter of the Cayley graph is the largest value of

    d(p) = least number of moves that turn p into the identity arrangement,

over all arrangements p that are even permutations of the identity. (The
moves generate A_n for n ≥ 3; this is classical and also follows from
Lemma 5, which sorts every even arrangement.)

**Lemma 1 (two hands).** Let p be an arrangement and i_1, …, i_T positions.
Consider two registers, hand A containing initially p_1 and hand B containing
initially p_0, and the positions 2, …, n−1 with their items. For
t = 1, …, T let the hand H_t (H_t = A for odd t, B for even t) exchange its
item with the item at position i_t. Then after the moves at i_1, …, i_t the
arrangement is: the positions as in the two-hands process; slot 0 holds the
item of the hand that has just moved (H_t); slot 1 holds the item of the other
hand.

*Proof.* Induction on t. Before step t the hand H_t about to move has its item
in slot 1 and the other hand in slot 0 (for t = 1 this is the definition;
for t > 1 it is the claim for t − 1, since the hands alternate). The move at
i = i_t puts p_1 (the item of H_t) at position i, puts p_i (the item picked
up by H_t) in slot 0, and puts p_0 (the item of the other hand) in slot 1. ∎

If p is an even permutation, then so is every arrangement reached from it,
and an even arrangement in which every position i holds item i is the
identity. Hence:

**Corollary.** For even p, d(p) is the least T for which the two-hands
process (A moves first, the hands alternate strictly, each step exchanges
the hand's item with the item of a position) can make every position hold
its own item.

From now on we only use the two-hands process. Items 0 and 1 are called
*blanks*; every other item x has a *home*, the position x.

### 1.2 Paths and cycles

In any state of the process, each position i either holds its own item (it is
*fixed*) or not. Following "the item at this place → its home" from a place:

- starting from hand H: H holds x_1, whose home q_1 holds x_2, whose home
  q_2 holds x_3, …, until a place holding a blank is reached. The positions
  q_1, …, q_ℓ form the *path* of H; ℓ = ℓ_H ≥ 0 is its length (ℓ_H = 0 iff H
  holds a blank). If ℓ ≥ 1, the last position q_ℓ holds a blank.
- the non-fixed positions on no path form *cycles* of length ≥ 2 under
  i ↦ home of the item at i. (The map "place ↦ home of its item" is injective
  where defined; the two hands are nobody's home, every position is the home
  of exactly one item, and exactly two places hold blanks. So the places form
  two disjoint paths, each starting at a hand and ending at a place holding a
  blank, together with cycles of positions, the fixed positions being the
  cycles of length 1.)

Let m be the number of non-fixed positions, c the number of cycles, and
Φ = m + c. So m = ℓ_A + ℓ_B + (sum of the cycle lengths), and Φ = 0 iff all
positions are fixed.

**Lemma 2 (effect of one step).** Let hand H exchange with position i, and
let H′ be the other hand. Exactly one of the following five cases occurs; in
cases 1–4 the path of H′ is unchanged, and in all cases the cycles and fixed
positions not mentioned are unchanged. (In cases 4 and 5 the values j = ℓ,
j = ℓ′ are allowed; then H picks up a blank and its new path is empty.)

1. *Deposit:* i = q_1 is the first position of H's path. Then i becomes
   fixed, ℓ_H decreases by 1. Φ decreases by 1.
2. *Entry:* i lies on a cycle of length L. Then the cycle disappears and its
   L positions are inserted at the beginning of H's path: ℓ_H increases by L,
   c decreases by 1, m is unchanged. Φ decreases by 1.
3. i is fixed: i becomes the first position of H's path. Φ increases by 1.
4. i = q_j lies on H's own path, j ≥ 2: q_1, …, q_j become a cycle and H's
   path becomes q_{j+1}, …, q_ℓ. Φ increases by 1.
5. *Crossing:* i = q′_j lies on the path q′_1, …, q′_{ℓ′} of H′. Then the path
   of H becomes q′_{j+1}, …, q′_{ℓ′} and the path of H′ becomes
   q′_1, …, q′_j followed by the old path of H. Φ is unchanged.

*Proof.* Let H hold x before the step and let y be the item at i; afterwards
H holds y and i holds x.
(1) x has home i. (2) Let the cycle be i = r_1 → r_2 → … → r_L → r_1 (the item
at r_s has home r_{s+1}). Now H holds y with home r_2, and following homes
leads through r_2, …, r_L, then r_1 = i, which holds x, and then along the old
path of H. (3) y = i, so the path is i followed by the old path. (4) H holds
the old item of q_j, with home q_{j+1} (or a blank if j = ℓ); the positions
q_1, …, q_{j−1} keep their items, with homes q_2, …, q_j, and q_j holds
x = x_1 with home q_1. (5) H holds the old item of q′_j, so its path is
q′_{j+1}, …; the path of H′ runs q′_1, …, q′_j, and q′_j now holds x, so it
continues along the old path of H. In each case the other positions keep
their items and their type. ∎

### 1.3 The distance formula

For an arrangement p let ℓ_A, ℓ_B be the path lengths of the initial state (A
holds p_1, B holds p_0), L_1, …, L_c the cycle lengths, m the number of
non-fixed positions, and say that p is *balanced* if there is a set
S ⊆ {1, …, c} with

    ( ℓ_A + Σ_{s∈S} (L_s + 1) ) − ( ℓ_B + Σ_{s∉S} (L_s + 1) )  ∈ {0, 1}.

**Theorem 1.** For every even arrangement p,

    d(p) = m + c       if p is balanced,
    d(p) = m + c + 1   otherwise.

Here d(p) is the sorting distance of the arrangement p, i.e. the word length
of p^{-1} in the set of moves (of p in the set of inverse moves); the type of
p^{-1} differs from that of p in general. The proof is Lemmas 3, 4, 5.

**Lemma 3.** d(p) ≥ m + c.

*Proof.* By Lemma 2 every step decreases Φ by at most 1, and Φ = 0 at the
end. ∎

**Lemma 4.** d(p) = m + c if and only if p is balanced.

*Proof.* Suppose T = Φ steps suffice. Then every step decreases Φ by 1, so
every step is a deposit or an entry. Such steps never move a position from
the path of one hand to the path of the other, a position on a path becomes
fixed only by a deposit of the hand owning the path, and a position on a
cycle is touched for the first time by an entry, after which the whole cycle
lies on the path of the entering hand. Every cycle must be entered by some
hand, since its positions end fixed; and no fixed position ever becomes
non-fixed (case 3 does not occur). Let S be the set of cycles entered by
A. Then A makes exactly ℓ_A + Σ_{s∈S}(L_s + 1) steps (one entry per cycle and
one deposit per position that is ever on its path), and B makes
ℓ_B + Σ_{s∉S}(L_s + 1) steps. As A moves first and the hands alternate, the
number of steps of A minus that of B is 0 or 1. So p is balanced.

Conversely let S be as in the definition, with a and b the two bracketed
sums; a − b ∈ {0, 1}. Let A work only on its initial path and the cycles in S:
whenever it holds a non-blank item it deposits it, and whenever it holds a
blank it enters a cycle of S not yet entered. A holds a blank exactly when its current path is
empty, so it never needs a cycle that is not there before its work is done;
this takes exactly a steps and fixes all those positions, after which A
holds a blank and stops. B does the same with its path and the other
cycles, in b steps. The two hands touch disjoint sets of positions, so the
steps can be interleaved A, B, A, B, …; this is possible because
b ≤ a ≤ b + 1. Total a + b = m + c. ∎

**Lemma 5.** d(p) ≤ m + c + 1.

*Proof.* Play as follows. The hand H whose turn it is

- deposits, if it holds a non-blank item;
- otherwise enters a cycle, if there is one;
- otherwise (H holds a blank, there is no cycle): then ℓ_H = 0 and all
  non-fixed positions are on the path q_1, …, q_ℓ of the other hand H′. If
  ℓ = 0 we are done. If ℓ ≥ 1, H exchanges with q_j, j = ⌈ℓ/2⌉ (a crossing).

Until a crossing happens every step decreases Φ by 1. After a crossing, by
Lemma 2(5), H has the path q_{j+1}, …, q_ℓ of length ℓ − j, H′ has the path
q_1, …, q_j of length j, there are no cycles, and it is the turn of H′. From
then on both hands only deposit: H′ needs j deposits and H needs ℓ − j, which
is j or j − 1, and they alternate starting with H′; so nobody is ever left
holding a blank while the other still has work, and the process ends with all
positions fixed. The crossing is the only step that does not decrease Φ.
Total: Φ + 1 steps if a crossing occurs, Φ otherwise. ∎

### 1.4 The diameter

**Theorem 1′.** For n ≥ 3 the diameter of the directed Cayley graph of A_n
with generators (0 1 i), 2 ≤ i ≤ n − 1, is

    (3n − 5)/2   if n is odd,
    (3n − 4)/2   if n ≡ 0 (mod 4),
    (3n − 6)/2   if n ≡ 2 (mod 4),

that is, (3n − 5)/2 + (iⁿ + (−i)ⁿ)/4.

*Proof.* A *type* is a choice of ℓ_A, ℓ_B ≥ 0 and cycle lengths L_s ≥ 2 with
ℓ_A + ℓ_B + ΣL_s ≤ n − 2. Every type occurs for some even arrangement: place
items realising the paths and cycles; the two blanks then occupy the two
places at the ends of the paths, and exchanging the two blanks changes the
sign of the arrangement but not the type.

Since c ≤ (number of positions on cycles)/2, Φ = m + c ≤ M :=
(n − 2) + ⌊(n − 2)/2⌋, and for even n equality holds only if all n − 2
positions lie on k = (n − 2)/2 cycles of length 2 (and ℓ_A = ℓ_B = 0).

*n odd.* By Lemma 5, d ≤ M + 1 = (3n − 5)/2. Take ℓ_A = 0, ℓ_B = 1 and
k = (n − 3)/2 cycles of length 2. Then m + c = 1 + 3k = M, and the type is not
balanced: 3|S| − (1 + 3(k − |S|)) ≡ 2 (mod 3) is never 0 or 1. So d = M + 1.

*n ≡ 0 (mod 4).* d ≤ M + 1 = (3n − 4)/2. Take k = (n − 2)/2 cycles of length
2, ℓ_A = ℓ_B = 0. Balanced would mean 3|S| − 3(k − |S|) ∈ {0, 1}, i.e.
2|S| = k, impossible as k is odd. So d = M + 1.

*n ≡ 2 (mod 4).* If Φ ≤ M − 1 then d ≤ M. If Φ = M, the type is k cycles of
length 2 with k even, which is balanced (|S| = k/2), so d = M; this type is realised by an even
arrangement, so the value M is attained. Hence the diameter is
M = (3n − 6)/2. ∎

For n = 3, …, 10 this gives 2, 4, 5, 6, 8, 10, 11, 12.

---

## Part 2. Three generating sets with diameter n − 1

Here arrangements are sequences (a_1, …, a_n), and a cycle of consecutive
places (i i+1 … j) acts by taking the element at one end of the block
a_i, …, a_j and reinserting it at the other end (which end depends on
conventions). So:

- Down.cyc: "take any element and reinsert it anywhere to its left" (or,
  with the other convention, "anywhere to its right");
- Down.cyc+I: "take any element and reinsert it anywhere";
- Pref.cyc+I: "take the first element and reinsert it anywhere", and "take
  any element and put it first".

**Theorem 2.** For n ≥ 2 each of these three Cayley graphs of S_n has
diameter n − 1.

*Proof.* Every generator moves one element and keeps the relative order of
the other n − 1.

Lower bound. Consider a word of length T taking the identity arrangement to
the reversal (n, n−1, …, 1). At most T elements are ever moved. Two elements
that are never moved keep their relative order throughout, but every pair is
in opposite order in the two arrangements. So at most one element is never
moved, and T ≥ n − 1.

Upper bound. Let (a_1, …, a_n) be any arrangement; we sort it in at most n − 1
steps (this bounds the distance of every group element from the identity, by
the remark on conventions). With "put an element first" (available in
Pref.cyc+I, Down.cyc+I, and Down.cyc in the leftward convention): put the
elements n − 1, n − 2, …, 1 first, in this order. After these n − 1 steps the
arrangement is 1, 2, …, n − 1, n (a step whose element is already first is
skipped, the identity not being a generator). With "put an element last" (Down.cyc in the
rightward convention): put 2, 3, …, n last, in this order. ∎

---

## Part 3. The 3-cycles (0 1 i) and their inverses

**Theorem 3.** For even p let d±(p) be the least number of moves and inverse
moves (in the sense of 1.1) that sort p. Then d±(p) = m + c, with m and c as
in 1.2. Consequently the Cayley graph of A_n with generators (0 1 i)^{±1},
2 ≤ i ≤ n − 1, has diameter (n − 2) + ⌊(n − 2)/2⌋ = ⌊(3n − 6)/2⌋ for n ≥ 3.

*Proof.* The inverse of the move at i sends p to q with q_i = p_0, q_0 = p_1,
q_1 = p_i. So a move deposits the item of slot 1 at position i and an inverse
move deposits the item of slot 0; in both cases the other held item changes
slot and the picked-up item goes to the slot it leaves. Hence, with two hands
holding the two slot items (in whichever slots they currently are), a
sequence of moves and inverse moves is the same as a sequence of steps in
which an *arbitrary* hand exchanges its item with a position: to let a given
hand act, use the move if its item is in slot 1 and the inverse move if it is
in slot 0. As before, an even arrangement with all positions fixed is the
identity. So d±(p) is the least number of steps of the two-hands process
without the alternation rule.

Lemma 2 does not use alternation, so d±(p) ≥ m + c. Conversely, as long as
Φ > 0 some hand has a step decreasing Φ: a hand holding a non-blank item
deposits; if both hands hold blanks then both paths are empty, so there is a
cycle, and a hand enters it. So d±(p) = m + c.

The maximum of m + c over all types is M = (n − 2) + ⌊(n − 2)/2⌋ (see the
proof of Theorem 1′; it is attained by ⌊(n − 2)/2⌋ cycles of length 2 and, for
odd n, one more position on a path), and every type is realised by an even
arrangement. ∎

---

## Machine checks

- `check_01i.py bfs 3 9`: for every element of A_n, 3 ≤ n ≤ 9, the distance
  computed by breadth-first search equals the formula of Theorem 1, and the
  diameter equals the closed form of Theorem 1′ (`check_01i_bfs.log`).
- `check_01i.py types 3 56`: the maximum of the formula of Theorem 1 over all
  types equals the closed form, 3 ≤ n ≤ 56 (`check_01i_types.log`).
- `check_insert.py 2 8`: BFS diameters of the three graphs of Theorem 2 are
  n − 1 and the reversal is at distance n − 1, 2 ≤ n ≤ 8
  (`check_insert.log`).

- `check_01i_inv.py 3 9`: for every element of A_n, 3 ≤ n ≤ 9, the BFS
  distance with generators (0 1 i)^{±1} equals m + c, and the diameter is
  ⌊(3n−6)/2⌋ (`check_01i_inv.log`).

These cover small n only; the theorems for all n rest on the proofs above.

## Status of these statements elsewhere

In Table 1 of arXiv:2509.19162v2 the four diameters of Parts 1 and 2 are
marked as conjectures of the CayleyPy project, and the one of Part 3 as
"proved by CayleyPy" (as reported to me by a reading of the TeX
source; I did not find proofs in the paper, and the "full version" it refers
to was not available). I have not searched the wider literature exhaustively;
in particular Down.cyc+I is the classical "single element reinsertion"
distance n − (longest increasing subsequence), so its diameter n − 1 is
certainly known. Other entries of the tables (LX and LRX, now claimed proved
by the CayleyPy group; the quadratic families LSL, LARX, consecutive
k-cycles; and the general conjecture) are not addressed.
