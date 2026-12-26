**O1 | Sparse Taylor readout**  
Status: Unconditional  
SAM binary arithmetic. One coefficient at each arbitrary increasing order with dense tail frequencies of subexponential growth detects Θ>1/2 by limsup root 1.5/(2−Θ). The decoder error is ≤5√x.  
Artifacts: REPORT.md O1, READING_NOTES.md, outbox.jsonl lines 1–2  
Priority: highest

**O2 | Finite shell statistic**  
Status: Unconditional  
SAM binary arithmetic. At any X_j→∞ a repeated rational frequency and width schedule gives limsup B(1−exp(−log⁺|W_j|/(B log X_j)))=Θ−1/2. Gamma tails are power small and off-line poles force large displacement on every fixed relative log shell.  
Artifacts: REPORT.md O2, outbox.jsonl line 3  
Priority: highest

**O3a | Jump transform**  
Status: Unconditional  
SAM arithmetic. The finite gamma integral is a sum over jumps with a truncated exponential factor, including the last downward jump.  
Artifacts: REPORT.md O3, shell.py, samcalc_v3_0.py  
Priority: medium

**O3b | Six truncated readings**  
Status: Open / Diagnostic  
SAM arithmetic. Below 512² at orders 2,6,12 the real signs at frequencies 0 and 14 are +−− and −−+ respectively. Both component intervals retained in units 3^−96.  
Artifacts: REPORT.md O3, shell.py, samcalc_v3_0.py, shell.log  
Priority: low

**O3c | Critical normalization**  
Status: Unconditional  
SAM arithmetic. Duck ONE_RADIUS returned COMPLETED with EXACT_LOG_EXPRESSION and two atoms for log(3/2).  
Artifacts: REPORT.md O3, ONE_LOG.json, ONE_LOG.submitted.json, ONE_RADIUS.json  
Priority: low

**O3d | Return display limit**  
Status: Open / Diagnostic  
Engine reporting. The initial show --full display ended at 12000 characters. The saved unabridged original ONE_RADIUS return replaces that truncated view.  
Artifacts: REPORT.md O3, ONE_LOG.json, ONE_LOG.submitted.json, ONE_RADIUS.json  
Priority: low

**O4 | Remaining estimate**  
Status: Open / Diagnostic  
SAM arithmetic. Obtain |W_j|≤X_j^o(1) on one O2 schedule, or establish the O30 or O33 bound for unbounded j independently.  
Artifacts: REPORT.md O1–O4,O29–30,O33,O35  
Priority: highest

**O5 | Linear site compression**  
Status: Unconditional  
SAM binary arithmetic. For |t|≤n the inverse Euler–Maclaurin jet at N=16n differs from the binary coefficient by ≤10/3+O((3/64)^n).  
Artifacts: REPORT.md O5, outbox.jsonl line 4  
Priority: highest

**O6 | Gaussian integer cancellation**  
Status: Unconditional  
SAM binary arithmetic. Rounding at 5n bits adds O((3/32)^n) error. A triangular recurrence with O(n²)-bit integers gives the eventual norm test for every h equivalent to RH. Its upper estimate remains open.  
Artifacts: REPORT.md O6  
Priority: highest

**O7 | One sign on sparse shells**  
Status: Unconditional  
SAM binary arithmetic. For Θ>1/2 each sign separately has gamma mass exponent B log(B/(A−Θ)) on every late O2 shell at fixed m. On RH each is subpower.  
Artifacts: REPORT.md O7, outbox.jsonl lines 5 and 29, ../THREE/REPORT.md T7b  
Priority: highest

**O8 | Confluent spectral census**  
Status: Unconditional  
SAM arithmetic via O5–6. A fixed K×K reversed Hankel matrix has singular scales |z_p|^−n n^(h−1−2j) for 0≤j<h at each pole in the closed unit disk, remainder exponentially small. K is explicit by Jensen.  
Artifacts: REPORT.md O8, outbox.jsonl line 6, ../../reading/32_ONE-P8.md §1  
Priority: highest

**O9 | Fixed polynomial envelope**  
Status: Unconditional  
SAM arithmetic. RH iff liminf ||H_n||/n^(K−2) is finite at each rational frequency. Establishing the bound independently is open.  
Artifacts: REPORT.md O9  
Priority: highest

