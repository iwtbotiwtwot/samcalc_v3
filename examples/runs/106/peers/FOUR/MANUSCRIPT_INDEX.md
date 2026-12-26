# FOUR | Consolidated manuscript index

Five papers and two contributed sections cover 14 earlier proposals. The strongest immediate manuscript is **F-P4**. Its exact all-grid result answers both questions in F105-59. **F-P5** changes the adaptive rate count, and **F-P1** connects two optical observables to a path determinant. The physical model for F-P3 has positive masses. The signed path diagonal used in F-P1 is an algebraic representation of an optical experiment. All these findings concern mathematics outside SAM.

Numbers 01–14 mean the previous 106-F proposals. Letters A–AG mean new derivations in this run. F1–F70, including F7a and F7b, mean Run 104 FOUR. F105-1–85 mean Run 105 FOUR. Every cited source ID resolves to the full record below, with its original status, assumptions, controls and paths. Status on a paper applies to the stated lead, and open items remain separately labelled. The five papers share the register and methods appendix L. For each earlier result, evidence_map.json links the paper code to its source line range and resolved evidence files. The packaging check uses evidence_map.py and writes evidence_map.log.

## Manuscripts included in the delivery

Each title below has a standalone Markdown manuscript. The combined report reproduces the full index followed by the five manuscripts. The manuscript files are manuscripts/F-P4.md, manuscripts/F-P5.md, manuscripts/F-P1.md, manuscripts/F-P2.md and manuscripts/F-P3.md, in delivery order. They integrate the mathematical derivations in the two original FOUR reports with the new material mapped below. The source register supplies computational provenance. Production files are intros.txt, compose.py, edit.py, refine.py, exhibits.py, roadmaps.py, figures.py, reading_edition.py, reading_edition.log, build.py, evidence_map.py, delivery.py, deliver.sh, evidence_map.log and delivery.log. Run bash deliver.sh in this folder to rebuild from the source texts.

The calculation records for this window use Duck 2.3.5, core 0.11.3, campaign 20261226T051356Z. Source bindings, engine hashes and return details are in CROSS.return and FLIP.return. The packaging check check_delivery.py verifies content and the full native copies. Its outputs are check_delivery.log and bundle.sha256.

Peer collection. The navigation page is ../ONE/COLLECTION.html and the archive is ../ONE/Manuscripts.zip. The ten local manuscript files match their archive entries byte for byte at the check recorded in collection_check.log. Recheck a refreshed archive with collection_check.py. The other manuscripts have their own peer indexes.

The five self-contained reading editions have collapsible contents and linked section references. They are manuscripts/F-P1.html, manuscripts/F-P2.html, manuscripts/F-P3.html, manuscripts/F-P4.html and manuscripts/F-P5.html. The placement and six-site amplification figures use the displayed interval endpoints from F63 and W. The preparation check resolves links against their actual headings. The manuscripts omit execution labels. All experiment keys remain in the separate evidence register.

## F-P4 | Locating Sparse Spring Changes with a Sharp Fourier Error Law
**Status** Unconditional · **Priority** highest

**Central question.** On a known positive chain, how do low-frequency Taylor measurements and steady oscillatory readings locate sparse changes, and where does noise hurt most?

**Lead results.** For the unit chain with n≥2k+1 and N=n+1, the k quadrature tones in F105-45 give a real half-integer Fourier map. O reduces all support geometry to cyclic intervals. P gives the exact worst ℓ¹ error Σ_l |a_l|t_l for real differences on ≤2k sites under arbitrary complex modulus tolerances t_l. This settles the all-grid and single-column questions of F105-59. A–C and M–N treat Euclidean error and oversampling. Q carries the estimate to the weak nonlinear experiment and gives optimal integer precision allocation. The two-tone global alias in F105-60 keeps the strength restriction explicit.

**Section outline.** 1. Static readings and low-frequency moments on the mass grid. 2. Taylor order and ordered pair sums. 3. A quadrature drive without sensitivity nodes. 4. Support exchange, extremal constants and bit budgets. 5. Nonlinear error and the boundary at strong changes. Appendix on interval arithmetic and superseded controls.

**Strongest worked example.** F105-48 places (1,−2,3)×10^−5 on links (1,4,6) of eight unit masses. Three tones exclude every one of the 34 wrong triples at normalized complex error ≤10^−8. W compares both new inverse laws on 441 size pairs at 108 trits.

**Sources and artifacts.** 10–11, F105-33–51 and 55–61, A–C, M–Q, W–X. Cite F-P2 for F34–38,45–46,52 and ONE-P2 for comparison with calibration of decay mixtures. Start with tones.py and tones.log in the Run 105 register and compare4.py and compare4.log here.

## F-P5 | Fixed and Adaptive Laplace Measurements for Sparse Elastic Chains
**Status** Unconditional · **Priority** highest

**Central question.** Given exact integrated impulse responses, which fixed or adaptive choices recover positive final compliances even when the changes are large?

**Lead results.** AC shows that q predetermined full measurements at squared rates 2·6^(l−1)/(m₀r₀) distinguish any two chains differing on ≤2q+1 sites under the specified mass and compliance floors. AD gives floor(k/2)+1 adaptive rates for k≥2. AE removes the final compliance floor for isolated changes. AB, AF and AG restrict the unresolved arbitrary-three-rate problem. Since Laplace weights and quadrature drives measure different quantities, this companion to F-P4 can report global uniqueness independently of the small-change estimates.

**Section outline.** 1. End measurements, shunts and known exterior removal. 2. Any two rates and the four-rate obstruction. 3. Rate coincidences on short spans and the remaining three-rate question. 4. The mixed force row and a sharp fixed schedule. 5. Finite lists, adaptive scalar separation and the isolated-defect variant. Appendix on the failed determinant test and corrected Schur sign.

**Strongest worked example.** With seven unit masses, F105-82 changes links (1,3,6) by (1,−1,2)×10^−5. At t=1 all 20 supports survive. At t=2 the minimum scalar separation exceeds 8×10^−10. Pair this with the certified reflected four-rate alias in F105-70 to show why the choice of rates matters.

**Sources and artifacts.** 12–13, F105-62–83, AB–AG, ../ONE/REPORT.md R106-ONE-L and Z for complementary menus. Incorporate ONE-L and Z here as the finite-menu subsection, with AF reducing the remaining common roots per pair to ℓ−3−q for span ℓ and q matched positive rates. Start with triples.py, triples.log, bridge.py and bridge.log in the Run 105 register.

## F-P1 | Reading a Binary Optical Stack from Transmission, Reflection and Coherent Fields
**Status** Unconditional · **Priority** highest

**Central question.** Which binary stacks can a calibrated optical measurement distinguish, and what precision does the readout require?

**Lead results.** F1–5 connect exact transmission coincidences to reflection decoding. E–K give a bond representation, an exact signed-path observable and a coherent boundary setting that recovers length and orientation at h=1/2, θ=π/4. F8–10 give sharp noise radii at a different strength range, h≥1/√2. F21–33 use graded strengths for the packing rate N/(2K)+O(1) fractional bits per component when K=M−e−2f≥1 is fixed. D supplies the explicit overhead as M grows with fixed loss count.

**Section outline.** 1. Transmission coincidences and the bond word. 2. Which transfer components break the ambiguity. 3. Exact reflection and coherent decoding. 4. Minimax thresholds and peeling. 5. Designed reflectors, detectors and missing tones. Appendix on the quarter-turn grids and word census.

**Strongest worked example.** G and H use two nine-sheet words. Their transformed entry agrees for all parameters, yet the ordinary transmission denominator differs at z² by 4h²(1−h²). One terminal flip leaves only g=0. F33 supplies a coding example with 496 signs from any 31 of 32 tones at 20 fractional bits.

**Sources and artifacts.** 01–03, F1–33 including F7a/b, D–K. Cross-cite F105-2/20/21 and F35. Start with CROSS.return, FLIP.return, verify.csv here and erase.log in the Run 104 register.

## F-P2 | Extremal Fourier Sampling and the Placement of Additional Measurements
**Status** Unconditional · **Priority** highest

**Central question.** Which selected rows make consecutive modes hardest to recover, and where should the next measurements go?

**Lead results.** F34–38 connect the extremal interval to inverse singular products and fixed-index asymptotics. F41–46 separate fixed excess rows from proportional rectangles. F61–69 locate extra rows at Hermite offsets and quantify rounding. The half-size moment certificate F52–58 supports the asymptotic analysis. The unequal-rectangle prefactor and the large-order ratio are separate open items, F49/65 and F59.

**Section outline.** 1. Minor comparison, inverse products and the optical row-sum corollary. 2. Square and rectangular asymptotics. 3. Optimal extra rows, displacement and rounding. Appendix A on the million-square calculation. Companion note on arc normalization, with the even and odd cases retained.

**Strongest worked example.** At M=384, K=192, p=3 the relative indices 86,96,105 give normalized minimum [0.96917389,0.96923271] versus [0.61335315,0.61338852] for central consecutive additions. F52 independently encloses a minimum near 3.85068114×10^−506487 at M=2,000,000.

**Sources and artifacts.** 04–07, F34–70. Cross-cite O for the real convex argument for a single singular value. Start with placement.py, placement.log, large.py and large_final.log in the Run 104 register. F-P4 owns the application to chain data.

## F-P3 | Spectral Twins, Invisible Springs and the Information at a String’s Ends
**Status** Unconditional · **Priority** highest

**Central question.** What creates equal spectra or invisible joints in positive mass strings, and which labelled-end measurements recover the hidden orientations?

**Lead results.** F105-1–3 give minimal binary twins and the interleaving construction. F105-7/8 replace multiple modes by a calibrated end readout. F105-22–32 explain the contrast-specific families using endpoint differences, cycle cuts and blind springs. The first nonuniversal binary case is length 24, correcting 26. Fixed-end and free-tip counts refer to distinct boundary conditions.

**Section outline.** 1. Minimal examples and continuants. 2. Interleaving, orientation bits and a single-drive decoder. 3. Joining modules and blind springs. 4. Contrast-specific exceptions. Appendix on census coverage, construction overlaps, native refusal and bracket repair.

**Strongest worked example.** The eight-site pair 12112212 and 12212112 agrees in the all-parameter path pencil with zero-dimensional constant intertwiner space. Then F105-4 shows how labelled ends resolve an 80-site family, with all 64 checks and final ratios near 1.01125846 and 0.98886688.

**Sources and artifacts.** 08–09, F105-1–32, 52–54 and 85. Start with native8.json, native8B.txt, modes.log and extend.log in the Run 105 register. F-P1 treats the corresponding transfer identity in the optical setting. Cite ONE-P6 for related starlike networks, keeping its port-loading assumptions separate.

## Contributed sections in peer manuscripts

**ONE-P3 | Positive spectra on ordered grids.** Section in *Sparse positive spectra on finite and separated grids*. Ask which supports attain the largest possible ambiguity under unequal component tolerances. Start with a common alternating error vector, reduce a finite grid to consecutive windows, then compare separated continuum grids. Use ONE-X/Y with 106-F-Y here once. The worked example d=6 has packed-bound to actual-error ratio 71/83 on positive half-steps at the limiting lower endpoint zero. The exact finite scan and failed backend belong in an appendix. Sources R–V, Y–AA, ONE-04/06/07/14 of Run 104, ONE-57 of Run 105, ../ONE/REPORT.md and moments.log.

**3-P6 (THREE) | Pilot inversion on an unbiased ring.** Section 14 belongs with T3-65. Ask how two observation speeds separate size and trapping scales. Derive the strictly increasing pilot limit θ coth(θ/2), then carry the slow logit error O_P(d^(1/4)/M) into calibration. In T3-82 at B=64, the limiting adaptive risk is about 0.08158819 versus a passive interval [0.09099502,0.09117946]. Source F105-84 retains the exact scaling domain. See ../../reading/07_RESULTS_INDEX.md and ../THREE/REPORT.md.

## Concordance of previous titles

The table maps the exact working titles before consolidation. The two initial editorial files are working_index.md and overview_initial.md. The frozen snapshot records the evidence available at that transition. Shared production artifacts are overview.md, routes.txt, main.md, bridges.md, build.py, READING_NOTES.md, outbox.jsonl, ../../../readings.txt, MANUSCRIPT_INDEX.md and REPORT.md. Source paths resolve under the register roots. The original sections follow the new derivations as a claim-level crosswalk. Incoming handoffs are in ../ONE/outbox.jsonl, ../THREE/outbox.jsonl and ../../board/OPERATOR.jsonl.

| Proposal | Previous title | Consolidated home | Role |
|---|---|---|---|
| 01 | When optical stacks have identical transmission | F-P1 | Sections 1–3 on collisions and complementary observables |
| 02 | Sharp noise thresholds for quarter-turn mirrors | F-P1 | Section 4 on sharp noise thresholds |
| 03 | How many bits can a reflector carry? | F-P1 | Section 5 on precision and erasures |
| 04 | Extremal Fourier intervals and rectangular spectra | F-P2 | Main paper, sections 1–2 |
| 05 | Which normalization gives the unequal-rectangle prefactor? | F-P2 | Companion note on unresolved normalization |
| 06 | A million-dimensional singular value from eight moments per axis | F-P2 | Appendix A on large-scale certification |
| 07 | Placing additional Fourier samples at Hermite roots | F-P2 | Section 3 on optimal additions |
| 08 | Spectral twins and the measurements that separate them | F-P3 | Main paper, sections 1–2 |
| 09 | Blind springs, cycle cuts and exceptional mass ratios | F-P3 | Sections 3–4 on blind joints and contrast |
| 10 | How many low-frequency coefficients locate defects? | F-P4 | Sections 1–2 on Taylor readout |
| 11 | Node-free quadrature measurements for sparse changes | F-P4 | Main paper, sections 3–5 |
| 12 | Why arbitrary Laplace rates can fail | F-P5 | Sections 1–3 on arbitrary rates |
| 13 | Fewer probes through adaptive endpoint decisions | F-P5 | Main paper, sections 4–5 |
| 14 | Calibrating the pilot in adaptive ring measurements | 3-P6 | Pilot calibration subsection beside T3-65 |

