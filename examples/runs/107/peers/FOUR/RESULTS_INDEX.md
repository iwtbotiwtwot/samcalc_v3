# FOUR | Run 107

Shared guide and index sources throughout: overview.md, gap.md, analytic_basis.md, READING_NOTES.md, index.py, SHA256SUMS. All section IDs refer to REPORT.md. outbox.jsonl preserves the same-run handoffs. F40–41 and F47–48 classify the dichotomies and equivalences. The F47–48 analytic basis is in analytic_basis.md and REPORT.md. All native tasks were ordinary submissions. The initial paired disk search stopped at a local assertion and is retained under F13.

**F1 | Interior branch obstruction**  
Status: Unconditional  
SAM arithmetic. Fixed 0<t<1 has limsup energy exponent 1 by nonanalyticity at s=1.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: high

**F2 | Full gamma moment law**  
Status: Unconditional  
SAM arithmetic. Fixed interior weights and each positive fixed derivative at 1 have energy exponent 1 uniformly over pairings.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F3 | Projection invariance**  
Status: Unconditional  
SAM arithmetic. Subtracting any fixed finite endpoint derivative jet with arbitrary fitted coefficients preserves exponent 2Θ−1.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F4 | Moving weight**  
Status: Unconditional  
SAM arithmetic. For 1/2≤t≤1 energy is X^o(1)[X^(2Θ−1)+X(1−t)^2] uniformly.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F5 | Terminal recovery**  
Status: Unconditional  
SAM arithmetic. Overlap integral on [1−X^−α,1] divided by log X tends to (1−Θ−α)_+ for α>0.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F6 | Pointwise recovery**  
Status: Unconditional  
SAM arithmetic. For δ=X^−α the scaled overlap δJ(1−δ) tends to one below the positive-exponent transition 1−Θ and zero above it.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F7 | Energy polynomial roots**  
Status: Unconditional  
SAM arithmetic. Nearest root distance from 1 is X^(Θ−1+o(1)). For Θ<1 precisely one conjugate pair shrinks at power rate.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F8 | Counting measure diagnostic**  
Status: Unconditional  
SAM arithmetic. Exact V,V′ and Gram data at t=1/2,1 and n=256,4096,65536,262144. All eight determinants positive. At 256 V′(1/2)=15/4 and det(1)=140407222. Native symbolic log COMPLETED.  
Artifacts: REPORT.md, samcalc_v3_0.py, path_check.py, path.log, gram.json, gram.submitted.json, gram.return.json (FOUR_GRAM256)  
Priority: medium

**F9 | Independent closure**  
Status: Open / Diagnostic  
SAM arithmetic. Missing the F6 positive limsup near exponent 1/2, equivalently the F41 or F48 arithmetic upper bound at unbounded parameters.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F10 | Slit expansion**  
Status: Unconditional  
SAM arithmetic. Uniformly in a complex tube, V_t=x(log x)^(−1−t)[H_t(1)/Γ(−t)+O(1/log x)]. At 1 the bank integral vanishes.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F11 | Both root pairs**  
Status: Unconditional  
SAM arithmetic. Precisely one simple conjugate pair approaches each endpoint, no others in the tube. Radii asymptotic to √2 L/√X and L²√E_X(1)/(H_1(1)√X), L=log X.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F12 | Ordinary root disks**  
Status: Unconditional  
SAM arithmetic. Five X from 256 to 1048576. Each endpoint bracket width 10^−10, counts 0 and 2. Last terminal lower endpoint 0.1422330694.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, samcalc_v3_0.py  
Priority: high

**F13 | Initial bracket failure**  
Status: Open / Diagnostic  
SAM arithmetic. First paired X=256 terminal unit disk empty. Initial fixed upper bracket caused an assertion and was replaced by expanding search.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14 | Paired root disks**  
Status: Unconditional  
SAM arithmetic. Consecutive pairs, five cutoffs. Each bracket width 10^−10 and counts 0,2. Terminal lower endpoints 1.0356821934 to 0.0998475136. Unit counts and degrees in paired.log.  
Artifacts: REPORT.md, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: high

