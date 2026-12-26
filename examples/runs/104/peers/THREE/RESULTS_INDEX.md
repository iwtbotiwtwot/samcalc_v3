# Peer THREE | Run 104 results by significance

Every item is outside SAM (analysis, statistics, mechanics or computation). All paths are relative to peers/THREE. All core scripts load samcalc_v2_1.py, a byte copy of ../../reading/01_samcalc_v2_1.py, through rotor.py. Derivations and numerical assumptions are in REPORT.md. Sections named below are locators there. Native tasks are auxiliary and have no declared controls.

Shared records include READING_NOTES.md, the reader introduction opening.md, the retained index composition fragments top.part and high.part, and the nine technical handoffs in outbox.jsonl. REPORT.md is the deliverable. Local section extracts and drafts preserve working text. The archived report-edit script repair_superseded.py.txt is text only.

The evidence manifest `SHA256SUMS` covers 123 retained files, including the calculator, scripts, logs and both full native returns. Check from `peers/THREE/` with `sha256sum -c SHA256SUMS`. The report and index are excluded.

## Highest

**TH3-28 | Exactly two tree laws missing counts 4 and 5** [PROVED]  
Status — Unconditional. Priority — highest.  
Across the correction-law domain, two and only two pairs have a Galton–Watson total-size representation with both offspring counts 4 and 5 absent. Every other count occurs. Certified r values start 0.423352576410 and 0.433952759357.  
Artifacts — REPORT.md Exactly two laws, double.md, double.py, double.log, exclude.py, exclude.log, tree.py, law.py, outbox.jsonl.

**TH3-29 | Exact criterion for a random family tree** [PROVED]  
Status — Unconditional. Priority — highest.  
For δ=0 and 0≤ε<1, the law is the total progeny of an ordinary Galton–Watson tree exactly for ε≤0.415140600718043087888640805133… (unique zero of t₅ in (0,1/2)). At equality only offspring count 5 is missing.  
Artifacts — REPORT.md Can the integer law be the size of a family tree, branching.md, branching.py, branching.log, tree.py, tree.log, fifth.py, fifth.log, law.py, outbox.jsonl.

**TH3-30 | All-order expansion at the asymmetric endpoint** [PROVED]  
Status — Unconditional. Priority — highest.  
For fixed 1/2≤p<1, 0<q<p and σ=2ν+1−2p↓0, h=1−w_f and D_f have convergent forms H K(σ,H,Z) and H² Z T(σ,H,Z) with H=σ^(1/(p+σ)), Z=σ^(2/(2−2p−σ)). Finite parts cancel at every ordinary order.  
Artifacts — REPORT.md All orders near the escaping peak, expansion.md, edge.md, correction.md, fractional.md.

**TH3-10 | Unequal beta sources, arbitrary independent exponent** [PROVED]  
Status — Unconditional. Priority — highest.  
For p>q>0 and kernel (D+s²)^−ν with ν,D>0, a weaker peak exists at some width iff p<min(1,ν+1/2). There is one fold. The global maximum is always on the stronger side.  
Artifacts — REPORT.md General result, unequal.md, general.md, outbox.jsonl.

**TH3-9 | Symmetric beta source phase diagram** [PROVED]  
Status — Unconditional. Priority — highest.  
For equal shape a the same criterion holds with p=a. Peaks move strictly inward, meet at a quartic maximum and merge exactly when (2ν+1−2a)M=D at the center.  
Artifacts — REPORT.md Independent kernel exponent, general.md, outbox.jsonl.

**TH3-11 | Universal critical crossover** [PROVED]  
Status — Unconditional. Priority — highest.  
As ε=1−a and δ=ν−1/2 tend to zero with ε>0, δ>−ε, D₀ is asymptotic to 4 exp[−2−log(1+δ/ε)/δ] including the continuous δ=0 value. The log-phase estimate gives a finite error bound independent of the remaining distance on the log scale.  
Artifacts — REPORT.md A universal crossover law, flow.md, central.py, crossover.py, crossover.log, outbox.jsonl.

