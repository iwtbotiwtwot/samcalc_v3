
## New results for the manuscripts

### TWO-106-A | Exact agreement of the two free walks

**Unconditional · high · outside SAM, arithmetic of walks.** On m=3^a≥9 set q=m/3, r=(m−1)/2. For the uniform lazy walk with one label per jump, T2-C reads V(n)=max(0,⌊(2n−q)/(2q)⌋). For integer k≥0 the inequality V(n)≤k is equivalent to 2n<2kq+m, or n≤r+kq. This is exactly the zero-loss branch of T105-A, with v₃(0)=∞. Multiplying each jump count by the same ternary unit d multiplies the n-step row by dⁿ and leaves this agreement intact. Thus M4 can import the M1 calculation once. At m=9 the first three jumps are 5,8,11, giving the corrected eight-trit cost at n=10.

Artifacts for A–D are links.md (derivations), overview.md, build.py, outbox.jsonl and the entries in the source register with their listed evidence. A uses T2-C, T2-BA and T105-A, mounted at ../../reading/02_RESULTS_INDEX.md lines 133–136 and 214–end and ../../reading/06_RESULTS_INDEX.md lines 75–80.

### TWO-106-B | No finite path budget identifies an unrestricted clock

**Unconditional · highest · outside SAM, statistical decision theory.** Fix a ternary ring m≥9 as above. An observer gets n independent stopped paths from zero under one unknown static T105-O design with hidden copy labels and some killing. Any adaptive readouts obtained from these histories, using common parameter-independent kernels, are allowed. For M distinct staircases near one symmetric target with mean lifetime μ, each within ε in sup survival error, the worst error of identifying the staircase is at least 1−1/M−nμε. Indeed T105-P and independent coupling bound each transcript's distance to the target transcript by nμε. Under that target the probabilities of the M distinct correct decisions sum to at most one. Average the M success bounds and take the least. The argument includes randomized rules.

T105-O permits any finite M by fixing J=1 and varying B, with ε arbitrarily small. Thus for fixed n the minimax error over unrestricted designs is exactly one. For a known finite list of M clocks with unknown implementing weights it is 1−1/M by uniform guessing, even if the common d is disclosed, since C below allows the same d for every alternative. M5 should specify what the observer sees. An exact count row would reveal information suppressed in these experiments.

Artifacts as in A, using T105-O,P,R1–R3 in ../../reading/06_RESULTS_INDEX.md lines 3–8 and 33–56.

### TWO-106-C | A common label budget for physically close alternatives

**Unconditional · highest · outside SAM, constructive combinatorics.** For any finite list of distinct (B,J) in T105-O let K be the largest B⌈r/J⌉+1_{J divides r} in the list and H=3^K. For every d≡1 mod 3 with d≥2H, each clock has symmetric integer weights with 1≤w_i≤d and |w_i/d−1/2|≤H/(2d). At precision K take c_J=3^B and all other c_j=0 modulo H. R1 gives the normalized weights with w₀=1 modulo H. Lift each residue to the nearest representative to d/2. Since w₀ remains 1 modulo H, dividing by it preserves the normalized residues. R2–R3 guarantee the whole staircase. This supplies a concrete common denominator and keeps all retentions in [1/4,3/4]. For K at the boundary, a vanishing residue imposes every required weak inequality through K and every strict one through K−1.

Artifacts as in B. Use as the implementation lemma in M5.

### TWO-106-D | Quadratic path complexity at fixed label count

**Unconditional · highest · outside SAM, statistical decision theory.** Fix m and a list of M≥2 distinct clocks as in C. Suppose d is known, paths record every successful site and the stopping time, and all static weights lie in [d/4,3d/4]. At any fixed worst error α∈(0,1−1/M) the sample complexity of identifying the clock over these T105-O implementations is Θ(d²) as d→∞ through 1 mod 3. For the lower bound compare C to constant half survival. A Bernoulli draw with probability p has relative entropy against half at most 4(p−1/2)² by log x≤x−1. Include attempted jumps in the full record. Conditional jumps cost zero and at most four attempts are expected since killing is at least 1/4. Summing conditional entropies up to truncation and then passing to the full stopped history gives ≤4H²/d² per path. Pinsker and the decision argument of B give error ≥1−1/M−H√(2n)/d.

