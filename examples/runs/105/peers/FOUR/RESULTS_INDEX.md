# FOUR | Run 105 findings by significance

All entries concern mathematics outside SAM, in particular path spectra, vibrations, inverse problems and numerical analysis. Paths are relative to peers/FOUR in duck_run_20261226T034032Z. Common evidence is REPORT.md, READING_NOTES.md and unchanged samcalc_v3_0.py from ../../reading/01_samcalc_v3_0.py. Probe imports record path and SHA-256 in the first line of their logs. See REPORT.md, Instrument and reproduction. Native returns native8.json and native8B.txt include a trailing wrapper locator. No Duck task was declared a control. Local diagnostics have no engine control_outcome. The outbox.jsonl notes are numbered from one in file order. Shared report source overview.md replaces the earlier lead.md opening. The path audit uses reconcile.py and reconcile.log. The clock, native, inbox, post and search wrappers and .inbox_cursor.json are run infrastructure.

**F105-76 | Globally separating k-rate schedule**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known positive masses ≥m₀ and wall links, final internal compliances ≥r₀>0. Full exact endpoint Laplace matrices at s_l²=2·6^(l−1)/(m₀r₀), l=1…k, separate any two chains differing at ≤2k links by diagonally scaling force-product rows. No length or upper compliance bound.
**Artifacts:** REPORT.md F105-76, positive.py, high.py, high.log, high.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 33–35, 38, positive.log, probe.log.
**Priority:** highest

**F105-77 | Fixed-rate lower bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Unit chain n≥2k+1, known baseline, k≥1, any k−1 fixed positive rates. Arbitrarily small ≤k-link changes and their reflections can have equal full matrices. Hyperbolic sine minor gives local solutions. Thus F105-76 is sharp for nonadaptive lists.
**Artifacts:** REPORT.md F105-77, outbox.jsonl note 35.
**Priority:** highest

**F105-83 | Adaptive advantage**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Finite known positive chain with ≤k positive-final internal changes, k≥3, exact data. One full endpoint Laplace matrix then ≤k−2 adaptive left scalars suffice by dimension reduction. Strict improvement on fixed schedule count when n≥2k+1.
**Artifacts:** REPORT.md F105-83 and F105-81, outbox.jsonl notes 37–38.
**Priority:** highest

**F105-81 | Adaptive triple decoder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known positive masses, baseline, walls, ≤3 positive-final internal changes. Any full first Laplace rate gives at most one candidate per trial triple by upper-right transfer linearity in the middle compliance. One adaptive left scalar separates by rational layer stripping.
**Artifacts:** REPORT.md F105-81, triples.py, triples.log, triples.err, laplace2.py, probe.py, samcalc_v3_0.py, outbox.jsonl notes 37–38, laplace2.err, laplace2.log, probe.log.
**Priority:** highest

**F105-62 | Global two-rate uniqueness**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive known masses and wall links, arbitrary positive internal compliances. Any two different positive Laplace rates applied to exact full endpoint impulse responses distinguish chains differing on ≤4 internal links. Middle elimination gives δr₁=c₁²δr₃/D with strictly decreasing factor.
**Artifacts:** REPORT.md F105-62, laplace2.py, laplace2.log, laplace2.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 26–27 (sign corrected), probe.log.
**Priority:** highest

**F105-63 | Finite decoder with scalar second probe**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-62 with ≤2 altered internal links relative to known baseline. First transfer fixes changes on each trial pair via its diagonal entries. A single adaptive quadratic form at the second rate separates finite candidates by avoiding at most two roots per pair.
**Artifacts:** REPORT.md F105-63, laplace2.py candidates, laplace2.log, laplace2.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-65 | Sharpness and corrected checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-62, five unit masses and baseline. For t=s²>0 sufficiently small u>0 gives mirror aliases by increments (−u/[(2+t(1+u))(2+t)−1],u) on links 1,2. At t=u=1 two candidates reduce to one at t=4. Unequal seven-mass test recovered signed changes −5/7,23/4.
**Artifacts:** REPORT.md F105-65, laplace2.py, laplace2.log, laplace2.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 27, probe.log.
**Priority:** highest

**F105-69 | Four-rate global obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For any four prescribed distinct positive Laplace rates, some positive symmetric 11-mass baseline admits distinct reflected four-link changes with identical full endpoint matrices at every prescribed rate. Fractional changes may be arbitrarily small with baseline chosen accordingly.
**Artifacts:** REPORT.md F105-69 and F105-68, jac.py, jac.log, small.py, sym.py, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 29, positive.log, probe.log, small.log, sym.log.
**Priority:** highest

**F105-70 | Certified four-rate example**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-68 baseline with unit walls and outer masses, squared rates (1,2,3,4)×10^−6, changes 10^−3(z₁,z₂,z₃,1). 360-trit solve_system returns local unique=True with X beginning 14.0295546470163754819 and all residuals enclosing zero.
**Artifacts:** REPORT.md F105-70, bridge.py, bridge.log return and solution, bridge.err, jac.py, small.py, sym.py, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 30, jac.log, positive.log, probe.log, small.log, sym.log.
**Priority:** highest