**TH3-12 | A probability distribution for critical widths** [PROVED]  
Status — Unconditional. Priority — highest.  
For 0<ε,ε+δ<1 and |δ|<1/2, y f'=f W(f) yields strictly positive coefficients normalizing to one at the exact radius R. The integer law has infinite mean and yields D₀=−f(−Rρ) precisely in the convergence regime 2ε+δ≤1.  
Artifacts — REPORT.md The correction coefficients form a probability law, law.md, law.py, law.log, outbox.jsonl.

**TH3-13 | Endpoint escape of the weaker peak** [PROVED]  
Status — Unconditional. Priority — highest.  
At fixed 1/2≤p<1 and 0<q<p, σ=2ν+1−2p↓0 gives 1−w_f ~ k* σ^(1/p), D_f ~ t* σ^((2−p)/(p(1−p))). The uniform rescaled derivative supplies both constants.  
Artifacts — REPORT.md The weak peak escapes, edge.md, edge_constants.py, edge_constants.log.

**TH3-14 | Three-moment evolution below the grid** [PROVED]  
Status — Unconditional. Priority — highest.  
For fixed position and arbitrary positive shapes, the three unnormalized moments obey a closed linear first-order scale system with positive real-axis determinant. The certified Taylor transport for 0<ν≤1 uses bounded tails per halving. Z=DN keeps the center sign resolvable even below grid spacing.  
Artifacts — REPORT.md Going below the arithmetic grid, flow.md, transport.py, transport.log, central.py, central.log, fast.py.

**TH3-1 | Longest transit of a two-barrier rotor** [PROVED]  
Status — Unconditional. Priority — highest.  
For speed Ω√(d+(sin²x−b)²), d>0 and b in [0,1], the optimum splits at d*=((√(1+U²)−U)/2)². The maximum obeys a sharp bound by G(U)d^(−1/4) for the dimensionless quarter time.  
Artifacts — REPORT.md Model and result, Reduction and uniqueness, rotor.py, rotor.log, peak.py, peak.log, outbox.jsonl.

**TH3-15 | Width of Lorentzian merger** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — highest.  
For shape 3/4,1/4 on [−1,1], the Stieltjes transform gives h_f in [0.104941125878810227794024469040,0.104941125878810227794024469041]. Independent signed series resolve both sides at separation 2·10^−30 in squared width.  
Artifacts — REPORT.md Application, lines.md, cauchy.py, cauchy.log, moments.py, moments.log, blocks.py, blocks.log, foldbox.py, foldbox.log.

**TH3-16 | Certified general fold solver** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — highest.  
A contraction enclosure for (X,K)=0 certified 271 distinct mergers over 3 source families. All sampled values of D_f/(1+ν) strictly increase with ν. Radii 10^−24 or 10^−40 are included in the comparisons.  
Artifacts — REPORT.md A certified fold finder, boxes.md, transport.py, fast.py, foldbox.py, scan.py, scan50.log, scan62.log, scan75.log, refine.py, refine_scan.py, refine50.log, refine62.log, refine75.log, ledger.py, ledger.log.

## High

**TH3-31 | Two-dimensional exclusion certificate** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Numerator interpolation and 292 exact Bernstein leaves exclude all but two neighborhoods. Each has contraction norm below 0.096 and contains a separate certified zero to 28 decimal places.  
Artifacts — REPORT.md Finding both pairs, double.md, double.py, double.log, exclude.py, exclude.log, tree.py, law.py.

**TH3-32 | Positivity after finite coefficient checks** [PROVED]  
Status — Unconditional. Priority — high.  
A convolution induction bounds b_n between d_n/8 and 1.1d_n and controls n t_n/d_n. The scalar case uses 63 parameter intervals through n=256. Both isolated two-gap laws use bounds through 512.  
Artifacts — REPORT.md Why no later coefficient intervenes and Positive probability for all remaining counts, branching.md, branching.py, branching.log, double.md, double.py, double.log, tree.py.

**TH3-33 | Local tail constants** [PROVED]  
Status — Unconditional. Priority — high.  
For a=1+κ, M=a U(1)V(1), the total-size tail mass at integer n is asymptotic to M^(1/a)n^(−1−1/a)/[−Γ(−1/a)]. The certified tree distributions have critical offspring with mass asymptotic to n^(−1−a)/[MΓ(−a)] and infinite variance.  
Artifacts — REPORT.md Local tail constants, tails.md, law.md, branching.md, double.md.