For the upper bound, to estimate w_i/d use the first attempt to arrive at i on each independent path, counted before deciding survival. If the fatal destination is hidden, instead count paths reaching a prescribed predecessor alive by a fixed shortest route and then test whether the next successful arrival is i on that step. The predecessor event has probability at least 12^(−r) by the survival floor, and the conditional success probability is w_i/(3d). Use the latter procedure for every site. With n paths the probability of fewer than n·12^(−r)/2 predecessor events is at most exp(−n·12^(−r)/8) per site by the binomial lower tail. Given the qualifying set, the sample mean errs by at least 1/(6d) with probability at most 2 exp(−n·12^(−r)/(36d²)). A union bound and rounding after multiplication by 3d recover every integer weight. Evaluate V through time r+r+1 to distinguish the first gain B and next jump gap J. Constants here depend on m and the list. This is a fixed-ring observation result for M5.

Artifacts as in B. This derivation uses no native numerical returns.

### TWO-106-E | Sharp price of a distant arithmetic change

**Unconditional · highest · outside SAM, statistical inverse problems.** This is a candidate lead theorem for a seventh manuscript, *Inferring exact divisibility from killed paths*. Let m=3^a≥9, r=(m−1)/2, q=m/3, d≥13 with d≡1 mod 3, and let w be the least integer ≥d/4 congruent to 1 mod 3. Define s=w/d and the root 0<ρ<1 by ρ+ρ⁻¹=3/s−1. Use the observations of D from zero. Over all symmetric static T105-O implementations with survivals in [1/4,3/4] realizing **either** (B,J)=(1,q) **or** (1,r), the minimax number of paths for worst error α∈(0,1/4] is

    Θ(d² ρ^(−r) log(1/α)),

with absolute constants uniform in m,d,α. This same rate holds for any known finite list containing the pair and restricted to these survival bounds. The hard pair differs by just three retained labels per jump at distances r. The upper bound even recovers the entire integer profile. Keep the actual s in the exponential when m grows.

#### Lower bound

Use profile 0 with all weights w. Its n-step count vector is the free vector times wⁿ, so A gives gap q. Profile 1 increases only w_{±r} by three. The new probabilities stay within the interval since w<d/4+3 and d≥13. Every loss d−w_i is a multiple of three and their sum m(d−w)−6 has valuation one. T105-B gives L(k)=(k+1)r, hence gap r. They disagree already at n=r+q+1.

Before the first attempted arrival at ±r the experiments coincide. For the free lazy walk on the integers let T be the first time it hits either boundary ±r. The probability to attempt that arrival is

    P = E₀[s^(T−1)] = 2ρ^r / (s(1+ρ^(2r))).

Indeed u_x=E_x[s^T] satisfies u_{±r}=1 and 3u_x=s(u_{x−1}+u_x+u_{x+1}). The symmetric solution is (ρ^x+ρ^(−x))/(ρ^r+ρ^(−r)). Up to the first boundary hit there is no wraparound. Even revealing the attempted destination at death, conditional relative entropy is spent only on attempts at the two sites. With the uniform profile as reference, after reaching them there are at most four attempts in expectation including that first one. Each Bernoulli comparison costs at most (3/d)²/[(w+3)/d·(1−(w+3)/d)] ≤48/d². The path divergence is thus at most 192P/d². For n paths, mapping to the decision gives n·192P/d² ≥ (1−2α)log((1−α)/α) by binary data processing. This is the claimed lower rate, also for common randomized processing of the histories.

#### Upper bound

For distance j≥1 choose the predecessor j−1 and use the first time it is reached alive, including time zero. For j=0 start at zero. Given this qualifying event the indicator of a successful next step to j has expectation w_j/(3d), including the self-step at zero. The probability of qualifying is at least ρ^ℓ for ℓ=max(j−1,0). Indeed couple to a constant-s walk lifted to the integers until it reaches +ℓ. Its discounted hitting probability solves the same recurrence on x≤ℓ with value one at ℓ and decay at −∞, hence equals ρ^(ℓ−x). Projection to the ring can only provide earlier opportunities.

