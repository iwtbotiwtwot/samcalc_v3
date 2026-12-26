# TWO | Five manuscripts on mixing, divisibility and measurement

All five papers concern mathematics outside SAM. The working sections M1–M7 below remain searchable. The source register assigns each item to one of those sections. Thus its M number and the following crosswalk determine the paper for every original item, including corrections. The manuscript texts appear after the register.

## TWO-P1 | Approximate uniformity, exact mixing and the last digit

**Question.** When can a distribution that is already near uniform still require almost every fractional digit? **Lead results.** The universal occupancy profile, the binary exception, exact digit collection and the stopping-time collapse. **Sections.** M1 becomes the paper, with the cyclic calculation from M4 as its opening lemma. Move from convolution and denominator reduction to the Poisson profile, the coupon law, and the conditional savings ladder. **Example.** On 531441 sites the sampled distance at twelve steps is 0.366392 against a limiting 1/e. Contrast the quadratic scale of exact mixing. **Sources.** All M1 entries, plus T2-C and TWO-106-A as shared background. Text in manuscripts/TWO-P1.md.

## TWO-P2 | Extinction of Fourier directions in finite Abelian groups

**Question.** Which group structures make the expected survivor count a reliable guide to exact mixing? **Lead results.** The hierarchy, entropy prefix criterion, chart clipping, ternary crossover law and its harmonic recovery. **Sections.** M2 supplies equal factors, exceptional factors and the general hierarchy. M3 supplies the two-block transition and binary comparison, with the integer-time harmonics as the final section. **Example.** At 999 short factors and 40982 steps the perfect probability exceeds 99% while the expected number of surviving primitive directions exceeds 5.54×10³². **Sources.** Every M2 and M3 entry, especially T2-V, AG–AL, W, Z, AA–AF, and TWO-106-P,Q. Text in manuscripts/TWO-P2.md.

## TWO-P3 | Inverse design of divisibility in killed walks

**Question.** How do fixed survival weights and the starting site determine the sequence of common factors, and which prescribed sequences can be realized? **Lead results.** The moment and resonance laws, simultaneous center, inverse coefficient map and sharp precision. **Sections.** M4 gives the forward classification. M5 gives the inverse construction, with the nine-site optimization as a computational appendix. The statistical consequences of M5 move to TWO-P5. **Example.** At nine sites a gain of four every step after step four can be realized with 17107 labels, whereas the least count for gain nine is 1240138651. **Sources.** M4 and M5 in full, notably T2-C, T105-A,F,X,Y,O,R1–R6,S1,T3 and TWO-106-A. Text in manuscripts/TWO-P3.md.

## TWO-P4 | Timed divisibility commands and the cost of a common reset

**Question.** Which irregular schedules admit bounded controllers, and what is the minimum label count for one reset state? **Lead results.** The prime-dependent schedule rule, the nine-site optimum, the period-36 correction and general eventual periodicity. **Sections.** M6 becomes the paper, with feasibility first, controller architecture second and arithmetic lower bounds last. **Example.** The twelve commands for gains one through three and gaps one through four require exactly 1927 labels in the stated architecture. **Sources.** All M6 records, especially T105-Z through Z5 and AA through AD2. Text in manuscripts/TWO-P4.md.

## TWO-P5 | How much of a killed walk must be observed?

**Question.** What does a measurement discard when two divisibility schedules differ only through remote survival weights? **Lead results.** The uniform impossibility bound, sharp path and lifetime rates, optimal b-bit compression and the exact first-passage constants. **Sections.** M7 absorbs the observation consequences of M5. Start with common label budgets, then the far pair, lifetime energy, quantization, hidden deadlines and exact constants. The pooled fatal-site calculation and finite certificates are appendices. **Example.** On 243 sites the best time threshold retains 19.82% of squared Hellinger separation. Sixteen time bins retain 85.01%. **Sources.** TWO-106-B–F,H–O, T105-O,P,B,R1–R3. TWO-106-G is the editorial concordance for all papers. Text in manuscripts/TWO-P5.md.

### Companion papers and scope

THREE 3-P3 treats a single trap and its geometric visit count. The remote pair and the pooled terminal observation belong in TWO-P5. THREE 3-P6 treats unknown size observed through independent survival bits. The arithmetic scheduling question belongs in TWO-P3 and TWO-P4. For these connections see ../THREE/MANUSCRIPT_INDEX.md and outbox.jsonl. There is no duplicate standalone proposal for a shared example. All technical source IDs, controls and file paths stay in this register. Manuscript assembly uses papers.py and build.py.

### TWO-106-R | Manuscript assembly and editions

**Unconditional · high · editorial inventory outside SAM.** The five papers absorb all seven working sections. The standalone reading editions are manuscripts/index.html, manuscripts/TWO-P1.html, manuscripts/TWO-P2.html, manuscripts/TWO-P3.html, manuscripts/TWO-P4.html and manuscripts/TWO-P5.html. Corresponding Markdown files are listed above. Each paper contains author and date, its own abstract, mathematical argument and worked data. Manuscript text is included below so delivery of this report preserves all five drafts. The index retains identifiers and operational provenance separately from the article text.

Artifacts are consolidation.md, overview.md, links.md, papers.py, render.py, render.log, build.py, audit.py, audit.log, READING_NOTES.md, outbox.jsonl, REPORT.md and MANUSCRIPT_INDEX.md, the source register and the two underlying reports identified there. Rebuild with python3 papers.py, python3 render.py, python3 build.py and python3 audit.py in that order. The HTML check validates local navigation, table rows and standalone resources. The source checks compare both mounted indexes with their original files. The derivations from the source reports are retained with editorial revisions and added explanations. No new execution of all prior numerical searches is implied.

### TWO-106-S | Collection handoff

**Unconditional · medium · editorial verification outside SAM.** All ten standalone files matched their archived copies byte for byte. The collection uses papers/TWO-P1.md through papers/TWO-P5.md and the five identically named HTML editions. Use the collection page for navigation among the 24 papers or the local reading index above for these five.

Artifacts are archive_check.py, archive_check.log, ../ONE/Manuscripts.zip, ../ONE/COLLECTION.html, outbox.jsonl and the ten paths under manuscripts/ identified in R and the paper descriptions.

# TWO | Exact mixing, divisibility and observation of walks

All material here concerns probability and combinatorics outside SAM. The manuscript numbers below are editorial proposals. The source register below them assigns every result to a primary paper and preserves its own status and priority. Read the IDs with their run numbers. T2 means Run 104 TWO and T105 means Run 105 TWO.

## M1 | When almost uniform and exactly uniform separate

Use T2-D and F for the empirical Poisson profile at hⁿ comparable with m, then E for the cyclic p-power exact clock at n comparable with m^(p−1). For fixed p≥3 and m=p^a growing, the same independent uniform translation menus exhibit both phenomena. B and A explain the change in observable through digit coverage and minimal denominator. Close with G,H,I on the ternary savings ladder and the last step. Retain the binary doubling-image exception and corrected nine-site count.

## M2 | Direction extinction on finite Abelian groups

Start with J and P for equal factors, recover Q,S for exceptional long factors and finish with AG–AL for a bounded exponent and growing ranks. The two sibling updates min(1,Bm) and Bm/(1+(B−1)m) bracket survival. The prefix test AJ specifies when the raw mean predicts the leading time. V makes the distinction visible at 999 short factors. Include the exact rank and direction censuses.

## M3 | The lattice correction to a mixing window

Build on M2 for two adjacent blocks. T,U identify the transition. W replaces the mean by a nested Poisson probability in the ternary case. X,Y,Z and AA–AD resolve the lattice term and odd powers. Keep the binary rank mark AE–AF separate. Use the harmonic checks to explain how a ripple of order 10^−18 can be resolved. AW identifies the open profile beyond two growing blocks.

## M4 | How local killing changes a common divisor

Begin with T2-C, then T105-A,B,E,F,I. Retain the resonance exception as the central question of the second half. H and X–Y explain the effect of moving the starting site using a common center and clipped delays. Keep the failed first resonance scan and corrected basis with the nine-site census.

## M5 | Prescribing a staircase with static survival weights

T105-O and R1–R3 give existence, characterization and exact precision. Separate frequency under uniform modular weights from minimum labels for an integer realization. S–T3 supply the nine-site optimization and native check. Pair P with the observation results below to distinguish physical survival data from exact label arithmetic.

## M6 | Timed commands and the price of a reset

Lead with T105-Z and its prime-dependent gap restrictions. Prove finite realization before specializing to the common reset ray. AA and AB give the nine-site minimum and period 36 correction. AC extends eventual periodicity, while AD addresses mask radius. Preserve the scope of the one-ray restriction in the title and abstract of the optimization section.

## M7 | Inferring exact divisibility from killed paths

**Highest priority for a new synthesis.** M4 supplies two exact arithmetic clocks. M5 explains why unrestricted hidden labels defeat uniform estimation. Comparing the same two explicit profiles on progressively coarser records gives the following sample costs. The ring has m=3^a≥9 sites and radius r=(m−1)/2. The jumps are lazy and start at zero. At each step every arriving path survives with probability s=w/d, except that the alternative increases survival by 3/d at ±r. Here d≥28 is 1 modulo 3 and w is the least integer ≥d/4 congruent to 1 modulo 3. The two clocks have the same gain one but gaps m/3 and r. Define λ(u) in (0,1) by λ+1/λ=3/u−1. Suppress a common factor d² log(1/α) for worst error α≤1/4.

| Observation per trial | Remaining sample factor up to absolute constants | Result |
|---|---|---|
| Successful site history and lifetime | λ(s)^(−r) | E |
| Lifetime alone | √r λ(√s)^(−2r) | H |
| k≥2 lifetime symbols | r λ(√s)^(−2r)/min(k,√r) | K |
| One chosen threshold | r λ(√s)^(−2r) | I |
| One hidden geometric deadline bit | r λ(s)^(−2r) | J |

Use L as the finite example, M as the calculation correction and N for the exact constants. Related experiments are ../THREE/REPORT.md R106-3A and R106-3S (visit counts and stopped paths) and ../../reading/07_RESULTS_INDEX.md T3-51 (unknown size). The changed parameter in M7 is the arithmetic clock at known size. The observer never needs to see the fatal destination. Source proposals M1–M6 and M7 are indexed separately to preserve these differences.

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

## Source register

Each record below reproduces the source claim and evidence, with its primary manuscript number. For each run resolve all source paths from the printed peer directory, including its own ../../reading references. Local controls keep their source status. The new engine check is TWO-106-F. Run 106 supporting files for every entry are overview.md, links.md, build.py, READING_NOTES.md and outbox.jsonl. REPORT.md and MANUSCRIPT_INDEX.md are identical.

### Run 104 | 53 entries

Base `../../../../Run_104/duck_run_20261226T015207Z/peers/TWO/`. Sources `../../../../Run_104/duck_run_20261226T015207Z/peers/TWO/RESULTS_INDEX.md`, `../../../../Run_104/duck_run_20261226T015207Z/peers/TWO/REPORT.md`, `../../../../Run_104/duck_run_20261226T015207Z/peers/TWO/READING_NOTES.md`, `../../../../Run_104/duck_run_20261226T015207Z/peers/TWO/outbox.jsonl` and `../../reading/02_RESULTS_INDEX.md`.


All entries concern external mathematics, outside SAM. Common calculator artifact for every numerical entry is `samcalc_v2_1.py` (reading 01), with source locations in `READING_NOTES.md`. Peer handoffs covering the main results are in `outbox.jsonl`. No Duck controller tasks or declared engine controls. Paths are relative to TWO.


#### M2 · T2-V | Huge mean in a perfectly mixed majority [CERTIFIED ENCLOSURE]

Unconditional · highest. At p=P=3,r=2,d=999,n=40982, exact probability exceeds 99% while expected surviving primitive directions exceed 5.54×10^32. Exact integer binomial clipping gives B<0.009981381664. The raw expectation alone conceals this behavior.  
Artifacts `REPORT.md` Exact finite thresholds, `explore.py`, `rare.py`, `rare.log`, `bracket.py`, `bracket.json`, `bracket.log`, `outbox.jsonl`.

#### M2 · T2-AG | Finite hierarchy [PROVED]

Unconditional · highest. Every finite Abelian p-group admits order-by-order branching counts B₁=(p^R_j−1)/(p−1), B_i=p^(R_(j−i+1)−1). Distinct child leaf projections are jointly surjective on the parent kernel, allowing scalar binomial thinning and upper clip min(1,Bm).  
Artifacts `REPORT.md` Arbitrary finite Abelian p-groups, `explore.py`, `hierarchy.py`, `hierarchy.json`, `hierarchy.log`, `outbox.jsonl`.

#### M2 · T2-AH | Exact second moment normalization [PROVED]

Unconditional · highest. Across T2-AG siblings, dividing a score sum by 1+(B−1)m preserves equality of first and second moments. The lower survival update Bm/(1+(B−1)m) gives a finite complementary bound. Cruder normalized score gives j/(j+V_j) for no order-j survivors.  
Artifacts `REPORT.md` Two scalar recursions, `explore.py`, `normalize.py`, `normalize.json`, `normalize.log`, `hierarchy.py`, `hierarchy.json`, `hierarchy.log`, `outbox.jsonl`.

#### M2 · T2-AI | General leading law [PROVED]

Unconditional · highest. For fixed p,b and growing group dimension N=sum R_i with convergent rank proportions, T/N converges to the rightmost nonnegative point of F₁. The rate recursion maximizes a clipped continuation minus binomial entropy cost. Lower-order characters vanish above this threshold.  
Artifacts `REPORT.md` Leading time at any fixed exponent, `outbox.jsonl`.

#### M2 · T2-AJ | Prefix criterion [PROVED]

Unconditional · highest. In T2-AI the raw prediction N log p/g is correct iff each cumulative rank fraction from longest down covers KL((α^l−u)/(1−u)||α^l)/g, α=p^(1−p), u=(p−1)!α^b, g=−log(1−u). A path budget representation and conditional survival minimize the total entropy cost.  
Artifacts `REPORT.md` When does the ordinary mean give the right leading time, `explore.py`, `prefix.py`, `prefix.json`, `prefix.log`, `outbox.jsonl`.

#### M2 · T2-AK | Independent level failures [PROVED]

Unconditional · highest. Strictly increasing increments of the T2-AJ entropy fractions permit arbitrary signed perturbations and hence every subset of b−1 failures. At p=2,b=5 four explicit families isolate each single failure and four comparisons pass all levels, certified at 112 trits.  
Artifacts `REPORT.md` Each intermediate depth, `explore.py`, `prefix.py`, `prefix.json`, `prefix.log`, `outbox.jsonl`.

#### M2 · T2-AL | Hierarchy bounds on 2^130 sites [CERTIFIED ENCLOSURE]

Unconditional · highest. At p=2 on profiles (31,21,12,6,2), (45,30,15), (60,40,20,10), 5% early and 95% late sufficient pairs are (1324,1570),(432,480),(1309,1411). Early improvements over crude 289,424,1286 agree at 128 and 192 trits.  
Artifacts `REPORT.md` Certificates at several depths, `explore.py`, `hierarchy.py`, `hierarchy.json`, `hierarchy.log`, `normalize.py`, `normalize.json`, `normalize.log`, `directions.py`, `directions.json`, `binary.py`, `binary.json`.

#### M3 · T2-W | Nested critical law [PROVED]

Unconditional · highest. In T2-T with p=P=3 and c>0, Pr(T≤n)=exp(−M_n)+o(1) at all time sequences, M_n=C E[1−exp(−Lw^A)]. Tilted localization, replica rank counts and suppression of dependent chart extensions supply the joint law.  
Artifacts `REPORT.md` Resolving the critical window, `outbox.jsonl`.

#### M3 · T2-Z | Exponentially accurate transfer [PROVED]

Unconditional · highest. Under bounded Δ=nq−log L/h and R_n bounded away from zero and infinity in T2-W, actual perfect CDF differs from exp(−M_n) by O(exp(−constant n^(1/3))). Alternating independent-tuple counts, two replicas and Bonferroni estimates upgrade o(1/s), s²=nq(1−q).  
Artifacts `REPORT.md` Why the expansion transfers and A stronger transfer estimate, `outbox.jsonl`.

#### M3 · T2-AB | Eighteenth-place ripple [CERTIFIED ENCLOSURE]

Unconditional · highest. At 180 and 256 trits the zero-minus-half phase difference excludes zero, tight enclosure [2.653923341625,2.653923341626]×10^(−18). Period-endpoint intervals overlap. Explicit two-sided geometric tails included.  
Artifacts `REPORT.md` Reproducible arithmetic, `explore.py`, `ripple.py`, `ripple.log`, `ripple.json`, `outbox.jsonl`.

#### M3 · T2-AA | Periodic crossover correction [PROVED]

Unconditional · highest. Under T2-Z assumptions M_n/R_n=1/2+[Δ−(1−2q)/6+F(θ)]/(s√(2π))+o(1/s). θ={log L/h} has dense phases. Binomial local expansion and exact smoothing yield a continuous periodic function.  
Artifacts `REPORT.md` A periodic effect, `explore.py`, `ripple.py`, `ripple.log`, `ripple.json`, `outbox.jsonl`.

#### M3 · T2-AC | Harmonics and full range [CERTIFIED ENCLOSURE]

Unconditional · highest. Sawtooth representation F(θ)=−E V+E[{θ+V}−1/2], V=log(U/E)/h, gives harmonic coefficients −Γ(1−ikτ)/((1+ikτ)2πik), τ=2π/h. Full range within [2.80579649477151272639,2.80579649477151274387]×10^(−18), independent opposite-phase amplitude agrees.  
Artifacts `REPORT.md` Independent Fourier check, `explore.py`, `harmonic.py`, `harmonic.log`, `harmonic.json`, `ripple.py`, `ripple.log`, `ripple.json`.

#### M3 · T2-AD | All odd orders [PROVED]

Unconditional · highest. At bounded Δ in the ternary crossover, M_n/R_n has only odd inverse powers of s after 1/2. Integer smoothing and midpoint summation give cubic coefficient E[P(m)]/√(2π) explicitly. Inserting into the exponential transfers all fixed orders under T2-Z.  
Artifacts `REPORT.md` The next term, `outbox.jsonl`, `explore.py`, `cubic.py`, `cubic.json`, `cubic.log`, `correction.py`, `correction.json`, `correction.log`, `crossover.py`, `crossover.json`, `crossover.log`.

#### M1 · T2-D | Universal occupancy [PROVED]

Unconditional · highest. For fresh independent uniform h-entry translation menus on any finite Abelian groups of growing order m, h≥3 fixed and h^n/m→λ>0 finite, empirical word counts converge in probability to Poisson(λ). Joint factorial moments follow by one-hot basis patterns. Predicts TV limit exp(−λ) λ^floor(λ)/floor(λ)!.  
Artifacts `REPORT.md` Two clocks, `profile.py`, `profile.log`, `outbox.jsonl`.

#### M1 · T2-F | Sharp binary boundary [PROVED]

Unconditional · highest. T2-D extends to h=2 iff the doubling image size tends to infinity. A double switch costs at least a factor |2G| in constraint probability. Bounded images admit a binary rank obstruction.  
Artifacts `REPORT.md` Sharp binary boundary.

#### M1 · T2-A | Exact minimal scale [PROVED]

Unconditional · highest. On cyclic p-powers with any independent uniform p-entry translation menus, project full cosets, discard deterministic lists, then use N−max(0,floor((D−q)/((p−1)q))) at size pq. D sums first split weights times polynomial vanishing orders. Weighted binomial reduction shows sharpness. Computes storage directly.  
Artifacts `REPORT.md` General solution and Derivation, `verify.py`, `explore.py`, `verify.json`, `verify.log`, `outbox.jsonl`.

#### M1 · T2-E | Exact coupon clock [PROVED]

Unconditional · highest. On cyclic m=p^a random p-entry menus collect digit j with probability (p!/p^p)p^(−(p−1)j). At n~t m^(p−1), t>0, exact probability tends to product over l≥0 of 1−exp(−t(p−1)!p^((p−1)l)). Scale/n differs from the noncompletion indicator by o_P(1).  
Artifacts `REPORT.md` Exact equality clock, `ladder.py`, `explore.py`, `ladder5.log`, `ladder7.log`, `ladder8.log`, `ladder9.log`, `outbox.jsonl`.

#### M1 · T2-I | Stopping-time collapse [PROVED]

Unconditional · highest. Random ternary menus on m=3^a give K_(T−1)/T→1 in probability and K_T=a at first exact mixing, though TV at T−1 tends to zero. At m=9, 1000 menus (0,1,2) then one (0,3,6) drop scale from 668 to 2.  
Artifacts `REPORT.md` A single step, `outbox.jsonl`.

#### M2 · T2-J | Fixed-exponent exact clock [PROVED]

Unconditional · highest. On (Z/Q)^d, fixed Q=p^b>2 and uniform independent p-entry menus, d→∞, exact mixing probability tends to exp(−s) when S=L(1−(p−1)!/Q^(p−1))^n→s with L primitive directions. Includes endpoints 0 and ∞. Independent surviving tuples and a dependent-extension estimate give Poisson counts.  
Artifacts `REPORT.md` Changing the group, `directions.py`, `directions.json`, `directions.log`, `outbox.jsonl`.

#### M2 · T2-P | Simultaneous rank and exponent [PROVED]

Unconditional · highest. T2-J holds for fixed p and any d≥2,Q=p^b>2 with Q^d→∞. Small d uses clusters modulo Q/p^floor(sqrt b), large d uses tail-image counts. Growing Q yields a Gumbel profile with fixed-d center asymptotic (d−1)Q^(p−1)log Q/(p−1)!.  
Artifacts `REPORT.md` Full rank–exponent transition, `outbox.jsonl`.

#### M2 · T2-Q | One longer factor [PROVED]

Unconditional · highest. For Z/Q × (Z/P)^d with Q>P powers of fixed p and P^d→∞, binomial thinning by α=(P/Q)^(p−1) reduces the top characters to an affine chart. For h=−log(1−(p−1)!/P^(p−1)), spread parameter σ²=(1−α)h log(P^d) gives Gaussian if divergent and normal-convolved Gumbel at finite limit, including zero.  
Artifacts `REPORT.md` One longer factor, `outbox.jsonl`.

#### M2 · T2-S | Several long factors [PROVED]

Unconditional · highest. For fixed exceptional Abelian p-group H of exponent Q>P and d short P-cycles with d→∞, exact time approaches a maximum of correlated normals indexed by distinct reduced kernels. For H=(Z/(pP))^r CDF is Φ(x)^((p^r−1)/(p−1)), giving midpoint 1/16 at p=3,r=2.  
Artifacts `REPORT.md` Several long factors, `outbox.jsonl`.

#### M3 · T2-T | Weighted chart bound [PROVED]

Unconditional · highest. For G=(Z/(pP))^r × (Z/P)^d, P=p^b, C=(p^r−1)/(p−1), L=P^(d+r−1), w=1−(p−1)!/P^(p−1), A binomial(n,p^(1−p)), define B=C E min(1,Lw^A). Perfect probability lies between 1−B−bPLw^n and 2(b+1)/B by conditional second moments and uncorrelated weighted counts.  
Artifacts `REPORT.md` Two growing blocks, `outbox.jsonl`, `explore.py`, `bracket.py`, `bracket.json`, `bracket.log`.

#### M3 · T2-U | Mixing mechanism transition [PROVED]

Unconditional · highest. In T2-T with fixed P, r+d→∞, c=lim log C/log L, h=−log w, α=p^(1−p), g=−log(1−α(1−w)), q=αw/exp(−g), leading time divided by log L solves J(t)=c if c>0 and is 1/(αh) otherwise. J is the minimum of tI(z)+(thz−1)_+, switching branches at c*=g/(qh)−1.  
Artifacts `REPORT.md` Two regimes, `outbox.jsonl`, `explore.py`, `bracket.py`, `bracket.log`, `bracket.json`.

#### M3 · T2-X | Crossover layer [PROVED]

Unconditional · highest. For T2-W, M_n/R_n=E_q ψ(Lw^A) with R_n=CLe^(−gn) and ψ(x)=(1−e^(−x))/x. The ratio tends to Φ(z) at standardized offset z, hence 1/2 centrally and 1 above crossover near raw center. Central time adjustment −log(2)/g.  
Artifacts `REPORT.md` Reading the critical law, `explore.py`, `crossover.py`, `crossover.log`, `crossover.json`.

#### M3 · T2-Y | Subcritical lattice law [PROVED]

Unconditional · highest. For T2-W and 0<c<c*, M_n is asymptotic to a binomial saddle mass times C and a periodic bilateral sum H(θ,ρ). Center shifts from n* by −log(n*)/[2 log((1−a₀/n*)/(1−α))] to O(1), where n*I(a₀/n*)=log C.  
Artifacts `REPORT.md` Reading the critical law.

#### M3 · T2-AE | Binary nested law [PROVED]

Unconditional · highest. On (Z/4)^r × F₂^d, D=d+r−1, c>0, replace the Poisson mark in T2-W by binary consistency g_D(a)=E 2^(rank−a) for a×D matrices and A binomial(n,1/2). Private rows decouple ranks. Every limiting diagonal mark is strictly smaller than the Poisson mark, changing the subcritical law.  
Artifacts `REPORT.md` Binary blocks, `outbox.jsonl`, `explore.py`, `affine.py`, `affine.json`, `affine.log`.

#### M3 · T2-AF | Binary partial theta and product [PROVED]

Unconditional · highest. Subspace counting gives g∞(j)=sum_m≥0(−1)^m 2^(jm−m(m+1)/2). Its bilateral generating series at 1<ρ<2 is (q;q)_∞²/[(1/ρ;q)_∞(qρ;q)_∞] for q=1/2. Duality and strict convexity give a unique minimum at √2.  
Artifacts `REPORT.md` A partial theta series, `outbox.jsonl`, `explore.py`, `theta.py`, `theta.log`, `theta.json`.

#### M2 · T2-R | Binary exact rank recursion [PROVED]

Unconditional · highest. On Z/(2^b) × F₂^d, perfect mixing iff the short row matrix has rank d and every retained bit vector is outside its retained column space. One distinguished odd row must lie in the remaining span at each level, giving recurrence C and n≥b+d.  
Artifacts `REPORT.md` Exact finite algorithm, `explore.py`, `binary.py`, `binary.log`, `binary.json`.

#### M1 · T2-B | Perfect menu design [PROVED]

Unconditional · high. On cyclic p-powers, perfect mixing iff every digit is the first uniform split of some list. Minimum completion length equals missing levels. Cyclotomic divisibility forces the top coset and projection iterates. On any finite Abelian p-group check all nontrivial cyclic character projections for a killing coset.  
Artifacts `REPORT.md` General solution and Changing the group, `verify.py`, `verify.json`, `verify.log`, `explore.py`, `directions.py`, `directions.json`, `directions.log`, `outbox.jsonl`.

#### M1 · T2-G | Savings ladder [PROVED]

Unconditional · high. For random ternary menus at n~tm², t>0, off perfect mixing, savings in units n/m approach (5/2)3^J for J collected top consecutive levels. This distinguishes projection depth.  
Artifacts `REPORT.md` A second resolution, `explore.py`, `ladder.py`, `ladder5.log`, `ladder7.log`, `ladder8.log`, `ladder9.log`.

#### M1 · T2-H | Conditional fluctuations [PROVED]

Unconditional · high. Conditional on J=j fixed in T2-G, subtract 5n/(2M) from savings for M=m/3^j and divide by sqrt(a). Limit Gaussian variance (7/2)t9^j follows from equal per-digit second moments and resampling rare menus.  
Artifacts `REPORT.md` Fluctuations around a savings level.

#### M4 · T2-C | Recurring ternary cancellations [PROVED]

Unconditional · high. Starting at one site on m=3^a≥9, uniform three-residue menus give common valuation t=max(0,floor((2n−m/3)/(2m/3))). At 2n=m−1+2tm/3 all stripped counts equal (−1)^t mod 3. First factors at 5,14,41 on 9,27,81.  
Artifacts `REPORT.md` Exact rule, `explore.py`, `discovery.txt`, `outbox.jsonl`.

#### M1 · T2-K | Exceptions and controls [PROVED]

Unconditional · high. Unit ternary walk on any ring with nontrivial prime-to-three part requires n digits by the nonvanishing polynomial mod 3. Observed on 5 and 12 sites. Three sites require one digit from step one. For binary vector spaces exact mixing instead has the full row-rank product, zero for n<d.  
Artifacts `REPORT.md` Derivation and Changing the group, `explore.py`, `discovery.txt`, `directions.py`, `directions.json`, `directions.log`.

#### M1 · T2-L | Scale verification [PROVED]

Unconditional · high. Exact finite checks of 88,098 translated unordered ternary schedules on 3,9,27 sites and 240 seed-104 schedules of length 100 through 243 sites yielded singleton intervals at predicted scale and minimality in every case.  
Artifacts `REPORT.md` Reproduction, `verify.py`, `explore.py`, `verify.log`, `verify.json`.

#### M3 · T2-AM | Arithmetic check of theta minimum [CERTIFIED ENCLOSURE]

Unconditional · high. At 192 trits, reflected bilateral sum and balanced product agree through 42 decimal places on min H_bin≈4.942573781886358756. H_bin(4/3)=H_bin(3/2)≈5.11121995384179. Limiting square consistency g∞(0)≈0.610321518048266426.  
Artifacts `REPORT.md` A partial theta series, `explore.py`, `theta.py`, `theta.json`, `theta.log`.