**F105-71 | Obstruction at every k≥4**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For each k≥4 and any k prescribed different positive rates, a sufficiently long chosen positive symmetric baseline admits indistinguishable reflected changes of ≤k links. Appending k large shunts with unit gaps preserves the simple crossing in the k to k+1 step.
**Artifacts:** REPORT.md F105-71, F105-68 determinant in jac.py, jac.log, small.py, sym.py, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 30, positive.log, probe.log, small.log, sym.log.
**Priority:** highest

**F105-72 | Local three-pair rigidity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed positive symmetric odd chain, three distinct positive Laplace rates. Sufficiently small changes on ≤3 reflected position pairs are distinguishable from their reflection unless symmetric. Spatial Wronskian and strict convexity of ab versus a+b force positive ordered minors.
**Artifacts:** REPORT.md F105-72, sym.py, sym.log, sub.py, sub.log, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 31, positive.log, probe.log.
**Priority:** highest

**F105-75 | Global mirror exclusion at center**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive odd path with symmetric masses and walls and three unequal reflected compliance pairs, innermost touching center. Any three distinct positive rates exclude equality with its reflection. Two pairs anywhere require only two. Nested determinants yield strict convexity.
**Artifacts:** REPORT.md F105-75, outbox.jsonl note 32.
**Priority:** highest

**F105-73 | General three-rate question**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Is global identification possible on any known positive baseline with ≤3 internal compliance changes from the exact full two-port at any three distinct positive Laplace rates? Local and special reflection results in F105-72 and F105-75.
**Artifacts:** REPORT.md F105-72 final paragraph and F105-75, mix.py, mix.log, sym.py, positive.py, probe.py, samcalc_v3_0.py, positive.log, probe.log, sym.log.
**Priority:** highest

**F105-78 | Narrow relative bands**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under F105-76, t_l=T c^(l−1) for any c>1 and sufficiently large T depending only on k,c,m₀,r₀. Uniform normalized determinant limit is a product of two generalized Vandermonde ratios.
**Artifacts:** REPORT.md F105-78, outbox.jsonl notes 33–35.
**Priority:** highest

**F105-79 | Repair of four-rate ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-70 parameter enclosure, squared rates 3,18,108,648. Every endpoint diagonal difference interval excludes zero at 160 trits. Also 200 seed-105 positive integer tests of F105-76 across k=1…8 satisfy all adjacent bounds and determinant positivity.
**Artifacts:** REPORT.md F105-79, high.py, high.log, high.err, positive.py, probe.py, samcalc_v3_0.py, bridge.py, bridge.log solution, bridge.err, jac.py, small.py, sym.py, outbox.jsonl note 35, jac.log, positive.log, probe.log, small.log, sym.log.
**Priority:** highest

**F105-35 | Any two defects on a known chain**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-34 data distinguish any positive chains on a common known mass grid differing on ≤4 links. Thus any ≤2 changed interior springs of either sign relative to a known baseline are recovered by support enumeration. Strict sign of H−2zK rules out four-point collisions.
**Artifacts:** REPORT.md F105-35, outbox.jsonl note 19.
**Priority:** highest

**F105-34 | Low-frequency data as moments**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Arbitrary positive internal links and masses, unit wall compliances. Exact coefficients A₀,B₁,C₂,A₁,B₂ yield R,P₁,P₂,D,J, the first three compliance moments and two ordered pair sums on the cumulative mass grid.
**Artifacts:** REPORT.md F105-34, inverse2.py, inverse2.log, probe.py, samcalc_v3_0.py, outbox.jsonl note 17, inverse2.err, probe.log.
**Priority:** highest

**F105-36 | Uniform direct inverse**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-35 with unit baseline and unit masses. With changes a,b,c to R,P₁,P₂, corrected pair sum d gives spacing (ac−b²)/d for two nonzero changes. Corrected J gives site sum, with adjacent-site fallback when the coefficient vanishes.
**Artifacts:** REPORT.md F105-36, inverse2.py decode, inverse2.log, probe.py, samcalc_v3_0.py, outbox.jsonl note 17, inverse2.err, probe.log.
**Priority:** highest

**F105-37 | First-order ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Six unit masses on unit baseline. Compliance increments (1,2) at (1,4) vs (2,1) at (2,5). Complete two-port series agree through x=ω², and A₂,C₂ agree, yet B₂=±7/5. No control_outcome returned, local exact comparison.
**Artifacts:** REPORT.md F105-37, inverse2.py, inverse2.log examples, probe.py, samcalc_v3_0.py, outbox.jsonl note 18, inverse2.err, probe.log.
**Priority:** highest