Using the binomial and rounding bounds of D, the probability of a wrong weight is at most 3 exp(−nρ^ℓ/(36d²)). Across j=0,…,r there are at most two sites per ℓ by symmetry. Put t=nρ^r/(36d²). Since s≤3/4 gives ρ<1/2, summing errors costs at most 6 Σ_{h≥0} exp(−t·2^h) ≤6/(exp(t)−1). Thus n≥36d²ρ^(−r) log(1+6/α) suffices. Exact iteration of the recovered row gives the first and second positive jumps and hence the clock. No independent choice of starting site was used.

Artifacts for E are links.md, outbox.jsonl and T2-C, T105-A,B,O in the source register, particularly ../../reading/06_RESULTS_INDEX.md lines 159–164 and ../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/REPORT.md section T105-B. The bound is analytic.

### TWO-106-F | Nine-site determinant of the distant pair

**Unconditional · high · outside SAM, exact finite example.** For E at m=9,d=13 take the even per-site coordinates 0 through 4. The final row acts by (4+3g)(x₃+2x₄), the initial row by 4(x₀+2x₁). The engine returned the characteristic polynomial

    x⁵ − (24+6g)x⁴ + (144+84g)x³ + (192−48g)x² − (2304+1536g)x.

The four coefficient valuations after the leading term are (1,2,1,2) at g=0 and (1,1,2,1) at g=1. Applying R2 with B=1 gives J=3 and J=4 respectively. This is an independent determinant check of E for M7.

Artifacts are pair.py, pair.json, pair.submitted.json, pair.return (full return, key TWO106_FAR9, operation GEN3_PARAMETRIC_CHARPOLY, status COMPLETED, native_contract passed, ordinary task with no control_outcome), links.md and T105-R2. The root capabilities wrapper pointed to a missing capability_menu.py. Used the mounted ../../reading/00b_CAPABILITY_MENU.md structure group and ../../../../../ironclad-235-source-clock-20261105T181633Z/CURRENT_REVISION/engines/SLC/MATHEMATICAL.md with the input convention from ../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/retry.py.

### TWO-106-G | Source coverage

**Unconditional · medium · outside SAM, editorial inventory.** The two mounted files agree with the source indexes. M1 to M6 have respectively 14,17,21,26,17,28 primary records. All 66 and 190 distinct filename strings matched by the extension scan resolve under the respective source bases. This counts references by name within each run. M7 reuses E and F with B–D and the source records already assigned to M4 and M5.

Artifacts are audit.py, audit.log, build.py, overview.md, links.md, MANUSCRIPT_INDEX.md, REPORT.md and the two indexes below.

### TWO-106-H | What is lost when only the lifetime is recorded?

**Unconditional · highest · outside SAM, statistical inverse problems.** Keep only the two explicit profiles of E, with d≥28. Let ρ(z) solve ρ(z)+1/ρ(z)=3/z−1 in (0,1), so ρ in E is ρ(s). Record the number L of successful jumps before death, hiding every site. The minimax independent lifetime count at worst error α∈(0,1/4] is

    Θ(d² √r ρ(√s)^(−2r) log(1/α)).

The constants are absolute. Since ρ(z) is the generating function of the time to hit +1 on the free integer walk, strict Cauchy–Schwarz gives ρ(√s)²<ρ(s). Thus recording the path in E saves an exponential factor in the radius. This is a two-point comparison. It supplies a second main theorem for M7.

#### Discounted first-hit energy

Write z=√s, b_j=Pr(T=j) with T the free first hit of either ±r, and D=Σ s^j b_j². Here 1/4≤s<1/4+3/28, z∈[1/2,3/5]. We claim D is between constant multiples of ρ(z)^(2r)/√r. Let a_j be the mass for first hitting +r without the lower barrier. Then b_j≤2a_j by reflection. Successive integer levels have independent identically distributed passage times by translation and the strong Markov property. Their generating function is ρ(z) by the recurrence in E. Consequently z^j a_j/ρ(z)^r is the sum law of r independent passage times tilted by z. The tilted variance is bounded uniformly by convergence of Σ j²(3/5)^j and ρ(z)≥z/3. The tilted probabilities of times 1 and 2 are bounded below by positive constants from the direct and stay-then-right paths.

The largest atom of that sum is O(1/√r). Indeed its one-step characteristic function φ satisfies |φ(t)|²≤1−2p₁p₂(1−cos t) for tilted probabilities p₁,p₂. Integrate |φ(t)|^r on [−π,π] using 1−cos t≥2t²/π². This gives the upper bound on D by multiplying maximum mass by total mass. For the reverse bound, E gives Σ z^j b_j=2ρ(z)^r/(1+ρ(z)^(2r))≥ρ(z)^r. Chebyshev puts all but at most one quarter of the tilted one-sided sum in an interval of O(√r) integers. By domination at least ρ(z)^r/2 of the discounted two-sided mass lies there. Cauchy–Schwarz yields the lower bound.

#### From energy to testing

Let S_i(n)=Pr_i(L≥n), so S₀(n)=s^n. Put δ=3/(ds), so the changed retention is s(1+δ). Define e_n=S₁(n)/s^n−1. Along a free path the relative survival product is (1+δ) to the number of boundary visits through n. On a first visit at j≤n the excess lies between δ and δ(n−j+1)(1+δ)^(n−j). Therefore

    δ b_n ≤ e_n ≤ δ Σ_{j≤n} b_j (n−j+1)(1+δ)^(n−j).

Since z(1+δ)≤3/5+(3/28)/(1/2)<1 uniformly, the discounted right kernel has bounded ℓ¹ norm. The triangle inequality for shifted sequences gives Σ s^n e_n²≤Cδ²D. Taking differences of S_i at successive n and dividing squared differences by (1−s)s^n bounds the lifetime chi-square divergence by C′δ²D.

For the matching separation use f(L)=Σ_{j≤L} b_j in [0,1]. Its expectation increases by at least δD. Under profile zero its second moment is Σ_{i,j} b_i b_j s^max(i,j) ≤ D(1+z)/(1−z), by summing the shifted products of z^j b_j against z^|i−j|. For h the Euclidean distance between the square roots of the two lifetime mass functions, expansion around profile zero yields δD≤2h√E₀[f²]+h². Thus h²≥cδ²D, by splitting at h=√D and using δ≤1. The chi-square upper bound gives the reverse estimate. Here f is a test function only, so no unknown parameters are required beyond the two specified profiles.

Finally affinity 1−h²/2 tensorizes. A likelihood ratio decision has sum of errors at most that affinity to the sample count power. Conversely binary relative entropy of the decision is at least (1−2α)log((1−α)/α) and per-path relative entropy is at most the chi-square bound. These give the claimed order including the confidence factor.

Artifacts are links.md, outbox.jsonl, E and its cited source records. The comparison is analytic and the discrete stopping observation differs from the rate-controlled survival experiments in ../../reading/07_RESULTS_INDEX.md T3-51.

### TWO-106-I | One survival bit at a chosen time

**Unconditional · highest · outside SAM, observation design.** Under H let one independent path answer only whether L≥t, for a positive integer t selected before that path using any past responses. For error α∈(0,1/4] the sharp order is

    Θ(d² r ρ(√s)^(−2r) log(1/α)).

Thus one optimized threshold costs a further factor √r relative to the full lifetime. Adaptation across paths does not change the order. The result applies to the specified two profiles, with the same fixed start.

Indeed H gives max_j z^j b_j ≍ρ(z)^r/√r from the largest-atom upper bound and central mass lower bound. Applying its summable kernel in supremum norm shows max_t z^t e_t ≍δρ(z)^r/√r. At every t the Bernoulli chi-square divergence against profile zero is s^t e_t²/(1−s^t), bounded by a constant times δ²ρ(z)^(2r)/r. Sum the conditional relative entropies over adaptive trials for the lower bound. To attain the rate choose a central t as specified below. If the alternative success probability is at most twice the reference, the squared root-probability difference alone is ≥s^t e_t²/(1+√2)². For larger ratios a separate argument is needed. In fact the time can be chosen with bounded ratio as follows.