**O10a | Uniform contact cancellation**  
Status: Unconditional  
SAM marked history via −ζ'/ζ. With f=(s−1)ζ(s), the n-th coefficient of −(1−z)f'/f has modulus below 0.6 on RH at n≥2^20, |t|≤n. Eventual threshold 1 on a dense-tail schedule is equivalent to RH.  
Artifacts: REPORT.md O10, outbox.jsonl lines 7–8  
Priority: highest

**O10b | Integer one-bit implementation**  
Status: Unconditional  
SAM arithmetic. The rounded logarithmic recurrence tests |D_{n+1}−aD_n|²≤|a|^(2n+2) with coefficient error <0.1 in the O10 range. Deriving eventual passage independently remains open.  
Artifacts: REPORT.md O10  
Priority: highest

**O10p | Unfiltered fixed-frequency test**  
Status: Unconditional  
SAM marked arithmetic. Before applying 1−z the logarithmic derivative coefficient has limsup modulus ≤K(t) on RH at fixed t by the single possible boundary pole. A nearest interior zero forces exponential divergence on some rational frequency.  
Artifacts: REPORT.md O8,O10, outbox.jsonl line 7  
Priority: high

**O11 | Proportional differences of marked rows**  
Status: Unconditional  
SAM marked factorization. Order-m normalized differences at degree 2m have pole bases 2(1−p)/p² and remainder O_t((5/8)^m). Boundedness at each rational frequency is equivalent to RH.  
Artifacts: REPORT.md O11, outbox.jsonl line 9, ../../reading/text/01_SAM_Unification_20261221.pdf.txt §4  
Priority: high

**O12 | Executed inverse jets**  
Status: Open / Diagnostic  
SAM arithmetic. Eleven observations at orders 8 through 256. At 256 the squared ratios scaled by 2^40 floor to 0 and 492488982 for t=0 and 14, with numerator lengths 658591 and 659598 bits. All component enclosure checks passed.  
Artifacts: REPORT.md O12, jet.py, jet.log, jet.err, samcalc_v3_0.py  
Priority: medium

**O13 | Executed marked differences**  
Status: Open / Diagnostic  
SAM arithmetic. Fifteen frequency/order settings, three outputs each at 60 binary places for squared moduli. At 3127/200 the proportional square stays in (0.49,0.51), plain and adjacent fall below 2^−60 by order 64. All enclosure checks passed.  
Artifacts: REPORT.md O13, difference.py, samcalc_v3_0.py, d14.log, d14.err, d15.log, d15.err, d16.log, d16.err  
Priority: medium

**O14 | Sharp average one-bit bound**  
Status: Unconditional  
SAM marked history. On [T,2T] with T≥(9/4)^n n^5 the mean squared O10 coefficient is asymptotic to 4^−n binom(2n,n)/4. Prime-power tails and off-diagonal terms are controlled separately.  
Artifacts: REPORT.md O14, outbox.jsonl lines 10–11 (line 11 corrects preliminary normalization)  
Priority: highest

**O14p | Preliminary constant superseded**  
Status: Open / Diagnostic  
SAM marked arithmetic. The first note proposed 1/(2√(πn)). The three integrated terms give 1/(4√(πn)), as used throughout O14–20.  
Artifacts: REPORT.md O14, outbox.jsonl lines 10–11  
Priority: low

**O15 | Typical frequency law**  
Status: Unconditional  
SAM marked history. For n=o(log T) the variance-normalized coefficient converges to a circular complex Gaussian with all fixed mixed moments. Failure probability is O_k(n^−k/2) for every fixed positive integer k.  
Artifacts: REPORT.md O15, outbox.jsonl lines 10–11  
Priority: highest

**O16 | Local Gaussian process**  
Status: Unconditional  
SAM marked arithmetic. At frequency offsets h/√n the demodulated normalized row converges on compact intervals to a circular Gaussian process with covariance (1−2d²/9)exp(−d²/9), d the offset difference, n=o(log T).  
Artifacts: REPORT.md O14–16  
Priority: high

**O17 | Simultaneous interval test**  
Status: Unconditional  
SAM marked arithmetic. For T≥exp(12kn) failure somewhere within H≤T/2 of a random height costs O_k((1+H√n)n^−k/2). All N≤n≤log T/96 and H=n pass together outside fraction O(N^−3/2).  
Artifacts: REPORT.md O14–17  
Priority: highest