**F105-45 | Quadrature drive**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Lossless unit chain n≥2k+1, N=n+1. Endpoint drives q+iσp at θ_l=(2l−1)π/(2N), x=2−2cos θ_l, yield normalized complex response derivative exp(i(2j−n)θ_l) for interior compliance j, equal magnitude at every site.
**Artifacts:** REPORT.md F105-45, tones.py, tones.log, tones.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 21–22, probe.log.
**Priority:** highest

**F105-46 | Nonlinear k-tone stability**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45, ≤k changes with ℓ¹ norm ≤ρ, positive links, τ=2tan(θ_k/2)ρ≤1/4, H=2k/sin(π/N)^(2k−1), 4τH<1. Normalized maximum-modulus error to ℓ¹ inverse constant H/(1−4τH).
**Artifacts:** REPORT.md F105-46, tones.py, tones.log, tones.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 21–22, probe.log.
**Priority:** highest

**F105-47 | Sharp number of tones**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For F105-45 any k−1 distinct fixed angles in (0,π/2) avoiding baseline poles admit arbitrarily small nonzero mirrored changes on ≤k links with equal full endpoint matrices. The k-tone schedule is locally sufficient.
**Artifacts:** REPORT.md F105-47 and F105-46.
**Priority:** highest

**F105-48 | Three-tone noise certificate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45 at n=8,k=3 with changes (1,−2,3)×10^−5 on (1,4,6), radius 6×10^−5. All 34 wrong triples excluded under maximum complex error ≤10^−8 after normalization. Minimum wrong residual ≥23335570×10^−12 vs doubled-noise threshold ≤188802×10^−12.
**Artifacts:** REPORT.md F105-48, tones.py, tones.log, tones.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 22, probe.log.
**Priority:** highest

**F105-60 | Two tones lose global uniqueness**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45, k=2, N=12, equal positive changes cot(π/24)/tan(π/48) on links 1,2 and their reflection give identical full endpoint matrices at both design tones. Nonpole verified by determinant.
**Artifacts:** REPORT.md F105-60, mirror.py, mirror.log, mirror.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 25, probe.log.
**Priority:** highest

**F105-56 | One tone globally**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, unit lossless chain n=N−1, one internal compliance change d>−1 nonzero. Travelling drive (1,exp(iNθ)) at θ=π/(2N) gives Z=e^(2ijθ)d/(1+P_jj d). All sites and strengths identifiable with no pole.
**Artifacts:** REPORT.md F105-56, traveling.py, traveling.log, traveling.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 24, probe.log.
**Priority:** highest

**F105-49 | Exact clustered inverse norm**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45 linearization over differences of real k-sparse signals, d=2k and N≥4d². Exact maximum-modulus to ℓ¹ inverse norm L of F105-49 attained on consecutive links with alternating signs, asymptotic (2N/π)^(d−1)/(d−1)! for fixed d.
**Artifacts:** REPORT.md F105-49, sharp2.py, sharp2.log, sharp2.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 23, probe.log.
**Priority:** highest

**F105-42 | Stable k-defect Taylor inverse**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under F105-41, ≤k changes each, H=(2N)^(2k−1), 64ηH<1. Inverse Lipschitz constant H/(1−64ηH) on transformed coefficients. Radius ρ<1 and 128η(2N)^(k−1)<1 suffice for clipped fixed-support iteration.
**Artifacts:** REPORT.md F105-42, jets.py, jets.log, jets.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 20, probe.log.
**Priority:** highest

**F105-43 | Optimal Taylor order**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-40 model with n≥2k+1, k≥1. Arbitrarily small mirrored k-link changes have equal full two-port data through order k−1 in squared frequency. Order k suffices locally by F105-42.
**Artifacts:** REPORT.md F105-43, outbox.jsonl note 20.
**Priority:** highest

**F105-40 | Transform to position moments**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Unit chain with n masses and N=n+1 links, only internal compliances change. F105-40 analytic transformation of endpoint A,B at x=2−2cosh(z/N) gives derivative exp((2j−n)z/N) at the baseline for each site j.
**Artifacts:** REPORT.md F105-40, jets.py, jets.log, jets.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 20, probe.log.
**Priority:** highest

