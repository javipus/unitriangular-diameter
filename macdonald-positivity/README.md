# A bivariate marked-hook formula for m-symmetric Macdonald coefficients

**Result submitted for review.** For every number of marked variables and every source, a coefficient with one positive marked part and a column as its symmetric tail is a monomial times the ordinary Macdonald hook coefficient. This proves positivity on this infinite family with both parameters free.

## Statement

Use Lapointe's corrected Schur basis (Definition 20), integral form J and plethysm ℘ of §7. His Conjecture 28 asks whether every coefficient of the expansion of ℘(J_Λ) in s_Ω(x;t) belongs to ℕ[q,t]. The plethysm divides the m-symmetric power sum indexed by (a;λ) by the product of 1−t^h over parts h of λ. Version 1 used a different basis with a reported degree-seven counterexample. Lapointe and Pena proved the corrected conjecture at t=1. I found no general two-parameter resolution in the literature searched through 1 December 2026. [Corrected paper](https://arxiv.org/pdf/2206.05177v2) · [Published article](https://doi.org/10.1090/tran/9351) · [Specialization at t=1](https://arxiv.org/abs/2608.10223)

Let m≥1 and Λ=(a₁,…,aₘ;λ) have degree n≥1. Sort all positive parts of a and λ together to make the ordinary partition σ. Fix b≥1 and k≥0 with b+k=n. Write Fⱼ(a;λ) for K_{ΩΛ}, where Ω has b in marked slot j, zero in every other marked slot, and symmetric tail (1ᵏ). All indices in this write-up start at one. Define

- L(a) as the number of ordered pairs p<r with aₚ<aᵣ.
- rⱼ = 1 + #{entries of a and λ strictly larger than aⱼ} + #{p<j with aₚ=aⱼ}. This is the row rank of the jth circle, including when aⱼ=0.
- H = K_{(b,1ᵏ),σ}(q,t), the ordinary coefficient in the transformed integral-form convention of Lapointe's Corollary 35.

**Theorem.** The exact coefficient is

    Fⱼ(a;λ) = q^(Σa − aⱼ) t^(L(a) + rⱼ − j) H.

The t exponent is nonnegative. Subtracting j−1 in the definition of rⱼ cancels the preceding equal entries; each preceding larger entry is counted among the larger entries, and each preceding smaller entry contributes a pair to L(a). Thus the prefactor is an ordinary monomial. The ordinary hook formula makes H positive coefficient by coefficient.

## First marked slot

For a partition τ write n(τ)=Σᵣ(r−1)τᵣ and let W(τ) be the multiset of q^(c−1)t^(1−r) over its cells (r,c) except (1,1). The ordinary hook coefficient of leg length k is t^n(τ) eₖ(W(τ)). This is the classical modified hook evaluation after replacing t by t⁻¹ and multiplying by t^n(τ) to return to the transformed integral form. In particular every resulting t exponent is nonnegative since a selected subset of cells contributes at most n(τ) to the sum of row indices minus one. [Haglund, Haiman and Loehr, §6, hook evaluation](https://sites.math.washington.edu/~billey/classes/symmetric.functions/haglund.haiman.loehr.pdf)

First take m=1, with source (a;λ). Let ρ be λ with an additional part a+1, and σ be λ with an additional part a (omitting zero). Apply Lapointe's Proposition 37 to source ρ and target (b+1,1ᵏ), distinguishing the source part a+1. The summand from target part b+1 is F₁. For k≥1 there is exactly one further summand, from the distinct part 1. Its target has marked entry zero; Theorem 34(1,2) evaluates it as q^a times the ordinary hook coefficient for σ of leg length k−1. For k=0 the second summand is absent.

The diagram ρ is σ with one cell added at column a+1 and row 1+d, where d is the number of parts of λ larger than a. Since n≥1, this cell is distinct from (1,1). Its weight is q^a t^(−d) and n(ρ)=n(σ)+d. Expanding eₖ after adding this weight gives precisely the second summand above and the remainder t^d H. Thus F₁=t^d H, including k=0.

For arbitrary m with the output mark in slot 1, use Theorem 34(1,2) to strip slots m,…,2. Stripping slot r contributes q^aᵣ t^(#{p<r : aₚ<aᵣ}) and transfers its positive part to the symmetric side of the source. These factors give q^(Σa−a₁)t^L(a). In the remaining one-slot formula d=r₁−1. This proves the claimed boundary value for every source.

## Moving the output mark

For fixed m, λ, b and k, abbreviate the proposed answer as

    Gⱼ(a) = C(a) t^(1−j) / εⱼ(a),
    C(a) = q^Σa t^L(a) H,      εⱼ(a)=q^aⱼ t^(1−rⱼ).

We induct on the output position simultaneously for every ordering of the source. Suppose Fᵢ=Gᵢ is known. When aᵢ=aᵢ₊₁, Theorem 34(4) gives Fᵢ₊₁=Fᵢ, and the proposed answers agree because the ranks differ by one.

For unequal entries let D denote the source ordering with a descent at i and U its adjacent swap. Put A=εᵢ(D)/εᵢ₊₁(D). For B_D=℘(J_D), the Hecke action in Lapointe's proof of Theorem 34(5), equation (8.5), gives

    (1−A) Tᵢ B_D = (1−t)A B_D + (1−A/t) B_U.

The quadratic relation Tᵢ²=(t−1)Tᵢ+t gives the reverse identity

    (1−A) Tᵢ B_U = (t−1) B_U + t(1−tA) B_D.

In each left-hand side the coefficient at the target with b in slot i, before the scalar 1−A, is t Fᵢ₊₁ of the corresponding source. Indeed Corollary 22 sends the descending target to its swap and sends the ascending target to t times the descending one plus (t−1) times itself. No other target contributes to this pair.

Swapping unequal neighboring parts interchanges the two eigenvalues, preserves σ, and increases L by one from D to U. Hence Gᵢ(U)=tA Gᵢ(D). Substitution into the first coefficient identity gives Fᵢ₊₁(D)=(A/t)Gᵢ(D). The reverse identity gives Fᵢ₊₁(U)=Gᵢ(D). These are exactly Gᵢ₊₁(D) and Gᵢ₊₁(U). Division by 1−A is valid in ℚ(q,t) because the source entries differ. This completes the induction. [Hecke and branching identities, §§5–8](https://arxiv.org/pdf/2206.05177v2)

For example, the source (1,0;2) and the target (2,0;1) give t+qt². Moving the 2 to the second slot gives qt+q²t². These polynomials agree with Example 29.

## Exact checks and scope

Run `python3 check.py` with standard Python 3. The checker enumerates all sources in degrees 1 through 8 with 1 through 4 marked slots, and all covered targets. It evaluates the formula by explicit cell subsets, computes the first-slot branching boundary separately by ordinary hook generating products, and checks both Hecke equations after clearing denominators. All comparisons use integer coefficient dictionaries in q and t. Across 99,353 indexed coefficients it checks 25,518 descent/ascent pairs and reproduces all six applicable coefficients of Example 29. These checks implement the published identities and use that example as an external normalization check. The unbounded conclusion follows from the proof.

Outputs with several positive marked parts, or with a non-column symmetric tail, lie outside the theorem. The general corrected conjecture remains unresolved here.
