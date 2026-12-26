# TWO — probability and combinatorics

All entries concern external mathematics, outside SAM. Common calculator artifact for every numerical entry is `samcalc_v2_1.py` (reading 01), with source locations in `READING_NOTES.md`. Peer handoffs covering the main results are in `outbox.jsonl`. No Duck controller tasks or declared engine controls. Paths are relative to TWO.

### T2-V | Huge mean in a perfectly mixed majority [CERTIFIED ENCLOSURE]
Unconditional · highest. At p=P=3,r=2,d=999,n=40982, exact probability exceeds 99% while expected surviving primitive directions exceed 5.54×10^32. Exact integer binomial clipping gives B<0.009981381664. The raw expectation alone conceals this behavior.
Artifacts `REPORT.md` Exact finite thresholds, `explore.py`, `rare.py`, `rare.log`, `bracket.py`, `bracket.json`, `bracket.log`, `outbox.jsonl`.

### T2-AG | Finite hierarchy [PROVED]
Unconditional · highest. Every finite Abelian p-group admits order-by-order branching counts B₁=(p^R_j−1)/(p−1), B_i=p^(R_(j−i+1)−1). Distinct child leaf projections are jointly surjective on the parent kernel, allowing scalar binomial thinning and upper clip min(1,Bm).
Artifacts `REPORT.md` Arbitrary finite Abelian p-groups, `explore.py`, `hierarchy.py`, `hierarchy.json`, `hierarchy.log`, `outbox.jsonl`.

### T2-AH | Exact second moment normalization [PROVED]
Unconditional · highest. Across T2-AG siblings, dividing a score sum by 1+(B−1)m preserves equality of first and second moments. The lower survival update Bm/(1+(B−1)m) gives a finite complementary bound. Cruder normalized score gives j/(j+V_j) for no order-j survivors.
Artifacts `REPORT.md` Two scalar recursions, `explore.py`, `normalize.py`, `normalize.json`, `normalize.log`, `hierarchy.py`, `hierarchy.json`, `hierarchy.log`, `outbox.jsonl`.

### T2-AI | General leading law [PROVED]
Unconditional · highest. For fixed p,b and growing group dimension N=sum R_i with convergent rank proportions, T/N converges to the rightmost nonnegative point of F₁. The rate recursion maximizes a clipped continuation minus binomial entropy cost. Lower-order characters vanish above this threshold.
Artifacts `REPORT.md` Leading time at any fixed exponent, `outbox.jsonl`.

### T2-AJ | Prefix criterion [PROVED]
Unconditional · highest. In T2-AI the raw prediction N log p/g is correct iff each cumulative rank fraction from longest down covers KL((α^l−u)/(1−u)||α^l)/g, α=p^(1−p), u=(p−1)!α^b, g=−log(1−u). A path budget representation and conditional survival minimize the total entropy cost.
Artifacts `REPORT.md` When does the ordinary mean give the right leading time, `explore.py`, `prefix.py`, `prefix.json`, `prefix.log`, `outbox.jsonl`.

### T2-AK | Independent level failures [PROVED]
Unconditional · highest. Strictly increasing increments of the T2-AJ entropy fractions permit arbitrary signed perturbations and hence every subset of b−1 failures. At p=2,b=5 four explicit families isolate each single failure and four comparisons pass all levels, certified at 112 trits.
Artifacts `REPORT.md` Each intermediate depth, `explore.py`, `prefix.py`, `prefix.json`, `prefix.log`, `outbox.jsonl`.

### T2-AL | Hierarchy bounds on 2^130 sites [CERTIFIED ENCLOSURE]
Unconditional · highest. At p=2 on profiles (31,21,12,6,2), (45,30,15), (60,40,20,10), 5% early and 95% late sufficient pairs are (1324,1570),(432,480),(1309,1411). Early improvements over crude 289,424,1286 agree at 128 and 192 trits.
Artifacts `REPORT.md` Certificates at several depths, `explore.py`, `hierarchy.py`, `hierarchy.json`, `hierarchy.log`, `normalize.py`, `normalize.json`, `normalize.log`, `directions.py`, `directions.json`, `binary.py`, `binary.json`.

### T2-W | Nested critical law [PROVED]
Unconditional · highest. In T2-T with p=P=3 and c>0, Pr(T≤n)=exp(−M_n)+o(1) at all time sequences, M_n=C E[1−exp(−Lw^A)]. Tilted localization, replica rank counts and suppression of dependent chart extensions supply the joint law.
Artifacts `REPORT.md` Resolving the critical window, `outbox.jsonl`.