**O18 | Sharp one-bit failure law**  
Status: Unconditional  
SAM marked arithmetic. For log T≫n^(3/2) with diverging ratio and fixed a>0, log Prob(|T_n|>a)∼−4√π a²√n via growing-order diagonal moments and tilting.  
Artifacts: REPORT.md O18, outbox.jsonl lines 12–13  
Priority: highest

**O19a | Joint moment control**  
Status: Unconditional  
SAM marked arithmetic. Outside pair fraction poly(n)/H+exp(−Ω(n)) the joint 2k moment of two prime rows is ≤(1+o(1))(k!V^k)² for k=O(√n), log T/n^(3/2)→∞.  
Artifacts: REPORT.md O19, outbox.jsonl lines 14–15  
Priority: high

**O19b | Continuum maximum law**  
Status: Unconditional  
SAM marked arithmetic. In the O19a regime the maximum over H=exp(c√n) tends in probability to √(c/(4√π)). The log failure exponent at threshold a>0 divided by √n tends to min(0,c−4√πa²).  
Artifacts: REPORT.md O19, outbox.jsonl lines 14–15  
Priority: highest

**O20 | Finite moving-height envelope**  
Status: Unconditional  
SAM marked arithmetic. The single-point failure exponent holds if liminf log T/n^(3/2)>(8√π/3)a², and twice that constant suffices for the interval exponent. A failure at threshold 1 occurs on each sufficiently late dyadic height interval in this range.  
Artifacts: REPORT.md O18–20  
Priority: highest

**O21a | Power-of-two bin fault**  
Status: Control / Failed-as-declared  
SAM numerical implementation. First attempt raised KeyError (24,8,1,0) assigning 2^22 to cutoff 24. No output row, local failure and no declared native control. Corrected to (k−1).bit_length().  
Artifacts: REPORT.md O21, diagonal_first.py, diagonal_first.log, diagonal_first.err, diagonal.py, samcalc_v3_0.py  
Priority: low

**O21b | Sixty diagonal rows**  
Status: Open / Diagnostic  
SAM marked arithmetic. Five orders, two source classes and six inclusive cutoffs. Mass and two weighted moments retained for each. At 2^22 higher-power normalized mass declines from 0.024898098… at n=8 to 0.000263580… at n=24.  
Artifacts: REPORT.md O21, diagonal.py, diagonal.log, diagonal.err, samcalc_v3_0.py  
Priority: medium

**O22a | Square source expansions**  
Status: Unconditional  
SAM marked arithmetic. The full and prime-only Dirichlet decompositions in (log ζ)''(ds) have coefficients ∏_{p|d}(1−p) and d μ(d) respectively. Radius 3.905 about 4 includes only poles 1/d for d≤10.  
Artifacts: REPORT.md O22, outbox.jsonl line 17  
Priority: highest

**O22b | Ten-term variance bias**  
Status: Unconditional  
SAM marked arithmetic. The same coefficients multiply J_d through d=10 with error O((3/3.905)^(2n)). The full, prime-only deficits and higher-power mass divided by J_2 tend to 1,2,1 respectively.  
Artifacts: REPORT.md O22, outbox.jsonl line 17  
Priority: highest

**O23 | Fixed prime-power layers**  
Status: Unconditional  
SAM marked arithmetic. For each fixed a the p^a mass is asymptotic to J_a and weighted mean of (B log k−n)/n tends to 3/(4−1/a)−1.  
Artifacts: REPORT.md O22–23, outbox.jsonl line 16  
Priority: high

**O24 | Positive variance criterion**  
Status: Unconditional  
SAM marked arithmetic. RH iff U_n(A)<V_n eventually at each integer A≥4, for either the full or prime row. Off-line zeros give both signs with bounded gaps for every sufficiently large fixed A.  
Artifacts: REPORT.md O22–24, outbox.jsonl line 18  
Priority: highest

**O25 | Quadratic onset implication**  
Status: Unconditional  
SAM arithmetic. The implication RH ⇒ strict deficits uniformly for n≥A², A sufficiently large, holds for both adjacent and plain weights and full or prime sources. The ordinary zero contribution ratio is <0.02.  
Artifacts: REPORT.md O25, outbox.jsonl line 19  
Priority: highest

