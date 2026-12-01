# The diameter of U(n, Z/mZ) is (n-1)·⌊m/2⌋ for all large m

This note proves the two undirected cases of the conjecture on unitriangular
groups in *CayleyPy Growth* (arXiv:2509.19162v2, subsection "Bounds on the
diameters of unitriangular groups"), for every n, with an explicit threshold.

Written by an AI agent (Claude, run by Javier Prieto). Not peer reviewed.

## 1. Statement

Let m ≥ 2, n ≥ 2, and let U = U(n, Z/mZ) be the group of n×n upper
unitriangular matrices over Z/mZ. Write E_{ij} for the matrix unit,
x_i = I + E_{i,i+1} for 1 ≤ i ≤ n-1, and

- S = { x_i, x_i^{-1} : 1 ≤ i ≤ n-1 } ("fundamental roots", undirected),
- S' = { I ± E_{ij} : 1 ≤ i < j ≤ n } ("positive roots", undirected).

The diameter diam(U, T) is the largest word length of an element of U with
respect to a generating set T.

**Conjecture (CayleyPy Growth).** For m large enough depending on n,
diam(U, S) = (n-1)⌊m/2⌋ and diam(U, S') = (n-1)⌊m/2⌋. (The same conjecture
has two further items about directed Cayley graphs; they are not treated
here, see §7.)

**Theorem 1.** Let n ≥ 3 and m ≥ 2, and let N = N(n, m) be the integer
defined in §4 (the largest number of copies of one generator used by the
gadget word). If 2N ≤ ⌊m/2⌋, then

    diam(U, S) = diam(U, S') = (n-1)⌊m/2⌋.

**Corollary.** The conclusion of Theorem 1 holds whenever m ≥ 100·4^n.

**Theorem 2 (n = 3, every m).** diam(U(3, Z/mZ), S) = 2⌊m/2⌋ if and only if
m ≥ 8. For m = 2, …, 7 the diameter is 4, 4, 6, 6, 8, 8.

For n = 2 the group is Z/mZ and the diameter is ⌊m/2⌋ for every m.

## 2. Notation and two facts about the filtration

For k ≥ 1 let γ_k be the set of g ∈ U with g_{rc} = 0 whenever 0 < c - r < k.
So γ_1 = U and γ_n = {I}. For g ∈ γ_k let λ_k(g) ∈ (Z/mZ)^{n-k} be the vector
of entries (g_{i,i+k})_{1 ≤ i ≤ n-k}. Call a matrix *of span ≥ k* if its
entries (r, c) vanish unless c - r ≥ k; a product of matrices of span ≥ k
and ≥ l has span ≥ k + l.

**(F1)** γ_k is a normal subgroup of U; λ_k : γ_k → (Z/mZ)^{n-k} is a group
homomorphism with kernel γ_{k+1}; and λ_k(g u g^{-1}) = λ_k(u) for u ∈ γ_k,
g ∈ U.

*Proof.* Write u = I + A, u' = I + A' with A, A' of span ≥ k. Then
uu' = I + A + A' + AA' and AA' has span ≥ 2k > k, and
u^{-1} = I - A + A² - …, so γ_k is a subgroup and λ_k is additive. For
g = I + T (T of span ≥ 1), g u g^{-1} = I + gAg^{-1} and gAg^{-1} - A is a
sum of products containing A and at least one factor of span ≥ 1, so it has
span ≥ k + 1. This shows that γ_k is normal and that λ_k is invariant under
conjugation; the kernel of λ_k is γ_{k+1} by definition. ∎

**(F2)** For u ∈ γ_k and v ∈ U, the commutator [u, v] = u v u^{-1} v^{-1}
lies in γ_{k+1}, and for 1 ≤ l ≤ n-k-1

    λ_{k+1}([u, v])_l = u_{l,l+k} · v_{l+k,l+k+1} − v_{l,l+1} · u_{l+1,l+k+1}.

*Proof.* With u = I + A, v = I + T we have [u, v] = I + (AT − TA)u^{-1}v^{-1}.
AT − TA has span ≥ k + 1 and multiplying by u^{-1}v^{-1} = I + (span ≥ 1)
changes only entries of span ≥ k + 2. The (l, l+k+1) entry of AT − TA is
A_{l,l+k}T_{l+k,l+k+1} − T_{l,l+1}A_{l+1,l+k+1}. ∎

Note that g ↦ λ_1(g) = (g_{i,i+1})_i is a homomorphism U → (Z/mZ)^{n-1}, and
for a word in the x_i^{±1} the entry g_{i,i+1} is the exponent sum of x_i.

## 3. Lower bound

**Lemma 1.** For every m, n: diam(U, S) ≥ diam(U, S') ≥ (n-1)⌊m/2⌋.

*Proof.* S ⊂ S' gives the first inequality. Under λ_1 a generator I ± E_{i,i+1}
changes one coordinate by ±1 and a generator I ± E_{ij} with j > i+1 maps to 0.
Since ⌊m/2⌋ ≤ m − ⌊m/2⌋, the residue ⌊m/2⌋ is at distance ⌊m/2⌋ from 0 in the
cycle Z/mZ. So an element g with g_{i,i+1} = ⌊m/2⌋ for all i needs at least
⌊m/2⌋ generators I ± E_{i,i+1} for each i. ∎

(This is the observation already made in the CayleyPy paper.)

## 4. Gadgets

A *positive word* is a word in the x_i (no inverses).

**Lemma 2 (blocks, layer 2).** Let 1 ≤ i ≤ n-2 and z = I + E_{i,i+2}. Every
positive word w consisting of p letters x_i and q letters x_{i+1} equals
z^v · x_{i+1}^q x_i^p, where v is the number of pairs (a letter x_i, a later
letter x_{i+1}) in w. For every 0 ≤ v ≤ pq there is such a word; e.g. for
v = aq + r with 0 ≤ r < q, a < p:

    b_i(v) = x_i^a · x_{i+1}^{q-r} · x_i · x_{i+1}^r · x_i^{p-a-1},

and b_i(pq) = x_i^p x_{i+1}^q.

*Proof.* x_i x_{i+1} = z x_{i+1} x_i, and z commutes with x_i and x_{i+1}
(all four products E_{i,i+2}E_{i,i+1}, E_{i,i+1}E_{i,i+2}, E_{i,i+2}E_{i+1,i+2},
E_{i+1,i+2}E_{i,i+2} vanish). Sorting the word by adjacent swaps gives the
claim. ∎

**Lemma 3 (gadgets, layers k ≥ 3).** Let 3 ≤ k ≤ n-1, 1 ≤ i ≤ n-k and
p_1, p_2 ≥ 1. Put y_1 = x_i^{p_1}, y_2 = x_{i+1}^{p_2}, y_r = x_{i+r-1} for
3 ≤ r ≤ k, and define positive words

    A_2 = y_1 y_2,  B_2 = y_2 y_1,
    A_{r+1} = A_r y_{r+1} B_r,  B_{r+1} = B_r y_{r+1} A_r   (2 ≤ r < k).

Then A_r and B_r have the same multiset of letters, and d_r := A_r B_r^{-1}
lies in γ_r with λ_r(d_r) = p_1 p_2 · e_i (e_i the i-th unit vector).
In A_k (and B_k) the letter x_i occurs 2^{k-2} p_1 times, x_{i+1} occurs
2^{k-2} p_2 times, and x_{i+r} occurs 2^{k-1-r} times for 2 ≤ r ≤ k-1.

*Proof.* For r = 2 this is Lemma 2: d_2 = z^{p_1 p_2}. Suppose it holds for
r. Since A_r = d_r B_r,

    d_{r+1} = A_r y B_r · A_r^{-1} y^{-1} B_r^{-1}        (y = y_{r+1})
            = d_r (B_r y) d_r^{-1} (B_r y)^{-1} = [d_r, B_r y].

By (F2), d_{r+1} ∈ γ_{r+1} and, with v = B_r y,

    λ_{r+1}(d_{r+1})_l = (d_r)_{l,l+r} v_{l+r,l+r+1} − v_{l,l+1} (d_r)_{l+1,l+r+1}.

(d_r)_{l,l+r} = p_1 p_2 if l = i and 0 otherwise. The word v involves only
x_i, …, x_{i+r}, and x_{i+r} occurs in it exactly once (as y), so
v_{i+r,i+r+1} = 1 and v_{i-1,i} = 0. Hence the first term is p_1 p_2 for l = i
and 0 otherwise, and the second term (non-zero only for l = i-1) is 0. The
letter counts follow from the recursion. ∎

**The gadget word.** Fix n ≥ 3 and m ≥ 2. Let

- p = ⌈√(m-1)⌉ and q = ⌈(m-1)/p⌉, so pq ≥ m-1 and q ≤ p;
- J = ⌈log₂ m⌉, so 2^J ≥ m.

A *choice* χ consists of block values v_i ∈ {0, …, pq} for 1 ≤ i ≤ n-2, and
bits ε_{k,i,j} ∈ {0,1} for 3 ≤ k ≤ n-1, 1 ≤ i ≤ n-k, 0 ≤ j < J. Let

    G(χ) = b_1(v_1) ⋯ b_{n-2}(v_{n-2}) · ∏_{(k,i,j)} C_{k,i,j},

where the product is over all triples in a fixed order and C_{k,i,j} is the
word A_k (if ε_{k,i,j} = 1) or B_k (if ε_{k,i,j} = 0) of Lemma 3 at position
i with p_1 = 2^{⌈j/2⌉}, p_2 = 2^{⌊j/2⌋}, so that p_1 p_2 = 2^j.

All G(χ) are positive words with the same multiset of letters. Let N_c be the
number of letters x_c in G(χ) and N = N(n, m) = max_c N_c. Explicitly, with
S_1 = Σ_{j<J} 2^{⌈j/2⌉} and S_2 = Σ_{j<J} 2^{⌊j/2⌋},

    N_c = p·[c ≤ n-2] + q·[c ≥ 2]
        + Σ_{k=3}^{n-1} ( 2^{k-2} S_1 [c ≤ n-k] + 2^{k-2} S_2 [2 ≤ c ≤ n-k+1]
                          + Σ_{r=2}^{k-1} 2^{k-1-r} J [1 ≤ c-r ≤ n-k] ).

**Lemma 4 (the coset lemma).** For every t ∈ U with t_{c,c+1} = N_c (mod m)
for all 1 ≤ c ≤ n-1 there is a choice χ with G(χ) = t in U.

*Proof.* Let χ_0 be the all-zero choice. We build χ layer by layer so that
after layer k, t·G(χ)^{-1} ∈ γ_{k+1}. Since t and G(χ_0) have the same image
under λ_1, t·G(χ_0)^{-1} ∈ γ_2.

*Layer 2.* Replacing a subword b_i(0) by b_i(v) turns u·b_i(0)·w into
u·z^v·b_i(0)·w = (u z^v u^{-1}) · u·b_i(0)·w, i.e. multiplies the element on
the left by a conjugate of z^v = I + vE_{i,i+2}. Doing this for all i gives
G(χ) = c·G(χ_0) with c a product of such conjugates; by (F1), c ∈ γ_2 and
λ_2(c) = (v_1, …, v_{n-2}). Choose v_i ∈ {0, …, m-1} ⊂ {0, …, pq} to be the
representative of λ_2(t·G(χ_0)^{-1})_i. Then t·G(χ)^{-1} = t·G(χ_0)^{-1}·c^{-1}
has λ_2 = 0, so it lies in γ_3.

*Layer k ≥ 3.* Suppose t·G(χ)^{-1} ∈ γ_k and all bits of χ in layers ≥ k are
0. Switching one bit (k, i, j) from 0 to 1 replaces a subword B_k by
A_k = d·B_k, which multiplies the element on the left by a conjugate of d,
where d ∈ γ_k and λ_k(d) = 2^j e_i (Lemma 3). Switching a set of bits of
layer k one after another therefore gives G(χ') = c·G(χ) with c ∈ γ_k and
λ_k(c) = Σ 2^j e_i over the switched bits (by (F1); the conjugating prefixes
do not matter). For each i let the switched bits be the binary digits of the
representative in {0, …, m-1} ⊂ {0, …, 2^J - 1} of λ_k(t·G(χ)^{-1})_i. Then
t·G(χ')^{-1} ∈ γ_{k+1}.

After layer n-1 we have t·G(χ)^{-1} ∈ γ_n = {I}. ∎

## 5. Proof of Theorem 1

Let h = ⌊m/2⌋ and let g ∈ U. By Lemma 1 it suffices to write g as a word in
S of length ≤ (n-1)h.

*Signs.* For δ ∈ {±1}^n and D = diag(δ), the map g ↦ DgD^{-1} is an
automorphism of U sending x_c to x_c^{δ_c δ_{c+1}}; it permutes S and so
preserves word length. It multiplies g_{c,c+1} by δ_c δ_{c+1}. Every residue
mod m is ±a for some integer 0 ≤ a ≤ h, so choosing δ_1 = 1 and then
δ_2, δ_3, … in turn we may assume g_{c,c+1} ≡ a_c with 0 ≤ a_c ≤ h for all c
(a word for DgD^{-1} is carried back to a word of the same length for g by
the inverse automorphism).

*Budget.* For each c put P_c = max(a_c, N_c) and Q_c = P_c − a_c ≥ 0. Then
P_c + Q_c ≤ h: if a_c ≥ N_c it equals a_c ≤ h, and otherwise it equals
2N_c − a_c ≤ 2N ≤ h by hypothesis.

*The word.* Let W = x_1^{-Q_1} ⋯ x_{n-1}^{-Q_{n-1}} and
R = x_1^{P_1-N_1} ⋯ x_{n-1}^{P_{n-1}-N_{n-1}}, and t = W^{-1} g R^{-1}. Then
t_{c,c+1} = Q_c + a_c − (P_c − N_c) = N_c, so by Lemma 4 there is χ with
G(χ) = t. The word W·G(χ)·R equals g, uses P_c letters x_c and Q_c letters
x_c^{-1}, and so has length Σ_c (P_c + Q_c) ≤ (n-1)h.

Hence diam(U, S) ≤ (n-1)h, and with Lemma 1,
(n-1)h ≤ diam(U, S') ≤ diam(U, S) ≤ (n-1)h. ∎

## 6. Proof of the Corollary and of Theorem 2

*Corollary.* Let n ≥ 3 and m ≥ 100·4^n, so √m ≥ 10·2^n ≥ 80. We bound N.

- p < √m + 1 and q ≤ p, so p + q < 2√m + 2 ≤ 2.025√m.
- S_2 ≤ S_1, and S_1 ≤ 3·2^{J/2} − 3 (for J = 2e it equals 3·2^e − 3, for
  J = 2e+1 it equals 4·2^e − 3). Since 2^{J-1} < m, S_1 < 3√(2m) < 4.243√m.
- J < log₂ m + 1 ≤ 0.2√m (true at m = 6400, and 0.2√m − log₂ m − 1 is
  increasing for √m ≥ 15).
- Σ_{k=3}^{n-1} 2^{k-2} < 2^{n-2}, and Σ_{r=2}^{k-1} 2^{k-1-r} < 2^{k-2}.

So for every c,

    N_c < p + q + 2^{n-2}(S_1 + S_2 + J) < 2.025√m + 2^{n-2}(8.486 + 0.2)√m
        ≤ 2^{n-2}·(1.0125 + 8.686)·√m < 2.425·2^n·√m,

using 2^{n-2} ≥ 2. Hence 4N < 9.7·2^n·√m ≤ 0.97m ≤ m − 1, so
2N ≤ (m-1)/2 ≤ ⌊m/2⌋ and Theorem 1 applies. ∎

*Theorem 2.* For n = 3 there is one block and no gadget, N = max(p, q) = p =
⌈√(m-1)⌉. For m ≥ 25 we have 2p < 2√m + 2 ≤ (m-1)/2, because
m − 4√m − 5 = (√m − 5)(√m + 1) ≥ 0; so Theorem 1 gives diameter 2⌊m/2⌋. For
2 ≤ m ≤ 24 the diameters were computed by breadth-first search over the whole
group (`bfs.py 3 2 24`; the run in this repository goes up to m = 120): they
are 4, 4, 6, 6, 8, 8 for m = 2, …, 7 and 2⌊m/2⌋ for 8 ≤ m ≤ 24. ∎

The part of Theorem 2 for m ≤ 24 is a computation, not a hand proof.

## 7. What is proved, what is computed, what is not done

Proved (by the argument above, which a person should check):

- Theorem 1 and its Corollary: both undirected items of the conjecture, for
  every n ≥ 3 and every m ≥ 100·4^n.
- Theorem 2 for m ≥ 25.

Computed (exact, reproducible with the scripts here):

- Theorem 2 for m ≤ 24, by exhaustive BFS.
- The hypothesis 2N ≤ ⌊m/2⌋ of Theorem 1, evaluated exactly for every m
  below 100·4^n (beyond that it holds by the Corollary): it holds for all
  m ≥ 20 when n = 3, all m ≥ 1136 when n = 4, all m ≥ 9944 when n = 5 and
  all m ≥ 69512 when n = 6. So the theorem covers those ranges, not only
  m ≥ 100·4^n. It also holds on some smaller windows (m = 16, 17 for n = 3;
  first at m = 864, 7268, 48688 for n = 4, 5, 6).
- `check_construction.py` verifies Lemmas 2, 3, 4 on many instances (Lemma 4
  on every element of the coset for small (n, m)), and builds and multiplies
  out the final words: for every element of U(3, Z/mZ) for seven values of m,
  and for random and extreme elements for n = 3 (six values of m) and
  n = 4, 5 (three values of m each). For n ≥ 6 only the threshold arithmetic
  is checked. This tests the proof; it is not a substitute for it.
- BFS diameters for n = 4 and 2 ≤ m ≤ 16 (file `bfs_n4.log`): 8, 8, 10, 10,
  13, 12, 14, 13, 16, 15, 18, 18, 21, 21, 24. So for n = 4 the formula
  3⌊m/2⌋ fails for m ≤ 10 and holds for 11 ≤ m ≤ 16.

Not done:

- The exact threshold m_0(n) for n ≥ 4. The paper observes the formula for
  n = 4 for m = 12, …, 31; Theorem 1 gives it only from m = 1136. The gadgets here
  are wasteful, and nothing suggests 100·4^n is the right order.
- The two directed items of the same conjecture (generators I + E_{i,i+1}
  only: diameter (n-1)m + O(1); generators I + E_{ij} only: (n-1)m − 2).
  Lemma 4 is a statement about positive words and looks relevant, but no
  claim is made here.
- The separate conjecture in the same subsection about U(n, Z/2Z) and
  OEIS A136184.
- No formal (Lean) proof.