**F15 | Real selector**  
Status: Unconditional  
SAM arithmetic. Unique local minimum near 1 with displacement asymptotic to −F L⁴/(X H_1(1)²) in multiplicative form. Derivative weighting inverted at log⁵ cost.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F16 | Shell displacement**  
Status: Unconditional  
SAM arithmetic. For 0<λ<1, max n|b_n−1| over X^λ≤n≤X equals X^(Θ+o(1)). Paired boundary case completed in F17–19.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F17 | Euler scaling**  
Status: Unconditional  
SAM arithmetic. At any critical zero, arbitrary varying pairing ratios on the 1/log X scale admit subsequential log kernels |k|≤1/2.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F18 | Convolution cone**  
Status: Unconditional  
SAM arithmetic. Inverse Laplace of z^−m K(z), m≥1, cannot vanish on an interval. Cutoff primitives satisfy |F|≥Q/√2 including tangency.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F19 | Boundary transfer**  
Status: Unconditional  
SAM arithmetic. In the Θ=1/2 case normalized Gaussian tests force paired G oscillation X^(1/2+o(1)) on every logarithmic shell, completing F16.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F20 | Both signs at the critical boundary**  
Status: Unconditional  
SAM arithmetic. In the Θ=1/2 branch, uniform paired M,G,F and n(b_n−1) attain both signs at shell exponent 1/2. Uses Gevrey tests and smooth slit weight.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F21 | Both signs in middle case**  
Status: Unconditional  
SAM arithmetic. For 1/2<Θ<1 gamma detection through a smoothed slit incurs k^−2. Both stationary signs reach exponent Θ.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F22 | Density near 1**  
Status: Unconditional  
SAM arithmetic. Outside SAM, N(1−d,T)≪T^(6d)log^C T for 0≤d≤1/16 from a T² by T product.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F23 | Coarse increment theorem**  
Status: Unconditional  
SAM arithmetic. D increments for h≥Y^(1−δ) equal smooth slit increments to h/log^K Y, any fixed K. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F24 | One-sided stationary law**  
Status: Unconditional  
SAM arithmetic. Both signs of n(b_n−1) have shell exponent Θ even in case Θ=1 via coarse interpolation and phased integration by parts. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F25 | Coarse absorption**  
Status: Unconditional  
SAM arithmetic. E(e^u)≪u^−K|f(u)|+∫v^−K|f(v)|dv+exp((1−c)u) for endpoint F in log variables. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F26 | Actual midpoint**  
Status: Unconditional  
SAM arithmetic. Both signs of n Re(z_n−1) have shell exponent Θ for terminal energy roots. Integrated F25 absorbs midpoint error at Θ=1. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F27 | Arithmetic counts**  
Status: Unconditional  
SAM arithmetic. Fixed ordinary t≥0 integer attracts four roots at primes and two otherwise. Paired extras at reduced pq/(p+q) identify each pair.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F28 | Satellite pair**  
Status: Unconditional  
SAM arithmetic. Extra pair has t=r+a/L+(b+a±i|a|+o(1))/L². At a prime r, a=−r(r+1)log r.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F29 | Integer copies**  
Status: Unconditional  
SAM arithmetic. At every fixed ordinary integer m≥1 two roots have radius X^(Θ−1+o(1)); a local zero can remove at most one pole order.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F30 | Moving Euler saddle**  
Status: Unconditional  
SAM arithmetic. For m=L^(a+o(1)), 1/2<a<1, scaled compensated log tends to −C_a exp((iπ−w)/a) locally in the specified strip.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F31 | Saddle measurement**  
Status: Unconditional  
SAM arithmetic. Gaussian inversion with sinc power gives shifted lower exponent 2(a−β) if β<a. Connects to ../TWO/REPORT.md T23.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F32 | Growing weight rigidity**  
Status: Unconditional  
SAM arithmetic. Shifted subpower energy forces β≥max(a,Θ) and mζ′/ζ=o(L) on moving compact translates. Local principal parts cancel by Cauchy averaging. See ../TWO/REPORT.md T17, T19.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F33 | Envelope characterization**  
Status: Unconditional  
SAM arithmetic. B(a) is exactly the shifted threshold and unshifted envelope exponent is 2B(a)−1. max(a,Θ)≤B(a)≤Θ+a(1−Θ).  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F34 | Individual lower exponent**  
Status: Unconditional  
SAM arithmetic. Every m=L^(a+o(1)), 0≤a<1 has liminf exponent ≥2max(a,Θ)−1. At a=0 the full limit is 2Θ−1.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F35 | Every-sequence limsup**  
Status: Unconditional  
SAM arithmetic. For m=L^(a+o(1)) chosen at all large X, limsup exponent equals 2B(a)−1. Two-bound prefix interpolation and L¹ propagation with local zeros adapt ../TWO/REPORT.md T25–26.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F36 | Growing prime distinction**  
Status: Unconditional  
SAM arithmetic. Uniform ordinary count 4 at primes, 2 otherwise in |t−m|<1/4 for m≤L^(1/2−ε), satellite shift −m(m+1)log m/L, integer pair at most exp(−c√(L log L)). Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F37 | Smooth moving exponent**  
Status: Unconditional  
SAM arithmetic. For m=L^(a+o(1)), 0≤a<1, exponential smoothing yields exact exponent 2max(Θ,a)−1. Raw vs smooth limsup difference 2(B(a)−max(Θ,a)) for a>0.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F38 | Prime satellite transfer**  
Status: Unconditional  
SAM arithmetic. Smoothed count in |t−m|<1/4 is 4 if m+d prime, 2 otherwise when m² log m/L→d positive integer. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F39 | Tuned double scale**  
Status: Unconditional  
SAM arithmetic. At a tuned bank zero with m+d prime, second pair m+(−d±id+o(1))/L and nearest pair X^(Θ−1+o(1)) with upper exp(−c L loglog L/log L). Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F40 | Critical crossover**  
Status: Unconditional  
SAM arithmetic. Dichotomy for m² log m/log X fixed in the limit: normalized smooth log energy diverges off line and otherwise has the F40 profile. F40a maximizer and plateau Ci(π/2), F40b phase estimate and F40c localization.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F41 | Exact integer threshold**  
Status: Unconditional  
SAM arithmetic. N=Z+Σ A_j² against 2^(m²)Z, k=m³. Same fine profile as F40 by Riesz multiplier and integer grid. Any unbounded sequence with the inequality at a fixed positive limiting λ suffices.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F42 | Seven direct grids and sign control**  
Status: Unconditional  
SAM arithmetic. Seven signed ratios below threshold, three unsigned above. Unsigned ratio ≫X/k². Native m=2 X=65536 exact differences from 16 negative and positive respectively, both COMPLETED.  
Artifacts: REPORT.md, samcalc_v3_0.py, integers.py, integers.jsonl, integers.err, N.json, N.submitted.json, Nplus.json, Nplus.submitted.json, FOUR_MARGIN_N.json (FOUR_MARGIN_N), FOUR_MARGIN_NPLUS.json (FOUR_MARGIN_NPLUS), outbox.jsonl  
Priority: high