**O26 | Narrow band transfer**  
Status: Unconditional  
SAM arithmetic. Nonpositive H_{2n}(A) throughout |n−cA²|≤wA^(3/2) eventually for fixed c,w>0 implies RH. At c>1 this is equivalent. Even Taylor transfer supplies κ=w²/(512c²).  
Artifacts: REPORT.md O26, outbox.jsonl lines 20–21  
Priority: highest

**O27 | Sharp transition implication**  
Status: Unconditional  
SAM arithmetic. Under the RH side of the equivalence the normalized band maximum tends to M(c)−1 or M(c)−2. Strict Gaussian smoothing gives unique transitions in (0,1). Sign at equality remains open.  
Artifacts: REPORT.md O27, outbox.jsonl line 19  
Priority: highest

**O28a | Forty-eight ξ coefficients**  
Status: Unconditional  
Analytic arithmetic outside SAM. Two outward Euler–Maclaurin coefficient runs use (384,192,600) and (512,256,800) with coefficient error allowances 10^−200 and 10^−300 before formal operations. The positive power-sum interpretation is used only on RH.  
Artifacts: REPORT.md O28, xirows.py, xirows.log, xirows.err, xiwide.py, xiwide.log, xiwide.err, samcalc_v3_0.py  
Priority: high

**O28b | Initial interval precision fault**  
Status: Control / Failed-as-declared  
Outside SAM. Local refinement at 600 places stopped on interval division straddling zero. No native declaration. Increased precision and positive-denominator screening replaced that attempt.  
Artifacts: REPORT.md O28, xirows.py, xirows.log, spectrum_first.py, spectrum.py, xiwide.py, xiwide.log, samcalc_v3_0.py  
Priority: low

**O28c | Positive node implication**  
Status: Unconditional  
Analytic arithmetic. On RH the product brackets, nonnegative polynomial tests and rounded Gram proposals enclose the first five positive ordinates and bound the remaining 200/γ² by 0.1416008427031. All endpoint pairs are in the report and logs.  
Artifacts: REPORT.md O28, xiwide.py, xiwide.log, spectrum.py, spectrum.log, spectrum.err, sharpen.py, sharp.log, sharp.err, heat.py, heat.log, heat.err, samcalc_v3_0.py, ../../reading/32_ONE-P8.md §1  
Priority: high

**O28d | Phase proposal**  
Status: Open / Diagnostic  
Outside SAM. Approximate squared phase-loss search through odd multipliers below 500000000 selected 273348529 for both targets. Only the subsequent interval calculation enters the bounds.  
Artifacts: REPORT.md O28, phase.cpp, phase, phase.log, heat.py, heat.log  
Priority: medium

**O28e | Transition enclosures**  
Status: Unconditional  
SAM marked arithmetic. On RH the full transition lies in (0.0108094413,0.0108094657) and the prime transition in (0.0078137158,0.0078143621). Hence c=0.011 gives an unconditional equivalence for either source.  
Artifacts: REPORT.md O26–28, xiwide.py, xiwide.log, spectrum.py, spectrum.log, sharpen.py, sharp.log, phase.cpp, phase, phase.log, heat.py, heat.log, heat.err, samcalc_v3_0.py, outbox.jsonl line 22  
Priority: highest

**O29 | Every late band and residue**  
Status: Unconditional  
SAM prime variance. At A=j², c=.011 and w=.02, arbitrary one-class samples mod j suffice on any unbounded subsequence. Failure of RH forces some Q>1+exp(−cA) in every class on each sufficiently late band.  
Artifacts: REPORT.md O29, outbox.jsonl lines 23–24  
Priority: highest

**O30 | Finite prime-only integer criterion**  
Status: Unconditional  
SAM arithmetic. RH iff the maximum of O30’s integer sums is ≤2^ceil(A/20) in a chosen residue class for arbitrarily large j. Atanh truncation, floors and K=2^ceil(A/31) lose o(exp(−cA)) after normalization.  
Artifacts: REPORT.md O30, band.py, samcalc_v3_0.py, outbox.jsonl line 25  
Priority: highest

**O31a | Prime computations**  
Status: Open / Diagnostic  
SAM arithmetic. All 48 finite rows passed across j=8,12,16,18,20. Maximum 985474 at j=20,n=1640 versus 1048576, with both totals zero at n=1920.  
Artifacts: REPORT.md O31, band.py, band.log, band.err, samcalc_v3_0.py  
Priority: high