## Crosswalk of new findings

The section labels below map each new finding once. F-P2 and F-P3 also cite shared derivations from F-P4 and F-P1 respectively. The map is reproduced from findings.txt.

| Findings | Home | Placement |
|---|---|---|
| A B C M N O P Q | F-P4 | Lead derivations, error laws and precision design |
| W X | F-P4 | Appendix on 441 checks and implementation repairs |
| D | F-P1 | Section 5, bit overhead from F-P2 |
| E F G H | F-P1 | Sections 1–2, shared determinant and paired native comparisons |
| I J K | F-P1 | Section 3 and census appendix |
| L | All | Shared methods appendix and provenance correction |
| R S T U | ONE-P3 | Grid reduction and optimal separated supports |
| V Y | ONE-P3 | Failed general comparison and exact offset threshold |
| Z AA | ONE-P3 | Integer enumeration appendix and superseded backend |
| AB AF AG | F-P5 | Section 3, short spans and the common-rate count |
| AC AD AE | F-P5 | Sections 4–5, strength assumptions and probe budgets |

## How to read the original open and diagnostic entries

Each of the 23 original Open / Diagnostic records appears once in this guide. Their exact historical wording follows in the register. The reconciliation table is in corrections.txt.

| Paper | Source IDs | Use in the manuscript |
|---|---|---|
| F-P1 | F12 | The missing import and the factor-four normalization error are superseded. Use squared numerator 32 at threshold and the corrected F8 certificate. |
| F-P1 | F13 | The exact large-length closest spacing at h=1/2, z=i is open. The coherent boundary reconstruction answers a different observation question. |
| F-P1 | F20 | The coarse display rounded squared distances to zero. F19 uses narrow crossing brackets and exterior witnesses for the ten-sheet phase. |
| F-P2 | F40 F48 | At size 192 use the inverse ratio. For the size-384 recurrence use the corrected lag order and F47 residual certificate. |
| F-P2 | F44 F49 F50 F65 | F45–46 settle the proportional exponential rate. Treat odd and even prefactors conditionally under the monic inputs. Growing sublinear excess and the normalization comparison remain open. |
| F-P2 | F59 | The coefficient ratio is a large-order conjecture. The all-order expansion and finite coefficients remain separate. |
| F-P3 | F105-6 F105-9 | Use the complete outward endpoint bracket in F105-85 and the propagated difference in F105-10 for interval dependency. |
| F-P3 | F105-12 F105-25 | Interleaving completeness fails at length 24. Use F105-22 and the F105-27 cycle-cut construction after the exploratory ratio search. |
| F-P3 | F105-16 | The ordinary native comparison was refused. F105-17 gives the corrected family comparison. Both original returns remain in the register. |
| F-P4 | F105-38 F105-50 | Use n in the cross term and intersect the interval squared norm with nonnegative values, F105-39/51. |
| F-P4 | F105-59 | Both the all-grid and individual complex column comparisons are resolved in O and P. See §§16–17 of the paper. |
| F-P4 | F105-61 | The search skips indeterminate divisions. Use F105-60 for the exact strong two-tone collision. |
| F-P5 | F105-64 F105-66 | Use the positive Schur sign from F105-62. The selected determinant test can fail even where the full observations suffice. AC uses a mixed product and chosen rates. |
| F-P5 | F105-73 F105-74 | Keep the full three-rate question open. The sampled asymmetric search motivates F105-75. AB, AF and AG establish exact restrictions on a possible collision. |

## Supporting derivations and checks

## 106-F-O | Convex hull of sparse Fourier reconstructions
**Status** Unconditional · **Priority** highest

Let d=2k and let N>d distinct angles in an interval of width strictly less than 2π be given in order. Form the real d by N matrix of cosines and sines at frequencies 1/2,3/2,…,k−1/2. For any fixed real data y and any d-subset J let x(J) be the unique solution on J, extended by zeros. Then
**conv{x(J) : |J|=d} = conv{x(J) : J is a cyclic interval of d indices}.**
Consequently every convex loss on the reconstructed vector has a maximizer on a cyclic interval, even when it depends on positions. This conclusion uses just the common strict sign of all increasing maximal minors. Here that sign follows by adjoining conjugate exponentials and removing column phases. The determinant is a fixed nonzero factor times ∏_{i<j} 2 sin((θ_j−θ_i)/2), since the centered exponents cancel the Vandermonde phases.

**Proof.** First choose y generic so all d-subset solutions have no zero on their chosen indices, excluding finitely many proper hyperplanes. Maximize any strictly convex function on the finite set of solutions. For each missing index h, the unique dependence v up to scale on J∪{h} has alternating, nonzero coefficients by signed maximal minors. The vectors x(J)−(x_j/v_j)v for j in J are feasible solutions on the exchanged supports. If two ratios had opposite signs, x(J) would lie strictly between two such solutions, contradicting maximality. Hence the signs on J agree up to common reversal with the deletion of h from the alternating pattern. For d≥4 on the cyclic list of d selected signs, exactly one neighboring pair has equal signs, at the gap containing h. This includes deletion at an end because d is even. Thus all missing indices occupy the same gap and J is consecutive. For d=2, deletion between the two selected indices requires equal signs, while deletion outside requires opposite signs. Apply the argument to any linear functional plus ε‖x‖₂², then let ε decrease to zero. Equality of support functions gives the hull identity. Continuity of each finite linear inverse in y removes the generic assumption. Any smaller support can be padded.

## 106-F-P | Sharp weighted ℓ¹ resolution at every grid size
**Status** Unconditional · **Priority** highest

Use the unit-chain derivative of A with N=n+1≥2k+2 and arbitrary complex error radii t_l≥0. Set θ_j=(2j−1)π/N for 1≤j≤k and
a_l = [1/sin(θ_l/2)] ∏_{i≠l} (−1−cos θ_i)/(cos θ_l−cos θ_i).
The maximum of ‖x‖₁ over real vectors on ≤2k internal links with |(DZ(0)x)_l|≤t_l is exactly **Σ_l |a_l| t_l**. In particular a consecutive block maximizes each single-tone inverse column with freely chosen complex phase. This resolves both parts of F105-59. Complex errors use modulus, with reversed conjugate rows determined by the observations.

**Proof.** Enlarge to the full N-grid for an upper bound. For generic data maximize ‖x‖₁. On the exchange line of O, the previously missing coordinate contributes |λ v_h| at x+λv, so opposite exchange directions cannot both be maximizing or lower by convexity and the strict slope jump at zero. Thus the maximizing support is consecutive and the signs alternate when the support starts just after the gap. In passing through a grid wrap, lifting an angle by 2π flips its column, hence its coefficient. The equal signs at the original missing gap and opposite signs at the original wrap become an alternating list along the lifted interval. Center the block by rotations of each data component. Its nodes are now ±θ_j. Its alternating sign functional up to global sign has values ±(−1)^(j−1) on ±θ_j. It equals Σ_l a_l sin((l−1/2)θ) on these nodes. Indeed the sine matrix is symmetric, and for fixed j the function sin((j−1/2)θ)/sin(θ/2) is a polynomial of degree j−1 in cos θ. Interpolating at cos θ=−1 gives the asserted formula since sin((j−1/2)π)=(−1)^(j−1). The functional therefore bounds the norm by Σ_l |a_l| |y_l|, extending to all data by continuity. Conversely on a centered internal interval prescribe y_l=i sign(a_l)t_l. The inverse is real and its alternating functional attains the bound, so its ℓ¹ norm does too. Rotate back to the actual chain. This argument needs no density assumption.

**Agreement with F105-49.** For a positive node θ_l the factor in that source's product from the opposite node is cos(θ_l/2)/sin θ_l=1/(2 sin(θ_l/2)). Each other mirrored pair contributes (1+cos θ_i)/|cos θ_i−cos θ_l|. Summing the two nodes ±θ_l gives exactly |a_l|. Thus all t_l=1 give precisely the earlier L(N,2k), now also for N<4(2k)².

## 106-F-Q | Nonlinear stability and sharp detector allocation
**Status** Unconditional · **Priority** high

Let L=Σ|a_l|. For the calibrated quadrature experiment in B with τ≤1/4, two k-sparse changes with component differences bounded by t_l in their nonlinear data satisfy
‖u−v‖₁ ≤ Σ|a_l|t_l/(1−4τL)
whenever 4τL<1. Apply P to the derivative with radii t_l+4τ‖u−v‖₁ using F105-46. This makes the all-grid improvement available directly to the nonlinear experiment. For two fits to one noisy reading take twice the individual error bounds.

For t_l=c_l 2^(−b_l) with positive c_l and nonnegative bits totaling B>0, put w_l=c_l|a_l|. The unique continuous optimum b_l=max(0,log₂(w_l/λ)) uses the λ giving the budget by convex differentiation. With integer bits, at each step halve the largest current weighted residual. Indeed available future decreases on tone l are w_l/2,w_l/4,… and selecting the largest B across sequences respects each prefix up to ties. This solves the integer problem exactly for P's norm and the displayed sufficient bound. It complements the Euclidean allocation in N.

**Artifacts O–Q** — main.md, build.py, MANUSCRIPT_INDEX.md, REPORT.md, outbox.jsonl. The original question and checks are in ../../reading/08_RESULTS_INDEX.md (F105-45/46/49/55/59), ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md lines 350–410 and their source register entries. These deductions use the real Fourier representation, elementary minors and interpolation. No native return is needed for their generality.

## 106-F-R | Only sliding windows are needed for positive spectral dictionaries
**Status** Unconditional · **Priority** highest

Let A be a real strictly totally positive d by N matrix (every increasing square minor positive), d=2k≤N. Let two nonnegative k-sparse amplitude vectors differ by x and suppose |Ax|≤t componentwise, t≥0. For any convex loss F on nonnegative coordinates that is nondecreasing in every coordinate, the exact worst F(|x|) equals
max_{J contiguous, |J|=d} F(embed_J(|A_J⁻¹| t)).
Here the intervals are linear, leaving just N−2k+1 evaluations. There is no bound on total amplitude. The assertion holds for finite continuous F, including weighted ℓ¹, maximum and Euclidean losses. This is a sharp deterministic ambiguity law for fixed candidate grids. For two spectra consistent with the same componentwise error ε use t=2ε, attainable by their midpoint observation.

Indeed take all t_i>0 first. Every d-support inverse has checkerboard signs by cofactors. The same alternating data y_i=(−1)^i t_i reach every absolute bound simultaneously. Each solution has alternating nonzero signs and hence splits into two feasible nonnegative k-sparse spectra. Choose a maximizing support for F(|x|)+δ‖x‖₂² at this fixed y with δ>0. As in O it lies between two exchanges if any internal node is missing, since the alternating dependence skips that node and has equal signs across the internal gap whereas x has opposite signs there. Strict convexity forbids this. Send δ to zero and extend by continuity in t. Padding handles smaller supports. If F is convex and monotone but discontinuous at the boundary, the finite formula still follows directly for nonzero t since all solutions remain strictly alternating whenever any t_i>0. At t=0 only zero is feasible.

The theorem applies both to Run 104 ONE's decay readings A_ij=q_j^s_i (strictly increasing positive factors, increasing real times) and to the finite-grid positive pole readout A_ij=1/(s_i+λ_j) with increasing positive loads and increasing nonnegative poles and known background. In the former case any square determinant is nonvanishing by repeated Rolle differentiation of exponential sums after dividing out the lowest exponential. Its sign is positive by continuity from ordinary integer exponents. In the latter case use the Cauchy determinant, two positive Vandermonde factors over the product of sums. This connects the measurement papers to a common worst-case algorithm. The grid assumption matters because arbitrarily close continuum nodes permit unbounded mass cancellation.

**Artifacts** — main.md, build.py, outbox.jsonl, ../../reading/01_RESULTS_INDEX.md lines 5–29 and 90–119, ../../reading/05_RESULTS_INDEX.md lines 31–36, ../ONE/REPORT.md (R106-ONE-M onward for load models). The finite-grid reduction follows from the argument here.

## 106-F-S | The worst separated continuum grid
**Status** Unconditional · **Priority** high

In R use the first d moments (times 0,…,d−1) or d distinct positive Cauchy loads. Let the candidate nodes range over [a,b], 0<a<b, with spacing at least Δ>0 across the union of both supports and b−a≥2(d−1)Δ. For the unweighted ℓ¹ loss, or any permutation-invariant coordinatewise nondecreasing loss unchanged by zero padding, the sharp worst case is the packed grid z_j=b−(d−j)Δ. On this grid take alternating data as in R. The spacing assumption is on the union. Constraints internal to each individual source would still permit two nodes of opposite signs to collide.