#### M3 · T2-AN | Fast binary mark [PROVED]

Unconditional · high. The count T(D,a)=2^((D+1)a)g_D(a) updates by T(D,a−1)+2^a(2^D−1)T(D−1,a−1). A single row and Horner evaluation avoid slow rank-distribution fractions. Direct rank and fast results agree through D=320 at reported precision.  
Artifacts `REPORT.md` Finite checks, `explore.py`, `affine.py`, `affine.log`, `affine.json`, `fast_affine.py`, `fast_affine.log`, `fast_affine.json`.

#### M3 · T2-AO | Binary expression comparison [CERTIFIED ENCLOSURE]

Unconditional · high. At D=160,r=16,n=408 rank expression is in [0.408180278664,0.408180278665] vs Poisson proxy [0.397166054138,0.397166054139]. D=640,r=64,n=1652 fast rank expression in [0.405401412068,0.405401412069]. Intervals apply to expressions.  
Artifacts `REPORT.md` Finite checks, `explore.py`, `affine.py`, `affine.log`, `affine.json`, `fast_affine.py`, `fast_affine.log`, `fast_affine.json`.

#### M2 · T2-AP | Binary rank probabilities [CERTIFIED ENCLOSURE]

Unconditional · high. Exact T2-R calculation for 2^66 sites at n=128 encloses perfect probability in [0.4673262962,0.4673262963]. Seven larger profiles at three times each and four direct merged site-count controls through steps 7,6,6,6 match the recurrence wherever checked.  
Artifacts `REPORT.md` Exact finite algorithm, `explore.py`, `binary.py`, `binary.json`, `binary.log`.

#### M3 · T2-AQ | Finite clipped brackets [CERTIFIED ENCLOSURE]

Unconditional · high. For ternary adjacent blocks, c* in [0.122727236120947,0.122727236120948]. Six exact 1% and 99% sufficient brackets (3322,4509),(4389,4973),(6323,6748),(37732,40982),(44986,45639),(65645,66070), compared to first raw-mean crossings.  
Artifacts `REPORT.md` Exact finite thresholds, `explore.py`, `bracket.py`, `bracket.json`, `bracket.log`, `early.py`, `early.log`, `rare.py`, `rare.log`.

#### M3 · T2-AR | Large crossover experiment [CERTIFIED ENCLOSURE]

Unconditional · high. Six modal binomial sums D=100 through 10^7 with explicit geometric tails. At n=493351078 the ratio M_n/R_n lies in [0.5000999445276,0.5000999445277], exp(−M_n) in [0.6069435742573,0.6069435742574].  
Artifacts `REPORT.md` Reproducible arithmetic, `explore.py`, `crossover.py`, `crossover.json`, `crossover.log`.

#### M3 · T2-AS | Third correction data [CERTIFIED ENCLOSURE]

Unconditional · high. In six T2-AR cases the first residual times s³ falls in [−9.39,−8.71]. At D=100000 the cubic correction reduces error from approximately −3.67×10^(−8) to [3.042,3.156]×10^(−12). Two largest residual intervals after correction include zero.  
Artifacts `REPORT.md` The next term, `explore.py`, `crossover.py`, `crossover.json`, `crossover.log`, `correction.py`, `correction.log`, `correction.json`, `cubic.py`, `cubic.json`, `cubic.log`, `outbox.jsonl`.

#### M3 · T2-AW | Open higher-block profile [EMPIRICAL / CONJECTURAL]

Open / Diagnostic · high. The leading time and finite bounds apply to three growing blocks at fixed exponent. The fine transition profile remains open beyond the cases derived. The shared activation levels and rank dependencies are the specific unresolved calculation.  
Artifacts `REPORT.md` Open calculation and Arbitrary finite Abelian p-groups.

#### M1 · T2-M | Outside transition [PROVED]

Unconditional · medium. With W=h^n words, TV≥1−W/m by support and E TV≤sqrt((m−1)/W)/2 by pairwise independence, yielding bounded window width.  
Artifacts `REPORT.md` The first clock.

#### M1 · T2-N | TV profile data [CERTIFIED ENCLOSURE]

Unconditional · medium. Exact seed-104 sample distances at a=4,6,8,10,12 and c=−2 through 3. At a=12,c=0 sample mean 692323/1889568. Native 128-trit exp gives limiting TV in [0.36787944117144,0.36787944117145]. Enclosures apply to arithmetic.  
Artifacts `REPORT.md` Data, `explore.py`, `profile.py`, `profile.log`.

#### M2 · T2-O | Exact direction mask census [CERTIFIED ENCLOSURE]

Unconditional · medium. Uniform translation menus for (Q,d)=(2,3),(4,2),(3,3),(9,2) through n=9,22,20,120. Every mean matched S, and at Q=9,d=2,n=99 exact uniformity probability lies in [0.37482838,0.37482839] versus limiting expression in [0.36428247,0.36428248].  
Artifacts `REPORT.md` Exact finite census, `explore.py`, `directions.py`, `directions.log`, `directions.json`.

#### M1 · T2-AT | Empirical savings [EMPIRICAL / CONJECTURAL]

Unconditional · medium. Exact sample statistics for ternary schedules at n=floor(m²/100), seeds 104+a. For a=5,7,8,9 with 1024,65536,16384,2048 schedules, J=0 means are 2.07903,2.45292,2.48434,2.49472. Deepest a=9 class J=2 has two schedules, mean 22.46355. All counts and variances retained.  
Artifacts `REPORT.md` Testing the savings predictions, `explore.py`, `ladder.py`, `ladder5.log`, `ladder7.log`, `ladder8.log`, `ladder9.log`.

#### M3 · T2-AU | Independent gamma check [CERTIFIED ENCLOSURE]

Unconditional · medium. Four phase values average out all but harmonics divisible by four. Bounding these by A₄/(1−ρ) encloses Euler gamma in [0.57721566490153286060651209008240243104215931,0.57721566490153286060651209008240243104215937].  
Artifacts `REPORT.md` Independent Fourier check, `explore.py`, `ripple.py`, `ripple.json`, `ripple.log`, `harmonic.py`, `harmonic.json`, `harmonic.log`.

#### M2 · T2-AV | Hierarchy controls [PROVED]

Unconditional · medium. Upper clip and crude second moment bounds contained all 171 mask probabilities and 21 binary rank readouts.  
Artifacts `REPORT.md` Certificates at several depths, `explore.py`, `hierarchy.py`, `hierarchy.log`, `hierarchy.json`, `directions.py`, `directions.json`, `directions.log`, `binary.py`, `binary.json`, `binary.log`.

#### M2 · T2-AZ | Raw early-bound obstruction [PROVED]

Unconditional · medium. B≥400 is impossible for r=2 since C=4. The zero placeholders in bracket.log are superseded by the single-chart μ≥200 and tail ≤1/200 calculation, giving early times 3322 and 37732.  
Artifacts `REPORT.md` Exact finite thresholds, `explore.py`, `bracket.py`, `bracket.json`, `bracket.log`, `early.py`, `early.log`.

#### M3 · T2-AX | Small chart search correction [EMPIRICAL / CONJECTURAL]

Open / Diagnostic · low. The initial affine search r=1,D=10 had C=1 so its target crossing from above one was impossible. The revised crossing experiment uses r≥2. This is a corrected input choice.  
Artifacts `REPORT.md` Finite checks, `explore.py`, `affine_first.py`, `affine_first.log`, `affine.py`, `affine.json`, `affine.log`.

#### M2 · T2-AY | Finite search horizon [EMPIRICAL / CONJECTURAL]

Open / Diagnostic · low. Search through n=1200 failed to reach the first 95% certificate on 2^72 sites. Extended horizon 2000 found it at 1570. The retained log records the error summary.  
Artifacts `REPORT.md` Certificates at several depths, `explore.py`, `hierarchy_first.py`, `hierarchy_first.log`, `hierarchy.py`, `hierarchy.log`, `hierarchy.json`, `directions.json`, `binary.json`.

#### M1 · T2-BA | Worked example correction [PROVED]

Unconditional · low. The early draft gave seven trits for ten steps on nine sites. Discovery counts put the third factor at step 11, so the corrected worked example uses 10−2=8. The eighth step itself costs no extra digit.  
Artifacts `REPORT.md` How the pattern appeared, `explore.py`, `discovery.txt`.

### Run 105 | 70 entries

Base `../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/`. Sources `../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/RESULTS_INDEX.md`, `../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/REPORT.md`, `../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/READING_NOTES.md`, `../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/outbox.jsonl` and `../../reading/06_RESULTS_INDEX.md`.



#### M5 · T105-O | Programmable divisibility clocks

Status: Unconditional    
Summary & key equation(s): Outside SAM, combinatorics. At m=3^a≥9, r=(m−1)/2, start 0, lazy ±1,0, d≡1 mod 3 copies per jump, any integers B≥1,1≤J≤r. Symmetric arrival retentions w_i≡1 mod 3 can realize V(n)=B max(0,ceil((n−r)/J)) while w_i/d approximate any symmetric survival targets. Even coefficients c₁,…,c_r lift independently from zero mod 3.    
Artifacts: REPORT.md T105-O Coefficient control, design.py, design.log, design.err, larger.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 8.    
Priority: highest

#### M6 · T105-Z | Complete bounded dynamic schedules

Status: Unconditional    
Summary & key equation(s): Outside SAM. m=p^a odd prime power, m≥9 if ternary, p−2 stays and one each ±1, start 0, externally timed positive site retentions ≡1 mod p per choice. First jump N=(m+1)/2. Any bounded positive gains with gaps 1…N−1 for p=3, or gains 1…a with those gaps and gain a+1 with gap N only for p≥5.    
Artifacts: REPORT.md T105-Z through Z5, dynamic.py, dynamic.log, dynamic.err, controller.py, controller.log, controller.err, probe.py, samcalc_v3_0.py, outbox.jsonl lines 17–19.    
Priority: highest

#### M6 · T105-AB | All-gain minimum

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AA architecture at m=9 for every gain 1…B and gap 1…4. Least d for B=1…9 is 1120,1927,1927,2527,6631,17386,35074,103702,309586. From B=10 onward d=28·3^(B−1) plus a correction of least period 36.    
Artifacts: REPORT.md T105-AB through AB4, outbox.jsonl lines 22,24, asym.py, asym.log, asym.err, allgains.py, allgains.log, allgains.err, ripple.py, ripple.log, tinyfast.py, tinyfast.log, tinyfast.err, reset.py, optimize.py, masksB.py, masksB.log, masksB.err, probe.py, samcalc_v3_0.py, T105-AA3 and T105-AB1b.    
Priority: highest

#### M6 · T105-AA | Sharp controller size

Status: Unconditional    
Summary & key equation(s): Outside SAM, nine-site T105-Z with symmetric masks only immediately before jumps, ordinary retention d, one common reset ray after every command and separate initial masks from zero. For all 12 gains 1–3 and gaps 1–4, minimum d=1927.    
Artifacts: REPORT.md T105-AA to AA4, outbox.jsonl lines 21, witness.py, witness.log, witness.err, reset.py, optimize.py, exactreset.py, exactreset.log, exactreset.err, bound.cpp, bound.log, bound.txt, bound2.cpp, bound2.log, bound2.txt, bound3.py, bound3.log, bound3.err, probe.py, samcalc_v3_0.py.    
Priority: highest

#### M6 · T105-AC | General periodic price law

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AA symmetric reset architecture on m=3^a≥9, command alphabet gains 1…B gaps 1…r. Eventually d_B=C_m·3^B+R_m(B) with computable rational C_m≥(3^(r−1)+1)/(r+2) and bounded periodic R_m.    
Artifacts: REPORT.md T105-AC, general.py, general.log, general.err, probe.py, samcalc_v3_0.py, outbox.jsonl lines 25.    
Priority: highest

#### M5 · T105-P | Stopped-path indistinguishability

Status: Unconditional    
Summary & key equation(s): Outside SAM, probability. T105-O with hidden labels, uniform independent jumps, target with some killing. Total variation of stopped site histories ≤ target mean lifetime times maximum survival probability error. Fixed horizons also work without killing.    
Artifacts: REPORT.md T105-P.    
Priority: highest

#### M5 · T105-R2 | Exact staircase characterization

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-O hypotheses. Entire staircase iff v₃(c_j)≥B ceil(j/J) with equality at J and strict at larger multiples. L(k)−r is last coefficient index surviving mod 3^(k+1) in the reciprocal determinant.    
Artifacts: REPORT.md T105-R2, reciprocal.py, density.py, density.log, density.err, larger.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 10.    
Priority: highest

#### M5 · T105-R1 | Coefficient bijection

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-O normalized w₀=1. Other weights ≡1 mod 3 biject to all c_j≡0 mod 3 at every precision K.    
Artifacts: REPORT.md T105-R1, density.py, density.log, density.err, reciprocal.py, larger.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 9.    
Priority: highest

#### M5 · T105-R3 | Sharp precision and frequency

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-R1 uniform inputs. For the R2 staircase K*=B ceil(r/J)+1_{J divides r} trits are necessary and sufficient in worst case. At K≥K* frequency is 2·3^(−floor(r/J)−Σ(B ceil(j/J)−1)).    
Artifacts: REPORT.md T105-R3, density.py, density.log, density.err, reciprocal.py, larger.py, probe.py, samcalc_v3_0.py.    
Priority: highest

#### M4 · T105-Y | Two moments determine clipped delays

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-X. First centered antisymmetric moment q−1+e_y through 2q−1 and first nonzero even trace β_y (definitions in T105-Y) give Δ_y(k)=min(kβ_y,(e_y+1)/2) for finite e_y, always after clipping to (q+1)/2, k≥1. Maximal e_y selects a simultaneous center.    
Artifacts: REPORT.md T105-Y, moments2.py, moments2.log, moments2.err, sample.py, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 15–16.    
Priority: highest

#### M4 · T105-X | A simultaneous center

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-F ternary resonance, fixed losses, no symmetry. One site b maximizes Δ_y(k)=r+kq−L_y(k) for all k. Other delays equal min(max Δ,(gcd(y−b,m)+1)/2). At most one start can beat rate 1/q.    
Artifacts: REPORT.md T105-X to X5, outbox.jsonl lines 12–14, treeB.py, treeB.log, treeB.err, transfer.py, transfer.log, transfer.err, sample.py, census.py, probe.py, samcalc_v3_0.py.    
Priority: highest

#### M4 · T105-F | First binomial moment law

Status: Unconditional    
Summary & key equation(s): Outside SAM, combinatorics. T105-A any point start, fixed losses 3∣h_i everywhere. Let l,c be order and leading coefficient at 1 of Σ(h_i/3d)x^i mod 3, l infinite for zero. L(k)=r+floor(k max(2q,m−1−l)/2) except l=q−1,c=1 where L(k)<r+kq for k>0.    
Artifacts: REPORT.md T105-F, moment.py, moment.log, probe.py, samcalc_v3_0.py, outbox.jsonl lines 4–5.    
Priority: highest

#### M4 · T105-A | Three clocks

Status: Unconditional    
Summary & key equation(s): Outside SAM, combinatorics. Lazy ±1,0 from zero on m=3^a≥9 with d copies per jump, 3∤d, h discarded at zero on arrival (0≤h≤d). Last time common valuation ≤k for integer k≥0 is infinite, (k+1)(m−1)/2, or (m−1)/2+km/3 for v₃(h)=0,1,≥2 respectively.    
Artifacts: REPORT.md T105-A and Derivation, outbox.jsonl lines 1–2, probe.py, probe.log, samcalc_v3_0.py, ../../reading/06_RESULTS_INDEX.md T2-C.    
Priority: highest

#### M6 · T105-AD | Prime radius obstruction

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AC with prime r≥13. Initial multipliers require r at all but at most two gaps, only possible exceptional pair {1,r}. C_m≥2r(3^(r−1)+1)/((r+2)(r+5)).    
Artifacts: REPORT.md T105-AD, exclusion.py, exclusion.log, gtools.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 26.    
Priority: highest

#### M6 · T105-U | Sharp ceiling at larger odd primes

Status: Unconditional    
Summary & key equation(s): Outside SAM. For prime p≥5, m=p^a,a≥1, N=(m+1)/2, point start at reflection center, p−2 stay and one each left/right, positive symmetric retained counts ≡1 mod p. Even determinant valuation a+1 caps long-run common valuation rate at (a+1)/N, attained by (a+1)floor(n/N).    
Artifacts: REPORT.md T105-U, ceiling.py, ceiling.log, ceiling.err, probe.py, samcalc_v3_0.py, outbox.jsonl lines 11.    
Priority: highest

#### M6 · T105-V | Feasible staircase region

Status: Unconditional    
Summary & key equation(s): Outside SAM. T105-U assumptions. B max(0,ceil((n−N+1)/J)) for positive integers B,J is attainable iff J=N,B=a+1 or J<N and B ceil(N/J)+1_{J divides N}≤a+1.    
Artifacts: REPORT.md T105-V and T105-R2.    
Priority: highest

#### M6 · T105-Z1 | Dynamic ceiling

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-Z p≥5. Even and odd determinants have valuations a+1 and a. Gain a+1 iff stripped total is a unit at a jump, forcing gap N. Sharp maximum long-run rate a.    
Artifacts: REPORT.md T105-Z1 and T105-U, outbox.jsonl lines 19.    
Priority: highest

#### M6 · T105-Z2 | Steering construction

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-Z. With Au supported at zero and u≡1, pre-jump templates u+p^B A^(r−g)e₀ mod p^(B+1) set gain B and gap g≤r. Use u alone for larger-prime maximum. Arbitrarily close site/time target tracking allowed as d increases.    
Artifacts: REPORT.md T105-Z2, dynamic.py, dynamic.log, dynamic.err, probe.py, samcalc_v3_0.py, outbox.jsonl lines 17.    
Priority: highest

#### M6 · T105-Z3 | Finite controller existence

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-Z bounded commands. Arbitrary survival targets to any fixed positive tolerance need only finite memory using positive reset templates and a finite ordinary-mask grid.    
Artifacts: REPORT.md T105-Z3, outbox.jsonl lines 18–19.    
Priority: highest

#### M4 · T105-X2 | Two-channel transfer

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-X. In U=x^((m+1)/2)−x^(−(m+1)/2), excess through q reduces to U^m=−3U^q and H^k b_y gives stripped coefficients at n=r+kq−d₀, 1≤d₀≤(q+1)/2.    
Artifacts: REPORT.md T105-X2, transfer.py, transfer.log, transfer.err, sample.py, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 14.    
Priority: highest

#### M4 · T105-X3 | Finite selection and stabilization

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-X. Maximal Z order in H^(q+1)b_y modulo Z^(q+1) selects a common center. Finite order e gives exact Δ_y(k)=(e+1)/2 for k≥q+1.    
Artifacts: REPORT.md T105-X3, transfer.py, transfer.log, transfer.err, sample.py, census.py, probe.py, samcalc_v3_0.py.    
Priority: highest

#### M4 · T105-Y1 | Universal center distribution

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-X uniform resonant profile mod 3 for h_i/(3d). E=max e_y obeys Pr(E>j)=3^(number of ternary powers ≤j−ceil(j/2)) for 1≤j≤q. Rate above 1/q requires E infinite, equivalently a q-periodic antisymmetric part mod 3 at some center.    
Artifacts: REPORT.md T105-Y1, moments2.py, moments2.log, moments2.err, sample.py, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 16.    
Priority: highest

#### M6 · T105-AB2 | Exact periodic correction

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AB, B≥10. For t≡1 mod 3, t≡4064·3^(B−1) mod 1520, 0≤t<4560, correction min(t,(4560−t)/2) ranges 16…1504. Initial highest-gain unit gap determines optimum.    
Artifacts: REPORT.md T105-AB2, ripple.py, ripple.log, allgains.py, allgains.log, allgains.err, asym.py, asym.log, asym.err, reset.py, optimize.py, outbox.jsonl lines 22.    
Priority: highest

#### M6 · T105-AB1 | Finite price reduction

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AB. All seeds with cost ≤32·3^B have mass ≤96, 1325 survive the continuous bound. Unique minimal lower coefficient 28/3 at (2,0,0,1,0), next 32/3. Exact optimization gives the prices for B=4…14.    
Artifacts: REPORT.md T105-AB1, reset.py, optimize.py, asym.py, asym.log, asym.err, allgains.py, allgains.log, allgains.err.    
Priority: highest

#### M5 · T105-S1 | Exact label minima

Status: Unconditional    
Summary & key equation(s): Outside SAM. T105-O m=9,J=1, positive w_i≡1 mod 3, no target profile. Minimum d for B=1…9 is respectively 22,160,1951,17107,145180,1013812,17234665,110811652,1240138651.    
Artifacts: REPORT.md T105-S1, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py, sweep.cpp, sweep, sweep1.log, sweep2.log, sweep3.log, sweep4.log, sweep5.log, sweep6.log, sweep7.log, split.cpp, split, split1.log, split2.log, split3.log, split4.log, split5.log, split6.log, split7.log, split8.log, split9.log, extend.cpp, extend, extend7.log, extend9.cpp, extend9, extend9test.log, extend9.log, winners.py, winners.log, outbox.jsonl lines 13.    
Priority: highest

#### M4 · T105-I | Odd prime clocks

Status: Unconditional    
Summary & key equation(s): Outside SAM, combinatorics. For odd p, m=p^a,a≥2, p−2 stay and one each left/right, d copies p∤d, fixed losses p∣h_i per choice, T105-F uses q=m/p,Q=(m−q)/2,C=Σ(h_i/(pd))x^i mod p, W=max(2Q,m−1−l), exception l=q−1,c=−2. T105-H holds for q centered sites with that normalized loss and r+1<2(Q−1), spacing Q. Matched 2472 crossings.    
Artifacts: REPORT.md T105-I, primes2.py, primes2.log, primes2.err, probe.py, samcalc_v3_0.py.    
Priority: highest

#### M4 · T105-B | Moving traps

Status: Unconditional    
Summary & key equation(s): Outside SAM, combinatorics. T105-A holds for any point start. For externally scheduled site losses divisible by three, middle clock iff summed losses have valuation one at every positive multiple of r=(m−1)/2. Losses divisible by nine everywhere preserve free clock.    
Artifacts: REPORT.md T105-B, verify.py, verify.log, probe.py, samcalc_v3_0.py.    
Priority: highest

#### M4 · T105-H | Resonant block switch

Status: Unconditional    
Summary & key equation(s): Outside SAM, combinatorics. In T105-F m≥27 with h/(3d)≡1 mod 3 on q centered consecutive sites and zero elsewhere, point start y≠0 gives L(k)=r+kq−min(k,(gcd(y,m)+1)/2), center gives r+k(q−1). All 1624 direct crossings matched.    
Artifacts: outbox.jsonl lines 6, REPORT.md T105-H Odd mode and Even mode, symmetric.py, symmetric.log, probe.py, samcalc_v3_0.py.    
Priority: highest

#### M4 · T105-E | Two-trap separation clock

Status: Unconditional    
Summary & key equation(s): Outside SAM, combinatorics. T105-A start zero with two traps 0,b, 0<b<m, losses each of valuation one summing to a multiple of nine. Last time V≤k equals r+max(kq,floor(k(r−gcd(b,m)/2))) for r=(m−1)/2,q=m/3. Sweep m=9,27,81 with losses 3,6 of 10.    
Artifacts: REPORT.md T105-E including Weighted reduction and Reflection channels, pair.py, pair.log, probe.py, samcalc_v3_0.py, outbox.jsonl lines 3.    
Priority: highest

#### M4 · T105-L | All 729 resonant nine-site schedules

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-F resonance with d=10, m=9, h_i∈{0,3,6}, start 0. 702 asymmetric slope 1/3. Symmetric slopes 1/2,2/3,3/4 with counts 25,1,1. Direct k≤60 groups 24 patterns.    
Artifacts: REPORT.md T105-L, certify.py, certify.log, certify.err, certificates.jsonl, census.py, census.log, probe.py, samcalc_v3_0.py, outbox.jsonl lines 7.    
Priority: highest

#### M6 · T105-AA2 | 24 exact masks

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AA. Seed (1,0,1,1,0) yields X=(47,47,47,44,41). All 24 masks gave the required output ratios and valuations.    
Artifacts: REPORT.md T105-AA2 table, witness.py, witness.log, witness.err, optimize.py, reset.py, probe.py, samcalc_v3_0.py.    
Priority: highest

#### M6 · T105-AA3 | Exhaustive obstruction below 1927

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AA. Mass bound s≤214 leaves 20066071 primitive seeds. Initial (3,1) leaves 14582, continuing gap-one tests leave four, (3,2) excludes all four.    
Artifacts: REPORT.md T105-AA3, bound.cpp, bound, bound.log, bound.txt, bound2.cpp, bound2, bound2.log, bound2.txt, bound3.py, bound3.log, bound3.err, exactreset.py, exactreset.log, exactreset.err, optimize.py, reset.py.    
Priority: highest

#### M4 · T105-C | Matched escape times

Status: Unconditional    
Summary & key equation(s): Outside SAM, probability. Uniform labelled T105-A process with h>0 from zero has mean md/h steps. For h=1,3,9 and d=3 floor(hm/(3G))+1, fixed G,t>0 and growing ternary powers m, mean/m²→1/G and V(floor(tm²))/m→0,2t,3t respectively.    
Artifacts: REPORT.md T105-C, outbox.jsonl lines 2.    
Priority: high

#### M4 · T105-D | Integer and characteristic checks

Status: Unconditional    
Summary & key equation(s): Outside SAM, combinatorics. T105-A all h at d=10,28, all starting distances, 1≤n≤4m for m=9,27,81 matched 599040 times. TWO_RING9B corrected T105-R, giving x⁹+g(x⁸+x⁶+x⁵) mod 3 for nine-site single escape fraction g. No control_outcome returned, local free walk_scale check agreed.    
Artifacts: REPORT.md T105-D, retry.py, ringB.json, ringB.submitted.json, ringB.return key TWO_RING9B characteristic_coefficients, verify.py, verify.log, probe.py, probe.log, samcalc_v3_0.py.    
Priority: high

#### M4 · T105-G | Start dependence at resonance

Status: Control / Failed-as-declared    
Summary & key equation(s): Outside SAM, combinatorics. No control_outcome returned. Local integer sweep of monomials on 9,27,81 sites through 6m from zero found departures only at resonance. A constant correction fails on nine sites with d=10 and losses 3 on 0,1,2 only, k=2 offsets 1 and 4 from starts 0 and 1.    
Artifacts: REPORT.md T105-G, moment.py, moment.log, reson.py, reson.log, probe.py, samcalc_v3_0.py.    
Priority: high

#### M4 · T105-K | Finite recurrence certificate

Status: Unconditional    
Summary & key equation(s): Outside SAM, linear recurrences. For integral vector orbits with monic annihilator and finite minimum α=min v₃(c_j)/j, a repeated normalized residue window and phase with every vector nonzero modulo 3^R certifies V(n+T)=V(n)+Tα after cycle entry.    
Artifacts: REPORT.md T105-K, certify.py, certify.log, certify.err, certificates.jsonl, census.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M4 · T105-M | Symmetric census at 27 sites

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-L alphabet and start, m=27 centered symmetric resonant. Slope min v₃(c_j)/j by cyclicity. Four of 19683 maximize at 2/9.    
Artifacts: REPORT.md T105-M table, larger.py, larger.log, even27.jsonl, probe.py, samcalc_v3_0.py.    
Priority: high

#### M5 · T105-Q | Six exact designs

Status: Unconditional    
Summary & key equation(s): Outside SAM, combinatorics. T105-O for (m,J,B)=(9,1,4),(9,4,3),(27,7,5),(27,1,3),(81,17,4),(81,40,10), direct through 3m, samcalc step checks through ten.    
Artifacts: REPORT.md T105-Q, design.py, design.log, design.err, larger.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M5 · T105-R4 | Complete finite bijection checks

Status: Unconditional    
Summary & key equation(s): Outside SAM, nine sites, normalized K=3,4 all 6561 and 531441 inputs distinct in coefficients. Direct histories through 45 with early exit matched all R3 counts with K*≤K.    
Artifacts: REPORT.md T105-R4, density.py, density.log, density.err, reciprocal.py, larger.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M5 · T105-R5 | Misleading prefix

Status: Control / Failed-as-declared    
Summary & key equation(s): Outside SAM. No control_outcome returned. Local nine-site K=4,J=2,B=1 had 21870 profiles matching through step seven then failing, including w=(1,79,79,76,67) at step ten.    
Artifacts: REPORT.md T105-R5, density.py, density.log, density.err, reciprocal.py, larger.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M6 · T105-W | Six ceiling designs

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-U. At m=5,25,49,121,125,343 exact propagation through 4N matched all predictions.    
Artifacts: REPORT.md T105-W, ceiling.py, ceiling.log, ceiling.err, probe.py, samcalc_v3_0.py.    
Priority: high

#### M5 · T105-S | One free scale

Status: Unconditional    
Summary & key equation(s): Outside SAM. T105-O m=9,J=1. Modulo M=3^(2B+1), normalize last weight to one. Only 2·3^B coefficient rows remain and one common scale. Corrected Python minima B=1…4 are 22,160,1951,17107.    
Artifacts: REPORT.md T105-S, compact.py, compact.log, compact.err, compactB.py, compactB.log, compactB.err, design.py, larger.py, probe.py, samcalc_v3_0.py, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M5 · T105-T | Quartic carry split

