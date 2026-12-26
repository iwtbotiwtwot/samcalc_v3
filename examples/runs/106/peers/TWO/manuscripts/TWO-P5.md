# How much of a killed walk must be observed?

Sean Brady  
December 26, 2026

## Abstract

A change of three labels at the two farthest sites of a ring changes the entire divisibility schedule. The number of independent observations needed to detect it grows exponentially with radius. Recording only lifetime changes the exponential base. Quantizing each lifetime to about half the logarithm of the radius in bits preserves the full lifetime rate. We derive the exact limiting constants for a lifetime and for its best single threshold.

## A. Model and arithmetic background

Set m=3^a≥9, q=m/3 and r=(m−1)/2. Start at zero on the cyclic group of order m. At each attempt choose a jump among −1,0,1 and a label among 1,…,d independently and uniformly. A jump arriving at i survives if its label belongs to a fixed set of size w_i. A failed jump ends the history. Assume w_i=w_{−i}, 1≤w_i≤d, and w_i≡d≡1 modulo 3. The observer sees successful locations and the lifetime L, the number of successes before death, or a specified coarsening. All trials are independent. The fatal destination and labels are hidden.

Let V(t) be the common ternary valuation of the surviving endpoint counts at step t, the minimum over coordinates. A clock (B,J) means

    V(t)=B max(0,⌈(t−r)/J⌉),  B≥1, 1≤J≤r.

In the statistical model the error is the largest probability of an incorrect decision over the indicated parameter set. We use natural logarithms. For two mass functions define h²=Σ(√p_i−√q_i)², so affinity equals 1−h²/2. A deterministic or randomized observation kernel cannot increase relative entropy. Conditional relative entropies add along an adaptive experiment.

The following arithmetic facts from *Inverse design of divisibility in killed walks* specify the parameter sets. On the reflection-even space write det(I−xT)=1+Σ_{j=1}^r c_j x^j for the count transition T. Its last possible term at degree r+1 vanishes. Normalize the weights by w₀ modulo 3^K. In these coordinates the r independent weights congruent to one are in bijection with the r coefficient residues divisible by three. The clock criterion is

    v₃(c_j)≥B⌈j/J⌉,   v₃(c_J)=B,

with strict inequality at larger multiples of J. Precision K=B⌈r/J⌉+1_{J divides r} suffices. These are the coefficient bijection and staircase tests of that paper. An overall ternary unit does not change the valuations.

For uniform weights the gap is q at gain one. Indeed, in the polynomial count basis Y=x−1 the free step has leading term Y² on assigning weight one to Y and 2q to 3. The reduction of Y^m modulo x^m−1 has unique term of least weight −3Y^q up to a ternary unit, by the binomial coefficient valuations. Thus V(n)=max(0,⌊(2n−q)/(2q)⌋), and the last time V≤k is r+kq. At this last time the stripped vector is constant nonzero modulo three.

When the sum of discarded counts has valuation one, the last time is instead (k+1)r. To see this divide out d at each step and expand the product in marks corresponding to the discarded fractions. Each mark costs at least one ternary factor. A term with j marks and cost at most k has j+1 free segments with total length at most (j+1)r+(k−j)q. The maximum requires j=k and every segment of length r. The free matrix to that power is all ones modulo three, so summing over the k marked sites gives a nonzero stripped coefficient precisely under the stated sum condition. Endpoints at later times all have higher valuation. This establishes the two clock identities used in E.

Two profiles within ε in sup norm of survival can be coupled by common jumps and uniform survival draws. Until the first disagreement each attempt costs at most ε in discrepancy probability. Summation gives a total variation bound με when the reference profile has expected number μ of attempts through death. This mean is finite on a finite connected ring with some killing.

### Sample cost comparison

For the two profiles of E with d≥28 and 0<α≤1/4 the following factors multiply d² log(1/α) up to absolute constants. Put s=w/d for the least admissible w≥d/4, and let ρ(u) be the smaller positive root of ρ+ρ⁻¹=3/u−1.