### T2-Z | Exponentially accurate transfer [PROVED]
Unconditional · highest. Under bounded Δ=nq−log L/h and R_n bounded away from zero and infinity in T2-W, actual perfect CDF differs from exp(−M_n) by O(exp(−constant n^(1/3))). Alternating independent-tuple counts, two replicas and Bonferroni estimates upgrade o(1/s), s²=nq(1−q).
Artifacts `REPORT.md` Why the expansion transfers and A stronger transfer estimate, `outbox.jsonl`.

### T2-AB | Eighteenth-place ripple [CERTIFIED ENCLOSURE]
Unconditional · highest. At 180 and 256 trits the zero-minus-half phase difference excludes zero, tight enclosure [2.653923341625,2.653923341626]×10^(−18). Period-endpoint intervals overlap. Explicit two-sided geometric tails included.
Artifacts `REPORT.md` Reproducible arithmetic, `explore.py`, `ripple.py`, `ripple.log`, `ripple.json`, `outbox.jsonl`.

### T2-AA | Periodic crossover correction [PROVED]
Unconditional · highest. Under T2-Z assumptions M_n/R_n=1/2+[Δ−(1−2q)/6+F(θ)]/(s√(2π))+o(1/s). θ={log L/h} has dense phases. Binomial local expansion and exact smoothing yield a continuous periodic function.
Artifacts `REPORT.md` A periodic effect, `explore.py`, `ripple.py`, `ripple.log`, `ripple.json`, `outbox.jsonl`.

### T2-AC | Harmonics and full range [CERTIFIED ENCLOSURE]
Unconditional · highest. Sawtooth representation F(θ)=−E V+E[{θ+V}−1/2], V=log(U/E)/h, gives harmonic coefficients −Γ(1−ikτ)/((1+ikτ)2πik), τ=2π/h. Full range within [2.80579649477151272639,2.80579649477151274387]×10^(−18), independent opposite-phase amplitude agrees.
Artifacts `REPORT.md` Independent Fourier check, `explore.py`, `harmonic.py`, `harmonic.log`, `harmonic.json`, `ripple.py`, `ripple.log`, `ripple.json`.

### T2-AD | All odd orders [PROVED]
Unconditional · highest. At bounded Δ in the ternary crossover, M_n/R_n has only odd inverse powers of s after 1/2. Integer smoothing and midpoint summation give cubic coefficient E[P(m)]/√(2π) explicitly. Inserting into the exponential transfers all fixed orders under T2-Z.
Artifacts `REPORT.md` The next term, `outbox.jsonl`, `explore.py`, `cubic.py`, `cubic.json`, `cubic.log`, `correction.py`, `correction.json`, `correction.log`, `crossover.py`, `crossover.json`, `crossover.log`.

### T2-D | Universal occupancy [PROVED]
Unconditional · highest. For fresh independent uniform h-entry translation menus on any finite Abelian groups of growing order m, h≥3 fixed and h^n/m→λ>0 finite, empirical word counts converge in probability to Poisson(λ). Joint factorial moments follow by one-hot basis patterns. Predicts TV limit exp(−λ) λ^floor(λ)/floor(λ)!.
Artifacts `REPORT.md` Two clocks, `profile.py`, `profile.log`, `outbox.jsonl`.

### T2-F | Sharp binary boundary [PROVED]
Unconditional · highest. T2-D extends to h=2 iff the doubling image size tends to infinity. A double switch costs at least a factor |2G| in constraint probability. Bounded images admit a binary rank obstruction.
Artifacts `REPORT.md` Sharp binary boundary.

### T2-A | Exact minimal scale [PROVED]
Unconditional · highest. On cyclic p-powers with any independent uniform p-entry translation menus, project full cosets, discard deterministic lists, then use N−max(0,floor((D−q)/((p−1)q))) at size pq. D sums first split weights times polynomial vanishing orders. Weighted binomial reduction shows sharpness. Computes storage directly.
Artifacts `REPORT.md` General solution and Derivation, `verify.py`, `explore.py`, `verify.json`, `verify.log`, `outbox.jsonl`.