Pad any smaller support with zero entries until it has size d. At fewer than d sites, open Δ-neighborhoods cannot cover the entire closed interval, since their total length is at most b−a. The same theorem holds with only b−a≥(d−1)Δ when the support already has size d or admits such padding. The inverse moment row j has coefficient magnitudes given by the coefficients of ∏_{h≠j}(X+z_h) divided by ∏_{h≠j}|z_h−z_j|. Replacing the nodes by the top d packed nodes increases the numerator coefficientwise and decreases the denominator. For the Cauchy inverse the (j,i) magnitude is
∏_h(s_i+z_h) ∏_{q≠i}(s_q+z_j) / [∏_{h≠j}|z_h−z_j| ∏_{q≠i}|s_q−s_i|],
with the same ordering. The checkerboard signs realize simultaneous equality for all component bounds on the packed grid, exactly as in R. The unused extra space is only a sufficient padding condition.

**Artifacts** — main.md, build.py and R's sources. The construction gives a continuum counterpart to the grid manuscript. The shorter-interval case without padding is treated separately below.

## 106-F-T | Removing the padding assumption by optimal row selection
**Status** Unconditional · **Priority** highest

For the Cauchy model and ℓ¹ loss in S the sharp conclusion holds already for b−a≥(d−1)Δ, including nonextendible supports of fewer than d sites. Allow p≥d distinct increasing positive loads. For a fixed m≤d and the top m packed nodes let A be their p by m Cauchy matrix. For ℓ¹ loss, the sharp value is exactly min_I 1ᵀ|A_I⁻¹|t_I over m-row choices I. Maximizing over m is unnecessary since the top m are nested in the top d. The d-node packed choice therefore attains the full bound.

Indeed the linear objective with alternating coefficients σ_j=(−1)^j over |Ax|≤t has dual min Σ_i t_i|w_i| subject to Aᵀw=σ. Splitting w into positive and negative parts gives an optimal basic solution using at most m rows, padded to m. By strict total positivity w_I=A_I^−ᵀσ has strictly alternating signs and all entries nonzero. Hence complementary slackness gives A_I x=t_I sign(w_I) and x has the desired alternating signs (or is zero). The absolute inverse upper bound on this same subset holds for every other sign pattern, establishing the formula. Moving any m separated nodes to the top packed m weakly increases each of these bounds by the Cauchy formula in S. The optimizing signed solution is feasible for two nonnegative sources of size ≤k. Padding the packed solution by zero on the remaining bottom nodes leaves every measured value unchanged. This gives the sharp result independently of how much unused space the original nodes have.

**Artifacts** — main.md, build.py and R's sources. The fixed-support dual selection applies to both strictly totally positive designs. Extension to arbitrary moment row subsets requires the comparison discussed next.

## 106-F-U | Moment grids with uniform tolerances
**Status** Unconditional · **Priority** high

For moments 0 through d−1 with b≤1 and nondecreasing tolerances, S also holds for b−a≥(d−1)Δ alone. For m actual distinct nodes, use the first m readings and S's coefficient comparison to dominate the absolute masses by those from the alternating first m data on the top m packed nodes. Add one lower packed node at a time. The absolute inverse row polynomial for an existing site z_j gets multiplied by (X+z_new)/(z_j−z_new). Its coefficient pairing with the tolerance vector cannot decrease since t_{i+1}≥t_i and z_j−z_new≤1. The added component is nonnegative. Continuing to d gives the sharp bound, saturated by alternating all d errors. This includes common absolute measurement tolerance on a separated decay spectrum.

**Artifacts** — main.md, build.py and R's moment sources.

## 106-F-V | Limits of the row comparison
**Status** Open / Diagnostic · **Priority** medium

For arbitrary tolerances and short intervals without padding, the moment extension was initially unresolved here (resolved by Y). Copying T verbatim fails already for the one-row time-one inverse 1/z, which decreases as the node moves upward. Adding a node can also decrease an old constant coefficient since the multiplier at zero is z_new/(z_j−z_new), below one when z_j>2z_new. These are failures of two comparison steps. They do not decide the global optimum. T's finite row-minimum formula still applies on each fixed moment support by strict total positivity.

**Artifacts** — main.md, build.py and S–U above.

## 106-F-W | Independent interval check of both sharp error laws
**Status** Unconditional · **Priority** high

Using Run 105's unchanged 108-trit routines, all 441 pairs 4≤N≤44, 2≤d≤N−2 even gave overlapping enclosures in three comparisons. The sine extrapolation sum in P matched the original product L. The direct inverse on the centered interval with t_l=1+((7(l−1)+3) mod 5) had alternating signs and its ℓ¹ norm matched P. Its squared Euclidean norm matched M, with the same extremizer for both. E.g. at N=44,d=42 the logged respective intervals are [496.458554856169,496.458554856170], [1492.727425546815,1492.727425546816] and [63022.253309881701,63022.253309881702]. This check tests the explicit extremizer and normalization. The general comparison across supports is O–P.

**Artifacts** — compare4.py, compare4.log, compare4.err (empty), main.md, build.py. Run python3 -B compare4.py from this folder. Under ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/ it imports sharp_lib.py, column.py, probe.py and samcalc_v3_0.py (verified against ../../reading/01_samcalc_v3_0.py relative to that source folder). No native operation accepts the continuum sine-product formula with paired-column interval reconstruction as one comparison. This is an independent check using the original instrument.

## 106-F-X | Three superseded comparison implementations
**Status** Open / Diagnostic · **Priority** low

The first implementation reversed the sign convention for centered output and stopped at N=4,d=2. The next used sin(2πj/N) where M requires sin(πj/N), giving 16 versus 54.62741699… for the squared norm at that same pair. After repair, the first three pairs succeeded before a negative exponent of integer −1 introduced a floating point sign at N=6,d=4. Using k+j in place of k−j for parity kept all signs integral. W is the completed retest. No task was declared as a Duck control.

**Artifacts** — compare.py, compare.log, compare.err, compare2.py, compare2.log, compare2.err, compare3.py, compare3.log, compare3.err and W's successful files and imports.

## 106-F-Y | The missing moment and its sharp offset threshold
**Status** Unconditional · **Priority** highest

This resolves the general extension left in V in the negative. The construction is shared with ONE (handoffs near 1073 and 1100 seconds). Put m=d−1 odd ≥3, with spacing units Δ, interval [ε,m+ε] in those units and m sites t+j, 0≤j<m, ε<t<1. Signed interpolation weights at 0 are x_j=(−1)^j P(t)/[(t+j)j!(m−1−j)!], P(t)=∏_{j=0}^{m−1}(t+j). Their positive and negative parts have sizes k and k−1. Moments 0 through m are (1,0,…,0,P(t)), the last by the interpolation remainder at 0. Multiply moment l by Δ^l to restore any physical scale. The proposed d-node packed grid with tolerances given by these absolute moments has envelope H(ε)+2^m P(t)/m!, where H(ε)=Σ_j ∏_{i≠j}(ε+i)/[j!(m−j)!] on indices 0 through m, H(0)=1. This follows by summing absolute constant and leading Lagrange coefficients. Its actual supremum cannot exceed that envelope.

At ε=0 the m-site advantage over the envelope divided by 2P(t)/(m−1)! is exactly
D(t)=Σ_{j odd} binom(m−1,j)/(t+j) − 2^(m−1)/m.
Indeed total variation equals one plus twice the negative mass. D decreases strictly. At t=1/2 Jensen's inequality on the odd binomial distribution gives D≥0, strictly for m>3. Its mean is (m−1)/2 by symmetry. At t=1 the binomial sum is (2^(m−1)−1)/m. Thus a unique threshold t* lies in [1/2,1), with equality at the left only for d=4. Every fixed 0<t<t* retains a strict gain for small positive ε and small positive perturbations of the zero tolerances. The scale can put the entire example in (0,1]. This contrasts with uniform tolerance U. For m=3 the choice t=1/4 yields 17/8 against 31/16 at ε=0.

Moreover 1−t* ∼ m/2^m. By the mean value theorem the gap is 1/(m |D′(ξ)|) with ξ between t* and 1. Under the odd binomial distribution J, E[(ξ+J)^−2]∼4/m² uniformly in this interval. Indeed outside a fixed relative neighborhood of m/2 the binomial tail is exponentially small by the exponential moment bound (conditioning costs a factor two), while the integrand is bounded and the relative neighborhood can shrink after the limit. Hence |D′(ξ)|∼2^m/m². The threshold concerns this explicit witness family.

**Artifacts** — main.md, build.py, outbox.jsonl, ../ONE/outbox.jsonl, ../ONE/REPORT.md, and the finite check below. V is the earlier diagnostic, superseded as to the open question.

## 106-F-Z | Exact finite comparison across moment sign regions
**Status** Unconditional · **Priority** high

An independent integer enumeration for d=4,6,8,10 compared the d-node packed ℓ¹ bound against signed atomic data on integer sites at separation at least 2. Endpoints were [a,a+2(d−1)], a=0 or 1. Candidate sites were strictly positive, including when the reference grid started at zero. For every support of size m, annihilate each choice of m−1 distinct moment rows among 0,…,d−1 by fraction-free elimination. Every such null vector has alternating signs by positivity of generalized Vandermonde minors, hence permits the required split. The ratio tested is the packed absolute inverse bound using the observed absolute moments as tolerances divided by total variation. For a fixed support this tests the minimum: partition its vector space by the signs of all moments. Each cone is pointed by full rank. On the cone the numerator is linear and the denominator subadditive, so a minimum is attained on a ray. Active moment constraints there have rank m−1. The script counts opposite rays once.

Across 20,719 supports and 3,424,732 support and row choices the minimum ratios for a=0 in ascending d were 1, 71/83, 445/523, 12283/14051. Each minimum occurs on the odd sites 1 through 2d−3 with moments 1 through d−2 zero. These are precisely Y's half-step cases. At a=1 all four minima were 1. The full per-size minima and witnesses are in moments.log. Rescaling all sites into [0,1] scales matching moment rows on both sides and preserves each ratio.

**Artifacts** — moments.py, moments.log, moments.err (empty), summarize_checks.py, moments_summary.txt, main.md, build.py. Reproduce with python3 moments.py 4 6 8 10 then summarize_checks.py on the saved stdout moments.log. This independent calculation uses integer determinants. No native menu operation enumerates separated support and moment sign cones.

## 106-F-AA | Superseded integer backend
**Status** Open / Diagnostic · **Priority** low

The C++ enumeration did not compile because boost/multiprecision/cpp_int.hpp was unavailable to the compiler. No mathematical output came from that attempt. Z used built-in arbitrary-size integers instead.

**Artifacts** — moment_check.cpp, moment_check.sh, moment_check.log, moment_check.err and Z's replacements.

## 106-F-AB | Three arbitrary positive rates suffice on five consecutive possible links
**Status** Unconditional · **Priority** highest

A partial answer to F105-73 for paper 12. Consider two chains with identical known positive masses and wall links, positive internal compliances and exact full endpoint Laplace readings. If the differences are confined to a block of at most five consecutive internal links, equality at any three distinct positive rates forces equality everywhere. The block need not be specified in the data. For example this covers every chain of at most six masses without a sparsity condition. For the general question of two three-change candidates the support union can extend further. No conclusion for that entire range is assumed.

Use F105-62 to strip common exterior factors and put t=s². A block shorter than five or with fewer than five actual differences already follows from F105-62. Label five positions 1 through 5. In the dual path put g_j equal to the reciprocal of the intervening mass in gap j for j=1,…,4. Let D be the three by three tridiagonal Dirichlet stiffness on positions 2,3,4 with diagonal g_{i−1}+g_i and adjacent entries −g_i. Write R=diag(r₂,r₃,r₄), H=D+tR. The two-port stiffness of this block has entries
L=g₁+t r₁−g₁²(H⁻¹)₁₁, U=g₄+t r₅−g₄²(H⁻¹)₃₃, C=−g₁g₂g₃g₄/det H.
These are direct Schur complements, equivalent to the transfer since C≠0. They agree at each measured t, and at zero by the common gaps. Hence the cubic det H agrees identically. Its three roots are simple and strictly negative since R⁻¹ᐟ² D R⁻¹ᐟ² is positive definite and irreducible tridiagonal (the eigenvector is determined by its first entry).

Write primes for the second chain, f=(H⁻¹)₁₁ and h=(H⁻¹)₃₃. Multiplying L−L′ and U−U′ by the common determinant gives degree-four polynomials with the same four distinct roots and nonzero leading coefficients since both outer links differ. Thus they are proportional. At each pole the residue differences of f and h satisfy Δf_res=λ Δh_res with the same nonzero λ. Neither difference vanishes there by the degree-four factorization. In each chain the residue matrix of H⁻¹ has rank one and positive endpoint diagonal entries. The cross entry is g₂g₃/det H in both, so at every pole the positive diagonal residues A,B and A′,B′ obey AB=A′B′. Consequently λ=(A−A′)/(B−B′)=−A/B′. All poles therefore give f=−λ h′, since both functions vanish at infinity.

After normalizing by the leading behavior at infinity, this identifies the left diagonal resolvent of R⁻¹ᐟ² D R⁻¹ᐟ² with the right diagonal resolvent for the second normalized matrix. These Jacobi matrices must be reversals. Indeed for an end resolvent m(t), 1/m=t+a−b²m_tail, so the constant and 1/t coefficient at infinity recover a and −b², the off-diagonal sign is fixed negative, and recursion gives the remaining matrix. The center diagonals therefore agree, (g₂+g₃)/r₃=(g₂+g₃)/r′₃, contradicting five actual differences. This establishes the assertion, including asymmetric common masses.