In H the maximizing discounted first-hit mass may lie where e_t is large. Restrict to the central interval of O(√r) integers used there, selecting the largest z^t b_t inside it. The convolution bound on e_t together with exponential tail control of the tilted first passage law bounds e_t uniformly on this interval. Here are details. Write μ=zρ′(z)/ρ(z). The quantity log ρ(z)−μ log z is strictly negative (the negative relative entropy of the tilted one-step law against the original law). Its maximum on [1/2,3/5] is negative by continuity and nonconstant passage time. Thus for t=rμ+O(√r), the bound e_t≤Cδρ(z)^r z^(−t)/√r tends uniformly to zero. The finitely many smaller radii have bounded ratios by the same estimate. The selected central t therefore gives squared Hellinger separation at least cδ²ρ(z)^(2r)/r and repeated identical trials suffice.

Artifacts are links.md, H and its cited sources. T3-51 in ../../reading/07_RESULTS_INDEX.md lines 75–80 supplies the comparison with a different survival-bit experiment.

### TWO-106-J | A hidden geometric observation time

**Unconditional · high · outside SAM, observation design.** Replace the chosen time in I by a fresh independent G with Pr(G=j)=(1−u)u^(j−1) on j≥1. Reveal only the bit L≥G. The design parameter u∈[0,1) can depend on past trials. The sharp cost becomes

    Θ(d² r ρ(s)^(−2r) log(1/α)).

The extra exponential loss concerns an unrevealed random time. Revealing G would define a different experiment. This comparison belongs beside the adaptive ring designs in Run 105 THREE, which target size in a continuous-time model.

Under profile zero the success probability is s(1−u)/(1−us), comparable to 1−u and uniformly below one. Its increase under profile one is comparable to δ(1−u)ρ(su)^r/u for 0<u<1, by summing the two inequalities in H with weights (su)^n and using the two-sided hit formula. The upper sum converges uniformly since su(1+δ)≤3/4. At u=0 there is no difference. The success ratio stays bounded since ρ(su)≤uρ(s) by positive passage times. Thus chi-square and squared Hellinger are both comparable to δ²(1−u)ρ(su)^(2r)/u². The bound (1−u)u^(2r−2)≤1/(2r−1) gives the universal information upper bound. Conversely at u=1−1/r the ratio ρ(su)^r/ρ(s)^r is bounded below by a positive constant because the logarithmic derivative is bounded on [3/16,3/5]. The same adaptive lower and fixed-setting upper arguments as in I apply.

Artifacts are links.md, outbox.jsonl and H–I with their cited records. No rate or observation model from another run is implicitly transferred.

### TWO-106-K | Optimal compression to b bits per lifetime

**Unconditional · highest · outside SAM, information and measurement.** Under H allow any randomized encoder mapping each independent L to at most k≥2 symbols. The encoder can be selected from the preceding transcript. There is no private memory of unreported earlier lifetimes. The sharp cost is

    Θ(d² r ρ(√s)^(−2r) log(1/α) / min(k,√r)).

Consequently ⌈(log₂ r)/2⌉ bits per lifetime suffice up to absolute factors, and saving an unbounded number of bits below that boundary loses a diverging factor. Threshold bins attain this order even against arbitrary per-path encoders. This result subsumes I and gives the recording policy for M7.

#### Arbitrary encoder bound

Put A=δρ(z)^r/√r. By H–I, |Pr₁(L=l)−Pr₀(L=l)|≤C A z^l, taking successive differences. A symbol emitted with conditional probabilities a_l∈[0,1] therefore contributes at most

    C A² (Σ a_l z^l)² / Σ a_l z^(2l) ≤ C′ A²