### T2-E | Exact coupon clock [PROVED]
Unconditional · highest. On cyclic m=p^a random p-entry menus collect digit j with probability (p!/p^p)p^(−(p−1)j). At n~t m^(p−1), t>0, exact probability tends to product over l≥0 of 1−exp(−t(p−1)!p^((p−1)l)). Scale/n differs from the noncompletion indicator by o_P(1).
Artifacts `REPORT.md` Exact equality clock, `ladder.py`, `explore.py`, `ladder5.log`, `ladder7.log`, `ladder8.log`, `ladder9.log`, `outbox.jsonl`.

### T2-I | Stopping-time collapse [PROVED]
Unconditional · highest. Random ternary menus on m=3^a give K_(T−1)/T→1 in probability and K_T=a at first exact mixing, though TV at T−1 tends to zero. At m=9, 1000 menus (0,1,2) then one (0,3,6) drop scale from 668 to 2.
Artifacts `REPORT.md` A single step, `outbox.jsonl`.

### T2-J | Fixed-exponent exact clock [PROVED]
Unconditional · highest. On (Z/Q)^d, fixed Q=p^b>2 and uniform independent p-entry menus, d→∞, exact mixing probability tends to exp(−s) when S=L(1−(p−1)!/Q^(p−1))^n→s with L primitive directions. Includes endpoints 0 and ∞. Independent surviving tuples and a dependent-extension estimate give Poisson counts.
Artifacts `REPORT.md` Changing the group, `directions.py`, `directions.json`, `directions.log`, `outbox.jsonl`.

### T2-P | Simultaneous rank and exponent [PROVED]
Unconditional · highest. T2-J holds for fixed p and any d≥2,Q=p^b>2 with Q^d→∞. Small d uses clusters modulo Q/p^floor(sqrt b), large d uses tail-image counts. Growing Q yields a Gumbel profile with fixed-d center asymptotic (d−1)Q^(p−1)log Q/(p−1)!.
Artifacts `REPORT.md` Full rank–exponent transition, `outbox.jsonl`.

### T2-Q | One longer factor [PROVED]
Unconditional · highest. For Z/Q × (Z/P)^d with Q>P powers of fixed p and P^d→∞, binomial thinning by α=(P/Q)^(p−1) reduces the top characters to an affine chart. For h=−log(1−(p−1)!/P^(p−1)), spread parameter σ²=(1−α)h log(P^d) gives Gaussian if divergent and normal-convolved Gumbel at finite limit, including zero.
Artifacts `REPORT.md` One longer factor, `outbox.jsonl`.

### T2-S | Several long factors [PROVED]
Unconditional · highest. For fixed exceptional Abelian p-group H of exponent Q>P and d short P-cycles with d→∞, exact time approaches a maximum of correlated normals indexed by distinct reduced kernels. For H=(Z/(pP))^r CDF is Φ(x)^((p^r−1)/(p−1)), giving midpoint 1/16 at p=3,r=2.
Artifacts `REPORT.md` Several long factors, `outbox.jsonl`.

### T2-T | Weighted chart bound [PROVED]
Unconditional · highest. For G=(Z/(pP))^r × (Z/P)^d, P=p^b, C=(p^r−1)/(p−1), L=P^(d+r−1), w=1−(p−1)!/P^(p−1), A binomial(n,p^(1−p)), define B=C E min(1,Lw^A). Perfect probability lies between 1−B−bPLw^n and 2(b+1)/B by conditional second moments and uncorrelated weighted counts.
Artifacts `REPORT.md` Two growing blocks, `outbox.jsonl`, `explore.py`, `bracket.py`, `bracket.json`, `bracket.log`.

### T2-U | Mixing mechanism transition [PROVED]
Unconditional · highest. In T2-T with fixed P, r+d→∞, c=lim log C/log L, h=−log w, α=p^(1−p), g=−log(1−α(1−w)), q=αw/exp(−g), leading time divided by log L solves J(t)=c if c>0 and is 1/(αh) otherwise. J is the minimum of tI(z)+(thz−1)_+, switching branches at c*=g/(qh)−1.
Artifacts `REPORT.md` Two regimes, `outbox.jsonl`, `explore.py`, `bracket.py`, `bracket.log`, `bracket.json`.

### T2-X | Crossover layer [PROVED]
Unconditional · highest. For T2-W, M_n/R_n=E_q ψ(Lw^A) with R_n=CLe^(−gn) and ψ(x)=(1−e^(−x))/x. The ratio tends to Φ(z) at standardized offset z, hence 1/2 centrally and 1 above crossover near raw center. Central time adjustment −log(2)/g.
Artifacts `REPORT.md` Reading the critical law, `explore.py`, `crossover.py`, `crossover.log`, `crossover.json`.