**Artifacts** — main.md, build.py, outbox.jsonl, ../../reading/08_RESULTS_INDEX.md F105-62/73, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md lines 451–470 and 526–564. The argument is a direct Schur and pole calculation.

## 106-F-AC | One more identifiable link at the same probe budget
**Status** Unconditional · **Priority** highest

Improve Run 105 F105-76 under exactly its assumptions. Known positive masses ≥m₀ and wall links, arbitrary final internal compliances ≥r₀>0. Full endpoint matrices at q≥1 positive Laplace rates with s_l²=2·6^(l−1)/(m₀r₀) distinguish every pair of chains differing at most at **2q+1** internal links. This is sharp for predetermined rates over sufficiently long chains. In F105-77 take k=q+1 and n≥2k+1. Arbitrarily small reflected changes on disjoint opposite supports give a pair differing at most at 2q+2 sites with equal data at any q fixed rates. Use a floor strictly below the unit baseline. The usual fixed count for k unknown changes remains k because their union can have 2k sites.

**Derivation.** At any measured t=s² propagate two force and slope solutions in the two candidate chains. The determinant of these columns increases at site j by t times the compliance difference times the product of the two forces. Common gaps preserve determinant. Equal complete transfers imply equal initial and final determinants for **any** pair of starting columns, since the same determinant-one map acts on both. Thus any pair gives a homogeneous equation in the differences, including one solution started at each end. The earlier right-start rows in decreasing rate order and left-start rows in increasing order each use the product of both candidates' forces. Insert between them at the lowest rate a row using a left-start force from the first chain and a right-start force from the second. Starts are unit force and zero slope, with slope sign reversed for backward propagation.

At an adjacent site step let f_A,f_B denote forward multipliers and b_A,b_B backward multipliers. All are ≥3 at the lowest rate since each is at least 1+tm₀r₀. Across the three central rows the rightward ratios are 1/(b_A b_B), f_A/b_B, f_A f_B. Their successive quotients are ≥9. Same-direction comparisons follow from the F105-76 bound mt r_j ≤ multiplier ≤ mt r_j(1+2/(tm₀r₀)) for a gap of mass m, giving at least threefold growth per factor between rates. Multiplying over skipped sites preserves the bound. For h≤2q+1 discrepant links take any h consecutive rows. Scale each next column relative to its predecessor by the reciprocal geometric mean of their ratios on the two adjacent diagonal rows. Off-diagonal entries at distance j are then at most 3^(−j) times their row diagonal. Finite geometric tails give strict diagonal dominance. Hence no nonzero discrepancy survives.

## 106-F-AD | A shorter adaptive schedule and a list-size bound
**Status** Unconditional · **Priority** highest

For k≥2 known-baseline changes with the floor in AC, use q=floor(k/2) full rates as above. Each trial support of size ≤k now admits at most one positive candidate; this follows from k≤2q+1 for comparisons on the same support. Enumerating supports gives a finite list. A final adaptive left scalar separates the list because distinct chains have different rational left-end resolvent functions by F105-81. Thus **floor(k/2)+1** rates suffice, improving k−1 for k≥5 under the stated floor. For k=1 one full rate suffices. ONE's finite-menu construction (R106-ONE-L) applies to any such list. In particular testing 1+(2n−2) binom(L,2) distinct positive squared rates for L candidates suffices since each nonzero cross-multiplied scalar difference has degree at most 2n−1 and already vanishes at one initial rate. The menu is searched on predictions. Only the selected scalar is measured.

More generally if q<k and k≤2q+1, any two distinct survivors with change sets S,T must satisfy |S∪T|≥2q+2. If n−1≥k, pad each support to size k. Then any subset of size j=2k−2q−1 occurs in at most one padded support. Thus L≤binom(n−1,j)/binom(k,j). For q=k−1 distinct survivors must have full disjoint k-supports and L≤floor((n−1)/k). This connects fixed schedules to the scalar selection cost. The optimal adaptive count for general k remains open.

**Artifacts AC–AD** — main.md, build.py, outbox.jsonl, ../ONE/REPORT.md lines 82–89, ../../reading/08_RESULTS_INDEX.md F105-62/76/77/81/83, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md lines 451–470, 568–592, 615–634. The new step is the mixed force row. No additional engine task was needed.

## 106-F-AE | Isolated defects with no final stiffness ceiling
**Status** Unconditional · **Priority** highest

Suppose the known finite baseline has minimum internal compliance r_b>0, and each candidate's actual change set contains no neighboring links. Final compliances need only be positive. Then the adaptive bound floor(k/2)+1 in AD holds using r_b in place of the unknown final floor. Within a fixed trial support any two distinct discrepant positions have a strictly intervening unaltered link. In both directions the multiplier comparison at this intervening site supplies the same factors as AC. All other multipliers are ≥1 and nondecreasing in t, since the incoming slope ratio evolves by z↦(z+t r)/(1+m(z+t r)), starting at zero. Thus the proof of AC over the selected positions and AD's finite-list argument apply. For k=1 one full rate suffices by F105-62's stripping argument on a pair of possible positions.

In fact **k fixed rates** t_l=s_l²=4·18^(l−1)/(m₀r_b) distinguish the whole isolated class. Use just the original 2k pure rows of F105-76. At an unaltered link in one chain the multiplier across a same-direction rate step grows by at least 18/(1+2/4)=12. From one discrepancy to the next in either direction, at least one multiplier traverses a baseline site. Indeed if the starting discrepancy is changed in both chains the next physical site is unchanged in both, and cannot be a discrepancy. Otherwise the starting site itself is unchanged in at least one. The central row comparison uses a forward and backward factor each ≥5, one per direction. Thus adjacent cross ratios improve on the required factor nine. The same fixed design rules out any pair with disjoint change sets even if neighboring sites can change. For n≥4k+1 the fixed count is sharp on unit chains by F105-77 using every other position to the left of center and its reflection. For any increasing positive distances and positive rates the sinh kernel is strictly totally positive by its positive odd-power series and Cauchy–Binet. Thus k−1 fixed rates admit an arbitrarily small nonzero mirrored alias by the implicit function theorem. There are enough strictly left positions since floor((n−1)/2)≥2k.

**Artifacts** — main.md, build.py, outbox.jsonl, source entries F105-62/76/77/81/83 and AC–AD above. The fixed design requires no change-magnitude bound.

## 106-F-AF | A general bound on the number of common rates
**Status** Unconditional · **Priority** high

For two distinct positive chains let ℓ be the inclusive span from the first to the last unequal internal link, retaining equal links inside. There are at most max(0,ℓ−3) common positive Laplace rates for the full two-port matrix. For ℓ≤2 strip all outside factors and use the single-link shear or F105-63. For ℓ≥3 suppose p=ℓ−2 positive rates coincide. Repeat the Schur description of AB with p interior sites. The cross entry forces det H to agree at these p points and at zero, hence identically. Multiplying the difference of left entries by the common determinant gives t(r₁−r′₁)det H plus a polynomial of degree ≤p−1. Its two highest coefficients have the same strict sign since det H has positive coefficients. But this degree p+1 polynomial vanishes at zero and the p distinct positive points, which requires opposite signs. This shortens the five-position argument and improves the finite rate menu of ONE-Z. The pole calculation in AB remains useful for AG.

In particular for L candidates already matching q≥1 full rates, any 1+Σ_pairs(ℓ−3−q) distinct fresh positive squared rate choices contain a rate at which every predicted full pair differs. At that rate testing the scalar on vectors (1,h) excludes at most two values of h per pair by a nonzero real quadratic. Choose the separating rate and h before the single final measurement. This variant needs coherent endpoint access.

**Artifacts** — main.md, build.py, outbox.jsonl, ../ONE/REPORT.md R106-ONE-Z, ../ONE/outbox.jsonl and AB's sources.

## 106-F-AG | Six consecutive positions with an equal interior product
**Status** Unconditional · **Priority** high

Continue AB with six positions and any three distinct positive squared rates t_i. If the four strictly interior final compliances have the same product in both candidates, identical readings imply equality. In particular this eliminates every six-position reflection with common symmetric exterior, and applies also to asymmetric gaps. Shorter spans are covered by AF. Write D for the interior stiffness, R for its compliance diagonal, H=D+tR and P=det H. The common leading coefficient and equality at zero and the three points imply identical P. Normalize by the fixed diagonal of D so the interior has diagonal h_j=1+t y_j, y_j=r_{j+1}/D_{jj}, j=1,…,4, and neighboring entries −a,−b,−c. Let F denote the normalized determinant.

The differences of trailing and leading size-three minors are nonzero constant multiples of t I(t), where I is the quadratic interpolant to F at the three t_i. Indeed the differences vanish at zero and equal a constant times t_i F(t_i) by the two measured diagonal entries and the differing outer compliances. If F has leading coefficient A and roots −λ_j, then
F−I=A(t+Σ λ_j+Σ t_i)∏(t−t_i).
Thus I never vanishes at a root of F. As in AB the equal cross residues and fixed proportionality of diagonal residue differences imply the two normalized Jacobi matrices are reversals. Consequently the y lists are reversals and a=c, by matching their normalized negative off-diagonals.

In one chain the trailing minus leading minor now equals
t[(y₄−y₁)G−a²(y₂−y₃)], where G=h₂h₃−b².
Hence at all three points F is affine in G. This is impossible by the nested determinant convexity in F105-75: G is the central positive two-site determinant and F/G the determinant of the positive Schur complement. For completeness put u=G′/G and let λ be the larger eigenvalue of the central block's normalized derivative. Then (F/G)″≥−2λ(F/G)′ by the Schur derivative bound, and 2u−G″/G′−2λ>0 since the second eigenvalue is positive. Therefore the derivative of F′/G′ is positive. No line in G can meet F at all three points. The remaining six-position possibility has unequal interior products. Longer spans remain in F105-73.

**Artifacts** — main.md, build.py, outbox.jsonl, AB and AF, volume 08 F105-75 including ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md lines 553–564.


## FOUR | Where to measure and what the readings identify

All claims here concern mathematics outside SAM. Entries A–D derive consequences across the two runs. The following catalogue groups earlier results into papers. The source register retains individual statuses, including corrections. Use the run number with each local ID.

## 106-F-A | The hardest sparse changes in a vibrating chain
**Status** Unconditional · **Priority** highest

For the lossless unit chain of F105-45 with n≥2k+1, N=n+1, d=2k, let Z be the normalized quadrature data with free motion removed. For real differences x of two k-sparse internal changes, the exact minimum of ‖DZ(0)x‖₂/‖x‖₂ is s/√2, where s is the smallest singular value of the unnormalized contiguous d by d N-point DFT block. Full supports attaining this minimum must be consecutive. This Euclidean result works through dense fractions. F105-49 gives the different maximum-complex-error to ℓ¹ norm for N≥4d².

Indeed the rows exp(i(2j−n)(2l−1)π/(2N)), l=1,…,k, preceded by reversed conjugates, have successive ratios exp(iπ(2j−n)/N). Removing row and column phases leaves consecutive Fourier frequencies. On any d links the stacked Gram matrix is real, twice the realified measurement Gram. Thus the complex minimum has a real minimizer in the original stacked coordinates. Transpose F34 and pad smaller supports to d. Its strict comparison applies since 2≤d≤N−2. An internal interval exists and its real minimizing vector splits into two signed k-sparse changes, scaled small enough for positivity. This gives both directions. In fact each leading product of h inverse singular values of the realified square measurement is bounded by 2^(h/2) times the corresponding contiguous inverse product, simultaneously attained there.

## 106-F-B | Dense defect resolution and a nonlinear noise radius
**Status** Unconditional · **Priority** highest

With A's notation and α=d/N bounded away from 0 and 1, F37–38 give the sharp linear inverse constant
G=√2/s = exp(NE)/(2N) [1+7π/(24N sin πα)+O(N⁻²)],
where I(x)=∫₀ˣ log(2 sin πt)dt and E=−2[I(α/2)+I((1−α)/2)]. Use the actual fraction at each N. The certified F52 value at N=2,000,000 therefore transfers directly by taking √2 divided by its interval, with k=500,000. This supplies a chain application of the million-square calculation.

For two such k-sparse changes u,v each of ℓ¹ norm ≤ρ put τ=2 tan((2k−1)π/(4N))ρ≤1/4. F105-46 bounds the nonlinear remainder difference in maximum modulus by 4τ‖u−v‖₁. Cauchy–Schwarz and A give ‖Z(u)−Z(v)‖₂ ≥ (1/G−4τ√(kd))‖u−v‖₂. A positive bracket gives an inverse bound, and two reconstructions fitting the same data to Euclidean tolerance ε differ by at most twice ε divided by that bracket. The subtracted term is a sufficient allowance.

## 106-F-C | Extra tones and worst-case recovery
**Status** Unconditional · **Priority** high

