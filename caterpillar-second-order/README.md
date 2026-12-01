# Second-order reconstruction for oriented paths and uniformly leafy caterpillars

**Theorem.** Let T be a path with an arbitrary orientation, or a caterpillar in which every spine vertex has the same number l ≥ 2 of leaf neighbors. The three quasisymmetric functions X(T,1), X′(T,1), X″(T,1) determine the directed tree up to isomorphism among oriented trees. All derivatives are in the ascent variable t. The spine can have any finite length and any orientation. At a given spine vertex pendant leaves are interchangeable.

The underlying tree is known from X(T,1) in these cases. For a path, count the leaves. For a caterpillar use undirected caterpillar reconstruction, together with the leaf count and diameter to recognize the class among trees. The number of nonleaves of a caterpillar on at least three vertices equals its diameter minus one; equality characterizes caterpillars because all internal vertices on a longest path are nonleaves. [Martin, Morin and Wagner](https://jeremymartinmath.github.io/papers/CSFTree.pdf) · [Loebl and Sereni](https://kam.mff.cuni.cz/~loebl/clanky/LoSe18rev2.pdf) · [Directed-tree conjecture and definition of X](https://alco.centre-mersenne.org/articles/10.5802/alco.273/)

## 1. Measurements determined by the two derivatives

Write m for the number of edges. Substitute t=(1+x)/(1−x) and multiply X by (1−x)^m, retaining terms through x². Each arrow now contributes 1+x for an ascent and 1−x for a descent. This change uses just the three given functions.

Give each named block i a palette of zᵢ consecutive colors with common weight yᵢ. The relative order of the palettes can be freely chosen. Prescribe positive block sizes sᵢ by taking the coefficient of ∏ yᵢ^sᵢ. Then take the ordinary polynomial coefficient of ∏ zᵢ. Polynomiality follows by packing each internal coloring using j different colors and counting its binomial(zᵢ,j) possible palettes. A disconnected induced block contributes zero because every nonempty component gives a factor divisible by zᵢ. Thus only connected partitions with named blocks survive. Equal-size blocks remain separately named.

For a connected block of size s, the internal constant at x=0, after taking the coefficient of z, is (−1)^(s−1) by the tree chromatic polynomial z(z−1)^(s−1). Its linear term in x vanishes because reversing the internal palette interchanges ascents and descents. Divide all measurements by (−1)^(n−h) for n vertices and h blocks. At degree one the measurement now sums the signs of interblock arrows in the chosen palette order. At degree two it sums pairwise products of these signs, plus an internal term independent of palette order.

Two operations will be used repeatedly. Swapping adjacent block palettes reads the signed number of edges between them by halving the difference of linear terms. A signed count from P to Q assigns +1 to an arrow from P to Q and −1 to the reverse. Two independently switchable comparisons give the product of their signed counts, summed over named partitions, by taking the four-term difference of quadratic terms and dividing by four. This follows by expanding the two linear factors. For disjoint pairs, place each pair consecutively. A singleton leaf can instead move across every solid block, from first to last. This changes only its own edge contribution. Two singleton leaves can move independently, since they are nonadjacent. A singleton move and a solid-block swap can likewise be performed independently even when the singleton's neighbor belongs to a swapped block. None of these differences retain the internal term.

## 2. Recovering an arbitrarily oriented path

Number the k vertices along the path and let sᵢ be +1 if the ith edge points to the right, −1 otherwise. For uniformly leafy caterpillars this section concerns the path formed by the k spine vertices. Write w=l+1. Use solid blocks of size w times their desired spine lengths. Since these blocks have size at least two, each pendant leaf must be grouped with its neighbor. Connected partitions are precisely labeled decompositions of the path into the prescribed interval lengths. For a bare path, simply use the lengths themselves.

For 1 ≤ i < k define

    uᵢ = (sᵢ−sₖ₋ᵢ)/2,     vᵢ = (sᵢ+sₖ₋ᵢ)/2.

Two blocks of lengths i,k−i give 2uᵢ as their signed crossing count. Hence |vᵢ|=1−|uᵢ| is known. The vᵢ are symmetric under i ↔ k−i. Reversing the choice of left end changes all their signs at once.

Take three named blocks A,B,C of lengths a,b,c with a+b+c=k. There are six spatial assignments, including when lengths repeat. For the assignments with B spatially in the middle, the sum of the two left-to-right edge products is

    W_B = sₐ s[k-c] + s[c] s[k-a] = 2(vₐ v[c] − uₐ u[c]).

Define W_A and W_C by cyclic permutation. In the quadratic measurement the W for the spatial middle gets coefficient +1 when it is also the palette middle and −1 otherwise. Thus changing the palette middle from A to B gives 2(W_B−W_A). We recover all differences among vₐvᵦ, vᵦv[c], vₐv[c]. These differences determine the products themselves. If a factor is zero, one product is already known. Otherwise the products are signs with product +1. Any unequal pair of signs is fixed by its difference, and if all are equal all three are +1.

For any distinct i,j ≤ floor(k/2) choose a=i, c=j and b=k−i−j>0. The diagonal products vᵢ² are known. This recovers the complete matrix (vᵢvⱼ) and hence v up to one common sign. Together with u this proves the path result. The remaining sections determine the leaf directions and their position relative to this oriented spine.

## 3. Recovering pendant counts up to reflection

For each spine position i write fᵢ for the number of incident leaves pointing inward minus the number pointing outward. Write T₀ for their total. It is the signed count from the singleton in a connected partition of sizes 1,n−1, because the singleton must be a leaf. Let Fᵣ and Gᵣ be the sums of f over the first and last r positions respectively. Define

    Uᵣ = (Fᵣ+Gᵣ)/2,     Vᵣ = (Fᵣ−Gᵣ)/2.

Here Vₖ₋ᵣ=Vᵣ. A single named singleton and solid block sizes wr−1, w(k−r) give 2Uᵣ by moving the singleton across both. Indeed, the singleton must be a leaf and must originate in the deficient interval, which is either the left or the right r positions.

With up to two singleton blocks, each singleton must still be a leaf. A singleton center would force all l≥2 of its leaves to be additional singletons. Since w≥3, the residues of the solid-block sizes modulo w determine how many of the removed leaves belong to each interval. For r≥2 take two singletons and solids wr−2, w(k−r). Their independent moves across all solids give

    Fᵣ² + Gᵣ² − 2lr.

For each choice of side, ordered pairs of distinct leaf signs contribute the square of the sum minus the number of leaves. This yields Vᵣ² since Uᵣ is known. For r=1 use V₁=Vₖ₋₁ and the measurement with r=k−1. For now assume k≥3, so that all solid sizes here are at least two.

To recover pair products, give A and B one removed leaf each and leave C intact. Use two named singleton leaves and three solid blocks of sizes wa−1, wb−1, wc. Independently swap the first singleton with A and the second with B. Only assignments with the singletons attached respectively to A and B contribute. The resulting integer K_AB sums the product of the two pendant sums in A and B over all six spatial orders.

When A and B are the outer intervals their contribution is FₐGᵦ+GₐFᵦ. When B is outer and A is middle their contribution is Fᵦ(T₀−Fᵦ−G[c])+Gᵦ(T₀−Gᵦ−F[c]). Interchange a and b for the remaining two orders. Expanding gives

    K_AB/2 = UₐUᵦ + T₀(Uₐ+Uᵦ) − Uₐ²−Vₐ²−Uᵦ²−Vᵦ² − U[c](Uₐ+Uᵦ)
             − VₐVᵦ + VₐV[c] + VᵦV[c].

All of the first line is known. Cycling which two blocks lose a leaf gives three relations. For instance, adding the remainders for AB and BC gives 2VₐV[c]. The same choice of lengths as in Section 2 yields all VᵢVⱼ. Thus the pendant profile itself is recovered up to reflection. The ambiguity in this step and the one in Section 2 still have to be aligned.

## 4. Aligning the spine and the leaves

With one singleton and solids wr−1,w(k−r), combine a singleton move with a swap of the two solids. The signed count from the deficient side to the other, multiplied by its pendant sum and summed over assignments, is

    sᵣFᵣ − sₖ₋ᵣGᵣ = 2(uᵣUᵣ+vᵣVᵣ).

This determines the diagonal mixed products. For an off-diagonal product use one singleton and three solids A,B,C of sizes wa−1,wb,wc. Move the singleton across all solids and independently swap A and B, counting arrows from A to B. The mixed measurement J_AB sums the pendant sum in A times this signed crossing. The four contributing spatial orders give

    J_AB = sₐFₐ − s[k-a]Gₐ − sᵦ(T₀−Fᵦ−G[c]) + s[k-b](T₀−F[c]−Gᵦ)
         = 2(uₐUₐ+vₐVₐ) − 2uᵦ(T₀−Uᵦ−U[c]) + 2vᵦ(Vᵦ−V[c]).

Consequently vᵦV[c] is known for any two distinct representative indices b,c ≤ floor(k/2) by setting a=k−b−c. This argument also applies if solid sizes coincide because the slots remain named.

The products from Sections 2–4 form the full outer product of the combined vector (v,V). It determines this vector up to one common sign, including when only one of its two parts is nonzero. That sign choice is exactly reflection of the whole oriented caterpillar. Recover sᵢ=uᵢ+vᵢ and Fᵣ=Uᵣ+Vᵣ, then obtain each fᵢ by consecutive differences, with F₀=0 and Fₖ=T₀. The inward leaf count at i is (l+fᵢ)/2.

For k=1 a star is recovered from the global signed leaf count. For k=2 the underlying tree is a balanced double star. Its two alternating two-colorings have ascent counts E and m−E; the second derivative of their coefficient gives their sum of squares given their known sum m, hence the unordered pair. Choose either coloring to name the centers A (low) and B (high). If p,q leaves point in at A,B and d is 1 for A→B and 0 otherwise, E=l−p+q+d. The global signed leaf count gives p+q. Parity determines d and then p and q. This completes the theorem.

## Checks and unresolved cases

Run `python3 check.py` and `python3 screen.py`. The first checker reads signed block measurements from cuts of the original unweighted trees, implements the inverse formulas using integers, and checks all 108 labeled profiles for k=3,l=2 plus 100 reproducibly sampled profiles at larger sizes.

The second checker evaluates X and its first two Taylor coefficients at five colors of weights (2,7,17,31,43). Distinct exact integer evaluations certify distinct functions. A tree dynamic program sums proper colorings with truncated polynomial arithmetic. The checker enumerates spine leaf-count profiles including internal zeros, inward leaf counts, and all spine orientations, eliminating reversal and leaf permutations. It compares all orientations of each underlying shape. The undirected result separates distinct shapes at t=1. All 83,523 oriented caterpillars on 3 through 11 vertices were separated. A direct enumeration of five-color assignments checks the recurrence on a fixed example.

The proof above uses the common star size w to identify interval lengths and the locations of one or two removed leaves. With nonuniform leaf counts those identifications can collide; even uniform l=1 permits a singleton center and its leaf to occupy the two singleton blocks. General caterpillars beyond the finite screen remain unresolved here. The arguments and code await independent review.