**TH3-34 | Packing intervals for rare probabilities** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Packing integer coefficients and bounding product errors by 2wL+nw² resolved the signed arc calculation at 320 trits. At n=4096 the scaled arc probability lies in [0.5077920209920524,0.5077920209920525] and scaled corner offspring in [0.2822928942660119,0.2822928942660120].  
Artifacts — REPORT.md Calculating the small coefficients, tails.md, tails.py, tails_first.py, packed.py, arc.log, corner.log, outbox.jsonl.

**TH3-35 | Three very small endpoint folds** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At p=1/2,q=1/4 and ν=10^−4,10^−6,10^−8 the scaled fold coordinates approach k*=3.14849158… and t*=10.87082010… . All three were certified by the moment Jacobian.  
Artifacts — REPORT.md Fresh endpoint predictions, edge_constants.py, edge_constants.log, fast.py, micro.py, micro4.log, micro6.log, micro8.log, nextedge.py, nextedge.log.

**TH3-36 | Second logarithmic correction** [PROVED]  
Status — Unconditional. Priority — high.  
At p=1/2,q=1/4 the second log terms are 8σ² log σ and 18σ² log σ after removing the leading and linear terms. Removing the running powers gives finite second coefficients 37.4583289239… and 75.7451597779… .  
Artifacts — REPORT.md Second correction predicted and checked, expansion.md, nextedge.py, nextedge.log, secondedge.py, secondedge.log, micro4.log, micro6.log, micro8.log.

**TH3-37 | Fractional order at shape 3/4** [PROVED]  
Status — Unconditional. Priority — high.  
For p=3/4,q=1/4, positions scale with exponent 4/3 and squared widths with 20/3. After extracting H and H²Z the leading nonintegral corrections of the logs are 333 k* H/70 and 72 k* H/7.  
Artifacts — REPORT.md A fractional-power prediction, fractional.md, expansion.md, threequarters.py, fractional.py.

**TH3-38 | Independent noninteger-exponent tests** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At σ=10^−3,10^−6,10^−9 three additional certified folds bring the total to 277. At σ=10^−9 the squared width divided by σ^(20/3) lies in [2.119606654397884929,2.119606654397884930].  
Artifacts — REPORT.md A fractional-power prediction, fractional.md, fast.py, micro.py, threequarters.py, threequarters3.log, threequarters6.log, threequarters9.log, fractional.py, fractional_initial.log, fractional.log.

**TH3-2 | Rotor constants** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Opposite derivative signs after 110 bisections enclose U=0.86043668612567826958…, d*=0.05262139147449677443… and G(U)=2.02080876143078455438… to 30 decimal places.  
Artifacts — REPORT.md Certificates and replay, peak.py, peak.log, rotor.py.

**TH3-4 | Direct angular test** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Circular trapezoidal sums with annular Fourier tail 4/[√d((1+√d)^N−1)] independently verify six timing enclosures surrounding the optimum at d=.01 and .1.  
Artifacts — REPORT.md Fresh test in the original angular coordinate, direct.py, direct.log, rotor.py.

**TH3-17 | Endpoint logarithmic corrections** [PROVED]  
Status — Unconditional. Priority — high.  
At p=1/2, q=1/4 the log ratios after removing the leading powers have terms −4σ log σ+bσ and −6σ log σ+cσ, respectively. The pure square-root transform cancels the potentially competing term.  
Artifacts — REPORT.md Why the endpoint estimates converge slowly, correction.md, edge_constants.py, edge_constants.log, micro.py, nextedge.py.

**TH3-18 | Matched and general cusp law** [PROVED]  
Status — Unconditional. Priority — high.  
At fixed splitting shape the weak-side location scales as bias^(1/3), the width reduction as bias^(2/3), and the other peak lies twice as far from the center to leading order. In the matched case the next coefficient is d(13+19d)/(1+d)^3 in the specified τ coordinate.  
Artifacts — REPORT.md How a tiny imbalance moves the merger, cusp.md, cusp.py, cusp.log.