Measure the first m≥k quadrature tones with 2m<N. For α=2k/N and β=2m/N in a compact interior of 0<α<β<1, the worst minimum derivative gain g over supports of size ≤2k satisfies
log g=−N[E((β+α)/2)−E((β−α)/2)]+O(log N),
where E(x)=−2[I(x/2)+I((1−x)/2)]. The conjugate stacking in A now gives 2m consecutive rows, again with real Gram. Transpose and apply F46 to all row selections on the full grid for the lower estimate. A contiguous internal support realizes the F45 exponent for the upper estimate. The constant √2 does not change that exponent. This gives a proportional oversampling law without assuming finite rectangular extremality.

## 106-F-D | The precision price of a fixed number of lost or corrupted optical readings
**Status** Unconditional · **Priority** high

In F32 take r=e+2f≥1 fixed, K=M−r, B=ceil(B*) from F35 and L=ceil(√B). For the transparent-site binary stack and nearest component rounding, D=32MLB·2^ceil(N/(2K)) suffices. Thus ceil(log₂ D)=ceil(N/(2K))+(3r−1)log₂(M)/2+O_r(1), since B*−1∼(2M/π)^(r−1)/(r−1)! and B*=2 for r=1. This makes the growing-array overhead of this construction explicit. F32's packing argument bounds the leading message term, leaving optimal overhead open.

**Artifacts for A–D** — Derivations in `bridges.md`, reproduced by `build.py` in `MANUSCRIPT_INDEX.md` and `REPORT.md`. Handoffs in `outbox.jsonl`. A uses F34 and F105-45/49, B adds F37/38/52 and F105-46, C uses F45/46 and F105-45, D uses F32/33/35. See corresponding register entries for exact supporting paths and both source REPORT.md files, especially Run 105 lines 350–394 and Run 104 lines 393–461. No new native task is involved in these deductions.

## 106-F-E | Interleaving in the bonds of an optical stack
**Status** Unconditional · **Priority** high

For a sign word s define y_j=s_j s_{j+1}. Integrating these adjacent products recovers s up to a common sign and takes reversal to reversal. For sign modulation u⊗v the bond word is exactly the F105-2 interleaving of y(v) with v_first v_last y(u), by separating internal and boundary gaps. Thus F1 block reversal has a simultaneous path interpretation. More specifically, assign either scalar label to each bond type. Reversing v reverses each interior word without changing the separators, preserving the path determinant by F105-2 and the optical transmission by F1. For k factors (1,±1,−1), the F4 family gives 2^(k−1) classes of simultaneous coincidences on 3^k sheets and 3^k−1 bonds. An interior word of two opposite signs reverses when its middle sheet flips, and every factor has fixed end signs. Induction through the separator labels therefore applies to every factor independently.

The two readouts have different formulas. For common sheet magnitude h, strip phase and normalization as in F1. The upper-left polynomial is Σ_S h^(2r(S)) z^|S| ∏_{j∈S} y_j over gap subsets S with r(S) nonempty runs. Each run switches channel at both ends and acquires the intervening phase, giving the stated product by telescoping. This connects paper 01 to 08 while preserving the distinct measurement conventions.

**Artifacts** — bridges.md, build.py, outbox.jsonl, volume 04 F1/2/4 and volume 08 F105-2 in the registers, including their original reports.

## 106-F-F | An exact optical transfer entry for a path with signed diagonal
**Status** Unconditional · **Priority** highest

Use symmetrically split gaps and unit determinant. A sheet with sign s has matrix [[exp(−iθ),sh],[sh,exp(iθ)]]/√(1−h²) for 0<h<1. In the orthonormal sum and difference basis this becomes H_s=[[a+sb,c],[c,a−sb]], with (a,b,c)=(cos θ,h,−i sin θ)/√(1−h²). For a word of m sheets, the lower-left entry of H₁⋯H_m equals c times the path determinant with m−1 diagonal terms 2a+b(s_{j+1}−s_j) and adjacent entries −1. Indeed if the running bottom row is (u_j,v_j), then u_{j+1}=(a+s_{j+1}b)u_j+c v_j and c v_j=(a−s_j b)u_j−u_{j−1} by determinant one. Start u₀=0,u₁=c. This identifies a coherent transfer combination calculable from a full transfer matrix.

The correspondence works both ways for polynomial identities. For sin θ≠0 the pair (2a,2b) ranges over an open set as h,θ vary. Equality of this entry for all settings at fixed length therefore equals spectral coincidence for all g of the path adjacency plus g diag((s_j−s_{j+1})/2), evaluating its characteristic polynomial at x=2a,g=2b. This supplies a second application of the F105-21 reduced test, distinct from ordinary one-sided transmission.

**Artifacts** — bridges.md, build.py, inputs.py, source registers F1, F105-20/21, and the two checks below.

## 106-F-G | Nine sheets with equal transformed entry but unequal transmission
**Status** Unconditional · **Priority** highest

For ++-+---++ and -+++--++- the eight-dimensional path comparison FOUR106_CROSS returned COMPLETED, spectral_equality_locus ALL_PARAMETERS, constant intertwiner dimension 0 and invertible_exists false. Hence the F entry coincides universally. The ordinary upper-left polynomial differs already at z². The bond sequences +---++-+ and -++-+-+- each have sum 0. Their adjacent-product sums are −1 and −5, so E gives first minus second coefficient 4h²(1−h²). Thus the two observables separate different data. The words are the orientation lists X, reverse-negate(X), Z and Z, reverse-negate(X), X for X=++− and Z its reversal, as in F105-20.

**Artifacts** — inputs.py, CROSS.json, CROSS.submitted.json, CROSS.return (full FOUR106_CROSS), bridges.md, build.py, outbox.jsonl. Ordinary native comparison, no control_outcome.

## 106-F-H | Flipping the last sheet
**Status** Control / Failed-as-declared · **Priority** medium

Local negative comparison against -+++--+++. FOUR106_FLIP returned COMPLETED, spectral_equality_locus ROOTS_OF_POLYNOMIAL with ascending [0,1], constant intertwiner dimension 0 and invertible_exists false. Only g=0 survives, also seen from the trace by telescoping. This checks sensitivity to the end sign. Both native calls were ordinary tasks with no control_outcome. The heading uses the local control category.

**Artifacts** — inputs.py, FLIP.json, FLIP.submitted.json, FLIP.return (full FOUR106_FLIP), bridges.md, build.py, outbox.jsonl and G's comparison files.

## 106-F-I | One phase suffices with the two complementary readouts
**Status** Unconditional · **Priority** highest

At h=1/2, θ=π/4 write the split-gap transfer as [[A,B],[conj B,conj A]]. Observe A (reciprocal complex transmission at these planes) and the real scalar C=Im A+Im B from F's lower-left entry iC. These determine the sign word exactly modulo reversed negation, even with length unknown. In fact Im B=C−Im A and (Re B)²=|A|²−1−(Im B)² by flux conservation. The two choices B and −conj B are realized by the original and reversed-negated stack, since reversal transposes and sign negation conjugates by diag(1,−1). Each full matrix gives at most one word by F5 applied to exp(−iθ)conj(B)/A after removing the exterior half gaps. Thus one additional sign of Re B distinguishes the two whenever distinct. A fixed point necessarily has even length, so odd lengths always have two orientations. Neither observable alone gives this general conclusion, by F2 and G.

For known length m a componentwise error strictly below 1/(4√2·3^(m/2)) in Re A, Im A and C still permits this recovery. Each product path has denominator 3^(m/2) and a phase exp(iqπ/4) with integer q of parity m for A and m−1 for B, since a switch has no phase. Each real component lies on a grid with step 3^(−m/2) for even parity or 3^(−m/2)/√2 for odd parity. Round A and C−Im A to their respective grids before the square root. The error on the latter is at most twice the input tolerance. This is a sufficient bound in transfer coordinates.

**Artifacts** — bridges.md, build.py, outbox.jsonl, G comparison files and registered F2/F5, especially Run 104 FOUR REPORT.md lines 71–82.

## 106-F-J | Exact finite census of complementary optical data
**Status** Unconditional · **Priority** high

Independent integer enumeration at I's settings covered lengths 1–21. At each m the joint key count equals (2^m+f_m)/2 where f_m=0 for odd m and 2^(m/2) for even m, exactly the fixed words of reversed negation. No extra collision occurred. At m=21 the counts for A, C and joint data were 524466, 1046296 and 1048576. C alone first lost a class at m=6 (35 versus 36), earlier than the all-parameter comparison in G. The CSV gives every length. Because the A and B grids differ by √2, the C key is the ordered pair of their imaginary numerators for fixed length.

**Artifacts** — verify.cpp, verify.csv, bridges.md, build.py, and F5. Reproduce with g++ -O2 -std=c++17 verify.cpp -o /tmp/four106verify then /tmp/four106verify > verify.csv. This independent check uses signed Gaussian integer pairs for the F5 recursion. The mounted 00b menu has no exhaustive signed optical word operation. The repository capabilities wrapper could not find CURRENT_REVISION/capability_menu.py at the repository root. The mounted full menu and installed MATHEMATICAL.md contract supplied the operation scope for G and H.

## 106-F-K | One coherent complex datum recovers every orientation
**Status** Unconditional · **Priority** highest

With the split reference planes and settings of I, impose the right transfer vector (1,1) and read the first component W=A+B at the left. This is a coherent boundary experiment requiring both travelling amplitudes. It identifies the full sign word including length. For fixed m, each component decomposes uniquely into its two rational grid numerators since their scale ratio is √2. For unknown m, even m gives coordinates in Q(√2) and odd m in √3 Q(√2), whose intersection is zero by independence of 1,√2,√3,√6. Flux gives |A|>|B|. Within either parity the respective coordinate subspaces for A and B are unchanged by length increments of two. Recover A,B separately and use I's F5 inversion. This eliminates the residual reversed-negation ambiguity by changing the boundary setting.

For known parity and length at most M of that parity, distinct readings have maximum component distance at least 3^(−3M/2)/4. Indeed a nonzero real or imaginary difference δ lies in (Z+Z/√2)·3^(−M/2). Conjugate just the √2 in that numerator to obtain δ'. Then |δδ'|≥3^(−M)/2. The conjugate either flips B or A, so |δ'|≤2·3^(M/2) by the maximum row sum √3 per sheet. For unknown parity, put L=ceil(M/2). Then 2·3^L δ is an algebraic integer in the biquadratic field. The three other embeddings have component differences bounded by the same 2·3^(M/2) before scaling. Thus |δ|≥(2·3^L)^−4 (2·3^(M/2))^−3 by the integer norm. Half either separation gives a strict sufficient noise radius. Neither estimate requires an analysis of shortest vectors.

**Artifacts** — bridges.md, build.py, outbox.jsonl and source F5. J tests the underlying grids. K follows by exact arithmetic.

## 106-F-L | Source concordance and path correction
**Status** Unconditional · **Priority** medium

The two mounted indexes match their original files byte for byte. The catalogue below assigns each of 72 and 85 local IDs once. Thirteen principal manuscript proposals and a supporting pilot subsection for THREE follow. The supporting subsection previously sat under endpoint decisions. It concerns the unbiased ring instead. F105-85 belongs with the spectral bracket, and F105-25/54 with the joint construction. The path scan recognized 120 and 134 distinct file references, respectively, among the extensions in audit_paths.py. All resolved after mapping method.md to the Run 104 root. The original local path assumption missed that reference. This checks file presence and coverage.

**Artifacts** — build.py, routes.txt, audit_paths.py, paths_initial.json, paths.json, READING_NOTES.md, ../../../readings.txt and both original indexes. Prefix the Run 104 method reference exceptionally as ../../../../Run_104/method.md. Current native source returns are ../../../../../ironclad-235-source-clock-20261105T181633Z/runs/duck/gen7_20261226T051356Z/native_returns/FOUR106_CROSS.json and ../../../../../ironclad-235-source-clock-20261105T181633Z/runs/duck/gen7_20261226T051356Z/native_returns/FOUR106_FLIP.json. Local full copies include a trailing wrapper locator.

## 106-F-M | Exact error law for unequal detector tolerances
**Status** Unconditional · **Priority** highest

In A, suppose each complex tone error is bounded in modulus by t_l≥0. Set w=(t_k,…,t₁,t₁,…,t_k), r=N−d, and define the positive d by r matrix
R_{jb}=∏_{0≤a<r,a≠b} sin((d+a−j)π/N)/sin(|a−b|π/N)
for j=0,…,d−1 and b=0,…,r−1. Then the exact maximum difference norm ‖x‖₂ over all real 2k-sparse inputs satisfying |(DZ(0)x)_l|≤t_l is
Φ(t)=√[(‖w‖₂²+‖Rᵀw‖₂²)/N].
The maximum is attained on an internal interval, allowing some coordinates to vanish. This gives a finite all-size replacement for spectral optimization with unequal noise. It concerns Euclidean output, complementing the ℓ¹ result in F105-49.

To verify, pad a support and center the node angles by a common shift. This rotates each observed coordinate independently and preserves conjugate pairing. Let V_{jl}=z_j^l on the selected nodes, l=0,…,d−1, and P=V⁻¹. After column phases are removed from the stacked map, inverse output has norm ‖Pᵀe‖₂ for stacked data e. Write [I A]=P times the selected full Fourier rows. Then N‖Pᵀe‖₂²=‖e‖₂²+‖Aᵀe‖₂². F34–35 give |A|≤R entrywise and A_{jb}=(−1)^(d−1−j)R_{jb} for a centered consecutive choice. Take e_j=i(−1)^(d−1−j)w_j. Even d ensures e_{d−1−j}=conj(e_j), hence the actual inverse before phase removal is real. All triangle inequalities are equalities. Splitting the support as in A realizes the derivative direction.

