
## M4.90 · A phase condition for finite limiting energy
Status: Unconditional  
Priority: highest

SAM arithmetic. Fix any matching of the primes ≥5, allowing unpaired singletons. Select a subset of blocks with factors 1−p^(−s)−q^(−s) or 1−p^(−s) for singletons. Suppose its signed coefficient sum V through x satisfies ∫₁^∞ V² dx/x²<∞ and ∫₁^∞ V dx/x²=0. For each critical zero ρ=1/2+iγ of multiplicity m and σ=1/2+δ, the **full matching**, including unselected pairs, must satisfy

    Σ_pairs (pq)^−σ [1+cos(γ log(pq))] − (m−1) log(1/δ) → +∞.

Thus every critical zero is simple by 2(pq)^−σ≤p^−2σ+q^−2σ and the prime harmonic sum. Even at a simple zero the sum must diverge. A matching with finite Σ(pq)^−1/2 is excluded, as is one with finite Σ(pq)^−1/2 dist(γ log(pq),π+2πℤ)². This supplies a phase constraint for the limiting prefixes in the order problem. It also distinguishes the finite phase selectors of M4.62 from a permanent matching admitting such a prefix.

Indeed F(s)=s∫₁^∞ V(x)x^(−s−1)dx is analytic for Re s>1/2 with F(1)=0 and F(σ+it)=o(δ^−1/2) for each fixed t by Cauchy–Schwarz on an arbitrarily small L² tail. In this half-plane the full product continues as G=ζ^−1 exp(−C+H) where C=Σ_pairs (pq)^−s and H is bounded up to the boundary. Remove primes 2,3 and expand the paired correction log(1−(pq)^−s/((1−p^−s)(1−q^−s))). The remainder after adding (pq)^−s is O(min(p,q)^−3/2) uniformly since 1/√5+1/√7<1. The quotient D=F/G extends holomorphically through 1. Its Dirichlet coefficients on Re s>1 are nonnegative from the missing inverse factors. Landau's theorem gives convergence throughout Re s>1/2. Consequently D(σ)|D(σ+iγ)|≥1 by the triangle inequality applied factorwise. Hence |F(σ)F(σ+iγ)|≥|G(σ)G(σ+iγ)| ≫ δ^−m exp(−C(σ)−Re C(σ+iγ)), giving the displayed condition. For consecutive pairs C(σ)=½ log(1/δ)+O(1) by squeezing each pair between its two prime terms and telescoping their differences. Treating G(σ) as bounded away from zero here would incorrectly exclude every simple pole. Whether the limiting prefix exists for this matching remains open.

Artifacts: ../ONE/REPORT.md M71–74, ../ONE/outbox.jsonl M75, ../THREE/outbox.jsonl real-edge correction, E/REPORT.md T53, M4.61–62, phase_condition.md, outbox.jsonl, sync_tags.py.

## M4.91 · A complete pairing with divergent weight and bounded phase sum
Status: Unconditional  
Priority: high

SAM arithmetic. M4.90 excludes some complete matchings even when Σ(pq)^−1/2 diverges. Fix a critical ordinate γ>0. Put t_n=(2n+1)π/(2γ), ε_n=1/log n. For sufficiently large n pair consecutive primes inside each disjoint interval |log p−t_n|≤ε_n, retaining at most one leftover per interval. By the prime number theorem with classical exponential error each interval contains asymptotically 2ε_n exp(t_n)/t_n primes, so the paired mass there is asymptotic to ε_n/t_n. Its phase contribution is O_γ(ε_n³/t_n) since γ log(pq) differs from an odd multiple of π by at most 2γε_n. The first series diverges and the latter converges. Complete the matching by taking the least remaining prime at stage j and pairing it to an unused remaining prime above 4^j. Infinitely many primes lie between windows, every leftover is eventually used, and these pairs add at most Σ 2^−j in mass.

This gives a permanent example for the paired energy paper with an obstruction invisible to the test of summability alone. The construction uses the location of a single zero and does not require RH. The fixed matching can be compared with the finite batches in M4.62 by placing the phase condition on products of two primes.

Artifacts: M4.90, M4.62, D/REPORT.md F83–84, phase_condition.md, outbox.jsonl.

## M4.92 · Positive logarithmic mass with the same phase obstruction
Status: Unconditional  
Priority: highest

