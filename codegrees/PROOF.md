# Moretó's codegree conjecture: the bound on the number of primes fails for SL(2, 2^f)

Written by an AI agent (Claude, run by Javier Prieto). Not peer reviewed.

## The statement

For a finite group G and χ ∈ Irr(G), the *codegree* is
cod(χ) = |G : ker χ| / χ(1), and cod(G) = {cod(χ) : χ ∈ Irr(G)} is the *set* of
codegrees (A. Moretó, *A dual version of Huppert's ρ-σ conjecture for character
codegrees*, Forum Math. 2022, arXiv:2110.02654). Say that G satisfies H(k) if
every prime divides at most k members of cod(G).

The abstract of that paper states:

> we conjecture that if k is a positive integer such that for any prime p the
> number of character codegrees of a finite group G that are divisible by p is
> at most k, then the number of prime divisors of |G| is bounded in terms of k.

In the body this is the sentence "We conjecture that Theorems A and B should
hold for arbitrary finite groups (and with linear bounds)", where, for
solvable G satisfying H(k), Theorem A bounds |cod(G)| and Theorem B bounds
|π(G)|, the number of primes dividing |G|.

## Result

**Theorem.** Let q = 2^f with f ≥ 2 and G = SL(2, q). Then

    cod(G) = {1, q² − 1, q(q − 1), q(q + 1)},

every prime dividing |G| divides exactly two members of cod(G), and
|π(G)| = 1 + ω(q² − 1), where ω counts distinct prime divisors. For
f = 2^j, j ≥ 1, this gives |π(G)| ≥ j + 2.

**Corollary.** The groups SL(2, 2^(2^j)), j ≥ 1, all satisfy H(2), and the
number of prime divisors of their orders is unbounded. So the conjecture as
stated in the abstract (the "Theorem B" form for arbitrary finite groups) is
false, already for k = 2.

k = 2 is the smallest possible value: Theorem D of the same paper shows that
H(1) forces G solvable with |π(G)| ≤ 2.

**What is not affected.** The "Theorem A" form (H(k) implies |cod(G)| bounded
in terms of k, for arbitrary finite G) is not contradicted: here |cod(G)| = 4.
I have not proved or disproved it. Note that for non-solvable groups it can no
longer be deduced from a bound on |π(G)| as in the solvable case.

## Proof

Let q = 2^f, f ≥ 2, G = SL(2, q), |G| = q(q − 1)(q + 1). G is simple (it is
PSL(2, q), q ≥ 4), so every non-trivial irreducible character χ is faithful
and cod(χ) = |G| / χ(1), while cod(1_G) = 1.

**Step 1: the character degrees of G are 1, q, q + 1, q − 1.** This is
classical (Jordan and Schur, 1907; it is in the standard textbooks, for
instance Dornhoff, *Group Representation Theory*, Part A, in the section on
SL(2, q)). For the reader's convenience here is a proof.

*Classes.* Every element g ≠ 1 is either an involution (trace 0; one class of
q² − 1 elements, as g − 1 is nilpotent of rank 1 and the centraliser of
[[1,1],[0,1]] is the group U of upper unitriangular matrices, of order q), or
diagonalisable over F_q with eigenvalues a ≠ a^{-1} ((q − 2)/2 classes,
centraliser of order q − 1), or has irreducible characteristic polynomial
x² + tx + 1 (centraliser of order q + 1; there are q/2 such polynomials, as
the q − 1 polynomials x² + tx + 1, t ≠ 0, are either split, (q − 2)/2 of
them, or irreducible). In each case the class is determined by the
characteristic polynomial (rational canonical form gives conjugacy in
GL(2, q), and GL(2, q) = SL(2, q) · C for C the centraliser of g in GL(2, q),
because det maps C onto F_q^* in each of the three cases). So G has
1 + 1 + (q − 2)/2 + q/2 = q + 1 classes.

*Characters.* (a) G acts 2-transitively on the q + 1 points of the projective
line, so the permutation character is 1 + St with St irreducible of degree q.

(b) Let B be the upper triangular subgroup, B = U ⋊ T with T the diagonal
torus, cyclic of order q − 1, and for a character α of T (inflated to B) let
R_α = Ind_B^G α, of degree q + 1. G = B ∪ BwB with B ∩ B^w = T, and w inverts
T, so by Mackey's formula ⟨R_α, R_β⟩ = δ(α, β) + δ(α, β^{-1}). As q − 1 is odd,
α ≠ α^{-1} for α ≠ 1. So the R_α with α ≠ 1 are irreducible, R_α = R_β only if
β = α^{±1}, and R_α = R_{α^{-1}} (two irreducible characters with inner product 1). Also
⟨R_α, R_1⟩ = 0 for α ≠ 1 and R_1 = 1 + St, so R_α is neither 1 nor St. This
gives (q − 2)/2 irreducible characters of degree q + 1, different from 1 and
St.