Status: Unconditional    
Summary & key equation(s): Outside SAM. T105-S. Linearize c₄ modulo M·3^(2B) and split scale into two parts with four binary carries. At B=7 direct first box 20920706406 combinations, split 70121 quartic checks. No solution there for B=7,9. No control_outcome returned.    
Artifacts: REPORT.md T105-T, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py, sweep.cpp, sweep, sweep1.log, sweep2.log, sweep3.log, sweep4.log, sweep5.log, sweep6.log, sweep7.log, split.cpp, split, split1.log, split2.log, split3.log, split4.log, split5.log, split6.log, split7.log, split8.log, split9.log.    
Priority: high

#### M5 · T105-T1 | Second box

Status: Unconditional    
Summary & key equation(s): Outside SAM. T105-S, B=7,9. Allow 32 lifts of the five weights or merge lift and carry into signed digits. Both versions recover d=17234665 at B=7. Signed version gives 1240138651 at B=9.    
Artifacts: REPORT.md T105-T1, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py, extend.cpp, extend, extend7.log, extend9.cpp, extend9, extend9test.log, extend9.log.    
Priority: high

#### M5 · T105-T2 | Minimum design replay

Status: Unconditional    
Summary & key equation(s): Outside SAM. T105-S1. All nine minima followed V(n)=B max(n−4,0) through n=100 by exact circulant products.    
Artifacts: REPORT.md T105-T2, rows.py, rows89.py, rows.log, rows89.log, rows1.txt, rows2.txt, rows3.txt, rows4.txt, rows5.txt, rows6.txt, rows7.txt, rows8.txt, rows9.txt, design.py, larger.py, probe.py, samcalc_v3_0.py, winners.py, winners.log, split.cpp, split, split1.log, split2.log, split3.log, split4.log, split5.log, split6.log, split7.log, split8.log, split9.log, extend.cpp, extend, extend7.log, extend9.cpp, extend9, extend9test.log, extend9.log.    
Priority: high

#### M4 · T105-X1 | Pairwise difference clock

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-X. Two distinct starts y,z have difference column last time r+kq−(gcd(y−z,m)+1)/2.    
Artifacts: REPORT.md T105-X1, outbox.jsonl lines 12.    
Priority: high

#### M4 · T105-X4 | Center census and nonmonotonicity

Status: Unconditional    
Summary & key equation(s): Outside SAM. For 729 resonant T105-L profiles and 200 seeded m=27 profiles with same alphabet, common center through k=15. Nine-site maximum decreased in 207 cases. No control_outcome returned for local monotonicity check.    
Artifacts: REPORT.md T105-X4, treeB.py, treeB.log, treeB.err, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl lines 13.    
Priority: high

#### M4 · T105-X5 | Coefficient sweep

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-X2 at widest d₀, k=1 through q+3, every start. Direct agreement on 128466 pairs across all 729 T105-L profiles and 200,10 seed-105 samples at m=27,81.    
Artifacts: REPORT.md T105-X5, transfer.py, transfer.log, transfer.err, sample.py, census.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M4 · T105-Y2 | Independent even trace

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-Y1 least maximizing representative, β independent of E with Pr(β>j)=3^(−j) for integer 0≤j≤(q−1)/2.    
Artifacts: REPORT.md T105-Y2.    
Priority: high

#### M4 · T105-Y3 | Direct moment checks

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-Y, all starts through k=15 on all 729 nine-site profiles, k=12 on 500 and 50 seed-105 arrays at m=27,81. All matched. Counts at m=27 for E=5,7,infinity were 337,107,56.    
Artifacts: REPORT.md T105-Y3, moments2.py, moments2.log, moments2.err, sample.py, census.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M6 · T105-Z4 | Compiled schedules

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-Z. All allowed pairs on m=9,5,7,25,27,49 with ternary gain≤5, error below 1/1000 to stated targets. Six seed-105 plans of 25 commands replayed exactly.    
Artifacts: REPORT.md T105-Z4, dynamic.py, dynamic.log, dynamic.err, dynamic9.json, dynamic5.json, dynamic7.json, dynamic25.json, dynamic27.json, dynamic49.json, probe.py, samcalc_v3_0.py.    
Priority: high

#### M6 · T105-Z5 | Finite table witnesses

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-Z without prescribed target. Every reset and gap checked for controllers on 9,5,25 sites, respectively 156,12,650 transitions, ternary gain≤3.    
Artifacts: REPORT.md T105-Z5, controller.py, controller.log, controller.err, controller9.json, controller5.json, controller25.json, dynamic.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M6 · T105-AA1 | Universal ray

Status: Unconditional    
Summary & key equation(s): Outside SAM, ternary T105-Z bounded commands. For symmetric positive f of total prime to three, X=A^r f is a common reset ray using templates 3^B A^(r−g)f+u with Au=0 and u≡1.    
Artifacts: REPORT.md T105-AA1 and T105-Z2, outbox.jsonl lines 20.    
Priority: high

#### M6 · T105-AB1b | Small gains

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AB caps 1 and 2. Initial filters reduce 474516733 and 50656956 seeds to 594606 and 265995. Continuing filter leaves 31 and 27, no improvement over 1120 and 1927.    
Artifacts: REPORT.md T105-AB1 and AB4, init.cpp, init, init1.txt, init1.log, init2.txt, init2.log, first.cpp, first, first1.txt, first2.txt, tiny.py, tiny.log, tiny.err, tinyfinal.py, tinyfinal.log, tinyfinal.err, tinyfast.py, tinyfast.log, tinyfast.err, allgains.py, asym.py, reset.py, optimize.py.    
Priority: high

#### M6 · T105-AB3 | Initialization obstruction

Status: Unconditional    
Summary & key equation(s): Outside SAM, ternary T105-AA architecture for m≥9 ternary powers with gap r required. Sharing a single same-command initial and continuing mask forces X parallel to A^r e₀ by injectivity on im A, incompatible with a positive gap-r template.    
Artifacts: REPORT.md T105-AB3, outbox.jsonl lines 23.    
Priority: high

#### M6 · T105-AB4 | 840 optimal transitions

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AB caps 1…14. All 840 initial and continuing masks checked on exact samcalc propagation, including each intermediate valuation and final reset.    
Artifacts: REPORT.md T105-AB4, masksB.py, masksB.log, masksB.err, allgains.py, asym.py, optimize.py, reset.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M5 · T105-T3 | Independent native gain-four certificate

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-S1 nine-site B=4 fixed optimum. TWO_PRICE4 returned COMPLETED, even drop valuations 4,10,14,19, zero determinant.    
Artifacts: REPORT.md T105-T3, native_price.py, price.json, price.submitted.json, price.return key TWO_PRICE4 characteristic_coefficients, compactB.log, winners.log.    
Priority: high

#### M6 · T105-AC1 | Single-bit seed screens

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AC canonical seeds from adding a bit per coordinate to the multiples-of-three indicator. Minima over 20 and 10900 seeds at m=9,27 are 28/3 and 166072478/15. At 81 one trial gives 63876565753625832754618015864330449448800. Initial coordinates 1…12 at 27 share 13.    
Artifacts: REPORT.md T105-AC1, general.py, general.log, general.err, gtools.py, shared.py (reproduction of coordinate inspection), probe.py, samcalc_v3_0.py.    
Priority: high

#### M6 · T105-AC2 | Wider 27-site upper bound

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AC m=27. Canonical seeds adding 0,1,2 per radial coordinate, 3105360 tested, minimum over that set 23685662/3.    
Artifacts: REPORT.md T105-AC2, general3.py, general3.log, general3.err, probe.py, samcalc_v3_0.py.    
Priority: high

#### M6 · T105-AD1 | Projective plane test

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AD at r=13. Fourteen directions tested across twelve separations. only (1,12) survives at separation 12.    
Artifacts: REPORT.md T105-AD1, exclusion.py, exclusion.log, gtools.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M6 · T105-AD2 | Global minimum beyond nine

Status: Open / Diagnostic    
Summary & key equation(s): Outside SAM, T105-AC for m≥27. Exact C_m and simultaneous pair exemption at a minimizing prime-radius seed remain unresolved.    
Artifacts: REPORT.md T105-AC1, AC2, AD1, general.py, general.log, general.err, general3.py, general3.log, general3.err, exclusion.py, exclusion.log, gtools.py, probe.py, samcalc_v3_0.py.    
Priority: high

#### M5 · T105-R6 | Distribution of static rates

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-O with w₀ normalized to one and remaining radial weights independently uniform in 1+3Z modulo 3^K. For 0<s≤K/r, Pr(asymptotic common valuation rate ≥s)=3^(−Σ_{j=1}^r(ceil(js)−1)).    
Artifacts: REPORT.md T105-R6, T105-R1 and T105-M, outbox.jsonl line 9.    
Priority: high

#### M6 · T105-AA5 | Two allowed reset states

Status: Open / Diagnostic    
Summary & key equation(s): Outside SAM. At nine sites with the command alphabet of T105-AA, the least d when the controller may choose between two common reset rays remains open.    
Artifacts: REPORT.md T105-AA5, witness.log and masksB.log as starting examples.    
Priority: high

#### M4 · T105-J | Missing resonance branch in first check

Status: Control / Failed-as-declared    
Summary & key equation(s): Outside SAM, test harness. No control_outcome returned. Local assertion for p=3,m=243,l=80,y=121,k=1 saw 201 versus generic 202, corrected under T105-I by translating the block.    
Artifacts: REPORT.md T105-J, primes.py, primes.log, primes.err (error excerpt), primes2.py, primes2.log, primes2.err, probe.py, samcalc_v3_0.py.    
Priority: medium

#### M4 · T105-N | Basis sign

Status: Control / Failed-as-declared    
Summary & key equation(s): Outside SAM, no control_outcome returned. Local first nine-site basis fixed c=−1 instead of 1, all 27 slopes 1/3. Corrected census agrees with T105-L. At m=27 fixed sign already positive.    
Artifacts: REPORT.md T105-N, larger.py, larger.log, even9.jsonl, largerB.py, largerB.log, evenB9.jsonl, probe.py, samcalc_v3_0.py.    
Priority: medium

#### M5 · T105-S0 | Free-coordinate error

Status: Control / Failed-as-declared    
Summary & key equation(s): Outside SAM. No control_outcome returned. First search used coordinate zero for scaling when coordinate four was fixed. Local first 28 and three empty searches superseded by T105-S.    
Artifacts: REPORT.md T105-S0, compact.py, compact.log, compact.err, compactB.py, compactB.log, compactB.err, design.py, larger.py, probe.py, samcalc_v3_0.py.    
Priority: medium

#### M6 · T105-AA4 | Controller search

Status: Unconditional    
Summary & key equation(s): Outside SAM, T105-AA. Preliminary least-common-multiple screen through mass 60, direct optimization on 391736 seeds through 80 improved first 8578 to 1927.    
Artifacts: REPORT.md T105-AA4, reset.py, reset.log, optimize.py, optimize.log, optimize.err.    
Priority: medium

#### M5 · T105-R | Native input refusal

Status: Open / Diagnostic    
Summary & key equation(s): Outside SAM, engine interface. TWO_RING9 returned REFUSED for undeclared fields, precision_bits in place of name. No control_outcome returned.    
Artifacts: submit.py, ring.json, ring.submitted.json, ring.return key TWO_RING9.    
Priority: low

#### M4 · T105-X0 | Missing import

Status: Control / Failed-as-declared    
Summary & key equation(s): Outside SAM, no control_outcome returned. Local NameError for gcd in first tree census corrected in T105-X4.    
Artifacts: REPORT.md T105-X4, tree.py, tree.log, tree.err, treeB.py, treeB.log, treeB.err, census.py, probe.py, samcalc_v3_0.py.    
Priority: low

#### M6 · T105-AB0 | Missing arithmetic import

Status: Control / Failed-as-declared    
Summary & key equation(s): Outside SAM. No control_outcome returned. Local masks.py missing B import stopped the first run, corrected in masksB.py for AB4.    
Artifacts: REPORT.md T105-AB4, masks.py, masks.log, masks.err, masksB.py, masksB.log, masksB.err, allgains.py, asym.py, optimize.py, reset.py, probe.py, samcalc_v3_0.py.    
Priority: low


# Standalone manuscripts


---

# Approximate uniformity, exact mixing and the last digit

Sean Brady  
December 26, 2026

## Abstract

A random walk can be close to uniform long before it becomes exactly uniform. At the step that makes the probabilities equal, the fractional digits needed to store them can drop by nearly the whole length of the walk. On a ring of m=3^a sites, draw a fresh list of three independent uniform jumps at each time. Freeze the lists and start the walker at zero and let it choose independently and uniformly among each list’s entries. The distribution passes through total variation distance 1/e near step `a` as `a` grows, but reaches exact equality only on the scale m². Just before equality, almost one ternary fractional digit per step is still needed. The next step reduces that to exactly `a` digits.

Throughout, p denotes a prime and logs are natural. Total variation distance is half the sum of absolute differences between corresponding site probabilities. The cumulative distribution function (CDF) of the exact mixing time gives the probability, over schedules, that the walk has become exactly uniform by a given step.

A menu is the list of permitted translations at one time. Entries may repeat. A Fourier direction survives when its Fourier coefficient remains nonzero after the indicated steps. Grouping directions that reduce to the same one modulo p gives a chart. All menus are sampled with replacement. Uniformity refers to the distribution conditional on the menus. Storage means the least common fractional scale of all probabilities.

## How the pattern appeared

On a nine-site ring a walker choosing left, stay or right equally needs eight fractional ternary digits to store its entire distribution after ten steps (10 minus the two cancellations at steps 5 and 8). The eighth step costs no additional digit. The same savings occur even if the stride changes every step among units modulo nine.

## Discovery

Starting with one path at zero, adding neighboring counts and the current count gave first common factors of three at steps 5, 14 and 41 for rings of 9, 27 and 81 sites. Successive factors arrived every 3, 9 and 27 steps respectively. The five- and twelve-site controls showed no factors.

## Exact rule

Let m=3^a with a≥2, q=m/3, e=2q. Start at any point. At each time choose uniformly among three prescribed translations representing all three residues modulo three. Choices are independent and the schedule is fixed. Then the common 3-adic valuation of all endpoint counts (minimum over endpoints) is

    t = max(0, floor((2n-q)/e)).

The least scale is n−t since probabilities have denominator 3^n. At every n with 2n=m−1+te, every endpoint count divided by 3^t is congruent to (−1)^t modulo three.

### Derivation

Encode counts in Z[x]/(x^m−1), and put y=x−1. Changing bases is integral and invertible. Assign 3 weight e and y weight one, adding weights on products. In the reduction
y^m = −sum_{j=1}^{m−1} binom(m,j)y^j
only j=q preserves weight, with leading term −3y^q modulo higher weight. Indeed binom(m,j)=(m/j)binom(m−1,j−1), and (1+y)^(m−1) has alternating coefficients modulo three by Frobenius. Hence j=q,2q have valuation one and the others at least two. At j=q the unit is 1 modulo three.

Each step polynomial has constant 3, linear coefficient divisible by three and quadratic coefficient 1 modulo three by the residue condition. Its unique lowest term is y². The starting monomial has lowest term 1. Thus the product has unique leading term y^(2n). Reduction repeatedly lowers its exponent by e, leaving (−3)^t y^(2n−te) plus strictly higher weight. Every reduced exponent lies below m, so valuation less than t would have weight at most (t−1)e+m−1 < 2n when t>0. The leading coefficient realizes equality in valuation. At the stated special times higher weight forces divisibility by another three, and y^(m−1) equals the all-ones vector modulo three. This also explains why the savings recur.

For the original unit walk and m with a nontrivial prime-to-three part, y^(2n) times a monomial is nonzero modulo (3,x^m−1), since x^m−1 has a factor coprime to y of positive degree. Thus the least scale remains n. For m=3 uniformity holds after one step and the scale stays one.

## General solution for arbitrary menus, including repeated destinations

For any prime p and m=p^a, allow each independent step to have its own list of p equally likely displacements, with repetitions. The following algorithm returns the exact minimal fractional base-p scale of the entire distribution. It uses only the lists, without constructing the walk.

1. If m=1 return zero. Put q=m/p. If some list is a full coset of the subgroup of order p (mod m), return one plus the result for **all** lists projected modulo q. This follows because convolution makes probabilities equal on each fiber, each a p-th of its projected mass.
2. Discard deterministic lists, which translate only. Let N count the remaining lists. For each, let b be the largest p-power dividing m and every pairwise difference in the list. Subtract a common displacement and divide by b. Form the histogram polynomial H with one monomial for each resulting residue modulo p, including multiplicities. Let r be its order of vanishing at 1 over F_p. Set D=sum b r over lists.
3. Return N−max(0,floor((D−q)/((p−1)q))).

Indeed H is nonzero since the list has split and has p entries. Its order lies between 1 and p−1, reaching p−1 exactly for uniform residues by the identity (X−1)^(p−1)=1+…+X^(p−1) modulo p. Frobenius gives the first surviving y degree br since higher powers beyond the residue digit affect only degree bp and above. This degree is strictly below e=(p−1)q by step 1. Thus coefficients divisible by p cannot interfere at leading weight. The preceding binomial reduction works verbatim with weight e on p, using ord_p binom(m,j)=a−ord_p(j) and the unique weight-preserving index q with unit 1. The lowest product coefficient now carries the product of the leading units. This establishes the formula including p=2 and N=0.

A consequence for randomization design is exact uniformity iff each level b=1,p,…,p^(a−1) occurs with uniform first split in some list. A primitive m-th root evaluates a uniform distribution to zero. A list vanishes there only if its degree <m polynomial is divisible by the cyclotomic polynomial 1+X^q+…+X^((p−1)q). The quotient has degree below q, so the p blocks coincide, forcing one full coset. Recurse on the projection. Conversely successive cosets suffice.

### Finite verification

For p=3, r is the number of occupied first-split residues minus one. Exact count convolution independently checked the algorithm using exact rational conversion at the predicted scale, requiring singleton intervals and a numerator indivisible by three for positive scale. Exhaustive translated unordered menus and unordered schedules gave 252, 16,215 and 71,631 cases at (m,N before discarding)=(3,5),(9,3),(27,2). Seed 104 added 60 schedules of length 100 at each of 9,27,81,243. All passed. 

## Two clocks for random mixing

Now sample every displacement of every menu independently uniformly on the ring, once, then examine the conditional distribution given these menus. Averaging the walk itself over environments would erase the phenomenon in one step. For m=3^a the distance to uniform drops through 1/e near a steps. Exact equality takes order m² steps. During most of this gap even an extremely well mixed distribution can still need almost one extra ternary digit per step.

### The first clock works on every finite Abelian group

In fact let each menu have fixed size h≥3 and take any sequence of finite Abelian groups of orders m tending to infinity. Let W=h^n, W/m→λ in (0,∞). The fraction of sites reached by exactly j choice words tends in probability to exp(−λ)λ^j/j! for each fixed j. Total variation distance therefore tends in probability to

    exp(−λ) λ^floor(λ) / floor(λ)! .

At m=3^a, n=a+c, λ=3^c. The outside regimes follow from support size (distance ≥1−W/m) and pairwise independence of distinct word endpoints (expected distance ≤sqrt((m−1)/W)/2 by Cauchy–Schwarz). Thus the transition has bounded step width.

**Counting argument.** Take one or two independently uniform test sites, independent of all menus. Calculate a fixed joint factorial moment of their word counts, of total order k. Its tuples are ordered words distinct within each site. A word imposes a row equation on independent uniform group elements, one coefficient 1 per time block at the chosen letter and a −1 in its test-site column. If the k rows have full rank modulo every prime dividing m, the equations hold with probability m^(−k). Indeed on each primary component a minor with unit determinant gives a surjection. If the minimum rank is r, the same argument with r rows (possibly different per prime) gives an upper bound m^(−r).

For r<k there are only O_k((h^r−1)^n) tuples at that rank for fixed h. Choose a prime realizing the minimum rank, r basis rows and coefficients expressing each remaining row. Even when the primes vary, only finitely many **patterns** matter. Each expression maps the h^r possible basis letters in a block to a letter or failure according as the linear combination of unit vectors is a unit vector or not. The same maps apply in every block. A map defined everywhere must be a projection. Putting every letter equal forces coefficient sum 1. Separating any one input from the rest forces its coefficient to be 0 or 1. Two nonzeros would give two distinct coordinates equal to 1 by sending all other letters to a third letter. A projection forces duplicate words with identical test-site label by the last columns, forbidden here. Thus at least one input pattern is excluded in each block. This counting bound is uniform in the group. It also explains the restriction h≥3.

Deficient tuples consequently contribute o(1), and the full-rank tuples contribute λ^k. Joint factorial moments converge to those of independent Poisson variables, which determine their distribution by finite exponential moments. One test site gives the expected empirical frequency and two give its second moment, hence concentration. Total variation is the site average of (1−count/(W/m))_+, a bounded function with only finitely many contributing counts. Summing the Poisson probabilities telescopes to the displayed expression.

### Exact equality clock and digit cost

For general prime p=h and m=p^a, a random menu first splits uniformly at digit j counted from zero with probability

    u_j = (p!/p^p) p^(−(p−1)j),   0≤j<a.

All entries must agree below digit j and take all distinct values there. These events are disjoint. Thus perfect mixing time T is exactly a coupon collection time with these unequal probabilities and a null outcome. For n=floor(t m^(p−1)), t>0,

    Pr(T≤n) → product_{l≥0} (1−exp(−t (p−1)! p^((p−1)l))).

Indeed the top finitely many digits have asymptotically independent Poisson occurrence counts by the multinomial generating function. The probability of missing any deeper digit is bounded by the sum of exp(−n u_j) there, uniformly tending to zero as the truncation grows.

At this same time the minimal scale divided by n differs from the indicator of T>n by a quantity tending to zero in probability. On perfect mixing it is a/n. Otherwise, except on the preceding small tail event, projection stops after a bounded number of levels. For each such projected size M, the expected deterministic fraction is M^(1−p). The expected degree per original step (assign zero to deterministic lists) is at most (p−1) sum_{j<log_p M} p^((2−p)j), by the probability of agreement below j. This is o(M). Markov’s inequality and a union bound over the bounded projections make the savings fraction vanish by the general rule. This argument also applies at n proportional to m^(p−1) for p=2. In particular, for ternary menus at a fixed positive multiple of m² the scale has two sharply separated regimes despite vanishing total variation.

### Data

Exact integer convolution with seed 104, rational distances and 128-trit exponential evaluation give the table. Subtracting the first menu entry translates the answer and leaves two independent uniform offsets. For m=531441 the 32-schedule means and limiting values were as follows (truncated).

| c | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| sample | .894675 | .716663 | .366392 | .224389 | .132338 | .076874 |
| limit | .894839 | .716531 | .367879 | .224041 | .131755 | .076539 |

The displayed decimals truncate exact rational sample means. The asymptotic argument above supplies the limit independently of the sample.

Related work includes [cutoff for random Abelian Cayley graphs](https://arxiv.org/abs/2102.02809), where a random generating set is reused. Here the environment supplies a fresh independent menu at each time. The weighted reduction is related to [Wilson-type periodic function degree and divisibility bounds](https://www.diambri.org/CWAK-015.pdf).

### Sharp binary boundary

For h=2 the same empirical Poisson conclusion holds **iff** |2G|→∞, where 2G is the image of doubling. For odd primes the projection argument still works since sending two nonzero inputs together to the second letter gives coefficient 2, impossible. For rank r attained in characteristic two discard the negligible tuples missing a basis input pattern. If every pattern appears, a dependent row is parity of an odd subset of basis rows (sum the site columns). The subset has at least three members since duplicates are forbidden. Select the first-letter column of the all-first block, and the second-letter columns for each singleton switch. These give respectively a column of ones and all r unit columns on the basis. Use the latter as pivots. The second-letter column at a double switch of two subset members has residual −2 on the dependent row after eliminating the basis. Thus the basis equations cost m^(−r), and the extra equation costs at most 1/|2G| by conditioning on all other free variables. This disposes of the remaining O_k(W^r) tuples.

Conversely on a subsequence with bounded |2G| the quotient G/2G is a binary vector space of dimension d with n−d bounded. Modulo 2G the endpoints lie in an affine translate of the span of n independent uniform differences. For any fixed large L, with probability bounded away from zero the first d−L differences are independent and the remaining n−d+L all fall in their span. The probability is product_{i=0}^{d−L−1}(1−2^(i−d)) times 2^(−L(n−d+L)). At least 1−2^(−L) of the sites are empty then, exceeding exp(−λ) for sufficiently large L. The same event precludes the stated TV limit by choosing L larger if necessary.

### A second resolution of the digit law

For p=3 let J be the number of top consecutive levels collected before the first missing level. At the m² clock, off the perfect event, the savings n minus scale, divided by n/m, differ from (5/2)3^J by a quantity tending to zero in probability (intersect the error event with T>n). Indeed at a fixed projection M=m/3^j, first splits at digit i have probabilities 9^(−i) times 2/3 for two occupied residues and 2/9 for three. The mean degree tends to (2/3+4/9)/(1−1/3)=5/3 and the second moment is O(log M). Thus the sample mean concentrates. Deterministic steps have probability M^(−2) and contribute negligibly at this normalization. Substitute in the scale formula with e=2M/3, then truncate J using the coupon tail. This predicts a discrete ladder of savings within the high-cost regime.

### Fluctuations around a savings level

For fixed j, conditional on J=j, n=floor(t m²), the centered savings

    ((n−scale) − 5n/(2M))/sqrt(a),   M=m/3^j,

converge in law to a mean-zero Gaussian of variance (7/2)t 9^j. Here the event J=j has positive limiting probability. To see this, define the projected single-menu degree X even for full cosets, zero for deterministic menus. The digit probabilities above give E X=(5/3)(1−1/M) and E X²=(14/9)(a−j). In the sum of n such degrees, a single centered term is O(M), negligible against sqrt(n a). Thus the bounded triangular array satisfies Lindeberg’s condition. Independence of the Gaussian limit from the top coupon restrictions follows by resampling all menus whose first split is at or above digit a−j−1 (including deterministic menus). Generate their indicators and exceptional values first, and an independent stream of ordinary menus conditional on splitting below this threshold. Fill exceptional slots from that ordinary stream for the comparison sum. The expected number of exceptional slots is n(3/M)^2=O(1), so the change is O_P(M), negligible at scale sqrt(n a). The filled sum is independent of J=j, which is fixed by exceptional slots. This transfers the same limit to the conditional sum. Finally multiply by 3/(2M), noting that deterministic step counts, the floor, j and the centering correction are all O_P(1). The variance follows. The logarithmic factor in the unscaled variance comes from equal contributions to E X² from every digit.

### Testing the savings predictions

The sample sizes were 1024, 65536, 16384 and 2048 for a=5,7,8,9 respectively. Seed 104+a, t=1/100. Each uniform integer in [0,m²) chooses a first-split category by its exact multiplicity after translating the first entry to zero, including one deterministic outcome. This samples independent menus directly at the level needed by the theorem. The output columns give a, schedules, n, J (a for perfect), frequency, mean normalized savings, its 64-trit decimal enclosure and exact population variance within the sample. At a=5 the J=0 mean was 2.07903 and J=1 gave 6.96050, illustrating the visible rounding correction when n/m is only about 2.43.

Larger samples are complete. Each entry is sample mean normalized savings truncated to five decimals, with schedule count in parentheses. The last column counts exactly mixed schedules separately.

| a | J=0 | J=1 | J=2 | perfect |
|---|---|---|---|---|
| 7 | 2.45292 (64224) | 7.43739 (1114) | 22.29621 (36) | 162 |
| 8 | 2.48434 (16069) | 7.47887 (260) | 22.43561 (17) | 38 |
| 9 | 2.49472 (2005) | 7.49295 (37) | 22.46355 (2) | 4 |
| predicted limits | 2.5 | 7.5 | 22.5 | |

The deepest observed pre-mixing class has just two cases at a=9. The concentration claim follows from the degree calculation, independently of sample sizes.

## A single step erases nearly the entire denominator

Let K_n denote minimal scale. In the random ternary model K_(T−1)/T tends to 1 in probability, yet K_T=a exactly. Thus a distribution already arbitrarily close to uniform typically loses almost its entire storage precision at the last step. This is a statement at a random stopping time.

To justify it, first restrict T to [δm²,Cm²]. The omitted probability can be made arbitrarily small by the product law. With similarly high probability, all but a fixed top L levels have arrived by floor(δm²)−1 using the same coupon tail. At T−1 projection stops within those L levels. For each of these finitely many projections bound both deterministic counts and total degree by their nonnegative sums up to ceil(Cm²). Their expectations are respectively O(1) and O(m²) at fixed L. By the scale formula the savings are O_P(m), negligible against δm². This avoids conditioning the independent-menu calculation on the stopping time. The TV distance at T−1 tends to zero by monotonicity under convolution and the pairwise bound at floor(δm²)−1.

As a concrete deterministic example, use m=9 and 1000 menus (0,1,2). At that point K=1000−floor((2000−3)/6)=668. The next menu (0,3,6) completes uniformity, dropping K to 2 in one step. One can therefore have an exact sampling shortcut even after a long irregular history, by supplying the missing digit menus.

**Beyond cyclic groups.** For groups with several cyclic factors, how can the remaining cost of perfect randomization be read from the menus without listing all points? The Poisson calculation still applies, while the single cyclic chain of digit levels used by the exact algorithm has changed.


---

# Extinction of Fourier directions in finite Abelian groups

Sean Brady  
December 26, 2026

## Abstract

Exact mixing of random translation menus is an extinction event for Fourier characters. We derive a hierarchy of finite bounds, an entropy criterion for the leading time and a two-block transition with a periodic lattice correction. A dimension average extracts its harmonics from the actual mixing probability.

For an independent three-entry menu drawn afresh at each step, the approximate mixing profile depends on the number of sites. The time to exact equality also depends on their group structure. The table compares three groups with m=3^a sites.

| Geometry of the m sites | Typical time to exact uniformity | Transition |
|---|---|---|
| One ring, m=3^a | order m² | unequal coupons |
| a ternary coordinates | a log(3)/log(9/7) to leading order | bounded step width |
| One 9-cycle and a−2 ternary coordinates | 9(a−2) log(3)/log(9/7) | Gaussian width of order sqrt(a) |

Throughout, p denotes a prime and logs are natural. Total variation distance is half the sum of absolute differences between corresponding site probabilities. The cumulative distribution function (CDF) of the exact mixing time gives the probability, over schedules, that the walk has become exactly uniform by a given step.

A menu is the list of permitted translations at one time. Entries may repeat. A Fourier direction survives when its Fourier coefficient remains nonzero after the indicated steps. Grouping directions that reduce to the same one modulo p gives a chart. All menus are sampled with replacement. Uniformity refers to the distribution conditional on the menus. Storage means the least common fractional scale of all probabilities.

At each step independently draw p uniform translations, with replacement, on the finite Abelian group. Freeze the entire schedule. A walker starts at zero and chooses one of the p entries uniformly and independently at each step. The mixing time T is the first time the conditional endpoint law is exactly uniform. For every nontrivial character, its Fourier coefficient is a product of menu averages. Hence uniformity occurs precisely when every such product has a zero factor.

## Changing the group changes the exact clock

The preceding question has a direct answer for fixed exponent and growing dimension. Take G=(Z/QZ)^d, Q=p^b fixed, and independent uniform p-entry menus as before. A primitive direction is a linear form with a unit coordinate, up to multiplication by a unit. Define

    L=(Q^d−(Q/p)^d)/(Q−Q/p),  u=(p−1)!/Q^(p−1),  S=L(1−u)^n.

Except for Q=2, along any sequence d→∞ with S→s finite and positive, the probability of exact uniformity after n steps tends to exp(−s). For S→0 it tends to one and for S→∞ to zero. Thus the exact clock is now within bounded fluctuations of log L / (−log(1−u)), linear in dimension. Contrast the same cardinality ternary groups of size 3^a. The vector space has exact mixing near a log(3)/log(9/7), while the ring takes order 9^a steps. Both have the same approximate profile near step `a` as `a` grows.

**Criterion and calculation.** Uniformity is equivalent to vanishing of every nontrivial Fourier coefficient by finite Fourier inversion. For a character of order P=p^i, evaluate its underlying surjective form modulo P. The cyclotomic argument above says a menu kills this coefficient exactly when its projected entries form a full order-p coset. This happens with probability (p−1)!/P^(p−1) by choosing the first entry then permuting the others in the coset. Multiplication by a unit leaves the test unchanged. In particular the expected number of surviving primitive directions is S. All lower orders together contribute o(1) at the critical window by a union bound, since their direction counts are at most P^d and survival probabilities strictly smaller.

**Counting surviving directions without overcounting lifts.** Write w=1−u. Let I_k count ordered surviving k-tuples independent modulo p. Their expected number tends to s^k since independent tuples are asymptotically L^k (avoid bounded spans in F_p^d) and their projections are independent by a unit minor. It suffices to bound extensions by a distinct direction dependent modulo p, even when that direction has many lifts.

Fix such an independent tuple and use its projections as the first k coordinates by a change of basis. Write the additional form as α·x+β·y using the remaining coordinates y. Its tail has image of size R=p^l<Q. There are O_{k,Q}(R^d) choices because all tail coefficients belong to that subgroup. Some α coefficient is a unit. Given survival of the first k forms in one menu, their projected lists are independent uniform nonkilling lists.

If R>1, freeze all but one unit-coefficient list and the tail. To kill the extra form, the resulting p entries must agree modulo Q/R before adding the independent tail. For an unrestricted remaining list this agreement costs (R/Q)^(p−1) in probability. Under this agreement the remaining list itself kills its own character with probability at most v=(p−1)!/R^(p−1), by counting completions inside the prescribed residue classes. Conditioning on its survival thus leaves agreement probability at least (R/Q)^(p−1)(1−v)/w. Given agreement, independent uniform tail entries within the subgroup kill with probability v. Consequently the extra survival probability per menu is at most

    1−u(1−v)/w < w^(l/b).

Indeed v≤2^(−l)≤1/(l+1) since (p−1)!/p^(p−1)≤1/2, and l/b≤l/(l+1). Integrating the derivative of x^(l/b) from w to 1 gives 1−w^(l/b)<(l/b)u/w. Raising to n beats R^d since Q^d w^n stays bounded and n tends to infinity.

For R=1 the extra direction is a combination with at least two nonzero coefficients, one a unit. It has a fixed positive probability of being killed while the basis survives. For odd p split a target list of all order-p subgroup elements into two lists, one containing just the first nonzero entry and zeros elsewhere, the other containing the rest. Lift these through the two nonzero coefficients, using zero for zero. Both have repetitions, so survive. For p=2 and Q≥4 use normalized target difference Q/2. If the second coefficient has image larger than two, take a contribution distinct from 0,Q/2 there and supply the remainder through the unit, neither input difference being Q/2. If its image has size two, take an odd input there and zero through the unit. All other lists may be zero. Thus the bounded number of such extensions contributes o(1).

For clarity, let Z count all surviving primitive directions and B_k count the dependent extensions just bounded. Then I_k(Z−k)=I_{k+1}+B_k with E B_k→0. Hence E[I_k 1_{Z>A}]≤E[I_{k+1}+B_k]/(A−k) for A>k. On Z≤A any dependence among distinct survivors requires some B_j>0 for j<A by taking a maximal independent subset. This event has vanishing probability. Tightness follows from E Z→s, and truncating at fixed A then taking A→∞ gives factorial moments s^k for every subsequential limit. They determine Poisson(s). This argument avoids assuming that high moments of dependent clusters vanish. The two outside regimes follow by monotonicity and bracketing with integer times having S in a bounded interval arbitrarily near zero or arbitrarily large, taking subsequences as needed.

For Q=2 exact mixing means the n binary differences span F_2^d. Its probability is zero below d and product_{i=0}^{d−1}(1−2^(i−n)) otherwise by counting independent rows. Here the combination of two surviving differences necessarily survives, explaining the exception.

### Exact finite census

The census translates each menu so its first entry is zero, enumerates every remaining choice, and stores a bit mask for every character direction it kills, including lower orders. Intersect the surviving sets across steps, combining equal masks by integer multiplicity. In `directions` each row records n, occupied mask count, exact probability of an empty surviving set, exact mean surviving primitive directions, and a 96-trit interval exponentials enclosure for exp(−S) converted to decimal bounds. Every mean matched S through steps 9,22,20,120 respectively for the following groups. Representative values below use truncation. The comparison column is a limiting formula evaluated at finite S and carries no finite-size error bound.

| Q | d | n | exact probability (decimal) | exp(−S) |
|---|---|---|---|---|
|2|3|3|21/64|.416862|
|4|2|7|235935/524288|.448923|
|3|3|10|.337407|.348830|
|9|2|99|.374828|.364282|

The binary vector space row illustrates the rank exception. 

## The full rank–exponent transition for equal cyclic factors

In fact the preceding exact-clock theorem holds for **every** sequence with p fixed, d≥2, Q=p^b>2 and Q^d→∞. In particular two long cyclic factors already change the unequal coupon law into an extreme-value law. For fixed d≥2 and growing Q the central time is asymptotic to (d−1)Q^(p−1) log Q/(p−1)!, compared with order Q^(p−1) for one factor. At n=floor((log L+x)/(−log(1−u))) the limiting CDF is exp(−exp(−x)) when Q grows.

Here is the uniformity argument. It suffices to treat Q→∞ at S→s in (0,∞). Write L=C_d Q^(d−1) with 1≤C_d≤2. Lower-order characters have at most L directions per order and per-menu kill probability at least 2u. Their total expected survivors are at most b L w^(2n)=O(b/L). Also n u=(1+o(1))log L. Use two overlapping methods depending on d.

### At most b² coordinates

For two distinct primitive directions A,B, in coordinates starting with A write B=αA+β·y and let R be the image size of β·y. Then p≤R≤Q and given that A is killed, B is killed with probability at most (p−1)!/R^(p−1). This follows by counting possible coset completions in the shifted tail subgroup. Geometrically R≤p^h<Q exactly when the directions agree up to a unit modulo Q/p^h. This follows by reducing the coefficients in this coordinate system. Thus agreement defines equivalence classes, each containing (p^h)^(d−1) directions by normalizing a unit coordinate to one.

Take H=p^floor(sqrt(b)). For fixed k, tuples in distinct classes at R≤H have one-menu probability of any kill between ku−binom(k,2)u(p−1)!/H^(p−1) and ku. Since log L=O(b³), both n u/H^(p−1) and n u² tend to zero. Their joint survival probability is (1+o(1))w^(kn) uniformly. There are asymptotically L^k such ordered tuples.

For tuples with c<k classes use one representative per class plus one additional member of a repeated class. That pair has union kill probability at least 3u/2, since (p−1)!/p^(p−1)≤1/2. All intersections across classes cost O_k(u/H^(p−1)) in total. Hence survival is at most L^(−c−1/2+o(1)), whereas the tuple count is O_k(L^c H^((d−1)(k−c)))=L^(c+o(1)). Their contribution vanishes. Ordinary factorial moments now give the Poisson law even for d=2.

### More than b² coordinates

Return to independent tuples and dependent extensions. The bound on the number of extensions of tail size R is now Q^k R^d. For l≥1 the preceding conditional survival bound raised to n is at most exp(−(1−v)(log L−log S)), since u/w≥−log w. Uniformly for 1≤l<b and large b, 1−v−l/b≥1/(2b). Indeed for l≤b/2 use v≤2^(−l), separating l=1, and above b/2 the exponential is smaller than 1/(2b). The sum over these l is therefore O_k(b Q^(k+1) p^(−d/2)), tending to zero.

For R=1 the earlier positive probability needs a uniform bound. Condition first on the additional form killing. Every basis list other than a chosen unit-coefficient pivot retains its uniform marginal since the pivot can supply any required sum. The pivot list itself, given the extra list, varies uniformly entrywise over shifted subgroups of size at least p from the other nonzero coefficients. Its kill probability is at most 1/2 by the same completion count. By the union bound, the probability of extra kill conditional on all basis lists surviving is at least u(1/2−(k−1)u), hence at least u/3 eventually. Even after multiplying the resulting survival bound exp(−nu/3) by Q^k the contribution vanishes. This completes the independent-tuple argument uniformly. The outside regimes again follow by monotonicity.

These arguments use integer counts and algebra. The finite direction census illustrates the objects, and the uniform estimates supply the growing-parameter conclusion.

## One longer factor produces a Gaussian transition

Consider instead G=Z/Q × (Z/P)^d, with Q>P≥2 powers of the same fixed prime p, and L=P^d→∞. Each step uses a fresh uniform p-entry menu. Set

    α=(P/Q)^(p−1),  v=(p−1)!/P^(p−1),  h=−log(1−v),
    n₀=log L/(αh),   σ²=(1−α)h log L.

For bounded P the exact mixing time has a **Gaussian** profile on the step scale σ/(αh). For growing P there is a transition.

* If σ→∞ then Pr(T≤floor(n₀+xσ/(αh)))→Φ(x), the standard normal CDF.
* If σ→s finite then Pr(T≤floor(n₀+x/(αh)))→E[exp(−exp(−x−sZ))] for Z standard normal. This includes the pure Gumbel case s=0.

For example, with a single Z/9 and d copies of Z/3 the center is 9d log 3/log(9/7) and the transition width is proportional to sqrt(d). With d+1 copies of Z/3 the width stays bounded. The extra digit on just one coordinate changes the profile.

### Why random thinning is exact

Every order-Q character direction has a unique normalized form x+(Q/P)β·y for β in (Z/P)^d. A killing menu must have all x entries equal modulo Q/P. Such an active menu occurs with probability α. Conditional on activity, subtract their common low residue and divide the x entries by Q/P. The resulting first-coordinate list is uniform modulo P, independent of the other coordinates. Thus after n menus the number A of effective trials is binomial(n,α), and the active data have exactly the order-P model restricted to directions (1,β). The trial count and the sequence of active values can be generated independently.

At deterministic active time k with hk−log L bounded, the restricted model has the same Poisson argument as the equal-factor case for P>2. To spell out the restriction, the chart occupies a fraction bounded below of the projective directions in dimension d+1. Independent k'-tuple counts for fixed k' remain asymptotic to L^k' whenever d grows, since chart reductions are uniform on the affine chart over F_p. All upper bounds for dependent extensions still apply to subsets. In small dimension the congruence classes have size H^d and the preceding cluster count is unchanged (use dimension d+1). Thus for growing P the active CDF at hk−log L→z tends to exp(−exp(−z)), and for fixed P>2 the centered active threshold is tight by the outside regimes. For P=2 surviving directions solve a random affine system of k equations in d binary unknowns. For k>d the expected number of solutions is 2^(d−k), and for k<d failure of full row rank has probability ≤2^(k−d) by a union bound over nonzero combinations. The centered threshold is tight here too.

All lower orders are already gone with high probability at the times in the statement. At order Q/p^i there are at most 2L directions, by counting forms and dividing by the number of units, and each has kill probability αv p^((p−1)i). Sum 2L exp(−nαv p^((p−1)i)) over i≥1. The sum tends to zero since nαh~log L and v/h≥1/(2 log 2) for 0<v≤1/2, so even the first exponent exceeds log L by a fixed proportion.

Finally hA−log L has mean αh(n−n₀) and variance asymptotic to σ². The binomial central limit theorem applies since nα→∞ and α≤1/2. In the divergent regime the active threshold is tight and negligible after division by σ. In the finite regime P must grow, so rounding costs o(1) and the active limiting CDF is continuous. Independence or direct conditioning gives the stated Gaussian convolution. This identifies the observable source of the width, namely fluctuation in the number of usable menus.

## Exact finite algorithm for the Gaussian regime

For G=Z/2^b × F₂^d a rank recurrence gives the complete perfect-mixing CDF at finite size. On **2^66 sites** (b=2,d=64), after 128 independent binary menus this probability lies in [0.4673262962,0.4673262963]. The calculation combines 2^8448 equally likely normalized input schedules without evolving a single site distribution at that size.

Normalize each menu by subtracting its first entry, leaving a uniform difference (x,y). Collect y rows in a binary matrix Y. For each i=0,…,b−1 retain rows where 2^i divides x and let z_i be their vector of bits x/2^i mod 2. Uniformity is equivalent to Y having rank d and every z_i lying outside the column space of its retained Y. Indeed characters only on y require rank d. The others, up to an odd unit, have phase x/2^(i+1)+β·y/2 in turns. To kill a character one row must give phase 1/2, requiring divisibility and then a differing bit. A surviving β is exactly a solution of Y_retained β=z_i.

Let C(b,n,r) count n-row inputs satisfying the b bit tests with total Y rank r, for fixed d. Let R(k,j,r) count ways to append k unrestricted y rows at starting rank j ending at r. Start at j and for each row of current rank l give 2^l choices to remain there and 2^d−2^l to rise by one. Then

    C(0,n,r)=R(n,0,r)
    C(b,n,r)=sum_{k=1}^n binom(n,k) 2^((b−1)k) 2^r
                     × sum_j C(b−1,n−k,j) R(k−1,j,r)
    Pr(T≤n)=C(b,n,d)/2^((b+d)n).

To see the factor 2^r, choose the k odd x rows. Even rows after halving handle all remaining bit tests. Add the first odd row to every other odd row over F₂ in the lowest-bit system. This invertible change leaves one right-hand-side 1. The system is inconsistent exactly when that distinguished row belongs to the span of the remaining rows. Thus k−1 rows may increase rank, and the distinguished one has 2^r choices and cannot raise it. If k=0 the lowest test necessarily fails. This also forces n≥b+d.

The direct control convolves all possible displacements and merges identical exact site-count vectors. It agrees through every step for (d,b,n)=(1,2,7),(2,2,6),(1,3,6),(2,1,6). The terminal probabilities were 24549/32768, 124005/262144, 30345/131072 and 29295/32768. The larger cases in `binary` give exact fractions and 96-trit enclosures. At b=2 and n=2d, probabilities for d=8,16,32,64 begin .426176, .444175, .456527, .467326, approaching the Gaussian profile midpoint.

### Relation to subset sums and next direction

For binary menus, subtracting the first translation reduces the process to random subset sums with replacement. [An Erdős problem on random subset sums in finite abelian groups](https://arxiv.org/abs/2602.05768) studies coverage for a random subset. Coverage asks for at least one word at every site. The clocks here concern the empirical distribution of representation counts and equality of all counts. The following extensions isolate common usable menus for several exceptional factors and for two growing blocks. An open case is the full critical profile for three distinct growing blocks.

## Several long factors give a maximum of correlated normal variables

There is a further solution for arbitrary **fixed** exceptional factors. Let H be any fixed finite Abelian p-group of exponent Q>P, and let G=H × (Z/P)^d with P≥2 a fixed p-power and d→∞. Keep L=P^d, α,v,h,n₀,σ as in One longer factor. For each surjective linear form f from H to Z/Q, record the kernel of its reduction modulo D=Q/P. Keep just one f per distinct such kernel. Call the resulting finite set F. Then

    Pr(T≤floor(n₀+xσ/(αh))) → Pr(max_{f in F} Z_f ≤ x),

where the centered jointly normal variables have unit variances and correlations

    Corr(Z_f,Z_g)=(|image(f,g mod D)|^(1−p)−α²)/(α(1−α)).

Indeed every order-Q character has form f+(Q/P)β·y. For fixed f the active-menu argument above gives the same affine chart and a tight active threshold after centering at log L/h. Multiplying f by a unit only relabels β. All lifts sharing a reduced kernel have identical activation indicators, because these depend only on whether all menu differences belong to that kernel. There are only finitely many f including lifts, so their threshold errors vanish together on the Gaussian scale even when dependent. Joint activation requires the p−1 independent uniform differences in H to lie in the common kernel. This gives the displayed covariance and the multivariate central limit theorem gives the limit by simultaneous sign reversal. Lower orders have at most |H|L directions per order, so the same union estimate applies.

If H=(Z/(pP))^r, the distinct reduced directions are the (p^r−1)/(p−1) projective points, pairwise surjective modulo p. The limiting normal variables are independent and the CDF is Φ(x)^((p^r−1)/(p−1)). Thus adding a second 9-cycle to a growing ternary vector space changes the asymptotic probability at n₀ from 1/2 to **1/16**, with the same centering formula for the same number d of short factors. For D>p, two directions may agree at lower digits and the covariance formula retains their dependence.

## Two growing blocks and a change of mixing mechanism

For the adjacent exponents G=(Z/(pP))^r × (Z/P)^d let P=p^b≥2 be fixed, r≥1, and r+d→∞. For this section use

    C=(p^r−1)/(p−1),  D=d+r−1,  L=P^D,  α=p^(1−p),
    v=(p−1)!/P^(p−1),  w=1−v,  h=−log w,  A~Binomial(n,α),
    B_n=C E min(1,Lw^A).

The following **finite bounds** reduce an arbitrarily large walk to a scalar binomial tail. For n≥1 and T the exact mixing time,

    max(0, 1−B_n−b P L w^n) ≤ Pr(T≤n) ≤ min(1, 2(b+1)/B_n).

In particular B_n tending to infinity forces no mixing with high probability, and B_n tending to zero forces mixing with high probability. For the latter assertion B_n→0 forces n≥(1−o(1))log L/(αh) by concentration of A, making the lower-order correction vanish since α≤1/2.

**Chart structure.** There are C projective directions modulo p on the long factors. For each fix a unit pivot and change long coordinates so that direction becomes the first coordinate. Its normalized lifts are exactly the forms x₁+pβ·y with β in (Z/P)^D and y consisting of the other long coordinates reduced modulo P and all short ones. Thus every chart has a common active count A, different charts having their own counts. Conditional on its count, a chart has the affine active model above with L directions. Let Z be its surviving count and μ=Lw^A its conditional mean.

**Second moment.** Conditional on A, the ordered pairs with β differences having image size R=p^l have at most L R^D choices, 1≤l≤b. For R=P the projections are independent. Otherwise given that a first list is killed, the second is killed with probability at most v_R=(p−1)!/R^(p−1) by the shifted subgroup calculation. Hence given first survival the second survival probability is at most 1−v(1−v_R)/w ≤ w^(l/b), as established in the dependent-extension bound. Summing gives

    E[Z² | A] ≤ μ + sum_{l=1}^b μ^(1+l/b) ≤ (b+1)μ(1+μ).

Use the **weighted count** Y=Z/(1+μ). Its mean is E[μ/(1+μ)] between B_n/(2C) and B_n/C, and E Y²≤(b+1) E Y. The key point is that distinct charts have uncorrelated Y even though their whole survivor sets may interact. Expand each Z as a sum over directions. For any pair from distinct charts the two long coefficient rows are independent modulo p and so map onto the full pair of long coordinates. Their projected lists are independent, and each projected list determines both its own survival and its chart’s active count by reduction modulo p. The summands are therefore pairwise independent across charts. Chebyshev on the sum of Y gives the upper bound on perfect mixing. The lower bound follows from conditional Markov on each Z and a union bound over the ≤b P L lower directions killing at rate at least v.

### Two regimes in the leading time

Put c=lim log C/log L, g=−log(1−αv), q=αw/(1−αv), and let I(z)=z log(z/α)+(1−z)log((1−z)/(1−α)). For n~t log L, the exponential cost −log(B_n/C)/log L tends to

    J(t)=0                              for t≤1/(αh)
         t I(1/(th))                    for 1/(αh)≤t≤1/(qh)
         tg−1                           for t≥1/(qh).

Indeed each binomial mass at k has logarithm −n I(k/n)+O(log(n+1)) by factorial bounds, and there are n+1 terms. Minimize t I(z)+(thz−1)_+ on [0,1]. The unconstrained minimizers on the two pieces are α and q, leaving their common boundary when neither is feasible. Thus for c>0, T/log L converges in probability to the unique root J(t)=c, as J increases strictly after the zero segment. For c=0 the answer is 1/(αh), since below it even a single chart has μ exponentially large with high probability. In that case the sharper conditional second moment μ²+μ+sum_{l<b} μ^(1+l/b) gives survival with high probability.

The crossover is c*=g/(qh)−1. Below it the determining charts are unusually short of active trials, right at their individual threshold. Above it the time is (log L+log C)/g to leading order and a rare survivor within an active chart determines the threshold. This explains when a calculation using only the unweighted expected number of characters gives the wrong leading time.

### Exact finite thresholds and a large discrepancy

For p=P=3 the crossover lies between 0.122727236120947 and 0.122727236120948 by interval logarithms at 128 trits. With k the largest integer satisfying L 7^k≥9^k, the clipped mean has the integer formula

    B_n = C [9^n sum_{i≤k} binom(n,i)8^(n−i)
               + L sum_{i>k} binom(n,i)7^i 72^(n−i)] / 81^n.

In the first sum the conditional mean exceeds or equals one, so the bound charges just the probability of this part. The second sum is an exponentially tilted binomial tail. A concrete consequence on (Z/9)^2 × (Z/3)^999 at n=40982 is

    B_n < 0.009981381664,     3L(7/9)^n < 10^(−100),
    E surviving primitive directions = 4·3^1000 (79/81)^40982
                                     > 554276276784642146329734532479163.

Thus more than 99% of menu schedules give perfect sampling while the mean number of surviving primitive directions is above 5.54×10^32. Rare schedules leave enough directions together to dominate that mean. The lower-order term bound follows already from (7/9)^10<1/10 and 3^1001<10^501.

The following brackets have probability at most 1% of being perfectly mixed at the early time and at least 99% at the late time. The last column gives the first step at which the expected surviving primitive count drops below one.

| r | d | early | late | mean below one |
|---|---|---|---|---|
|2|99|3322|4509|4450|
|10|91|4389|4973|4806|
|50|51|6323|6748|6564|
|2|999|37732|40982|43998|
|50|951|44986|45639|46112|
|500|501|65645|66070|65886|

The finite calculation uses exact binomial recurrences and integer binary searches, reporting B_n and its first-sum share with 256-trit outward conversion. At r=2, C=4 makes B_n≥400 impossible, so the first search gives a zero placeholder at both sizes. The sharper bound uses the single-chart second moment for b=1, giving conditional probability of emptiness ≤1/(1+μ). If μ≥200 except on a tail of mass ≤1/200 the total probability of perfection is ≤1/201+1/200<1%. This yields the positive early times above. Independent integer division checks the exceptional mean directly.

## Resolving the critical window for ternary blocks

For p=P=3 and c=lim log C/log L **strictly positive**, a sharper law holds. Define

    M_n=C E[1−exp(−Lw^A)],     A~Binomial(n,1/9),    w=7/9.

Then Pr(T≤n)−exp(−M_n)→0 along any sequence of times. Thus the correct replacement for counting individual characters is to calculate a Poisson occupancy probability inside a random chart, then a Poisson zero probability across charts. The nested expression retains the discrete active count, including at the crossover.

Here are details to handle the dependence between charts.

**Localization.** Write f(a)=min(1,Lw^a), g(a)=1−exp(−Lw^a). They satisfy (1−1/e)f≤g≤f. Cases M_n→0 or infinity follow from the finite bounds. Pass to a subsequence with M_n tending to a finite positive limit m₀. Then B_n is bounded above and away from zero. Monotonicity and the rate function give n/log L→t with J(t)=c>0. Under the probability measure on active counts proportional to Pr(A=a)f(a), a/n concentrates exponentially around

    x*=max(q,1/(th)) < α.

This is the unique minimizing point of the rate calculation, with positive gap outside any fixed neighborhood. Here q=7/79, α=1/9 and x*>0.

**Exposing an independent tuple.** Fix k distinct charts independent over F₃ in the long coordinates. Transform the long coordinates by an invertible matrix modulo nine so that the first k low directions are coordinate projections. Subtract the first menu entry everywhere. At each time the two remaining translations give for each of the k coordinates a low pair U_i in F₃², independently uniform across i and time. A_i counts times U_i=0. Call the remaining D−k+1 low pairs per menu V, including all short coordinates. All these V are independent uniform. High trits of the first k coordinates are also independent uniform pairs.

For chart i a lift survives iff at each of its active times its projected high pair avoids the forbidden set F={(1,2),(2,1)}. The projected pair is its independent high pair plus a linear combination of the other k−1 low pairs and V. Indeed the pivot coefficient is one and other long coefficients are multiples of three. Conditional on all low data U,V, the k chart events are independent. Their success probabilities (success here means at least one survivor) are at most f(A_i) by counting lifts.

Under the product of the tilted count laws above, each U_i sequence given A_i is uniform with exactly that many zeros and independent uniform nonzeros elsewhere. In particular every joint low pattern occurs a positive proportion of times except on an exponentially small event. More precisely for counts in a small fixed neighborhood of x*, empirical pattern frequencies concentrate exponentially near the product probabilities formed with zero masses A_i/n and other masses (1−A_i/n)/8. Generate independent rows with these probabilities and condition on the k counts being their means. The conditioning probability is at least (n+1)^(−k) by binomial modes, so exponential concentration of the finitely many pattern frequencies persists.

**One chart given the other low sequences.** Fix any such good U. With probability taken over V, its conditional success probability differs from g(A_i) in mean absolute value by o(f(A_i)), uniformly as n grows. To see this, take either one or two independent replicas of the chart’s high sequence sharing V. Count surviving lifts in each replica. A lift carries a row consisting of its replica unit vector and its coefficients on V, plus a fixed shift from the other low pairs. For a fixed factorial moment order l, independent rows give independent uniform outputs at each active time. Their count is asymptotic to L^l, because there are L/3^(k−1) choices of free coefficients and l is fixed.

Tuples of rank j<l number O_{k,l}(L^j). Conditional on the j basis rows avoiding F at all active times their outputs are independent uniform on the seven allowed pairs. Any additional row involving at least two nonzero coefficients then hits F with probability bounded below at each time, regardless of shift. Indeed two translated seven-element subsets of a nine-element group intersect, so the sum of two scaled allowed sets covers the group. For a single coefficient the replica columns force coefficient one and the same replica. Distinct lifts then have differing shifts on a positive fraction of active times by the pattern property. F has no nonzero translation symmetry, so the extra row again has a fixed chance to hit F at each of those times. Thus the contribution is at most O_{k,l}((Lw^(A_i))^j exp(−δn)) for some δ>0.

When μ=Lw^(A_i) tends to a positive finite value, joint factorial moments therefore give independent Poisson limits for the two replicas, so the conditional probability concentrates by its first two moments. When μ→0, the second factorial moment is at most μ²+O(μ exp(−δn)), giving relative error o(1) by the first two inclusion-exclusion bounds and the conditional upper bound μ. When μ→∞ the same bound gives probability of emptiness o(1). Subsequence selection gives the asserted uniform estimate.

Let I_k count ordered independent successful tuples. Telescoping the product of the conditional probabilities, bounding each other factor by f, gives E I_k→m₀^k. Indeed the k low sequences are independent, and the negligible errors above are measured relative to (E f(A))^k. There are asymptotically C^k independent tuples.

**Dependent extensions.** A distinct chart in the span has a low pair that is a linear combination of j≥2 of these k pairs. Under the product pattern law at x* its active fraction is

    α+(1−α)((x*−α)/(1−α))^j > x*.

This follows by multiplying the common nontrivial Fourier coefficient of the zero-biased uniform distribution on F₃², or by expanding it as uniform plus a signed multiple of point mass minus uniform. The strict inequality follows since the ratio is in (−1,0). Moreover a positive fraction of times have the combination zero but at least one contributing pair nonzero. Both facts hold with fixed margins for all nearby good patterns. Thus the extra chart has at least n(x*+η) active times for some η>0, and at least ηn of these admit a nonzero contributing low pair.

Condition on U and prescribe one surviving lift in each basis chart. These k survival constraints have probability product_i w^(A_i), independent of V. Given them, the selected projected high pairs are independent over charts and time, uniform on the allowed seven pairs when active and unrestricted otherwise. They remain independent of V. The extra chart’s high projection is their same linear combination plus a known carry depending on U and a linear combination of V. This follows by lifting the combination of the first k normalized long coordinates modulo nine and adding arbitrary multiples of three in the long coordinates and arbitrary short coefficients. For normalized extra lifts with nonzero residual coefficient on V, the extra output is uniform at each active time after integrating V. There are at most L such lifts. Those with zero residual coefficient number at most 3^k since the coefficients on V are then fixed. At the ηn times with some nonzero contributing low pair, one contributing high pair is unrestricted, so these exceptional lifts also have an exponential survival bound. A union bound for the extra chart is therefore

    L w^(n(x*+η)) + 3^k w^(ηn) ≤ exp(−δ' n)

for some δ'>0, since x*≥1/(th).

Summing over the selected lifts multiplies this bound by product_i μ_i. In the localized neighborhood μ_i/f(A_i)≤exp(h ε n+o(n)) if each frequency lies within ε of x*. Choose ε sufficiently small after fixing the strict margins. This still gives o(product_i f(A_i)). Outside good patterns the original independent-chart bound product_i f(A_i) suffices by tilted concentration. There are only boundedly many dependent extensions per independent tuple. Consequently their expected count tends to zero. Applying the truncation argument with I_k from the equal-factor case gives Poisson(m₀) for the count of successful charts. The lower orders vanish as before. This completes the nested law.

**Calibration.** To use the formula numerically the first Poisson argument is a conditional approximation in the limit. For finite guaranteed bounds use B_n or the exact mask enumeration instead. The result concerns independent uniform menus and fixed p=P=3, with log C/log L tending to a positive constant.

### Reading the critical law as a time correction

Let N=log L, a₀=N/h and R_n=C L exp(−gn). The exact change of binomial measure gives

    M_n/R_n = E_q ψ(exp(N−hA)),   ψ(z)=(1−exp(−z))/z,

where under E_q the count is binomial(n,q). Above the crossover c>c*, at n=(log C+N)/g+O(1) this ratio tends to 1 since qn−a₀ grows linearly. In the crossover layer, if

    (qn−a₀)/sqrt(nq(1−q)) → z

then the ratio tends to Φ(z), by bounding ψ between 0 and 1 and using the binomial CLT on either side of the step at a₀. In particular for log C=(crossover value)·N+o(sqrt(N)) and n=(log C+N)/g+O(1), the effective mean is **half** the raw mean asymptotically. The displacement of a fixed probability level is −log(2)/g steps before integer rounding.

Below the crossover, 0<c<c*, take n/N→t with J(t)=c. Set x=a₀/n, θ=a₀−floor(a₀), and ρ=α(1−x)/(x(1−α)). Then

    M_n ~ C exp(−n I(x)) / sqrt(2π n x(1−x)) × H(θ,ρ),
    H(θ,ρ)=sum_{j in Z} ρ^(j−θ) [1−exp(−exp(h(θ−j)))].

Indeed x stays inside (q,α), so 1<ρ<1/w away from endpoints. At a fixed offset j from floor(a₀) Stirling’s formula gives the displayed mass factor and ρ^(j−θ). The exact adjacent mass ratios decrease with the count. On the left this gives a geometric majorant with factor strictly below one, and on the right the extra w^j from clipping converts the increasing mass bound to a geometric majorant too. Truncating both tails gives uniform relative equivalence. The sum is positive, bounded and periodic in θ by reindexing. This tracks the fractional part of the active threshold.

In particular, let n* be the real solution of n* I(a₀/n*)=log C on the branch q<a₀/n*<α. A bounded, nondegenerate mixing window occurs at

    n = n* − log(n*) / (2 log((1−a₀/n*)/(1−α))) + O(1).

Differentiate n I(a₀/n) to obtain the denominator’s logarithm. The second derivative is O(1/n) here, so the Taylor error over O(log n) steps vanishes. Integer times matter in all three regimes.

## A periodic effect hidden eighteen decimal places down

At the ternary crossover put s=√(nq(1−q)), Δ=nq−a₀ and θ=a₀−floor(a₀). Suppose Δ stays bounded and R_n stays bounded above and away from zero. Then the **actual** perfect-mixing probability satisfies

    Pr(T≤n) = exp{−R_n [1/2 + (Δ − (1−2q)/6 + F(θ))/(s√(2π))]} + o(1/s),

where the continuous periodic coefficient is

    F(θ)=θ−1/2 + sum_{j in Z} [ψ(exp(h(θ−j)))−1_{j≥1}].

The leading half and the discrete shift Δ are much easier to see than the dependence inside F. At two phases, rigorous enclosures give

    2.653923341625 × 10^(−18) ≤ F(0)−F(1/2) ≤ 2.653923341626 × 10^(−18).

The interval certifies the coefficient itself. The remainder estimate is asymptotic. The phases are meaningful even though D is integral. Indeed a₀=D log(3)/log(9/7) has irrational slope by unique prime factorization, so the fractional parts are dense. Taking r nearest to the crossover times D plus log(2)/log(3) and n nearest to a₀/q keeps R_n and Δ in the specified regime.

### Deriving the coefficient

First expand M_n/R_n under the tilted binomial law. Replacing ψ by the step 1_{A>floor(a₀)} gives

    1/2 + [Δ+θ−1/2−(1−2q)/6]/(s√(2π)) + o(1/s).

For detail, writing z=(A−nq)/s, Stirling expansion of the binomial mass is φ(z)/s times 1+(1−2q)(z³−3z)/(6s)+O((1+|z|^6)/s²), where φ is the standard normal density. This follows by expanding the entropy through cubic order and its square-root prefactor through linear order for |z|≤log n. The excluded tails are o(1/s) by the binomial exponential bound. Midpoint integration over intervals of width 1/s contributes a total error O(1/s²) by integrability of the second derivatives. The lower edge for the step is (floor(a₀)+1/2−nq)/s and the integral of (z³−3z)φ(z) over z≥0 is −φ(0). This gives the stated expression. The smoothed-minus-step terms decay geometrically on both sides. Multiply their sum by s and apply the local estimate at each fixed offset, using the uniform bound on s times any binomial mass for the tails. This yields F. Reindexing at θ+1 shows periodicity.

### Why the expansion transfers from M_n to perfect mixing

We strengthen the preceding nested law here to error o(1/s). This extra argument is needed because convergence alone would not identify a first correction. Write K=ceil(log n) using natural logs. In the independent tuple calculation for 1≤k≤K, use weight product_i μ_i instead of product_i f(A_i). Its expectation is (R_n/C)^k. Under this tilt **all** pairs U_i at all times are independent with zero probability q and other values equally likely. The remaining pairs V keep their uniform law. Write P_i for conditional chart success given U,V. Both P_i/μ_i and g(A_i)/μ_i are in [0,1]. Uniformly for k≤K,

    E_tilt |P_i−g(A_i)|/μ_i = o(1/s).

Here and below the division is inside expectation. To verify this, index the possible counts by j=A_i−floor(a₀). Each has probability O(1/s). For j≤0 use 1/μ_i≤exp(hj). For j>0 use the second factorial moment of surviving lifts. Pairs differing on free columns contribute at most μ_i². For pairs differing only among the other k−1 low coordinates there are at most L 3^k choices. Conditional on A_i, the other low pairs are still independent across times. Every nonzero combination has a uniformly positive probability of a nonzero shift, since a nontrivial convolution has maximal point mass no larger than the largest input mass. Such a shift eliminates at least one of seven allowed outputs. Thus the additional term is at most μ_i 3^k exp(−δ A_i) for an absolute δ>0. The relative error for j>0 is bounded by O(exp(−hj))+O(3^K exp(−δ floor(a₀))). The geometric majorants reduce the required estimate to convergence for each fixed j.

At each fixed j the earlier two-replica argument applies uniformly for k≤K. More explicitly, conditional on A_i, the O(3^K) nonzero combinations of the other low rows each shift a positive fraction of the active times except with probability O(3^K exp(−δ' A_i)) by the binomial tail bound. For a fixed moment order l the rank-j' tuple bound gains at most a factor 3^(Kl) from the shifts, polynomial in n and dominated by exponential suppression. The fraction of full-rank tuples tends to one uniformly since the free dimension is D−k+1. Thus conditional success concentrates as before for μ_i in a compact positive interval. Together these estimates give the claimed o(1/s) by truncation in j.

It follows by telescoping that |E I_k−M_n^k|≤R_n^k [k o(1/s)+O(3^K/C)] uniformly through K, since the fraction of dependent tuples is O(3^K/C). For dependent extensions, the same μ tilt makes the zero probability of any dependent combination at least α−(α−q)^2/(1−α)>q. The probability of a zero combination with some contributing nonzero pair is at least this bound minus q². Across times these trials are independent. Thus the good margins used above hold except with exponentially small probability uniformly in k. On good patterns the same residual-lift bound applies since a₀=nq+O(1). Consequently the expected number B'_k of ordered successful independent k-tuples with one distinct dependent extension is at most R_n^k 3^K exp(−δ''n) for a positive constant δ'' after reducing that constant if needed.

Finally let Z count successful charts and put I_0=1. Multiply the truncated alternating sum through K−1 of (−1)^j I_j/j! by Z. The identity ZI_j=jI_j+I_(j+1)+B'_j (B'_0=0) cancels all internal terms. For Z>0 a nonzero I_K implies Z≥K, so after division the absolute error from approximating 1_{Z=0} is at most I_K/K! + sum_{j<K} B'_j/j!. For Z=0 the approximation is exact. Taking expectations gives o(1/s) because R_n is bounded and K! dominates any fixed exponential in K times any fixed power of n. The exponential series tail and the contribution of lower orders are also o(1/s). This establishes the transfer.

### A stronger transfer estimate at the crossover

The preceding transfer can be sharpened to an error O(exp(−c₁ n^(1/3))) for some c₁>0 in approximating Pr(T≤n) by exp(−M_n) under the bounded Δ and bounded positive R_n assumptions. This separates the arithmetic of the scalar binomial smoothing from residual chart dependence at every fixed algebraic order. The estimate applies to the unexpanded M_n.

Take K=floor(n^(1/3)) instead. The dependent extension and alternating-sum bounds remain valid since the factors 3^K are subexponential and the tilted combination estimates are uniform. For the independent-chart approximation condition on A_i. When μ_i<exp(−K), the relative second-moment estimate already gives exponentially small error in K since A_i is at least a fixed multiple of n. For μ_i>K append independent active constraints until wK<μ_i'≤K. This makes the empty event more likely, so it suffices to bound emptiness in the extended case. Generate all additional low shifts and free columns independently with the same tilted other-row law, and use independent uniform projected high input pairs.

In the remaining range exp(−K)≤μ≤K (including extended cases), the active length is a₀+O(K+log K), of order n. Outside probability exp(−Ω(n)) every nonzero low shift combination differs from zero on a fixed positive fraction of active rows by the same union bound. For one or two replicas together consider the factorial moments of their **total** survivor count through order 32K+1. For replica number u=1 or 2 and order l in this range they equal (uμ)^l up to absolute exp(−Ω(n)) error uniformly on good shifts. Indeed among ordered choices with replacement the dependent fraction is at most l·3^l / 3^(D−k+1) by sequential exposure of the free coefficients. The full-rank contribution thus has the stated accuracy. For rank j<l, choices of basis positions, dependent coefficients and remaining shifts together give at most

    2^l (uL)^j (u·3^(j+k))^(l−j)

tuples. After the j survival factors the cost of all prefactors is exp(O(K²+K log K)). The first dependent row still costs exp(−Ω(n)) uniformly in l. For at least two nonzero coefficients, freeze all other allowed pairs before applying the two-set intersection bound. For one coefficient use the good shifts. This justifies the moment bound even for growing l.

Bonferroni bounds for emptiness truncated at 32K and 32K+1 therefore differ from exp(−uμ) by at most exp(−20K) for large n, using (2e/32)^(32K) for the Taylor tail. Averaging over the exceptional shift event preserves this bound up to a constant. The one- and two-replica estimates bound the mean square deviation of conditional emptiness from exp(−μ) by O(exp(−20K)). Taking square roots and dividing by μ≥exp(−K) still leaves exponential accuracy in K. For the extended case the one-replica estimate bounds the original emptiness by exp(−wK)+O(exp(−20K)) in expectation. This proves the stronger relative estimate needed in the same telescoping argument.

### Reproducible arithmetic for the crossover

The calculation centers the binomial(n,7/79) weights at the mode with unit weight, propagates adjacent ratios in 112-trit balls, then divides by the accumulated weight. Each omitted tail is bounded by the next term over one minus the next ratio, since the outward ratios decrease. The cutoff is 3^(−30) per tail for both sums. For log μ≥45, ψ≤exp(−45), and for log μ≤−45 the difference from one is at most exp(−45). For log μ≥5 the discarded exp(−μ) in the numerator is smaller than 3^(−30). Each is enclosed explicitly. Native logarithms determine both rounded indices by agreeing endpoint roundings.

| D | n | enclosed M_n/R_n, truncated | first correction error (exact ratio minus prediction), approximate |
|---|---|---|---|
|100|4934|.530652029991|−.001096|
|1000|49335|.509670287815|−.00003540|
|10000|493351|.503073415727|−.000001131|
|100000|4933511|.500989114749|−.00000003671|
|1000000|49335108|.500313091934|−.000000001163|
|10000000|493351078|.500099944527|−.0000000000373|

For the last row M_n/R_n lies in [0.5000999445276,0.5000999445277] and exp(−M_n) in [0.6069435742573,0.6069435742574]. These enclose expressions, with the probability transfer given asymptotically above. The residual after multiplication by s³ stays between −9.39 and −8.71 in the six examples, motivating the next correction.

The phase calculation sums j from −N through N. The positive and negative omitted tails have opposite signs and each is bounded by (7/9)^N/(1−7/9), from 1−ψ(z)≤z and ψ(z)≤1/z. For log μ>6 it bounds exp(−μ) by 3^(−100). At (scale,N)=(180,270) and (256,400), phase zero and one enclosures overlap and the zero-minus-half difference excludes zero. The tighter pair gives the interval reported above. correction uses N=150 with the same two-tail inequality and the 112-trit ψ implementation. Its comparison input is the outward decimal interval in crossover.

### The next term and the missing even powers

The observed s³ rescaling has a structural explanation. With bounded Δ, M_n/R_n has an asymptotic expansion starting at 1/2 followed by **only odd inverse powers of s**, with coefficients depending on θ and Δ. A convenient formula uses a random integer J independent of the tilted binomial with

    Pr(J≤j)=ψ(exp(h(θ−j))),   m=J−1/2−θ−Δ.

This is a CDF with geometric tails by the previous bounds. Consequently M_n/R_n=Pr(A≥floor(a₀)+J). Put u=q(1−q), a=(1−2q)/6, b=(1−6u)/24, c=a²/2, d=(1−2q)(1−12u)/120, e=ab, f=a³/6. Here a through f are local polynomial coefficients. Then

    M_n/R_n = 1/2 + E[−m−a]/(s√(2π)) + E[P(m)]/(s³√(2π)) + O(s^(−5)),
    P(m) = m³/6 + 3am²/2 + (−3b+15c)m + 3d−15e+105f − (m+3a)/24.

Summing the integer tails gives E[−m]=Δ+F(θ).

**Derivation.** In the local binomial expansion in standardized coordinate z, write H_j φ=(−1)^j φ^(j) for the probabilists’ Hermite polynomials. The mass divided by grid spacing 1/s is φ times

    1 + a H₃/s + (b H₄+c H₆)/s² + (d H₅+e H₇+f H₉)/s³ + …

To check the coefficients expand n log(1−q+q exp(it/s))−itnq/s. The first terms after −t²/2 are a(it)³/s, b(it)^4/s² and d(it)^5/s³. Exponentiation gives the displayed coefficients and Gaussian Fourier inversion gives H_j. This expansion works to any fixed order. Indeed on |t|≤log s the logarithm is analytic near zero with Taylor remainder at the next order bounded by that inverse power of s times a fixed polynomial in |t|. Exponentiation retains a Gaussian integrable envelope. Up to the inversion endpoints ±πs, the remaining characteristic function is bounded in modulus by exp(−2s² sin²(t/(2s)))≤exp(−2t²/π²). One can expand two orders further before summing over |z|≤log s to absorb any logarithmic factor in the uniform inversion remainder. Binomial and J tails outside |z|≤log s and |J|≤(log s)² are smaller than any fixed inverse power.

Sum on the midpoint lattice beginning at boundary m/s. Midpoint Euler–Maclaurin for a density B gives its upper integral plus B′(m/s)/(24s²), followed by odd derivatives times even inverse powers. For these Gaussian polynomials the remainder after any prescribed order is bounded by the next required order by retaining extra terms and using integrability of derivatives. The integral of H_j φ from z upwards is H_(j−1)(z)φ(z) for j≥1. Expand at zero using the finite moments of m. The first derivative term contributes −(m+3a)/24 to the cubic polynomial. At order s^(−l) the density correction has parity l, and every nonconstant Hermite term integrates to the opposite parity. Every odd derivative also flips parity. The zeroth normal tail has constant 1/2 plus odd powers. Thus after substitution only odd total powers survive, to every fixed order.

**Check.** For |Δ|≤1 the two omitted tails |j|>240 have individual masses at most (7/9)^(|j|−1) and |P(m)|≤10(|j|+3)^3 there. The majorant ratio is below 4/5, so the combined bound 100·244³·(7/9)^240 is below 10^(−12), included before division by √(2π). At D=100000, the cubic coefficient lies in [−9.2308330905,−9.2308323415] and the remaining discrepancy lies in [3.042,3.156]×10^(−12). The two largest D comparisons include zero at the retained decimal precision, limiting what those samples resolve. The expansion concerns the effective ratio. With the stronger transfer estimate one may insert the expansion in the exponential for the actual CDF. Expanding that outer exponential itself generally introduces even powers.

### Independent Fourier check and the size of the full oscillation

There is also a closed expression for every harmonic. Take U uniform on (0,1) and E independent exponential of mean one. Then V=log(U/E)/h has CDF ψ(exp(−hx)), by integrating exp(−U exp(−hx)). Thus J=ceil(θ+V) almost surely and

    F(θ)=−E[V] + E[{θ+V}−1/2].

The mean is (1−γ)/h, using the Euler constant γ=−Γ′(1), since the expectations of log U and log E are −1 and −γ respectively. For integer k>0 put τ=2π/h. Integrating the sawtooth against each Fourier mode and taking expectation gives coefficient

    −Γ(1−ikτ) / ((1+ikτ) 2πik).

The paired harmonic amplitude is consequently

    A_k = sqrt(π kτ / (sinh(π kτ)(1+(kτ)²))) / (π k).

This uses the [gamma modulus identity, DLMF 5.4.3](https://dlmf.nist.gov/5.4.E3) and Γ(1+z)=zΓ(z). The ratio A_(k+1)/A_k is below ρ=exp(−πτ/2) since the hyperbolic sine grows by more than exp(πτ) and the remaining prefactor decreases. Absolute convergence justifies evaluation at every phase. The full range lies within 2 A₂/(1−ρ) of 2 A₁ by evaluating at opposite first-harmonic extrema and bounding the uniform remainder.

The independent 256-trit amplitude is between 1.40289824738575636756 and 1.40289824738575636757 times 10^(−18). The vector of opposite-phase differences at 0 and 1/4, divided by two, recovers that amplitude up to at most 2 A₃/(1−ρ) before rounding, since even harmonics drop out. Its interval agrees. The **entire range** of F is between 2.80579649477151272639 and 2.80579649477151274387 times 10^(−18). As a separate check the mean of the four phase samples has harmonic error ≤A₄/(1−ρ), yielding γ in [0.57721566490153286060651209008240243104215931,0.57721566490153286060651209008240243104215937]. The smallness of the ripple is explained by the exponential attenuation of the first harmonic, and the second is smaller by another factor below 9×10^(−18).

## Binary blocks need a different inner probability

On G=(Z/4)^r × F₂^d with D=d+r−1, L=2^D, C=2^r−1, and log C/log L→c>0, set A~Binomial(n,1/2). Define g_D(a) as the probability a uniform binary a×D matrix maps some vector to an independent uniform binary right-hand side. Equivalently it is E[2^(rank−a)]. Then

    Pr(T≤n) = exp(−C E g_D(A)) + o(1).

The rank formula is computable with the R recurrence in Exact finite algorithm. This corrects the inner Poisson approximation, which here gives a strictly different critical profile below the crossover.

### Private rows give independence in the limit

Now v=w=α=1/2 and q=1/3. A single chart on a active rows asks whether a uniform binary affine system is consistent, since avoiding a kill requires high bit zero. The mean number of solutions is μ=L2^(−a) and the second moment ≤μ+μ² by pairwise independence. Thus f(a)/2≤g_D(a)≤f(a), f(a)=min(1,μ). The same rate localization applies with g_D in place of g. At a finite positive limiting chart mean, for fixed independent k charts, tilt their low sequences by product f(A_i) as before. Counts concentrate at x*=max(q,1/(th))<1/2 and every fixed joint binary pattern occurs a positive fraction of times with exponentially high probability.

Given the k low sequences, each chart’s active matrix consists of the other k−1 low columns restricted to its active rows, plus D−k+1 fresh uniform columns shared with the other charts. Fixed columns have full rank k−1 by the pattern property. Choose k−1 pivot rows for each based only on these fixed columns. Expose all pivot rows of the fresh columns, and every row active in two or more charts. Each chart still has linearly many unexposed **private** rows where only it is active. Eliminate fixed columns with the chosen pivots. For a given chart the nonpivot fresh rows after elimination are marginally independent uniform rows, conditional on its own pivot entries. Whenever the exposed nonpivot row count lies a fixed positive fraction of n below D−k+1, these rows have full row rank except with exponentially small probability. This exposure estimate is used for counts within a small linear margin above D or below it. For larger counts use the full-column estimate below.

When a_i≤D+o(n), after this exposure the unexposed rows are independent across charts and remain uniform even after the pivot subtractions. By invariance under column changes the final rank law depends on the exposed rows only through their rank. Given all exposed blocks of full row rank, the law for each is therefore the same up to exponentially small error as for a fresh (a_i−k+1)×(D−k+1) matrix plus the pivots. A fresh a_i×D matrix has the same reduced law upon conditioning on its first k−1 columns being independent, an event with exponentially small complement. For localizing counts it suffices to take a_i≤D+εn for ε smaller than half the private fraction. In this case relative error after division by f remains negligible by taking ε smaller still than the exponential rate divided by log 2. Alternatively the following full-column argument handles all a_i>D+εn. After eliminating the fixed columns, a uniform matrix then has full column rank except with probability ≤2^(D−a_i). The normalized conditional consistency probability 2^(rank−a_i)/f(a_i) is one on full rank and at most one always. This gives the same product estimate for all counts by replacing these large-count factors first. The independent high bits are independent right-hand sides. We obtain E I_k~(C E g_D(A))^k.

For a distinct dependent direction the binary analogue of the active fraction is 1/2+(1−2x*)^j/2 for a combination of j≥2 rows, since activity is even parity. It exceeds x*, and there is positive probability of an active combination with some input inactive. Under prescribed basis solutions the high bit is fixed on active rows and unrestricted on inactive rows. The common residual-column argument above therefore bounds the extra solutions by L·2^(−n(x*+η))+2^k·2^(−ηn) before the same localization adjustment. This yields vanishing expected dependent extensions and the same truncated Poisson argument. Lower orders disappear by the finite bounds.

### Why the distinction persists

Take a=D+j for fixed integer j and write μ=2^(−j). The limit g∞(j) exists. Conditioning on the first equation gives

    g_D(a)=(1−2^(−D))g_(D−1)(a−1)+2^(−D−1)g_D(a−1).

The change along each diagonal is summable. Transposing gives g_D(a)=μ g_a(D). For μ≥1, inconsistency occurs when a nonzero left vector kills the matrix and maps the right-hand side to one. These events are pairwise independent for distinct nonzero vectors. The first two union terms imply limiting inconsistency at least 1/(2μ)−1/(8μ²)>exp(−μ), since the inequality holds at one and the ratio to exp(−μ) increases. For μ≤1 transposition gives g∞(j)≤μ−μ²/2+μ³/8<1−exp(−μ), by the alternating series through degree four. Thus the Poisson substitution overestimates every limiting diagonal mark.

For 0<c<c* the subcritical lattice formula applies with θ=0 and H replaced by sum_j ρ^j g∞(j) by the same geometric majorants. This constant is strictly smaller than the one using Poisson marks. At a nondegenerate transition the resulting two predicted CDFs consequently stay separated.

### A partial theta series and an exact product

The binary limiting mark admits a closed series. Write Q₀=1/2 here, and (x;Q₀)_∞=product_{m≥0}(1−x Q₀^m). Then

    g∞(j)=sum_{m≥0} (−1)^m 2^(jm−m(m+1)/2),
    H_bin(ρ)=sum_{j in Z} ρ^j g∞(j)
            =(Q₀;Q₀)_∞² / [(1/ρ;Q₀)_∞ (Q₀ρ;Q₀)_∞],    1<ρ<2.

The mark is best evaluated at j≤0 and reflected by g∞(j)=2^(−j)g∞(−j) for positive j, avoiding large alternating terms.

To derive it let K denote the left nullity of a uniform a×D binary matrix, so g_D(a)=E 2^(−K). Denote by [K,m] the number of m-dimensional subspaces of a K-dimensional binary space. The identity

    z^K = sum_m [K,m] product_{i=0}^{m−1}(z−2^i)

follows by taking z=2^l and grouping maps from the K-space to the l-space by kernel, then by polynomial equality. The expected number of m-subspaces of the left kernel is [a,m]2^(−Dm). Insert z=1/2 and [a,m]=product_{i<m}(2^a−2^i)/(2^m−2^i) from counting ordered bases. At a=D+j this gives the exact finite series with the displayed limiting summand multiplied by product_{i<m}(1−2^(i−a)), which vanishes for m>a. Dominated convergence at fixed j gives the partial theta series.

Split H_bin at zero and reflect the positive j. The two geometric sums give, with x=1/ρ and q₀=Q₀,

    S(x)=sum_{m in Z} (−1)^m q₀^(m(m+1)/2)/(1−x q₀^m).

Indeed the negative indices m=−l−1 give the positive-j contribution with ratio ρ q₀^(l+1). All interchanges after reflection converge absolutely. Shifting the bilateral series gives S(q₀x)=−x S(x), since the extra sum of (−1)^m q₀^(m(m−1)/2) cancels under m↔1−m. The claimed product has the same functional equation and simple poles at all integral powers of q₀, with no zeros in the punctured plane. The ratio has removable singularities there and is bounded by its maximum on a compact fundamental annulus under scaling. Hence it is constant by removable continuation at zero and Liouville’s theorem, and multiplication by 1−x at x=1 fixes the constant to one. This is a direct derivation of the classical bilateral partial-fraction identity in the normalization needed here.

The symmetry ρ↔2/ρ and strict convexity in log ρ from the positive series give a unique minimum at √2. Run the finite calculation. The independent 192-trit evaluations at √2 by the bilateral sum and exact balanced_product both give

    4.942573781886358755896634438906585328595597
      ≤ min H_bin ≤
    4.942573781886358755896634438906585328595598.

The square mark is within [0.610321518048266425924048782090628564983520,0.610321518048266425924048782090628564983521]. Both 4/3 and 3/2 give H_bin beginning 5.11121995384179. In theta the first 20 terms of each nonpositive mark use alternating remainder ≤2^(−210). The positive product after 160 terms uses 1 minus the omitted sum as lower tail bound and one as upper. The reflected bilateral sum through 320 uses the two geometric tails bounded by 2ρ^(−321)/(1−1/ρ) at the minimum.

### Finite checks and a faster way to calculate the binary mark

The direct rank computation in the finite calculation chooses r=max(2,floor(D/10)), d=D+1−r and the first n with C E g_D(A)≤1. An earlier search chose r=1 at D=10. Then C=1, so the expected count never exceeds one and the proposed search bracket failed. The corrected cases use at least two long factors for the crossing experiment. This is a search parameter choice. The rank law also covers a single long factor.

Large denominators made repeated Fraction reductions in the direct rank recursion slow. For faster evaluation define T(D,a)=2^((D+1)a)g_D(a), a count including the right-hand side. The first-equation recurrence gives

    T(0,a)=T(D,0)=1,
    T(D,a)=T(D,a−1)+2^a (2^D−1) T(D−1,a−1).

Keep a single row of counts, overwriting from small to large a while carrying the previous diagonal value. To average with Binomial(n,1/2), use Horner evaluation of the binomial-weighted row at 2^(D+1) from a=0 upward, then divide once by 2^((D+2)n). This avoids repeated rational simplification and yields the same exact mark. Both direct summation and this recurrence were evaluated at 128 trits. At D=160, r=16, n=408 the nested rank expression lies in [0.408180278664,0.408180278665] versus [0.397166054138,0.397166054139] with Poisson marks. For all six dimensions 10, 20, 40, 80, 160 and 320 the two implementations give the same bracket index and the same reported 12-place rank-expression endpoints. At D=320 the first index is 822, the expression lies in [0.386914622775,0.386914622776] and the Poisson proxy in [0.376655536870,0.376655536871]. At D=640,r=64, n=1652 the nested rank expression lies in [0.405401412068,0.405401412069]. The intervals enclose the approximating expressions. Their transfer to true probabilities is asymptotic.

## Arbitrary finite Abelian p-groups via successive conditioning

The multi-block question has a general solution for finite probability bounds and the leading time at fixed exponent. The fine critical profile beyond two growing blocks remains open.

Write R_i for the number of cyclic factors of order at least p^i, i=1,…,b, with b the exponent index. The group order is p^(sum R_i). Set α=p^(1−p), w=1−(p−1)!α. For characters of order p^j build a tree of depth j, with branching counts

    B₁=(p^R_j−1)/(p−1),   B_i=p^(R_(j−i+1)−1)  for 2≤i≤j.

Each leaf represents one surjection to Z/p^j up to a unit. At depth i retain the kernel after reducing that surjection modulo p^i. To count branches, normalize a unit pivot on a factor of order at least p^j to coefficient one, using the first unit index to choose it consistently. The initial projective choice uses the R_j longest eligible factors. At digit i each factor of order at least p^(j−i+1) can contribute a new digit except the pivot, and shorter factors must still have zero there. The tree has no duplicated directions since two surjections with the same kernel differ by a unit.

Each normalized menu has p−1 independent uniform differences. A row is active at a node if all differences are in its kernel. Given the active row set, the corresponding differences are independent uniform on the kernel. A child keeps an active row with probability α. At the final digit, a leaf survives a row unless its entries cover every residue after division by p^(j−1). Its conditional survival probability per active parent row is w.

**Pair property.** For any two leaves branching into distinct children of a node at depth i−1, restrict both forms to the parent kernel and divide by p^(i−1). These map onto Z/p^(j−i+1) and have distinct kernels modulo p. The pair is surjective modulo p and hence onto the full pair, since two image vectors with unit determinant generate it. Conditional on the parent active rows, the two projected lists are therefore independent. This is a statement for any two leaves across children. Whole subtrees need not be independent.

### Two scalar recursions

For n active input rows start a leaf with score one if surviving and zero otherwise, of mean w^n. Work upward. For i from j down to one, let m(n) be the mean of one child score and combine B_i children. Before passing to the next level replace a function f(n) by E[f(Binomial(n,α))]. There is no such replacement after the root combination.

* **Upper bound U_j.** Start m(n)=w^n and combine by f(n)=min(1,B_i m(n)). The union bound and conditioning give an upper bound on any surviving leaf of this order. Retain the unclipped root value V_j=B₁m(n).
* **Lower bound L_j.** Start the same way and combine by f(n)=B_i m(n)/(1+(B_i−1)m(n)). This has a score realization. Sum child scores and divide by 1+(B_i−1)m(n). By induction each child has equal first and second moments m(n). The cross moments are m(n)² because each child score expands as a sum over leaves of functions of that leaf’s projected path alone, to which the pair property applies. Thus the parent score again has equal first and second moments f(n). Mixing over binomial counts preserves the equality. Cauchy–Schwarz gives probability of nonzero score at least f(n).

Hence

    max(0,1−sum_{j≤b} U_j) ≤ Pr(T≤n) ≤ 1−max_{j≤b} L_j.

The cruder bound j/(j+V_j) for the probability of no surviving leaf of order p^j also follows by using the clipped mean rule as a score. Sum child scores and divide by max(1,B_i m(n)). At height h the normalized score has second moment at most (h+1) times its mean by induction using cross moments. The raw root sum has variance at most j V_j, so Cauchy–Schwarz gives the stated bound. The new normalization retains the exact second moment at each step and is particularly helpful when the top branching count is small.

### Leading time at any fixed exponent

Let b,p stay fixed, N=sum R_i→∞, and assume R_i/N converge. For the top-order tree put c_i=lim log B_i/N and v₀=−log w. Compute continuous functions

    F_b(t)=c_b−t v₀,
    F_i(t)=c_i+max_{0≤z≤1} [min(0,F_(i+1)(tz))−t I(z)],

where I is the binomial rate function at α. For b=1 use the root branching count as usual. Define t_i as the right endpoint of {t≥0 : F_i(t)≥0}. Then T/N tends in probability to t₁. This gives a finite variational algorithm even when several c_i vanish.

Indeed the unclipped mean logarithms divided by N converge to these functions for n/N→t, by the same binomial term bounds as in Two regimes. Uniformity on compact sets follows by sequential convergence, using compactness of z and approximating a maximizer by grid points (at t=0 the z dependence disappears). Both clips have the same exponential rate since the lower clip is between half and one times the upper at identical input. Each function is nonincreasing and concave. In coordinates (t,y=tz) the negative binomial cost is jointly concave, clipping a concave function from above preserves concavity, and maximizing over 0≤y≤t preserves it. Each tends to minus infinity by splitting z below α/2 and above. For c_i>0, F_i is strictly positive below t_i by concavity. The lower clip then tends to one there since B_i m→∞. For c_i=0, t_i=t_(i+1)/α by the unique zero of I and the nonpositive clipping. Below t_i, typical child counts fall strictly below the next threshold. The lower bound tends to one by induction, binomial concentration and the fact that the lower clip is at least its input. The last level with c_b=0 has t_b=0, a vacuous below-threshold statement.

Above t₁, V_b tends exponentially to zero. The shorter order-j tree is the final j levels of the top tree except for its first branching count, at most twice the corresponding top count. The scalar means decrease with n. Thus if V_b<1 then the next raw mean at the same n is at most V_b, since binomial thinning only reduces n and branching counts are at least one. Iterate to get U_j≤2V_b for all lower orders. This completes both sides of the leading-time law.

### Certificates at several depths

Exact integer binomial transforms use common denominator K^n at each thinning, K=p^(p−1). To transform numerators x_i with denominators D^i, repeatedly replace adjacent entries by (K−1)D x_i+x_(i+1) and take the first entry at row n over (KD)^n. The first calculation implements upper clipping and the crude variance bound. It also checked all 171 exact direction-census steps and 21 rank-recursion readouts against these bounds. The initial search horizon 1200 failed to bracket the late crossing for the first profile. Increasing the search horizons to 2000,750,1800 supplied the crossings without changing the mathematical bounds.

The improved lower recursion rounds down at each monotone operation on the ternary grid. Both 128 and 192 trits give the same listed steps. The early columns certify perfect probability ≤5%, and the late column certifies ≥95%. These are sufficient times, without a claim of optimal quantiles.

| R, p=2 | sites | crude early | improved early | late |
|---|---|---|---|---|
|31,21,12,6,2|2^72|289|1324|1570|
|45,30,15|2^90|424|432|480|
|60,40,20,10|2^130|1286|1309|1411|

The 2^72 example has only three top branches. The crude upper bound for perfection can remain large even with near-certain survival underneath, explaining why preserving the conditional second moment pays off.

### When does the ordinary mean give the right leading time?

For the fixed-exponent limit above put u=(p−1)!α^b, g=−log(1−u), and let A_l=(c₁+…+c_l)/log p, the limiting fraction of dimension counted from the longest factors. Here sum c_i=log p. Define binary relative entropy I_y(x)=x log(x/y)+(1−x)log((1−x)/(1−y)). Then the leading time equals the ordinary expected-survivor prediction N log p/g **if and only if** every one of the following b−1 inequalities holds:

    A_l ≥ f_l = I_(α^l)((α^l−u)/(1−u)) / g,    1≤l<b.

When one fails, the actual leading time is strictly earlier.

To see the criterion, write y₀=1 and y_i=y_(i−1)z_i with 0≤z_i≤1 for i<b. A path of active fractions incurs costs d_i=y_(i−1)I_α(z_i) for i<b, and d_b=y_(b−1)(−log w). Expanding the variational recursion shows F₁(t)≥0 precisely when some path satisfies

    t sum_{i≤l} d_i ≤ sum_{i≤l} c_i  for every l=1,…,b.

At each minimum with zero, both the current inequality and all its continuations must hold. Maxima are attained by compactness, which also handles zero fractions. The total cost is the relative entropy of a distribution over the first inactive level and the final survival outcome, against their original probabilities including an extra outcome for killing with forced mass zero. This follows by expanding the binary logarithms and telescoping. The original probabilities of first inactivation at i<b are α^(i−1)(1−α), and final survival given the preceding levels contributes α^(b−1)w. Total original mass on allowed outcomes is 1−u. Hence the minimum total cost is g, uniquely attained by conditioning on survival (subtract g to obtain relative entropy to that conditional law). This forces y_l=(α^l−u)/(1−u) for l<b. All earlier inactivation masses are multiplied by the same factor 1/(1−u), so the prefix costs reduce to the binary entropies displayed above. At t=log p/g only this path can meet the final constraint, giving the equivalence.

**Each intermediate depth can be decisive.** Put f₀=0 and f_b=1. The increments of f are strictly positive and strictly increasing. For l<b write x=α^l. The numerator is

    g + (x−u)log(1−u/x)/(1−u)
      = g + (−u + sum_{k≥1} u^(k+1)/(k(k+1)x^k))/(1−u).

The positive exponential terms give strict increase and convexity. Also f_(b−1)<u/α^(b−1)≤1/2 by log(1−z)<−z and g≤u/(1−u), so the last increment is larger as well (b≥2). Perturb the b−1 interior f-values independently by sufficiently small signed amounts. Strict increase and convexity persist, so the perturbed successive differences, in reverse order, are valid decreasing positive limiting rank fractions. Rational approximations preserving the signs give integer rank profiles after scaling. Thus **every subset** of the prefix tests can fail while the others hold strictly.

For p=2,b=5 the thresholds begin .01639064, .05028389, .12310733, .29573218. The rank profiles (50,30,14,5,1), (50,30,16,2,2), (64,25,5,4,2), (72,12,9,5,2) scaled by a growing common multiplier violate exactly levels 1, 2, 3, 4 respectively. The four comparison families based on (31,21,12,6,2), (45,30,15), (60,40,20,10), (5,4,3,2,1) pass every level. Native logarithms at 112 trits separate all signs in prefix. These are proportional growth conclusions, distinct from the finite probability brackets.

## What remains open

For three growing blocks of adjacent exponents, the classes of usable menus form multiple levels. The finite bounds and the leading-time criterion apply. The next question is whether conditioning on the active counts at each level yields the limiting CDF inside the transition window and which rank distributions enter. The two-block laws identify the dependence that the calculation must preserve.

## P. Harmonics of the exact integer-time mixing probability

Consider the ternary adjacent-block model above. Use G_D=(Z/9)^r × (Z/3)^d with D=d+r−1, C=(3^r−1)/2, h=log(9/7), g=log(81/79), q=7/79. For each sufficiently large integer D set a=D log(3)/h, n=⌊a/q⌋ and r nearest to (gn−D log 3+log 2)/log 3. Define θ={a}, Δ=nq−a, R=C3^D exp(−gn), s=√(nq(1−q)) and let P_D denote the actual exact-mixing probability at n. The centered observable

    Y_D = s√(2π) (−log(P_D)/R−1/2) − Δ + (1−2q)/6

has, for every fixed integer k≥1, the exact Cesàro harmonic

    lim average_D Y_D exp(−2πikθ) = −Γ(1−ikτ)/[(1+ikτ)2πik],    τ=2π/h.

Here averaging runs over consecutive dimensions up to a growing cutoff, omitting a fixed initial segment. This turns the coefficient harmonic derived above into a recovery formula on actual integer-sized group probabilities.

Indeed r/D→g/(qh)−1 in (0,1) by the crossover calculation, so both ranks grow, R stays bounded away from zero and infinity and Δ is bounded. The transfer and expansion give Y_D=F(θ)+o(1) since P_D stays bounded away from zero. Irrationality of log(3)/h follows by prime factorization. Geometric summation gives zero Cesàro mean at each nonzero integer frequency of θ. Apply the absolutely convergent Fourier series of F derived above, passing from finite sums by a uniform tail bound. The result is asymptotic, with no finite dimension cutoff asserted.

## Q. The rounding artifact starts at frequency 79

Drop the subtraction of Δ in P, keeping all other terms and using floor times. The limit changes by zero at positive k not divisible by 79, and by 1/(2πik) at every positive multiple of 79. The mean changes by −7/158. The first harmonic therefore survives without a rounding correction, while high harmonics can be dominated by the arithmetic of observation times.

To see this, a/q is an irrational rotation sampled modulo 79. Thus n mod 79 and u={a/q} have the uniform product limiting law, by geometric sums and interval approximation. Now θ={q(n+u)} and Δ=−qu. Averaging exp(−2πikqn) over the 79 residues gives zero unless 79 divides k. Otherwise integrate −qu exp(−2πikqu) over [0,1], giving 1/(2πik) by parts when k is positive. At k=0 the integral is −q/2. This calculation applies to the prescribed floor rule.



---

# Inverse design of divisibility in killed walks

Sean Brady  
December 26, 2026

## Abstract

A single local loss can eliminate all common factors of three, slow their arrival or leave the entire sequence unchanged. We identify the governing moment, locate a simultaneous optimal starting site in the resonant case and invert the symmetric coefficient map to prescribe a staircase of common divisors.

## The forward problem

A single escape site can stop all common factors of three, slow their arrival, or leave their entire schedule unchanged. The deciding quantity is the power of three in the number of escape choices.

### **A.** Three clocks

On m=3^a ≥9 cyclic sites start at zero. Take jumps −1,0,1 with d labelled copies each, 3∤d. On arrival at zero discard h of the d labels per jump (0≤h≤d). Let V(n) be the largest exponent of three dividing every surviving endpoint count, r=(m−1)/2, q=m/3. For n≥1 the answer is

* 3∤h gives V=0.
* 3∣h and 9∤h gives V=floor((n−1)/r).
* 9∣h gives V=max(0,ceil((n−r)/q)).

On nine sites d=10 and h=1,3,0 give V(100)=0,24,32. The free valuation supplies the key estimate.

#### Free walk

Let m=3^a with a≥2, q=m/3, e=2q. Start at any point. At each time choose uniformly among three prescribed translations representing all three residues modulo three. Choices are independent and the schedule is fixed. Then the common 3-adic valuation of all endpoint counts (minimum over endpoints) is

    t = max(0, floor((2n-q)/e)).

The least scale is n−t since probabilities have denominator 3^n. At every n with 2n=m−1+te, every endpoint count divided by 3^t is congruent to (−1)^t modulo three.

#### Weight reduction

Encode counts in Z[x]/(x^m−1), and put y=x−1. Changing bases is integral and invertible. Assign 3 weight e and y weight one, adding weights on products. In the reduction
y^m = −sum_{j=1}^{m−1} binom(m,j)y^j
only j=q preserves weight, with leading term −3y^q modulo higher weight. Indeed binom(m,j)=(m/j)binom(m−1,j−1), and (1+y)^(m−1) has alternating coefficients modulo three by Frobenius. Hence j=q,2q have valuation one and the others at least two. At j=q the unit is 1 modulo three.

Each step polynomial has constant 3, linear coefficient divisible by three and quadratic coefficient 1 modulo three by the residue condition. Its unique lowest term is y². The starting monomial has lowest term 1. Thus the product has unique leading term y^(2n). Reduction repeatedly lowers its exponent by e, leaving (−3)^t y^(2n−te) plus strictly higher weight. Every reduced exponent lies below m, so valuation less than t would have weight at most (t−1)e+m−1 < 2n when t>0. The leading coefficient realizes equality in valuation. At the stated special times higher weight forces divisibility by another three, and y^(m−1) equals the all-ones vector modulo three. This also explains why the savings recur.

### Derivation

Divide out d per step in rationals with denominator prime to three. Write A for the free count matrix and g=h/d. Modulo three, A is multiplication by (x−1)^2/x in the cyclic polynomial ring with (x−1)^m=0. Thus A^r is all ones modulo three and later powers vanish there. For unit g, put F=Σ(A^n)₀₀ z^n modulo three, of degree r. The return series after escape is F/(1+g(F−1)) by expanding each arrival multiplier as 1−g and marking selected positive return times. For g=1 this simplifies to 1, so instead use the pre-filter series (F−1)/(1+g(F−1)) of positive returns before the last filter. This latter fraction for every unit g is reduced with nonconstant denominator. Eventual vanishing is impossible. A zero count vector modulo three at any step would force eventual vanishing.

For nonunit g expand the full endpoint vector with j marked arrivals. Each mark contributes −g and splits the history into free segments, the last possibly empty. A segment of valuation cost b (free vector common valuation) has length ≤r+qb by the free valuation formula. Return entries have at least this valuation. With total cost ≤k, lengths therefore sum to at most (j+1)r+q(k−j v₃(g)). For valuation one the unique maximum is (k+1)r, attained by k marks and all segments of length r. After division by 3^k this term is a unit at each endpoint modulo three. For valuation ≥2 the unique maximum is r+qk since r<2q, attained without marks and sharp by the free valuation formula. Zero escape is free. These last times of cost ≤k determine all steps since integer transitions preserve divisibility.

### **B.** Movement and multiplicity

Any single starting site y works. In the unit case replace F−1 in the numerator of the pre-filter fraction by Σ_{n≥1}(A^n)₀ᵧ z^n. It has degree r and zero constant, so the denominator of degree r with constant one cannot divide it. In the nonunit cases the free column is simply translated.

More generally at time t let site i discard h(t,i) labels with all h divisible by three. When every h is divisible by nine the free clock holds unchanged. When the sum over sites has valuation one at each positive multiple of r the middle clock holds. Indeed expand marks with diagonal weights −h(t,i)/d. At maximal length the free blocks modulo three are all-ones matrices, so after stripping 3^k the endpoint residue is exactly the product over t=r,2r,…,kr of −Σᵢh(t,i)/(3d) modulo three. This is also necessary for that maximal length. Thus a single trap of valuation one can move arbitrarily. Site schedules are fixed externally, independent of the path. If the total cancels at a multiple of r the middle formula fails at the corresponding maximal length.

### **C.** A physical clock independent of the arithmetic classes

Choose each labelled jump uniformly. For a fixed trap with g=h/d>0, from zero the mean lifetime in steps is m/g. To see this, the mean first hit from y=1,…,m−1 is 3y(m−y)/2 by second differences with zero endpoints (finite by a uniform positive chance to hit in m steps). Averaging after one jump from zero gives mean first positive return m. Each failed kill renews at zero. From y≠0 add (1−g)m/g to the first hit mean. For fixed G>0 take h=1,3,9 and d=3 floor(hm/(3G))+1 for sufficiently large m. All three means from zero divided by m² tend to 1/G. Yet the first common factor appears at r+1 or never, and at floor(tm²) steps for fixed t>0 the valuation divided by m tends respectively to 0,2t,3t. This separates the time scales even at matched leading mean.

### **D.** Exact checks

Direct integer recurrence checked every h for d=10,28, every starting distance and n=1 through 4m.

For m=9 the characteristic polynomial of (I−gE₀₀)A is x⁹+g(x⁸+x⁶+x⁵) modulo three. Thus a unit g breaks nilpotence independently of the time sweep.

### **E.** Two traps measure the ternary part of their separation

Two individually clock-changing traps can restore the free clock together. Start at zero. At distinct sites 0,b discard h₀,h_b labels respectively on each arrival, both divisible by three exactly once and their sum divisible by nine. Other sites keep every label. Keep the same m,d,r,q as above. Set s=gcd(b,m). The last n for which V(n)≤k is exactly

    L(k) = r + max(kq, floor(k(r−s/2)))    (k=0,1,…).

Thus the gap sequence recovers s from its first two gaps. When s=q the free clock wins. Otherwise gaps alternate r−(s+1)/2 and r−(s−1)/2. On 27 sites with d=10 and losses 3,6 at separations 1,3,9 the first four last times are respectively (13,25,38,50), (13,24,36,47), (13,22,31,40). Each pair in the output gives the last time before a jump and the new valuation.

#### Weighted reduction

Work over rationals with denominators prime to three. Set Y=x−1 and assign a term cY^i weight 2q v₃(c)+i. Reducing by (1+Y)^m=1 never decreases weight. Indeed v₃(binomial(m,i))=a−v₃(i) for 0<i<m by extracting m/i and using (1+Y)^(m−1)≡Σ_{i<m}(−Y)^i modulo three. Only i=q gives equality in i+2q(a−v₃(i))≥m. The free step A=(Y²+3Y+3)/x has unique lowest term Y², since x⁻¹=x^(m−1). Thus at n=r+qk the leading term Y^(m−1+2qk) reduces uniquely by k equal-weight substitutions to a coefficient of valuation k at Y^(m−1). All other terms have higher weight. Later times have valuation >k. The triangular change to site coefficients is integral and invertible. This also derives the free clock independently.

#### Reflection channels

Reflect i↦b−i and write u±=e₀±e_b. Free propagation preserves parity. Expanding marked arrivals as before, each mark receives the pair values projected onto ± by (e₀ᵀ±e_bᵀ)/2 and emits one u±. Its coefficient for unchanged sign is −(h₀+h_b)/(2d), costing at least two powers of three. A flip costs exactly one, with coefficient −(h₀−h_b)/(2d). Start with e₀=(u+ + u−)/2.

A free internal block of n steps between projections is scalar (A^n)₀₀±(A^n)₀ᵦ. The minus scalar is the constant site coefficient of A^n(1−x^b)(1−x^(−b))/2. Each difference has weight ≥s since its reduction modulo three starts at degree s. Thus with valuation cost c the internal length is at most r+qc for plus and r−s+qc for minus. At c=0 both maxima are sharp. The plus scalar is 2 modulo three, and the minus product at n=r−s starts at Y^(m−1) with unit coefficient modulo three, whose constant site coefficient is a unit. The final vector uses just one difference for minus, giving maxima r+qc and r−(s+1)/2+qc. At c=0 the latter starts at degree m−2 modulo three and is nonzero. The first block also has internal bounds because the initial vector was split at the trap sites.

With f flips and j unchanged marks, there are f+j+1 blocks. Relative to all plus blocks, sign alternation costs at least ceil(fs/2) steps. Delete duplicate signs, then count minus blocks, charging s internally and (s+1)/2 finally. Hence at total cost ≤k,

    n ≤ r+qk + f(r−q)−ceil(fs/2) + j(r−2q).

For s=q every nonempty marking falls strictly short of r+qk, leaving the free column. For s<q we have s≤q/3 and r−q>(s+1)/2 (here q≥9). The maximum requires f=k and j=0. In the final parity reached from plus by k flips only the all-flip sequence starting plus can attain it. Every block must attain its cost-zero maximum. The internal maxima are positive, so this is a legal unique marking schedule. Its stripped product is nonzero modulo three. The opposite parity cannot cancel it since two is invertible. This yields L(k), including k=0.

### **F.** A moment law for every fixed array of weak arithmetic defects

Take any fixed losses 0≤h_i≤d, all divisible by three. Start at any site. In the field of three elements form C(x)=Σ h_i/(3d) x^i. Let l be its order at 1 (infinite for zero), c its first nonzero coefficient in Y=x−1. Put W=max(2q,m−1−l).

* Unless l=q−1 and c=1, the exact last time V≤k is r+floor(kW/2).
* In that exceptional case L(0)=r and L(k)≤r+kq−1 for every k≥1.

Only the first nonzero binomial moment matters away from resonance. This includes §E because 1−x^b has order gcd(b,m). The classification uses residues of label losses modulo nine, even when d is large.

#### Why only one moment survives

Increase the weight of three in Weighted reduction to W. Free propagation raises weight by at least two. Its equal-weight moves advance degree by two, wrapping at m by subtracting 2q at the price of a factor of three with unit multiplier −1 only when W=2q. Here binomial(m,q)/3≡1 mod 3 by the same binomial identity.

Write D for sitewise multiplication by h_i/(3d), so the filtered step is (I−3D)A. In the Y basis the coefficient at site i of Y^(m−1−u) modulo three is (−1)^u binomial(i+u,u), by the negative binomial series for (1+z)^(m−1−u) through degree m−1. Thus the coefficient of Y^v in its image under D pairs C with (−1)^u binomial(i+u,u)binomial(i,v). For u+v≤l<m this is a linear combination of binomial(i,j), j≤u+v, with top coefficient (−1)^u binomial(u+v,u). Indeed expand the first factor by Vandermonde and count two subsets by union size. Consequently terms below v=l−u vanish modulo three, and at equality the coefficient is (−1)^u binomial(l,u)c. For C=0 all vanish modulo three.

Hence −3D never lowers weight (two threes already cost more than m−1). Its only equal-weight moves require W=m−1−l and an incoming degree m−1−u, 0≤u≤l. They subtract W from the degree and extract a three with unit-scale coefficient −c(−1)^u binomial(l,u). The initial point starts with constant 1 and higher weights. At time n all terms therefore weigh at least 2n, giving the upper bound.

At n=r+floor(kW/2) track degree 2n−kW (m−1 or m−2) after extracting k threes. Only equal-weight moves contribute modulo three. Each extraction offers a fresh independent choice. Before the first, degree runs upward by twos from zero. After a defect it restarts at degree ≤l, after a wrap at q or q+1. These restart degrees lie below m−1−l whenever defects are active. Thus every allowed defect degree of the current parity is reached before wrapping. The terminal degree is the largest in its parity, so every sequence of k choices fits, with remaining steps uniquely filled by straight advances. The parity before extraction number j+1 is jW modulo two. A wrap and a defect cannot occur in the same step at equal weight.

For l<q−1, l>0, the binomial sum for either parity of u is ±2^(l−1), nonzero modulo three. For l=0 only even parity occurs and its sum is one. For l>q−1 only wrapping contributes. For l=q−1 only even parity occurs and the combined multiplier is −1−c·2^(l−1)=c−1 modulo three. This gives sharpness in all stated cases. In the resonant case the only possible degree at n=r+kq and cost k cancels.

### **G.** The exceptional class remembers where the walk began

For m=9,27,81 test every C=uY^l, u=1,2 and 0≤l<m with canonical losses 0,3,6 and d=10, up to 6m steps from zero. Only l=q−1,u=1 departed from the uncorrected schedule. At m=9 discard three at each of sites 0,1,2 of ten. From 0 the first four offsets are 0,1,1,1. From 1 they are 0,1,4,3. A single universal one-step correction fails.

### **H.** A resonant block and a delayed switch between two exact clocks

For m≥27 discard h labels on the centered q consecutive sites −(q−1)/2,…,(q−1)/2, none elsewhere, h/(3d)≡1 mod 3. Start at y. Then

    L(k)=r+kq−min(k,(gcd(y,m)+1)/2)  for y nonzero,
    L(k)=r+k(q−1)                   for y zero.

In particular a displacement of q hides its effect for (q+1)/2 successive factors. Reflection separates an even mode with constant spacing q−1 and an odd mode with spacing q and a delayed onset. The finite switch records the divisibility of the starting displacement.

#### Odd mode

Project by reflection around zero, an integral splitting at three. The odd initial vector (x^y−x^(−y))/2 has leading weight s=gcd(y,m) for nonzero y. Indeed s≤q and the first unit binomial coefficient occurs there. In §F the centered block has C=x^(−(q−1)/2)Y^(q−1) modulo three. Starting at degree s leaves every odd choice available. At each extraction the odd-parity sum gives multiplier −1+2^(q−2)≡1 modulo three. The last attainable degree is m−2, so the odd last time is (m−2−s)/2+kq.

#### Even mode

Write N=r+1 and P(t) for the monic characteristic polynomial on the even space. Modulo three the orbit of the even initial vector through step r is a basis. Successive lowest degrees are 0,2,…,2r. Consequently the orbit is an integral basis over rationals with denominators prime to three. Time evolution can be computed by reducing t^n modulo P. We show that the coefficient at drop q−1 (degree N−q+1) has valuation one, with every larger drop divisible by nine. All positive drops are divisible by three by nilpotence.

For the free matrix the polynomial is
    (t−3) Θ_q(x) (1+x^q+x^(−q)),  t=1+x+x^(−1),
where Θ_q=Σ_{|i|≤(q−1)/2} x^i. Indeed Θ_m factors this way and the even eigenvalues take one per inverse pair of mth roots, plus the constant mode. The first two factors together reduce to t^((q+1)/2) modulo three. The last is monic of degree q and reduces to t^q. It has constant 3 and derivative zero at t=0 by taking x a primitive cube root. Thus modulo nine at drops ≥q−1 only drop q contributes, with coefficient 3 (the first factor group has degree <q−1).

To first order modulo nine the correction at drop j is
    3 Σ_{i in block} ((A^j)₀₀+(A^j)₀,₂ᵢ)/2.
This follows by expanding det(I−zA+3zDA) to first order using (I−zA)⁻¹, the free determinant being 1 modulo three, and taking the trace against the even projector. The diagonal sum vanishes modulo three inside the multiplier. For j>q the remaining sum vanishes since A^j mod 3 is divisible by Y^(2j), and summing against the doubled block multiplies by a polynomial of order q−1, reaching degree ≥m. At j=q the three jumps 0,±q of A^q meet only the central doubled site. At j=q−1 the doubled block captures precisely the even offsets of the ordinary Laurent power, summing to (3^(q−1)+(−1)^(q−1))/2. Hence the correction cancels drop q and leaves a unit times three at q−1.

Since N<2(q−1), assigning weight q−1 to three makes the sole equal-weight polynomial reduction the drop q−1. Reducing t^(r+k(q−1)) reaches degree r with exact cost k, and later times exceed cost k. Taking the later of the two parity times finishes the argument.

#### Context

The free weight reduction is related to Weisman's congruence for alternating binomial sums on residue classes, described in [Sun and Davis, p. 2](https://www.lehigh.edu/~dmd1/SunDavis.pdf#page=2). The free schedules concern translation menus. Here the losses are spatial and destroy translation invariance. The new calculation tracks the binomial moments of that spatial filter and the competing parity channels.

Direct integer walks at m=27,81,243 through 12m using (d,h)=(10,3),(14,6) and the distinct starting sites in {0,1,2,3,6,9,m/3,⌊m/2⌋} matched 500,564,560 threshold crossings respectively.

### **I.** Odd prime family

Let p be any odd prime, m=p^a with a≥2, q=m/p, Q=(m−q)/2, r=(m−1)/2. Use one left, one right and p−2 stay choices, each with d copies, p∤d. Discard h_i of the d copies of each choice on arrival at i, p∣h_i, 0≤h_i≤d. Measure common p-divisibility from any point start. §F holds with C=Σ(h_i/(pd))x^i mod p, W=max(2Q,m−1−l), and exception l=q−1, c=−2. The strict bound there is L(k)<r+kQ for k>0. The centered block §H holds with q **sites**, spacing Q in place of q, and h/(pd)≡−2, provided r+1<2(Q−1). In particular the offset for y≠0 is still min(k,(gcd(y,m)+1)/2).

For the general moment formula, the weight proof is unchanged after replacing three by p, the free numerator by Y²+px, and wrap loss by 2Q. Indeed i+2Q(a−v_p(i))≥m, with equality only for i=q, and binomial(m,q)/p≡1. For resonance the even sum is 2^(q−2)≡1/2 by Frobenius, giving −1−c/2 and opposite parity −1+c/2. The latter equals −2 at resonance, so odd propagation survives.

For the even calculation put t=p+x+x⁻¹−2. The free even polynomial factors as (t−p)Θ_q(x)Θ_p(x^q). The last factor reduces to t^Q modulo p. Its constant and linear coefficients are p and zero modulo p². At t=p its value is p and its derivative is q²Σ_{j=1}^{(p−1)/2} j² by expansion around x=1. Translation to zero preserves these congruences since the quadratic coefficient vanishes mod p and Q>2. The remaining monic group of degree (q+1)/2<Q−1 reduces to a pure power. Thus only drop Q contributes modulo p² among drops ≥Q−1 before filtering.

The same first-order trace computation now multiplies the doubled-block sum by pc/2. Above Q the sum vanishes by degree. At Q the free Laurent power modulo p is Σ_{|j|≤(p−1)/2} x^(jq), giving doubled-block sum one. At Q−1 denote the Laurent coefficients by b_i. They satisfy b_(i−1)−2b_i+b_(i+1)=1 at those multiples of q and zero elsewhere, by multiplication by the free step mod p. Starting with zero on the far left gives b_0=Σ_{j=1}^{(p−1)/2} jq=0 mod p and by symmetry b_i=|i|/2 for |i|<q modulo p. Thus the doubled-block sum is (q²−1)/4≡−1/4. The first correction cancels drop Q and the second leaves p/4 modulo p² at drop Q−1. The same cyclic basis and weight argument apply because r+1<2(Q−1).

**J.** Correction at resonance. The initial monomial sweep applied the generic prediction to p=3,l=q−1,c=1 and stopped at m=243,y=121,k=1 with 201 versus 202. This is the translated resonant block, since Y^(q−1)=1+x+…+x^(q−1) modulo three. Its displacement is q. The corrected prediction subtracts min(k,(q+1)/2) there. The independent recurrence retains residues modulo p^(K+1), divides by p on every crossing, and removes one digit of precision each time. This suffices through threshold K inclusive.

The corrected check matched 2,472 crossings on m=25,49,121,169,125,343,243,625,729, including 126 thresholds per block start on 729 sites.

### **K.** Infinite schedules by finite arithmetic

A general certificate applies to integer transitions. Given a monic annihilator with coefficients c_j at drops j≥1, let α=a/b=min v₃(c_j)/j over nonzero coefficients in lowest terms. Use the first N vectors for a degree N relation. Choose C=min(V(n)−floor(nα)) over these vectors and w(n)=floor(nα)+C. Divide vector n by 3^w(n). In the scaled recurrence the multiplier from lag j is −c_j/3^(w(n)−w(n−j)), integral since the exponent is at most ceil(jα). Thus a window of N scaled vectors modulo 3^R and the phase n mod b evolve deterministically. A repeated state certifies all future valuations if no vector vanishes at this precision along the prefix and cycle. For a repeated state T steps later, V gains Tα. Precision exhaustion requires more digits or a sharper annihilator.

**L.** Nine sites, complete resonant census. Set d=10, h_i in {0,3,6}, y=0. Of 729 resonant profiles (three independent binomial constraints on nine trits), all 702 lacking reflection about zero have eventual increment 1 every 3 steps. Of 27 symmetric ones, 25 have slope 1/2, one has 2/3 and one has 3/4. The last is h/3=001200210 in cyclic order. It has V(n+36)=V(n)+27 from n=1. The other outlier 012211221 has V(n+9)=V(n)+6 from n=2.

The nine-site census used direct thresholds through k=60, grouped into 24 symmetry classes. Newton identities from power traces give the characteristic recurrence, restricted to even vectors when symmetric. Each certificate records each h/3 under h, coefficients, scaling, precision, repeated state indices, prefix and repeating valuations with gain. At most four trits and 325 advances sufficed. Reduction to a shorter period tests every phase of the repeated part, then extends backwards while the relation holds.

### **M.** Larger symmetric census

On the even space with point start at zero, the asymptotic slope equals the minimum coefficient ratio used above. Indeed the Krylov basis modulo three is triangular as in §H. In this basis V(n) measures the remainder of t^n modulo P. The recurrence gives a lower bound nα+O(1). For an upper bound use a root of valuation α in an algebraic closure of the 3-adics. Every nonzero root has valuation ≥α by comparing the leading term against the others. If all had strictly larger valuation, every elementary symmetric coefficient would exceed its defining lower bound at an attaining drop. Evaluating the remainder at such a root gives V(n)≤nα.

For m=27, d=10 and the same loss alphabet, the 19683 centered symmetric resonant profiles have slope frequencies

| slope | 1/8 | 1/7 | 2/13 | 1/6 | 2/11 | 1/5 | 2/9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| count |13122|4374|1458|648|54|23|4|

The largest is twice the free slope. The even transition is tridiagonal with doubled first outward edge and doubled last diagonal. Expanding successive principal determinants gives the characteristic polynomial. Profiles use the symmetric basis x^(−j)Y^(2j), fixing the first nonzero coefficient at j=(q−1)/2 to 1, leaving q free trits. **N.** In the first basis choice each row has an extra sign (−1)^j, harmless on free rows and positive at j=4, but negative at j=1. The nine-site calculation with the opposite leading coefficient gave 27 slopes of 1/3. Restoring the sign reproduces the nine-site census in §L.

## The inverse problem

### **O.** Prescribing a clock

Put m=3^a≥9 and r=(m−1)/2. Start at site zero, jumping by −1,0,1 with d equally likely labels per jump, 3∤d. At each arrival at site i keep w_i of the d labels for each direction, with w_i=w_(−i)≡1 mod 3 and d≡1 mod 3. Kill the other histories. For any positive B and 1≤J≤r, both integers, one can choose these counts so that the common ternary valuation of the endpoint counts is exactly

    V(n) = B max(0,ceil((n−r)/J))   for every n≥0.

At the same time every w_i/d can approximate any specified reflection-symmetric survival profile in [0,1] as closely as desired. The denominator d is allowed to grow. The residual power of three in the common probability denominator is max(0,n−V(n)). For V(n)>n the remaining factors occur in the numerators.

On nine sites choose d=258280326000001 and w at distances 0 to 4 equal to 129140267190694, 129140281962757, 129140194366969, 129140166759985, 129140163000001. Each survival chance is within 1/2000000 of one half. The sequence from step one is 0,0,0,0,4,8,12,16,… . Taking J=4,B=3 instead keeps the same tolerance yet yields 0,0,0,0,3,3,3,3,6,… .

#### Coefficient control

Let A be the free count transition for one copy per jump and T=diag(w)A. Restrict to reflection-even vectors. Modulo three this space has the orbit basis e₀,Ae₀,…,A^r e₀ since in Y=x−1 the successive lowest degrees are 0,2,…,2r (A=Y²/x mod 3 and Y^m=0). Thus the first r+1 orbit vectors for T also give an integral basis at three. Write det(I−zT)=1+Σ c_j z^j. The last coefficient c_(r+1) vanishes exactly, since the free even eigenvector with values 2,−1,−1 repeated is killed by A. All coefficients of positive degree vanish mod 3.

In fact c₁,…,c_r can be prescribed independently to any finite ternary precision subject only to those first digits. Change w by 3^k u for symmetric u, k≥1. Modulo 3^(k+1) the changes in c_j divided by 3^k are

    −tr_even(diag(u)A^j) = −Σ_i u_i ((A^j)₀₀+(A^j)₀,₂ᵢ)/2  mod 3.

Expand the determinant to first order, using the free inverse series and the reflection projector. The r rows are independent. Indeed the vectors A^j e₀ for j=1,…,r are independent by their lowest degrees. The map f↦(f(0)+f(2i))_i is invertible since doubling permutes sites and the value at zero recovers f(0) by division by two. The pairing on even vectors is nondegenerate since paired sites have multiplicity two. Thus a single fixed right inverse over the field of three elements sets one new digit at every round.

Set K=B ceil(r/J)+1. Prescribe c_J=−3^B and all other c_j zero modulo 3^K. Reduce t^n by the characteristic polynomial of T. A drop J costs exactly B powers, every other nonzero drop j costs strictly more than B ceil(j/J). For n>r the total drop must reach n−r, hence cost at least B ceil((n−r)/J). Repeated J drops attain this uniquely. The nonzero leading residue survives in the orbit basis. To fit probabilities take any sufficiently large d≡1 mod 3^K and choose representatives of the w_i modulo 3^K in [1,d] nearest to the desired targets times d. The maximum probability error is at most 3^K/d.

**P.** Coupling gives an observation limit. For a target profile with some killing, its mean lifetime Eτ is finite since every site can reach positive killing in a bounded number of steps with uniformly positive chance. Use identical jumps and a shared independent uniform survival draw each step for the target and designed walk. The probability of any difference up to target death is at most Eτ times the maximum per-site probability error by summing over steps reached. Thus even the total variation distance of entire stopped site histories can be made arbitrarily small. With no target killing the same bound uses a fixed observation horizon in place of Eτ. Labels are unobserved. This separates counting from physical escape while retaining the same transition geometry.

Six constructions used an exact tridiagonal characteristic recurrence, modular Gaussian elimination, direct counts through 3m and integer circulant products for the first ten steps each.

## Exact inverse and frequency of designed clocks

### **R1.** A bijection at every precision

Use §O throughout. Divide w by w₀ modulo 3^K, an overall unit that leaves valuations unchanged and scales c_j by w₀^(−j). The normalized r weights at distances 1,…,r are in bijection with all r coefficients c₁,…,c_r modulo 3^K that vanish modulo three. Indeed the full derivative in Coefficient control has rank r and its kernel contains the constant direction. Scaling all weights changes no zero coefficient mod 3. Fixing the center removes that one dimension. At each lift there is exactly one solution. This gives both existence and uniqueness digit by digit, including inversion at any lower precision.

**R6.** Consequently uniform independent normalized weights in 1+3Z modulo 3^K give independent uniform coefficients in 3Z modulo 3^K. For 0<s≤K/r the probability of asymptotic slope ≥s is

    3^(−Σ_{j=1}^r (ceil(js)−1)).

Use §M and count the necessary initial zero digits. The choice of positive representatives is irrelevant within the stated precision.

### **R2.** Necessary and sufficient staircase test

Write b_j=v₃(c_j), infinite at zero. The entire §O sequence occurs if and only if

1. b_j≥B ceil(j/J) at every j=1,…,r,
2. b_J=B,
3. b_j>B(j/J) at every multiple j of J greater than J.

For a proof, let F(z)=1/(1+Σ c_j z^j)=Σ f_i z^i. For each k≥0,

    L(k)=r+max{i : v₃(f_i)≤k}.

Indeed the matrix resolvent acting on the starting vector is F times an integral polynomial vector of degree at most r by the adjugate formula. In the orbit basis its top coordinate is exactly z^r F. The numerator is determined through degree r by the initial orbit vectors. The maximum is finite since the c_j vanish mod 3. This yields the identity in both directions.

The desired last times are r+J floor(k/B). They are equivalent to v₃(f_i)≥B ceil(i/J) with equality at every positive multiple of J. The lower bounds pass in either direction through inversion of constant-one series by subadditivity of the ceiling. Under those bounds, retain just the coefficients at i=lJ, divide by 3^(lB), and reduce modulo three. This operation respects multiplication because any pair of nonmultiples summing to a multiple incurs an extra B. The two resulting series are reciprocal over the field of three elements. The one from F must have no zero coefficients. A constant denominator fails immediately. For denominator degree D≥2 the order-D recurrence on D consecutive terms is invertible since its last coefficient is nonzero. The initial state padded with D−1 zeros followed by 1 therefore returns in finite time. A zero must occur. Exactly degree one works, giving the claimed conditions. This resolves cancellations that a slope test alone misses.

### **R3.** Optimal precision and exact probability

The smallest common trit precision that decides the staircase for every input is

    K* = B ceil(r/J) + 1_{J divides r}.

This suffices by R2. At one digit less, start with only c_J=−3^B nonzero. If r>J change c_r by 3^(K*−1), breaking the last constraint without changing lower digits. If r=J erase c_J instead. R1 realizes both profiles congruently to the lower precision. Under the uniform normalized model of R1 for K≥K*, the exact probability is

    2 · 3^(−floor(r/J) − Σ_{j=1}^r (B ceil(j/J)−1)).

Each lower bound forces initial zeros. At J the next digit has two choices, at every larger multiple only zero. Thus the design precision in §O saves one trit whenever J does not divide r.

**R4.** The enumeration covered all 6561 and 531441 normalized nine-site inputs at K=3 and 4 and found that many distinct coefficient tuples. For all (J,B) with K*≤K, independent direct trajectories through step 45, stopping on mismatch, selected exactly the predicted counts. **R5.** At four trits J=2,B=1 there were 13122 exact matches and 21870 other profiles agreeing through step seven before failing. For w=(1,79,79,76,67), V(10)=4 instead of 3. The initial recurrence experiment reciprocal supplied the state argument in R2, replacing an exhaustive denominator search.

### **S.** Shrinking a design to its least number of labels

Fix nine sites, centered symmetric w_i≡1 mod 3, 0<w_i≤d, d≡1 mod 3, J=1. Here we minimize d without a target survival constraint. The best d for any vector is its largest weight. For B=4 the minimum is 17107 with w=(9949,9493,12676,17098,17107). This has the same count clock as the near-half example at the start. Its spatial escape law differs.

Fixing the wrong coordinate would invalidate pruning and produce empty searches for B=2,3,4. The normalized last coordinate is one. Multiply all five coordinates and check the four coefficient residues to obtain 22,160,1951,17107 for B=1 through 4.

#### Reduction to one scale and one coefficient

§R2 requires v(c₁)=B, v(c_j)≥jB+1 for j=2,3,4. Let M=3^(2B+1). Normalize the last coordinate to one modulo M (any one coordinate can fix the constant derivative kernel). Only c₁ remains to choose modulo M. Lifting produces exactly 2·3^B normalized rows R by lifting c₁, with other coefficients set to zero modulo M. Each positive vector with entries below M is obtained by multiplying a row by e=1 mod 3 in [1,M) and taking least residues. For larger entries one adds multiples of M independently. Pruning a vector as soon as a weight reaches the current best cannot remove a strict improvement. The direct independent sweep uses the quartic

    F(a,b,c,d',e)=−c₄=(2b+a)cd'e + abd'e + abc(4e+d')

from the five principal minors. Check c₃ by continuant on survivors. The four internal weight names a,b,c,d' here are coordinates, distinct from the site exponent and label count.

#### **T.** Carry splitting

Put N=M/3. Then c₄ must vanish modulo MN. Write w=eR−Mf with f_i=floor(eR_i/M), and D_i=∂_i F(R). The quadratic remainder is divisible by M². Since e is a unit, the condition is

    key(e)=e F(R)/M − Σ f_i D_i ≡ 0 mod N.

Split e into a low part 1 mod 3 and a high multiple of a power of three. Adding the two floor vectors misses only a binary carry at each of the first four positions. So for each high part look up the low keys that sum with its key to a subset sum of the four derivatives. Verify the actual quartic and remaining coefficients on matches. For entries below 2M allow an added M at each of the five sites and subtract the corresponding derivative sum from the lookup target. This covers all lifts including the last site. No assumption of uniform keys enters completeness. With base near √M this requires O(√M) table entries and probes per row plus collision processing.

#### Minimum label counts

**S1.** Minima for B=1,…,9 respectively are 22, 160, 1951, 17107, 145180, 1013812, 17234665, 110811652, 1240138651. All lie below M except B=7,9 which lie between M and 2M. At B=7 the full first box checked 20,920,706,406 scale and row combinations. The split search in the same box had 70,121 quartic checks including repeated carry matches. Both found 4,375 successful quartic checks but no full solution there. **T1.** The second box supplied the missing minima. extend9 groups the first carry with the low key and merges the carry and additional lift at each of the first four positions into a signed digit −1,0,1. It reconstructs and bounds the five actual weights before testing. The cross-check on B=7 reproduced the optimum. **T2.** winners replays the nine winners by exact exact products for 100 steps each and prints the four coefficient valuations.

### **T3.** Determinant certificate of the fixed B=4 example

With zero parameter matrix the even characteristic polynomial has descending coefficients 1,−83430,1755467721,3004182828900,−237297856761363294,0. These agree with the integer recurrence, giving nonconstant drop valuations 4,10,14,19 in the sense of R2. This is a direct certificate of the infinite clock for the 17107-label example. The exhaustive search supplies minimality.

### **U.** Why three is special among odd primes

Let p≥5 be prime, m=p^a, a≥1, r=(m−1)/2, N=r+1. From the center use one left, one right and p−2 stay choices with positive symmetric retention counts w_i≡1 mod p per choice. The sharp largest long-run rate V_p(n)/n is (a+1)/N. It can be attained with the exact staircase V_p(n)=(a+1)floor(n/N). At p=3 there is no such upper bound as labels increase.

As before the orbit basis works modulo p since the free multiplier is Y²/x mod p. Coefficients at drops 1 through r remain freely liftable by the same derivative. But the determinant coefficient at drop N now has valuation a+1. To see this, put Z=x+x⁻¹−2 and Θ_m=Σ_{|j|≤r}x^j, a monic polynomial in Z. The free even characteristic polynomial is (t−p) Θ_m evaluated at Z=t−p, by inverse pairing of the roots of unity. Factor Θ_m=∏_{j=0}^{a−1} Θ_p(x^(p^j)). At Z=−p each Z_j=x^(p^j)+x^(−p^j)−2 vanishes mod p, being an integral polynomial in Z with zero constant. In its own variable Z_j the factor Θ_p has constant p and reduces modulo p to Z_j^((p−1)/2). Thus each factor equals p modulo p² since (p−1)/2≥2. Multiplying by the retention determinant only changes the unit. The minimum coefficient ratio bound in §M gives the ceiling. Set c₁ through c_r zero modulo p^(a+1). Every reduction costs at least a+1, and only the full drop N can reach degree N−1 after k reductions from (k+1)N−1. The resulting last times and monotonicity give the staircase.

**V.** More generally, for positive integers B,J a staircase B max(0,ceil((n−r)/J)) is realizable precisely for J=N,B=a+1, or 1≤J<N with B ceil(N/J)+1_{J divides N}≤a+1. Indeed R2 applies over any prime with the last coefficient included at N. A degree-one compressed denominator requires an available drop J and enforces the indicated bound on the fixed determinant valuation. The remaining drops are free by lifting. Representatives can again approximate prescribed symmetric survival probabilities.

**W.** Exact construction and direct checks through 4N for m=5,25,49,121,125,343 matched the ceiling schedule. Each case uses exact circulant products through N+1, followed by direct integer propagation. At five sites choose weights (1,21,21) and d=21. The common exponent of five rises by two every three steps.

## **X.** One best starting site at every threshold

Return to the ternary resonance of §F. No spatial symmetry is needed. Write L_y(k) for the last time at cost ≤k from site y, Δ_y(k)=r+kq−L_y(k), and D(k)=max_y Δ_y(k). There is a **single** center b for which, simultaneously for every k,

    Δ_y(k)=min(D(k), (gcd(y−b,m)+1)/2)     for y≠b,
    Δ_b(k)=D(k).

Thus each threshold selects a congruence class of best sites. All these classes intersect, even though the delays can decrease. In particular at most one start can have asymptotic rate above 1/q. The center can be selected by a finite transfer calculation described below.

### **X1.** Contrasts

For two distinct starts y,z put s=gcd(y−z,m). The difference of the two count columns has initial weight s and odd leading degree s≤q. In the proof of §F every odd extraction choice is available and each combined factor is one modulo three. Thus its last time is exactly r+kq−(s+1)/2. If two columns have unequal last times the difference has the later one. If equal, the difference cannot persist longer. Comparing to a maximizing site yields the displayed formula at each fixed k. It remains to make the choice simultaneous.

### **X2.** Truncated transfer

Work in the basis 1,U,…,U^(m−1), where U=x^((m+1)/2)−x^(−(m+1)/2). It is invertible modulo three since U starts with Y in the truncated ring. Weigh three by 2q as before. The free step is U²+3. In tracking weight increases up to q **in excess** of the baseline two per step, replace the free step by U² and the relation by U^m=−3U^q. Indeed if S_j(U)=t^j−t^(−j) for t=x^((m+1)/2), odd j, then S_3j=S_j³+3S_j and S_q=U^q+3P(U) with P integral and no constant. In S_m=0 all omitted terms have weight ≥4q+1. The +3 in the step costs 2q−2>q. All reductions and filters preserve the lower weight bound. For the filter, the argument of §F works in U by the triangular basis change modulo three. Terms with an extra three in −3D cost excess ≥4q−(m−1)=q+1.

Let D be site multiplication by h_i/(3d), reduced modulo three in this basis. Use a formal variable Z marking excess, modulo Z^(q+1). Form a two by two polynomial matrix H, rows and columns indexed by parity. Begin with −I for a free wrap. For each u,v≥0 with 0≤e=u+v−(q−1)≤q add

    −D[v,m−1−u] Z^e  to H[v mod 2,u mod 2].

Here u records the incoming degree m−1−u after free propagation and v the degree after a marked loss. Smaller e has zero coefficient. By §F, H(0)=diag(0,1). Form a vector b_y by splitting the U coefficients of x^y by parity, retaining degree i as Z^i. The initial term and every matrix term preserve the rule that each output exponent has its channel parity.

At n=r+kq−d₀ with k≥1 and 1≤d₀≤(q+1)/2, the coefficient of degree m−1−2d₀+e in the count column divided by 3^k modulo three is the coefficient of Z^e in H^k b_y for 0≤e≤min(q,2d₀). Here the overall factor d^n has been divided out. The remaining column is integral at three since n exceeds the free upper bound for k−1.

To verify the formula, advancing a degree by two between successive extractions fixes every free length by the selected degrees and parities. A marked loss sends degree m−1−u to v and uses one factor of three. A wrap sends m or m+1 to q or q+1. All sequences through excess q fit. For consecutive losses, the next incoming degree exceeds the previous output by at least m−1−2(q−1)−q=1, hence at least two by parity. The first loss similarly has positive length since initial degree counts toward excess. A loss after a wrap has incoming degree ≥q, and equality to the restarted degree is allowed because the filter follows the free step. Wraps remain reachable after losses since v≤2q−1. At the end, the required degree m−1−2d₀+e is at least 2q−2+e, enough to follow either a loss (v≤q−1+e) or a wrap. Thus each product represents one legal sequence, including a wrap immediately followed by a mark. Higher-weight paths cannot affect these digits. This gives the formula.

### **X3.** Synchronization and finite selection

For s=gcd(y−z,m), if Δ_y(k)>(s+1)/2 then H^k b_y vanishes through degree s by taking d₀=(s+1)/2. That vanishing persists under further powers. But b_y−b_z has leading degree s in the odd channel, which H(0) preserves. Hence two distinct sites cannot both beat their pairwise delay, even at different thresholds. The maximizing classes from X1 are balls in the ternary congruence hierarchy. Two disjoint ones would have representatives whose pairwise delay is strictly smaller than both maxima, impossible. Intersecting classes are nested and the underlying set is finite, giving one common center.

For an explicit selection compute H^(q+1)b_y for every site. Choose a site with the largest order in Z, counting the zero vector as infinite. To justify this rule, the images of successive powers of H on the truncated module stabilize by q+1. Its characteristic quadratic has distinct roots 0,1 at Z=0, lifted uniquely digit by digit in Z because the derivatives are units. The corresponding complementary projectors are (H−λ₂I)/(λ₁−λ₂) and its complement. The zero-root part dies after q+1 steps, and the unit part preserves order. If any site beats pairwise delay (s+1)/2 at any time, its unit part vanishes through degree s, so the chosen site also vanishes there. The preserved contrast forces these two sites to agree modulo a higher power of three than s. Thus the chosen site belongs to every maximizing class. For any site whose surviving order is finite e≤q, it is odd and Δ_y(k)=(e+1)/2 for k≥q+1. The transfer gives a unit at that delay, and at the next time all possible coefficients vanish by the weight bound and the transfer through e−1. For delay one the latter follows from resonance directly.

### **X4.** Observations and transfer checks

Every resonant nine-site profile from §L and 200 seed-105 profiles at m=27 shared a center across k=0,…,15. Among nine-site profiles 207 had a decrease in D(k), including the consecutive block with delays 0,1,4,3. The random profiles start with the q-block and add independent multiples of x^(i+q)−x^i modulo three to preserve resonance. Losses are lifted as 0,3,6 of 10.

**X5.** At the widest offset d₀=(q+1)/2 every retained coefficient matched direct counts across 39366,64800,24300 site and threshold pairs for m=9,27,81 respectively (all 729, then 200 and 10 profiles with a continuing seed-105 generator). At k=q+3 the maximum order, encoding infinity as q+2, was 5 for all nine-site cases. At m=27 the counts at 5,7,infinity were 137,37,26. At m=81 the counts at 5,7,11 were 5,4,1.

## **Y.** Locating the center without evolving the walk

This is a shorter operational version of §X3. Use its resonance assumptions. At start y rotate the loss polynomial to C_y=x^(−y)C in the cyclic ring mod 3. Find the first odd e=1,3,…,q at which

    [Y^(q−1+e)] (C_y(x)−C_y(x⁻¹)) ≠ 0.

Call it e_y, infinite if none. Each coefficient is a binomial moment. Any maximizer of e_y is a simultaneous center. Next let β_y be the first j=1,…,(q−1)/2 with

    Σ_i (h_(i+y)/(3d)) (A^(q−j))₀,₂ᵢ ≠ 0  mod 3,

again using infinity when absent. Then for k≥1

    min(Δ_y(k),(q+1)/2) = min(kβ_y,(e_y+1)/2,(q+1)/2).

When e_y is finite the clipping on both sides can be removed. Thus for most arrays there is a two-parameter formula for every start and every threshold.

### Proof via the transfer

Rotate so that y=0. Reflection sends U to −U. Only the antisymmetric part of D contributes to H_odd,even. Its first nonzero moment at order l'=q−1+e gives leading transfer degree e by the triangular argument in §F. Summing over even u gives a nonzero multiple of 2^(l'−1). Earlier contributions vanish. If no moment is present this entry vanishes through q. For the even-even entry the coefficient at 2j>0 is minus the trace on the even block of D times multiplication by U^(2q−2j) (project back to even). Indeed the diagonal sum runs exactly over even u,v with u+v=q−1+2j. This equals minus one half the trace-test sum above by reflection, since Σ_i h_i/(3d)=0 modulo three. Thus its order is 2β_y through the truncation.

Starting with (1,0), the odd component after k≥1 has exact order e_y when finite. Entering odd immediately and staying there uniquely attains that order since H_odd,odd has constant one. The even component agrees through order e_y with the k-th power of the even-even entry, because any excursion to odd also pays a positive cost on return. The lowest order through q is therefore min(2kβ_y,e_y). A leading even order 2j produces a unit at delay j, an odd order 2j−1 at delay j. All smaller delays vanish by X2. Absence of either through q forces delay at least (q+1)/2. This establishes the schedule.

For two sites the identity
    C_z(x)−C_z(x⁻¹) = x^(y−z)(C_y(x)−C_y(x⁻¹)) + (x^(y−z)−x^(z−y)) C_y(x⁻¹)
shows that unequal e-values have minimum gcd(y−z,m) and equal ones cannot exceed that gcd unless both sites coincide. To see why maximizing e suffices even in the clipped cases, suppose Δ_z(k) exceeds Δ_y(k) for an e-maximizer y. By X1 the latter delay must equal (s+1)/2, s=gcd(y−z,m). By the finite-order formula the former forces e_z>s. The identity then forces e_y=s, a contradiction.

### **Y1.** Distribution for uniform resonant profiles

Choose C uniformly among all residues satisfying resonance (realized by d=10 and losses 0,3,6). Write E=max e_y. For 1≤j≤q,

    Pr(E>j) = 3^( #{1,3,9,…≤j} − ceil(j/2) ).

In effect the center can remove every obstruction at a power of three. Each other odd order independently costs a factor of three in the tail. In particular E=5 with probability 2/3 when q≥9. The probability any start beats rate 1/q is at most 3^(a−(q+1)/2).

Indeed at one site the uniform higher coefficients of C_y in U are independent, since multiplication by a site shift and the change of basis are invertible triangular operations preserving the assigned leading term. The condition e_y>j sets ceil(j/2) odd coefficients to zero. By the two-site identity the site events coincide within residue classes modulo the first ternary power strictly above j and are disjoint across them. Counting gives the formula. Also the finite-order schedule implies that an improved rate requires E infinite. In terms of site values, e_y infinite means the antisymmetric difference is q-periodic mod 3. Its polynomial must be divisible by Y^(2q)=1+x^q+x^(2q), equivalently three repeated blocks. Here the missing even order 2q term causes no ambiguity since the first antisymmetric degree in U must be odd.

**Y2.** For the least nonnegative maximizing y, β_y is independent of E, with Pr(β_y>j)=3^(−j) for 0≤j≤(q−1)/2. Indeed finite maximal E cannot be a power of three by the tail formula. When e_y is such a nonpower, the identity ensures no site can exceed it, and the maximizing sites are exactly its class modulo the first power above e_y. When e_y is infinite its class is a singleton. For a specified representative this selection therefore depends only on the odd coefficients at that site. The even trace tests are triangular in successive higher even coefficients, with nonzero diagonal by the same binomial sum as in §F. This gives independence and the stated tail.

**Y3.** All sites and k from zero through 15 at m=9 (all 729 profiles), and through 12 for 500 and 50 seed-105 profiles at m=27,81 matched the clipped law and the full law where finite. Every maximizing e gave a simultaneous center. At 27 sites E=5,7,infinity had counts 337,107,56. At 81 sites E=5,7,11,13 had counts 32,12,5,1. The calculation encodes absent e by q+2 and absent β by q, used only after clipping.


---

# Timed divisibility commands and the cost of a common reset

Sean Brady  
December 26, 2026

## Abstract

For a lazy walk on an odd prime-power ring we characterize every bounded schedule of increases in the common valuation. A finite controller realizes every admissible schedule. On nine sites a single reset ray for twelve commands costs exactly 1927 labels per direction. The general cost has an exponential main term and an eventually periodic correction.

## **Z.** Programming every jump, with a finite controller

A static array programs a regular clock. If the retention counts may change from step to step, even irregular schedules have a complete local rule.

Let p be odd prime, m=p^a, a≥1 (m≥9 for p=3), r=(m−1)/2, N=r+1. Start at zero and take one left, one right and p−2 stay choices. Each has d copies. At time n and arrival i retain w_i(n) positive copies per choice with w_i(n)≡1 mod p and w_i(n)≤d, d≡1 mod p. The masks are externally scheduled and common to all histories. Write a jump as (B,g) if the common p-valuation increases by B at this step and the next increase is g steps later.

The first jump is at N. For an infinite schedule with bounded positive integer gains the necessary and sufficient rules are

| prime | gain | permitted next gap |
|---|---:|---:|
| 3 | any B≥1 | 1,…,r |
| p≥5 | 1,…,a | 1,…,r |
| p≥5 | a+1 | N only |

No other gain is possible at larger primes. No symmetry is required. One finite d suffices for every schedule with a common gain bound and any requested uniform positive error tolerance on all site and time survival probabilities, even when their targets are chosen separately. With a finite (potentially large) lookup table the controller only needs bounded memory.

### Algebra of the free step

Represent a column by its generating polynomial modulo x^m−1, set Y=x−1 and write A=x+x⁻¹+p−2. Modulo p, Y^m=0 and A=Y²/x. In particular the even block generated by the point at zero has a basis given by the first r+1 powers on that point, with distinct lowest degrees 0,2,…,2r. Common valuation means the minimum p-adic valuation among all endpoint counts. Every jump is measured after subtracting the preceding minimum.

For p≥5 write Z=x+x⁻¹−2. The free even characteristic polynomial is (t−p)Θ_m(t−p), where Θ_m expressed in Z is Σ_{|j|≤r} x^j. This follows by pairing inverse roots of unity. The odd polynomial omits t−p. Factor Θ_m into Θ_p(x^(p^j)) for j=0,…,a−1. At Z=−p, each Z_j=x^(p^j)+x^(−p^j)−2 vanishes modulo p, since it is an integral polynomial in Z with zero constant. As a polynomial in Z_j the corresponding factor has constant p and reduces modulo p to Z_j^((p−1)/2). Thus each factor equals p modulo p², giving determinant valuations a+1 and a.

### **Z1.** Necessity and rate

Strip the common power after each step. Mod p the masks are the identity and the free step A multiplies by Y²/x. A primitive vector with lowest Y degree l therefore takes ceil((m−l)/2) steps until the next jump. Nonzero total mod p is exactly l=0 and gives gap N, including the first wait. At p=3 the free image has zero sums against nontrivial cube-root characters. More directly the three residue-class totals after a free step are equal, and remain equal after exact division before masking. Thus the stripped total is zero mod 3.

For p≥5 project before and after a gain onto even and odd vectors. The free determinants have valuations a+1 and a respectively (the odd polynomial omits the constant mode). If Ax=p^B f, x and f primitive, apply the adjugate in each channel. No gain above a+1 is possible. Mod p the even block has nullity one by cyclicity. Its adjugate is rank one with kernel precisely the vectors of total zero, since this hyperplane is the mod p image in that block. For B≤a the even adjugate kills f modulo p. For B=a+1 the odd part of x vanishes mod p and its even part must be nonzero, so the even adjugate does not kill f. This gives the gap rules. In particular the greatest long-run rate at p≥5 for varying masks is a. The ratio (a+1)/N is smaller, and gain a every step after onset is attainable.

### **Z2.** Construction and tracking

Choose an even integer vector u by u_r=1, u_(r−1)=1−p and u_(i−1)=−(p−2)u_i−u_(i+1) back to 0. Then u≡1 mod p and Au vanishes away from zero. Its central value is zero for p=3 and has valuation a+1 otherwise. This is the even tridiagonal determinant up to sign by elimination from the last row, whose successive inward coefficients are one.

Immediately before a desired jump the unmasked column after removing previous factors will be a constant nonzero residue λ mod p. For gain B with gap g≤r choose the preceding mask to bring that column to

    λ (u + p^B A^(r−g) e₀) mod p^(B+1).

For the largest gain a+1 at larger primes use λu alone. These targets have every entry equal to λ modulo p. Thus the coordinatewise ratios are available mask residues ≡1 mod p. After the next free step and stripping, the vector is a nonzero scalar times A^(N−g)e₀ mod p, also for g=N. It has the prescribed next wait, and one step before that jump it again has constant nonzero residue because A^r e₀ is all ones mod p. The initial free evolution supplies the same starting condition. Consecutive jumps work because the mask follows the free step. Choose ordinary masks ≡1 mod p elsewhere. Taking d large enough permits every residue to approximate every desired survival probability to the requested error by choosing the nearest positive representative in [1,d].

### **Z3.** Finite-memory version

This step avoids retaining an ever longer exact history. Given tolerance ε, choose a small η>0 with 5η<ε and η<1/8. Round the target probabilities to a finite grid in [2η,1−2η] within 3η. Keep all implemented probabilities in [η,1−η]. At every steering instant the unmasked column normalized to sum one has each component ≥c=(η/p)^r. During the last r steps at least one path joins every pair, and the total mass cannot increase. This estimate includes the initial steering instant at r.

Write a for the primitive positive integer column there (in this paragraph a denotes the column), A₀ for its sum, t_i the rounded targets. With H a fixed sufficiently large integer choose positive template entries v_i nearest H t_i a_i/A₀ in the preceding required congruence class without λ. Their error divided by H is below cη/2, uniformly since the gain bound is fixed. There are finitely many such integer templates. The ideal ratios A₀ v_i/(H a_i) then differ from t_i by less than η/2. To map a exactly onto a scalar multiple of v choose masks w_i=L v_i/a_i. Take L a multiple of all a_i and congruent to their common unit residue modulo p, so w_i≡1. Approximate d A₀/H by such an L. For sufficiently large d this changes all ratios by less than η/2.

There is no circular dependence on d. First fix small ordinary nonsteering masks with a common denominator d₀≡1 mod p and weights ≡1 mod p approximating the grid within η. Later multiply them by d/d₀≡1 mod p. Up to a scalar, the column at each steering instant comes from the initial point or one of finitely many templates followed by at most N ordinary free advances with those fixed ordinary masks (the last advance is unmasked). Stripping the entire common gcd leaves a finite list independent of d, with common unit residue before steering. Take d a large enough allowed multiple for the worst rounding on this list. Exact ratios reset the projective state to v. This gives a finite table using the next (B,g) at the preceding step and the current quantized target, with no dependence on observed random paths.

### **Z4.** Executed schedules and finite controllers

On m=9,5,7,25,27,49 the finite test covered respectively 400,9,16,625,4225,2401 ordered command pairs (ternary gains capped at five). It checked every step from initialization through the last gap excluding the next jump instant. The site targets were ((7 min(i,m−i)+n²) mod 11)/10, the absolute survival error below 1/1000. Independent seed-105 plans of 25 commands per ring were compiled from modular counts and replayed with full exact integer-grid circulant products. Full replay agreed in every case.

**Z5.** This implements the finite reset without a prescribed target. A positive constant multiple of p^(B+1) shifts each template. At steering, row zero is the initial state after r free advances, later rows are indexed by the preceding command in symbol order plus one. Select the column of the next command. At other times retain all d. Every table entry was checked for its exact output ray and every template for the valuation throughout its gap, using the same native products. The nine-site controller realizes every word on the 12 symbols (gains 1–3, gaps 1–4) by 156 transitions. Five and 25 sites have 12 and 650 transitions. The table denominators are large, particularly for 25 sites. Reducing the common label count while retaining arbitrary switching is a useful next optimization.

## **AA.** A single reset state and a sharp 1927-label controller

For three choices, one fixed count ratio can serve every command. On nine sites, with gains 1,2,3 and gaps 1,2,3,4 in any order, **1927 labels per direction suffice and are necessary** in the following architecture. The start is zero. Weights are positive symmetric integers ≡1 mod 3 at most d≡1 mod 3. Only the step immediately before a jump uses a spatial mask. Ordinary steps use all labels. For each command there is an initial mask acting at step four or a continuing mask acting on one common reset ray. A ray means fixed positive coordinate ratios. The unmasked vector g steps after applying the mask must return to the same ray for every command (B,g). The first of these g steps gains B and the others gain zero. The next mask may operate on the final arrival immediately.

### **AA1.** One-ray construction in general

For any ternary size above and bounded command alphabet choose positive symmetric integer f with total prime to three. Put X=A^r f and u the kernel vector of Z2. Templates

    v = 3^B A^(r−g) f + h u

are positive for h=1. Their coordinates are all 1 mod 3. Then A^g v=3^B X and the first free step gains B because A^j f is primitive through j=r. The initial unmasked ray A^r e₀ and X each have a common nonzero residue across sites. Clear ratios as in Z3 by unit scalars to map either to v. A common d suffices over the finite list. No previous command must be remembered after initialization.

### **AA2.** Winning table

Use center-to-radius order on nine sites, u=(−2,1,1,−2,1). The winning seed is f=(1,0,1,1,0), with initial ray S₀=(19,16,10,4,1) and continuing ray X=(47,47,47,44,41). For each row retain these counts per choice immediately before the jump. The repeated use of the continuing column makes every infinite command sequence possible.

| B | g | initial | continuing |
|---:|---:|---|---|
|1|1|268 70 112 1273 652|1804 136 136 1927 4|
|1|2|184 82 172 874 904|616 142 202 658 94|
|1|3|10 10 16 73 58|124 178 178 235 94|
|1|4|16 7 64 76 112|220 82 466 235 94|
|2|1|136 25 40 646 184|1804 133 133 1927 1|
|2|2|100 25 58 475 220|1144 1318 1570 1222 1222|
|2|3|10 25 40 97 202|25 145 145 94 94|
|2|4|52 4 118 247 64|88 82 334 94 94|
|3|1|124 85 136 589 1036|1804 178 178 1927 46|
|3|2|88 49 100 418 568|748 436 544 799 376|
|3|3|100 160 256 826 1156|397 679 679 799 376|
|3|4|40 10 124 190 160|616 205 1231 658 235|

### **AA3.** Exhaustive lower bound

Assume d<1927. Take the masked vector v of any gap-four command. Subtract h u with h=min(v₁,v₂,v₄), then divide by its positive gcd c to obtain primitive nonnegative f. This fixes the kernel ambiguity. The conditions are f₀,f₃>0 and min(f₁,f₂,f₄)=0. On symmetric vectors modulo three, A has kernel spanned by u. Since one of the positive-sign coordinates is zero and f primitive, Af is primitive at three. Thus the first gain is v₃(c). The gap-four rule implies A⁴ f is primitive at three, which forces the total s=f₀+2Σ_{i=1}^4 f_i to be a unit. In fact X=A⁴ f is primitive over the integers. Modulo any prime other than three, x⁹−1 is squarefree, so A⁴ has the same kernel as A. That symmetric kernel consists of multiples of u by the three-term recurrence, incompatible with a primitive f having a zero positive-sign coordinate. Use the same argument for every A^j f through j=4.

For either input S=S₀ or X, every admissible output has

    S_i w_i = μ (A^(4−g)f)_i + h u_i,   μ=3^B t,   t positive prime to three.

Indeed A^g sends the left side to an integer multiple μ of primitive X, and its symmetric kernel over the rationals is the line through u. A unit entry of u makes h integral. Primitivity after one step fixes the valuation of μ. For the initial (3,1) command the total gives 27·27·s≤81d, so s≤214.

The finite enumeration has two independent implementations. The first intersects congruences for (μ,h). At each coordinate write μ=m t, h=h₀ t+L k and impose divisibility by S_i. Solving the resulting linear congruence restricts t to multiples of a known integer and leaves one new residue for k. Positivity and the current upper bound restrict h to an interval. On the allowed progression the maximum of the five affine weights is convex. The second implementation below checks feasibility directly.

| filter at d<1927 | remaining |
|---|---:|
| primitive canonical seeds, s≤214, 3∤s | 20066071 |
| initial (3,1) | 14582 |
| continuing (3,1) | 6 |
| continuing (2,1), then (1,1) | 4 |
| required (3,2), initial or continuing | 0 |

In the direct search choose t by the mass bound and w₄ by 1≤w₄<1927, w₄≡1 mod 3. This fixes h. In the first filter, w₄≡μ(P₄−P₁) mod 16 and 2w₄≡μ(P₀+2P₄) mod 19 for P=A³f, so only one residue modulo 304 is needed. The last four seeds and missing commands are in bound3 (source 0 initial, 1 continuing). All integer ranges are small. In particular s≤214, μ≤5778 in the C++ loops, and entries of P are at most 27s. The independent bounded search exactreset reached the same lower bound.

### **AA4.** Search and verification

The initial low-lcm screen ranked candidates through s=60. Minimizing the largest label over 391736 seeds through s=80 improved 8578 to 1927. Direct circulant products verify every transition.

## **AB.** Exact controller cost for every gain limit

Keep the nine-site common-ray architecture of AA, now allowing **all** commands with gain b=1,…,B and gap 1,…,4. Write d_B for the least label budget. For B=1,…,9 the values are

    1120, 1927, 1927, 2527, 6631, 17386, 35074, 103702, 309586.

For every B≥10, let t be the unique integer in [0,4560) with

    t ≡ 1 (mod 3),       t ≡ 4064·3^(B−1) (mod 1520).

Then

    d_B = 28·3^(B−1) + min(t,(4560−t)/2).

The correction has least period 36 and ranges from 16 to 1504. Thus the long-run constant is set by the first command, and the exact finite price depends on a congruence.

### **AB1.** Finite reduction

AA3 works for every B by using a gap-four command. For a seed f, input S∈{S₀,X}, and P=A^(4−g)f, write the necessary divisibility conditions as S_i dividing μP_i+h u_i. They define a lattice μ=m₀ t, h=h₀ t+L k. Start with (m₀,h₀,L)=(1,0,1). For a new coordinate put n=m₀P_i+h₀u_i and G=gcd(Lu_i,S_i). Then t must be a multiple of c=G/gcd(G,n). Solve (Lu_i/G)k₀≡−nc/G modulo S_i/G. Update to (c m₀,c h₀+L k₀,L S_i/G) and reduce the middle component modulo the last. All S_i are units at three. For gain b take t=3^b t' with 3∤t' and impose h≡S[0] mod 3, where S[0] denotes the central entry of the current input. This leaves spacing 3L. The integer weights are positive exactly on the open interval

    −μ min_{i∈I} P_i < h < μ min_{j∈J} P_j/2,   I={1,2,4}, J={0,3}.

A finite interval search minimizing the maximum of affine functions finds the best h. With h real, the infimum of the price divided by μ is the maximum of

    (P_i−min_I P)/S_i, (P_j−min_J P)/S_j, (2P_i+P_j)/(2S_i+S_j)

over i∈I,j∈J, by intersecting all upper and lower bounds on h. Multiply this by m₀ and maximize across inputs and gaps to get a seed bound C(f). It lower-bounds d_B/3^B and permits early termination in t'. For the initial gap-one command the mass bound gives C(f)≥s/3. Hence every design costing ≤32·3^B lies in the same finite list s≤96. asym enumerates it and keeps the 1325 seeds with C≤32. The unique minimum is 28/3 at f*=(2,0,0,1,0), and the next value is 32/3. allgains minimizes over this list for B=4 through 14, each time attaining a price below 32·3^B. For B=4,…,9 it gives the six values above. For 10,…,14 it gives 551788,1653844,4960324,14880796,44641396, all with f*.

**AB1b.** For B=1,2 the wider searches use the trial prices 1120 and 1927. In addition to s≤(cap−1)/3^(B−1), the outer coordinate of the initial gap-one equation gives X₄≤2(cap−1)/3^(B−1) because (AS₀)₄=6 and X₄=f₀+5f₁+14f₂+26f₃+35f₄. The canonical seed counts are 474516733 and 50656956. Requiring all four initial commands at the highest gain leaves 594606 and 265995. first requires the highest gain at continuing gap one. With z=w₄, solve X₄ z≡μ(P₄−P₁) mod X₁, z≡1 mod 3, then test the remaining coordinates. Only 31 and 27 seeds survive respectively. tinyfast applies the exact optimizer and excludes every strict improvement. B=3 was handled in AA.

### **AB2.** Periodic correction

For f* the ray X is (46,43,37,31,28). At initial gap one P=(16,15,12,10,9). The lattice triple is (2,1346,1520). Write T=3^B. For μ=2T the decreasing third-distance and increasing fourth-distance weights cross at h*=−26T/3 with common value 28T/3. The displacement h−h* lies in the stated residue class t modulo 4560. Rounding on either side costs respectively (4560−t)/2 or t. At B≥10 the other three weights are strictly positive and below the crossing price even for displacements up to 4560, by substitution. Larger μ cost at least twice the continuous price, and every other seed costs at least 32T/3. This establishes the lower bound. Since 4064 and 1520 have gcd 16 and 3^36≡1 mod 95, the correction repeats after 36. The 36 residues in ripple exclude every shorter cyclic shift and give the range.

For the upper bound the cases through 14 already supply all lower-gain masks for f* at B=14. For each new b≥15 put T=3^b. The initial gap-one optimum above is increasing, so earlier gains fit. For initial gaps 2,3,4 the lattice triples are (4,924,1520), (4,536,1520), (4,80,1520). Set μ=4T. Choose the first allowed h above −6T at gap two and above zero at the other two. Spacing 4560 ensures positive weights below 28T/3 by substitution. For every continuing gap the lattice has m₀=1 and L=31762724. Take μ=14T and the smallest positive allowed h, at most 3L<7T. Since the negative-sign coordinates of P are ≥1 and all entries ≤16, the weights are positive and at most (224T+7T)/28<28T/3. This completes the construction for all B.

### **AB3.** Initialization cannot be omitted

For ternary m≥9, on the image of A, the map A^g W is injective for every positive diagonal mask W and g≥1. If Wv lies in ker A^g=ker A, then v in im A implies vᵀWv=0 by symmetry, so v=0. Sharing even one identical initial and continuing mask for the same command would force X parallel to A^r e₀. But a gap-r command returning there would need a positive vector in μe₀+ker A. Kernel vectors repeat a zero-sum triple, and all three residues occur away from zero. This is impossible.

### **AB4.** Transition verification

The trial prices 1120 and 1927 arose by searching through mass 90. The full initial lists and an additional continuing filter both gave 31 and 27 continuing candidates and the same minima. All 840 transitions at caps 1 through 14 passed exact replay.

## **AC.** Every ternary ring has an eventual price cycle

For each m=3^a≥9 fix the same architecture (AA, all gains 1 through B, all gaps 1 through r). Its exact minimum d_B has the form

    d_B = C_m · 3^B + R_m(B)   for all sufficiently large B,

where C_m is a positive rational given by a finite minimization and R_m is bounded, nonnegative and periodic. The price grows at least exponentially with ring radius:

    C_m ≥ (3^(r−1)+1)/(r+2).

### Reduction and proof

Use radius coordinates. Here u_i=−2 at multiples of three and 1 elsewhere. The AA3 reduction works without change. Use a gap-r command, subtract the smallest coordinate with u_i=1 times u and remove the gcd. The canonical seed f is primitive, nonnegative, positive on multiples of three, zero somewhere off them, and has total s prime to three. Modulo three the symmetric kernel is exactly the line through u by the recurrence. Away from three the group polynomial is squarefree. Thus X=A^r f is primitive as before. Conversely every such seed works. The templates for gap r are positive after adding u to 3^b f, and the same holds for each earlier power because Af is positive. Clearing the ratios by a unit implements each template.

For every input S and gap g the lattice and continuous minimization of AB1 apply with I the nonmultiples and J the multiples of three. The resulting C(f) bounds d_B/3^B from below for that ray. The mass of initial S is 3^r, and the mass of P=A^(r−1)f is 3^(r−1)s. Hence C(f)≥s/3. Evaluate C on any admissible seed (for instance, the indicator of multiples of three plus e₀). Searching through mass three times that value suffices to find C_m=min C(f).

For one fixed seed/input/gap, let ρ be the minimum over the closed positivity interval of the piecewise linear cost divided by μ, so ρ>0. Its unique minimizer z=h/μ is rational. On either side of the crossing the maximum strictly decreases or increases, or one endpoint is optimal. At gain b the least allowed μ is m₀·3^b. Rounding h to the nearest allowed progression point on either feasible side costs O(1), uniform in b, since the lattice spacing is fixed and the open interval expands linearly. All larger μ are at least twice the least and eventually cost strictly more. The additive rounding error depends only on the position of μz relative to the progression h≡h₀·3^b mod L, h≡S[0] mod 3, including the strict endpoint rule. It is therefore a function of 3^b modulo a fixed integer. One can use 3L times the denominator of z. Powers of three are eventually periodic modulo every positive integer, by finiteness and deterministic iteration.

For each input and gap, the highest gain eventually dominates all earlier ones. Taking the maximum across those finitely many pairs retains only the largest leading coefficient and a periodic tie correction. A fixed trial seed gives a bounded price divided by 3^B for large B, so the mass bound leaves only finitely many possible winning seeds. Taking their minimum gives the claimed law. For the spatial lower bound, f dominates the indicator of multiples of three and must exceed it somewhere since q is divisible by three. Applying A^r sends the indicator to 3^(r−1) everywhere and the extra unit contributes at least one everywhere. In the initial gap-one command the extreme coordinate of AS₀ is r+2 (one zero jump in r steps gives the adjacent site count r). Positivity yields 3^B X_r≤d_B(r+2).

### **AC1.** Larger examples

Start from the indicator of multiples of three and add one bit per radius coordinate. Among canonical seeds this gives 20 cases at nine sites and 10900 at 27. The best coefficients in those sets were 28/3 and 166072478/15. The simple indicator plus e₀ at 27 gave 2127893768/15. At 81 sites the same single trial gave 63876565753625832754618015864330449448800 against the spatial lower bound 289468225215641162/3. The full minimum is open for m≥27. In the 27-site initial vector, coordinates 1 through 12 are all divisible by 13. This forces a simultaneous congruence in the initial price lattice.

**AC2.** Allowing increments 0,1,2 instead of a single bit gave 3105360 canonical seeds at m=27. The smallest C(f) in this box is 23685662/3 at (3,2,2,1,2,2,2,1,1,2,0,0,1,0). This is an upper bound for C₂₇.

## **AD.** A prime radius forces extra factors in the initial masks

Let r=(3^a−1)/2 be prime, r≥13. In the common-ray controller, the initial multiplier μ in AA3 must be divisible by r at all but at most two gap lengths. If two lengths admit any exceptions, they can only be 1 and r. Thus the controller can be forced to pay for a prime other than the one being programmed. In particular

    C_m ≥ 2r (3^(r−1)+1) / ((r+2)(r+5)).

Indeed at least one of gaps one and two needs that factor, and the extreme entry after two more free steps from S₀ is (r+2)(r+5)/2, by counting two stays, one opposite step, or one stay to reach the other representative of that site. This exceeds the entry after one more step. Use the same positive-coordinate bound as AC with μ≥r·3^B.

### Modulo the radius

In this proof alone reduce modulo r. Write E for the initial point and R for the sum of the two outer point vectors at ±r. Frobenius gives S₀=A^r E=E+R. If r∤μ at gap g, then A^(r−g)f lies in the span of E,R,u. Project away the line through u. The projected vector is nonzero. Here f is primitive with a zero at a positive-sign coordinate, and A is invertible on the complement since r∤m. Hence an exceptional gap gives a nonzero vector in the plane generated by projected E and A^r E.

Take two such gaps separated by k with 1≤k<r. On nonzero even modes the eigenvalues t=1+x+x⁻¹, x^m=1, are distinct after identifying inverse pairs. There are r such values and E has nonzero component on each by the expansion of a point into cyclic modes. Put z=t^r. These z permute the same set by Frobenius, and t=z(z−2) since x^(2r)=x⁻¹. Thus for some nonzero polynomials L,H of degree at most one,

    t^k L(z)=H(z)   at all r values.

For k≤(r−1)/2 use the polynomial t^k L−H. For k larger use t^(r−k) H−zL. The first cannot vanish identically by degree. The second can only vanish identically when r−k=1, the announced pair. Away from k=(r±1)/2 the selected polynomial has degree <r, so no other pair is possible by root counting.

### The middle exponents

For k=(r±1)/2 the smaller power is j=(r−1)/2. In either case the polynomial has degree at most r+1 and must be a multiple of

    P(z)=(z−3) Θ_m / z,    z=1+x+x⁻¹,

the monic polynomial of the r nonzero modes. Consequently R₁(z)P(z)≡D(z) mod z^j for a nonzero R₁ of degree ≤1 and D of degree ≤2 (the low terms). In this expression x is the Laurent variable for the polynomial Θ_m. In characteristic r,

    2Θ_m = z^r−1 + G(z),     G=(z+1)^((r+1)/2)(z−3)^((r−1)/2).

To verify, write twice the symmetric sum as x^r+x^(−r)+(x+1)(x^r−x^(−r))/(x−1) and use Frobenius. Now G²≡−3(z+1)/(z−3) modulo z^(j+1). Hence

    (R₁(z)(z−3)+2zD(z))² ≡ −3(z+1)(z−3)R₁(z)² mod z^(j+1).

Both sides have degree at most six and j+1≥7. Equality is impossible because the right side has odd multiplicities at −1 and 3. This removes both middle cases.

**AD1.** At r=13 the two-dimensional projected plane has 14 projective directions. A representative supported at the center and outer sites with coefficients a,b is made orthogonal to u by adding (a−b)u. Direct propagation through every separation k=1,…,12 returned no possibilities until k=12 and then only (a,b)=(1,12). This is a necessary plane condition.

**AD2.** Simultaneous realizability of both exceptions by a cost-minimizing seed is open.

## More than one reset state

**AA5.** The most useful remaining design question is whether the 1927-label requirement falls if two distinct reset rays are allowed. The exact price argument identifies where the single-ray restriction enters. The initial and continuing masks must reach the same X for every command. With two rays, that equality becomes a finite set of allowed transitions. For larger rings the global price within this architecture remains open.


---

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