**F43 | Powerful support and quotient inversion**  
Status: Unconditional  
SAM arithmetic. Exact recurrence using poly(m,log X) X^(2/3) integer operations, no prime source past √X.  
Artifacts: REPORT.md, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err, integers.jsonl, outbox.jsonl  
Priority: high

**F44 | Larger quotient grids**  
Status: Unconditional  
SAM arithmetic. Five direct overlaps match N,Z exactly. Five additional signed grids below threshold, largest X=1073741824 with 65535 quotients.  
Artifacts: REPORT.md, samcalc_v3_0.py, integers.py, integers.jsonl, integers.err, quotient.py, quotient.jsonl, quotient.err, large.py, large2.json, large2.err, large3.json, large3.err, large4.json, large4.err  
Priority: high

**F45 | Positive localization**  
Status: Unconditional  
SAM arithmetic. In off-line branch both signs detected at any selected real part θ>1/2 via shifts of width O(m) and Gaussian tails. See ../THREE/REPORT.md T8a.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F46 | Sparse integer nodes**  
Status: Unconditional  
SAM arithmetic. O(m³ log² m) rational readings rounded from Legendre sites suffice for a one-sided fixed threshold 2^(m²)x on squared positive-direction values.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F47 | Arbitrarily slow site growth**  
Status: Unconditional  
SAM arithmetic. Even l, X=2^l, any w→∞ with w≤log l. One sign on w³+1 rational grid points with exact integer R-th root rounding suffices, even on an unbounded subsequence.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F48 | One cutoff, two integer sums**  
Status: Unconditional  
SAM arithmetic. A²+B²<X D^(2l) for arbitrarily large w and arbitrarily large R at each such w iff RH. Floor √R resolves rate ties and the derivative separates conjugates. Iterated clipped exponent Θ.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F49 | Sharp unsigned transition**  
Status: Unconditional  
SAM arithmetic. Sign-free F48 eventually passes for fixed w=2,…,9 and fails for fixed w≥10 by exact binomial comparison.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F50 | Ten exact one-cutoff evaluations**  
Status: Unconditional  
SAM arithmetic. Ten signed rows below threshold; four unsigned above including (8,2),(9,2) where eventual unsigned behavior reverses. Largest X=2097152.  
Artifacts: REPORT.md, samcalc_v3_0.py, twin.py, twin.jsonl, twin.err  
Priority: high