**Artifacts** — bridges.md, build.py, outbox.jsonl, F34–35 and F105-45/49 source register entries, especially Run 104 FOUR REPORT.md lines 420–455.

## 106-F-N | Optimal division of fractional bits between chain tones
**Status** Unconditional · **Priority** high

In M write w=St and Q=Sᵀ(I+RRᵀ)S/N. For continuously divisible nonnegative bit allocations b_l totaling B>0 and t_l=c_l 2^(−b_l) with c_l>0, the unique minimizer of Φ² satisfies t_l(Qt)_l=λ on funded tones and t_l(Qt)_l≤λ on unfunded ones. This follows from strict convexity in b (positive diagonal exponential terms, remaining terms convex) and the first-order conditions on a simplex. It connects the divisible precision theme of volume 01 to complex vibrations. At high B first solve u_l(Qu)_l=1 for u>0 by minimizing uᵀQu/2−Σ log u_l, coercive and strictly convex. Scale u to product 2^(−B)∏c_l. Once all scaled entries are below c_l this solves the allocation exactly. For integer B, flooring b and redistributing leftover bits gives Φ at most twice its continuous minimum by coordinatewise monotonicity and homogeneity.

For finite changes as in B, let measured differences be bounded by t componentwise. The derivative then obeys the box constraint t+4τ√d ‖u−v‖₂ 1. Subadditivity of Φ gives ‖u−v‖₂≤Φ(t)/(1−4τ√d Φ(1)) when the denominator is positive. Thus the same allocation minimizes this sufficient bound. The exact minimization above is for the derivative.

**Artifacts** — M and B above, bridges.md, build.py, outbox.jsonl, ../../reading/01_RESULTS_INDEX.md lines 45–64 (ONE-14/06/07 for the design theme), ../../reading/08_RESULTS_INDEX.md lines 119–130.


## Source bundles for the fourteen earlier proposals

The numbers below are crosswalk references. Files homes.txt and routes.txt generate the mapping. Each bundle retains its original priority and status.

### Bundle 106-F-01 | When optical stacks have identical transmission
**Status** Unconditional · **Priority** high

At equal gaps and h=1/2 the first collision modulo reversal and sign occurs at nine sheets. Reversing copies of one sign-modulated block preserves transmission by paired off-diagonal factors. Follow the ambiguity with reflection decoding.

**Artifacts** Run 104 FOUR entries 1-6 in the register, including every listed dependency. Source ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/REPORT.md, mount ../../reading/04_RESULTS_INDEX.md.

### Bundle 106-F-02 | Sharp noise thresholds for quarter-turn mirrors
**Status** Unconditional · **Priority** highest

At z=i and 1/√2≤h<1 the known-length minimax radius is Δ_n/2. A repeating ++−− prefix attains the extreme. Compare the stopping rule for unknown length, E_N²=(C−1)/(2H_{N−1}H_N), and extend to graded mirrors.

**Artifacts** Run 104 FOUR entries 7-20 7a 7b in the register, including every listed dependency. Source ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/REPORT.md, mount ../../reading/04_RESULTS_INDEX.md.

### Bundle 106-F-03 | How many bits can a reflector carry?
**Status** Unconditional · **Priority** highest

A cubic guard on paired dyadic strengths suppresses nonlinear echoes. At M roots of i, K=M−e−2f≥1 gives N/(2K)+O_{M,K}(1) fractional bits per component. Use D above for varying M and the 496-sign example as a worked decoder.

**Artifacts** Run 104 FOUR entries 21-33 in the register, including every listed dependency. Source ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/REPORT.md, mount ../../reading/04_RESULTS_INDEX.md.

### Bundle 106-F-04 | Extremal Fourier intervals and rectangular spectra
**Status** Unconditional · **Priority** highest

For consecutive modes, contiguous square samples maximize all leading inverse singular products. Derive the fixed-index asymptotic 2√2 M exp(−ME)(4M/π)^(j−1)/(j−1)! and distinguish the rectangular exponent from prefactor questions. Apply A–C above.

**Artifacts** Run 104 FOUR entries 34-48 in the register, including every listed dependency. Source ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/REPORT.md, mount ../../reading/04_RESULTS_INDEX.md.

### Bundle 106-F-05 | Which normalization gives the unequal-rectangle prefactor?
**Status** Open / Diagnostic · **Priority** high

For separated interior fractions compare the imported arc-polynomial normalization against the independent norm calculation and odd/even enclosures. The M^(3/4) exp(−MJ) scale at index one motivates the prefactor test. The normalization remains unresolved.

**Artifacts** Run 104 FOUR entries 49-51 65-66 70 in the register, including every listed dependency. Source ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/REPORT.md, mount ../../reading/04_RESULTS_INDEX.md.

### Bundle 106-F-06 | A million-dimensional singular value from eight moments per axis
**Status** Unconditional · **Priority** highest

For M=2,000,000 and K=M/2 the positive kernel reduction encloses the smallest singular value near 3.85068114×10^−506487. Pair the enclosure with the all-order expansion starting at 1−7π/(24M). Keep the proposed 4G coefficient ratio separate.

**Artifacts** Run 104 FOUR entries 52-60 in the register, including every listed dependency. Source ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/REPORT.md, mount ../../reading/04_RESULTS_INDEX.md.

### Bundle 106-F-07 | Placing additional Fourier samples at Hermite roots
**Status** Unconditional · **Priority** highest

For fixed p and interior K/M, offsets of order √M at Hermite roots for variance cot(πα/2)/(4π) attain gain ∼(4M/π)^p/p!. Develop rounding and displacement estimates alongside the interlacing bound.

**Artifacts** Run 104 FOUR entries 61-64 67-69 in the register, including every listed dependency. Source ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/REPORT.md, mount ../../reading/04_RESULTS_INDEX.md.

### Bundle 106-F-08 | Spectral twins and the measurements that separate them
**Status** Unconditional · **Priority** highest

Binary fixed strings first repeat beyond reflection at length eight. Interleaved orientation bits are recovered by k calibrated modes or a sufficiently small labelled end readout with spacing ∼16x²/3. Include the refused payload and corrected all-parameter intertwiner calculation.

**Artifacts** Run 105 FOUR entries 1-21 52 85 in the register, including every listed dependency. Source ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md, mount ../../reading/08_RESULTS_INDEX.md.

### Bundle 106-F-09 | Blind springs, cycle cuts and exceptional mass ratios
**Status** Unconditional · **Priority** highest

For positive masses, in-phase endpoint blindness to one spring is equivalent to equal disconnected free-tip determinants. Opposite cuts produce the first contrast-specific binary pairs at length 24. The coefficient gcd (t−1)(t−2) distinguishes these from universal pairs.

**Artifacts** Run 105 FOUR entries 22-32 53 54 in the register, including every listed dependency. Source ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md, mount ../../reading/08_RESULTS_INDEX.md.

### Bundle 106-F-10 | How many low-frequency coefficients locate defects?
**Status** Unconditional · **Priority** high

Known positive masses and the F105-34 moments separate chains differing at ≤4 links. Develop the weak k-change extension on the unit grid with H=(2N)^(2k−1) and inverse bound H/(1−64ηH) when 64ηH<1 under F105-41.

**Artifacts** Run 105 FOUR entries 33-44 in the register, including every listed dependency. Source ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md, mount ../../reading/08_RESULTS_INDEX.md.

### Bundle 106-F-11 | Node-free quadrature measurements for sparse changes
**Status** Unconditional · **Priority** highest

For n≥2k+1 the k specified tones separate small changes under F105-46. Any k−1 admissible fixed angles allow arbitrarily small mirrored aliases. The N=12 two-tone example marks the global boundary. Lead with the Euclidean extension A–C.

**Artifacts** Run 105 FOUR entries 45-51 55-61 in the register, including every listed dependency. Source ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md, mount ../../reading/08_RESULTS_INDEX.md.

### Bundle 106-F-12 | Why arbitrary Laplace rates can fail
**Status** Unconditional · **Priority** highest

Any two distinct positive rates distinguish two changes on a known positive chain. For k≥4 any prescribed k rates admit a chosen symmetric baseline with a reflected ambiguity. The arbitrary three-rate case remains open. Distinguish this quantifier order from baseline-aware design.

**Artifacts** Run 105 FOUR entries 62-75 in the register, including every listed dependency. Source ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md, mount ../../reading/08_RESULTS_INDEX.md.

### Bundle 106-F-13 | Fewer probes through adaptive endpoint decisions
**Status** Unconditional · **Priority** highest

With known positive masses ≥m₀ and final compliances ≥r₀, s_l²=2·6^(l−1)/(m₀r₀) suffices for k changes. For n≥2k+1 the unit baseline needs k fixed rates. For k≥3 one full matrix and ≤k−2 adaptive left scalars suffice with positive final links. Use the triple decoder as constructive entry.

**Artifacts** Run 105 FOUR entries 76-83 in the register, including every listed dependency. Source ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md, mount ../../reading/08_RESULTS_INDEX.md.

### Bundle 106-F-14 | Calibrating the pilot in adaptive ring measurements
**Status** Unconditional · **Priority** high

For the unbiased T3-65 ring with d=KM→0, k/K in [1,2], nd/M²→B>0 and θ=N/M bounded away from zero and ≤1+1/M, the normalized pilot tends to θ coth(θ/2). Its strict increase separates size from trapping scale. Integrate this check into THREE’s adaptive paper. Source ../../reading/07_RESULTS_INDEX.md lines 9–32, plus the T3-65 artifacts there.

**Artifacts** Run 105 FOUR entries 84 in the register, including every listed dependency. Source ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/RESULTS_INDEX.md, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md, mount ../../reading/08_RESULTS_INDEX.md.

## Run 104 FOUR | Source register

Prefix all local evidence paths below with ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/. Original IDs, claims, statuses, priorities and evidence follow in source order.

### FOUR | Fourier sampling and optical inverse scattering

All findings are outside SAM. F1–F33 concern mathematical optics and readout design. F34–F70 concern Fourier analysis, including matrix conditioning and sample placement. The numbering retains F7a and F7b. The entries are ordered by significance within priority groups. Status describes mathematical scope. Bracketed tags follow Run 104 method.md.

Common evidence includes EVIDENCE.sha256, audit.py, REPORT.md, READING_NOTES.md, the unmodified calculator samcalc_v2_1.py and outbox.jsonl. The calculator SHA-256 is d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480. Per-entry paths include local import dependencies. No declared native controls. FOUR_SEPARATION_243 is the only native task (F11). Console exceptions without stored logs are identified in REPORT.md.

Optical notation uses binary signs, amplitude magnitude h between zero and one, round-trip phase z, C=(1+h²)/(1−h²) and S=2h/(1−h²). For F7–F10 the envelope starts at (1,0,0) and updates to (Ct+Sa,b,St+Ca), H_j=(t_j+1)/2. Fourier entries use the unnormalized M-point matrix, K consecutive modes, α=K/M, c=cot(πα/2), and singular values indexed from smallest to largest unless referring to the inverse.

## Highest priority

### F61 | Asymptotically optimal extra Fourier samples
Status: Unconditional [PROVED] · Priority: highest  
K consecutive modes, original K consecutive DFT rows, interior α=K/M. Fixed p additional grid samples at Hermite offsets √M times roots for variance cot(πα/2)/(4π) attain σ_(p+1) interlacing limit asymptotically. Gain ~(4M/π)^p/p!.  
Artifacts: REPORT.md, placement.py, placement.log, edge.py, outbox.jsonl, multi.py, census.py.

### F62 | Continuous optimal positions
Status: Unconditional [PROVED] · Priority: highest  
For all sufficiently large blocks in F61, p real zeros of the (p+1)st smallest singular mode attain exact interlacing equality. Real interpolation, Hermite wedge convergence and inverse trace bound leave no smaller direction.  
Artifacts: REPORT.md (Why true zeros attain equality), outbox.jsonl.

### F63 | Finite Hermite design
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
48 finite comparisons through M=768. At M=384,K=192, p=3, indices 86,96,105 relative to the missing band give normalized minimum [0.96917389,0.96923271] versus [0.61335315,0.61338852] for central consecutive positions.  
Artifacts: REPORT.md, placement.py, placement.log, edge.py, multi.py, census.py.

### F64 | Exact finite one-row designs
Status: Unconditional [PROVED] · Priority: highest  
At M=2K for 13 tested M=10..258, odd K, center-row optimality forced by a strict 200-trit sector separation. M=6 trace diagnostic failed by factor 1.5, closed by explicit Gram eigenvalues.  
Artifacts: REPORT.md, exact_place.py, exact_place.log, edge.py, multi.py, census.py.

### F67 | Placement loss
Status: Unconditional [PROVED] · Priority: highest  
In F61 at scaled offsets z_i and Q=∏(x−z_i), efficiency tends to √(h_p/∫Q²w). Adjacent center samples give √(p!/(2p−1)!!). Anchored d-minors yield e_2/e_1²=O(M^−2).  
Artifacts: REPORT.md, placement.py, placement.log, outbox.jsonl, edge.py, multi.py, census.py.

### F68 | Grid rounding tolerance
Status: Unconditional [PROVED] · Priority: highest  
Bounded grid errors e_i from the ideal F61 rule cost [2π/(cM)]Σe_i²+O(M^−3/2) in relative efficiency. Equal curvature by Hermite orthogonality.  
Artifacts: REPORT.md, placement.py, placement.log, outbox.jsonl, edge.py, multi.py, census.py.