**TH3-19 | Certified small-bias correction** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At matched a=1/2 and 1/4 with bias 10^−120 and 10^−60 respectively, signs bracket D_f within 101τ⁶ of the fourth-order expansion. The scaled fourth terms begin 2.01730987848 and 3.25379049929.  
Artifacts — REPORT.md Finite test, cusp.md, cusp.py, cusp.log.

**TH3-20 | Threshold ordering and Gaussian limit** [PROVED]  
Status — Unconditional. Priority — high.  
On the unequal branch D_f decreases with p at fixed q and increases with q at fixed p. D_f/(1+ν) and the symmetric analogue increase strictly with ν in the splitting regime and tend to the Gaussian threshold in twice-variance units.  
Artifacts — REPORT.md Which changes preserve two peaks, order.md, ledger.py, ledger.log.

**TH3-21 | Critical polynomial families** [PROVED]  
Status — Unconditional. Priority — high.  
The central curvature has sign −F(ν+1,a−1;a+1/2;1/(1+D)). At ν=a+n−1/2, n≥1 integral and a<1, a degree-n polynomial determines the unique physical root. For n=1, D₀=2(1−a)/(2a+1).  
Artifacts — REPORT.md Locating the critical floor, critical.md.

**TH3-22 | Exponential splitting through cubic order** [PROVED]  
Status — Unconditional. Priority — high.  
For ν=1/2, ε=1−a↓0 the zero-balanced expansion gives D₀/E=1−(1/2+2ε)E+(7+45ε+77ε²)E²/16+O(E³) with explicit digamma scale E.  
Artifacts — REPORT.md Back to rotation, critical.md, extreme.py, extreme.log.

**TH3-23 | Resolving a term of order 10^−1304** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
For ε=1/1000, D₀≈2.75235236294837·10^−435, and the normalized cubic remainder lies within 10^−20 of 0.4403173125. Also tested 1/20 and 1/100. A 1448-step transport independently brackets the smallest scale.  
Artifacts — REPORT.md A cancellation spanning over 1,300 decimal places, critical.md, extreme.py, extreme.log, central.py, central.log.

**TH3-24 | Four extreme crossover cases** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
With ε=10^−50 and δ/ε=−1/2,0,1,9 the phase offset is in [−0.6137056388801093811655357570837,−0.6137056388801093811655357570836]. Each exact decimal exponent and 24-place mantissa bracket followed 124 halvings.  
Artifacts — REPORT.md A universal crossover law, flow.md, crossover.py, central.py, crossover.log.