to chi-square against zero, omitting symbols impossible under both. For the inequality expand the square over i≤j, use a_j≤1 and sum z^j from i onward. Thus k symbols cost at most C′kA² in conditional information. The full-lifetime bound of H caps this at order √r A². The relative entropy argument of I now applies.

#### Ordered thresholds attain the rate

The central interval in H has at most C√r integers and carries at least half the discounted one-sided total ρ(z)^r. Each atom is at most C′ρ(z)^r/√r. Discarding all below ρ(z)^r/(4C√r) leaves at least c√r integers. Choose up to k−1 of these, in increasing order. At every selected t we have S₁(t)−S₀(t)≥c A z^t, and S₁(t)≤C S₀(t) by the central bound in I.

Record the bin determined by those thresholds. For each finite lower endpoint u of a bin write h_u for the absolute difference between its two square-root probabilities. At any selected t, summing bin differences gives

    c A ≤ z^(−t) |S₁(t)−S₀(t)| ≤ C Σ_{u≥t} z^(u−t) h_u,

since both bin probabilities are bounded by the corresponding tails at u. Extend h by zero off the endpoints. The ℓ² norm of the right side is at most C/(1−z) times the ℓ² norm of h by summing shifted sequences. Thus the squared Hellinger distance of the bin distributions is at least c′min(k,√r) A². Repeating this fixed encoder achieves the claimed rate. With k=2^b its bin can also be located by b binary comparisons with the same recorded lifetime.

Artifacts are links.md, outbox.jsonl, H–I and their sources. All inequalities assume the path model and two specified alternatives in E and H.

### TWO-106-L | Finite lifetime and quantizer certificates

**Unconditional · high · outside SAM, certified finite comparisons.** Take d=40,w=10 and w′=13 at the two distant sites. The table gives the unique optimal single threshold t for squared root-distance, followed by fractions of the full squared distance retained by that bit and by simple k-bin time partitions. Each displayed decimal is a lower bound with width 10^−9. For k=4,8,16 use k−1 consecutive thresholds beginning at max(1,t−k/2+1). These multiple-threshold designs are explicit examples.

| m | t | one bit | four bins | eight bins | sixteen bins |
|---:|---:|---:|---:|---:|---:|
|9|6|0.591795531|0.852809408|0.992121969|0.999994720|
|27|18|0.474459860|0.738147840|0.957548032|0.998695501|
|81|53|0.323285856|0.522101575|0.803401504|0.979462497|
|243|159|0.198242562|0.326690637|0.554252118|0.850054433|

The same order of m gives r times optimal bit distance squared divided by ρ(1/2)^(2r) equal to 0.168198131, 0.267880591, 0.331993861, 0.359437219 within the same one-sided widths. Replacing r by √r and using full lifetime gives 0.142108315, 0.156592189, 0.162372827, 0.164828937. Use this table with K to show the information recovered by retaining a short time range.

Artifacts are lifetime.py, lifetime.jsonl, lifetime.err (empty), links.md and ../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/samcalc_v3_0.py. The mounted capability menu has no operation for exhaustive per-lifetime threshold optimization with an infinite tail. This independent check iterates symmetric integer rows and uses retained samcalc ternary balls at 6r+120 trits. At n=4r+24, pooling L≥n loses at most S₀(n)+S₁(n) in squared distance by Cauchy–Schwarz and the mass bound. All later bit distances are at most twice that sum since each root difference squared is at most absolute mass difference. The winning lower endpoint exceeds both this bound and every other computed upper endpoint. No native control was declared.

### TWO-106-M | A first-hit approximation misses later visits

**Control / Failed-as-declared · medium · outside SAM, superseded local calculation.** In H at d=40 a preliminary calculation replaced the first selected visit in a product expansion by the first physical hit. This gave a discounted multiplier 1.45414483 and predicted limiting scaled bit separation 0.14993763. Independent unfolded rows reproduced the L bit sequence, reaching 0.35943722. More decisively the discounted excess sum normalized by ρ(1/2)^r at r=40,121 through 5r−1 gave approximately 2.30129427. The missing factor is 1+R≈1.58257569 in N. The finite-order estimates H–K used bounds on **all** visits and are unchanged.