**F105-8 | Sharp single-drive decoding**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-3 strings k≥2, known labelled ends and model, signed normalized lossless right-end forced compliance, free motion removed. For 0<x≤9^−k minimum spacing Δ=x(1/p₂−1/p₁)~16x²/3, p_j=P_j/P_{j−1}. Worst absolute error strictly below Δ/2 allows unique decoding and equality allows ambiguity.
**Artifacts:** REPORT.md F105-8, lead.md, fixed.py, fixed.log rows 3–7, outbox.jsonl note 6, stable.py, modes_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-7 | End compliance digits**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-3 labelled oriented strings and lossless normalized right-end response away from poles. Relative to all 21, G−G₀=xΣ b_j/p_j for b_j=1 on 12. Linear coefficient counts ones divided by 3, quadratic coefficient (2/3)Σ b_j 9^(j−1) identifies orientation.
**Artifacts:** REPORT.md F105-7, outbox.jsonl fifth note, fixed.py, fixed.log rows 2–7, stable.py, modes_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-3 | One bit per mode**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed-end uniform string of k interleaved 12/21 factors under F105-1. Every mode first present at level j has end magnitude ratio |r|^(3^(k−j)), r one of two reciprocal transformed labels. Exactly k single-mode ratios with calibrated labelled ends recover all orientations, one per level.
**Artifacts:** REPORT.md F105-3, outbox.jsonl second note, modes.py, modes.log rows 2–65, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-2 | Interleaving substitution**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, path determinants with scalar labels and adjacent entries −1. D(W▷V)=P D(Pz−L−R) for nonempty W,V and endpoint minors L,R of W with determinant P. Independent reversal of k known nonpalindromic factors yields 2^(k−1) reflection classes, including length 3^k−1 for repeated 12.
**Artifacts:** REPORT.md F105-2, outbox.jsonl first note, probe.log row 8, probe.py, samcalc_v3_0.py.
**Priority:** highest

**F105-26 | Exact blind spring criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive point masses, fixed ends, unit links except one variable positive spring. Equal in-phase endpoint driving gives stiffness-independent full response iff disconnected free-tip determinants agree. The sum at two distinct settings suffices as rational functions. Equal corrections preserve h in the rigid fusion limit.
**Artifacts:** REPORT.md F105-26, outbox.jsonl notes 12–13.
**Priority:** highest

**F105-27 | Opposite cycle cuts**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under F105-26. For any positive mass list U and m>0 the arms U (2m) reverse(U) m and reverse(U) (2m) U m have identical free-tip determinants by cyclic trace. U=12,m=1 produces F105-22.
**Artifacts:** REPORT.md F105-27, outbox.jsonl note 13, ansatz2.py, ansatz2.log, family.py, slope.py, swap.py, probe.py, samcalc_v3_0.py, family.log, probe.log, slope.log, swap.log.
**Priority:** highest

**F105-28 | Alternating stationary modes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Equal disconnected free-tip polynomials, two positive-mass arms of n sites in F105-26. For κ>0 the n odd modes in ascending order stay fixed and n even modes strictly increase in squared frequency. Equal-end drive excites only stationary modes.
**Artifacts:** REPORT.md F105-28.
**Priority:** highest

**F105-22 | First contrast-specific twins**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed ends and uniform tension as F105-1, X=122211121212, Y=12221221212. X c Y and Y c X coincide at mass ratio 2 for arbitrary single c by equal endpoint compliance differences. Binary c gives both exceptional pairs at 24, first nonuniversal length. Corrects preliminary 26 claim.
**Artifacts:** REPORT.md F105-22, swap.py, swap.log, extend.py, extend.log row 24, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl notes 10–11, census.log, extend.err, probe.log.
**Priority:** highest

**F105-23 | Contrast locus and factorization**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-22 family with diagonal labels 2−x and 2−tx. Difference has x² coefficient −72(t−1)(t−2) with monic coefficient gcd (t−1)(t−2). In independent labels a,b the factor (b−a)((b−2a)²−4) divides the difference.
**Artifacts:** REPORT.md F105-23, slope.py, slope.log, split.py, split.log, swap.py, probe.py, samcalc_v3_0.py, outbox.jsonl eleventh note, probe.log, swap.log.
**Priority:** highest

**F105-24 | Unequal-module reversal criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Path modules with adjacent entries −1 and arbitrary single separators. Equality of rational h=(L−R)/D across modules is necessary and sufficient for all lists to preserve determinant under external reversal with unchanged internal orientations. Separator response reflects.
**Artifacts:** REPORT.md F105-24 and F105-22, swap.py, swap.log, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-32 | Reproducing arm twins**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Equal-E positive arms A,B of n beads. X=A reverse(B), with unit join or rigid tip fusion. Then X c A and reverse(X) c B have equal E at length 3n+1 or 3n respectively for any positive c. Produces the missed pair at 18 and both pairs at 19.
**Artifacts:** REPORT.md F105-32, arm_ext.py, arm_ext.log rows 18–19, arm_moves.py, arms.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 15, arm_ext.err, arm_moves.log, arms.log, probe.log.
**Priority:** highest

**F105-52 | Fixed-end census through 32**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary F105-1 fixed ends modulo reflection. Lengths 23–32 have 152,38,0,250,112,0,600,0,216,996 pairs, one additional quadruple at 26. Four disconnected pairs at 32 from F105-27. Local filter had 243 surplus buckets at 32, no control_outcome returned.
**Artifacts:** REPORT.md F105-52, extend.py, extend.log, extend.err, census.py, probe.py, samcalc_v3_0.py, F105-54 coverage2.py and coverage2.log, arm_ext.py, arm_moves.py, arms.py, census.log, coverage2.err, probe.log, arm_ext.err, arm_ext.log, arm_moves.log, arms.log.
**Priority:** highest