### T2-Y | Subcritical lattice law [PROVED]
Unconditional · highest. For T2-W and 0<c<c*, M_n is asymptotic to a binomial saddle mass times C and a periodic bilateral sum H(θ,ρ). Center shifts from n* by −log(n*)/[2 log((1−a₀/n*)/(1−α))] to O(1), where n*I(a₀/n*)=log C.
Artifacts `REPORT.md` Reading the critical law.

### T2-AE | Binary nested law [PROVED]
Unconditional · highest. On (Z/4)^r × F₂^d, D=d+r−1, c>0, replace the Poisson mark in T2-W by binary consistency g_D(a)=E 2^(rank−a) for a×D matrices and A binomial(n,1/2). Private rows decouple ranks. Every limiting diagonal mark is strictly smaller than the Poisson mark, changing the subcritical law.
Artifacts `REPORT.md` Binary blocks, `outbox.jsonl`, `explore.py`, `affine.py`, `affine.json`, `affine.log`.

### T2-AF | Binary partial theta and product [PROVED]
Unconditional · highest. Subspace counting gives g∞(j)=sum_m≥0(−1)^m 2^(jm−m(m+1)/2). Its bilateral generating series at 1<ρ<2 is (q;q)_∞²/[(1/ρ;q)_∞(qρ;q)_∞] for q=1/2. Duality and strict convexity give a unique minimum at √2.
Artifacts `REPORT.md` A partial theta series, `outbox.jsonl`, `explore.py`, `theta.py`, `theta.log`, `theta.json`.

### T2-R | Binary exact rank recursion [PROVED]
Unconditional · highest. On Z/(2^b) × F₂^d, perfect mixing iff the short row matrix has rank d and every retained bit vector is outside its retained column space. One distinguished odd row must lie in the remaining span at each level, giving recurrence C and n≥b+d.
Artifacts `REPORT.md` Exact finite algorithm, `explore.py`, `binary.py`, `binary.log`, `binary.json`.

### T2-B | Perfect menu design [PROVED]
Unconditional · high. On cyclic p-powers, perfect mixing iff every digit is the first uniform split of some list. Minimum completion length equals missing levels. Cyclotomic divisibility forces the top coset and projection iterates. On any finite Abelian p-group check all nontrivial cyclic character projections for a killing coset.
Artifacts `REPORT.md` General solution and Changing the group, `verify.py`, `verify.json`, `verify.log`, `explore.py`, `directions.py`, `directions.json`, `directions.log`, `outbox.jsonl`.

### T2-G | Savings ladder [PROVED]
Unconditional · high. For random ternary menus at n~tm², t>0, off perfect mixing, savings in units n/m approach (5/2)3^J for J collected top consecutive levels. This distinguishes projection depth.
Artifacts `REPORT.md` A second resolution, `explore.py`, `ladder.py`, `ladder5.log`, `ladder7.log`, `ladder8.log`, `ladder9.log`.

### T2-H | Conditional fluctuations [PROVED]
Unconditional · high. Conditional on J=j fixed in T2-G, subtract 5n/(2M) from savings for M=m/3^j and divide by sqrt(a). Limit Gaussian variance (7/2)t9^j follows from equal per-digit second moments and resampling rare menus.
Artifacts `REPORT.md` Fluctuations around a savings level.

### T2-C | Recurring ternary cancellations [PROVED]
Unconditional · high. Starting at one site on m=3^a≥9, uniform three-residue menus give common valuation t=max(0,floor((2n−m/3)/(2m/3))). At 2n=m−1+2tm/3 all stripped counts equal (−1)^t mod 3. First factors at 5,14,41 on 9,27,81.
Artifacts `REPORT.md` Exact rule, `explore.py`, `discovery.txt`, `outbox.jsonl`.

### T2-K | Exceptions and controls [PROVED]
Unconditional · high. Unit ternary walk on any ring with nontrivial prime-to-three part requires n digits by the nonvanishing polynomial mod 3. Observed on 5 and 12 sites. Three sites require one digit from step one. For binary vector spaces exact mixing instead has the full row-rank product, zero for n<d.
Artifacts `REPORT.md` Derivation and Changing the group, `explore.py`, `discovery.txt`, `directions.py`, `directions.json`, `directions.log`.

### T2-L | Scale verification [PROVED]
Unconditional · high. Exact finite checks of 88,098 translated unordered ternary schedules on 3,9,27 sites and 240 seed-104 schedules of length 100 through 243 sites yielded singleton intervals at predicted scale and minimality in every case.
Artifacts `REPORT.md` Reproduction, `verify.py`, `explore.py`, `verify.log`, `verify.json`.

### T2-AM | Arithmetic check of theta minimum [CERTIFIED ENCLOSURE]
Unconditional · high. At 192 trits, reflected bilateral sum and balanced product agree through 42 decimal places on min H_bin≈4.942573781886358756. H_bin(4/3)=H_bin(3/2)≈5.11121995384179. Limiting square consistency g∞(0)≈0.610321518048266426.
Artifacts `REPORT.md` A partial theta series, `explore.py`, `theta.py`, `theta.json`, `theta.log`.

### T2-AN | Fast binary mark [PROVED]
Unconditional · high. The count T(D,a)=2^((D+1)a)g_D(a) updates by T(D,a−1)+2^a(2^D−1)T(D−1,a−1). A single row and Horner evaluation avoid slow rank-distribution fractions. Direct rank and fast results agree through D=320 at reported precision.
Artifacts `REPORT.md` Finite checks, `explore.py`, `affine.py`, `affine.log`, `affine.json`, `fast_affine.py`, `fast_affine.log`, `fast_affine.json`.

### T2-AO | Binary expression comparison [CERTIFIED ENCLOSURE]
Unconditional · high. At D=160,r=16,n=408 rank expression is in [0.408180278664,0.408180278665] vs Poisson proxy [0.397166054138,0.397166054139]. D=640,r=64,n=1652 fast rank expression in [0.405401412068,0.405401412069]. Intervals apply to expressions.
Artifacts `REPORT.md` Finite checks, `explore.py`, `affine.py`, `affine.log`, `affine.json`, `fast_affine.py`, `fast_affine.log`, `fast_affine.json`.

### T2-AP | Binary rank probabilities [CERTIFIED ENCLOSURE]
Unconditional · high. Exact T2-R calculation for 2^66 sites at n=128 encloses perfect probability in [0.4673262962,0.4673262963]. Seven larger profiles at three times each and four direct merged site-count controls through steps 7,6,6,6 match the recurrence wherever checked.
Artifacts `REPORT.md` Exact finite algorithm, `explore.py`, `binary.py`, `binary.json`, `binary.log`.

### T2-AQ | Finite clipped brackets [CERTIFIED ENCLOSURE]
Unconditional · high. For ternary adjacent blocks, c* in [0.122727236120947,0.122727236120948]. Six exact 1% and 99% sufficient brackets (3322,4509),(4389,4973),(6323,6748),(37732,40982),(44986,45639),(65645,66070), compared to first raw-mean crossings.
Artifacts `REPORT.md` Exact finite thresholds, `explore.py`, `bracket.py`, `bracket.json`, `bracket.log`, `early.py`, `early.log`, `rare.py`, `rare.log`.

### T2-AR | Large crossover experiment [CERTIFIED ENCLOSURE]
Unconditional · high. Six modal binomial sums D=100 through 10^7 with explicit geometric tails. At n=493351078 the ratio M_n/R_n lies in [0.5000999445276,0.5000999445277], exp(−M_n) in [0.6069435742573,0.6069435742574].
Artifacts `REPORT.md` Reproducible arithmetic, `explore.py`, `crossover.py`, `crossover.json`, `crossover.log`.

### T2-AS | Third correction data [CERTIFIED ENCLOSURE]
Unconditional · high. In six T2-AR cases the first residual times s³ falls in [−9.39,−8.71]. At D=100000 the cubic correction reduces error from approximately −3.67×10^(−8) to [3.042,3.156]×10^(−12). Two largest residual intervals after correction include zero.
Artifacts `REPORT.md` The next term, `explore.py`, `crossover.py`, `crossover.json`, `crossover.log`, `correction.py`, `correction.log`, `correction.json`, `cubic.py`, `cubic.json`, `cubic.log`, `outbox.jsonl`.

### T2-AW | Open higher-block profile [EMPIRICAL / CONJECTURAL]
Open / Diagnostic · high. The leading time and finite bounds apply to three growing blocks at fixed exponent. The fine transition profile remains open beyond the cases derived. The shared activation levels and rank dependencies are the specific unresolved calculation.
Artifacts `REPORT.md` Open calculation and Arbitrary finite Abelian p-groups.

### T2-M | Outside transition [PROVED]
Unconditional · medium. With W=h^n words, TV≥1−W/m by support and E TV≤sqrt((m−1)/W)/2 by pairwise independence, yielding bounded window width.
Artifacts `REPORT.md` The first clock.

### T2-N | TV profile data [CERTIFIED ENCLOSURE]
Unconditional · medium. Exact seed-104 sample distances at a=4,6,8,10,12 and c=−2 through 3. At a=12,c=0 sample mean 692323/1889568. Native 128-trit exp gives limiting TV in [0.36787944117144,0.36787944117145]. Enclosures apply to arithmetic.
Artifacts `REPORT.md` Data, `explore.py`, `profile.py`, `profile.log`.

### T2-O | Exact direction mask census [CERTIFIED ENCLOSURE]
Unconditional · medium. Uniform translation menus for (Q,d)=(2,3),(4,2),(3,3),(9,2) through n=9,22,20,120. Every mean matched S, and at Q=9,d=2,n=99 exact uniformity probability lies in [0.37482838,0.37482839] versus limiting expression in [0.36428247,0.36428248].
Artifacts `REPORT.md` Exact finite census, `explore.py`, `directions.py`, `directions.log`, `directions.json`.

### T2-AT | Empirical savings [EMPIRICAL / CONJECTURAL]
Unconditional · medium. Exact sample statistics for ternary schedules at n=floor(m²/100), seeds 104+a. For a=5,7,8,9 with 1024,65536,16384,2048 schedules, J=0 means are 2.07903,2.45292,2.48434,2.49472. Deepest a=9 class J=2 has two schedules, mean 22.46355. All counts and variances retained.
Artifacts `REPORT.md` Testing the savings predictions, `explore.py`, `ladder.py`, `ladder5.log`, `ladder7.log`, `ladder8.log`, `ladder9.log`.

### T2-AU | Independent gamma check [CERTIFIED ENCLOSURE]
Unconditional · medium. Four phase values average out all but harmonics divisible by four. Bounding these by A₄/(1−ρ) encloses Euler gamma in [0.57721566490153286060651209008240243104215931,0.57721566490153286060651209008240243104215937].
Artifacts `REPORT.md` Independent Fourier check, `explore.py`, `ripple.py`, `ripple.json`, `ripple.log`, `harmonic.py`, `harmonic.json`, `harmonic.log`.

### T2-AV | Hierarchy controls [PROVED]
Unconditional · medium. Upper clip and crude second moment bounds contained all 171 mask probabilities and 21 binary rank readouts.
Artifacts `REPORT.md` Certificates at several depths, `explore.py`, `hierarchy.py`, `hierarchy.log`, `hierarchy.json`, `directions.py`, `directions.json`, `directions.log`, `binary.py`, `binary.json`, `binary.log`.

### T2-AZ | Raw early-bound obstruction [PROVED]
Unconditional · medium. B≥400 is impossible for r=2 since C=4. The zero placeholders in bracket.log are superseded by the single-chart μ≥200 and tail ≤1/200 calculation, giving early times 3322 and 37732.
Artifacts `REPORT.md` Exact finite thresholds, `explore.py`, `bracket.py`, `bracket.json`, `bracket.log`, `early.py`, `early.log`.

### T2-AX | Small chart search correction [EMPIRICAL / CONJECTURAL]
Open / Diagnostic · low. The initial affine search r=1,D=10 had C=1 so its target crossing from above one was impossible. The revised crossing experiment uses r≥2. This is a corrected input choice.
Artifacts `REPORT.md` Finite checks, `explore.py`, `affine_first.py`, `affine_first.log`, `affine.py`, `affine.json`, `affine.log`.

### T2-AY | Finite search horizon [EMPIRICAL / CONJECTURAL]
Open / Diagnostic · low. Search through n=1200 failed to reach the first 95% certificate on 2^72 sites. Extended horizon 2000 found it at 1570. The retained log records the error summary.
Artifacts `REPORT.md` Certificates at several depths, `explore.py`, `hierarchy_first.py`, `hierarchy_first.log`, `hierarchy.py`, `hierarchy.log`, `hierarchy.json`, `directions.json`, `binary.json`.


### T2-BA | Worked example correction [PROVED]
Unconditional · low. The early draft gave seven trits for ten steps on nine sites. Discovery counts put the third factor at step 11, so the corrected worked example uses 10−2=8. The eighth step itself costs no extra digit.
Artifacts `REPORT.md` How the pattern appeared, `explore.py`, `discovery.txt`.