Artifacts are sanity.py, sanity.log, lifetime.py, lifetime.jsonl and links.md. This was an analytic correction checked using independent integer row iteration and Decimal readout, with no engine control declaration or control_outcome.

### TWO-106-N | Exact constants and location of the best threshold

**Unconditional · highest · outside SAM, probability.** In H with fixed d≥28 and r→∞, put z=√s, λ=ρ(z), μ=3/√(9−6z−3z²), σ²=9z(1+z)/(9−6z−3z²)^(3/2). Define

    1+R=3λ/[z(1−λ)],     F=2δ(1+R)/[(1−z)(1−δR)].

Write h² for squared Euclidean distance of square-root mass vectors, without a factor 1/2. The best threshold satisfies t=rμ+o(√r). The exact limits are

    r max_t h²_bit(t) / λ^(2r) → F²/(8πσ²),
    √r h²_lifetime / λ^(2r) → (1−z) F² / [8(1+z)√(πσ²)].

At d=40 they are approximately 0.37552567 and 0.16619797. M7 can use L to display convergence and M to explain the effect of repeated visits.

#### Renewal calculation

Let R_r(u)=Σ_{j≥1}u^j Pr(free walk at either marked site after j steps | start at one of them). Reflection makes the choice of marked site immaterial. Expand the excess product from H by choosing a nonempty subset of marked visit times. The first selected visit is a first hit followed by any unselected return lag, including zero. Each later selected visit has a positive lag. After the last selection the walk continues freely. Thus

    Σ e_n u^n = [2ρ(u)^r/(1+ρ(u)^(2r))] · δ(1+R_r(u))/[(1−u)(1−δR_r(u))].

For |u|≤z the series converge absolutely, since δ z/(1−z)<1. In the limit the marked sites are two adjacent integers in a free infinite line. At each fixed lag this is eventually exact, and the geometric tail gives uniform convergence. At u=z the origin Green value solves the free recurrence with a unit source and equals 3/[z(λ⁻¹−λ)]. Adding the adjacent-site value multiplies by 1+λ, yielding 1+R.

#### Local limit and passage to the two distances

Set a_n=z^n e_n/λ^r. On the circle u=z exp(it) the normalized generating function is φ(t)^r times a uniformly bounded multiplier tending to F as r→∞ and t→0. Here φ(t)=ρ(u)/λ is the characteristic function of the tilted passage time in H. Its log expansion is iμt−σ²t²/2+O(|t|³), by differentiating the quadratic for ρ. The bound |φ(t)|≤exp(−ct²) from H gives by Fourier inversion, uniformly over n,

    √r a_n = F exp(−(n−rμ)²/(2rσ²))/√(2πσ²) + o(1).

Indeed substitute t=v/√r, remove the mean phase and apply dominated convergence in L¹ before taking Fourier coefficients. The sum of a_n is bounded by the renewal expression at z. Hence outside |n−rμ|≤C√r the supremum of √r a_n and the sum √r Σ a_n² there both vanish in the successive limits r→∞, C→∞.

In each such central interval e_n tends uniformly to zero by I, and s^n tends to zero. The bit distance is (1+o(1))λ^(2r) a_n²/4 there. Outside, chi-square bounds it by a constant times λ^(2r) a_n². This yields the maximum and its location. For the lifetime mass at n use the signed difference z^n λ^r (a_n−z a_{n+1}) and the reference mass (1−s)s^n. The central squared distance contribution is (1+o(1))λ^(2r)(a_n−z a_{n+1})²/[4(1−s)]. The adjacent scaled Gaussians agree to o(1) uniformly there. Integrating the squared Gaussian gives 1/(2√(πσ²)), and the same chi-square tail argument controls all remaining n. This establishes both constants.

Artifacts are links.md, sanity.py, sanity.log, L and its data, M and H with the original E pair sources.

### TWO-106-O | Pooling the unobserved fatal destination

**Unconditional · high · outside SAM, observation convention.** For the finite irreducible transition matrix P and survival columns w,v of ../THREE/REPORT.md R106-3S with some killing in both, write z=√(wv) pointwise. When the fatal destination is hidden, the stopped-history affinity deficit D satisfies

    (I−P diag(z))D = 1−Pz−√[(1−Pw)(1−Pv)].

Indeed at state i there is just one death outcome with probabilities (1−Pw)_i and (1−Pv)_i. The other outcomes reveal a surviving destination j and contribute P_ij z_j (1−D_j) to affinity. Summation gives the equation, and the kernel is transient by irreducibility and some killing. The pooled deficit is at most the visible one by Cauchy–Schwarz applied to the death branch. For the pair in E the visible comparison is sufficient for the lower bound and the upper estimator already uses the pooled observations. This clarifies the observation convention in M7.

Artifacts are links.md, outbox.jsonl, ../THREE/REPORT.md R106-3S, ../THREE/outbox.jsonl and T105-P in the register.

### TWO-106-P | Harmonics of the exact integer-time mixing probability

**Unconditional · highest · outside SAM, probability and harmonic analysis.** In M3 take the ternary adjacent-block model T2-T,W,Z,AA,AC. Use G_D=(Z/9)^r × (Z/3)^d with D=d+r−1, C=(3^r−1)/2, h=log(9/7), g=log(81/79), q=7/79. For each sufficiently large integer D set a=D log(3)/h, n=⌊a/q⌋ and r nearest to (gn−D log 3+log 2)/log 3. Define θ={a}, Δ=nq−a, R=C3^D exp(−gn), s=√(nq(1−q)) and let P_D denote the actual exact-mixing probability at n. The centered observable

    Y_D = s√(2π) (−log(P_D)/R−1/2) − Δ + (1−2q)/6

has, for every fixed integer k≥1, the exact Cesàro harmonic

    lim average_D Y_D exp(−2πikθ) = −Γ(1−ikτ)/[(1+ikτ)2πik],    τ=2π/h.

Here averaging runs over consecutive dimensions up to a growing cutoff, omitting a fixed initial segment. This turns the coefficient harmonic in T2-AC into a recovery formula on actual integer-sized group probabilities.

Indeed r/D→g/(qh)−1 in (0,1) by the T2-U crossover, so both ranks grow, R stays bounded away from zero and infinity and Δ is bounded. The Run 104 transfer and expansion give Y_D=F(θ)+o(1) since P_D stays bounded away from zero. Irrationality of log(3)/h follows by prime factorization. Geometric summation gives zero Cesàro mean at each nonzero integer frequency of θ. Apply the absolutely convergent Fourier series of F in T2-AC, passing from finite sums by a uniform tail bound. The result is asymptotic, with no finite dimension cutoff asserted.

Artifacts are links.md, ../../reading/02_RESULTS_INDEX.md T2-T,U,W,Z,AA,AC and ../../../../Run_104/duck_run_20261226T015207Z/peers/TWO/REPORT.md sections Two growing blocks, A periodic effect hidden eighteen decimal places down, and Independent Fourier check and the size of the full oscillation. See the register for scripts and handoffs.

### TWO-106-Q | The rounding artifact starts at frequency 79

**Unconditional · high · outside SAM, negative control for M3.** Drop the subtraction of Δ in P, keeping all other terms and using floor times. The limit changes by zero at positive k not divisible by 79, and by 1/(2πik) at every positive multiple of 79. The mean changes by −7/158. The first harmonic therefore survives without a rounding correction, while high harmonics can be dominated by the arithmetic of observation times.

To see this, a/q is an irrational rotation sampled modulo 79. Thus n mod 79 and u={a/q} have the uniform product limiting law, by geometric sums and interval approximation. Now θ={q(n+u)} and Δ=−qu. Averaging exp(−2πikqn) over the 79 residues gives zero unless 79 divides k. Otherwise integrate −qu exp(−2πikqu) over [0,1], giving 1/(2πik) by parts when k is positive. At k=0 the integral is −q/2. This calculation applies to the prescribed floor rule.

Artifacts are links.md and all P sources. No native task was needed for the symbolic calculation.