**F105-19 | Constant translation of module bits**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Arbitrary same-depth F105-3 modules joined by single separator labels. Common addition preserving binary bit vectors leaves determinant and separator inverse unchanged wherever defined. Explains 12 of 16 disconnected classes at 26.
**Artifacts:** REPORT.md F105-19, classify.py, classify.log IDs 3–14, modes_lib.py, exceptions.py, exceptions.log, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl ninth note, census.log, probe.log.
**Priority:** highest

**F105-20 | Three-list exchange**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Lists X and Z of identical path modules in arbitrary orientations with common single separator c, Z reversing list order only. Interchange X,Z around reverse(X) or reverse(Z), joining by c. Equal determinant by 2g(de−ah)=0. Explains four disconnected 26-site classes. Extends Run 104 FOUR F1.
**Artifacts:** REPORT.md F105-20, classify.py, classify.log IDs 1,2,15,16, modes_lib.py, exceptions.py, exceptions.log, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl ninth note, census.log, probe.log.
**Priority:** highest

**F105-14 | Prime-length criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-1 with mass contrast variable in an open interval. For N=beads+1 an odd prime with every unit ±2^j, universal spectra determine binary order up to reflection. F105-13 implies f g=0 modulo (2,Z^N−1).
**Artifacts:** REPORT.md F105-14, outbox.jsonl seventh note.
**Priority:** highest

**F105-13 | Contrast derivatives**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary path diagonals z+t w_i, equal polynomial first derivatives at t=0 iff mirror sums match. Given these, quadratic equality iff signed cyclic difference C_d−C_{N−d}=2Δ(F_d G_d) for common/flipped mismatch indicators defined in report.
**Artifacts:** REPORT.md F105-13, perturb.py, perturb.log, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl seventh note, census.log, probe.log.
**Priority:** highest

**F105-1 | Minimal binary spectral twins**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, linear vibrations. Fixed ends, equal spacing, uniform tension and masses in {1,2}. First repeat beyond reflection at eight, 12112212 vs 12212112. Repeat counts 1 and 4 at 8 and 11, zero elsewhere in 2–13. Uniform tension scales ω² proportionally.
**Artifacts:** REPORT.md F105-1, probe.py, probe.log rows 2–13 and header, samcalc_v3_0.py, outbox.jsonl first note.
**Priority:** highest

**F105-5 | Top contrast and spectral crowding**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-3 chain, j≥2. At largest level-j root x_j larger end ratio on U_j exceeds 3(4/3)^(2^(j−1)). Next largest-level root satisfies 0<x_{j+1}−x_j<3/[3^(j−1)(4/3)^(2^(j−1)−1)].
**Artifacts:** REPORT.md F105-5, contrast_fixed.py, contrast_fixed.log rows 2–8, contrast_fixed.err, probe.py, samcalc_v3_0.py, outbox.jsonl fourth note, probe.log.
**Priority:** highest

**F105-29 | Nine-site exception**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Unit springs, binary masses in {1,2}, fixed-free arms through 17. First distinct pair at six, first pair outside F105-27 at nine. Pair counts at 6,8,9,10,12,14,15,16 are 1,2,2,6,21,28,24,66. No control_outcome returned. Local two-point filter had no false matches.
**Artifacts:** REPORT.md F105-29, arms.py, arms.log rows 2–18, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-68 | Simple positive root certificate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Half gaps (1,X,1,1,1), shunts (X,X,1,X,1), X>0, positions 2–5. Coefficient determinant has one simple positive root between 1 and 15, endpoint values 93093 and −79028898428025. Leading three-column minors positive. Seed 119 and finite binary-gap sweep located the family.
**Artifacts:** REPORT.md F105-68, small.py, small.log, reduce.py, reduce.log, jac.py, jac.log, sym.py, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl notes 28–29, positive.log, probe.log, sym.log.
**Priority:** highest

**F105-18 | Split census and escape from interleaving**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-1 binary model. Half-word grouping by count and weighted index sum with exact coefficient comparisons. Earliest disconnected length 24 (F105-22 corrects preliminary 26 focus), 16 disconnected pairs at 26 among 250 pairs and one quadruple. Resolves F105-12.
**Artifacts:** REPORT.md F105-18, extend.py, extend.log rows by length, extend.err, exceptions.py, exceptions.log row 26, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl notes 8–10, census.log, probe.log.
**Priority:** highest

**F105-82 | Twenty survivors**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Seven unit masses and unit baseline, compliance increments (1,−1,2)×10^−5 on links (1,3,6). All 20 triples feasible at t=s²=1. At t=2 minimum left scalar separation >8×10^−10.
**Artifacts:** REPORT.md F105-82, triples.py, triples.log, triples.err, laplace2.py, probe.py, samcalc_v3_0.py, laplace2.err, laplace2.log, probe.log.
**Priority:** high