| Observation per trial | Remaining sample factor up to absolute constants | Result |
|---|---|---|
| Successful site history and lifetime | ρ(s)^(−r) | E |
| Lifetime alone | √r ρ(√s)^(−2r) | H |
| k≥2 lifetime symbols | r ρ(√s)^(−2r)/min(k,√r) | K |
| One chosen threshold | r ρ(√s)^(−2r) | I |
| One hidden geometric deadline bit | r ρ(s)^(−2r) | J |

## B. No finite path budget identifies an unrestricted clock

Fix a ternary ring m≥9 as above. An observer gets n independent stopped paths from zero under one unknown static design with hidden copy labels and some killing. Any adaptive readouts obtained from these histories, using common parameter-independent kernels, are allowed. For M distinct staircases near one symmetric target with mean lifetime μ, each within ε in sup survival error, the worst error of identifying the staircase is at least 1−1/M−nμε. Coupling the n trials independently bounds the transcript distance by nμε. Under that target the probabilities of the M distinct correct decisions sum to at most one. Average the M success bounds and take the least. The argument includes randomized rules.

The coefficient construction permits any finite M by fixing J=1 and varying B, with ε arbitrarily small. Thus for fixed n the minimax error over unrestricted designs is exactly one. The supremum here includes all allowed label counts d. For a known finite list of M clocks with unknown implementing weights it is 1−1/M by uniform guessing, even if the common d is disclosed, since C below allows the same d for every alternative. An exact count row would reveal information suppressed in these experiments.

## C. A common label budget for physically close alternatives

For any finite list of distinct (B,J) in section A let K be the largest B⌈r/J⌉+1_{J divides r} in the list and H=3^K. For every d≡1 mod 3 with d≥2H, each clock has symmetric integer weights with 1≤w_i≤d and |w_i/d−1/2|≤H/(2d). At precision K take c_J=3^B and all other c_j=0 modulo H. The coefficient bijection gives the normalized weights with w₀=1 modulo H. Lift each residue to the nearest representative to d/2. Since w₀ remains 1 modulo H, dividing by it preserves the normalized residues. The precision and staircase tests guarantee the whole staircase. This supplies a concrete common denominator and keeps all retentions in [1/4,3/4]. For K at the boundary, a vanishing residue imposes every required weak inequality through K and every strict one through K−1.

## D. Quadratic dependence on the label count at fixed ring size

Fix m and a list of M≥2 distinct clocks as in C. Suppose d is known, paths record every successful site and the stopping time, and all static weights lie in [d/4,3d/4]. At any fixed worst error α∈(0,1−1/M) the sample complexity of identifying the clock over these static implementations is Θ(d²) as d→∞ through 1 mod 3. For the lower bound compare C to constant half survival. A Bernoulli draw with probability p has relative entropy against half at most 4(p−1/2)² by log x≤x−1. Include attempted jumps in the full record. Conditional jumps cost zero and at most four attempts are expected since killing is at least 1/4. Summing conditional entropies up to truncation and then passing to the full stopped history gives ≤4H²/d² per path. Pinsker and the decision argument of B give error ≥1−1/M−H√(2n)/d.

For the upper bound, to estimate w_i/d use the first attempt to arrive at i on each independent path, counted before deciding survival. If the fatal destination is hidden, instead count paths reaching a prescribed predecessor alive by a fixed shortest route and then test whether the next successful arrival is i on that step. The predecessor event has probability at least 12^(−r) by the survival floor, and the conditional success probability is w_i/(3d). Use the latter procedure for every site. With n paths the probability of fewer than n·12^(−r)/2 predecessor events is at most exp(−n·12^(−r)/8) per site by the binomial lower tail. Given the qualifying set, the sample mean errs by at least 1/(6d) with probability at most 2 exp(−n·12^(−r)/(36d²)). A union bound and rounding after multiplication by 3d recover every integer weight. Evaluate V through time r+r+1 to distinguish the first gain B and next jump gap J. Constants here depend on m and the list.