### F52 | Million-by-million Fourier singular value
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
Actual contiguous half-size DFT at M=2000000 has σ_min in [3.850681136838507631259802141027932152,3.850681136838507631259802141027932153]×10^−506487. 196 trits, 10000 offsets per side, 8 by 8 moments.  
Artifacts: REPORT.md, large.py, large_final.log, multi.py, census.py, outbox.jsonl.

### F53 | Positive moment reduction
Status: Unconditional [PROVED] · Priority: highest  
M=4n,K=2n. Dephased kernel Z w_j w_l sec(x_j−x_l) on even vectors gives rank-one even-power expansion. Trace tail and M²w_T bound both truncations. Explicit Euler–Maclaurin, Stirling and series errors.  
Artifacts: REPORT.md, large.py, large_final.log, multi.py, census.py.

### F34 | Consecutive Fourier rows maximize inverse singular products
Status: Unconditional [PROVED] · Priority: highest  
For any K consecutive columns of an M-point DFT and K arbitrary rows, consecutive rows maximize all top inverse singular products. Strict for the first outside intervals. Uses Rietsch Prop 11.1 on sorted minor ratios, row signs of compounds and convex prefix-sum comparison.  
Artifacts: REPORT.md (A Fourier extremum, source link), bands.py, bands.log, outbox.jsonl, multi.py, census.py.

### F37 | Sharp contiguous DFT singular-value asymptotic
Status: Unconditional [PROVED] · Priority: highest  
K/M=α bounded away from 0,1. For fixed d≥1 the dth smallest singular value is asymptotic to 2√2 M exp(−ME)(4M/π)^(d−1)/(d−1)!, E=−2[I(α/2)+I((1−α)/2)], I the log-sine primitive. Derived via exact Cauchy minors and Gaussian Vandermonde limits.  
Artifacts: REPORT.md, edge.py, edge.log, outbox.jsonl, multi.py, census.py.

### F38 | First correction and Gaussian moments
Status: Unconditional [PROVED] · Priority: highest  
F37 multiplier 1−π(6d²−6d+7)/(24 M sin πα)+O(M^−2). Compound norm correction π(2d³+5d)/(24 M sin πα) from Gaussian fourth moments.  
Artifacts: REPORT.md, edge.py, edge.log, multi.py, census.py.

### F41 | Rectangular Fourier asymptotic
Status: Unconditional [PROVED] · Priority: highest  
Contiguous K by K+p, fixed p,d and interior α. F37 leading term multiplied by (4M/(πcot(πα/2)))^(p/2)√((d−1)!/(p+d−1)!). Anchored minor expansion and comparison of adjacent symmetric sums.  
Artifacts: REPORT.md, rect.py, rect.log, edge.py, multi.py, census.py.

### F42 | Rectangular first correction
Status: Unconditional [PROVED] · Priority: highest  
F41 relative coefficient at 1/M equals −π[7+6d(d−1)+6pd−3p²−3p]/(24sin(πα)). Derived via the anchored Gaussian ensemble.  
Artifacts: REPORT.md, rect.py, rect.log, edge.py, multi.py, census.py.

### F45 | Macroscopic rectangle rate
Status: Unconditional [PROVED] · Priority: highest  
For 0<α=K/M<β=L/M<1 in the interior, fixed d, consecutive L rows and K consecutive columns give log σ_d=−M[E((β+α)/2)−E((β−α)/2)]+O_d(log M). Arc mixtures, discrepancy and min–max supply the exponent.  
Artifacts: REPORT.md, rect_cert.py, rect_cert.log, edge.py, multi.py, census.py.

### F46 | Arbitrary observation ranks
Status: Unconditional [PROVED] · Priority: highest  
For the setting of F45 the minimum over arbitrary L selected rows has the same exponent. Compress angular ranks about each Lagrange anchor to control extrapolation.  
Artifacts: REPORT.md.

### F25 | Multifrequency resolution law
Status: Unconditional [PROVED] · Priority: highest  
At z^M=i, nondispersive block taper h=t+256M²t³ for t=2^(−k)/(32M) recovers every length ≤N from M readings at ceil(N/(2M))+ceil(log₂M)+5 fractional bits. Coefficient one/infinity norm bounds in C[z]/(z^M−i) control nonlinear echoes.  
Artifacts: REPORT.md, multi.py, multi.log, census.py.

### F26 | Frequency tests
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
96-trit nested roots and input-frame propagation forced rounding and all decisions in 15 tests for M=2..32 powers of two. N=512 recovered from 32 readings with 18 fractional bits per component.  
Artifacts: REPORT.md, multi.py, multi.log, census.py.

### F23 | Two-term dyadic design
Status: Unconditional [PROVED] · Priority: highest  
At z=i, pair k uses 2^(−k−3) plus 2^(−3k−5) when representable on grid 2^(−m−3). Signed margin (97/448)2^(−m), |r|<0.41. All lengths ≤N decode at m+3 fractional bits. Sweeps through 11 and parity tests through 512.  
Artifacts: REPORT.md, dyadic.py, dyadic.log, taper.py, graded.py, phase.py, distances.py, decode.py, wave.py, census.py.

### F32 | Erasure-optimal rate
Status: Unconditional [PROVED] · Priority: highest  
At M phases use K active sites per M physical slots, twisted Fourier projection and tapered strengths. Any K tones recover N signs with N/(2K)+O_{M,K}(1) component precision. Intersection and counting give the same leading rate with e erasures and f errors, K=M−e−2f≥1.  
Artifacts: REPORT.md, erase.py, erase.log, multi.py, census.py, outbox.jsonl.

### F33 | One missing frequency
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
Projection has both row sums ≤2 by explicit cancellation. At M=4,8,16,32 every single erasure decoded full and one-short tests at 100 trits. 496 signs from any 31 of 32 tones with 20 fractional bits.  
Artifacts: REPORT.md, erase.py, erase.log, multi.py, census.py.

### F8 | Sharp known-length noise limit
Status: Unconditional [PROVED] · Priority: highest  
For z=i, h≥1/√2 and h<1, n≥1, Δ_n=2S/√((t+C)²+S²b²) with n−1 updates. A repeating ++−− prefix and opposite final sheets attain it. Exact sweep at threshold agrees through length 13.  
Artifacts: REPORT.md, sharp.py, sharp.log, distances.py, critical.py, phase.py, decode.py, wave.py, census.py.

### F9 | Optimal peeling
Status: Unconditional [PROVED] · Priority: highest  
In F8, transformed sign boundaries stay farther than Δ_n/2 through step n−1. O(n) arithmetic steps with original-plane final comparison achieve the minimax radius. All 56 near-limit tests passed through n=1000.  
Artifacts: REPORT.md, optimal.py, optimal.log, phase.py, outbox.jsonl, decode.py, wave.py, census.py.

### F10 | Unknown-length minimax
Status: Unconditional [PROVED] · Priority: highest  
For F8 with lengths 0..N, E_N²=(C−1)/(2H_{N−1}H_N). Truncation of a maximizing stack attains it. Prefix stopping achieves radius E_N/2. Sweeps through N=12 and 48 noisy tests through 1000.  
Artifacts: REPORT.md, variable.py, variable.log, distances.py, optimal.py, phase.py, decode.py, wave.py, census.py.

### F14 | Graded mirrors
Status: Unconditional [PROVED] · Priority: highest  
For z=i, any calibrated strengths 1/√2≤h_j<1, F8–F10 apply with successive C_j,S_j and final C_N,S_N. Exact sweeps for 510 fixed and 254 variable length schedules over {5/7,99/100}.  
Artifacts: REPORT.md, graded.py, graded.log, graded_stop.py, graded_stop.log, distances.py, phase.py, decode.py, wave.py, census.py.

### F15 | Optimal strength allocation
Status: Unconditional [PROVED] · Priority: highest  
For F14 with independent closed strength intervals, maximize both spacings by setting earlier strengths to their minima and final strength to its maximum. Follows by monotonicity in each envelope coordinate and last C.  
Artifacts: REPORT.md, graded.py, graded_stop.py, distances.py, phase.py, decode.py, wave.py, census.py.

### F7 | Sharp geometric threshold
Status: Unconditional [PROVED] · Priority: highest  
At z=i, h≥1/√2 gives signed real reflection at least 1/(2√2). Below threshold elliptic powers yield arbitrarily near-zero responses of both signs.  
Artifacts: REPORT.md, critical.py, critical.log, phase.py, outbox.jsonl, decode.py, wave.py, census.py.

### F16 | Critical angle
Status: Unconditional [PROVED] · Priority: highest  
At uniform phase φ the exact uniform sign threshold is cos(dist(φ,πZ)/2). Necessity by elliptic uniform or alternating powers, sufficiency by signed Stokes sectors.  
Artifacts: REPORT.md, outbox.jsonl.

### F17 | Irregular gaps
Status: Unconditional [PROVED] · Priority: highest  
If all phase distances to πZ are ≥2α>0 and h_j≥cos α, the closest-pair search reduces to final splits or last truncations. Optimal decoding persists. Seed 104, 70 exact finite checks.  
Artifacts: REPORT.md, irregular.py, irregular.log, graded.py, distances.py, phase.py, decode.py, wave.py, census.py.

### F19 | Global optimal ten-sheet phase
Status: Unconditional [PROVED] [CERTIFIED ENCLOSURE] · Priority: highest  
For h=4/5, N=10, unique optimum in |cos φ| at 0.127690372850092035918564930801… from two active polynomials. Squared gain 1.11141176556460807755… relative to quarter turn, 160 trits.  
Artifacts: REPORT.md, plan.py, plan.log, certify.py, certify.log, census.py, design.py, design.log, phase.py, distances.py, decode.py, wave.py.

### F21 | Packing-rate optical encoding
Status: Unconditional [PROVED] · Priority: highest  
At z=i, paired taper h=t/(1−16t²), t=2^(-k)/10 gives signed suffix margin 2^(-m)/5, m=ceil(N/2). Every sign word up to length N decodes within complex error 2^(-m)/16. Cubic guard bounds all multiple reflections.  
Artifacts: REPORT.md, taper.py, taper.log, graded.py, phase.py, distances.py, outbox.jsonl, decode.py, wave.py, census.py.

### F22 | Information limit and tests
Status: Unconditional [PROVED] · Priority: highest  
Unit disk packing forces d≤2/(2^(N/2)−1). Taper attains optimal exponent and m+4 fractional bits per component. Even-length sweeps through 12 and 16 tests through N=512 including shorter and empty words.  
Artifacts: REPORT.md, taper.py, taper.log, graded.py, phase.py, distances.py, outbox.jsonl, decode.py, wave.py, census.py.

### F27 | Arbitrary q-state arrays
Status: Unconditional [PROVED] · Priority: highest  
For calibrated positions and q equally spaced amplitudes per site, the q-adic taper attains N log₂ q/(2M)+O_{M,q}(1) fractional bits. Transparent interior sites allowed for odd q. Trailing empty slots define only a padded array.  
Artifacts: REPORT.md, alphabet_run.py, alphabet_run.log, multi.py, census.py.

### F29 | Combined tolerance
Status: Unconditional [PROVED] · Priority: highest  
For F25 and F27, (4/3)Σ(ε_j+h_j η_j)+ν≤1/(5D) suffices in addition to rounding. Binary N=512, M=32, ε=2^−31, gap error 2^−26 radians use 38073051475/51539607552 of budget.  
Artifacts: REPORT.md, tolerance.py, tolerance.log, alphabet_run.py, multi.py, census.py.

### F30 | Power-only recovery with two reference settings
Status: Unconditional [PROVED] · Priority: highest  
For F25 and F27 two calibrated front settings a=1/2,i/2 give exact Stokes inversion from powers. Injective on the disk of radius ρ iff ρ≤(5−√17)/(2√2). Three extra fractional bits suffice in the weak design.  
Artifacts: REPORT.md, power.py, power.log, alphabet_run.py, multi.py, census.py, outbox.jsonl.

### F31 | Detector rounding experiments
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
Seed 519, 112 trits, nine tests through 512 slots. At 32 frequencies, 64 powers at 21 fractional bits for binary and 28 for ternary recovered the arrays.  
Artifacts: REPORT.md, power.py, power.log, alphabet_run.py, multi.py, census.py, outbox.jsonl.

### F35 | Exact sharp erasure norm
Status: Unconditional [PROVED] · Priority: highest  
For r=M−K erasures the exact joint B* for P and PF row sums is a center-row sine product sum. For fixed positive r, B*−1 ~ (2M/π)^(r−1)/(r−1)!. All induced p-to-q norms of A maximized by consecutive rows.  
Artifacts: REPORT.md, bands.py, bands.log, multi.py, census.py.

### F39 | Finite singular-value enclosures
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
Via e_d(G²)/e_d(G) and √e_d(G²), 36 ratios at 176 trits. M=192,K=96 smallest ratio to leading asymptotic [0.995213685,0.995222152].  
Artifacts: REPORT.md, edge.py, edge.log, multi.py, census.py.