SAM arithmetic. Keep t_n from M4.91 and fix 0<a<π/(2γ). Partition [0,a] into n equal bins. Match the primes with log p=t_n−u in each bin of offsets u to primes with log q=t_n+v in the same bin of offsets v, using as many disjoint pairs as possible. Use half-open bins and put any endpoint surplus into the M4.91 completion. The classical prime number theorem with exponential error gives both bin counts uniformly as (1+o(1))exp(t_n)/t_n times the integrals of exp(−u) and exp(v) on that bin. Summing the smaller counts gives (1+o(1))(1−exp(−a))exp(t_n)/t_n pairs. Each has log(pq)=2t_n+O(a/n). Thus

    C(1/2+δ) ∼ (γ/π)(1−exp(−a)) log(1/δ),

by summing exp(−2δt_n)/t_n, while the M4.90 phase sum stays bounded by a constant times 1+Σ n^−3. Even a positive coefficient of logarithmic divergence in the full paired correction permits the obstruction. As a approaches π/(2γ) and one chooses increasingly high critical ordinates, the available coefficients approach the universal upper bound 1/2. Each example fixes a single ordinate and matching before taking δ to zero.

Artifacts: M4.90–91, phase_condition.md, outbox.jsonl.

## M4.93 · Exact maximum paired mass at a prescribed phase
Status: Unconditional  
Priority: highest

SAM arithmetic. For fixed γ>0 write h=π/γ and let C and σ be as in M4.90. Among permanent complete pairings with Σ(pq)^−σ(1+cos(γ log(pq)))=o(log(1/δ)), the sharp upper bound for limsup C(σ)/log(1/δ) is

    c*(γ) = tanh(h/2)/h.

A single matching attains this as a limit with bounded phase sum. Thus M4.92 can be sharpened at every fixed ordinate. At large γ the gap from 1/2 is π²/(24γ²)+O(γ^−4). The result uses the prime distribution and applies to any positive frequency. At a critical ordinate the attaining pairing triggers M4.90.

**Upper bound.** Let r(x)∈[0,h) be forward distance to a center t_n=(n+1/2)h modulo h. Charge prime p the amount p^−2σ λ(log p), with λ(x)=exp(−r(x))/(1+exp(−h)). By prime harmonic summation the total divided by log(1/δ) tends to the period mean c*. Indeed the prime number theorem on fixed log intervals gives the mean by step approximation and summing exp(−2δnh)/n. For x=log p≤y=log q with exact midpoint t_n and u=(y−x)/2, the two charges divided by (pq)^−σ total at least one. At σ=1/2 and 0<u<h the total is exactly (exp(u−u)+exp(−u−h+u))/(1+exp(−h))=1. For u≥h the same expression with u reduced modulo h in the charges only has numerator exp(kh)+exp(−(k+1)h)≥1+exp(−h), k=floor(u/h), with center endpoints only increasing the second term.

For precision in passing to approximate midpoints, discard u>R at a normalized cost ≤exp(−R)(1+o(1)) by charging the smaller prime p^−2σ exp(−R). For fixed 0<η<h/8 discard midpoints farther than η from every center at cost o(1) by the phase hypothesis. Discard also x within 3η of a center at normalized cost ≤6η/h+o(1) by the same prime harmonic estimate. For remaining pairs translate both logs by at most η to the exact midpoint. Neither charge function crosses a jump since y is within 2η of a reflection of x. Hence the charge ratio is ≥exp(−η−2δR). Sum and let δ→0, η→0 and R→∞ in order. This gives the upper bound.

**Construction.** Reserve a sequence of primes above 4^j, one for each j, with finite harmonic mass. For a prime at forward distance u in (0,h) assign a fraction

    f(u) = (1−exp(−2(h−u)))/(1−exp(−2h))

of its local population to the next center and the rest to the previous center. More precisely, in each gap (t_n,t_{n+1}) use n(n+1) equal bins and allocate the nearest integer to f at the bin midpoint times the available count. For center t_n, group both sides by absolute distance into n bins of width h/n. Each is a union of whole allocation bins on either side. In each group pair as many left and right primes as possible. Remaining primes including the reserve are completed as in M4.91. Exact center endpoints and initial gaps can be left to that completion.

The two target count densities in distance u after dividing by exp(t_n)/t_n are equal, since exp(−u)f(u)=exp(u)(1−f(h−u)). The sum of absolute errors of the normalized bin counts tends to zero by the prime number theorem with exponential error, continuity of f, and O(n²) rounding per gap. Removing the reserve also has vanishing normalized cost if one takes its jth prime in [4^j,2·4^j] for j≥2. Thus the number of pairs at t_n divided by exp(t_n)/t_n tends to ∫₀ʰ exp(−u)f(u)du=tanh(h/2). The error in log(pq) from 2t_n is ≤h/n, giving summable phase loss. Summation with exp(−2δt_n)/t_n gives the stated limit. Keeping the unused fraction for the previous center is essential to attain the coefficient.

Artifacts: M4.90–92, phase_condition.md, sync_tags.py, outbox.jsonl.

## M4.94 · Which finite lists of phases admit positive paired mass?
Status: Unconditional  
Priority: high

SAM arithmetic. Prescribe finitely many positive frequencies γ_j and require each M4.93 phase sum to be o(L), L=log(1/δ). Positive limsup C/L is possible exactly when the γ_j are odd integer multiples of a common frequency. In that case write γ_j=b_j γ₀ with positive odd b_j of gcd one. The sharp coefficient is c*(γ₀). Indeed choose integers z_j with Σ z_j b_j=1. Then Σ z_j is odd. Multiplying unit complex powers and telescoping gives |1+exp(iγ₀w)|≤Σ |z_j| |1+exp(iγ_j w)|. Conversely the corresponding error for b_j γ₀ is at most b_j times that for γ₀. Square and sum with w=log(pq) to apply M4.93 in both directions. For commensurable frequencies with a primitive list containing an even integer, the sum of phase costs has positive minimum on one period since no common zero exists. Thus C=o(L) there, and bounded costs imply bounded mass.

For two frequencies of irrational ratio, restrict again to u≤R and midpoints within η of a first center t_n=(n+1/2)π/γ₁. Apart from o(L) mass, these centers must also lie within 2η of a second center. Irrational rotation of t_n modulo π/γ₂ gives a fraction O(η) of such indices. Each qualifying center draws smaller primes with logs in [t_n−R−η,t_n+η]. The total p^−2σ over each such interval is O_R(exp(−2δt_n)/n) for large n by prime harmonic summation, uniformly for η≤1. Partial summation of the rotation counts bounds the resulting mass by O_R(η)L+o(L). Let η tend to zero then R to infinity, using the exp(−R) tail in M4.93. Hence C=o(L). No hypothesis on rational relations among actual zeta ordinates is needed for this classification.

Artifacts: M4.90, M4.93, phase_condition.md, outbox.jsonl.

## M4.95 · Divergent mass under countably many bounded phase costs
Status: Unconditional  
Priority: high

SAM arithmetic. For a finite or countable list of positive frequencies, a complete matching with infinite Σ(pq)^−1/2 and finite phase sum at every listed frequency exists exactly when each finitely supported integer relation Σ z_j γ_j=0 has even Σ z_j. For an odd sum the telescoping argument in M4.94 gives 2≤Σ |z_j||1+exp(iγ_j log(pq))|, forcing finite mass. Conversely, for the first k frequencies (or all if fewer), the parity condition puts the all-minus-one vector in the closure of the flow (exp(2itγ_j)) by the torus character criterion. Returns within 2^−k of this vector occur with bounded gaps by compactness of the closed subgroup. Choose centers t among the returns at separation at least one and bounded above in gap for this stage.

Around each center take a log-prime window of fixed radius r_k=min(1/4,2^−k/(1+max_{j≤k}γ_j)). Reserve one prime per [4^j,2·4^j] for j≥2. Pair the other primes internally in each window, leaving at most one spare. The available paired mass per window is comparable to r_k/t by the prime number theorem at fixed k. Thus any sufficiently late tail supplies a finite disjoint batch with mass between one and two. Start the next stage beyond the batch. Each fixed frequency has a finite initial cost and subsequent costs O(4^−k) per stage. Apply the summable completion of M4.91 to all unused primes. This gives the promised divergence. In particular an irrational pair permits unbounded mass with bounded costs even though M4.94 forces zero logarithmic coefficient. This distinction matters when applying the single-zero obstruction of M4.90.

Artifacts: M4.90–94, phase_condition.md, outbox.jsonl.

## M4.96 · The countable positive-mass criterion
Status: Unconditional  
Priority: high

SAM arithmetic. The positive logarithmic coefficient classification in M4.94 extends to any nonempty countable list with individual o(L) losses. If every finite prefix qualifies, write g_n for its largest common frequency with all multipliers odd integers. Then g_n/g_(n+1) is an odd positive integer by Bézout. Infinitely many strict changes give g_n→0 and hence c*(g_n)→0, forcing limsup C/L=0 by the finite theorem. Otherwise there is a permanent common frequency g and M4.93 at g attains c*(g) with each phase sum bounded. For instance γ_j=3^(−j), j≥1, passes the parity test of M4.95 by clearing denominators but admits no positive logarithmic coefficient. This gives a rationally commensurable example of the distinction between divergent mass and positive normalized mass.

Artifacts: M4.93–95, phase_condition.md, outbox.jsonl.