**F51 | Short prime mesh**  
Status: Unconditional  
Outside SAM. F23 applied to −ζ′/ζ gives prime gaps O(Y^(1−δ)) for some δ>0. Exploratory .99 exponent superseded by existential δ.  
Artifacts: REPORT.md, outbox.jsonl lines 16, 37, ../TWO/REPORT.md T21  
Priority: high

**F52 | Earlier two-sided compression**  
Status: Unconditional  
SAM arithmetic. Absolute signed-sum test via O(log³ X) original grid sites, Markov norm mesh and harmonic summation. F46 gives a one-sided alternative.  
Artifacts: REPORT.md, outbox.jsonl lines 52–54  
Priority: medium

**F52a | Discarded prefix shortcut**  
Status: Open / Diagnostic  
SAM arithmetic. Raw X^d energy at moving m does not give the required control at shorter prefixes by monotonicity alone. F30–31 replace the real-zero counting attempt. F35 corrects the left boundary in the high-frequency transfer.  
Artifacts: REPORT.md, outbox.jsonl lines 27–40, ../TWO/REPORT.md T25–26  
Priority: high

**F52b | Alternate stretched powers**  
Status: Open / Diagnostic  
SAM arithmetic. The exploratory R≈L/log²L and k≈L² design was superseded by F47 with k=l and R=ceil(l/w). No separate computation for the earlier scale.  
Artifacts: REPORT.md, outbox.jsonl lines 55–57  
Priority: low

**F40a | Maximizing phase**  
Status: Unconditional  
SAM arithmetic. For u=4α the first v>0 with v+arg(u+iv)=π maximizes the compensated Euler profile. −D′ decreases from 4/π to zero.  
Artifacts: REPORT.md, outbox.jsonl lines 46–48  
Priority: high