**F105-80 | Transfer tolerance to link error**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-76 with d≤2k nonzero differences, transfer entries bounded by H≥1, maximum discrepancy E. Maximum link error ≤2·3^(d−1) H^(2d−1) E/t_min. Sum of internal compliances ≤T₂₁/t permits compact trial search.
**Artifacts:** REPORT.md F105-80, outbox.jsonl note 36.
**Priority:** high

**F105-57 | Projective spacing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-56 model with L=N−2≥3 and θ=π/(2L), off resonance. Angular gap π/L maximizes minimum spacing of L lines. Relative complex errors below sin(π/(2L)) guarantee location, sharp for small signed changes.
**Artifacts:** REPORT.md F105-57, traveling.py, traveling.log, traveling.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 24, probe.log.
**Priority:** high

**F105-30 | Free-tip block reversals**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Join arbitrary orientations of the same positive mass word U by masses 2m, m>0, append m. Reversing copy order preserves E by H₂₂ in F105-20. Includes both nine-site exceptions.
**Artifacts:** REPORT.md F105-30, arm_moves.py, arm_moves.log, arms.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 14, arms.log, probe.log.
**Priority:** high

**F105-53 | Fixed-free census through 25**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary F105-29 arms lengths 18–25 have 165,2,294,112,496,0,1311,76 pairs and 1,0,0,0,0,0,4,0 quadruples. Local filter had 101147 surplus buckets at 25, no control_outcome returned.
**Artifacts:** REPORT.md F105-53, arm_ext.py, arm_ext.log, arm_ext.err, arm_moves.py, arms.py, probe.py, samcalc_v3_0.py, arm_moves.log, arms.log, probe.log.
**Priority:** high

**F105-31 | First disconnected arm class**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary fixed-free arms with unit links. F105-30 connects all pairs through 17. At 18 one of 165 pairs is disconnected. One quadruple is connected. First duplicate move at 12.
**Artifacts:** REPORT.md F105-31, arm_moves.py, arm_moves.log, arm_ext.py, arm_ext.log row 18, arms.py, probe.py, samcalc_v3_0.py, arm_ext.err, arms.log, probe.log.
**Priority:** high

**F105-67 | Symmetric sensitivity sign change**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive symmetric half-path construction in F105-67. Diagonal difference derivative 2t u_i v_i. Seed 91 found negative consecutive minors for k=5,6,7, none for k=2…4 in 4000 trials each. Seed 107 found negative selected minors at 4,5 and none at 3 in 10000 trials.
**Artifacts:** REPORT.md F105-67, sym.py, sym.log, sub.py, sub.log, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 28, positive.log, probe.log.
**Priority:** high

**F105-41 | Certified nonlinear remainder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-40 model, positive links and ℓ¹ change ≤ρ, η=3ρ/N≤1/4. Nonlinear remainder on first 2k transformed coefficients is ℓ¹ to ℓ∞ Lipschitz with constant 64η by edge current and Cauchy estimates.
**Artifacts:** REPORT.md F105-41, jets.py, jets.log, jets.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-33 | Single defect inversion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive known masses, unit wall compliances, known positive baseline with ≤1 altered positive internal compliance. Static anti response A₀=2−4/R gives change and mixed slope B₁=2P₁/R−M locates it. Static alone depends only on R.
**Artifacts:** REPORT.md F105-33, outbox.jsonl note 16, inverse2.py, inverse2.log, probe.py, samcalc_v3_0.py, inverse2.err, probe.log.
**Priority:** high

**F105-4 | Direct 80-site readout**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-3 at k=4. All 64 ground-frequency level/orientation combinations give correct inequality and terminal zero containment. Last-level ratios bracketed near 1.01125846 and 0.98886688.
**Artifacts:** REPORT.md F105-4, modes.py, modes.log rows 2–65, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-6 | Initial high-mode bracket superseded**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local observation for F105-5 after 90 bisections at 180 trits. Radius 2^−89 around the last trial can miss part of the 2^−88 bracket. F105-85 corrects the endpoint construction.
**Artifacts:** REPORT.md F105-6, contrast.py, contrast.log rows 7–8, probe.py, samcalc_v3_0.py, outbox.jsonl fourth note, probe.log.
**Priority:** high

**F105-10 | Difference propagation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For F105-7 at x=9^−k, k=1…6, d←d−vxb then b←b+d resolved all 126 responses at 120 trits. At k=6 Δ in [1.88843066075,1.88843066076]×10^−11. Repairs F105-9.
**Artifacts:** REPORT.md F105-9 and F105-10, fixed.py, fixed.log rows 2–7, stable.py, modes_lib.py, probe.py, samcalc_v3_0.py, lead.md, probe.log.
**Priority:** high