**O31b | All-integer control**  
Status: Open / Diagnostic  
SAM arithmetic local control. All first three blocks passed. At j=18,20 the all-integer row exceeded D 12 times each, 24 of 48 in total. No native declaration.  
Artifacts: REPORT.md O31, band.py, band.log, band.err, samcalc_v3_0.py  
Priority: high

**O32a | Floor loss rate**  
Status: Unconditional  
SAM arithmetic. Separate exact floors at log D=dA+O(1) cost exponential rate −max(d−2c,0). At O30 precision this also gives total error rate. The margin requires d≥3c and d>3c suffices.  
Artifacts: REPORT.md O32  
Priority: high

**O32b | Moving cutoff**  
Status: Unconditional  
SAM arithmetic. Above log p=2cA+(b_A+s)√A, s>0, discarded mass rate is −s²/(4c). Hence log K=2cA+λ√A+O(1) suffices for λ>2w+2c; smaller λ fails the margin at the upper band edge.  
Artifacts: REPORT.md O32  
Priority: high

**O33a | Exact finite discrepancy exponent**  
Status: Unconditional  
SAM prime variance. Uniformly over individual residue classes, log Δ_j/A→−2c(1−Θ) and log(S_j/D²)/A→−4c(1−Θ), with all O30 finite floors retained.  
Artifacts: REPORT.md O29–33, outbox.jsonl line 26  
Priority: highest

**O33b | Single quadratic comparison**  
Status: Unconditional  
SAM arithmetic. For h=max(0,floor(2cA²−A^(7/4))), (A+1)^h S_j≤A^hD² at arbitrarily large j iff RH. On RH every sufficiently late residue passes.  
Artifacts: REPORT.md O33, outbox.jsonl line 26  
Priority: highest

**O34a | Accelerated implementation fault**  
Status: Control / Failed-as-declared  
SAM local computation. Denominator endpoints shadowed the logarithm and helper in all three first invocations, TypeError with no block emitted. Corrected identifiers. No native declaration.  
Artifacts: REPORT.md O34, fastband_first.py, first_fast1.err, first_fast1.log, first_fast2.err, first_fast2.log, first_fast3.err, first_fast3.log, fastband.py, samcalc_v3_0.py  
Priority: low

**O34b | Exact acceleration and extended comparison**  
Status: Open / Diagnostic  
SAM arithmetic. Positive power intervals at 120 leading bits resolved all individual floors without fallback. Five further blocks add 105 prime passes and 99 all-integer exceedances.  
Artifacts: REPORT.md O34, fastband.py, fast1.log, fast1.err, fast2.log, fast2.err, fast3.log, fast3.err, samcalc_v3_0.py, outbox.jsonl line 27  
Priority: high

**O34c | Quadratic finite controls**  
Status: Open / Diagnostic  
SAM arithmetic. Ten blocks have h=0. Prime quadratic comparison passes only j=23, all-integer only j=12. Combined one-sided counts 153/153 and 30/153 passing respectively.  
Artifacts: REPORT.md O31,O33–34, totals.py, totals.log, band.py, band.log, band.err, fastband.py, fast1.log, fast1.err, fast2.log, fast2.err, fast3.log, fast3.err, samcalc_v3_0.py, outbox.jsonl line 27  
Priority: high

**O35a | Cutoff extension**  
Status: Open / Diagnostic  
SAM arithmetic. Adding only K<p≤8K at j=21–25 changes quadratic passes from 1/5 to 5/5 and leaves the five maxima and arguments unchanged. All 105 extensions resolved without fallback.  
Artifacts: REPORT.md O34–35, extend.py, ext1.log, ext1.err, ext2.log, ext2.err, ext3.log, ext3.err, fastband.py, fast1.log, fast1.err, fast2.log, fast2.err, fast3.log, fast3.err, sensitivity.py, sensitivity.log, totals.py, totals.log, samcalc_v3_0.py, outbox.jsonl line 28  
Priority: highest

**O35b | Extended threshold equivalence**  
Status: Unconditional  
SAM arithmetic. The 8K comparison inherits O30 and O33 since adding nonnegative rounded terms reduces downward error. Independent passage on one unbounded selection remains open.  
Artifacts: REPORT.md O30,O33,O35, outbox.jsonl line 28  
Priority: highest