## E. Sharp price of a distant arithmetic change

Let m=3^a≥9, r=(m−1)/2, q=m/3, d≥13 with d≡1 mod 3, and let w be the least integer ≥d/4 congruent to 1 mod 3. Define s=w/d and the root 0<ρ<1 by ρ+ρ⁻¹=3/s−1. Use the observations of D from zero. Over all symmetric static implementations with survivals in [1/4,3/4] realizing **either** (B,J)=(1,q) **or** (1,r), the minimax number of paths for worst error α∈(0,1/4] is

    Θ(d² ρ^(−r) log(1/α)),

with absolute constants uniform in m,d,α. This same rate holds for any known finite list containing the pair and restricted to these survival bounds. The hard pair differs by just three retained labels per jump at distances r. The upper bound even recovers the entire integer profile. Keep the actual s in the exponential when m grows.

#### Lower bound

Use profile 0 with all weights w. Its n-step count vector is the free vector times wⁿ, so A gives gap q. Profile 1 increases only w_{±r} by three. The new probabilities stay within the interval since w<d/4+3 and d≥13. Every loss d−w_i is a multiple of three and their sum m(d−w)−6 has valuation one. The marked expansion in A gives (k+1)r as the last time V≤k, hence gap r. They disagree already at n=r+q+1.

Before the first attempted arrival at ±r the experiments coincide. For the free lazy walk on the integers let T be the first time it hits either boundary ±r. The probability to attempt that arrival is

    P = E₀[s^(T−1)] = 2ρ^r / (s(1+ρ^(2r))).

Indeed u_x=E_x[s^T] satisfies u_{±r}=1 and 3u_x=s(u_{x−1}+u_x+u_{x+1}). The symmetric solution is (ρ^x+ρ^(−x))/(ρ^r+ρ^(−r)). Up to the first boundary hit there is no wraparound. Even revealing the attempted destination at death, conditional relative entropy is spent only on attempts at the two sites. With the uniform profile as reference, after reaching them there are at most four attempts in expectation including that first one. Each Bernoulli comparison costs at most (3/d)²/[(w+3)/d·(1−(w+3)/d)] ≤48/d². The path divergence is thus at most 192P/d². For n paths, mapping to the decision gives n·192P/d² ≥ (1−2α)log((1−α)/α) by binary data processing. This is the claimed lower rate, also for common randomized processing of the histories.

#### Upper bound

For distance j≥1 choose the predecessor j−1 and use the first time it is reached alive, including time zero. For j=0 start at zero. Given this qualifying event the indicator of a successful next step to j has expectation w_j/(3d), including the self-step at zero. The probability of qualifying is at least ρ^ℓ for ℓ=max(j−1,0). Indeed couple to a constant-s walk lifted to the integers until it reaches +ℓ. Its discounted hitting probability solves the same recurrence on x≤ℓ with value one at ℓ and decay at −∞, hence equals ρ^(ℓ−x). Projection to the ring can only provide earlier opportunities.

Using the binomial and rounding bounds of D, the probability of a wrong weight is at most 3 exp(−nρ^ℓ/(36d²)). Across j=0,…,r there are at most two sites per ℓ by symmetry. Put t=nρ^r/(36d²). Since s≤3/4 gives ρ<1/2, summing errors costs at most 6 Σ_{h≥0} exp(−t·2^h) ≤6/(exp(t)−1). Thus n≥36d²ρ^(−r) log(1+6/α) suffices. Exact iteration of the recovered row gives the first and second positive jumps and hence the clock. No independent choice of starting site was used.

## F. Nine-site determinant of the distant pair

For E at m=9,d=13 take the even per-site coordinates 0 through 4. The final row acts by (4+3g)(x₃+2x₄), the initial row by 4(x₀+2x₁). The folded transition has the characteristic polynomial

    x⁵ − (24+6g)x⁴ + (144+84g)x³ + (192−48g)x² − (2304+1536g)x.