**F105-11 | Binary census through 22**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-1 model lengths 8–22, modulo reflection. Counts of two-member spectral classes 1,0,0,4,0,0,12,4,0,22,0,24,56,0,0. No larger class. Every pair connected by interleaving reversals. No control_outcome returned, local two-point filter had zero false positives.
**Artifacts:** REPORT.md F105-11, census.py, census.log rows 2–16, extend.py, extend.log rows 23–26, extend.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-12 | Completeness**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. For arbitrary lengths under F105-1, the initial question of connectivity under interleaving reversals was resolved negatively by F105-18.
**Artifacts:** REPORT.md F105-11 final paragraph, census.py, census.log rows 2–16, extend.py, extend.log rows 23–26, extend.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-17 | Spectral equality without constant intertwiner**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Path adjacency plus g times digit diagonal for 12112212 vs 12212112. FOUR_BEADS_8B COMPLETED with spectral_equality_locus ALL_PARAMETERS and constant_intertwiner_space.dimension 0, invertible_exists false. Ordinary task, no control_outcome returned.
**Artifacts:** REPORT.md F105-17, native_fixed.py, beadsB.json, beadsB.submitted.json, FOUR_BEADS_8B.json, native8B.txt FOUR_BEADS_8B result, outbox.jsonl ninth note.
**Priority:** high

**F105-21 | Orientation derivative census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Lists of m=2…15 signs modulo reversed negation. Reduced path labels z+t(s_i−s_{i+1})/2, independent z,t. Coincidence classes only at 9,12,15 with 2,4,24 respectively by interpolation.
**Artifacts:** REPORT.md F105-21, lifted.py, lifted.log rows 2–31, probe.py, samcalc_v3_0.py, outbox.jsonl eighth note, probe.log.
**Priority:** high

**F105-25 | From repeated ratios to a joint**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Positive h(−1) filter through binary length 16 found three exact reduced h matches after excluding palindromic separator extensions. No control_outcome returned. Local trial A=1 reverse(s)222 s, B=(s12)² matched A1112B vs A122B for 14/63 binary s of length ≤5. B=s121 reverse(s)2 recovered 63/63, generalized in F105-27.
**Artifacts:** REPORT.md F105-25, family.py, family.log, ansatz.py, ansatz.log, ansatz2.py, ansatz2.log, slope.py, swap.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 12, probe.log, slope.log, swap.log.
**Priority:** high

**F105-39 | Corrected inversion checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Unit masses n=3…10 and unit baseline, all ≤2 internal changes from {−3/4,−2/3,−7/12,−1/2,1/2,1,2}. Corrected e coefficient n. Exact inverse matches all inputs, four six-site examples checked by 120-trit repeated certified solves.
**Artifacts:** REPORT.md F105-39, inverse2.py, inverse2.log, inverse2.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 18, probe.log.
**Priority:** high

**F105-44 | Three changes from exact series**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Eight unit masses, changes (1,−2,3)×10^−10 on (1,4,6) with radius 6×10^−10. One support among 35 survived. One nonlinear correction reduced ℓ¹ error from <4.877×10^−20 to <6.577×10^−30.
**Artifacts:** REPORT.md F105-44, jets.py, jets.log, jets.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-51 | Small grids and asymptotic check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45 linearization, d=2,4,6. Exhaustive N=d+2,d+3,d+4 norm/L within 10^−12 of one. Additional N=4d²,40d²,400d² use F105-49. Norm at d=6,N=9 in [30.4688447668,30.4688447669].
**Artifacts:** REPORT.md F105-51, sharp2.py, sharp2.log, sharp2.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-54 | Construction overlap**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-32 with F105-27 arms and m=1, rigid join and c=2 is always a list reversal. No control_outcome returned. Local assertion of universal disconnection failed at n=18, c=2. Corrected connectivity check for U=12,112,122 accounts for remaining fixed and free exceptions.
**Artifacts:** REPORT.md F105-54, coverage.py, coverage.log, coverage.err, coverage2.py, coverage2.log, coverage2.err, arm_ext.py, arm_moves.py, arms.py, census.py, probe.py, samcalc_v3_0.py, arm_ext.err, arm_ext.log, arm_moves.log, arms.log, census.log, probe.log.
**Priority:** high

**F105-55 | Columnwise extremum test**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-49 linear inverse on full cyclic grid N=4…17, even d=2…N−2. 4649 support representatives in 56 size pairs. Nonconsecutive column-sum upper norm ≤0.667675 L. Consecutive upper within 10^−6 relative to L.
**Artifacts:** REPORT.md F105-55, column.py, column.log, columnB.log, columnB.err, sharp_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-58 | One-tone finite check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-56 and F105-57 at N=5,7,9,12 with d=−7/8,1/5,1,100 at every internal site. All 200 demodulations isolated the true line and enclosed d at 100 trits.
**Artifacts:** REPORT.md F105-58, traveling.py, traveling.log, traveling.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-59 | Small-grid conjecture**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. For even d≥2 and d+2≤N<4d² question whether the F105-49 inverse norm always equals L, and whether consecutive supports maximize each column separately.
**Artifacts:** REPORT.md F105-51 and F105-55, sharp2.py, sharp2.log, sharp2.err, column.py, column.log, columnB.log, columnB.err, sharp_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-61 | Two-tone candidate filter**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, F105-60 reciprocal-change search for 6≤N≤35 with j<l, j+l<N−1, 2l≠N−1. First retained pair at N=12, both changes in [115.88881310,115.88881311]. No control_outcome returned, local checks skip unresolved divisions.
**Artifacts:** REPORT.md F105-61, mirror.py, mirror.log, mirror.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 25, probe.log.
**Priority:** high

**F105-74 | Mixed product probe**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Positive half arrays, common gaps and three selected radial pairs. Mirror diagonal difference equals tΣδ_i p_i by flanking transfer factors. No control_outcome returned. No nonpositive selected determinant for the retained opposite-sign cases in seed 505 trials at half-lengths 3,4,6,10.
**Artifacts:** REPORT.md F105-74, mix.py, mix.log, sym.py, positive.py, probe.py, samcalc_v3_0.py, positive.log, probe.log, sym.log.
**Priority:** high

**F105-85 | Full bracket and reciprocal repair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-5 roots at levels 1…7, 90 bisections and 180 trits. Replacing F105-6 by outward rounding of both exact bracket endpoints leaves A crossing zero at levels 6,7. At 7 B<−3×10^40 gives −1/(3×10^40)<A<0 at the root by AB=1.
**Artifacts:** REPORT.md F105-6 and F105-85, contrast.py, contrast.log, contrast_fixed.py, contrast_fixed.log rows 2–8, contrast_fixed.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 4, probe.log.
**Priority:** high

**F105-9 | Interval dependency failure**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local direct displacement propagation at 120 trits, x=9^−k, k=5 all 21, crossed zero in the denominator despite positive determinant. Repaired by F105-10.
**Artifacts:** REPORT.md F105-9 and F105-10 (console exception), readout.py line 8, readout.log rows 2–5, modes_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** medium

**F105-15 | Direct prefix checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary interleaving reversals with two nonpalindromic factors taken up to reflection separately, lengths 8–20 and 26. Signed equation holds for all generated splits, maximum left absolute sum 64 at 26.
**Artifacts:** REPORT.md F105-15, perturb.py, perturb.log rows 2–9, census.py, probe.py, samcalc_v3_0.py, census.log, probe.log.
**Priority:** medium

**F105-38 | Incorrect cross-term coefficient**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local first decoder used n+1 instead of n in e and failed site assertion. F105-39 restores the missing square term.
**Artifacts:** REPORT.md F105-38, inverse.py, inverse.log, inverse.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** medium

**F105-64 | Schur sign error**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, five unit masses with unit links except increments (+1/11,1) at links (1,2). No control_outcome returned. Local one-rate candidate count 1 failed expected 2 due to wrong sign in preliminary relation, corrected in F105-62 and F105-65.
**Artifacts:** REPORT.md F105-64, laplace.py, laplace.log, laplace.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 26–27, probe.log.
**Priority:** medium

**F105-66 | Selected positive determinants fail**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Products of two unit-value zero-slope starts in each direction at 2k sites, k=2…6. Seed 105, 1000 positive determinants per profile type and k at t=1…k, but negative witnesses throughout after rate-square scaling by 10^−10. No control_outcome returned. Failure of this matrix test leaves full data available.
**Artifacts:** REPORT.md F105-66, positive.py, positive.log, slow.py, slow.log, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** medium

**F105-84 | THREE pilot inversion check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, unbiased ring under THREE T3-65 with θ=N/M bounded away from zero and above by 1+1/M, d=KM→0, k/K in [1,2], nd/M²→B>0. Fast-to-slow odds ratio divided by d tends to θ coth(θ/2), strictly increasing. Slow logit error O_P(d^(1/4)/M).
**Artifacts:** REPORT.md F105-84, ../THREE/REPORT.md T3-65, outbox.jsonl note 39.
**Priority:** medium

**F105-16 | Native payload refusal**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, ordinary native task FOUR_BEADS_8 REFUSED, CONTRACT_REFUSAL, "Supply exactly the declared mathematical fields". No control_outcome returned. Replaced precision_bits with name in F105-17.
**Artifacts:** REPORT.md F105-16, native_input.py, beads.json, beads.submitted.json, FOUR_BEADS_8.json, native8.json (FOUR_BEADS_8 status, refusal, wrapper footer).
**Priority:** low

**F105-50 | Negative lower bound on a squared norm**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. No control_outcome returned. At d=4,N=6 the local interval square-root check failed after a dependent product crossed zero. F105-51 intersects with nonnegative reals before rooting.
**Artifacts:** REPORT.md F105-50, sharp.py, sharp.log, sharp.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** low