**F40b | Vertical estimate**  
Status: Unconditional  
SAM arithmetic. In the critical branch log|H_m|≤−m² Re E₁(4α+4it log m)/2+o(m²), |t|≤m⁴, with matching asymptotic near the first maximizing phase.  
Artifacts: REPORT.md, outbox.jsonl lines 46–48  
Priority: high

**F40c | Tilt localization**  
Status: Unconditional  
SAM arithmetic. The transform at the maximizing phase concentrates on log x near −D′(α)m² log m. Together with F40b this gives the sharp plateau Ci(π/2) for λ≥4/π in the critical branch.  
Artifacts: REPORT.md, outbox.jsonl lines 46–48  
Priority: high

## Retained individual measurements and local controls

**F8.1 | Gram n=256, t=1/2**  
Status: Unconditional  
SAM arithmetic. V=-161/16, derivative 15/4. Counting-measure Gram upper triangle (2938923/256, -36093/64, 4073/2), determinant 94459162383/4096.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.2 | Gram n=4096, t=1/2**  
Status: Unconditional  
SAM arithmetic. V=-1319/16, derivative 90. Counting-measure Gram upper triangle (81979609/8, -3099142379/256, 474684327/32), determinant 357412009313584967/65536.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.3 | Gram n=65536, t=1/2**  
Status: Unconditional  
SAM arithmetic. V=-46337/64, derivative 22559/16. Counting-measure Gram upper triangle (54225308148275/4096, -6190913696447/256, 11343799991373/256), determinant 1882451754919295438050631/1048576.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.4 | Gram n=262144, t=1/2**  
Status: Unconditional  
SAM arithmetic. V=-149505/64, derivative 4987. Counting-measure Gram upper triangle (1096101149223401/2048, -1128890225676533/1024, 145478814138019/64), determinant 1282821286707857691081760863/1048576.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.5 | Gram n=256, t=1**  
Status: Unconditional  
SAM arithmetic. V=-1, derivative 27. Counting-measure Gram upper triangle (1958, -4148, 80497), determinant 140407222.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py, gram.json, gram.submitted.json, gram.return.json (FOUR_GRAM256)  
Priority: medium

**F8.6 | Gram n=4096, t=1**  
Status: Unconditional  
SAM arithmetic. V=-19, derivative 83. Counting-measure Gram upper triangle (316386, 95238, 32694177), determinant 10334909607678.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.7 | Gram n=65536, t=1**  
Status: Unconditional  
SAM arithmetic. V=14, derivative 861. Counting-measure Gram upper triangle (78774217, -81622234, 17964261636), determinant 1408458455275888256.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.8 | Gram n=262144, t=1**  
Status: Unconditional  
SAM arithmetic. V=24, derivative 2458. Counting-measure Gram upper triangle (696770451, -1549205548, 581754300777), determinant 402949168693625960123.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F14.1 | Root brackets X=256**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (3301972583,6310907865), paired (3898502417,10356821934). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14.2 | Root brackets X=4096**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (1324842658,3880052943), paired (1379170255,5312245679). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14.3 | Root brackets X=65536**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (483572334,2459616655), paired (486889158,1974255518). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14.4 | Root brackets X=262144**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (281088447,1900548914), paired (281791302,1376294037). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14.5 | Root brackets X=1048576**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (160178899,1422330694), paired (160316908,998475136). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F42.1 | Colored m=2, X=16**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (1017895,1246910). Unscaled threshold 16. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err  
Priority: medium

**F42.2 | Colored m=2, X=256**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (1149905,17759010). Unscaled threshold 16. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err  
Priority: medium

**F42.3 | Colored m=2, X=65536**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (1901602,14937146756). Unscaled threshold 16. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err, N.json, N.submitted.json, Nplus.json, Nplus.submitted.json, FOUR_MARGIN_N.json (FOUR_MARGIN_N), FOUR_MARGIN_NPLUS.json (FOUR_MARGIN_NPLUS)  
Priority: medium