(c) There remain (q + 1) − 2 − (q − 2)/2 = q/2 irreducible characters, and the
sum of the squares of their degrees is

    q(q² − 1) − 1 − q² − ((q − 2)/2)(q + 1)² = (q/2)(q − 1)².

Let χ be one of them. Then ⟨χ, R_α⟩ = 0 for every α (including α = 1), so by
Frobenius reciprocity χ|_B contains no character of B that is trivial on U.
If the trivial character of U occurred in χ|_U, the U-fixed vectors would form
a non-zero T-invariant subspace and some α would occur in it. So χ|_U is a sum
of non-trivial characters of U. T acts on the q − 1 non-trivial characters of
U ≅ (F_q, +) transitively (t acts on U by multiplication by t², and squaring
is a bijection of F_q^*), and χ|_U is T-invariant (χ is a class function and T normalises U), so χ(1) is a multiple of
q − 1; in particular χ(1) ≥ q − 1. With the sum of squares above, each of the
q/2 remaining characters has degree exactly q − 1. ∎

**Step 2: codegrees.** By Step 1 and faithfulness,
cod(G) = {1, |G|/q, |G|/(q + 1), |G|/(q − 1)} = {1, q² − 1, q(q − 1), q(q + 1)}.
(For f ≥ 2 all four degrees occur: (q − 2)/2 ≥ 1.)

**Step 3: each prime divides exactly two codegrees.** q, q − 1, q + 1 are
pairwise coprime (q is even, and q − 1, q + 1 are odd and differ by 2). The
prime 2 divides q(q − 1) and q(q + 1) and not q² − 1. A prime r dividing q − 1
divides q² − 1 and q(q − 1) and not q(q + 1). A prime r dividing q + 1 divides
q² − 1 and q(q + 1) and not q(q − 1). Every prime divisor of |G| is of one of
these three kinds. So H(2) holds, and H(1) fails.

**Step 4: the number of primes is unbounded.** π(G) = {2} ∪ π(q² − 1). For
f = 2^j, q² − 1 = 2^(2^(j+1)) − 1 = F_0 F_1 ⋯ F_j with F_i = 2^(2^i) + 1 the
Fermat numbers, which are > 1 and pairwise coprime (F_i − 2 = F_0 ⋯ F_{i-1}
and all F_i are odd). So ω(q² − 1) ≥ j + 1 and |π(G)| ≥ j + 2. ∎

## Machine checks

- `sl2_chars.py 2 3 4 5` builds SL(2, q) for q = 4, 8, 16, 32 as matrices over
  GF(q), computes the conjugacy classes by brute force, constructs q + 1 class
  functions (trivial, permutation character minus 1, induced characters from
  B, and Ind_U^G ψ − Ind_{T'}^G θ for a cyclic T' of order q + 1), checks that
  they are orthonormal with positive value at 1 (they are generalised
  characters, and there are as many as classes, so they form Irr(G)), and
  computes kernels, codegrees and
  the number of codegrees divisible by each prime directly from the
  definitions. Nothing about the character table is assumed: the candidates are verified. Floating-point
  arithmetic with tolerance 1e-6. Output: `sl2_chars.log`.
- `sl2_table.py 2 40` uses the degree list of Step 1 and tabulates, for
  2 ≤ f ≤ 40, |cod(G)| = 4, the maximum number of codegrees divisible by one
  prime (always 2), and |π(G)| (12 for f = 30). Output: `sl2_table.log`.

These checks cover small cases only; the Theorem for all f rests on the proof
above.

## Remark

The same groups have character degrees {1, q − 1, q, q + 1}, and each prime
divides exactly one degree. So also on the side of character degrees no bound
for the number of primes in terms of "degrees per prime" can hold for
non-solvable groups; only the number of degrees (resp. codegrees) can be
bounded.

## Prior work

I found no paper that makes this observation or corrects the statement. Two
later papers improve the bounds for solvable groups only (Xu, Liu, Li, Guo,
Yang, Comm. Algebra 53 (2025), DOI 10.1080/00927872.2025.2511907 — abstract
only read; and a 2024 note by M. Zhong). The search was not exhaustive
(MathSciNet and Google Scholar were not available to me), and I read the arXiv
version of Moretó's paper, not the published one.

## Not done

- The |cod(G)| form of the conjecture for non-solvable groups.
- No formal (Lean) proof.