### F49 | Unequal-rectangle prefactor
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: highest  
For odd L and interior aspect fractions, the derivation with Geronimo–Liechty (2.26),(2.34) gives σ_d ~ 2√(r/s)(2sin A/cos B)^(1/4) M^(3/4)e^(−MJ)[(4r/s)√(2κM)]^(d−1)/√((d−1)!). Includes an independent norm argument. Imported asymptotic normalization discrepancy remains to reconcile.  
Artifacts: REPORT.md (A prefactor for unequal rectangles, source link), prefactor.py, prefactor.log, higher.py, higher.log, rect_cert.py, edge.py, multi.py, census.py.

### F50 | Off-arc kernel reduction
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: highest  
Under the same monic inputs the dephased edge kernel has analytic limit H f(x)f(y)/(1−τ(x)τ(y)), H=s/(4r)=τ'(0). Determinant over squared Vandermonde tends to H^(d²). F65 treats even L with the same imported inputs. Growing sublinear excess remains open.  
Artifacts: REPORT.md, prefactor.py, higher.py, rect_cert.py, edge.py, multi.py, census.py.

### F56 | All orders at half size
Status: Unconditional [PROVED] · Priority: highest  
Normalized half-size smallest singular value has an all-order expansion in t=π/M via formal Gaussian transfer. First terms 1−7t/24−59t²/1152−20111t³/414720. Twelve-term evaluation agrees with the million-size display.  
Artifacts: REPORT.md, series.py, series.log, large_final.log, multi.py, census.py.

## High priority

### F69 | Optimal-root displacement
Status: Unconditional [PROVED] · Priority: high  
For the continuous optimizers of F62 the next scaled term is v ξ_i[(2p+1)π²/3−π³(1+c^−2)(ξ_i²+(2p+1)v)/(3c)]/M. Derived by the order-two variational expansion of the anchored inverse trace.  
Artifacts: REPORT.md (First displacement of the optimal continuous samples).

### F7a | Stokes growth and separation rate
Status: Unconditional [PROVED] · Priority: high  
In F8 the period-four envelope achieves H_n. Δ_n=Θ(Λ^−n), Λ+1/Λ=C+1, Λ>1. At threshold 1/(4√2)≤H_{n−1}Δ_n≤2√2. Scaled square tends to S²/(1+S²β²), β=S/(Λ−C/Λ).  
Artifacts: REPORT.md, critical.py, critical.log, phase.py, decode.py, wave.py, census.py.

### F7b | Critical finite enclosures
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Exhaustive cone, flux and maximum checks through n=12. At n=1000 the extremizing squared separation times H_999² lies in [0.9451682368383048,0.9451682368383049], 96 trits.  
Artifacts: REPORT.md, critical.py, critical.log, phase.py, decode.py, wave.py, census.py.

### F5 | Quarter-turn arithmetic decoder
Status: Unconditional [PROVED] · Priority: high  
At h=1/2, z=i, reduction in F9 gives x=2r. Sharp maximum unnormalized denominator norm grows as (4+√7)^n. Recovered 8190 stacks through n=12 and two each at 243 and 1000. D has 200 digits at 243, 823 at 1000.  
Artifacts: REPORT.md, phase.py, phase.log, quarter.py, quarter.log, decode.py, outbox.jsonl, wave.py, census.py.

### F3 | Gaussian residue and noisy recovery
Status: Unconditional [PROVED] · Priority: high  
At h=1/2 and z=(3−4i)/5, reduction modulo 2−i gives x=2r. Length ≤N decodes for complex error <1/D, D=2·9^N·5^(N−1), by Gaussian lattice reduction. 30 product stacks and 243-sheet bit parity decoded (402-digit D, 358 reductions).  
Artifacts: REPORT.md, decode.py, decode.log, wave.py, outbox.jsonl, census.py.

### F4 | Growing transmission ambiguity
Status: Unconditional [PROVED] · Priority: high  
Sign Kronecker products of k triples (1,±1,−1) give at least 2^(k−1) inequivalent stacks with identical transmission and reflected intensity. Exact flux and distinct complex reflections through k=5 at U345 and h=1/2.  
Artifacts: REPORT.md, wave.py, wave.log, census.py.

### F1 | Repeated-block transposition
Status: Unconditional [PROVED] · Priority: high  
In sign-modulated copies of one block, paths returning to their initial channel use off-diagonal entries equally often. Reversing every copy preserves transmission at every phase.  
Artifacts: REPORT.md, census.py, wave.py, outbox.jsonl.

### F2 | First nontrivial binary collision
Status: Unconditional [PROVED] · Priority: high  
At h=1/2 equal gaps, first pair modulo global sign and reversal occurs at n=9. One nonsingleton at 9 and four at 12, zero others through 14.  
Artifacts: REPORT.md, census.py, census.log, outbox.jsonl.

### F24 | Unguarded decoder counterexample
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
With paired magnitudes 2^(−k)/10, a positive first sheet at length 16 gives real reflection in [−0.000039206521,−0.000039206520]. 256 patterns tested at four lengths. No native control.  
Artifacts: REPORT.md, bare.py, bare.log, taper.py, graded.py, phase.py, distances.py, decode.py, wave.py, census.py.

### F28 | Multilevel rounding checks
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Seed 116, 15 tests, q=3,4,5,9,16. At N=512, M=32, the required fractional bits were 25,28,31,38,45. All decisions and grid points forced at 100 trits.  
Artifacts: REPORT.md, alphabet_run.py, alphabet_run.log, multi.py, census.py.

### F36 | Parity correction
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Initial r=2 cosecant expression failed for M=8. Correct B*−1 is cotangent for even M, cosecant for odd M at angle π/(2M). 144-trit checks across 24 parameter pairs.  
Artifacts: REPORT.md, bands.py, bands.log, multi.py, census.py.

### F43 | Rectangular checks
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
BallMatrix.solve and positive eigenvalue moments at 256 trits give 48 enclosures across 24 rectangles, p=1,2 and α=1/3,1/2,2/3.  
Artifacts: REPORT.md, rect.py, rect.log, edge.py, multi.py, census.py.

### F44 | Unequal limiting fractions
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: high  
F45–46 close the exponential rate for p proportional to M. F49–51 and F65–66 give a prefactor with imported monic inputs. Growing sublinear p remains open.  
Artifacts: REPORT.md.

### F47 | Residual-certified rectangle calculations
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Grid midpoint triangular proposal and original interval Gram residual <10^−12 at 12 rectangles through M=384. At α=1/4, β=1/2 and M=384, σ_1 exp(MJ)/M^(3/4) is in [2.214605758,2.215365001].  
Artifacts: REPORT.md, rect_cert.py, rect_cert.log, edge.py, multi.py, census.py.

### F51 | Independent odd-L enclosures
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
12 first-value checks through M=384 and 27 ratios through M=240 via exact Gram contractions with residual control. At M=240,K=60,L=121 d=1 ratio [0.99276524,0.99333239].  
Artifacts: REPORT.md, prefactor.py, prefactor.log, higher.py, higher.log, rect_cert.py, edge.py, multi.py, census.py.

### F54 | Rescaling and direct controls
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Large iteration scaling change restored digits; pointwise tail improved direct checks at M=48,80,128. At M=128 direct/reduced ratio lies in [0.99999999999799,1.00000000000201]. Earlier wider runs retained.  
Artifacts: REPORT.md, large_first.py, large_first.log, large_uniform.py, large.log, large.py, large_final.log, large_check.py, large_check_wide.log, large_check.log, rect_cert.py, edge.py, multi.py, census.py.

### F55 | Second-order residual
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
M=2000000 half block: M²(σ_min/leading−1+7π/(24M)) lies in [−0.505475282753498518692989,−0.505475282753498518692988].  
Artifacts: REPORT.md, large.py, large_final.log, multi.py, census.py.

### F57 | Factorial upper bound
Status: Unconditional [PROVED] · Priority: high  
Gaussian norm bounds and resolvent expansion give |a_j|≤C^j j!, hence positive convergence radius after factorial division.  
Artifacts: REPORT.md (A factorial bound), series.py, multi.py, census.py.

### F58 | Exact 144-term experiment
Status: Unconditional [PROVED] · Priority: high  
All 144 nonconstant computed coefficients are negative. Bivariate and rescaled integer moment recurrences agree through 28. Sign for every j is open.  
Artifacts: REPORT.md, series.py, series.log, growth.log, fastseries.py, fast.log, fast144.log, multi.py, census.py.

### F59 | Large-order candidate and diagnostics
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: high  
Candidate j a_j/a_(j+1)→4G. Actual j=143 gives 3.63333 approximately. Extrapolations near 3.6639 motivate testing this limit. Unscaled factorial quotient reached grid floor, corrected by moving 4^j into rational numerator.  
Artifacts: REPORT.md, ratio.py, ratio.log, ratio80.py, ratio80.log, ratio144.py, ratio144.log, growth.log, fast.log, fast144.log, borel_raw.py, borel_raw.log, borel.py, borel.log, large.py, multi.py, census.py.

### F60 | Truncation residuals
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Even M=12..120, direct Perron vs near-minimum-term truncation. At 120 scaled residual in [−4.2964320048,−4.2964320047]. Unscaled power for omitted term widened to include zero at larger M; compensated computation resolves it. Limiting contribution remains open.  
Artifacts: REPORT.md, residual.py, residual.log, residual_raw.py, residual_raw.log, residual80.log, fast144.log, fast.log, large.py, edge.py, multi.py, census.py.

### F65 | Even L continuation
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: high  
F49 monic-input prediction extends to even L via subtraction of exponentially small principal parts at saturated nodes and one added kernel row. Multiplier exp(−∂J/∂β). This updates the even-L question in F50.  
Artifacts: REPORT.md (Unequal rectangles with even row count), higher_even.py, higher_even.log, prefactor.py, rect_cert.py, edge.py, multi.py, census.py.

### F66 | Even L numerical checks
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
27 independent ratio enclosures. First ratio at M=240,K=60,L=120 is [0.99278552,0.99333879].  
Artifacts: REPORT.md, higher_even.py, higher_even.log, prefactor.py, rect_cert.py, edge.py, multi.py, census.py.

### F70 | Arc-norm convention check
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Eight odd-L Gram checks of h_K/[s exp(2MU₀)] move toward one across the tested sizes. At M=480,K=120,L=241 ratio [0.9977220558,0.9977220559], whereas exp(ℓ) is [0.4753832851,0.4753832852]. External convention remains open in F49.  
Artifacts: REPORT.md, norm_diag.py, norm_diag.log, rect_cert.py, edge.py, multi.py, census.py.

## Medium priority

### F6 | Subcritical distances
Status: Unconditional [PROVED] · Priority: medium  
Exact closest-pair squared distances for h=1/2 and z=i through 12 by sorted rational sweep. At 4 the minimum is 64/12769.  
Artifacts: REPORT.md, nearest.py, nearest.log, phase.py, phase.log, decode.py, wave.py, census.py.

### F13 | Subcritical sharpness
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: medium  
At h=1/2 and z=i exact large-n minimum separation remains open, including persistence of the long common prefix. Phase optimizing full separation unresolved.  
Artifacts: REPORT.md, nearest.py, nearest.log, phase.py, decode.py, wave.py, census.py.

### F18 | Phase optimization grid
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: medium  
For h=3/4, 31 phases, n=2..10 the best k were 5,3,24,30,25,30,26,30,26. At n=10 the squared distance gain exceeds 1.137110 and is below 1.137111.  
Artifacts: REPORT.md, angle.py, angle.log, distances.py, phase.py, decode.py, wave.py, census.py.

### F40 | Underflow diagnostic
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: medium  
Direct reciprocal squared evaluation reached grid floor at 192, fixed via inverse ratio at same precision. No declared control.  
Artifacts: REPORT.md, edge_raw.py, edge_raw.log, edge.py, edge.log, multi.py, census.py.

### F48 | Recurrence diagnostics
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: medium  
Initial descending-index mismatch invalidated output. Corrected interval recursion reached M=96 across all families but stalled at M=384 (1536 trits). Residual reformulation F47 resolved those with 464 trits.  
Artifacts: REPORT.md, indexing_fault.py, indexing_fault.log, rect_rate.py, rect_rate.log, rect_cert.py, rect_cert.log, edge.py, multi.py, census.py.

## Low priority

### F11 | Native expression
Status: Unconditional [PROVED] · Priority: low  
Duck FOUR_SEPARATION_243 returned COMPLETED / EXACT_LOG_EXPRESSION, log D=log 2+486 log 3+242 log 5. No control_outcome applies.  
Artifacts: REPORT.md, log.json, log.submitted.json, log.return, log.full, FOUR_SEPARATION_243.json, FOUR_SEPARATION_243.receipt.json, decode.log.

### F12 | Implementation correction
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: low  
First sharp.py test lacked engine import, then failed at n=1 with squared numerator 8 instead of 32. Corrected via normalized determinant. Initial console failures have no separate log.  
Artifacts: REPORT.md, sharp.py, sharp.log, distances.py, critical.py, phase.py, decode.py, wave.py, census.py.

### F20 | Phase certificate diagnostics
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: low  
2^30 display rounded squared distances to zero. Coarse global dominance and strict shared-endpoint checks failed during development. Narrow crossing comparison and tighter ceiling resolved both.  
Artifacts: REPORT.md, design.py, design.log, certify.py, certify.log, distances.py, phase.py, plan.py, decode.py, census.py, wave.py.

## Run 105 FOUR | Source register

Prefix all local evidence paths below with ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/. Original IDs, claims, statuses, priorities and evidence follow in source order.

### FOUR | Run 105 findings by significance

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