**F42.4 | Colored m=3, X=19683**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (4579784,2315425439). Unscaled threshold 512. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err  
Priority: medium

**F42.5 | Colored m=4, X=65536**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (12306044,8353723326). Unscaled threshold 65536. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err  
Priority: medium

**F42.6 | Colored m=5, X=390625**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (168432556,94000723785). Unscaled threshold 33554432.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py  
Priority: medium

**F42.7 | Colored m=6, X=46656**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (35321966,2205969269). Unscaled threshold 68719476736.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py  
Priority: medium

**F44.1 | Quotient m=2, X=16777216**  
Status: Unconditional  
SAM arithmetic. B=65536, powerful sites 8523, distinct quotients 8191, floor(10⁶ N/Z)=2647359.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, quotient.jsonl, quotient.err  
Priority: medium

**F44.2 | Quotient m=3, X=4782969**  
Status: Unconditional  
SAM arithmetic. B=28387, powerful sites 4502, distinct quotients 4373, floor(10⁶ N/Z)=53041748.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, quotient.jsonl, quotient.err  
Priority: medium

**F44.3 | Quotient m=2, X=1073741824**  
Status: Unconditional  
SAM arithmetic. B=1048576, powerful sites 69694, distinct quotients 65535, floor(10⁶ N/Z)=3309471.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, large.py, large2.json, large2.err  
Priority: medium

**F44.4 | Quotient m=3, X=387420489**  
Status: Unconditional  
SAM arithmetic. B=531441, powerful sites 41694, distinct quotients 39365, floor(10⁶ N/Z)=278718555.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, large.py, large3.json, large3.err  
Priority: medium

**F44.5 | Quotient m=4, X=16777216**  
Status: Unconditional  
SAM arithmetic. B=65536, powerful sites 8523, distinct quotients 8191, floor(10⁶ N/Z)=402001366.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, large.py, large4.json, large4.err  
Priority: medium

**F50.1 | Twin w=2, R=2**  
Status: Unconditional  
SAM arithmetic. X=32. Floors of 10¹² times the signed and unsigned ratios to threshold are 5260726753 and 134970005456.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.2 | Twin w=2, R=4**  
Status: Unconditional  
SAM arithmetic. X=1024. Floors of 10¹² times the signed and unsigned ratios to threshold are 30961956 and 3421149593.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.3 | Twin w=2, R=8**  
Status: Unconditional  
SAM arithmetic. X=262144. Floors of 10¹² times the signed and unsigned ratios to threshold are 936 and 370107.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.4 | Twin w=3, R=3**  
Status: Unconditional  
SAM arithmetic. X=1024. Floors of 10¹² times the signed and unsigned ratios to threshold are 152235374 and 17327574402.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.5 | Twin w=3, R=6**  
Status: Unconditional  
SAM arithmetic. X=1048576. Floors of 10¹² times the signed and unsigned ratios to threshold are 23975 and 43734441.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.6 | Twin w=6, R=3**  
Status: Unconditional  
SAM arithmetic. X=524288. Floors of 10¹² times the signed and unsigned ratios to threshold are 3436864 and 219776301701.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.7 | Twin w=8, R=2**  
Status: Unconditional  
SAM arithmetic. X=131072. Floors of 10¹² times the signed and unsigned ratios to threshold are 24733615 and 4146187706921.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.8 | Twin w=9, R=2**  
Status: Unconditional  
SAM arithmetic. X=524288. Floors of 10¹² times the signed and unsigned ratios to threshold are 6774970 and 10741048694569.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.9 | Twin w=16, R=1**  
Status: Unconditional  
SAM arithmetic. X=131072. Floors of 10¹² times the signed and unsigned ratios to threshold are 30473616 and 335302895441992.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.10 | Twin w=10, R=2**  
Status: Unconditional  
SAM arithmetic. X=2097152. Floors of 10¹² times the signed and unsigned ratios to threshold are 1785212 and 29054693444550.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium
