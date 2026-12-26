# TWO | Run 107

**T1 | Maximal prime perturbation bound**  
Status: Unconditional  
SAM arithmetic. Predictable bounded centered prime perturbations preserve log energy within S/(1−r)²+√(8Su) except with probability ≤2 exp(−u), simultaneously at each stage. Almost sure final limsup exponents agree for common signs.  
Artifacts: REPORT.md §T1, READING_NOTES.md, outbox.jsonl (earlier Mellin sketch superseded by maximal proof).  
Priority: highest

**T2 | Exact Walsh inflation**  
Status: Unconditional  
SAM arithmetic. Independent fair deletion/doubling adds the squared norms of the nonempty divisibility components to ordinary energy, giving ratio in [1,exp(S)].  
Artifacts: REPORT.md §T2, outbox.jsonl.  
Priority: high

**T3 | Exact enumeration and logarithm**  
Status: Unconditional  
SAM arithmetic. X=32, all 512 histories match, energies range from 5/3 to 18239780829/4775249765. Walsh mean/base is 4185644417901/3591229288304.  
Artifacts: REPORT.md §T3, samcalc_v3_0.py, check.py, check.log, mean.json, mean.submitted.json, mean.return.json (TWO107_LOGMEAN).  
Priority: medium

**T4 | Median criterion**  
Status: Open / Diagnostic  
SAM arithmetic. Subpower median energy on dyadic scales is equivalent to ordinary subpower energy by T1 and suffices for RH. The estimate remains open.  
Artifacts: REPORT.md §T4.  
Priority: highest

**T5 | Entropy transfer and rare-event criterion**  
Status: Unconditional  
SAM arithmetic. Relative entropy H costs at most S/(1−r)²+√(8SH) in expected log energy. Low-energy events of probability exp(−o(log² X/log log X)) on dyadic scales suffice for RH.  
Artifacts: REPORT.md §T5, outbox.jsonl.  
Priority: highest

**T6 | Arbitrary small-prime prescriptions**  
Status: Unconditional  
SAM arithmetic. Any deterministic deletion/doubling through y costs O(√y/log y) in log energy, subpower in energy through y=o((log X log log X)²).  
Artifacts: REPORT.md §T6.  
Priority: high

**T7 | Upper quantile law**  
Status: Unconditional  
SAM arithmetic. At upper mass exp(−log^A X), A>0 fixed, limsup log energy divided by log X equals max(B,1−2/A), B the ordinary exponent. Shifted energy upper bound combined with T8–9.  
Artifacts: REPORT.md §§T7–9, outbox.jsonl.  
Priority: highest

**T8 | Product cluster**  
Status: Unconditional  
Arithmetic combinatorics. For A>2, k=floor(log(X/4)/log y), y=log^A X, at least X^(1−1/A−o(1)) distinct k-products of primes in [cy,y] lie in one [U,1.1U], U=X^(1−o(1))≤X/4.  
Artifacts: REPORT.md §T8, outbox.jsonl.  
Priority: high

**T9 | Uniform forcing by a prime band**  
Status: Unconditional  
SAM arithmetic. For every exterior sign assignment one real deletion/doubling mask in the band forces energy ≥X^(1−2/A−o(1)). Fourier extraction and Chebyshev extrapolation work on ordinary and fixed paired supports.  
Artifacts: REPORT.md §§T8–9, outbox.jsonl.  
Priority: highest

**T10 | Lower quantile rigidity**  
Status: Unconditional  
SAM arithmetic. For B>max(0,1−2/A), both quantiles converge to B along ordinary peak sequences. Subpower energy on events of probability ≥exp(−(log X)^(2+o(1))) at every large dyadic X is equivalent to B=0.  
Artifacts: REPORT.md §T10, outbox.jsonl.  
Priority: highest

**T11 | Sparse entropy criterion and quantile limits**  
Status: Unconditional  
SAM arithmetic. On any unbounded sequence, energy ≤X^(d+o(1)) with mass ≥exp(−log^(A+o(1)) X) forces 2Θ−1≤max(d,1−2/A). Ordinary exponent converges to 2Θ−1. T7 limsup becomes a limit.  
Artifacts: REPORT.md §T11, outbox.jsonl, ../ONE/REPORT.md §§O1–2.  
Priority: highest

**T12 | Growing moment spectrum**  
Status: Unconditional  
SAM arithmetic. For q=(log X)^(a+o(1)), a≥0, the q-norm of random energy has exponent max(2Θ−1,1−2/(1+a)). Superpolylogarithmic q gives exponent one.  
Artifacts: REPORT.md §§T7–12.  
Priority: high

**T13 | Compact analytic stability**  
Status: Unconditional  
SAM arithmetic. Outside mass exp(−2L^A), log Euler quotient is uniformly o(L) on fixed compacts right of λ=max(1/2,1−1/A), with relative derivatives o(L^j) for each fixed j≥1.  
Artifacts: REPORT.md §T13, outbox.jsonl.  
Priority: high

**T14 | One-sided perturbed gamma moments**  
Status: Unconditional  
SAM arithmetic. For λ<α<Θ each sign has mass ≥X^α in dx/x on every fixed relative log shell ending at X except on mask probability ≤exp(−2L^A). Initial block prescriptions also work deterministically.  
Artifacts: REPORT.md §§T13–14, ../THREE/REPORT.md §T7b, outbox.jsonl.  
Priority: high

**T15 | Full-strip stability**  
Status: Unconditional  
SAM arithmetic. On a fixed strip strictly right of σ₀>λ the log quotient is O(1+L^(A(1−σ₀))+√log(2+|t|)) with T13 exceptional mass, taking σ₀<1.  
Artifacts: REPORT.md §T15, outbox.jsonl.  
Priority: high

**T16 | Fixed multiplicative intervals**  
Status: Unconditional  
SAM arithmetic. Extends THREE’s summable zero filter using T15. T14 holds on a fixed log width h, arbitrary h>0 for unsigned mass or unattained Θ. Proof supplies the density, compressed signed filter and uniform contour estimates.  
Artifacts: REPORT.md §T16, ../THREE/REPORT.md, outbox.jsonl.  
Priority: highest

**T17 | Logarithmic derivative rigidity**  
Status: Unconditional  
SAM arithmetic. Subpower shifted energy at σ≥1/2 on any unbounded sequence and subpower Euler logarithmic derivative on compacts right of σ exclude all zeros there. Propagation of the differential residual and a circle minimum bound give a winding contradiction.  
Artifacts: REPORT.md §T17, outbox.jsonl.  
Priority: highest

**T18 | Subpower support and exponential rarity**  
Status: Unconditional  
SAM arithmetic. T17 tolerates arbitrary [0,2] weights on X^o(1) primes ≥5. Fair mask events as rare as exp(−X^o(1)) suffice. If RH fails, Pr(E≤X^δ)≤exp(−X^c) eventually for some c,δ>0.  
Artifacts: REPORT.md §§T17–18, outbox.jsonl.  
Priority: highest

**T19 | Moving-frequency rigidity**  
Status: Unconditional  
SAM arithmetic. Under T17 with translated subpower hypothesis, H_X=o(log X) uniformly on compact sets translated by heights X^o(1). In particular this holds for arbitrary subpower prime supports under the energy bound.  
Artifacts: REPORT.md §§T17–19, outbox.jsonl.  
Priority: highest

**T20 | Invisible resonant weights**  
Status: Unconditional  
SAM arithmetic. For each A>2 some cosine weights on primes near log^A X yield G_X→1 and H_X→0 on every fixed compact right of 1/2, yet energy ≥X^δ eventually for some δ>0.  
Artifacts: REPORT.md §§T19–20, outbox.jsonl.  
Priority: high

**T21 | Logarithmically improved elementary zero-free strip**  
Status: Unconditional  
Classical analytic number theory for FOUR’s derivative weighting. With U=log T, W=log U, repeated differences give log|ζ|≤O(W) on σ≥1−10W²/U at height T, yielding zero exclusion for σ≥1−cW/U.  
Artifacts: REPORT.md §T21, outbox.jsonl.  
Priority: high

**T22 | Uniform zero density**  
Status: Unconditional  
Classical analytic number theory. For 1/log T≤h≤1/16 the zero count at heights T to 2T right of 1−h inclusive is O(T^(12h) log⁸ T) by a finite mollifier and disk averaging.  
Artifacts: REPORT.md §§T16, T21–22, outbox.jsonl.  
Priority: high

**T23 | Small-prime deletion exponent**  
Status: Unconditional  
SAM arithmetic. Removing primes through (log X)^A gives log energy exponent max(2Θ−1,1−2/A), with 2,3 retained or removed. Gaussian contour localization at the real saddle kills finitely many crossed poles.  
Artifacts: REPORT.md §§T23–23b, outbox.jsonl.  
Priority: highest

**T24 | Arbitrary attenuation exponent**  
Status: Unconditional  
SAM arithmetic. For any [0,1] weights through Y=X^o(1), log E/log X=max(2Θ−1,2s_X−1)+o(1), with m(s_X)=log X as defined there. Averaging centers treats s_X→1. Deleting log^b X primes of size log^A X gives limiting saddle b/A, a full superpolylogarithmic subpower band gives 1.  
Artifacts: REPORT.md §§T23–24, outbox.jsonl.  
Priority: highest

**T25 | Local logarithmic propagation lemma**  
Status: Unconditional  
Complex analysis. Holomorphic Q,H with exponentially small Q′−HQ, exponential upper growth for Q and log|Q|=o(L) on an open anchor propagate the latter estimate and zero exclusion to compacts in a connected domain.  
Artifacts: REPORT.md §T25, outbox.jsonl.  
Priority: highest

**T26 | Mixed-weight rigidity at full power**  
Status: Unconditional  
SAM arithmetic. For subpower Euler logarithmic derivatives on compacts right of 1/2, log E/L→d implies 2Θ−1≤d and H_X=o(L) right of (1+d)/2. Includes arbitrary mixed changes on X^o(1) primes and a moving-height extension.  
Artifacts: REPORT.md §§T17, T25–26, outbox.jsonl.  
Priority: highest

**T27 | Lower quantiles and attainable interval**  
Status: Unconditional  
SAM arithmetic. Lower quantiles down to exp(−X^o(1)) converge to 2Θ−1. For changes through log^A X all exponents from 2Θ−1 to max(2Θ−1,1−2/A) and only these occur, even with binary masks.  
Artifacts: REPORT.md §§T1, T7, T11, T18, T23, T26–27, outbox.jsonl.  
Priority: highest

**T28 | Sharp resonance cost**  
Status: Unconditional  
SAM arithmetic. With simultaneous height choice in T20 the cosine band and full doubling on that band both give exponent max(2Θ−1,1−2/A).  
Artifacts: REPORT.md §§T20, T26–28, outbox.jsonl.  
Priority: high

**T29 | One deterministic Cayley observation**  
Status: Unconditional  
Analytic number theory. At t_n=1/ceil(n^(1/3)) the h′/h coefficient in T29 is <1/2 in modulus for n≥28 on RH and diverges exponentially at every sufficiently large order off RH. Distinct interior ties split at order ≤2.  
Artifacts: REPORT.md §T29, ../ONE/REPORT.md §§O1, O10, outbox.jsonl.  
Priority: highest

**T30 | Eta compression**  
Status: Unconditional  
Arithmetic recurrence. K=8n+32 integer sites give coefficient error ≤2^(4n+20−K), n≥28. Euler transformation and logarithmic derivative jet recurrence use only finite inputs.  
Artifacts: REPORT.md §T30, cayley.py, samcalc_v3_0.py, outbox.jsonl.  
Priority: high

**T31 | Two finite Cayley readings**  
Status: Unconditional  
Arithmetic computation. n=28,64 at t=1/4 give respectively about 0.005755−0.000538i and −0.002646+0.000518i. Both pass the finite bound, infinite success remains open.  
Artifacts: REPORT.md §T31, cayley.py, cayley.log, samcalc_v3_0.py.  
Priority: medium

**T32 | Rational floor renewal**  
Status: Unconditional  
Arithmetic. Rational remainders ((K+1)^j mod K^j)/K^j give a degree D=1+K floor(log₂ K) polynomial. After division by (1−z)^D it approximates (s−1)ζ(s)/s with error exp(−Ω(log K)) on a growing Cayley disk.  
Artifacts: REPORT.md §T32, outbox.jsonl.  
Priority: highest

**T33 | Integer block comparison and exact rate**  
Status: Unconditional  
Arithmetic. For every N≥D floor(log₂ K), the scaled last D reciprocal coefficients give one integer comparison. Its ratio to power 1/(2N) tends to max(1,sup |ρ/(ρ−1)|) over right-hand zeros. Eventual success iff RH. Infinitely many passes remain open.  
Artifacts: REPORT.md §§T32–33, outbox.jsonl.  
Priority: highest

**T34 | Sharp shifted-floor control**  
Status: Unconditional  
Outside ordinary arithmetic. On a positive fraction of high frequencies an off-line zero at β+it can be forced using order N^β left shifts of order N/t in [N,2N]. Both scales are necessary up to constants there.  
Artifacts: REPORT.md §T34, outbox.jsonl.  
Priority: high

**T35 | Infinite shifted-floor counterexample**  
Status: Unconditional  
Outside ordinary arithmetic. One sequence obeying arbitrarily small positive displacement allowances, integer count agreement and zero-density changes has an entire correction with zeros approaching Re s=1 from below. Its modified T33 test eventually fails.  
Artifacts: REPORT.md §§T32–35, outbox.jsonl.  
Priority: high

**T36 | Local control of zeros**  
Status: Unconditional  
Outside ordinary arithmetic. One late left shift moves a branch of a critical zero right. Finitely many positive shifts can force any sufficiently small simultaneous changes of finitely many distinct upper-half-plane zero locations.  
Artifacts: REPORT.md §§T34, T36, outbox.jsonl.  
Priority: high

**T37 | Multiplicative integer counterexample and classification**  
Status: Unconditional  
Modified arithmetic. Among single-prime valuation multiplicities 0,1,2 of mean one, only p=2 admits a nonconstant choice. Only 1−z²+2z³ introduces a local zero with 1/2<Re s<1. Every count differs from floor by at most one.  
Artifacts: REPORT.md §T37, outbox.jsonl.  
Priority: highest

**T38 | Structural theorem for bounded discrepancy**  
Status: Unconditional  
Multiplicative arithmetic. Nonnegative integer multiplicative counts with discrepancy ≤B are finite Euler polynomial modifications with mean product one, and conversely. CRT bounds the number of primes and Bessel bounds the number of local changes by (1+1/p)²(2πA_pB)².  
Artifacts: REPORT.md §T38, outbox.jsonl.  
Priority: highest

**T39 | Finite cutoff protecting right-hand zeros**  
Status: Unconditional  
Multiplicative arithmetic. In T38 at B=1 agreement through 64 preserves all zeros on Re s≥1/2, including multiplicity. With f≤2 agreement through 32 suffices. Explicit general B cutoff supplied.  
Artifacts: REPORT.md §§T38–39, outbox.jsonl.  
Priority: highest

**T40 | Inverse energy exponent after bounded corrections**  
Status: Unconditional  
SAM energy applied to modified arithmetic. For T38 histories the inverse power exponent is 2 max(Θ,β_f)−1 with β_f the local multiplier edge. In particular the T39 cutoff preserves ordinary energy power.  
Artifacts: REPORT.md §§T11, T38–40.  
Priority: high

**T41a | Finite adaptive lower bound**  
Status: Unconditional  
SAM inverse energy. Finite multiplicative counts of discrepancy ≤1 and initial agreement through 64 retain lower exponent 2Θ−1 by compactness. Without multiplicativity, agreement through a growing prefix suffices for the lower bound.  
Artifacts: REPORT.md §§T26, T39, T41a, outbox.jsonl (corrected multiplicativity scope).  
Priority: highest

**T41b | Weighted sparsity through √X**  
Status: Unconditional  
Multiplicative arithmetic. At most three retained prime bases suffice for omitted modified prime powers q≤√X to have Σ q^−σ=o(1) for fixed σ>1/2. Uses CRT, the discrepancy bound and positivity of omitted losses.  
Artifacts: REPORT.md §T41b, outbox.jsonl.  
Priority: highest

**T41c–d | Exact continuation and upper bound**  
Status: Unconditional  
SAM inverse energy. Through X the inverse equals 2/G−F_X/G² using the multiplicative continuation through √X. Discrepancy gives uniform fractional Mellin smoothness κ<1/2 and upper exponent 2Θ−1 under the T39 cutoffs.  
Artifacts: REPORT.md §§T39, T41c–d, outbox.jsonl.  
Priority: highest

**T42 | All adaptive exponents**  
Status: Unconditional  
SAM inverse energy. Without protected prefix, the uniform exponent is 2 max(Θ,β_X)−1+o(1) for the finite local zero edge β_X. The attainable limits form a compact countable set. The minimum exponent is 2Θ−1.  
Artifacts: REPORT.md §§T38, T41–42.  
Priority: highest

**T43 | Positive Mellin localization**  
Status: Unconditional  
Analysis. For uniformly meromorphic Dirichlet series with bounded pole counts separated from the real axis and the T43 regularity bounds, positive compact shifts of a Gaussian detect unit log windows with loss O(√L) and exponentially small remote tails.  
Artifacts: REPORT.md §§T16, T23, T43, outbox.jsonl.  
Priority: high

**T44 | Subpower omitted support**  
Status: Unconditional  
Multiplicative arithmetic. With bounded discrepancy, multiplicity ≤3 and enhancement through X^(1/4) retained, all but O_B(1) prime bases contribute only X^o(1) changed powers through √X. Signed local transitions and positive localization exclude a first scale of power growth.  
Artifacts: REPORT.md §§T38, T43–45, outbox.jsonl.  
Priority: highest

**T45 | Arbitrary fixed discrepancy**  
Status: Unconditional  
SAM inverse energy. T42 extends to any fixed B for integer multiplicities at most three, with cutoff 64, or 32 for cap two. The no-early-enhancement arm follows by counting multiples of the first enhanced power.  
Artifacts: REPORT.md §§T38–45, outbox.jsonl.  
Priority: highest

**T46 | Protected-prefix exponent interval**  
Status: Unconditional  
Modified arithmetic. Without multiplicativity, integer counts of bounded discrepancy ≥1 allowed, ordinary through X^a, have attainable inverse-energy exponents exactly [2Θ−1,max(2Θ−1,1−2/k)] for k=ceil(1/a)−1. Cube-root agreement suffices for the ordinary exponent.  
Artifacts: REPORT.md §§T41a, T46–47, outbox.jsonl.  
Priority: highest

**T47 | Tunable adjacent-pair construction**  
Status: Unconditional  
Modified arithmetic. Pairs (2,0) or (0,2) on width N^u near N≈(X/4)^(1/k) realize d=((2k−1)u−1)/k−1 above 2Θ−1 by coherence at height N and exact isolation of the kth convolution.  
Artifacts: REPORT.md §T47, outbox.jsonl.  
Priority: highest

**T48 | Fair pair probability law**  
Status: Unconditional  
Modified arithmetic. In the T47 full-width model with independent fair orientations, the upper quantile at mass exp(−N^α), 0≤α≤1, tends to max(2Θ−1,α−2/k) in log energy exponent. Includes convex concentration proof and matching entropy tilt.  
Artifacts: REPORT.md §§T46–48, outbox.jsonl.  
Priority: highest

**T49a | Adaptive sparsity at cap C**  
Status: Unconditional  
Multiplicative arithmetic. With fixed discrepancy and cap C, r=floor(log₂ C), only X^o(1) powers outside boundedly many bases can be changed through X^(1/(r+1)). Uses the first enhancement location and T44.  
Artifacts: REPORT.md §§T43–44, T49a, outbox.jsonl.  
Priority: highest

**T49b | Adaptive rigidity through cap seven**  
Status: Unconditional  
SAM inverse energy. Along coefficientwise limits the lower exponent is ≥2b−1 and the upper ≤2 max(b,1−1/r)−1 for b=max(Θ,local edge). Through cap seven this gives exact power and the compact countable classification, for arbitrary fixed discrepancy.  
Artifacts: REPORT.md §§T38, T41–46, T49, outbox.jsonl.  
Priority: highest

**T50 | Moving-weight comparison, corrected scope**  
Status: Unconditional  
SAM arithmetic. For integer m=L^(a+o(1)), 0<a<1, the local Rouché comparison gives lower exponent 2(Θ−max(a,1/2)) when positive. The earlier larger claimed range requires a stronger input for a>1/2.  
Artifacts: REPORT.md §T50, outbox.jsonl lines 31–32 and 61, ../FOUR/REPORT.md.  
Priority: high

**T51 | Shifted cosine Euler factors**  
Status: Unconditional  
SAM arithmetic. A decaying cosine bias introduces two reciprocal shifted zeta factors and a nonvanishing correction. It can remove one order at a selected conjugate pair but adds shifted poles.  
Artifacts: REPORT.md §T51, outbox.jsonl line 15.  
Priority: medium

**T52a | Superseded critical mesh**  
Status: Open / Diagnostic  
SAM arithmetic. The mesh bounds log modulus of a finite fair Euler quotient by O(√(L log log X)) over polynomial heights with high probability. Truncation transfer through this route was superseded by T1.  
Artifacts: REPORT.md §§T1, T52, outbox.jsonl lines 2–3.  
Priority: low

**T52b | Adaptive cutoff limitation**  
Status: Open / Diagnostic  
Analytic number theory. At Θ=1 the minimum g(L) in T52 gives gap g/(2L) through exp(g/2) only. The desired larger cutoff was unresolved by this method. T21–22 replace it.  
Artifacts: REPORT.md §§T21–22, T52, outbox.jsonl lines 20–23.  
Priority: low