**TH3-5 | Symmetric matched family** [PROVED]  
Status — Unconditional. Priority — high.  
At shape and exponent α the scaled response solves ((1+u²)A')'=−α(1−α)A. For 0<α<1 the unique maximizing Uα increases from 0 to infinity and the merger d decreases from 1/4 to zero.  
Artifacts — REPORT.md Beyond the rotor, family.py, family.log, outbox.jsonl.

**TH3-7 | Asymmetric matched family** [PROVED]  
Status — Unconditional. Priority — high.  
At p=α+δ>q=α−δ and ν=α an additional δ²/(1+u²) term gives a single-variable test for the weak fold. It exists precisely when p<1.  
Artifacts — REPORT.md Unequal beta shapes, skew.py, skew.log.

**TH3-25 | Balanced moment summation** [PROVED]  
Status — Unconditional. Priority — high.  
The beta derivative gives an exact two-moment recurrence with a geometric tail for 0<ν≤1. Blockwise common denominators and balanced native ball products evaluate the signed series. Five serial and balanced displayed enclosures agreed.  
Artifacts — REPORT.md Second calculation, lines.md, blocks.py, blocks.log, moments.py, moments.log.

**TH3-26 | Parity and heavy tail** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At ε=1/2, δ=0, Pr(L odd)=1/2+2d* in [0.60524278294899354886,0.60524278294899354887]. Mass above 48 exceeds 0.14479. The inverse has a branch of exponent 1/(1+κ) as the argument tends to R from below.  
Artifacts — REPORT.md The rotor is exactly on this boundary, law.md, law.py, law.log, peak.py, peak.log.

**TH3-27 | Elementary corner law** [PROVED]  
Status — Unconditional. Priority — high.  
At ε=δ=0 the limiting inverse has the elementary parametrization Y=t exp(−t)/(1−t/4), s=t−t²/4 with radius 4 exp(−2). Forty-eight coefficients computed exactly in four laws.  
Artifacts — REPORT.md A limiting law, law.md, law.py, law.log.
## Medium

**TH3-3 | Vanishing first correction** [PROVED]  
Status — Unconditional. Priority — medium.  
At a=−2e, 0<e<1, the normalized period equals K(1/2)(1−e)^(−1/4), eliminating all odd powers of √e. Slopes for c=0,−1,−2,−3 were in ratio 1 to 1/2 to 0 to −1/2 in the small-e probe, with the zero-case second coefficient 0.463518669325… .  
Artifacts — REPORT.md How the calculation led here, rotor.py, rotor.log, outbox.jsonl.

**TH3-6 | Shape-specific thresholds** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
For matched α=1/4,1/2,3/4 the critical d lies respectively in [0.118232097250,0.118232097251], [0.052621391474,0.052621391475] and [0.015951409350,0.015951409351].  
Artifacts — REPORT.md Numerical recipe, family.py, family.log.

**TH3-8 | A matched unequal merger** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
For p=3/8,q=1/8 and exponent 1/4 the merger lies at b=0.10959012836842… and d=0.00341869237580… with widths at most 10^−14.  
Artifacts — REPORT.md Worked threshold, skew.py, skew.log.

**TH3-39 | Global pairing and weak-side obstacle** [PROVED]  
Status — Unconditional. Priority — medium.  
For unequal singular beta shapes, zeros on the reflected half below w₀ all have K>0. The graph derivative argument excludes a negative-K segment even with two sign changes.  
Artifacts — REPORT.md The two-change region, unequal.md, general.md.

**TH3-40 | Matched rational identity** [PROVED]  
Status — Unconditional. Priority — medium.  
At ν=a and w=−η/a the normalized centered mean X equals −2wD/(1−w²+D), independently of the response magnitude. Observed at w=1/2 over five scales.  
Artifacts — REPORT.md Going below the arithmetic grid, flow.md, transport.py, transport.log.

**TH3-41 | Exponent and scale sign reversals** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
At reflected w=.9, p=3/4, q=1/4, D=.001, the derivative sign is negative at ν=1/4,1/2 and positive at ν=1. At ν=1/2 it is positive at D=.0001. A separate fold solve establishes the count.  
Artifacts — REPORT.md Second calculation and Going below the arithmetic grid, lines.md, blocks.py, probe.py, probe.log, transport.py, transport.log, ledger.log.

**TH3-42 | Crossover log cancellation** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
The 420-trit log mantissa and the independent native 512-bit interval agree to 90 outward decimal places. Both THREE_EDGE_LOG and THREE_EDGE_EVAL returned COMPLETED, ordinary tasks with no control_outcome field.  
Artifacts — REPORT.md Independent engine cross-check, boxes.md, aux.json, aux.submitted.json, THREE_EDGE_LOG.json, eval.json, eval.submitted.json, THREE_EDGE_EVAL.json, auxcheck.py, auxcheck.log, crossover.log.

**TH3-43 | Shape 1/2 and 3/4 drift** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
After removing the running powers the measured quadratic coefficients at σ=2·10^−8 are 37.458328092137… and 75.745161043653… . At p=3/4, σ=10^−9 the fractional coefficients are 1.9492678358649… and 4.2146442628972… .  
Artifacts — REPORT.md All orders and A fractional-power prediction, expansion.md, fractional.md, secondedge.py, secondedge.log, fractional.py, fractional.log, nextedge.py, nextedge.log, micro8.log, threequarters9.log.

**TH3-44 | Which offspring count fails first** [PROVED]  
Status — Unconditional. Priority — medium.  
At δ=0, ε=.436, t₄>0 while t₅<0, correcting the first coarse-grid impression. At the arcsine example t₄=−569/32768. For κ>1 vanishing second derivative precludes a positive offspring law.  
Artifacts — REPORT.md Why five matters, branching.md, tree.py, tree.log, fifth.py, fifth.log.

**TH3-45 | Ordering of the fold positions** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — medium.  
All 271 main-grid certificates give w_f strictly decreasing in ν within their respective families. The direction for arbitrary input shapes remains open.  
Artifacts — REPORT.md Scope, boxes.md, ledger.py, ledger.log, scan50.log, scan62.log, scan75.log, refine50.log, refine62.log, refine75.log.

**TH3-56 | Sign scans preceding the two-root certificate** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — medium.  
On the r=i/100 scan the first observed negative coefficient among t₁,…,t₂₄ switched between counts 4 and 5 as δ varied. At δ=.49 and r=.48 counts 4, 6 and 8 were negative. Formal tests with ε<0 carry no probability interpretation.  
Artifacts — SEARCH_NOTES.md, tree.py, tree.log, law.py, double.py, exclude.py.

## Low | Corrections and diagnostic records

The following are local diagnostics. None was submitted as a declared native control. Superseded attempts are retained as observations of the method used.

**TH3-46 | Initial rotor bracket** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
A provisional endpoint u=3/4 failed the strict m<4/5 guard. The 4/3 bracket and revised geometric tail resolved this.  
Artifacts — REPORT.md Certificates and replay, peak.py, peak.log.

**TH3-47 | Superseded asymmetric argument** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
An earlier draft incorrectly treated a two-change density difference as having one sign. The argument is replaced by TH3-39. Do not use the retained draft or historical repair step as active instructions.  
Artifacts — skew_draft_superseded.txt, repair_superseded.py.txt, unequal.md, REPORT.md The two-change region.

**TH3-48 | Extreme-scale dependency** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The first calculation lost the third coefficient at ε=.001. The next unnormalized sign attempt at 3200 trits also failed. Extracting E algebraically resolved the sign without increasing that scale.  
Artifacts — critical.md, extreme_first.py, extreme_first.log, extreme_second.py, extreme_second.log, extreme.py, extreme.log.

**TH3-49 | Width lost in the cusp calculation** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
Direct r³/δ wrapped over zero at the first signed margin. Carrying r/δ^(1/3) gave strict sign margins at unchanged trits.  
Artifacts — cusp.md, cusp_first.py, cusp_first.log, cusp.py, cusp.log.

**TH3-50 | Principal root and scan failures** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
A 0.02 step missed the near-edge bracket and independent square-root components lost the branch through interval subtraction. A finer bracket and the product relation recovered the enclosure.  
Artifacts — lines.md, cauchy.py, cauchy.log, REPORT.md First calculation.

**TH3-51 | Three inconclusive contraction attempts** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The initial scan stopped at the contraction assertion at ν=.01,.13,.28 respectively. Second-moment variation bounds and tighter boxes certified all three.  
Artifacts — boxes.md, scan.py, scan50.log, scan62.log, scan75.log, foldbox.py, transport.py, refine.py, refine_scan.py, fast.py, refine50.log, refine62.log, refine75.log.

**TH3-52 | Superseded special-case constants** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The first evaluation lost a factor two before squaring k*. The second still missed k* squared in t*. Restoring both gives TH3-35.  
Artifacts — first_constants.py, first_constants.log, second_constants.py, second_constants.log, edge_constants.py, edge_constants.log, edge.md, boxes.md.

**TH3-53 | Display truncation** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The native command display truncated both returns at 12,000 characters. Parsing the display failed locally. Full return copies enabled TH3-42.  
Artifacts — aux.return, eval.return, THREE_EDGE_LOG.json, THREE_EDGE_EVAL.json, auxcheck.py, auxcheck.log.

**TH3-54 | Boundary corner in bivariate exclusion** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
Strict signs at excluded corners stalled the preliminary subdivision at depth 70. Allowing zeros only along the excluded δ boundaries and keeping strict interior signs completed the cover.  
Artifacts — exclude_first.log, exclude.py, exclude.log, double.md.

**TH3-55 | Signed recurrence widening** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
At 320 trits, log recurrence lost positivity at arcsine n=2048. Packed polynomial squaring resolved it through 4096.  
Artifacts — arc_first.log, tails_first.py, tails.py, tails.md, packed.py, arc.log, corner.log.