The four coefficient valuations after the leading term are (1,2,1,2) at g=0 and (1,1,2,1) at g=1. Applying the staircase test with B=1 gives J=3 and J=4 respectively. This is an independent determinant check of E.

### G. Why the finite precision test works

Let A be the free count transition for one copy per jump and T=diag(w)A. Restrict to reflection-even vectors. Modulo three this space has the orbit basis e₀,Ae₀,…,A^r e₀ since in Y=x−1 the successive lowest degrees are 0,2,…,2r (A=Y²/x mod 3 and Y^m=0). Thus the first r+1 orbit vectors for T also give an integral basis at three. Write det(I−zT)=1+Σ c_j z^j. The last coefficient c_(r+1) vanishes exactly, since the free even eigenvector with values 2,−1,−1 repeated is killed by A. All coefficients of positive degree vanish mod 3.

In fact c₁,…,c_r can be prescribed independently to any finite ternary precision subject only to those first digits. Change w by 3^k u for symmetric u, k≥1. Modulo 3^(k+1) the changes in c_j divided by 3^k are

    −tr_even(diag(u)A^j) = −Σ_i u_i ((A^j)₀₀+(A^j)₀,₂ᵢ)/2  mod 3.

Expand the determinant to first order, using the free inverse series and the reflection projector. The r rows are independent. Indeed the vectors A^j e₀ for j=1,…,r are independent by their lowest degrees. The map f↦(f(0)+f(2i))_i is invertible since doubling permutes sites and the value at zero recovers f(0) by division by two. The pairing on even vectors is nondegenerate since paired sites have multiplicity two. Thus a single fixed right inverse over the field of three elements sets one new digit at every round.

The kernel of the derivative consists of constant directions. Indeed multiplying every weight by the same unit multiplies each coefficient of degree j by the jth power of the unit, and every such coefficient with j>0 vanishes modulo three. The kernel has dimension one by rank. Fixing w₀=1 removes the kernel at each lift.

Let L_*(k) denote the last time V≤k. With F(z)=1/det(I−zT)=Σ f_i z^i the following identity holds.

    L_*(k)=r+max{i : v₃(f_i)≤k}.

Indeed the matrix resolvent acting on the starting vector is F times an integral polynomial vector of degree at most r by the adjugate formula. In the orbit basis its top coordinate is exactly z^r F. The numerator is determined through degree r by the initial orbit vectors. The maximum is finite since the c_j vanish mod 3. This yields the identity in both directions.

The desired last times are r+J floor(k/B). They are equivalent to v₃(f_i)≥B ceil(i/J) with equality at every positive multiple of J. The lower bounds pass in either direction through inversion of constant-one series by subadditivity of the ceiling. Under those bounds, retain just the coefficients at i=lJ, divide by 3^(lB), and reduce modulo three. This operation respects multiplication because any pair of nonmultiples summing to a multiple incurs an extra B. The two resulting series are reciprocal over the field of three elements. The one from F must have no zero coefficients. A constant denominator fails immediately. For denominator degree D≥2 the order-D recurrence on D consecutive terms is invertible since its last coefficient is nonzero. The initial state padded with D−1 zeros followed by 1 therefore returns in finite time. A zero must occur. Exactly degree one works, giving the claimed conditions. This resolves cancellations that a slope test alone misses.

Each weak inequality in A requires the first B⌈j/J⌉ digits to vanish. Each strict inequality at a multiple of J requires one additional zero, and equality at J requires a nonzero digit in position B. Taking the largest required precision gives C.

## H. What is lost when only the lifetime is recorded?

Keep only the two explicit profiles of E, with d≥28. Let ρ(z) solve ρ(z)+1/ρ(z)=3/z−1 in (0,1), so ρ in E is ρ(s). Record the number L of successful jumps before death, hiding every site. The minimax independent lifetime count at worst error α∈(0,1/4] is

    Θ(d² √r ρ(√s)^(−2r) log(1/α)).

The constants are absolute. Since ρ(z) is the generating function of the time to hit +1 on the free integer walk, strict Cauchy–Schwarz gives ρ(√s)²<ρ(s). Thus recording the path in E saves an exponential factor in the radius. This is a two-point comparison.

#### Discounted first-hit energy

Write z=√s, b_j=Pr(T=j) with T the free first hit of either ±r, and D=Σ s^j b_j². Here 1/4≤s<1/4+3/28, z∈[1/2,3/5]. We claim D is between constant multiples of ρ(z)^(2r)/√r. Let a_j be the mass for first hitting +r without the lower barrier. Then b_j≤2a_j by reflection. Successive integer levels have independent identically distributed passage times by translation and the strong Markov property. Their generating function is ρ(z) by the recurrence in E. Consequently z^j a_j/ρ(z)^r is the sum law of r independent passage times tilted by z. The tilted variance is bounded uniformly by convergence of Σ j²(3/5)^j and ρ(z)≥z/3. The tilted probabilities of times 1 and 2 are bounded below by positive constants from the direct and stay-then-right paths.

The largest atom of that sum is O(1/√r). Indeed its one-step characteristic function φ satisfies |φ(t)|²≤1−2p₁p₂(1−cos t) for tilted probabilities p₁,p₂. Integrate |φ(t)|^r on [−π,π] using 1−cos t≥2t²/π². This gives the upper bound on D by multiplying maximum mass by total mass. For the reverse bound, E gives Σ z^j b_j=2ρ(z)^r/(1+ρ(z)^(2r))≥ρ(z)^r. Chebyshev puts all but at most one quarter of the tilted one-sided sum in an interval of O(√r) integers. By domination at least ρ(z)^r/2 of the discounted two-sided mass lies there. Cauchy–Schwarz yields the lower bound.

#### From energy to testing

Let S_i(n)=Pr_i(L≥n), so S₀(n)=s^n. Put δ=3/(ds), so the changed retention is s(1+δ). Define e_n=S₁(n)/s^n−1. Along a free path the relative survival product is (1+δ) to the number of boundary visits through n. On a first visit at j≤n the excess lies between δ and δ(n−j+1)(1+δ)^(n−j). Therefore

    δ b_n ≤ e_n ≤ δ Σ_{j≤n} b_j (n−j+1)(1+δ)^(n−j).

Since z(1+δ)≤3/5+(3/28)/(1/2)<1 uniformly, the discounted right kernel has bounded ℓ¹ norm. The triangle inequality for shifted sequences gives Σ s^n e_n²≤Cδ²D. Taking differences of S_i at successive n and dividing squared differences by (1−s)s^n bounds the lifetime chi-square divergence by C′δ²D.

For the matching separation use f(L)=Σ_{j≤L} b_j in [0,1]. Its expectation increases by at least δD. Under profile zero its second moment is Σ_{i,j} b_i b_j s^max(i,j) ≤ D(1+z)/(1−z), by summing the shifted products of z^j b_j against z^|i−j|. For h the Euclidean distance between the square roots of the two lifetime mass functions, expansion around profile zero yields δD≤2h√E₀[f²]+h². Thus h²≥cδ²D, by splitting at h=√D and using δ≤1. The chi-square upper bound gives the reverse estimate. Here f is a test function only, so no unknown parameters are required beyond the two specified profiles.

Finally affinity 1−h²/2 tensorizes. A likelihood ratio decision has sum of errors at most that affinity to the sample count power. Conversely binary relative entropy of the decision is at least (1−2α)log((1−α)/α) and per-path relative entropy is at most the chi-square bound. These give the claimed order including the confidence factor.

## I. One survival bit at a chosen time

Under H let one independent path answer only whether L≥t, for a positive integer t selected before that path using any past responses. For error α∈(0,1/4] the sharp order is

    Θ(d² r ρ(√s)^(−2r) log(1/α)).

Thus one optimized threshold costs a further factor √r relative to the full lifetime. Adaptation across paths does not change the order. The result applies to the specified two profiles, with the same fixed start.

Indeed H gives max_j z^j b_j ≍ρ(z)^r/√r from the largest-atom upper bound and central mass lower bound. Applying its summable kernel in supremum norm shows max_t z^t e_t ≍δρ(z)^r/√r. At every t the Bernoulli chi-square divergence against profile zero is s^t e_t²/(1−s^t), bounded by a constant times δ²ρ(z)^(2r)/r. Sum the conditional relative entropies over adaptive trials for the lower bound. To attain the rate choose a central t as specified below. If the alternative success probability is at most twice the reference, the squared root-probability difference alone is ≥s^t e_t²/(1+√2)². For larger ratios a separate argument is needed. In fact the time can be chosen with bounded ratio as follows.

In H the maximizing discounted first-hit mass may lie where e_t is large. Restrict to the central interval of O(√r) integers used there, selecting the largest z^t b_t inside it. The convolution bound on e_t together with exponential tail control of the tilted first passage law bounds e_t uniformly on this interval. Here are details. Write μ=zρ′(z)/ρ(z). The quantity log ρ(z)−μ log z is strictly negative (the negative relative entropy of the tilted one-step law against the original law). Its maximum on [1/2,3/5] is negative by continuity and nonconstant passage time. Thus for t=rμ+O(√r), the bound e_t≤Cδρ(z)^r z^(−t)/√r tends uniformly to zero. The finitely many smaller radii have bounded ratios by the same estimate. The selected central t therefore gives squared Hellinger separation at least cδ²ρ(z)^(2r)/r and repeated identical trials suffice.

## J. A hidden geometric observation time

Replace the chosen time in I by a fresh independent G with Pr(G=j)=(1−u)u^(j−1) on j≥1. Reveal only the bit L≥G. The design parameter u∈[0,1) can depend on past trials. The sharp cost becomes

    Θ(d² r ρ(s)^(−2r) log(1/α)).

The extra exponential loss concerns an unrevealed random time. Revealing G would define a different experiment.

Under profile zero the success probability is s(1−u)/(1−us), comparable to 1−u and uniformly below one. Its increase under profile one is comparable to δ(1−u)ρ(su)^r/u for 0<u<1, by summing the two inequalities in H with weights (su)^n and using the two-sided hit formula. The upper sum converges uniformly since su(1+δ)≤3/4. At u=0 there is no difference. The success ratio stays bounded since ρ(su)≤uρ(s) by positive passage times. Thus chi-square and squared Hellinger are both comparable to δ²(1−u)ρ(su)^(2r)/u². The bound (1−u)u^(2r−2)≤1/(2r−1) gives the universal information upper bound. Conversely at u=1−1/r the ratio ρ(su)^r/ρ(s)^r is bounded below by a positive constant because the logarithmic derivative is bounded on [3/16,3/5]. The same adaptive lower and fixed-setting upper arguments as in I apply.

## K. Optimal compression to b bits per lifetime

Under H allow any randomized encoder mapping each independent L to at most k≥2 symbols. The encoder can be selected from the preceding transcript. There is no private memory of unreported earlier lifetimes. The sharp cost is

    Θ(d² r ρ(√s)^(−2r) log(1/α) / min(k,√r)).

Consequently ⌈(log₂ r)/2⌉ bits per lifetime suffice up to absolute factors, and saving an unbounded number of bits below that boundary loses a diverging factor. Threshold bins attain this order even against arbitrary per-path encoders. This result subsumes I and gives a recording policy.

#### Arbitrary encoder bound

Put A=δρ(z)^r/√r. By H–I, |Pr₁(L=l)−Pr₀(L=l)|≤C A z^l, taking successive differences. A symbol emitted with conditional probabilities a_l∈[0,1] therefore contributes at most

    C A² (Σ a_l z^l)² / Σ a_l z^(2l) ≤ C′ A²

to chi-square against zero, omitting symbols impossible under both. For the inequality expand the square over i≤j, use a_j≤1 and sum z^j from i onward. Thus k symbols cost at most C′kA² in conditional information. The full-lifetime bound of H caps this at order √r A². The relative entropy argument of I now applies.

#### Ordered thresholds attain the rate

The central interval in H has at most C√r integers and carries at least half the discounted one-sided total ρ(z)^r. Each atom is at most C′ρ(z)^r/√r. Discarding all below ρ(z)^r/(4C√r) leaves at least c√r integers. Choose up to k−1 of these, in increasing order. At every selected t we have S₁(t)−S₀(t)≥c A z^t, and S₁(t)≤C S₀(t) by the central bound in I.

Record the bin determined by those thresholds. For each finite lower endpoint u of a bin write h_u for the absolute difference between its two square-root probabilities. At any selected t, summing bin differences gives

    c A ≤ z^(−t) |S₁(t)−S₀(t)| ≤ C Σ_{u≥t} z^(u−t) h_u,

since both bin probabilities are bounded by the corresponding tails at u. Extend h by zero off the endpoints. The ℓ² norm of the right side is at most C/(1−z) times the ℓ² norm of h by summing shifted sequences. Thus the squared Hellinger distance of the bin distributions is at least c′min(k,√r) A². Repeating this fixed encoder achieves the claimed rate. With k=2^b its bin can also be located by b binary comparisons with the same recorded lifetime.

## L. Finite lifetime and quantizer certificates

Take d=40,w=10 and w′=13 at the two distant sites. The table gives the unique optimal single threshold t for squared root-distance, followed by fractions of the full squared distance retained by that bit and by simple k-bin time partitions. Each displayed decimal is a lower bound with width 10^−9. For k=4,8,16 use k−1 consecutive thresholds beginning at max(1,t−k/2+1). These multiple-threshold designs are explicit examples.

| m | t | one bit | four bins | eight bins | sixteen bins |
|---:|---:|---:|---:|---:|---:|
|9|6|0.591795531|0.852809408|0.992121969|0.999994720|
|27|18|0.474459860|0.738147840|0.957548032|0.998695501|
|81|53|0.323285856|0.522101575|0.803401504|0.979462497|
|243|159|0.198242562|0.326690637|0.554252118|0.850054433|

The same order of m gives r times optimal bit distance squared divided by ρ(1/2)^(2r) equal to 0.168198131, 0.267880591, 0.331993861, 0.359437219 within the same one-sided widths. Replacing r by √r and using full lifetime gives 0.142108315, 0.156592189, 0.162372827, 0.164828937.

The calculation uses integer endpoint rows with outward rounding of square roots at 6r+120 ternary places. At n=4r+24, pooling L≥n loses at most S₀(n)+S₁(n) in squared distance by the mass bound. Later threshold distances are at most twice that sum. Each winning lower bound exceeds every competing upper bound.

## M. A first-hit approximation misses later visits

In H at d=40 a preliminary calculation replaced the first selected visit in a product expansion by the first physical hit. This gave a discounted multiplier 1.45414483 and predicted limiting scaled bit separation 0.14993763. Independent unfolded rows reproduced the L bit sequence, reaching 0.35943722. More decisively the discounted excess sum normalized by ρ(1/2)^r at r=40,121 through 5r−1 gave approximately 2.30129427. The missing factor is 1+R≈1.58257569 in N. The finite-order estimates H–K used bounds on **all** visits and are unchanged.

## N. Exact constants and location of the best threshold

In H with fixed d≥28 and r→∞, put z=√s, λ=ρ(z), μ=3/√(9−6z−3z²), σ²=9z(1+z)/(9−6z−3z²)^(3/2). Define

    1+R=3λ/[z(1−λ)],     F=2δ(1+R)/[(1−z)(1−δR)].

Write h² for squared Euclidean distance of square-root mass vectors, without a factor 1/2. The best threshold satisfies t=rμ+o(√r). The exact limits are

    r max_t h²_bit(t) / λ^(2r) → F²/(8πσ²),
    √r h²_lifetime / λ^(2r) → (1−z) F² / [8(1+z)√(πσ²)].

At d=40 they are approximately 0.37552567 and 0.16619797.

#### Renewal calculation

Let R_r(u)=Σ_{j≥1}u^j Pr(free walk at either marked site after j steps | start at one of them). Reflection makes the choice of marked site immaterial. Expand the excess product from H by choosing a nonempty subset of marked visit times. The first selected visit is a first hit followed by any unselected return lag, including zero. Each later selected visit has a positive lag. After the last selection the walk continues freely. Thus

    Σ e_n u^n = [2ρ(u)^r/(1+ρ(u)^(2r))] · δ(1+R_r(u))/[(1−u)(1−δR_r(u))].

For |u|≤z the series converge absolutely, since δ z/(1−z)<1. In the limit the marked sites are two adjacent integers in a free infinite line. At each fixed lag this is eventually exact, and the geometric tail gives uniform convergence. At u=z the origin Green value solves the free recurrence with a unit source and equals 3/[z(λ⁻¹−λ)]. Adding the adjacent-site value multiplies by 1+λ, yielding 1+R.

#### Local limit and passage to the two distances

Set a_n=z^n e_n/λ^r. On the circle u=z exp(it) the normalized generating function is φ(t)^r times a uniformly bounded multiplier tending to F as r→∞ and t→0. Here φ(t)=ρ(u)/λ is the characteristic function of the tilted passage time in H. Its log expansion is iμt−σ²t²/2+O(|t|³), by differentiating the quadratic for ρ. The bound |φ(t)|≤exp(−ct²) from H gives by Fourier inversion, uniformly over n,

    √r a_n = F exp(−(n−rμ)²/(2rσ²))/√(2πσ²) + o(1).

Indeed substitute t=v/√r, remove the mean phase and apply dominated convergence in L¹ before taking Fourier coefficients. The sum of a_n is bounded by the renewal expression at z. Hence outside |n−rμ|≤C√r the supremum of √r a_n and the sum √r Σ a_n² there both vanish in the successive limits r→∞, C→∞.

In each such central interval e_n tends uniformly to zero by I, and s^n tends to zero. The bit distance is (1+o(1))λ^(2r) a_n²/4 there. Outside, chi-square bounds it by a constant times λ^(2r) a_n². This yields the maximum and its location. For the lifetime mass at n use the signed difference z^n λ^r (a_n−z a_{n+1}) and the reference mass (1−s)s^n. The central squared distance contribution is (1+o(1))λ^(2r)(a_n−z a_{n+1})²/[4(1−s)]. The adjacent scaled Gaussians agree to o(1) uniformly there. Integrating the squared Gaussian gives 1/(2√(πσ²)), and the same chi-square tail argument controls all remaining n. This establishes both constants.

## O. Pooling the unobserved fatal destination

For a finite irreducible transition matrix P and survival columns w,v with some killing in both, write z=√(wv) pointwise. When the fatal destination is hidden, the stopped-history affinity deficit D satisfies

    (I−P diag(z))D = 1−Pz−√[(1−Pw)(1−Pv)].

Indeed at state i there is just one death outcome with probabilities (1−Pw)_i and (1−Pv)_i. The other outcomes reveal a surviving destination j and contribute P_ij z_j (1−D_j) to affinity. Summation gives the equation, and the kernel is transient by irreducibility and some killing. The pooled deficit is at most the visible one by Cauchy–Schwarz applied to the death branch. For the pair in E the visible comparison is sufficient for the lower bound and the upper estimator already uses the pooled observations.
