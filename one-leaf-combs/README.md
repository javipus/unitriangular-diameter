# Second-order reconstruction of one-leaf combs and a class of nonuniform caterpillars

**Theorem 1.** If every spine vertex of a caterpillar has exactly one pendant neighbor, its chromatic quasisymmetric function at t=1 and its first two derivatives there determine the directed tree up to isomorphism. The spine length and orientation are arbitrary.

**Theorem 2.** Let lᵢ be the number of leaves attached to spine position i and let wᵢ=1+lᵢ. Assume all lᵢ≥2, all wᵢ have a common divisor d≥2, and the total weight of a contiguous interval determines its number of spine positions. The same second-order reconstruction holds. The interval condition means that the sets of sums for different lengths are disjoint. Repeated sums for the same length are allowed.

Both assertions concern equality among all oriented trees. Setting t=1 recovers the underlying caterpillar. The ordinary invariant recognizes caterpillars among trees from the leaf count and diameter and distinguishes their underlying shapes. [Martin, Morin and Wagner](https://jeremymartinmath.github.io/papers/CSFTree.pdf) · [Loebl and Sereni](https://kam.mff.cuni.cz/~loebl/clanky/LoSe18rev2.pdf) · [Directed-tree conjecture and coloring invariant](https://alco.centre-mersenne.org/articles/10.5802/alco.273/)

## Observable block statistics

Write k for the number of spine positions. Fix a drawing and let sᵢ=±1 indicate whether spine edge i points right or left. At position i let fᵢ be the number of inward minus outward leaf arrows. Let T be the sum of all fᵢ. For the first and last r positions let Fᵣ and Gᵣ be their respective sums. Define

    Uᵣ=(Fᵣ+Gᵣ)/2,  Vᵣ=(Fᵣ−Gᵣ)/2,
    uᵣ=(sᵣ−s[k−r])/2,  vᵣ=(sᵣ+s[k−r])/2.

Here V[k−r]=Vᵣ and v[k−r]=vᵣ. Reflection simultaneously negates v and V, leaving u and U fixed at the corresponding index.

The following measurements use only the second-order data. Give each named block an ordered palette of z colors with one common variable. Prescribe its vertex count by the degree of that variable, and take the ordinary linear coefficient in each palette size z. Only connected blocks survive, since the coloring polynomials of nonempty disconnected components multiply and each vanishes at z=0. In the normalized function (1−x)^(n−1) X((1+x)/(1−x)), an edge contributes 1+x for an ascent and 1−x for a descent. At x=0 a connected block of size m contributes (−1)^(m−1), by its chromatic polynomial. Its internal linear term vanishes by palette reversal. Divide out the product of those known signs.

A difference of linear terms under an adjacent palette swap, divided by two, now sums the signed crossing between those blocks over all named connected partitions. A four-term difference of quadratic terms under two independent swaps, divided by four, sums the products of the two signed crossings. A known singleton leaf can move from before all solids to after them, changing just its own comparison. Named slots are counted separately even when their sizes coincide. The constant term counts the partitions themselves.

For convenience we recall the spine calculation. When no singleton is removed and each solid has size at least two, each leaf stays with its center. For the comb, solids representing intervals of length r have size 2r. A two-block swap gives 2uᵣ. In a three-block measurement on lengths a+b+c=k, the sum of the left-to-right sign products in the two spatial orders with B in the middle is 2(vₐv[c]−uₐu[c]). Changing the palette middle in the quadratic measurement gives twice the difference of the analogous quantities for the two choices of middle. Thus one knows the differences among vₐvᵦ, vᵦv[c], vₐv[c]. Their magnitudes are known from |vᵢ|=1−|uᵢ|. If one vanishes the differences fix all three. Otherwise the three products are signs with product +1, which are also fixed by their differences. Taking a=i,c=j,b=k−i−j recovers all vᵢvⱼ for the representative indices 1≤i,j≤floor(k/2). [Derivation with all block orders](https://openproblems.space/work/case/mx51e1qpea7998c7)

## One leaf per spine vertex

The cut into a singleton and its connected complement gives T as its signed crossing. For r≥2, use a singleton and two solids of sizes 2r−1 and 2(k−r). A singleton center would leave its own leaf isolated in a solid of size at least two. The singleton is therefore a leaf, attached to the odd solid. Its signed crossing gives 2Uᵣ. Combining its move with a swap of the solids gives sᵣFᵣ−s[k−r]Gᵣ, hence vᵣVᵣ after subtracting the known term and dividing by two. At r=1 use U₁=T−U[k−1] and v₁V₁=v[k−1]V[k−1].

**Squares.** For 2≤r≤k−2 take two named singleton slots and two solids of odd sizes 2r−1 and 2(k−r)−1. If a singleton were a center, the other would have to be its own leaf. Every remaining star would then be intact, giving even solid sizes. Therefore both singletons are leaves, one from each solid. Swapping the first singleton with the first solid and the second with the second solid gives

    K = Fᵣ(T−Fᵣ) + Gᵣ(T−Gᵣ).

This determines Vᵣ² since Vᵣ²=T Uᵣ−Uᵣ²−K/2. At the endpoint each leaf sign is ±1, giving V₁²=1−U₁².

**Products away from the endpoint.** Take three lengths a+b+c=k with a,b≥2, two named singletons, and solid sizes 2a−1, 2b−1, 2c. The same parity argument puts one leaf in each deficient interval. The paired swaps give K_AB, the sum over the six spatial orders of the pendant sum of A times that of B. Define the observable R(a,b,c) by subtracting the known first line on the right below from K_AB/2:

    K_AB/2 = UₐUᵦ + T(Uₐ+Uᵦ) − Uₐ²−Vₐ²−Uᵦ²−Vᵦ² − U[c](Uₐ+Uᵦ)
             − VₐVᵦ + VₐV[c] + VᵦV[c].

Indeed the orders with A and B outer give FₐGᵦ+GₐFᵦ. The orders with B outer and A middle give Fᵦ(T−Fᵦ−G[c])+Gᵦ(T−Gᵦ−F[c]), and exchanging a,b gives the other two. Thus R(a,b,c)+R(b,c,a)=2VₐV[c] when all three lengths are at least two. This yields every off-diagonal interior product except possibly V[h−1]V[h] for even k=2h. In the comb V is integer-valued and |V[r+1]−Vᵣ|≤1. Adjacent nonzero entries therefore have the same sign, so their known squares fix this exceptional product too.

**Endpoint alignment.** The interior vector V₂,…,V[k−2] is known up to one common sign. Put t=k−1−r for 2≤r≤k−3. The allowed measurement R(r,t,1) gives

    R(r,t,1)+VᵣVₜ = V₁(Vᵣ+Vₜ) = V₁(Vᵣ+V[r+1]).

Unless the interior vector is zero, one adjacent sum is nonzero. Otherwise it would alternate sign throughout, which is impossible for adjacent nonzero integers at distance at most one. This fixes V₁ relative to the interior. When the interior is zero every endpoint-interior product is already zero.

**Aligning the pendant profile with the oriented spine.** With one singleton and solids 2a−1,2b,2c for a≥2, combine the singleton move with a swap from A to B. The four orders with A and B adjacent give

    J_AB = 2(uₐUₐ+vₐVₐ) − 2uᵦ(T−Uᵦ−U[c]) + 2vᵦ(Vᵦ−V[c]).

This follows by summing sₐFₐ−s[k−a]Gₐ−sᵦ(T−Fᵦ−G[c])+s[k−b](T−F[c]−Gᵦ). It gives vᵦV[c] using the known diagonal products. For distinct representative indices b,c only the even middle pair can require a=1. In that case put the singleton in the interval of length c≥2 and instead swap the other two intervals, of lengths b and 1. The four contributing orders give

    J = F[c](s[k−1]−s[k−b]) + G[c](sᵦ−s₁)
      = 2U[c](uᵦ−u₁) + 2V[c](v₁−vᵦ).

For k≥6 the product v₁V[c] is available from the preceding formula since k−1−c≥2. This gives the missing vᵦV[c].

The entire outer product of (v,V) is now known. Choosing the sign of one nonzero entry determines the vector, up to simultaneous reflection. Recover sᵢ=uᵢ+vᵢ and fᵢ by consecutive differences of Fᵣ=Uᵣ+Vᵣ, using F₀=0,Fₖ=T.

This proof covers k≥6. For 2≤k≤5 an exact finite check separates all 360 directed isomorphism classes. For each profile evaluate the first three Taylor coefficients at five colors with weights (2,7,17,31,43). Sum proper colorings by processing the spine left to right with the last color fixed, multiplying an ascent by 1+h and truncating modulo h³. Enumerate the two choices on each pendant and spine edge and identify only spine reflections. The numbers of distinct triples at k=2,3,4,5 are respectively 4,20,64,272, equal to the numbers of reflection classes. The single-edge tree is immediate. The checker includes the finite base cases.

## Unequal leaf counts

Under Theorem 2, the known undirected profile gives the sets Sᵣ of possible intact weights for each interval length r. For a required solid of length r losing j leaves, sum the observed block statistics over sizes in Sᵣ−j, keeping the total vertex count fixed. Only j=0,1 is needed for any individual solid. All used solids have size at least two. With up to two singleton slots, both must be leaves, since a singleton center would also require at least two singleton leaves. In a query specifying two deficient solids, both sizes are −1 modulo d, forcing one leaf removed from each. This also holds for d=2: losing both leaves in one solid cannot produce two odd solids. A single deficiency is likewise recognizable. Restoring those leaves recovers the actual weight of each solid, and the interval condition identifies its length. Thus the aggregated measurement counts exactly the desired named interval placements.

There is a second issue: the pendant signs must be aligned with the *unsigned* leaf-count profile, which might be asymmetric. Assign the numerical mark ε+λ to a distinguished leaf whose sign is ε, with λ=2L+1 and L the total number of leaves. This does not require changing X. For one marker add λ times the constant count to the signed measurement. For its product with a spine crossing add λ times the signed spine crossing. For two named leaves, write x,y for the two targeted signed crossings. When the slots are assigned the other way both crossings are zero. The desired weighted sum is the observed mixed sum of xy, plus λ times the observed sum of x+y, plus λ² times half the number of named partitions. Exactly one of the two assignments hits both targets.

The scalar profile being reconstructed is now gᵢ=fᵢ+λlᵢ. Its total is known. The square measurement with a mark on each side works for every r, including r=1. All three-block formulas work with lengths as small as one, since a single deficient star still has at least two vertices. Thus all VᵢVⱼ follow by cycling R, and all vᵢVⱼ from J_AB without endpoint repairs. The resulting oriented spine and g are determined up to a common reflection. Since |fᵢ|≤L<λ/2, rounding gᵢ/λ recovers lᵢ at the same position; then (lᵢ+fᵢ)/2 counts the inward arrows. For k=2 the square and diagonal mixed measurements already supply the full outer product; k=1 is a star.

For example, alternating leaf counts 2,5 have weights 3,6. An even-length interval of length 2h weighs 9h, and an odd interval of length 2h+1 weighs 9h+3 or 9h+6. This gives arbitrary spine length, repeated unequal counts, and arbitrary arrows.

A further special case permits light stars with lᵢ=1. Suppose the interval and common-divisor hypotheses hold, each lᵢ≥1, and the left-to-right spine signs satisfy sᵣ=s[k−r] for every r. The no-marker measurements already reconstruct that spine. The one-marker measurements with deficient interval length r≥2 are still valid even when lᵢ=1, because there is only one singleton. They give Fᵣ+Gᵣ and sᵣ(Fᵣ−Gᵣ) for the shifted profile. Use the complement at r=1. This recovers every Fᵣ and every gᵢ. Alternating leaf counts 1,3 illustrate this case.

The interval argument does not handle arbitrary profiles. For leaf counts (2,2,5) the weights are (3,3,6). Named solid sizes (6,6) can mean two spine positions followed by one, or one followed by two. The two labelings count the separating edge in opposite directions and cancel in the signed swap. This is a failure of that measurement; the directed-tree conjecture remains open for general caterpillars.

## Reproduction

Run `python3 -B check.py` from this folder. The checker uses cuts of the original unweighted trees to obtain its block measurements. It checks all 360 small comb classes, reconstructs 352 additional test orientations, and checks 24 mixed one-leaf examples with the restricted spine condition. These computations supplement the unbounded proofs. Human review is pending.
