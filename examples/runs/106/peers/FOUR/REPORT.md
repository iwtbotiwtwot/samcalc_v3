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

---

# Locating Sparse Spring Changes with a Sharp Fourier Error Law

Sean Brady  
December 26, 2026

## Abstract

The endpoint response of a positive elastic chain yields compliance moments and ordered pair sums. Five low-frequency coefficients locate two changed links on an arbitrary known mass grid. On a unit chain, k suitable quadrature drives recover k sufficiently small changes, while k−1 fixed tones can miss arbitrarily small reflected changes. The real derivative is a half-integer Fourier map. We show that its sparse inverse solutions at any fixed data have the same convex hull as those on cyclic intervals. A sine interpolation identity then gives the exact worst ℓ¹ error for every admissible grid size and every choice of per-tone error radii. We derive the corresponding Euclidean law, optimal precision allocations and an explicit nonlinear guarantee. An eight-mass experiment excludes all 34 alternative triples at a normalized noise level of 10^−8.

## What must be measured

We assume a finite lossless chain with known positive masses, known wall links and a known reference profile. End forces and displacements are signed. Harmonic measurements use calibrated phase and the forced solution after removal of free motion. The first part permits arbitrary positive final internal compliances where specified. The many-defect harmonic bounds use a small ℓ¹ perturbation of the unit profile. A two-tone counterexample identifies the role of that restriction.

**Choice of norm.** In §§16–18 the input is a separate modulus tolerance at each tone and the output is the total absolute compliance error. Sections 19–21 use a Euclidean data budget and Euclidean reconstruction error. Section 22 returns to separate modulus tolerances while retaining Euclidean reconstruction error. Different noise budgets therefore lead to different sharp constants.

**Choice of support.** Each unknown change vector has at most k nonzero coordinates. Its difference from a second admissible vector has at most d=2k. Conversely any such real direction splits into a difference of two k-sparse vectors by partitioning its support. Sufficiently small common scaling preserves positive final compliances. This is why the local inverse acts on twice as many sites as there are changed links in one chain.

## Inverting the low-frequency response

### 1. From a blind spring to its location

Here take n≥2 known positive masses m_i. Both wall links have unit compliance and the n−1 internal links have positive compliances r_j (inverse stiffness). Number all edges from 0 to n, with r₀=r_n=1. Put s_j=Σ_{i≤j}m_i, M=s_n. Use the squared angular frequency x in consistent normalized units. For the inverse G(x) of stiffness minus x times diagonal mass and endpoint vectors p=e₁+e_n, q=e₁−e_n, write A=qᵀGq, B=pᵀGq, C=pᵀGp with subscripts denoting Taylor coefficients at zero (no factorial in coefficient notation).

Define R=Σ r_j, P_l=Σ r_j s_j^l, μ=P₁/R. Static p gives displacement 1 throughout. Static q gives u_i=1−2L_i/R with L_i=Σ_{j<i}r_j, by constant internal force and the two boundary balances. Therefore A₀=2−4/R, B₁=Σm_i u_i=2μ−M. Given a known baseline with a single nonzero internal change, R fixes its magnitude and P₁ fixes its location uniquely by strict increase of s_j. Static end data alone know only R. Thus changing drive symmetry and retaining one slope locates a defect invisible even to a full common-input sweep on a pair of arms with equal free-tip determinants.

### 2. Five measurements for two defects

Use A₀,B₁,C₂,A₁,B₂. In addition to R,P₁ above they give

    C₂=P₂−P₁²/R,    A₁=M−4D/R²,    B₂=(2μD−J)/R,
    D=Σ_{j<k}r_j r_k(s_k−s_j),    J=Σ_{j<k}r_j r_k(s_k²−s_j²).

To derive these expressions expand G=G₀+xG₀ m G₀+x²G₀ m G₀ m G₀+… where m denotes the diagonal mass matrix. The static displacement w under loads m_i has increments r_j(μ−s_j) by force balance and zero total increment. Therefore C₂ equals its spring energy form Σr_j(μ−s_j)². Also Σm_i L_i=MR−P₁ and Σm_i L_i²=MR²−RP₁−D by summing over pairs of links using max(s_j,s_k). These give A₁=Σm_i u_i². Finally B₂=Σm_i u_i w_i, where

    Σm_i L_i w_i = Σ_{j,k} r_j r_k(μ−s_j)(M−max(s_j,s_k))
                  = R C₂/2 + (J−2μD)/2.

The last equality follows by writing twice the maximum as the sum plus absolute difference.

### 3. Arbitrary known masses and baseline, either sign of change

The five coefficients identify up to two changed internal links, assuming exact observations and positive final compliances. In fact distinct positive networks on this mass grid with the same readings must differ at more than four links.

Let δ be their compliance difference and ρ their arithmetic mean. Equality of R,P₁,P₂ makes δ annihilate polynomials of degree ≤2. Up to three distinct support points force zero by interpolation. At four points t₁<…<t₄ the only possible nonzero vector is proportional to 1/∏_{j≠i}(t_i−t_j), by the leading coefficient of cubic interpolation. Choose sign +,−,+,−. For y≥0 set

    K(y)=Σ δ_i |t_i−y|,   H(y)=Σ δ_i |t_i²−y²|.

Both vanish outside the span. K increases from zero to a positive value on the first gap, decreases to a negative value on the middle gap and increases to zero on the last. Let z be its middle zero. H′=2yK′ away from knots. Thus H−2zK decreases on the first gap, increases to its middle maximum at z, decreases to t₃ and increases to zero at t₄. At z its value is 2δ₁(z−t₁)(t₁−t₂)<0 by K(z)=0. It is strictly negative throughout the open span. But equality of D and J after polarizing the two quadratic forms requires Σρ_j K(s_j)=Σρ_j H(s_j)=0. Positivity at t₂,t₃ contradicts this. This argument includes mixed stiffening and softening.

To reconstruct, enumerate interior support sets of size ≤2. On each set solve for the increments from R,P₁ (subtract baseline), then check the other three quantities and positivity. Zero increments can be dropped. This is a finite decoder, with no prior spacing requirement beyond distinct links.

### 4. Direct decoder on a uniform chain

For unit masses and unit baseline let a,b,c be changes of R,P₁,P₂ and d,e changes of D,J after removing the terms shown below. Write S_l=Σ_{i=0}^n i^l. For two increments u,v at i<j set

    d=ΔD−c+nb−S₁a=uv(j−i),
    e=ΔJ+nc+b/3−S₂a=(4/3)(u i³+v j³)+uv(j²−i²).

Indeed Σ|i−k|=i²−ni+S₁ and Σ|i²−k²|=(4/3)i³−ni²−i/3+S₂ over k=0…n. V=ac−b²=uv(j−i)² detects two nonzero changes. For V=0 use §1 or return the unchanged chain. Otherwise L=V/d gives spacing and S=i+j satisfies

    S=c/b if a=0,   e=4bc/(3a)+(4V/(3a)+d)S otherwise.

The latter follows by reducing cubes modulo (z−i)(z−j). Vanishing coefficient requires a=−4L/3. Since both changes exceed −1, L=1 and both are negative, so i=floor(b/a). In every case recover sites and then amplitudes from a,b. This takes constant algebraic work given the five exact data.

### 5. Why the second-order cross term matters

Six unit masses, unit baseline. Add compliances (1,2) on internal edges (1,4) or (2,1) on (2,5). In both cases A₀=8/5, B₁=0, C₂=34, A₁=46/25, A₂=342/125. B₂ is +7/5 versus −7/5. Since B₀=0,C₀=2,C₁=6 universally, even the complete two-port Taylor data through first order in x fail. The mixed second coefficient separates this pair and §3 establishes sufficiency through second order.

### 6. Error and correction

The initial decoder used n+1 in place of n in e and failed its reconstructed-site assertion. The missing +i² arises in expanding 2Σ_{k<i}(i²−k²). The corrected inversion uses the §4 formula. The rational recurrence computes truncated tridiagonal determinants and series quotients, with balanced multiplication for the corner cofactor. From n=3 through 10 every choice of zero, one or two internal changes from {−3/4,−2/3,−7/12,−1/2,1/2,1,2} returned its exact input and matched the five direct sums. Four six-site examples also independently enclosed all three Taylor orders via verified interval solutions at 120 trits (repeated solves for unit mass).  Finite load and frequency error are outside this exact-data inversion.

### 7. A position transform for any number of weak defects

Consider n unit masses and N=n+1 unit baseline links, wall links unchanged. Write d_j=r_j−1 on internal links, δA and δB for the changes from the unit baseline in §1. This section treats exact Taylor data, with no restriction to two changes. For complex z near zero set

    t=z/N,  x=2−2 cosh(t),  h=cosh(t/2) sinh(z)/sinh(t),
    F_d(z)=h²[δA(x)/(1+cosh z)−δB(x)/sinh z]−N² δA(0)/4.

The quotient at zero is removable because B(0)=0. This analytic substitution uses the measured Taylor coefficients. No drive at imaginary frequency is necessary. To get powers of z through 2k−1 requires A through order k−1 and B through k in x. The first variation at zero defect is exactly

    ∂F/∂d_j = exp(y_j z),     y_j=(2j−n)/N.

Indeed differentiation of the inverse with respect to compliance gives the product of the two induced signed edge currents (spring force in mechanical units). For a left or right unit drive the unperturbed edge currents times h are −cosh((n−j+1/2)t) and cosh((j+1/2)t), respectively. This follows by taking adjacent differences of the left-drive solution sinh((N−i)t)/sinh(z) and its reflection. Their difference squared divided by 1+cosh z gives 1+cosh(y_j z), their product after forming sum and difference gives −sinh(z)sinh(y_j z), and the constant subtraction removes 1. Thus the linearization on power-series coefficients is the factorial-scaled Vandermonde map V_{lj}=y_j^l/l!.

### 8. Uniform nonlinear bound

Let Y(d) collect the first 2k coefficients, W(d)=Y(d)−Vd. If both compliance changes have ℓ¹ norm ≤ρ, all actual compliances positive, and η=3ρ/N≤1/4, then

    ‖W(d)−W(e)‖∞ ≤ 64η ‖d−e‖₁.

Here is a bound on the entire circle |z|=1. With D the edge incidence matrix taking displacements to signed differences including walls, K₀=DᵀD, currents satisfy

    (I+P diag(d)) I_d=I₀,    P=I−D(K₀−xI)^−1Dᵀ.

This follows by eliminating displacement from D u=(I+diag(d)) I_d and DᵀI_d−xu=f, extending d by zeros. P has the constant projection on edges and weights −x/(λ_l−x) on normalized difference modes. The sine modes give λ_l=4sin²(πl/(2N))≥4l²/N² and the normalized difference modes are cosines bounded by √(2/N). For |z|≤1 the cosh series gives |x|<1.1/N². Hence each entry of P has magnitude at most (1+2Σ_{l≥1}1.1/(4l²−1.1))/N<3/N, using Σ1/l²<2. The Neumann series now gives existence throughout the disk and bounds each normalized current difference from baseline by η/(1−η) times the baseline maximum.

On the circle the maxima of h times q and p currents at baseline are ≤3 and ≤1 respectively, by 2cosh²(1/2) and 2sinh²(1/2). The coefficient multipliers 1/(1+cosh z) and 1/sinh z have magnitude ≤1 and ≤2 from the series. The change in any current product is at most the product of the two baseline maxima times ((1−η)^−2−1), with this last factor at most 4η. For the static subtraction the normalized baseline magnitude is 2 before squaring and dividing by four. Therefore each derivative of the nonlinear remainder is bounded by 4η(9+6+1)=64η. Cauchy's coefficient bound and integration on the parameter segment give the claim.

### 9. Recovery and stability for k changes

For two candidates with at most k changes apiece, take the union of their supports of size d≤2k. On that union, interpolation inverts the first d rows of V. The ℓ¹ coefficient norm of each cardinal polynomial is bounded by

    2^(d−1) / [(2/N)^(d−1)(i−1)!(d−i)!]

for the ith ordered site. This uses |y|<1 and minimum separation 2/N. Multiply by (d−1)! to undo factorial scaling and sum over i. The inverse maps ℓ∞ to ℓ¹ with norm at most (2N)^(d−1). Put H=(2N)^(2k−1). Under §8 and 64ηH<1,

    ‖d₁−d₂‖₁ ≤ H ‖Y(d₁)−Y(d₂)‖∞ /(1−64ηH).

Thus data through x^k suffice for all sufficiently small changes, of either sign. This explicit radius is sufficient. The error norm is on transformed coefficients, so errors from frequency fitting must be propagated into these coefficients. For known support spacing Δ on the union in y-coordinates one can replace 2N by 4/Δ. The spacing condition concerns the combined candidates.

A constructive screen for each trial support of size k uses the first k rows to form a linear estimate r. A true support must satisfy ‖Y−Vr‖∞≤[1+(2N)^(k−1)]64ηρ. This follows from §8 at zero and the inverse bound. When the true support is retained, iterate r←V_first^−1 (Y−W(r))_first. On the radius-ρ ball its Lipschitz factor is ≤64η(2N)^(k−1). To keep iterates inside, radial clipping to the ℓ¹ ball costs a factor at most two by the triangle inequality. For the clipped version start inside the ball, require ρ<1 and 128η(2N)^(k−1)<1. Check every row of Y at the limit, including the interpolation rows in case clipping is active. The true solution is a fixed point and §9 excludes other passing candidates.

### 10. Why k cannot be reduced

When n≥2k+1 choose k internal sites strictly left of center. Impose B₁=…=B_{k−1}=0. Their linearization restricted to the sites is invertibly triangularly related to rows y,y³,…,y^(2k−3) of the transform by parity and the nonzero leading series coefficients. Every (k−1)-column minor is nonzero by the distinct nonzero squared positions. The implicit function theorem gives a real curve of solutions through the origin tangent to a vector with all coordinates nonzero. For k=1 take any small change. Arbitrarily small nonzero points have all k changes and positive links. Reflection leaves A,C invariant and negates B, whose coefficients through k−1 all vanish. Thus even full two-port data through order k−1 in squared frequency cannot identify all such networks. Combined with §9, k is sharp in the small-defect regime.

### 11. A worked three-defect inversion

Eight masses, changes (1,−2,3)×10^−10 at edges (1,4,6), ρ=6×10^−10. Exact rational series use common-denominator lifting and exact convolution on integer coefficient vectors. The 2k-term data come from tridiagonal determinants and endpoint cofactors. The bound 64ηH=236196/9765625 is below one. Of 35 possible supports only (1,4,6) survived the screen. The initial ℓ¹ error lies between 48765432096894375 and 48765432096894376 units of 10^−36. One unprojected nonlinear correction reduced it to between 6576680 and 6576681 such units. These are outward integer bounds on exact rational errors, independent of sensor noise.

## Direct sinusoidal measurements

### 12. Direct measurement at k tones

The Taylor inverse suggested a simpler experiment. Use the unit undamped chain of §7, n≥2k+1, k≥1. At tone l=1,…,k let

    θ_l=(2l−1)π/(2N),  ω_l=2 sin(θ_l/2),  σ_l=(−1)^(l−1),
    f=q+iσ_l p,  h=cos(θ_l/2)/sin θ_l,
    Z_l=(h²/2) fᵀ(G_d−G₀) f.

Here G₀ means the baseline at that same tone and the transpose has **no conjugation**. Use known equal endpoint force magnitudes in quadrature, and measure both endpoint phasors of the forced component with a common phase reference. This gives one complex number per tone. For baseline stiffness K and mass m restore angular frequency by multiplying by √(K/m), compliance units by 1/K. The scaled data assume linear superposition and removal of free oscillations. Distinct tones may be applied together. The formulas do not require fitting derivatives.

The derivative of Z_l at baseline with respect to compliance at j is

    exp(i(2j−n)θ_l).

To check, let a=(j+1/2)θ_l. The normalized unit-drive currents h I_left and h I_right are −σ_l sin a and cos a by §7 and sin(Nθ_l)=σ_l. For f, half the square of h I_f is sin(2a)−iσ_l cos(2a)=exp(i(2a−Nθ_l)). In particular each normalized baseline current has magnitude √2 at **every** link. The quadrature drive removes standing-wave nodes in the sensitivity.

### 13. Nonlinear guarantee at finite frequencies

Set ρ an upper bound on total absolute compliance change, τ=2 tan(θ_k/2)ρ. The projection P of §8 equals −x(DDᵀ−xI)^−1, where x=ω_l². The free edge path DDᵀ has endpoint diagonals 1 and interior diagonals 2. Its Green entries at j≤r equal

    −cos((j+1/2)θ) cos((N−r−1/2)θ)/(sin θ sin(Nθ)).

The cosine factors solve the two reflecting endpoint recurrences and the unit jump follows from the sine subtraction formula. Hence |P_jr|≤2 tan(θ_k/2). When τ≤1/4, the current inverse exists by Neumann summation. It also guarantees no pole of G_d since a zero-input motion would have zero currents and displacements. The normalized current perturbation is bounded by √2 τ/(1−τ). Thus the remainder after subtracting the linear Fourier map has ℓ¹-to-maximum-complex-modulus Lipschitz constant ≤(1−τ)^−2−1≤4τ. From zero to d the sharper absolute remainder is ≤ρτ/(1−τ) by integrating this derivative bound with τ scaled along the segment.

Append reversed conjugate rows before the measured rows. The 2k rows now have consecutive powers of nodes z_j=exp(iπ(2j−n)/N), times unit-modulus column factors. Any union of d≤2k sites has node distances at least 2 sin(π/N). On the first d rows the cardinal polynomial estimate gives inverse norm ≤d/sin(π/N)^(d−1), using numerator coefficient sum ≤2^(d−1). Thus for H=2k/sin(π/N)^(2k−1) and 4τH<1,

    ‖d₁−d₂‖₁ ≤ H max_l|Z_l(d₁)−Z_l(d₂)|/(1−4τH).

Here d₁,d₂ each denote at most k changes, positive final links and total absolute change ≤ρ. The proof also permits the actual minimum chord distance on any specified union. This result bounds the finite-strength inverse using the full response. The Fourier derivative alone is a linear approximation.

### 14. Fewer tones can miss reflected defects

For any k−1 fixed distinct angles in (0,π/2) avoiding baseline poles, even the entire endpoint matrix at all those tones leaves arbitrarily small k-sparse pairs indistinguishable. Select k sites immediately to the left of the midpoint. Impose B=0 at each tone. By the current formula the Jacobian rows are nonzero multiples of sin((2j−n)θ). Their first k−1 columns taken outward from the midpoint have full rank: for n even divide sin(2rθ) by sin(2θ), for n odd divide sin((2r−1)θ) by sin θ. Each quotient is a polynomial of successive degree r−1 in cos(2θ), by the sine recurrence. Hence the implicit function theorem gives nonzero solutions arbitrarily near zero with at most k changes, and reflection across the midpoint changes the chain but leaves every measured matrix fixed. The k=1 empty schedule is immediate. This establishes sharpness for nonadaptive choices in this frequency band.

### 15. Eight masses, three tones, explicit noise

This uses outward-rounded π, trigonometric functions, complex intervals and a verified linear solve at 108 trits, solving the dynamic matrices separately for p,q. Use n=8, k=3 and changes (1,−2,3)×10^−5 at (1,4,6), radius 6×10^−5. The frequencies have angles π/18, π/6, 5π/18. The inverse bound gives H≤1283, 4τH≤0.287. The three observed nonlinear deviations from the Fourier derivative are each below 6×10^−10.

For each trial support S of size k, form the polynomial ∏_{j∈S}(z−z_j). Its ascending coefficients annihilate every length k+1 consecutive window of linearized rows on that support. Their absolute sum is at most 2^k. For data with per-tone normalized complex error ≤ε, accept a candidate only if every such sum applied to observed rows is ≤2^k(ρτ/(1−τ)+ε). The true support passes (pad smaller supports). To certify rejection uniformly before noise, add another 2^k ε to this threshold. With ε=10^−8 and the conservative replacement τ≤ρ, the doubled-noise threshold is ≤188802×10^−12. Every wrong support has some sum of magnitude at least 23335570×10^−12. Only (1,4,6) remains. Arithmetic enclosure width is included separately in the bounds. Sensor errors are assumed to apply after normalization and baseline subtraction.

## A support reduction for real Fourier inverse problems

The previous bounds used only the minimum node spacing. An exact bound must identify a support and a direction in the data space that attain it together. We first fix the data and vary the support. On the uniform grid the resulting interval problem has a closed solution.

### 16. Convex hull of sparse Fourier reconstructions

Let d=2k and let N>d distinct angles in an interval of width strictly less than 2π be given in order. Form the real d by N matrix of cosines and sines at frequencies 1/2,3/2,…,k−1/2. For any fixed real data y and any d-subset J let x(J) be the unique solution on J, extended by zeros. Then
**conv{x(J) : |J|=d} = conv{x(J) : J is a cyclic interval of d indices}.**
Consequently every convex loss on the reconstructed vector has a maximizer on a cyclic interval, even when it depends on positions. This conclusion uses just the common strict sign of all increasing maximal minors. Here that sign follows by adjoining conjugate exponentials and removing column phases. The determinant is a fixed nonzero factor times ∏_{i<j} 2 sin((θ_j−θ_i)/2), since the centered exponents cancel the Vandermonde phases.

**Proof.** First choose y generic so all d-subset solutions have no zero on their chosen indices, excluding finitely many proper hyperplanes. Maximize any strictly convex function on the finite set of solutions. For each missing index h, the unique dependence v up to scale on J∪{h} has alternating, nonzero coefficients by signed maximal minors. The vectors x(J)−(x_j/v_j)v for j in J are feasible solutions on the exchanged supports. If two ratios had opposite signs, x(J) would lie strictly between two such solutions, contradicting maximality. Hence the signs on J agree up to common reversal with the deletion of h from the alternating pattern. For d≥4 on the cyclic list of d selected signs, exactly one neighboring pair has equal signs, at the gap containing h. This includes deletion at an end because d is even. Thus all missing indices occupy the same gap and J is consecutive. For d=2, deletion between the two selected indices requires equal signs, while deletion outside requires opposite signs. Apply the argument to any linear functional plus ε‖x‖₂², then let ε decrease to zero. Equality of support functions gives the hull identity. Continuity of each finite linear inverse in y removes the generic assumption. Any smaller support can be padded.

### 17. Sharp weighted ℓ¹ resolution at every grid size

Return to the derivative DZ(0) in §12, with d=2k, N=n+1≥2k+2 and arbitrary complex error radii t_l≥0. Its columns are exp(i(l−1/2)φ_j) with φ_j=π(2j−n)/N. The physical links occupy N−2 successive points of an N-point grid. Each data component has independent real and imaginary parts. Use ψ_j=(2j−1)π/N for 1≤j≤k to denote the positive angles on a centered d-site block. Define
a_l = [1/sin(ψ_l/2)] ∏_{i≠l} (−1−cos ψ_i)/(cos ψ_l−cos ψ_i).
The maximum of ‖x‖₁ over real vectors on ≤2k internal links with |(DZ(0)x)_l|≤t_l is exactly **Σ_l |a_l| t_l**. In particular a consecutive block maximizes each single-tone inverse column with freely chosen complex phase. Complex errors use modulus, with reversed conjugate rows determined by the observations.

**Proof.** Enlarge to the full N-grid for an upper bound. For generic data maximize ‖x‖₁. On the exchange line of §16, the previously missing coordinate contributes |λ v_h| at x+λv, so opposite exchange directions cannot both be maximizing or lower by convexity and the strict slope jump at zero. The signed-minor argument of §16 therefore puts the maximizing support on a cyclic interval. In the original angular ordering the signs alternate except across the gap that contains the unused nodes. If the interval wraps past the final grid point, lift its initial low-angle segment by 2π. Each lifted column and its coefficient change sign. Thus in increasing order on the unwrapped interval all signs alternate, including the two-site case. Center the block by rotations of each data component. Its nodes are now ±ψ_j. Its alternating sign functional up to global sign has values ±(−1)^(j−1) on ±ψ_j. It equals Σ_l a_l sin((l−1/2)ψ) on these nodes. Indeed the sine matrix is symmetric, and for fixed j the function sin((j−1/2)ψ)/sin(ψ/2) is a polynomial of degree j−1 in cos ψ. Interpolating at cos ψ=−1 gives the asserted formula since sin((j−1/2)π)=(−1)^(j−1). The functional therefore bounds the norm by Σ_l |a_l| |y_l|, extending to all data by continuity. Conversely on a centered internal interval prescribe y_l=i sign(a_l)t_l. The inverse is real and its alternating functional attains the bound, so its ℓ¹ norm does too. Rotate back to the actual chain. This argument needs no density assumption.

**Product formula.** Put α_j=(2j−d−1)π/N, d=2k. For all t_l=1 the constant is also

    L(N,d)=Σ_{i=1}^d ∏_{j≠i} cos(α_j/2) / ∏_{j≠i}|sin((i−j)π/N)|.

For a positive node ψ_l the ratio from the opposite node is cos(ψ_l/2)/sin ψ_l=1/(2 sin(ψ_l/2)). Each other mirrored pair contributes (1+cos ψ_i)/|cos ψ_i−cos ψ_l|. Adding the terms for ±ψ_l therefore gives exactly |a_l|. At fixed d, replacing sines by their arguments and cosines by one yields L(N,d)∼(2N/π)^(d−1)/(d−1)! by the binomial identity.

### 18. Nonlinear stability and sharp detector allocation

Let L=Σ|a_l|. For the calibrated quadrature experiment in §13 with τ≤1/4, two k-sparse changes with component differences bounded by t_l in their nonlinear data satisfy
‖u−v‖₁ ≤ Σ|a_l|t_l/(1−4τL)
whenever 4τL<1. Apply the weighted error formula to the derivative with radii t_l+4τ‖u−v‖₁ using the preceding nonlinear remainder estimate. This makes the all-grid improvement available directly to the nonlinear experiment. For two fits to one noisy reading take twice the individual error bounds.

For t_l=c_l 2^(−b_l) with positive c_l and nonnegative bits totaling B>0, put w_l=c_l|a_l|. The unique continuous optimum b_l=max(0,log₂(w_l/λ)) uses the λ giving the budget by convex differentiation. With integer bits, at each step halve the largest current weighted residual. Indeed available future decreases on tone l are w_l/2,w_l/4,… and selecting the largest B across sequences respects each prefix up to ties. This solves the integer problem exactly for the weighted ℓ¹ norm and the displayed sufficient bound. Section 23 treats the corresponding Euclidean objective.

### 19. The hardest sparse changes in a vibrating chain

For the lossless unit chain of the quadrature experiment with n≥2k+1, N=n+1, d=2k, let Z be the normalized quadrature data with free motion removed. For real differences x of two k-sparse internal changes, the exact minimum of ‖DZ(0)x‖₂/‖x‖₂ is s/√2, where s is the smallest singular value of the unnormalized contiguous d by d N-point DFT block. Full supports attaining this minimum must be consecutive. This Euclidean result works through dense fractions. The preceding result concerns maximum-modulus errors and ℓ¹ output instead.

Indeed the rows exp(i(2j−n)(2l−1)π/(2N)), l=1,…,k, preceded by reversed conjugates, have successive ratios exp(iπ(2j−n)/N). Removing row and column phases leaves consecutive Fourier frequencies. On any d links the stacked Gram matrix is real, twice the realified measurement Gram. Thus the complex minimum has a real minimizer in the original stacked coordinates. Transpose the inverse-product comparison of *Extremal Fourier Sampling and the Placement of Additional Measurements* and pad smaller supports to d. Its strict comparison applies since 2≤d≤N−2. An internal interval exists and its real minimizing vector splits into two signed k-sparse changes, scaled small enough for positivity. This gives both directions. In fact each leading product of h inverse singular values of the realified square measurement is bounded by 2^(h/2) times the corresponding contiguous inverse product, simultaneously attained there.

### 20. Dense defect resolution and a nonlinear noise radius

With this notation and α=d/N bounded away from 0 and 1, the contiguous-block asymptotic and first correction in that paper give the sharp linear inverse constant
G=√2/s = exp(NE)/(2N) [1+7π/(24N sin πα)+O(N⁻²)],
where I(x)=∫₀ˣ log(2 sin πt)dt and E=−2[I(α/2)+I((1−α)/2)]. Use the actual fraction at each N. The certified interval [3.850681136838507631259802141027932152,3.850681136838507631259802141027932153]×10^−506487 at N=2,000,000 therefore transfers directly by taking √2 divided by its interval, with k=500,000. This supplies a chain application of the million-square calculation.

For two such k-sparse changes u,v each of ℓ¹ norm ≤ρ put τ=2 tan((2k−1)π/(4N))ρ≤1/4. The current perturbation estimate bounds the nonlinear remainder difference in maximum modulus by 4τ‖u−v‖₁. Cauchy–Schwarz and §19 give ‖Z(u)−Z(v)‖₂ ≥ (1/G−4τ√(kd))‖u−v‖₂. A positive bracket gives an inverse bound, and two reconstructions fitting the same data to Euclidean tolerance ε differ by at most twice ε divided by that bracket. The subtracted term is a sufficient allowance.

### 21. Extra tones and worst-case recovery

Measure the first m≥k quadrature tones with 2m<N. For α=2k/N and β=2m/N in a compact interior of 0<α<β<1, the worst minimum derivative gain g over supports of size ≤2k satisfies
log g=−N[E((β+α)/2)−E((β−α)/2)]+O(log N),
where E(x)=−2[I(x/2)+I((1−x)/2)]. The conjugate stacking above now gives 2m consecutive rows, again with real Gram. Transpose and apply the arbitrary-row rectangular estimate from the same Fourier analysis to all row selections on the full grid for the lower estimate. A contiguous internal support realizes the matching contiguous exponent for the upper estimate. The constant √2 does not change that exponent. This gives a proportional oversampling law without assuming finite rectangular extremality.

### 22. Exact error law for unequal detector tolerances

For the quadrature experiment, suppose each complex tone error is bounded in modulus by t_l≥0. Set w=(t_k,…,t₁,t₁,…,t_k), r=N−d, and define the positive d by r matrix
R_{jb}=∏_{0≤a<r,a≠b} sin((d+a−j)π/N)/sin(|a−b|π/N)
for j=0,…,d−1 and b=0,…,r−1. Then the exact maximum difference norm ‖x‖₂ over all real 2k-sparse inputs satisfying |(DZ(0)x)_l|≤t_l is
Φ(t)=√[(‖w‖₂²+‖Rᵀw‖₂²)/N].
The maximum is attained on an internal interval, allowing some coordinates to vanish. This gives a finite all-size replacement for spectral optimization with unequal noise. It concerns Euclidean output, complementing the ℓ¹ result above.

To verify, pad a support and center the node angles by a common shift. This rotates each observed coordinate independently and preserves conjugate pairing. Let V_{jl}=z_j^l on the selected nodes, l=0,…,d−1, and P=V⁻¹. After column phases are removed from the stacked map, inverse output has norm ‖Pᵀe‖₂ for stacked data e. Write [I A]=P times the selected full Fourier rows. Then N‖Pᵀe‖₂²=‖e‖₂²+‖Aᵀe‖₂². The Fourier minor comparison and its complementary determinant formula give |A|≤R entrywise and A_{jb}=(−1)^(d−1−j)R_{jb} for a centered consecutive choice. Take e_j=i(−1)^(d−1−j)w_j. Even d ensures e_{d−1−j}=conj(e_j), hence the actual inverse before phase removal is real. All triangle inequalities are equalities. Splitting the support as in §19 realizes the derivative direction.

### 23. Optimal division of fractional bits between chain tones

In the Euclidean formula write w=St and Q=Sᵀ(I+RRᵀ)S/N. For continuously divisible nonnegative bit allocations b_l totaling B>0 and t_l=c_l 2^(−b_l) with c_l>0, the unique minimizer of Φ² satisfies t_l(Qt)_l=λ on funded tones and t_l(Qt)_l≤λ on unfunded ones. This follows from strict convexity in b (positive diagonal exponential terms, remaining terms convex) and the first-order conditions on a simplex. At high B first solve u_l(Qu)_l=1 for u>0 by minimizing uᵀQu/2−Σ log u_l, coercive and strictly convex. Scale u to product 2^(−B)∏c_l. Once all scaled entries are below c_l this solves the allocation exactly. For integer B, flooring b and redistributing leftover bits gives Φ at most twice its continuous minimum by coordinatewise monotonicity and homogeneity.

For finite changes as in the nonlinear perturbation estimate, let measured differences be bounded by t componentwise. The derivative then obeys the box constraint t+4τ√d ‖u−v‖₂ 1. Subadditivity of Φ gives ‖u−v‖₂≤Φ(t)/(1−4τ√d Φ(1)) when the denominator is positive. Thus the same allocation minimizes this sufficient bound. The exact minimization above is for the derivative.

### 24. Independent interval check of both sharp error laws

Using 108-trit interval arithmetic, all 441 pairs 4≤N≤44, 2≤d≤N−2 even gave overlapping enclosures in three comparisons. The sine extrapolation sum in the weighted estimate matched the original product L. The direct inverse on the centered interval with t_l=1+((7(l−1)+3) mod 5) had alternating signs and its ℓ¹ norm matched the weighted prediction. Its squared Euclidean norm matched the Euclidean prediction, with the same extremizer for both. E.g. at N=44,d=42 the respective intervals are [496.458554856169,496.458554856170], [1492.727425546815,1492.727425546816] and [63022.253309881701,63022.253309881702]. This check tests the explicit extremizer and normalization. The general comparison across supports follows from the convex hull and interpolation arguments.

**Three changes at six possible difference sites.** With k=3 and a common unit modulus bound on every tone, the table encloses L(N,6), the exact worst ℓ¹ amplification. N counts all links including the two walls. Each interval comes from the sine product with outward rounding.

    N       Lower endpoint          Upper endpoint
    8       14.547585270015         14.547585270016
    9       30.468844766858         30.468844766859
    16      781.055358574962        781.055358574963
    24      6478.184726481719       6478.184726481720
    32      28137.441566870367      28137.441566870368
    44      140827.240370892466     140827.240370892467

### 25. Column bounds below the asymptotic regime

Here 4≤N≤17 and all even 2≤d≤N−2. Enlarge to the whole cyclic grid. Rotation only rephases data and may flip individual real signs at the branch cut. Reflection conjugates phases. Enumerating cyclic gap lists up to rotation and reflection therefore suffices. A consecutive support fits the actual internal grid. For each positive-frequency inverse column independently maximize the modulus of its signed sum. Adding twice these maxima bounds the full norm. The convex hull of signed sums is a sum of planar segments. Its extreme vertices occur next to normals perpendicular to a segment, where all other signs are determined by oriented area and the pivot has two choices. When interval signs are ambiguous the calculation enumerates all signs instead. Counts are 56 size pairs and 4649 support representatives. The census includes 4,649 supports in 56 size pairs. No nonconsecutive single-column bound strictly exceeded its consecutive counterpart. The largest nonconsecutive upper bound relative to L is at most 0.667675. The corresponding consecutive bounds differ from L by at most 0.000001 in relative units.

### 26. A single arbitrarily large defect

The frequency method has a global one-defect version. With n=N−1 unit masses drive the ends by f=(1,exp(iNθ)), suppressing the interior zeros. At x=2−2cos θ, 0<θ<π and sin(Nθ)≠0, the unit-chain forced displacement at site j is exp(ijθ) by direct substitution. Let a single internal compliance r_j become 1+d>0, d≠0. The exact observation is

    Z = − fᵀ(G_d−G₀) f / (x exp(iθ))
      = exp(2ijθ) d/(1+P_jj d).

Indeed the baseline edge current is exp(ijθ)(exp(iθ)−1). The changed edge current divides by 1+P_jj d by §13. The bilinear resolvent change is d times the product of old and new currents by subtracting the equilibrium equations. The same formula follows from the rank-one inverse update. Assume the changed chain is off resonance. The direction of Z modulo π identifies j if the candidate lines are distinct, even if the compliance change is of unknown sign. Demodulate to a real t and recover d=t/(1−P_jj t).

For θ=π/(2N) all internal lines are distinct and P_jj=tan(θ/2) sin((2j+1)θ) lies strictly between zero and one. There is no changed-chain pole for any d>−1. This gives one fixed frequency for the entire positive range.

### 27. A sharp angular design

For L=N−2≥3 candidate internal edges, θ=π/(2L) instead gives projective spacing π/L, the maximum minimum gap for L lines by summing the gaps around a circle of length π. Here sin(Nθ)=cos(π/L)≠0. Exclude any changed-chain pole for this choice. If normalized complex error is strictly below |Z| sin(π/(2L)), nearest-line decoding is correct. This is the distance to the nearest angular bisector. In the small-signal regime opposite descriptions at two adjacent directions can have identical arbitrarily small nonzero magnitude, since each response is locally invertible in real d and both signs are allowed. Closed disks at equality touch. Thus this relative-error radius is sharp in that regime. The spacing optimum concerns angular coding, not raw force noise at arbitrary gain.

### 28. Finite amplitude checks

At 100 trits use two real verified linear solution calls for the endpoint columns, then form the complex readout. For N=5,7,9,12, both schedules and all internal placements, d in {−7/8,1/5,1,100}, all 200 checks left exactly the correct line with zero in its demodulated imaginary interval and enclosed the known d on inversion. The last field gives a lower bound on the minimum wrong-line distance for those inputs. At N=12 the two schedules yield lower bounds 0.051099689560 and 0.061116917472.

### 29. Context in prior work

[Batenkov et al., Conditioning of Partial Nonuniform Fourier Matrices with Clustered Nodes](https://doi.org/10.1137/18M1212197) analyze clustered Fourier samples. The present measurement uses real signed coefficients and complex maximum-modulus errors on half-integer moments. The frequency and phase determine how the mechanical experiment produces those moments.

## A global ambiguity for two tones

### 30. A strong-defect alias at both tones

The finite-tone smallness assumption in §13 matters. Take two changed compliances d,e at j<l in a unit chain. At either §12 tone θ for k=2 put a=(j+1/2)θ, b=(l+1/2)θ and T=tan(θ/2). The two-site restriction of P is

    P_jj=T sin(2a), P_ll=T sin(2b), P_jl=2T cos(a) sin(b).

Write c for the normalized baseline complex current vector for f. The response is cᵀ(diag(1/d,1/e)+P)⁻¹c/2 by the edge equations. Here c_i²/2=−iσ exp(2ia_i) and c_j c_l/2=−iσ exp(i(a+b)). Off poles and for nonzero changes the imaginary part vanishes exactly when

    cos(2a)/e+cos(2b)/d=T(sin(2b)−sin(2a)).

Indeed expand the two-by-two adjugate and use the double-angle identities. This is B=0, so reflection preserves the entire endpoint matrix. For d=e this reduces to

    cos((j+l+1)θ) [cos((l−j)θ)−d T sin((l−j)θ)]=0.

Set N=12, j=1,l=2, d=e=cot(π/24)/tan(π/48). The second factor vanishes at the first tone and the first factor vanishes at the second. Both responses are defined. To see it directly the determinant of I+dP is 1+dT(sin(2a)+sin(2b))−4d²T² cos(a)sin(b)sin(b−a). At the first tone substitute dT=cot θ and b−a=θ to obtain 1−2cos²θ (using 2cos a sin b=sin(a+b)+sin θ), strictly negative. At the second tone, a=3π/16,b=5π/16 and dT>10. The negative quadratic term exceeds 4(dT)²(1/2)(1/3), larger than 1+2dT. Thus exact two-tone ambiguity occurs despite local identifiability.

### 31. Finding the alias

For N=6…35, 1≤j<l≤N−2, j+l<N−1 and 2l≠N−1, solve the two linear conditions in reciprocal increments. At θ=π/(2N), set A=(2j+1)θ, B=(2l+1)θ, a=sin A,b=sin B and C=tan(3θ/2)(3−4(a²+ab+b²)). Triple angles give 1/e=[C−tan(θ/2)(1−4b²)]/[4cos A(a+b)] and 1/d by exchanging A,B and negating. Skip divisions unresolved at 140 trits. Require positive final compliance, zero containment of each residual and nonzero determinant intervals. The first returned case N=12 encloses both increments in [115.88881310,115.88881311]. The numerical table gives N, the number retained, and the example minimizing the larger of the two absolute increment upper bounds. Missing rows are searches with no retained example, not claims of impossibility.

## Interpreting the reconstruction threshold

For two changes with positive final compliances the five Taylor coefficients include an ordered interaction term. For k weak changes the quadrature design measures Fourier moments with no zero-sensitivity site. The convex reduction identifies the most difficult arrangement and the exact local cost of unequal precision. The explicit strong-defect alias shows why extrapolating that local guarantee to unrestricted changes would fail. Positive Laplace measurements address the latter question in the companion study *Fixed and Adaptive Laplace Measurements for Sparse Elastic Chains*.

---

# Fixed and Adaptive Laplace Measurements for Sparse Elastic Chains

Sean Brady  
December 26, 2026

## Abstract

We recover unknown internal compliances by integrating two endpoint impulse responses against positive exponential weights. A single geometric schedule of q rates distinguishes chains differing on at most 2q+1 links when a positive compliance floor is known. This support count is sharp. For k≥2 changes from a known baseline, a finite-list step and one adaptive scalar reduce the total to at most floor(k/2)+1 rates. Isolated changes permit the same count without a floor on their final values. We also distinguish the behavior of arbitrary prescribed rates from that of designed schedules. Any two distinct rates suffice for two changes. For every k≥4 a suitable symmetric baseline defeats any prescribed k rates. For three rates we derive short-span uniqueness theorems and isolate the remaining case.

## Measurements and unknowns

The unknowns are the positive final internal compliances of a finite lossless path with known positive masses and wall links. A rate is an exponential weight applied to the response records. Several rates can use the same two endpoint impulse experiments. The statements concern exact integrals over the full time axis from zero onward. A finite observation horizon would require a separate tail estimate. We write t=s² for squared Laplace rate throughout the transfer calculations.

## Rate selection by available information

**A fixed baseline and a bound on stiffness.** If every final compliance is at least r₀, use the geometric schedule in §16. For k changes, k fixed settings suffice. Section 24 adds one identifiable site to the comparison of two candidate chains. Section 25 then cuts the number of measured rates by using a final setting chosen from a finite list of predicted responses.

**A fixed baseline without a stiffness bound.** For unrestricted changes, §23 gives k−1 adaptive rates for k≥3. For isolated changes, §26 needs only the minimum baseline compliance and gives the shorter adaptive count. Isolation means no two altered links are adjacent within any candidate.

**Rates prescribed independently of the baseline.** Section 1 settles two changes globally. Sections 5–9 construct collisions for every prescribed list of k≥4 rates on a suitable chain. The short spans in §§13–15 concern the remaining three-rate problem. In this discussion the support of one candidate is measured from the baseline. The span used in the coincidence bound covers the differences between two candidates, including any unchanged links between them.

## Endpoint reduction

### 1. Two arbitrary Laplace rates work globally

Apply independent endpoint impulses to a chain initially at rest and record both endpoint displacements. For each positive rate s form the integral of each impulse response times exp(−s τ) over physical time τ≥0. In a finite lossless chain with positive masses, internal stiffnesses and wall links these integrals are exactly the two-port entries of (K+s²M)⁻¹ by the equations of motion. Here K is static stiffness and M diagonal mass. Rates have units of inverse time. Both rates use the same two histories. The theorem assumes exact integrated data and known masses and wall links.

**Theorem.** If two chains differ on at most four internal links, identical two-port matrices at any two distinct positive rates imply equal compliances. Hence a known baseline with at most two altered internal springs admits global recovery, with no restriction on defect strength beyond positivity.

**Transfer formulation.** Write t=s² in the algebra below. Let F_j=(u_{j+1}−u_j)/r_j be the oriented force. Start at the left endpoint with (F₁,t u₁)=((tm₁+1/r₀)u₁−f₁,t u₁). Across link j, t u increases by t r_j F_j; across an unloaded interior mass i, F increases by m_i(t u_i). The right terminal state is (f_n−(tm_n+1/r_n)u_n,t u_n). Thus a compliance contributes a lower shear J(t r_j)=[[1,0],[t r_j,1]], and a mass an upper shear. Two endpoint load columns determine the full transfer: the starting matrix has determinant −t times the positive cross compliance by the path cofactor formula. For implementation let the measured matrix have rows (a,b),(b,c), put p=tm₁+1/r₀ and q=tm_n+1/r_n, and form

    T = [[−qb, 1−qc],[tb,tc]] · [[pa−1,pb],[ta,tb]]⁻¹.

All known exterior factors are invertible and can be stripped.

**Four positions.** Pad the difference set to four in order. Regard the force as the new potential. The upper shear is a series resistance m_i and the lower shear is a shunt t r_j to ground. This follows directly from the two increments above. Between successive retained positions eliminate all common interior sites by Schur complement. Each gap is a two-terminal stiffness with diagonal terms nondecreasing in t and off-diagonal −c(t), where c>0 is nonincreasing. Indeed for fixed terminal values the minimized quadratic energy is nondecreasing when shunts increase. And c is the product of intervening series conductances divided by the interior determinant by the corner cofactor formula. The interior matrix is positive definite and increases with t. Empty interiors use determinant one. The endpoint stiffness and gap transfer determine one another because the off-diagonal is nonzero.

Denote the three couplings by c₁,c₂,c₃. The middle two positions have diagonal entries h₂,h₃ including their own shunts. Both are positive and strictly increasing, so D=h₂h₃−c₂²>0 strictly increases. Eliminating them gives outer coupling c₁c₂c₃/D. Equality of two-port data forces the same D in both candidates at each sampled rate. The outer diagonal at position 1 contains t r₁−c₁² h₃/D plus the common gap diagonal, using local numbering. Accordingly

    δr₁ = (c₁²/D) δr₃,       δr₄ = (c₃²/D) δr₂.

The plus sign follows by moving the Schur term across the equality. Both factors strictly decrease. Comparing the two rates forces every difference to vanish. If only three positions are available the middle diagonal is fixed by the outer coupling, then both outer diagonals determine the remaining changes. One and two positions are immediate from the stripped shears.

### 2. Finite inversion and an adaptive scalar

For any proposed two locations i<j strip all exterior factors. The remaining transfer is J(t r_j) H J(t r_i) with known H between them and H₁₂>0. From the top-left and bottom-right entries subtract H₁₁,H₂₂ respectively and divide by t H₁₂ to get r_i,r_j. Check positivity and full equality and remove duplicates. This covers smaller supports by padding, or direct stripping when there is only one link. The second matrix selects the unique candidate by §1. Even one scalar at the second rate suffices adaptively: for any pair of remaining candidates their distinct symmetric two-port matrices differ in the quadratic form on (1,z) except at most two real z. Avoid the finite union of those roots. If only one rate is available, the next example gives ambiguity.

### 3. One measurement can leave two positive answers

With five unit masses, unit baseline and changes (−1/11,+1) at links (1,2), the reflection is the only other candidate at s=1. Both have matrix [[844,11],[11,844]]/2205. At s=2 the diagonal entries 1883/11076 and 20905/121836 differ. More generally for any t=s²>0, change link 2 by u>0 and link 1 by −u/[(2+t(1+u))(2+t)−1]. This is admissible for sufficiently small u and gives the same mirror alias by §1. Thus one fixed rate cannot guarantee recovery, even near zero changes.

A second example uses seven masses with unequal known masses and baseline links, with changes −5/7 and 23/4 on links 2 and 6. It had one candidate already at rate 1 and retained it at 2. All four rate/model matrices were obtained by exact rational continuants and checked against independent 128-trit verified linear solution columns. The calculation compared recovered transfers with direct balanced multiplication of shears. This checks the port conversion independently of the decoding step.

## Constructing exact failures at four or more rates

### 4. A failed extension by positive determinants

Can k arbitrary positive Laplace rates locate k altered links for any positive baseline? First try a matrix with 2k columns at the differing positions. For each of two arrays propagate force and slope from (1,0) through shunts t r then gaps m by the two shears of §1. Multiply corresponding forces. Take rows propagated from the right for rates t=k,…,1 then from the left for t=1,…,k. This is a possible testing matrix since the boundary Wronskian of two solutions changes at site i by t times the compliance difference times the force product. Equal transfers give zero total Wronskian difference. Nonsingular testing matrices would suffice.

With seed 105 and independent powers of ten from 1…10^6 as gaps and shunts, the integer determinant is positive in 1000 trials per k=2…6 for both identical and independent profiles. Scaling t down by 10^10 (clearing denominators with positive row factors) gave negative determinants in all ten categories before their 200-trial limits. The sign test used fraction-free elimination. By continuity this particular test matrix can be singular. It samples only selected columns of the available solution space. The failure at k=2 is consistent with §1 using more information.

### 5. A change of sign with physical meaning

Turn to a symmetric baseline and ask when a change on the left has the same response as the reflected change. Order half-path factors outward from the center. Start with identity. Each step advances by an upper shear U(m)=[[1,m],[0,1]] and then a lower shear J(t r). The first m is half the center mass, subsequent gaps are masses. On an odd chain of 2h+1 beads this gives h internal links per half; the two outside masses and wall links are common and symmetric. Write (u_i,v_i) for the top row just before shunt i. The sensitivity of the diagonal difference of the full transfer to a change on the left at i is

    2t u_i(t)v_i(t).

Indeed * exchanges diagonals, fixes the off-diagonals, and reverses matrix order. With half transfers H_R,H_L the full transfer is H_R H_L*. If H=P J Q around the chosen shunt, differentiating gives P J Q Q* J' P*. Taking the diagonal difference cancels P and P* because det P=1. The upper-right entry of Q Q* is 2u_i v_i. Since reflection swaps the transfer diagonals, their equality is exactly equality of the full two-port with its reflection at positive t.

Seed 91, gaps and compliances drawn from powers 10^0…10^6, t=l/10^9 for l=1…k. The sensitivity determinant for k consecutive positions starting at the first was positive through 4000 trials each for k=2,3,4 but negative examples appeared for 5,6,7. Seed 107, k selected positions among 2k, powers through 10^9, t=l/10^15. There were 10000 positive k=3 trials. Negative examples appeared for k=4,5. Positive column scalings clear denominators in these tests.

### 6. Reducing the sign change

For small rates the sign is governed by the first four coefficient columns of u_i v_i. With seed 119 and alphabet {1,2,5,10,50,200}, 20000 four-site profiles gave no negative determinant. Five and six sites yielded negative minors. Evaluate the determinant for each X and all binary assignments from {1,X} of five gaps and first four shunts (last shunt does not affect its own sensitivity). The first tested X yielding a negative determinant was 15. Use

    m=(1,X,1,1,1),     r=(X,X,1,X,1),     selected shunts 2,3,4,5.

The matrix with these four rows and coefficient columns 0,1,2,3 has determinant

    X²(96+1804X+9654X²+21591X³+26497X⁴+20127X⁵+9833X⁶
        +3011X⁷+482X⁸+2X⁹−4X¹⁰).

For reproduction, truncate each shear product at t³, multiply the two top-row series and take the alternating determinant with balanced multiplication. Forward interpolation at X=0…20 is exact: each term of degree q in t uses q shunt weights and at most one X gap per top-row factor, so product coefficients have X degree ≤q+2 and the determinant has degree ≤14. The values at 1 and 15 are 93093 and −79028898428025. Dividing the bracket by X¹⁰ gives a strictly decreasing function on positive X with nonzero derivative, so the positive crossing is unique and simple. The four minors formed by deleting one row and the last column have nonnegative coefficients and are strictly positive there.

### 7. Four arbitrary rates can fail

For any four distinct positive rates there is a positive symmetric baseline on 11 masses and a nontrivial change at four links on one side whose reflection has exactly the same entire two-port matrix at every prescribed rate. The fractional changes can be arbitrarily small, with the baseline chosen as part of the construction.

Write the squared rates as t_l and multiply all baseline interior compliances by a common ε>0, making the shear parameter λ_l=ε t_l. In unscaled units change the four selected left shunts by h(z₁,z₂,z₃,1). Divide the diagonal difference in §5 by 2λh. This is polynomial after removing factors, since at zero perturbation or zero parameter the difference vanishes. At h=0 it equals the sum of the four sensitivity products weighted by (z₁,z₂,z₃,1).

Use successive Newton divided differences of orders 0…3 at λ₁,…,λ₄. For ε>0 this invertible linear operation preserves simultaneous vanishing. The divided differences extend polynomially to ε=0: on each power λ^j they are zero below the difference order, one at that order, and homogeneous of positive degree above it, by the recursive subtraction formula. At ε=h=0 the equations are exactly the transposed coefficient matrix times (z₁,z₂,z₃,1). At the simple root in §6 the first three equations uniquely solve for the first three weights. None is zero by the other minors. Substitution into the fourth gives the determinant divided by a nonvanishing minor. Thus the four-equation Jacobian in z₁,z₂,z₃,X is invertible. The implicit function theorem continues this solution to all sufficiently small ε>0 and h≠0. Positivity persists and the two arrays are distinct because their changes are on opposite halves. This quantifier allows the baseline to depend on the chosen rates. It does not exclude tuning rates for an already specified chain.

### 8. A verified 11-mass example

Take the shape of §6 with outside masses and wall compliances one. Use unscaled shunts and squared rates (1,2,3,4)×10^−6. The left changes are 10^−3(z₁,z₂,z₃,1). The direct transfer diagonal differences are polynomials, and the calculation propagates their four first derivatives by the product rule. Initialize by 70 exact bisections of the coefficient determinant and signed minor ratios. Nine Newton proposals with verified linear solves at 360 trits give a box center. Use a radius floor(3^360/10^55) in endpoint units and interval contraction on the four raw polynomial equations. Two steps establish local uniqueness by rational interval contraction, with all four residuals enclosing zero. The local solution begins

    X   = 14.0295546470163754819…
    z₁  = −6.9932076223631586690…
    z₂  = 14.8734231189552049932…
    z₃  = −8.8868505571155407265…

This uniqueness assertion concerns the local solution box. The two reflected systems it specifies are indistinguishable at all four rates.

### 9. Extending the obstruction

The existence statement of §7 extends to every k≥4 with a sufficiently long positive symmetric chain. Inductively retain a k-row subsystem with a simple determinant zero in X. Append k further outward unit gaps and shunts of common magnitude R to each half, enlarging the previous last shunt to R too. Its own earlier top row is unchanged. Select the newly reached outermost position as one additional row. Its coefficient of order j≤k in u v grows at most as R^j. After division by R^k the limiting row in columns 0…k has only its last entry nonzero, strictly positive: passing through k large shunts followed by unit gaps admits the product of all k shunt factors times a positive constant top entry and the other top entry at zero. All shear coefficients are nonnegative. Thus the enlarged determinant divided by R^k tends polynomially in 1/R to a positive multiple of the old determinant. Its simple root persists at large finite R. At a simple determinant zero the matrix has rank one below full and some component of its null vector is nonzero. Normalize that component to one, and apply the divided-difference argument of §7 with any k prescribed distinct positive rates. This yields a reflection ambiguity with at most k changes per candidate. The number of sites used in this construction is a sufficient size.

## What three rates determine

### 10. Why the mirror construction changes at four

For any fixed symmetric positive baseline of §5 and any three distinct positive rates, the first variation of the diagonal difference has independent columns at **any three distinct radial positions**. Thus sufficiently small changes on up to three positions cannot mimic their own reflection unless already symmetric. The neighborhood may depend on the baseline and rates. Here positions are the pairs of internal links related by reflection.

Use distance x along the dual path measured in units of the gaps m. Write u,v for the two solutions from the midpoint with data (1,0),(0,1) in value and slope. They are linear in the gaps and their slopes jump by t r_i times the value at a shunt. The sampled product is p=uv. Write a=u_x/u, b=v_x/v for x>0. The spatial Wronskian gives g=b−a=1/(uv)>0. In each gap

    p_x/p=a+b,     p_xx/p=2ab.

Fix x beyond the first shunt. Primes now denote derivatives in the squared rate t. Differentiating the Wronskian of u and its parameter derivative across each jump gives

    a′=Σ r_i (u(x_i)/u(x))²,    b′=Σ r_i (v(x_i)/v(x))²

over preceding sites, including a jump at x only for right limits. Both are positive. The ratios in the sums decrease weakly with t because ∂_t log u and ∂_t log v increase weakly in x by the same identities at all earlier points. Thus a″,b″≤0. More precisely, a″≥−2a′∂_t log u(x). Integrating a′ over space and using (v/u)_x=1/u² gives

    ∂_t log u(x) ≤ (Σ r_i u(x_i)²) v(x)/u(x) = a′/g.

Consequently ab is strictly convex as a function of a+b. Indeed the t derivative of its slope is

    2a′b′/(a′+b′) + g(a″b′−a′b″)/(a′+b′)² ≥ 2a′(b′)²/(a′+b′)² >0.

Take t₁<t₂<t₃. For the vector P=(p(x,t_i)) with i indexing columns, the determinant with rows P,P_x,P_xx is positive in every gap past the first shunt by this convexity. At a shunt after the first, P_x jumps by 2r_i(t_j p_j)_j. The determinant with rows P,P_x(left),P_x(right) is nonnegative because a+b is increasing concave in t, so its inverse is convex. Equivalently the plane curve (p₂/p₁,p₃/p₁) moves strictly to the right past the first site and has strictly increasing slope in each gap, with no downward slope jumps. Here p_i=p(x,t_i). Three ordered sites therefore give a positive determinant. Two sites follow from strict increase and one from positivity.

In a fixed set of up to three reflected position pairs, absorb the symmetric part of any changes into the baseline. The diagonal-difference map vanishes identically at zero antisymmetric part. Its derivative in antisymmetric coordinates has full column rank by the preceding result and §5. Local uniqueness with the symmetric coordinates as parameters follows by the implicit function theorem, and there are only finitely many support choices. Thus the sensitivity sign change used in §7 first becomes possible at four within this symmetric construction. General global identification of three unknown changed links by three arbitrary rates remains open for general spans.

### 11. Finite asymmetry probe

For unequal halves with common gaps, let p_i be the upper-right entry of the transfer strictly inside the ith pair, including the central gap. It is u_L v_R+u_R v_L from the two partial products. Appending a gap on both sides preserves the diagonal difference. Flanking a transfer by two lower shears adds t(r_left−r_right)p_i to that difference. Thus at three unequal pairs, mirror ambiguity would require a singular three-by-three matrix of p_i at three rates. At half lengths 3,4,6,10 with seed 505, the calculation draws 20000 profiles per length (powers of ten 0…7), selects three outward positions, and retains opposite-sign first two differences. Rates squared are (1,2,3) divided by a sampled power 10^1…10^16. No nonpositive determinant was found among evaluated profiles. This motivated a result without a smallness assumption.

### 12. Three unequal pairs reaching the center

In §11 suppose the first unequal pair touches the central gap, so p₁ is constant. Number the three unequal pairs from within outward, allowing symmetric pairs between them. For all positive gaps and shunts, three distinct positive rates distinguish the network from its reflection.

To see this, p_i is the product of the enclosed gaps times the Dirichlet determinant on the strictly enclosed sites: the unit initial slope solution propagated from zero satisfies the tridiagonal determinant recurrence. Hence after positive constant scalings p₁=1, p₂=F=det H, p₃=F T, where H is the middle Dirichlet matrix and T=det L for the Schur complement of H in the largest matrix. The middle matrix has dimension ≥2 and H′ is a positive diagonal. All derivatives here are in t=s². The largest matrix has the block form [[H,B],[Bᵀ,C]] with B constant and C′ positive diagonal. Then

    L′=C′+BᵀH⁻¹H′H⁻¹B>0,
    L″=−2 BᵀH⁻¹H′H⁻¹H′H⁻¹B ≥ −2a L′,

where a is the largest eigenvalue of Q=H^(−1/2)H′H^(−1/2). Differentiating det L twice gives T″≥−2aT′, since the squared trace minus trace of square of the positive normalized first derivative is nonnegative. Write u=tr Q. Then F′/F=u and F″/F′=u−tr(Q²)/u. Consequently

    2F′/F + T″/T′ − F″/F′ ≥ u−2a+tr(Q²)/u > 0,

the last numerator after multiplication by u being (u−a)² plus the other squared eigenvalues. This is precisely strict convexity of F T as a function of F, by differentiating T+F T′/F′. Three rows at ordered t values are independent. For two unequal pairs anywhere the same nested determinant argument gives a strictly increasing ratio by T′>0. These claims concern comparison with reflection and leave the general three-rate uniqueness question open.

### 13. Three arbitrary positive rates suffice on five consecutive possible links

Consider two chains with identical known positive masses and wall links, positive internal compliances and exact full endpoint Laplace readings. If the differences are confined to a block of at most five consecutive internal links, equality at any three distinct positive rates forces equality everywhere. The block need not be specified in the data. For example this covers every chain of at most six masses without a sparsity condition. For the general question of two three-change candidates the support union can extend further. The support span is the additional hypothesis here.

Use §1 to strip common exterior factors and put t=s². A block shorter than five or with fewer than five actual differences already follows from §1. Label five positions 1 through 5. In the dual path put g_j equal to the reciprocal of the intervening mass in gap j for j=1,…,4. Let D be the three by three tridiagonal Dirichlet stiffness on positions 2,3,4 with diagonal g_{i−1}+g_i and adjacent entries −g_i. Write R=diag(r₂,r₃,r₄), H=D+tR. The two-port stiffness of this block has entries
L=g₁+t r₁−g₁²(H⁻¹)₁₁, U=g₄+t r₅−g₄²(H⁻¹)₃₃, C=−g₁g₂g₃g₄/det H.
These are direct Schur complements, equivalent to the transfer since C≠0. They agree at each measured t, and at zero by the common gaps. Hence the cubic det H agrees identically. Its three roots are simple and strictly negative since R⁻¹ᐟ² D R⁻¹ᐟ² is positive definite and irreducible tridiagonal (the eigenvector is determined by its first entry).

Write primes for the second chain, f=(H⁻¹)₁₁ and h=(H⁻¹)₃₃. Multiplying L−L′ and U−U′ by the common determinant gives degree-four polynomials with the same four distinct roots and nonzero leading coefficients since both outer links differ. Thus they are proportional. At each pole the residue differences of f and h satisfy Δf_res=λ Δh_res with the same nonzero λ. Neither difference vanishes there by the degree-four factorization. In each chain the residue matrix of H⁻¹ has rank one and positive endpoint diagonal entries. The cross entry is g₂g₃/det H in both, so at every pole the positive diagonal residues A,B and A′,B′ obey AB=A′B′. Consequently λ=(A−A′)/(B−B′)=−A/B′. All poles therefore give f=−λ h′, since both functions vanish at infinity.

After normalizing by the leading behavior at infinity, this identifies the left diagonal resolvent of R⁻¹ᐟ² D R⁻¹ᐟ² with the right diagonal resolvent for the second normalized matrix. These Jacobi matrices must be reversals. Indeed for an end resolvent m(t), 1/m=t+a−b²m_tail, so the constant and 1/t coefficient at infinity recover a and −b², the off-diagonal sign is fixed negative, and recursion gives the remaining matrix. The center diagonals therefore agree, (g₂+g₃)/r₃=(g₂+g₃)/r′₃, contradicting five actual differences. This establishes the assertion, including asymmetric common masses.

### 14. A general bound on the number of common rates

For two distinct positive chains let ℓ be the inclusive span from the first to the last unequal internal link, retaining equal links inside. There are at most max(0,ℓ−3) common positive Laplace rates for the full two-port matrix. For ℓ≤2 strip all outside factors and use the single-link shear or §2. For ℓ≥3 suppose p=ℓ−2 positive rates coincide. Repeat the Schur description of the five-link argument with p interior sites. The cross entry forces det H to agree at these p points and at zero, hence identically. Multiplying the difference of left entries by the common determinant gives t(r₁−r′₁)det H plus a polynomial of degree ≤p−1. Its two highest coefficients have the same strict sign since det H has positive coefficients. But this degree p+1 polynomial vanishes at zero and the p distinct positive points, which requires opposite signs. This shortens the five-position argument. We next use the pole calculation for an extra interior site.

In particular for L candidates already matching q≥1 full rates, any 1+Σ_pairs(ℓ−3−q) distinct fresh positive squared rate choices contain a rate at which every predicted full pair differs. At that rate testing the scalar on vectors (1,h) excludes at most two values of h per pair by a nonzero real quadratic. Choose the separating rate and h before the single final measurement. This variant needs coherent endpoint access.

### 15. Six consecutive positions with an equal interior product

Continue the five-link argument with six positions and any three distinct positive squared rates t_i. If the four strictly interior final compliances have the same product in both candidates, identical readings imply equality. In particular this eliminates every six-position reflection with common symmetric exterior, and applies also to asymmetric gaps. Shorter spans are covered by the common-rate bound. Write D for the interior stiffness, R for its compliance diagonal, H=D+tR and P=det H. The common leading coefficient and equality at zero and the three points imply identical P. Normalize by the fixed diagonal of D so the interior has diagonal h_j=1+t y_j, y_j=r_{j+1}/D_{jj}, j=1,…,4, and neighboring entries −a,−b,−c. Let F denote the normalized determinant.

The differences of trailing and leading size-three minors are nonzero constant multiples of t I(t), where I is the quadratic interpolant to F at the three t_i. Indeed the differences vanish at zero and equal a constant times t_i F(t_i) by the two measured diagonal entries and the differing outer compliances. If F has leading coefficient A and roots −λ_j, then
F−I=A(t+Σ λ_j+Σ t_i)∏(t−t_i).
Thus I never vanishes at a root of F. As in the five-link argument the equal cross residues and fixed proportionality of diagonal residue differences imply the two normalized Jacobi matrices are reversals. Consequently the y lists are reversals and a=c, by matching their normalized negative off-diagonals.

In one chain the trailing minus leading minor now equals
t[(y₄−y₁)G−a²(y₂−y₃)], where G=h₂h₃−b².
Hence at all three points F is affine in G. This is impossible by the nested determinant convexity in §12: G is the central positive two-site determinant and F/G the determinant of the positive Schur complement. For completeness put u=G′/G and let λ be the larger eigenvalue of the central block's normalized derivative. Then (F/G)″≥−2λ(F/G)′ by the Schur derivative bound, and 2u−G″/G′−2λ>0 since the second eigenvalue is positive. Therefore the derivative of F′/G′ is positive. No line in G can meet F at all three points. A possible six-position exception would have unequal interior products. Longer spans remain open for arbitrary triples of rates.

## Choosing rates that distinguish all candidates

### 16. A universally separating schedule from a stiffness ceiling

**The main design result.** An upper bound on link stiffness changes the rate-selection problem. Suppose the positive masses and the two wall links are known. Let m₀>0 be a lower bound on bead masses and r₀>0 a lower bound on final internal compliance (in this section the subscript 0 denotes a bound). A defect may stiffen or soften a link. Choose k positive Laplace rates by

    s_l² = 2·6^(l−1)/(m₀ r₀),   1≤l≤k.

Full two-port measurements as in §1 distinguish any two allowed chains differing at most at 2k links. Consequently the data uniquely identify any k or fewer changes relative to the known baseline. The result is independent of chain length and requires no upper bound on compliance. This explains how to avoid the §7 obstruction. With masses in kg and compliance in m/N, s_l is in inverse seconds. These are k weightings of the same two impulse-response records. Rate count and impulse count are different.

**Proof by force products.** Use the dual transfer of §1. For a fixed t=s² propagate (F,b) with b=t u from (1,0) on the left. In a second candidate propagate with the same starting state. At a shunt the oriented area of the two column states increases by t times the compliance difference times the force product. A common mass preserves area by determinant one. If the endpoint matrices coincide so do the transfers. Initial and final areas are zero. Dividing by t gives a homogeneous equation for compliance differences with strictly positive force products as coefficients. Reverse the two paths to obtain another equation at the same rate.

For one propagation the multiplier from site i to i+1 with mass gap m and compliance r_i is

    F_{i+1}/F_i = 1 + m(t r_i + b_i/F_i),

where b_i is the incoming slope. It is nonnegative, and b_i/F_i≤1/m₀ by the preceding gap, starting from zero. Thus the multiplier lies between mt r_i and mt r_i(1+2/(t m₀r₀)). At the next higher squared rate the multiplier increases by a factor at least 6/2=3. A single forward step at even the lowest rate has multiplier at least 3. Both facts hold in either direction and for both profiles.

List the right-start rows in order of decreasing rate and then the left-start rows in order of increasing rate. Keep columns of nonzero differences in physical order. For any two adjacent rows and columns, the positive matrix W satisfies

    W_{i,j+1} W_{i+1,j} / (W_{i,j} W_{i+1,j+1}) ≤ 1/9.

Indeed on a common side each step contributes two factors ≤1/3. Across the center of the row order the right-start row decreases and the left-start row increases, each by at least nine in its direction. Larger column gaps only strengthen these inequalities.

With d≤2k differences choose d consecutive rows. Scale columns successively by positive factors so the ratio of columns i+1 to i is at most 1/3 in row i and at least 3 in row i+1. To do this, multiply the next column relative to the current one by the reciprocal geometric mean of those two unscaled ratios. The displayed cross ratio then gives both bounds. All rows farther above or below satisfy the same respective bounds. Hence every row entry at distance h from its diagonal is at most 3^−h times its diagonal. The finite off-diagonal sum is strictly below the diagonal since 2Σ_{h≥1}3^−h=1. The square matrix is invertible by strict diagonal dominance, so no nonzero difference vector can remain. This resolves the failure of the unscaled test in §4 by changing the rates. The geometric choice gives the simple adjacent ratio estimate directly.

### 17. The number of rate samples is sharp

For n≥2k+1 no fixed list of k−1 positive Laplace rates suffices uniformly. Take the unit chain and the k links immediately to the left of center. With p=e₁+e_n, q=e₁−e_n and G=(K+tM)⁻¹, reflection negates B=pᵀGq and interchanges the two diagonal measurements while preserving the cross entry. Put t=2 cosh u−2. At baseline the two endpoint Green columns are sinh((n+1−i)u)/sinh((n+1)u) and sinh(iu)/sinh((n+1)u) at mass i. Differentiating in the compliance of link j gives the product of the p and q edge differences, a nonzero row factor times sinh((2j−n)u) by the difference of squares. The matrix on k−1 distinct rates and the first k−1 chosen links is invertible. For increasing positive arguments the kernel sinh(xy) has strictly positive minors by its positive odd-power series and Cauchy–Binet with generalized Vandermonde determinants. Apply the implicit function theorem to B=0 at the rates, varying the last link freely near the unit profile. Reflection gives a distinct partner with identical full data and final compliance at least 1/2. Repeated rates can be padded to distinct rates. This lower bound concerns nonadaptive lists.

### 18. Arbitrarily narrow relative rate bands

Even t_l=T c^(l−1) for **any** fixed c>1 suffices once T is sufficiently large depending only on c,k,m₀,r₀. Here are details for a uniform bound, including very long paths. Write Q=T m₀ r₀. Use square consecutive rows as above and denote their adjacent cross ratios by z_ij. With a gap of g≥1 physical links between two columns, same-direction ratios lie in

    [c^(−2g)(1+2/Q)^(−2g), c^(−2g)(1+2/Q)^(2g)].

Cross-center ratios are at most (1+Q)^(−4g). This converges uniformly in g to the model ratios c^(−2g) within each side and zero across sides. To see uniformity, for Q large the two same-side geometric bases are ≤1/c, so their gth powers vary by at most (1−1/c)^−2 times their base difference, using the geometric series derivative.

The determinant divided by the main diagonal product is a polynomial in z_ij. In a permutation term the exponent on z_ij is min(i,j) minus the number of selected cells in the first i rows and j columns, nonnegative by counting. This follows by telescoping adjacent log differences, with indices starting at one. In the model with zero cross-center ratios all permutations crossing that row split disappear (the split ratio at i=j has positive exponent). Each remaining diagonal block is a normalized Vandermonde determinant: after column scaling the rows are consecutive powers of c^(2j_site) on the left-start side, or of c^(−2j_site) in reverse row order on the right-start side. The normalized product is ∏_{a<b}(1−c^(−2g_ab)) within each block, g_ab the site distances. Therefore the model determinant is ≥(1−c^−2)^(d(d−1)/2)>0. For d≤2k the polynomial is uniformly continuous on the closed unit cube. This gives the claimed uniform threshold. One explicit implementation can bound the polynomial change by d! d³ times maximum ratio error, by telescoping monomials. This construction permits an arbitrarily small relative bandwidth at the cost of increasing the starting rate.

### 19. A direct test on the previously hidden pair

Seed 105, 25 positive integer trials at each k=1…8, with 2k through 2k+4 available internal sites and 2k selected columns. The cross-ratio inequalities and positive integer determinants held in all 200 trials. The independent 160-trit dynamic solve uses boxes containing the §8 solution. Here m₀=1 and r₀=2/3 suffice, giving squared rates 3,18,108,648. Every rate now separates the pair. Left minus right endpoint compliance lies in [0.00002504741142505345,0.00002504741142505346] at 3 and [0.00000000235723738657,0.00000000235723738658] at 648. These are inverse stiffness in normalized units. The shrinkage matters in practice. Neither high-rate theorem supplies a chain-length-independent sensor tolerance.

### 20. A finite stopping bound for the high-rate inverse

Work with the transfer matrices for §16. Let H≥1 bound every entry at each rate for two candidates, and let E bound their maximum absolute entrywise discrepancy. Reflection swaps diagonals, so the bounds work both ways. For d nonzero differences,

    ‖δr‖∞ ≤ 2·3^(d−1) H^(2d−1) E / t_min,    t_min=min s_l².

Indeed each Wronskian residual is bounded by 2HE/t_min by taking the determinant of the two first transfer columns and subtracting one from the other. Each force product is between 1 and H² by monotone propagation. Thus successive column scaling factors in §16 have ratios between H^−2 and H². Normalize by the resulting diagonal. The diagonal dominance margin is ≥3^(1−d) because even two full geometric tails through distance d−1 sum to 1−3^(1−d). The maximum-component inequality for a diagonally dominant solve gives the bound after restoring scales.

For exact known data the (2,1) entry of any one transfer is at least t Σ r_i over internal links, since the first column starts at (1,0) and all forces stay ≥1. Thus every trial support has a compact search box with explicit upper and lower compliance bounds. A dense refinement grid or interval subdivision on the finitely many supports with positive links can attain any positive transfer tolerance by continuity. Accept once the displayed bound meets the desired link error, using the actual trial and measured transfers for H. For noisy data one must include the error of the port-to-transfer inversion, especially division by a small cross response. This is a finite accuracy guarantee and can be conservative.

### 21. Three changes from two adaptively chosen rates

At any first positive rate, pick three proposed locations i<j<l. Strip known factors to obtain J(t r_l) R J(t r_j) L J(t r_i) with R,L known. Its upper-right entry is

    (RL)₁₂ + t R₁₂ L₁₂ r_j.

Both off-diagonals are positive. Solve for the middle change then use §2 for the two outside ones. Pad smaller supports or use the smaller decoder. Thus at most one candidate per triple survives. To choose the second rate, use the left endpoint alone. Its rational response g₁(t) distinguishes all distinct chains as functions. For known masses and left wall stiffness, letting κ_i=1/r_i gives

    1/g_i=t m_i + κ_{i−1}+κ_i − κ_i² g_{i+1},    g_{n+1}=0,

where g_i is the first diagonal inverse of the trailing principal block. The large-t constant after removing t m_i recovers κ_i since g_{i+1} tends to zero. Recover g_{i+1} and iterate. Hence any two distinct candidate responses coincide at only finitely many t. Test positive integers until all first-rate candidates separate. This gives an adaptive scalar second probe without a compliance floor. The rate depends on the observed first matrix. §17 concerns fixed schedules.

### 22. Twenty exact survivors

Seven unit masses, unit baseline, changes (1,−1,2)×10^−5 at links (1,3,6). At t=1 every one of the 20 possible triples gave a distinct admissible candidate. The first trial t=2 separated all left scalars, minimum difference greater than 8×10^−10. The observed left response was 18193992124564991/67900806622794973. Exact fractions were obtained with the continued fraction and independent endpoint determinants with 128-trit verified matrix checks on the planted chain.

**Decision sequence for the example.** Write G(t) for the measured two-port matrix and g(t) for its left diagonal entry. All seven masses are one, the wall and baseline compliances are one, and the altered links are indexed from the left.

    First measurement        G(1), full matrix
    Support list             All 20 triples from six internal links
    Second measurement       g(2) = 18193992124564991 / 67900806622794973
    Minimum predicted gap    Greater than 8 × 10^−10
    Selected links           1, 3, 6

The first reading suffices to assign one parameter vector to each triple. Only the last scalar separates the surviving predictions in this procedure.

### 23. Strict advantage of adaptive rate choice

For k≥3, one exact full two-port measurement followed by at most k−2 adaptively selected left scalars identifies ≤k defects on any finite known positive chain. In particular k−1 rates suffice without specifying a stiffness ceiling. With n≥2k+1 this is strictly fewer than the nonadaptive lower bound of §17.

For each proposed support fix all but three of its variable compliances as free parameters. §21 expresses the last three rationally in those parameters and the first measurement. All denominators are nonzero on the positive admissible domain. The first candidate set thus has algebraic dimension ≤k−3, including closure. Equivalently each rational graph lies on a variety with function field contained in a rational function field of at most k−3 variables. Supports with at most three entries contribute finitely many points.

After every observation take the complex Zariski closure of the remaining real admissible candidates. It has finitely many irreducible components. On every positive-dimensional component choose two distinct admissible points away from the other components, possible by density. By §21 select one common new positive t avoiding equality on all these finitely many pairs. For any returned scalar the cleared response equation then cuts each positive-dimensional component by a proper closed subset. Thus maximum positive dimension drops by at least one, while old isolated points either remain or disappear. After at most k−3 such probes there are finitely many candidates. A final scalar separates them as in §21. The dimension argument uses standard facts on [dimension of finite-type algebras](https://stacks.math.columbia.edu/tag/00OO) and [chains of irreducible closed subsets](https://stacks.math.columbia.edu/tag/04MS). For general k this is an exact-data existence bound with algebraic candidate selection. The k=3 implementation uses only finite support enumeration.

## A mixed force product and shorter schedules

### 24. One more identifiable link at the same probe budget

Retain the known mass floor m₀, known positive walls and compliance floor r₀. Full endpoint matrices at q≥1 positive Laplace rates with s_l²=2·6^(l−1)/(m₀r₀) distinguish every pair of chains differing at most at **2q+1** internal links. This is sharp for predetermined rates over sufficiently long chains. In §17 take k=q+1 and n≥2k+1. Arbitrarily small reflected changes on disjoint opposite supports give a pair differing at most at 2q+2 sites with equal data at any q fixed rates. Use a floor strictly below the unit baseline. The usual fixed count for k unknown changes remains k because their union can have 2k sites.

**Derivation.** At any measured t=s² propagate two force and slope solutions in the two candidate chains. The determinant of these columns increases at site j by t times the compliance difference times the product of the two forces. Common gaps preserve determinant. Equal complete transfers imply equal initial and final determinants for **any** pair of starting columns, since the same determinant-one map acts on both. Thus any pair gives a homogeneous equation in the differences, including one solution started at each end. The earlier right-start rows in decreasing rate order and left-start rows in increasing order each use the product of both candidates' forces. Insert between them at the lowest rate a row using a left-start force from the first chain and a right-start force from the second. Starts are unit force and zero slope, with slope sign reversed for backward propagation.

At an adjacent site step let f_A,f_B denote forward multipliers and b_A,b_B backward multipliers. All are ≥3 at the lowest rate since each is at least 1+tm₀r₀. Across the three central rows the rightward ratios are 1/(b_A b_B), f_A/b_B, f_A f_B. Their successive quotients are ≥9. Same-direction comparisons follow from the §16 bound mt r_j ≤ multiplier ≤ mt r_j(1+2/(tm₀r₀)) for a gap of mass m, giving at least threefold growth per factor between rates. Multiplying over skipped sites preserves the bound. For h≤2q+1 discrepant links take any h consecutive rows. Scale each next column relative to its predecessor by the reciprocal geometric mean of their ratios on the two adjacent diagonal rows. Off-diagonal entries at distance j are then at most 3^(−j) times their row diagonal. Finite geometric tails give strict diagonal dominance. Hence no nonzero discrepancy survives.

### 25. A shorter adaptive schedule and a list-size bound

For k≥2 known-baseline changes with the compliance floor, use q=floor(k/2) full rates as above. Each trial support of size ≤k now admits at most one positive candidate; this follows from k≤2q+1 for comparisons on the same support. Enumerating supports gives a finite list. A final adaptive left scalar separates the list because distinct chains have different rational left-end resolvent functions by §21. Thus **floor(k/2)+1** rates suffice, improving k−1 for k≥5 under the stated floor. For k=1 one full rate suffices. In particular testing 1+(2n−2) binom(L,2) distinct positive squared rates for L candidates suffices since each nonzero cross-multiplied scalar difference has degree at most 2n−1 and already vanishes at one initial rate. The menu is searched on predictions. Only the selected scalar is measured.

More generally if q<k and k≤2q+1, any two distinct survivors with change sets S,T must satisfy |S∪T|≥2q+2. If n−1≥k, pad each support to size k. Then any subset of size j=2k−2q−1 occurs in at most one padded support. Thus L≤binom(n−1,j)/binom(k,j). For q=k−1 distinct survivors must have full disjoint k-supports and L≤floor((n−1)/k). This connects fixed schedules to the scalar selection cost. The optimal adaptive count for general k remains open.

### 26. Isolated defects with no final stiffness ceiling

Suppose the known finite baseline has minimum internal compliance r_b>0, and each candidate's actual change set contains no neighboring links. Final compliances need only be positive. Then the adaptive bound floor(k/2)+1 in §25 holds using r_b in place of the unknown final floor. Within a fixed trial support any two distinct discrepant positions have a strictly intervening unaltered link. In both directions the multiplier comparison at this intervening site supplies the same factors as the mixed-row argument. All other multipliers are ≥1 and nondecreasing in t, since the incoming slope ratio evolves by z↦(z+t r)/(1+m(z+t r)), starting at zero. Thus the mixed-row argument over the selected positions and the finite-list argument apply. For k=1 one full rate suffices by §1's stripping argument on a pair of possible positions.

In fact **k fixed rates** t_l=s_l²=4·18^(l−1)/(m₀r_b) distinguish the whole isolated class. Use just the original 2k pure rows of §16. At an unaltered link in one chain the multiplier across a same-direction rate step grows by at least 18/(1+2/4)=12. From one discrepancy to the next in either direction, at least one multiplier traverses a baseline site. Indeed if the starting discrepancy is changed in both chains the next physical site is unchanged in both, and cannot be a discrepancy. Otherwise the starting site itself is unchanged in at least one. The central row comparison uses a forward and backward factor each ≥5, one per direction. Thus adjacent cross ratios improve on the required factor nine. The same fixed design rules out any pair with disjoint change sets even if neighboring sites can change. For n≥4k+1 the fixed count is sharp on unit chains by §17 using every other position to the left of center and its reflection. For any increasing positive distances and positive rates the sinh kernel is strictly totally positive by its positive odd-power series and Cauchy–Binet. Thus k−1 fixed rates admit an arbitrarily small nonzero mirrored alias by the implicit function theorem. There are enough strictly left positions since floor((n−1)/2)≥2k.

## A finite menu for the last scalar

Let d be the first differing link for a pair of survivors, numbered from one at the left. The rational left compliance is a ratio of polynomials of degrees at most n−1 and n. The continued fraction shows that the pair difference starts with a nonzero multiple of t^(−2d) as t grows. At the first changed link the difference in the constant term of the reciprocal compliance gives a t^(−2) difference of the compliances. At each preceding common link the two denominators introduce another factor of t^(−2). Thus clearing the two degree-n denominators leaves degree at most 2n−2d. The q initial rates are already roots. Consequently any list of 1+Σ_pairs(2n−2d−q) fresh positive squared rates contains a scalar separator. Among these predictions choose the setting with largest minimum pairwise distance Δ. For exact first-stage data and a finite list with at least two candidates, a last-scalar error strictly below Δ/2 permits nearest-value decoding. At equality the closest midpoint is ambiguous.

When a coherent combination of endpoints is available the common-rate bound above gives a second menu depending on span. These are choices among computed predictions. Each requires only one additional scalar acquisition.

## Distinguishing prescribed rates from designed rates

The four-rate construction chooses the positive baseline after the rates have been prescribed. The geometric schedule uses the available bounds before selecting the rates. The two results are therefore compatible. With a floor on final compliance the mixed equation supplies an extra identifiable site, and with isolated defects a known intervening baseline link supplies the needed growth. For three arbitrary rates the short-span results reduce a possible counterexample to six positions with unequal interior products or a still wider span.

---

# Reading a Binary Optical Stack from Transmission, Reflection and Coherent Fields

Sean Brady  
December 26, 2026

## Abstract

Transmission through a one-dimensional lossless stack can agree at every frequency for exponentially many distinct sign arrangements. We identify the path invariant responsible for a family of these coincidences and give a second observable whose equality is exactly a signed tridiagonal spectral identity. At a quarter turn and sheet magnitude 1/2, one complex coherent boundary value determines the full sign word, including its length. In a separate strong-reflector regime we derive the exact noise threshold for known and unknown lengths. Designing weak graded reflectors instead yields a precision law of N/(2K)+O(1) fractional bits per real component for N signs and K effective tones. The design corrects missing and corrupted readings. A 32-tone implementation recovers 496 signs after any one erasure with 20 fractional bits per component.

## Three experiments

A stack has two independent travelling amplitudes on each side. We first ask what information survives the choice of boundary conditions. We then fix the quarter-turn phase and optimize the separation of reflected amplitudes. Finally we allow the layer strengths to depend on position and treat precision as the scarce resource. The last experiment changes the device as well as the measurement. Throughout, a sign means the sign of the amplitude reflection coefficient at the specified reference plane.

**Reference planes.** In one-sided scattering the right incident amplitude is zero. In a coherent boundary experiment both components on the right are prescribed. A half-gap phase on each outer side leaves the power unchanged and rotates the measured complex amplitudes by known phases. We explicitly use the symmetric half gaps in the signed-path calculation. The arithmetic decoder for one-sided reflection uses the plane of the first sheet.

**Reading the bounds.** The calibration h=1/2 gives exact arithmetic recovery, with sufficient finite-precision bounds. The sharp geometric spacing formula uses h≥1/√2. In the coding sections the magnitudes vary with the intended symbol positions, so the bit rate includes a design assumption as well as a noise assumption.

## Two indistinguishable nine-sheet stacks

Nine equally spaced partial reflectors admit two different sign patterns with identical transmission at **every frequency**, even including all internal reflections. The first such pair in a binary census is `++-++---+` and `++---+--+`. Neither reversing the stack nor changing every sign relates them.

**Two stacks at equal spacing.** Columns give successive sheets from the input plane. A global sign change and a full reversal have already been factored out.

    Sheet      1  2  3     4  5  6     7  8  9
    Stack A    +  +  −     +  +  −     −  −  +
    Stack B    +  +  −     −  −  +     −  −  +

Only the middle three signs change. The outer two blocks supply the same transmission polynomial in either order of the inner switch paths.

## Model and first calculation

Use forward and backward amplitudes with transfer matrix [[2,x],[x,2]]/√3 for a sheet x=±1 and diag(exp(−iθ),exp(iθ)) for a gap. Each preserves forward minus backward intensity and has determinant one. For the product mapping right amplitudes to left amplitudes, transmission from the left with no incoming right wave is 1/M11. Strip the common factors to use integer matrices and gap diag(1,z), z=exp(2iθ). The upper left polynomial for both stacks is

    512 − 416 z² + 306 z⁴ − 368 z⁶ + 128 z⁸.

Each append sends (a,b) to (2a+xzb, xa+2zb) for the first row. Enumeration keeps the greatest sign tuple under reversal and global sign. Equality on the unit circle implies polynomial equality. An exact integer census for lengths 2 through 14 found one nonsingleton class at length 9 and four at length 12.

## Mechanism

Write u⊗v for a word made by concatenating copies of v multiplied by successive signs of u. Here v=++− and u is ++− or +−−. For any block v let its transfer matrix be [[a,b],[c,d]]. Negating signs conjugates by diag(1,−1), so each copy changes only the signs of b,c together. Reversing v transposes the block by symmetry of sheets and gaps. In every path from channel 1 back to channel 1 the two switch directions occur equally often. Thus only bc enters, and reversing every copy preserves both diagonal entries. Reversing the entire system then gives reversal of u alone. This argument holds for arbitrary common sheet strength and arbitrary gaps between copies if those gaps are reversed along with u. Internal gaps reverse along with v.

### Unbounded ambiguity

For k factors independently chosen as (1,±1,−1), all 2^k products of length 3^k have identical transmission. Indeed the contraction above preserves a,d and bc under a factor reversal, even through further outer sign modulation (bc follows from the determinant). The signs at zero-based positions 3^j recover the choices. Initial signs are positive, and normalized full reversal flips every choice, leaving exactly 2^(k−1) inequivalent members of this family. Losslessness also forces equal reflected intensity. At k=5, exact arithmetic gives 32 distinct complex reflections and one common transmission denominator at the phase below, plus exact flux conservation. The tests used Gaussian rational arithmetic.

## One rounded complex reflection decodes an arbitrary binary stack

At the single calibrated round-trip phase z=U345=(3−4i)/5, even the unknown length is recoverable. Reference the reflected amplitude to the first sheet. Write r=M21/M11 and R for the reflection of the remaining stack. Then

    r=(x+2zR)/(2+xzR),   R=(2r−x)/(z(2−xr)).

In this paragraph write ϖ=2−i so z=ϖ/conj(ϖ). Reduce Gaussian integers modulo ϖ by substituting i=2 modulo 5. Starting at the empty reflection 0, induction gives a denominator nonzero modulo ϖ and r=x/2 modulo ϖ for every nonempty stack. Thus twice the residue reads the next sign, and zero signals termination. For example the one-sheet reflection 1/2 gives + and leaves zero. In an unreduced fraction cancel common ϖ factors before reading. This gives exact uniqueness for all finite lengths.

### Finite accuracy and efficient recovery

Assume length at most N≥1. Clear gap denominators by using diag(conj(π),π). The unnormalized product has Gaussian integer entries bounded in magnitude by B=3^N 5^((N−1)/2), by the operator norms of sheets and gaps. Thus r=p/q with |q|≤B. Distinct readings differ by at least 1/B² by cross multiplication. Define D=2B². A Gaussian integer observation Y with |Y−Dr|<1 suffices. Rounding each component of Dr to nearest guarantees this in the absence of other errors. Any measurement error counts toward that same total budget. This is a sufficient worst-case precision bound.

Recover the exact ratio without enumerating stacks. Reduce the Gaussian integer lattice with basis (1,−Y),(0,D). Its vector (q,Dp−Yq) has squared norm strictly below D. Any independent vector has determinant magnitude at least D with it and hence is longer by the area inequality. For completeness, order basis vectors by length and subtract the nearest Gaussian multiple of the shorter from the longer while this shortens it. Squared lengths decrease integrally. At termination for ordered u,v, the projection coefficient of v onto u lies in the centered unit square, so the perpendicular part has squared norm at least |u|²/2. In au+bv, Gaussian |b|²≥2 now suffices for length at least |u|. For unit b the nearest-multiple property gives length at least |v|, and b=0 is immediate for nonzero vectors. Thus u is shortest and proportional to the desired vector, giving the same ratio. Then peel the signs as above.

### Arithmetic checks

Exact Gaussian integer reduction recovered all 30 factor words for k=1 through 4 with a common N=81, then a 243-sheet pattern given by + for odd bit count of the zero-based index and − otherwise. In the latter case D had 402 digits and reduction took 358 shortening steps. Independent forward evaluation checked both the recovered words and their ratios.

At N=243 the exact logarithmic expression is log D=log 2+486 log 3+242 log 5.

For h=1/2 the remaining question is which common phase maximizes minimum complex separation as a function of length.

## Better phase and sharp denominator bound

**Quarter-turn calibration.** It reduces the sufficient D from 402 digits to 200 at N=243. With the same lattice reduction, the new phase decoded all 8,190 nonempty binary stacks through length 12 and two length-1,000 cases (period four and bit-count parity) from rounded complex data. Here θ=π/4, i.e. a one-way gap of one eighth wavelength. The phase, sheet strength and first reference plane are assumed known exactly.

Use integers p,q for M21,M11 before sheet normalization. Start at (0,1). Prepending x sends them to (xq+2ip,2q+ixp). Reduce modulo 3 in the Gaussian integers. In this field of nine elements i is nonreal. If p/q reduces to 0 or ±1, the new denominator remains a unit modulo 3 and twice the new ratio equals x modulo 3, since 4−1=3. This inductively reads every sign. Inverse update after identifying x is

    (p,q) ← (−i(2p−xq)/3, (2q−xp)/3).

Both divisions are exact even on the recovered reduced pair because 2p=xq modulo 3. Its denominator stays a unit modulo 3 since the original pair at each stage had that property and the recovered shortest vector is primitive (a common nonunit would shorten it).

### Where the maximum comes from

Before mixing at each sheet let T=|q|²+|p|² and X+iY=2ip conjugate(q), including the incoming gap. The next sheet followed by another gap sends

    (T,X,Y) → (5T+4xX, −3Y, 4xT+5X).

The final gap leaves T unchanged. Take absolute values to obtain a simultaneous upper envelope from (1,0,0) by the positive recurrence

    (t,a,b) → (5t+4a, 3b, 4t+5a).

Equality holds at every step by choosing x with sign X whenever X is nonzero. This gives x[j+2]=−x[j] in prepending order, so a repeating ++−− pattern attains the envelope (either initial sign free at each of the first two steps). Since |q|²−|p|²=3^n, the exact maximum of |q|² at n is H_n=(t_n+3^n)/2, increasing with n. The recurrence matrix has characteristic polynomial (λ+3)(λ²−8λ+9), giving growth rate 4+√7 by positivity of a power of the matrix. Use D=2H_N in the preceding recovery theorem. This denominator bound is sharp for the indicated transfer representation. Minimum spacing need not saturate the cross-product bound.

An exact search for closest pairs sorted rational coordinates and discarded pairs only when squared horizontal separation exceeded the incumbent squared distance. At length 4 alternating and uniform signs attain minimum squared separation 64/12769. At 12 the nearest pair shares eight leading signs.

### Prior method

Skaar, Wang and Erdogan, [Applied Optics 40, 2183 (2001)](https://opg.optica.org/ao/abstract.cfm?uri=ao-40-13-2183), use layer peeling on an equally spaced discrete mirror approximation with complex reflection spectrum data. The specific result here is a one-frequency arithmetic inverse for a known binary alphabet with explicit rounding tolerance.

## Coherent transfer and a signed path spectrum

### Interleaving in the bonds of an optical stack

For a sign word s define y_j=s_j s_{j+1}. These adjacent products recover s up to a common sign by successive multiplication, and reversal commutes with the map. For sign modulation u⊗v the bond word is a list of y(v) blocks separated by v_first v_last y(u), one separator per boundary. This gives simultaneous coincidences in a second experiment. Put one of two fixed scalar labels at each bond according to its sign and take the tridiagonal determinant with adjacent entries −1. Reversing v preserves this determinant. Indeed eliminate every copy of the same block in the tridiagonal matrix. Reversal swaps the two terminal diagonal entries of the inverse of each block. Each separator loses their sum, while the off-diagonal correction between successive separators is unchanged by symmetry. The eliminated determinant factors are unchanged as well. Polynomial continuation covers singular blocks.

Consequently k factors (1,±1,−1) give 2^(k−1) inequivalent arrangements with the same optical transmission and the same labelled path polynomial on 3^k−1 bonds. At each level the two possible bond blocks are reversals, with a fixed product of end signs. The reduced separator problem again has two scalar labels, so induction applies.

The two readouts have different formulas. For common sheet magnitude 0<h<1, divide out the known sheet and gap factors to leave sheets [[1,sh],[sh,1]] and gaps diag(1,z). The upper-left polynomial is Σ_S h^(2r(S)) z^|S| ∏_{j∈S} y_j over gap subsets S with r(S) nonempty runs. Each run switches channel at both ends and acquires the intervening phase, giving the stated product by telescoping. This connects paper 01 to 08 while preserving the distinct measurement conventions.

### An exact optical transfer entry for a path with signed diagonal

Use symmetrically split gaps and unit determinant. A sheet with sign s has matrix [[exp(−iθ),sh],[sh,exp(iθ)]]/√(1−h²) for 0<h<1. In the orthonormal sum and difference basis this becomes H_s=[[a+sb,c],[c,a−sb]], with (a,b,c)=(cos θ,h,−i sin θ)/√(1−h²). For a word of m sheets, the lower-left entry of H₁⋯H_m equals c times the path determinant with m−1 diagonal terms 2a+b(s_{j+1}−s_j) and adjacent entries −1. Indeed if the running bottom row is (u_j,v_j), then u_{j+1}=(a+s_{j+1}b)u_j+c v_j and c v_j=(a−s_j b)u_j−u_{j−1} by determinant one. Start u₀=0,u₁=c. This identifies a coherent transfer combination calculable from a full transfer matrix.

The correspondence works both ways for polynomial identities. For sin θ≠0 the pair (2a,2b) ranges over an open set as h,θ vary. Equality of this entry for all settings at fixed length therefore equals spectral coincidence for all g of the path adjacency plus g diag((s_j−s_{j+1})/2), evaluating its characteristic polynomial at x=2a,g=2b. This tests a coherent linear combination of transfer entries.

### Nine sheets with equal transformed entry but unequal transmission

Consider the two words `++-+---++` and `-+++--++-`. Both give the same characteristic polynomial for the eight-dimensional path at every g. This can be verified by starting with P₀=1, P₁=x−g(s₁−s₂)/2 and iterating P_j=(x−g(s_j−s_{j+1})/2)P_{j−1}−P_{j−2} through j=8. A constant intertwiner would commute with the path adjacency and intertwine the two signed diagonals. The resulting homogeneous system on 64 entries has rank 64. The transformed entry therefore coincides universally even though a fixed similarity is unavailable.

The ordinary upper-left polynomial differs already at z². The bond sequences `+---++-+` and `-++-+-+-` each sum to zero. Their adjacent-product sums are −1 and −5. The formula over gap subsets gives a difference 4h²(1−h²) in the z² coefficient. The words are obtained by concatenating X, the reversed negation of X, and Z, then exchanging the outer blocks, where X=`++-` and Z is its reversal.

### Flipping the last sheet

Replace the second word by `-+++--+++`. The trace of the signed path diagonal is now −1 instead of zero, by telescoping. Equal spectra require g=0, where both paths reduce to the same adjacency matrix. Thus the internal sign identity above is sensitive even to a change of the last sheet alone.

### One phase suffices with the two complementary readouts

At h=1/2, θ=π/4, write the split-gap transfer as [[A,B],[conj B,conj A]]. Observe A (reciprocal complex transmission at these planes) and the real scalar C=Im A+Im B from the transformed lower-left entry iC. These determine the sign word exactly modulo reversed negation, even with length unknown. In fact Im B=C−Im A and (Re B)²=|A|²−1−(Im B)² by flux conservation. The two choices B and −conj B are realized by the original and reversed-negated stack, since reversal transposes and sign negation conjugates by diag(1,−1). Each full matrix gives at most one word by the quarter-turn residue decoder applied to exp(−iθ)conj(B)/A after removing the exterior half gaps. Thus one additional sign of Re B distinguishes the two whenever distinct. A fixed point necessarily has even length, so odd lengths always have two orientations. Neither observable alone gives this general conclusion, as the two nine-sheet comparisons show.

For known length m a componentwise error strictly below 1/(4√2·3^(m/2)) in Re A, Im A and C still permits this recovery. Each product path has denominator 3^(m/2) and a phase exp(iqπ/4) with integer q of parity m for A and m−1 for B, since a switch has no phase. Each real component lies on a grid with step 3^(−m/2) for even parity or 3^(−m/2)/√2 for odd parity. Round A and C−Im A to their respective grids before the square root. The error on the latter is at most twice the input tolerance. This is a sufficient bound in transfer coordinates.

### Exact finite census of complementary optical data

To enumerate the readings, let p,q be the Gaussian integers in the quarter-turn recursion for a word of length m. The split-gap entries are A=q exp(−imθ)/3^(m/2) and B=conj(p) exp(i(m−1)θ)/3^(m/2). Powers of i and at most one factor (1±i)/√2 suffice. Independent integer enumeration at these settings covered lengths 1–21. At each m the joint key count equals (2^m+f_m)/2 where f_m=0 for odd m and 2^(m/2) for even m, exactly the fixed words of reversed negation. No extra collision occurred. At m=21 the counts for A, C and joint data were 524466, 1046296 and 1048576. C alone first lost a class at m=6 (35 versus 36), earlier than the all-parameter comparison at nine sheets. Because the A and B grids differ by √2, the C key is the ordered pair of their imaginary numerators for fixed length.

### One coherent complex datum recovers every orientation

With the split reference planes and quarter-turn setting, impose the right transfer vector (1,1) and read the first component W=A+B at the left. This is a coherent boundary experiment requiring both travelling amplitudes. It identifies the full sign word including length. For fixed m, each component decomposes uniquely into its two rational grid numerators since their scale ratio is √2. For unknown m, even m gives coordinates in Q(√2) and odd m in √3 Q(√2), whose intersection is zero by independence of 1,√2,√3,√6. Flux gives |A|>|B|. Within either parity the respective coordinate subspaces for A and B are unchanged by length increments of two. Recover A,B separately and use the residue decoder. This eliminates the residual reversed-negation ambiguity by changing the boundary setting.

For known parity and length at most M of that parity, distinct readings have maximum component distance at least 3^(−3M/2)/4. Indeed a nonzero real or imaginary difference δ lies in (Z+Z/√2)·3^(−M/2). Conjugate just the √2 in that numerator to obtain δ'. Then |δδ'|≥3^(−M)/2. The conjugate either flips B or A, so |δ'|≤2·3^(M/2) by the maximum row sum √3 per sheet. For unknown parity, put L=ceil(M/2). Then 2·3^L δ is an algebraic integer in the biquadratic field. The three other embeddings have component differences bounded by the same 2·3^(M/2) before scaling. Thus |δ|≥(2·3^L)^−4 (2·3^(M/2))^−3 by the integer norm. Half either separation gives a strict sufficient noise radius. Neither estimate requires an analysis of shortest vectors.

## A sharp threshold for reading the first sheet, and the resolution cost of reading them all

Allow sheet reflection magnitude h in (0,1), replacing each normalized sheet by [[1,hx],[hx,1]]/√(1−h²), still z=i. Let Δ_n be the minimum Euclidean separation between complex reflections of different length-n sign words. At h=1/√2,

    1/(4√2 H_{n−1}) ≤ Δ_n ≤ 2√2/H_{n−1},
    lim Δ_n^(1/n) = 2−√3.

Here H is the maximum **normalized** squared transmission denominator in this section. Thus one additional sheet costs asymptotically log₂(2+√3) bits per sheet in worst-case resolution, averaged over many sheets. Half the minimum distance is the supremal worst-case additive noise radius for unique decoding with known length. This describes additive complex amplitude noise only.

### Sign threshold

Put C=(1+h²)/(1−h²), S=2h/(1−h²). With normalized matrices the Stokes update above becomes

    (T,X,Y) → (CT+xSX, −Y, xST+CX).

Here Y/T=2 Re(r)/(1+|r|²) after mixing and T²−X²−Y²=1. For h≥1/√2, C≥3 and S/C≥2√2/3. Given |X|/T≤1/√2, the new xY/T is at least (S−C/√2)/(C−S/√2)≥1/√2 by monotonicity. This restores the X bound by the invariant, starting at (1,0,0). Therefore x Re(r)≥1/(2√2) uniformly. To peel exactly, use the sign and then R=(r−xh)/(i(1−xhr)).

For h<1/√2, repeat just the positive sheet and gap. The determinant-one cell has trace √2/√(1−h²) strictly between 0 and 2, hence distinct conjugate eigenvalues exp(±iφ). Some positive powers approach identity arbitrarily closely by the pigeonhole principle on multiples of φ modulo 2π (or hit identity periodically). The terminal gap does not affect reflection. Thus uniform positive and negative stacks of the same lengths approach reflection zero together. This rules out any uniform separation of first signs below the stated threshold, compatible with exact arithmetic decoding at h=1/2.

### Full-stack separation

The same absolute envelope (t,a,b) → (Ct+Sa,b,St+Ca) is attained by period four. Thus H_m=(t_m+1)/2. Its matrix has characteristic polynomial (λ+1)(λ²−(C+1)λ+1). The positive dominant root Λ governs H_m by positivity of a matrix power. At C=3 this is 2+√3.

For a shared prefix of m sheets including its last gap, write the normalized matrix first row as (A,B). Its disk transformation divides the distance between suffix reflections u,v by |A+Bu| |A+Bv|, by determinant one. This product is at most 4H_m≤4H_{n−1}. Suffixes beginning with opposite signs have distance at least 1/√2. Conversely take a maximizing prefix of length n−1 and append opposite single sheets. The denominator product is |A²−h²B²|≥(1−h²)H_{n−1}, since |B|²=|A|²−1. This yields the displayed bounds and more generally Δ_n=Θ_h(Λ^(−n)) for every fixed h≥1/√2.

Gaussian integers represent r=p/(√2 q). All words through length 12 satisfy the signed cone, flux identity and sharp maximum check. At n=4,10,50,100,1000 the explicit opposing-last-sheet pair was checked by exact cross multiplication. At n=1000 its squared distance times H_{999}² lies between 0.9451682368383048 and 0.9451682368383049 (96-trit outward bounds). This example raises a sharper question about the limiting constant and extremizers.

## Exact minimum spacing for every length and every h≥1/√2

The preceding constant question resolves algebraically. In the normalized envelope notation above, start (t,a,b)=(1,0,0), iterate n−1 times, then

    Δ_n = 2S / √((t+C)² + S² b²).

An extremizing pair consists of a common repeating ++−− prefix of length n−1 followed by opposite signs. This gives the exact guaranteed additive error radius Δ_n/2 (strict inequality for guaranteed unique decoding). At n=4 and h=1/√2 the squared minimum is 8/2665.

**Last-sheet pairs.** Reverse the whole transfer product by transposition to evaluate its top left entry. Now the two choices for the original last sheet act on the same reversed prefix Stokes vector T,X,Y. Their normalized squared denominators are (CT±SX+1)/2. The product is

    ((CT+1)²−S²X²)/4 = ((T+C)²+S²Y²)/4

by the flux invariant. The determinant magnitude between the two first columns is S, since it is already S for the two opposite single sheets and the common prefix has unit determinant. Dividing by the product of denominator magnitudes gives the distance. The positive envelope maximizes T and |Y| simultaneously, yielding the claimed formula among such pairs.

**Earlier disagreement cannot win.** Write m≤n−2 for the shared prefix length and u,v for the suffix reflections. Set U=2(Re u,Im u)/(1+|u|²), and likewise V. Both vectors have length at most one, and their first coordinates differ by at least √2. Hence |U+V|≤√2 by the parallelogram identity. Also

    |u−v| ≥ (2+|u|²+|v|²)/(2√2)
           ≥ √((1+|u|²)(1+|v|²))/√2.

For prefix first row A,B, the quantity |A+Bu|²/(1+|u|²) equals (T + L·U + (1−|u|²)/(1+|u|²))/2 where T=|A|²+|B|²≤t_m and |L|=2|AB|. The final term must be retained. By arithmetic-geometric mean, the geometric mean of this quantity and its v counterpart is at most (t_m+√(t_m²−1)/√2+1)/2. Thus the output distance is at least √2/(t_m+√(t_m²−1)/√2+1).

For t_m≥3 the denominator here is at most (1+1/√2+1/3)t_m. Meanwhile t_{n−1}≥Ct_m and b_{n−1}≥St_m, so the exhibited pair has distance at most 2S/(√(C²+S⁴)t_m). Since C²/S²+S²≥9 for C≥3 and √2(1+1/√2+1/3)<3, this is strictly smaller. For m=0 the lower bound is 1/√2 while the exhibited distance is at most 2/3. This covers all earlier disagreements.

The limiting scaled squared distance is S²/(1+S²β²), where β=lim b_m/t_m=S/(Λ−C/Λ) follows from the envelope eigenvector. At the threshold the result agrees with the 96-trit calculation above.

Exhaustive closest-pair checks through 13 sheets agree. Both suffix denominators enter the normalization. At threshold the determinant numerator is 4S²=32.

### Attaining the optimal noise radius in linear many steps

A decoder need only peel the first n−1 signs from the noisy reading by the exact sign rule above, then choose the nearer of the two remaining complete predictions **in the original measurement plane**. This takes O(n) arithmetic operations with growing operand sizes. It succeeds for every complex perturbation of magnitude less than Δ_n/2.

To see why, consider the decision boundary at any correct prefix m≤n−2. Before the prefix transformation it is the imaginary axis including infinity. For true suffix u and a boundary point v, use unit sphere coordinates

    W(u)=(2 Re u, 2 Im u, 1−|u|²)/(1+|u|²).

Their angle is at least π/4 by the first coordinate. Thus |u−v|/√((1+|u|²)(1+|v|²))≥sin(π/8) by the chord identity, and |W(u)+W(v)|≤2cos(π/8). These formulas extend by limits. In the preceding denominator argument the full three-dimensional coefficient vector (L,1) has norm T. Consequently distance to the transformed boundary is at least

    2 sin(π/8) / (t_m (1+cos(π/8))) = 2 tan(π/16)/t_m > 1/(3t_m).

The last inequality also follows from tan x>x and π>3. The exhibited last-sheet pair has half-distance at most 1/(3t_m). Hence the noisy observation cannot cross any early decision boundary, including an inverse pole. Induction gives the correct prefix. The last two predictions are separated by at least Δ_n. At equality of noise radius the closest-pair midpoint is ambiguous for every algorithm.

At threshold, use scaled coordinate √2r to eliminate irrational arithmetic. Each inverse acts on the observed numerator and denominator. A simultaneous prefix matrix tracks the final projective denominator to compare original-plane distances exactly. The test takes both members of an extremizing pair at lengths 1,2,3,4,10,100,1000 and four directions of noise with magnitude 999/1000 times the optimal radius. All 56 decodes returned the original signs.

## Unknown length changes the closest pair

For lengths 0 through N, including empty, the exact minimum distance is

    E_N = √((C−1)/(2 H_{N−1} H_N)),  N≥1,

with the same normalized H and h≥1/√2. A length-N repeating ++−− stack and its truncation to N−1 attain it. The two prefixes maximize H simultaneously because all sign sequences with x[j+2]=−x[j] remain of this form on reversal.

For the derivation, the determinant of two normalized amplitude columns is unchanged on removing their common prefix. The absolute value of their reflection difference is the remaining absolute determinant divided by the original product of first-component magnitudes. To see that every nonempty suffix has T≥C, start with T=C after one sheet and note that CT−S√(T²−1)/√2 is increasing for T≥C and ≥C there (use C≥3). Hence if one suffix is empty, the determinant is at least √((C−1)/2), exactly so for one sheet against empty. If both begin with opposite signs, then their reflection separation is ≥1/√2, and their column denominators each have magnitude ≥√((C+1)/2). Thus their determinant is at least (C+1)/(2√2)≥√((C−1)/2). For unequal lengths the original denominator product cannot exceed √(H_{N−1} H_N), giving the bound.

For equal lengths n the exact Δ_n formula is decreasing with n by the nonnegative envelope recurrence. Moreover, with t,a,b after N−1 steps, t²−a²−b²=1 gives (t+C)²+S² b²≤(Ct+1)². Consequently

    E_N²/Δ_N² ≤ (Ct+1)²/[2(C+1)(t+1)(Ct+Sa+1)] < 1/2.

So the closest pair has unequal lengths. To decode inside E_N/2, before each step test whether the current prefix alone predicts the measurement to within that radius. If so, stop. Otherwise continue using the sign test through prefix length N−2. Its decision boundary argument works for all nonempty suffixes with this shorter noise budget. With one slot left after the stopping test, compare both possible continuations in the measurement plane.

At threshold E_N²=1/(H_{N−1}H_N). Exact exhaustive comparisons for N=1 through 12 include all shorter lengths. For example N=4 gives 1/1170. Both members of closest pairs at N=1,2,3,10,100,1000 decoded correctly with four directions of perturbation at 99.9% of the sharp radius.

## Graded mirrors and optimal design

The formulas extend to an arbitrary known sequence of strengths 1/√2≤h_j<1 in physical order from the input. A shorter stack uses the indicated initial segment. Set C_j,S_j by h_j. Run the same envelope from the input in index order using C_j,S_j at update j. This is the Stokes computation for the reversed stack, whose transmission denominator is unchanged. Write t,a,b for the envelope after N−1 updates, H_j=(t_j+1)/2 and C,S for the **last** sheet. Then

    Δ_N² = 4 / [b²+(t+C)²/(C²−1)],
    E_N² = 2(C−1) / [(t+1)(Ct+Sa+1)].

The same closest pairs and decoders work, with each step using its own calibrated h. This covers known and unknown length. In particular the optimum for independent strength intervals above threshold is achieved by **weakest permitted earlier mirrors and strongest permitted last mirror**. Indeed the envelope is coordinatewise nondecreasing in every earlier strength. For the last strength, (t+C)/√(C²−1) is strictly decreasing, and (Ct+Sa+1)/(C−1)=t+(t+1)/(C−1)+a√((C+1)/(C−1)) is also strictly decreasing. This concerns discrimination under amplitude error at the chosen phase.

### Why the extremizers persist

All sign cone and envelope arguments are stepwise, including the last-sheet determinant and its comparison E_N²/Δ_N²<1/2. For any shared prefix m≤N−2, the final pair has half-distance at most 1/b≤1/(√8 t_m) because the penultimate update alone gives b≥√8 t_m. This is smaller than 2 tan(π/16)/t_m (use 2 tan(π/16)>π/8). Each suffix with opposite first sign lies on the other side of the transformed decision circle, so the chord between the two measurements crosses it. Each endpoint has at least the stated boundary margin. Thus no earlier sign split is closer, even for unequal nonempty suffix lengths.

To check early termination against a continuation, every nonempty suffix has T≥3. The induction uses the fact that for T≥3, CT−S√(T²−1)/√2≥C since T−√(T²−1)/√2≥1. Hence its reflection u has |u|≥1/√2. Its distance from empty after the prefix map is

    |u|/(|A| |A+Bu|) ≥ (√2−1)/H_m.

Meanwhile E_N²≤2/[(t+1)t], with t≥3 t_m, so E_N H_m≤1/√6<√2−1. The bound follows from (t_m+1)²≤t_m(3t_m+1) for t_m≥1. At m=N−1 only one extra sheet is possible, and maximizing the denominator product still gives E_N. Thus the stopping rule also remains optimal.

Every schedule with strengths chosen independently from {5/7,99/100} was checked by exact Gaussian integer enumeration through N=8 for known length (510 schedules), and N=7 for all lengths together (254 schedules). All predicted squared distances matched the closest-pair sweep.

## Arbitrary phases and irregular gaps

Let δ be the distance of the round-trip phase angle φ to π times the integers, 0≤δ≤π/2. For uniform h and gap, **uniform first-sign separation holds exactly when h≥cos(δ/2)**. Thus a quarter turn modulo π uniquely minimizes the critical strength. This optimizes the onset of the sign rule. Optimal finite-length resolution is a different objective.

For necessity, a uniform repeated cell with determinant one has absolute trace 2|cos(φ/2)|/√(1−h²). Replacing z by −z gives the corresponding sine, and is equivalent to alternating signs since negating an entire suffix negates its reflection. Below threshold one trace is strictly less than 2. Its powers return arbitrarily close to identity as before. Opposite first signs therefore have no positive uniform separation.

For sufficiency take α=δ/2>0, and allow calibrated phases φ_j with distance at least 2α from π times the integers and strengths h_j≥cos α. The transverse Stokes vector is 2r/(1+|r|²) as a complex number. After each sheet its real part in the signed direction is at least c=cos α. Indeed, before mixing the gap rotates the next suffix vector, whose angle is within α of the real axis modulo π and length ≤1. Consequently its real component has absolute value ≤c. For an empty suffix it is zero. Mixing yields signed real component at least (S−Cc)/(C−Sc)≥c because S/C≥2c/(1+c²). This gives the induction and the same sign-decoding margin. Also T≥C_min=(1+c²)/(1−c²) on all nonempty suffixes since CT−Sc√(T²−1)≥C for T≥C_min. The first sheet alone has T=C.

### Closest-pair reduction without periodicity

For N fixed, only compare the two final signs behind each prefix. For lengths 0..N compare each length-(N−1) prefix to its two one-sheet extensions. These reductions remain exact under the preceding irregular-gap assumptions. The maximizing prefix need no longer be period four. The following argument gives the reduction without requiring an envelope optimizer.

For any prefix in physical order compute the reversed stack by successive prepending, with the appropriate gap rotation before each appended sheet in physical order. Its T equals that of the original by transposition. Before the final sheet denote its rotated coordinates by T,X,Y where X is the real component in unnormalized Stokes units. The last-pair distance remains 2S/√((T+C)²+S²Y²). The nearer truncation distance squared for this prefix is 2(C−1)/[(T+1)(CT+S|X|+1)], less than half the squared pair distance by the same comparison as above.

Fix an arbitrary common prefix m≤N−2 with value T_m. Continue to N−2 choosing each sign to make T grow by at least C_j. Choose the penultimate sign to maximize |Y| after the last gap. The difference between the two possible Y values has magnitude 2 S_{N−1} T_{N−2} |sin φ_{N−1}|, since before the rotation only the real coordinate changes with sign. Thus

    |Y| ≥ T_m · 2c sin(2α)/(1−c²) ≥ √8 T_m.

This constructs a last-sheet pair of half-distance ≤1/(√8 T_m), smaller than the transformed boundary margin 2 tan(π/16)/T_m, which used only the cone. No earlier disagreement with both suffixes nonempty can attain the minimum. For an earlier stop choose instead the growth-maximizing penultimate sign, obtaining T≥3T_m. Its available truncation distance is ≤√(2/[(T+1)T]), and multiplying by (T_m+1)/2 gives ≤1/√6. The early-stop lower bound √2−1 in those units still applies. Thus all earlier stops are excluded as well. The sign decoder and stopping test remain optimal given the radius. Finding that radius by the stated prefix search can take exponentially many cases.

Seed 104 selects 70 schedules through length eight. Strengths are 9/10,11/12,99/100 and z=g/conj(g) with g from 1+i,2+i,1+2i,3−2i. Each schedule satisfies the common bound since c≤2/√5. Independent all-pair sweeps verified both reductions.

### Phase scan

For h=3/4 and z=(30+ki)/(30−ki), 0≤k≤30, the maximizing grid indices for lengths 2..10 were 5,3,24,30,25,30,26,30,26 (largest index on ties). At length ten k=26 raises squared minimum distance by a factor between 1.137110 and 1.137111 relative to z=i. This grid includes phases outside the cone regime. The parity pattern at lengths 4..10 motivates studying the optimum over continuous phase.

## Continuous phase design solved for ten mirrors

For ten equal sheets with amplitude h=4/5 and known length, the optimal common round-trip phase maximizes the minimum distance over all 1,024 sign words. Up to conjugation and alternating-sign symmetry its unique optimum is

    0.127690372850092035918564930801 < |cos φ| < 0.127690372850092035918564930802.

There the squared minimum distance lies in [0.0000000000005876421337837104565784023161, 0.0000000000005876421337837104565784023162]. Relative to z=i the squared gain lies in [1.11141176556460807755,1.11141176556460807756]. Thus the phase minimizing the sign threshold need not maximize noise tolerance.

### Global certificate

Let x=cos φ in [0,1], using the symmetries above. For a nine-sign prefix w let P_w(x) be the product of squared magnitudes of the two upper-left transfer entries obtained by appending + or −. Use integer sheets [[5,4s],[4s,5]] and gap diag(1,z). For polynomials A,B of the current top row, each append updates them to (5A+4szB,4sA+5zB). To evaluate |A|² as a polynomial, multiply the lag-j autocorrelation by 2 cos(jφ) for j>0 and add the zero-lag term. The last-split squared distance is 40²·9^18/P_w from the column determinant. At any phase the minimum over all pairs is bounded above by this constant divided by max P_w. Equality holds in the sign regime x≤7/25 by the irregular-gap theorem.

The two active prefixes are A=`+--++--++` and B=`++---++--`. Their polynomials cross once on [127,128]/1000. There P_A strictly decreases and P_B strictly increases. At the crossing the other 254 polynomials are strictly smaller. On the complement it suffices to exhibit one polynomial above the crossing value per interval. The witnesses are A on [0,127]/1000, `++--+++--` on [128,346]/1000 and `+++++++++` on [346,1000]/1000. This certifies global optimality even outside the sign regime.

All sign assertions use positive coefficients after substituting x=(l+rt)/(d(1+t)) and clearing denominators for t≥0. This includes endpoints via constant and leading coefficients. The first check failed when it asked for A to dominate every inactive prefix on the entire coarse bracket. It suffices at the crossing, isolated to a width of 10^(−11). An initial exterior test also failed at a shared endpoint by using a strict comparison against that endpoint itself. The corrected bound uses the left edge of the narrow bracket. Finally 160 bisections and 160-trit interval evaluation give the displayed bounds.

## Packing-rate recovery with a rational taper

**A single complex reading at m+4 fractional bits per component recovers every sign word of every length from zero through N, where m=ceil(N/2).** One fixed sequence of sheet magnitudes works for every N. This design attains the disk-packing exponent for the full nonlinear transfer law. It changes the earlier design constraints by allowing the mirrors to become progressively weaker. Magnitudes, reference plane and gap phases are calibrated. The required dynamic range in sheet magnitudes grows as 2^m. These are mathematical design predictions, with explicitly bounded complex measurement error.

Use z=i. At positions 2k and 2k+1, starting from zero, choose

    t_k = 2^(−k)/10,     h_k = t_k/(1−16 t_k²).

Thus the first two pairs have strengths 5/42 and 5/96. In the single-scattering approximation the two signs of each pair encode binary digits on orthogonal axes. The cubic excess h_k−t_k reserves space for internal reflections. The encoder remains the actual lossless sheet model, with suffixes related by

    r_j = (x_j h + i r_{j+1})/(1+i x_j h r_{j+1}),    r_length=0.

**Uniform margin lemma.** Every nonempty suffix satisfies x_j Re r_j ≥ g=2^(−m)/5. To see this let h=h_k at its first sheet. Each later pair's strength is at most half that of the previous pair. For any suffix, |r| is at most the sum of its strengths by disk addition (the maximum for a fixed next modulus s is (h+s)/(1+hs)). Hence every |r|≤4h_0=10/21.

Compare r_{j+1} to the sum of its single reflections with successive powers of i. At a sheet of strength f the exact defect from the linear recurrence is −i x f r_next r_current. In a complete pair the two defects are bounded respectively by 12f³ and 6f³ using tail sums 4f,3f,2f. For the suffix starting just after j, even if a second sheet at strength h remains, total defect is at most

    6h³ + 18h³ Σ_{l≥1} 8^(−l) = (60/7)h³.

Only every other term of that linear sum contributes to the imaginary component, so |Im r_{j+1}|≤Σ_{l=k+1}^{m−1}h_l+(60/7)h³. The geometric t terms leave margin t_{m−1}=g, while e_k=h_k−t_k=16 t_k³/(1−16t_k²) decreases by at least a factor of eight per pair. Therefore

    h−|Im r_{j+1}| ≥ g+(6/7)e_k−(60/7)h³ ≥ g,

since 96(1−16 t_k²)²≥60. Finally Re[(h+v)/(1+hv)]≥(h+Re v)/(1+h Re v) for |v|<1 (subtract to obtain a nonnegative multiple of (Im v)²). Apply at v=i x_j r_{j+1}. Monotonicity in Re v gives the asserted margin.

**Separation and decoding.** A shared prefix is a disk automorphism F. For any u,v in the disk,

    |F(u)−F(v)|/|u−v| = √[(1−|F(u)|²)(1−|F(v)|²)/((1−|u|²)(1−|v|²))].

This follows by cancellation in the determinant-one formula. Distinct equal-length readings are separated by at least 2g(1−(10/21)²), and arbitrary lengths by at least g(1−(10/21)²). At a first disagreement compare opposite signed real parts or a nonempty suffix with zero.

Given total complex error ≤2^(−m)/16, invert each identified prefix on the noisy reading. The true and noisy full readings have modulus ≤10/21+1/32<3/5. By the identity the current suffix error is at most (25/16)·2^(−m)/16 < g/2. Stop at modulus below g/2, otherwise read the real sign and apply the inverse. Rounding components to nearest multiples of 2^(−m−4) has complex error at most √2·2^(−m−5). Other sources of error must fit in the stated total. There are at most N inverse steps.

**Optimal exponent.** Any 2^N complex readings in the unit disk with minimum separation d admit disjoint open radius d/2 disks inside radius 1+d/2, forcing d≤2/(2^(N/2)−1). Also a grid with b fractional bits in the containing square has at most (2^(b+1)+1)² points, so exact discrimination takes b≥log₂(2^(N/2)−1)−1. The construction attains the optimum scaling within a constant number of bits, even allowing unknown length.

Exhaustive even lengths 2–12 gave 2^n times minimum squared separation from 0.220287… down to 0.132739… . The exact forward experiment then rounded both components and decoded lengths N,N−1,N/2,0 for N=20,100,256,512. For example with N=20 the two integers (2086,−2029) divided by 16384 recover the 20 signs x_j=(−1)^popcount(j). Changing the second integer to −2032 recovers its 19-sheet prefix. The 512 case used 260 fractional bits per component. The calculation uses Gaussian integers for forward and inverse maps, exact Fraction rounding and 96-trit displays.

## Two binary terms suffice per strength

A second design uses a known length cap N, m=ceil(N/2), D=2^(m+3). Both **programmed magnitudes and measured components** use only m+3 fractional bits. At pair k use

    h_k = 2^(−k−3) + 2^(−3k−5) · 1{3k+5≤m+3}.

Keep z=i and allow any length through N. Round each measured component to nearest 1/D. Before peeling, test whether the original measurement is within √2/(2D) of the current prefix-only prediction. If so stop. Otherwise peel by real sign. Thus at N=512 259 fractional bits per measured component suffice.

### Guard and rounding proof

Write t=2^(−k−3). Where retained, the correction is 16t³. The excess over all later corrections is at least (96/7)t³. The remaining same-pair sheet has strength at most 5t/4, and the sum beyond it is at most 17t/8 since the next strength is at most 17t/32. Thus its defect contributes at most (5/4)(17/8)(27/8)t³. All later pairs contribute at most (18/7)(17/16)³t³ by the preceding tail calculation. The excess after paying both is at least (23871/14336)t³. If the correction is omitted then all subsequent corrections vanish and t³≤2^(−m)/256. The earlier defect bound costs at most (60/7)t³. In either case the signed real margin is at least

    g = (1/4−60/(7·256)) 2^(−m) = (97/448) 2^(−m).

All full readings have modulus <0.41. For a short exact check, bound the tail starting at k=4 by R=2(2^(−6)+1/(28·8⁴)) from summing the untruncated strengths. Its normalized Stokes coordinates are bounded by ((1+R²)/(1−R²),2R/(1−R²),2R/(1−R²)). Apply the positive envelope twice per pair for k=3,2,1,0 in that order with both terms retained. Missing terminal sheets can be included for this bound by starting their suffix at zero reflection (the identity gaps preserve zero). The resulting (t_envelope−1)/(t_envelope+1) is below 0.41² by exact integer comparison. For a missing sheet, the zero state is componentwise dominated by the envelope at that step.

Now (1−0.41²)g>√2/D. Thus prefix-only and any continuation have disjoint measurement neighborhoods. The noisy full reading has modulus <0.46, and inverse-prefix error is at most √2/[2D(1−0.46²)]<g. All nonterminal signs are therefore correct.

At each N=1..11 the decoder covered all 2^(N+1)−1 words including empty. Bit-count parity tests also passed at 64,128,256,512. At N=64 the integer pair (5823135865,−5549346057) on grid 2^(−35) recovers the entire word.

### Why a correction matters

With paired strengths 2^(−k)/10 alone, take x_0=+1, x_{2k}=(−1)^(k+1) for k≥1, x_{2k+1}=(−1)^k u_{k mod 8}, u=(−,+,+,+,+,+,+,+). At length 16 the true real reflection lies in [−0.000039206521,−0.000039206520]. The real-sign decoder would take the wrong first sign. This is a sign error. The calculation does not identify a second stack with the same reading. The 256-pattern search also recorded lengths 24,32,40.

## Trading precision for frequencies

**512 signs from 32 complex readings at 18 fractional bits per component.** Assume a nondispersive model with equal gaps and calibrated frequency-independent sheet magnitudes. Use all M round-trip phases z satisfying z^M=i. Let m=ceil(N/(2M)). For block k of 2M consecutive sheets, starting at zero, use

    t=2^(−k)/(32M),     h=t+256 M²t³.

Read each complex reflection on a component grid of spacing 1/D, D=32M·2^m, with nearest rounding. The decoder recovers every word of length ≤N. Equivalently b=m+ceil(log₂ M)+5 fractional bits suffice on a binary grid. For fixed M the leading bit cost N/(2M) is necessary by counting at most (2^(b+1)+1)^(2M) possible grid outputs.

### Why the echoes do not spoil the frequency average

Use polynomials with complex coefficients reduced modulo z^M−i. Evaluation at the M chosen phases identifies this ring with vectors of readings. Multiplication by z rotates the coefficients with a factor i at wraparound, so the coefficient one-norm is submultiplicative and the infinity norm of a product is at most either factor's one-norm times the other's infinity norm. The mean of the M evaluations gives the constant coefficient.

The suffix recursion r_j=(x_j h+z r_next)/(1+x_j h z r_next) is now a ring identity. For a suffix beginning in block k the sum S of remaining strengths is at most 5Mt≤5/32. Its coefficient one-norm is at most (9/8)S. Indeed for f followed by remaining sum s the inductive bound is (f+cs)/(1−cfs)≤c(f+s), c=9/8, since c²s(f+s)≤c−1. This also justifies inversion by geometric series in the ring.

Let U be the maximum coefficient infinity norm over this suffix and all later suffixes. For any such suffix its linear single-reflection sum has coefficient infinity norm ≤4h≤5t because each block places at most two terms at each coefficient. The exact defect at each step is −x_j f z r_next r_j. After summing rotated defects, the infinity error is ≤cS²U. Thus U≤5t/(1−cS²) and the error is at most

    [5·(9/8)·25/(1−(9/8)·25/1024)] M² t³ < (6/7)·256 M² t³.

In the real part of the constant coefficient only offsets divisible by 2M contribute to the linear term. The signed leading term minus all later possible contributions is at least 2^(−m)/(16M)+(6/7)·256 M²t³ by geometric summation. The full signed real mean is therefore at least 2/D. For empty suffix it is zero.

Each true reading has modulus ≤5/32. Rounding gives error ≤√2/(2D). The noisy readings stay inside radius 1/4, so the inverse-prefix disk identity gives suffix error ≤(16/15)√2/(2D)<1/D at each frequency. Stop when the absolute real mean is below 1/D, otherwise take its sign and peel at every frequency. This argument permits any M≥1. For odd N or incomplete blocks the unused terms only decrease the adverse tail bound.

### Explicit example and arithmetic

For M=2, N=32 choose the phases exp(iπ/4) and exp(5iπ/4). The readings (−141−341i)/16384 and (823−340i)/16384 yield the bit-count parity signs x_j=(−1)^popcount(j), j=0..31. The first sign is positive because their mean has real numerator 341, above 1. The 31-sheet truncation gives (−140−343i,821−339i)/16384.

For powers of two the calculation obtains phases by nested half-angle roots in 96-trit real and complex interval arithmetic. To avoid repeatedly rotating intervals, propagate y_j=z^j r_j in the input frame. With u=x_j h z^j the forward map is (y_next+u)/(1+conj(u)y_next), and the inverse replaces u by −u. Each grid rounding is checked at both enclosure endpoints and every sign or stop is forced by an interval inequality. All 15 tests passed at M=2,4,8,16,32 with N=16M and actual lengths N,N−1,N/2. The model uses calibrated readings. Finite bandwidth, dispersion and fabrication variation would require their own error budgets.

## More than two states, including transparent sites

Allow a known grid of N positions and q≥2 signed amplitudes per site. Let L=ceil(√(q−1)), m=ceil(N/(2M)). In block k set

    t=q^(−k)/(32ML),    h=t+256(q−1)M²t³,
    sheet reflection = d h/(q−1),    d∈{1−q,3−q,…,q−1},
    D=64ML(q−1)q^(m−1).

Use the same M phases. Round to component spacing ≤1/D. At each step choose the nearest candidate amplitude to the real frequency mean and peel it. For odd q this recovers empty sites (d=0) inside the stack. A trailing empty site cannot be distinguished from an absent terminal slot, so the target is the padded array.

Here h≤5t/4. All coefficient norm and defect estimates above still apply because successive blocks decay at least by halves. The linear contribution of all later blocks to the real mean is at most Σ_{l>k} h_l. Its distance from the nearest decision boundary is at least

    h/(q−1) − Σ_{l>k} h_l ≥ 2/D + [1−(q−1)/(q³−1)]·256 M² t³.

The bracket is ≥6/7. Hence after multiple reflections the margin is still ≥2/D. The same inverse error argument gives correct decoding. Grid counting requires at least N log₂(q)/(2M)−O(1) fractional bits for fixed M,q, so the leading precision rate is attained.

Seed 116, 100 trits, q=3,4,5,9,16, M=2,8,32, N=16M. All 15 cases had forced rounding and unambiguous decisions. At N=512 the respective bit counts per component were 25,28,31,38,45.

## Joint fabrication and measurement tolerance

For the preceding multifrequency designs include independent deterministic errors. At each frequency let ε_j bound the absolute error in the signed sheet amplitude at zero-based position j, and η_j the absolute accumulated round-trip phase error there in radians. Let W=Σ(ε_j+h_j η_j) using the block maximum h_j. Let ν bound additive complex measurement noise before nearest rounding. A sufficient condition is

    (4/3) W + ν ≤ 1/(5D).

Indeed in the input frame each parameter u_j changes by at most ε_j+h_j η_j using unit-circle chord length. The sum of magnitudes in any hybrid of actual and ideal parameters is at most 5/32+W<1/5. All partial reflections then lie within radius 1/5. For F_u(y)=(u+y)/(1+conj(u)y), subtracting the two fractions gives

    |F_u(y)−F_v(y)| ≤ (1+3/25)/(1−1/25)² · |u−v|.

Any earlier prefix magnifies this by at most 25/24 from the disk identity. The product is below 4/3. Telescope one sheet at a time. Including rounding and inverse-prefix propagation gives suffix error at most (16/15)(1/5+√2/2)/D<1/D, sufficient even for termination. This models lossless amplitude and phase errors. Absorption and unmodeled modes are outside the calculation.

At N=512, M=32 binary, D=262144, the joint choice ε_j=2^(−31), per-gap round-trip phase error ≤2^(−26) radians (η_j=j·2^(−26)), ν=0 uses 38073051475/51539607552 of the pre-rounding error budget. The bounds are sufficient, with no statistical independence assumption.

## Recovering the stack with power detectors

Raw intensity loses global sign. With two calibrated reference settings, **64 scalar power readings rounded to 21 fractional bits recover every binary stack up to length 512** using the preceding 32-frequency taper. The ternary 512-slot design uses 28 bits per power. This assumes ideal lossless reference settings and the preceding weak-stack model. It is a measurement design with simulated readings.

At each frequency measure I_a=|(r+a)/(1+conj(a)r)|² for a=1/2 and i/2. A known half-amplitude reflector plus a switchable phase before the unknown stack realizes these power laws (a global output phase has no effect). Known reference layers also appear in [Retrieval of phase information in neutron reflectometry](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.52.10831). Here the small-reflection bound selects a quadratic branch directly.

Define V=2(Re r, Im r)/(1−|r|²), T=√(1+|V|²), and w_j=(3/4)(1+I_j)/(1−I_j). Direct substitution gives w=V+kT(1,1), k=5/4. Set b=k(w_1+w_2), c=1+|w|², A=2k²−1. Recover

    T=(b−√(b²−Ac))/A,   V=w−kT(1,1),   r=(V_1+iV_2)/(1+T).

### Exact branch limit

On the disk |r|≤ρ the two powers are jointly injective exactly for ρ≤(5−√17)/(2√2). In V coordinates the component perpendicular to (1,1) is unchanged. At fixed perpendicular component v, the parallel component maps by u↦u+√2 k √(1+u²+v²). Its derivative is nonnegative until the disk includes a point with −u/T>1/(√2 k). The most negative normalized projection is −2ρ/(1+ρ²). At equality the derivative vanishes only at a boundary point and injectivity persists. Beyond equality the diameter v=0 straddles a strict minimum, producing equal powers on opposite sides. The increasing branch has A T−b=−T−k(V_1+V_2)<0 in the interior and hence uses the smaller root.

### Three extra fractional bits suffice

Use B=ceil(log₂ D)+3 fractional bits for each power. Component error is at most 1/(16D), D≥64. For |r|≤5/32, true and rounded powers are below 0.4 by disk addition. Thus each transform I↦(3/4)(1+I)/(1−I) has derivative below 9/2. The Euclidean w error is <0.4/D. Since |V|<0.321, the radius 1.1/D ball around V lies inside |V|<0.35. There the fixed-point map V↦w_measured−k√(1+|V|²)(1,1) has Lipschitz constant below 0.62 and maps the ball into itself by 0.4+0.62·1.1<1.1. Its fixed point uses the same smaller root. The radial map V↦V/(1+√(1+|V|²)) has operator derivative norm ≤1/2, giving complex error ≤0.55/D. This fits the peeling budget.

Seed 519, 112 trits, M=2,8,32 with N=16M. Full binary, one-short binary and full ternary arrays all decoded. Every detector rounding, inverse square root and decision used outward intervals. This test includes rounding at the detector and no additional fabrication error.

## Missing and corrupted frequencies

**Any 31 of 32 frequencies can recover 496 signs at 20 fractional bits per component.** The construction reserves transparent sites or equivalently increases selected gap lengths. More generally choose 1≤K≤M. Place symbol j (zero-based) at physical position

    p_j=M floor(j/K)+(j mod K).

Each group of M sites has K active places and M−K transparent places. Work in the input frame so the linear suffix occupies only coefficient indices 0..K−1 modulo z^M−i, regardless of the amount already peeled. Nonlinear echoes can occupy all indices.

Let F be the unnormalized M by M matrix F_{lj}=z_l^j over the chosen M roots of i. For each K-row subset J, let P_J be the inverse of its first K columns restricted to J. This inverse exists by Vandermonde. Choose an integer B≥1 bounding both maximum absolute row sums of P_J and P_J F[J,:] for every J. This is finite and depends only on M,K. The first norm controls measurement error, the second controls nonlinear coefficient leakage. For a simple universal bound when M≥2 take B=ceil(MK (M/2)^(K−1)) because each Lagrange basis numerator has coefficient sum ≤2^(K−1), with denominator magnitude ≥(4/M)^(K−1) by the minimum root separation. For full observations B=1.

Use m=ceil(N/(2K)), L=ceil(√B), and in logical block k of 2K symbols set

    t=2^(−k)/(32ML),   h=t+256 B M² t³,   D=32MLB·2^m.

Round components to nearest 1/D or finer. Apply P_J to surviving input-frame suffix readings, choose coefficient j mod K, rotate back by i^(−floor(j/K)), and inspect the real part. Stop below B/D in absolute value, otherwise use the sign and peel.

The multifrequency defect estimate carries over because rotations by powers of z are isometries of the coefficient norms, every block has at most two first-order contributions per residue, and 2K≤2M. Thus the earlier defect bound multiplied by B fits inside (6/7)·256B M²t³. The projected linear term has signed real margin at least 2B/D plus this guard. The surviving suffix measurement errors contribute less than B/D after projection, so any K readings suffice.

With e arbitrary missing readings and at most f arbitrary incorrect complex readings among the rest, choose K=M−e−2f≥1. Decode each K-subset (discard invalid branches), then retain a candidate whose forward predictions agree with all but f available readings within the component error limits. The true word occurs because at least K readings are clean. Any two accepted words agree with the observations on at least K common tones and hence coincide by the preceding decoder. Conversely arbitrary correction needs distinct words to differ on at least e+2f+1 tones, since otherwise erasing e disagreements and splitting the remainder can create an ambiguous received array. Therefore every K-coordinate projection must distinguish all words, forcing at least N/(2K)−O(1) fractional bits. For fixed M,e,f this leading coefficient is attained. Subset enumeration can be expensive for large error budgets.

### One missing tone has a simple decoder

Take K=M−1, B=2. If tone l is absent, the recovered coefficient j is the complete inverse Fourier coefficient j minus z_l^(M−1−j) times coefficient M−1. The absent sample has zero combined weight. Thus both required row sums are at most 2. The same formulas apply to the actual nonlinear readings with the leakage bound above.

At 100 trits all single erasures were tested for M=4,8,16,32 with N=16(M−1) and length N or N−1. The calculation shares the correctly decoded prefix across all erasure cases after checking every branch forces the same decision. Although it computes two full sums for efficiency, cancellation makes the erased input algebraically irrelevant. At M=32 this yielded 496 or 495 signs from any 31 tones on a 20-fractional-bit grid. The general arbitrary-corruption statement follows by the intersection argument.

### The precision price of a fixed number of lost or corrupted optical readings

Take r=e+2f≥1 fixed and K=M−r. The sharp row-sum formula in *Extremal Fourier Sampling and the Placement of Additional Measurements* gives the following joint bound for the two projection norms. With j=floor((K−1)/2), use

    B⋆ = 1 + Σ_{b=0}^{r−1} ∏_{0≤a<r, a≠b} sin((K+a−j)π/M)/sin(|a−b|π/M).

Put B=ceil(B⋆) and L=ceil(√B). The decoder above uses D=32MLB·2^ceil(N/(2K)). As M grows, B⋆−1∼(2M/π)^(r−1)/(r−1)! by replacing each denominator sine with its argument and summing the reciprocal factorials. Thus ceil(log₂ D)=ceil(N/(2K))+(3r−1)log₂(M)/2+O_r(1), with B⋆=2 at r=1. This is the explicit overhead of the construction. The counting argument fixes the leading message term. The smallest possible overhead for growing arrays remains open.

## Choosing a readout

Transmission coincidences persist under changes of frequency because the polynomials themselves agree. The signed-path identity explains a second family of coincidences for a different measurement. The coherent setting uses the right-boundary amplitude pair (1,1) and recovers both transfer entries arithmetically. One-sided recovery instead uses the reflected ratio. For strong sheets its limiting error is half the minimum reflection separation. For calibrated weak layers, the cubic guard and the number of available tones determine the precision requirement. These distinctions specify which conclusions remain valid when only powers, one incident wave or a subset of frequencies is accessible.

---

# Extremal Fourier Sampling and the Placement of Additional Measurements

Sean Brady  
December 26, 2026

## Abstract

For K consecutive modes on an M-point grid, a cyclic interval of K samples maximizes every leading singular-value product of the inverse. We derive the smallest singular values through the first relative correction, separate fixed excess samples from proportional rectangular oversampling, and compute the exponential rate for the worst arbitrary rectangular selection. An explicit half-size kernel gives a certified enclosure of a singular value of order 10^−506487. A fixed number p of additional grid samples gains a factor asymptotic to (4M/π)^p/p! when placed at scaled Hermite roots. We quantify the loss from rounding these locations. A separate conditional calculation identifies the monic normalization needed for a finer rectangular prefactor.

## Sampling convention and main questions

We use the unnormalized discrete Fourier matrix. Rows are locations and columns are frequencies. Translation of a consecutive column set and rotation of the entire node set preserve singular values. The first problem concerns the largest amplification of data errors under exact inversion. The second asks how much of this loss can be recovered by placing a few further samples outside the original block. All small singular values are numbered in increasing order. The singular values of the inverse are numbered in decreasing order.

**Three size limits.** Write K for the number of modes, L for the number of observed rows, and σ_d for the dth smallest singular value. For L=K the ratio σ_(d+1)/σ_d grows as M. At fixed excess L−K=p, the smallest value gains a factor of order M^(p/2) if the new rows extend the original interval. The optimal placement theorem increases that gain to order M^p by placing the p measurements separately. For L/M and K/M tending to distinct interior fractions the exponential rate itself changes. These limits keep d fixed. A growing sublinear excess is a separate question.

## A Fourier extremum from quantum cohomology

Among square submatrices of the M-point Fourier matrix with K consecutive columns and any K rows, **cyclically consecutive rows maximize every product of the largest singular values of the inverse**. For the largest inverse singular value the maximum is strict outside cyclic intervals when 1<K<M−1. The result below uses the Schur inequality in [Rietsch, Quantum Cohomology of Grassmannians and Total Positivity, Proposition 11.1 and Remark 11.2](https://arxiv.org/pdf/math/0112022#page=23). For prior bounds on contiguous submatrices see [Barnett](https://arxiv.org/abs/2004.09643).

In this section a dagger on a matrix denotes conjugate transpose. Use F_{lj}=z_l^j, z_l^M=i, j=0..M−1. Rotating the common node phase and translating the column block only multiply rows or columns by unit scalars. For K selected rows J write F[J,:]=[V W], P=V^(−1), A=PW, r=M−K. Let 0 denote the consecutive-row comparison case. Then

    P F[J,:]=[I A],       M PP† = I + AA†.

### Minor dominance including its signs

Any order-d minor of A, with rows U⊂{0,…,K−1} and columns indexed by L⊂{K,…,M−1}, is the ratio det(V with columns U replaced in order by columns L)/det V. This follows by multiplying by P. Sort the exponents. The sorting sign is

    (−1)^(Σ_{u∈U}(K−1−u) − d(d−1)/2).

After sorting, dividing the alternant by its Vandermonde gives the Schur polynomial for the partition formed by reversing (e_j−j)_{j=0}^{K−1}, where e_j are the sorted exponents. This fits the K by r rectangle. Rietsch's proposition bounds its modulus on any K distinct Mth roots of unity by its value on the K consecutive roots centered around 1. The common phase to center the nodes only gives separable unit phases. Thus every minor is bounded in magnitude by its consecutive counterpart. In that centered case the sorted alternants reduce to products of positive sines divided by the reference product, so each compound matrix (matrix of all d-minors) has signs depending only on its row. This last point allows passage from individual bounds to simultaneous operator norms.

For every d≤min(K,r), the operator norm of the dth compound is therefore maximized by consecutive nodes, since taking entrywise absolute values bounds the spectral norm and row sign changes preserve it. By singular value decomposition this is the product of the largest d singular values of A. The same comparison for individual entries gives dominance for induced ℓp to ℓq norms of A, 1≤p,q≤∞. For nonconsecutive nodes the one-box partition gives strict inequality in at least one entry because the sum of K unit roots is maximal in modulus for consecutive choices by projecting onto its direction and taking the K largest cosines. All comparison entries are positive in modulus, hence the top singular value strictly drops (strict monotonicity against a positive matrix follows from its positive maximizing singular vectors).

To pass to P, write the ordered logs of singular values of A as x_i, padding by −∞ to K. Prefix sums are bounded by those for the consecutive case. This order persists after applying f(x)=log(1+exp(2x))/2. To see why, write each prefix sum Σ(x_i−t)_+ of length d as the maximum of the first j sums minus jt over 0≤j≤d. Integrate against f''(t)dt and use f(−∞)=f'(−∞)=0. By M PP†=I+AA†, subtracting log(M)/2 yields the asserted inverse result. All square V are invertible by the ordinary Vandermonde formula. The conclusion concerns inverse singular products, with no assumption about which choice maximizes the largest singular value of V itself.

### Sharp row-sum constant for missing tones

The smallest real uniform bound for both row sums used in the erasure decoder is

    B⋆ = 1 + Σ_{b=0}^{r−1} ∏_{0≤a<r, a≠b}
            sin((K+a−j)π/M) / sin(|a−b|π/M),
    j=floor((K−1)/2).

Use its ceiling for the integer design. Indeed P=[I A]F[J,:]†/M gives ||P||∞≤||[I A]||∞. The consecutive centered entry |A_{jb}| is the Vandermonde ratio replacing exponent j by K+b. Taking the complementary exponent sets gives the displayed product because the product of chord distances from any one Mth root to all others equals M by differentiating z^M−1, so the ratios for complementary sets agree.

For clarity, put θ=π/M, x=((K−1)/2−j)θ, y_a=(a−(r−1)/2)θ. The numerator factors are cos(x+y_a). Pair b with r−1−b. Their denominators agree, and the two numerators sum to 2 cos x cos y_b times the common product excluding both. Every remaining symmetric pair contributes cos²x−sin²y_a, with any singleton contributing cos x. These are positive and nonincreasing with |x| in range. A central unpaired b also gives a symmetric product. This establishes the center-row maximum. With r fixed and M growing,

    B⋆−1 ~ (2M/π)^(r−1)/(r−1)!,

by replacing denominators by (π/M)^(r−1) b!(r−1−b)! and summing. For r=1 the bound is 2. For r=2 it is 1+cot(π/(2M)) for even M, 1+csc(π/(2M)) for odd M. The first calculation omitted the even-M shift of half a site and failed at M=8. The centered formula repairs it.

At 144 trits the M=32 worst row sums for one through four erasures begin 2, 21.355467624987188, 208.173737839634915, 1394.273032024830396. The calculation also checks overlap with the independent two-erasure expression for M=8,9,16,32,128,1024.

## The small singular values of a contiguous Fourier block

For an unnormalized M-point DFT take a square K by K block of consecutive rows and columns. Write α=K/M, restricted to a compact subinterval of (0,1). Let σ_d be its dth **smallest** singular value for fixed d≥1. Define

    I(x)=∫₀ˣ log(2 sin(πt)) dt,     E=−2[I(α/2)+I((1−α)/2)].

Then as M grows,

    σ_d = 2√2 M exp(−ME) (4M/π)^(d−1)/(d−1)!
          · [1 − π(6d²−6d+7)/(24 M sin(πα)) + O_d(M^(−2))].

The implicit constant also depends on the chosen compact interval. In particular the exponential rate varies with the block fraction, but the **leading prefactors and successive ratios** after removing that exponential are independent of it. The preceding extremum makes d=1 the worst possible over arbitrary K rows. For d>1 the extremum established there is for products. At half size E=2G/π with G the alternating sum of reciprocal odd squares, by integrating the log-sine Fourier series.

### Derivation by exact compound matrices

Use the centered consecutive case above with r=M−K. Put P_n=∏_{l=1}^n 2 sin(πl/M), P_0=1, U_j=1/(P_j P_{K−1−j}), V_b=1/(P_b P_{r−1−b}). Dephase rows and columns of A. The positive matrix has entries

    |A_{jb}| = (M/2) U_j V_b / sin((K+b−j)π/M).

This equals the preceding complementary product since P_{M−1}=M and P_n P_{M−1−n}=M. For increasing d-tuples of indices j,b the absolute d-minor is exactly

    (M/2)^d ∏ U_j ∏ V_b
       · ∏_{l<k} sin((j_k−j_l)π/M) sin((b_k−b_l)π/M)
       / ∏_{l,k} sin((K+b_k−j_l)π/M).

This follows by replacing all selected exponents in the Vandermonde simultaneously, so pairwise distances between two replaced columns are counted once each after cancelling the cross factors. By row rephasing these absolute minors have the compound's spectral norm.

Center the indices at (K−1)/2 and (r−1)/2 and divide deviations by √M, calling the resulting vectors u,v. Let c=cot(πα/2), s=d(d−1)/2, and Δ(u)=∏_{l<k}(u_k−u_l). For fixed d the leading kernel of the absolute compound is rank one:

    [exp(ME)/(2M)]^d (π²/M)^s
    · Δ(u) exp(−πc Σu²) · Δ(v) exp(−π Σv²/c).

The next multiplier is 1+Q(u,v)/M, with

    Q = πd(c+1/c)/12
        −(π³/6)[ c(1+c²) Σu⁴ + (1/c)(1+1/c²) Σv⁴ ]
        −(π²/6) Σ_{l<k}[(u_k−u_l)²+(v_k−v_l)²]
        +(π²/2) Σ_{l,k}(v_k−u_l)².

Here are details controlling this expansion and its norm. For x=(n+1/2)/M away from 0,1,

    log P_n = M I(x) + (log M)/2 − π cot(πx)/(24 M) + O(M^(−3)).

Split off log(2πt), use Stirling for n!, and apply Euler–Maclaurin to the smooth remainder log(sin(πt)/(πt)). Equivalently at n/M the boundary corrections are half log(2M sin(πn/M)) and π cot(πn/M)/(12M), giving the displayed midpoint form by Taylor expansion. Adding the two midpoint expansions at α/2±u/√M gives the Gaussian, quartic and constant terms of U, using I''=π cot and I''''=2π³ cot·csc² at argument πx for the trigonometric functions. Use 1/c for V. The difference sines give the negative pair term and the cross denominators are cos(π(v−u)/√M), giving the positive term.

On |u_i|,|v_i|≤M^(1/16) Taylor remainders after exponentiation are bounded by M^(−2) times a fixed polynomial in absolute coordinates times the leading Gaussian kernel (with its scalar factor). Outside this box the contribution is smaller than every inverse power after normalization. To verify this bound, note that successive weight ratios U_{j+1}/U_j=sin((K−1−j)π/M)/sin((j+1)π/M) decrease through one at the center. The log ratio as a function of j has derivative −π sin(πα)/(M sin((K−1−j)π/M) sin((j+1)π/M)), bounded above by a negative constant divided by M. Thus relative tails are Gaussian. The cross denominators cost at most a fixed power of M for fixed d. The same holds for the r weights. These estimates give the expansion in Frobenius norm relative to the rank-one leading norm with remainder O(M^(−2)).

### Normalization and first correction

Each squared vector norm is M^(d/2) times the ordered Gaussian integral to superalgebraic relative accuracy. For the needed polynomial expectations the integrands are separately symmetric and vanish at coincidences, so ordered sums equal full sums divided by d! per vector. Repeated Euler–Maclaurin for polynomial times Gaussian on the full shifted grid gives this precision. The ordered integral for u equals

    ∫_{u₁<…<u_d} Δ(u)² exp(−2πc Σu²) du
      = (2c)^(−d/2) (4πc)^(−s) ∏_{l=0}^{d−1} l!.

Indeed change monomials in the determinant to monic Gaussian orthogonal polynomials. Expanding both determinants gives the product of squared norms. Rodrigues differentiation and l integrations by parts give the lth norm (2c)^(−1/2) l!/(4πc)^l. Combine with the 1/c result to obtain the leading product of the top d singular values of A:

    [exp(ME)/(2√(2M))]^d (π/(4M))^s ∏_{l=0}^{d−1} l!.

The first relative correction to this norm is the expectation of Q divided by M under the two independent squared-vector densities. This follows by projecting onto the unit leading left and right vectors because after normalization the leading singular value is simple with gap one. Squaring the perturbed matrix, the orthogonal component of its leading eigenvector is O(1/M), so off-axis terms contribute only O(M^(−2)) to the first eigenvalue.

For the u density put w=1/(4πc). The required expectations are EΣu²=d²w, E(Σu)²=dw and EΣu⁴=(2d³+d)w². The first follows by scaling and the second by translating all coordinates in the Gaussian integral. For the third integrate the divergence with components u_i³ times the density. After pairing the logarithmic Vandermonde derivatives, EΣu⁴/w=2d EΣu²+E(Σu)². Substitute also the v versions into Q to get π(2d³+5d)/(24 sin(πα)). Taking ratios of successive compound norms subtracts consecutive corrections. Finally M PP†=I+AA† gives σ_d=√M/√(1+s_d(A)²) with s_d(A) ordered decreasing. The added one is exponentially negligible since E>0 (I is negative on (0,1/2) by monotonicity of its integrand and I(1/2)=0). This yields the formula above.

### Independent finite spectral enclosures

The finite verification uses a scaled version of the exact positive matrix, bounding products without asymptotic input. For G=AA† after removing a common scale, the elementary symmetric sums X_d=e_d(G), Y_d=e_d(G²) follow from the first six power traces by Newton identities. If L_d is the product of the d largest eigenvalues of G, then Y_d/X_d≤L_d≤√Y_d by applying the maximum bound to the list of all d-products. Divide successive intervals and restore the scale for each singular value. All positive dot products accumulate integer endpoints before rounding once at 176 trits.

In the integrated Euler sine product used for the rate, each term −2I(a/2) is a times [1−log(πa)+Σ_{j≥1} ζ(2j)(a/2)^(2j)/(j(2j+1))]. The calculation uses exact Bernoulli numbers and ball π for the first 36 coefficients. The joint remainder is ≤3/4^37 by ζ(2j)≤2 and summing the geometric tail. The tiny reciprocal squared values encountered the grid floor at M=192. Moving the exponential into an inverse ratio restored resolution without raising precision.

At M=192,K=96 the certified ratios to the **leading** prediction for d=1,2,3 are [0.995213685,0.995222152], [0.986989218,0.987031769], [0.970671288,0.970781755]. The comparison also covers α=1/3,1/4 and M=24,48,96,192. The O(M^(−2)) statement is asymptotic and supplies no explicit finite remainder constant.

## Rectangular blocks with fixed excess

For a contiguous K by (K+p) submatrix, or its transpose, keep p≥0 fixed, α=K/M bounded away from zero and one, c=cot(πα/2). For fixed d≥1 its dth smallest singular value equals

    2√2 M exp(−ME) (4M/π)^(d−1) / (d−1)!
      · (4M/(πc))^(p/2) √((d−1)!/(p+d−1)!)
      · [1 − π(7+6d(d−1)+6pd−3p²−3p)/(24 M sin(πα)) + O(M^(−2))].

Thus each extra column contributes order √M at fixed p,d. For two distinct limiting fractions the next section gives an independent rate calculation.

### Reduction to anchored minors

Split A=[D B] at its first p columns. The rectangular Gram matrix is V(I+DD†)V†, while M I=V(I+DD†+BB†)V†. Hence M/σ_d² equals one plus the dth largest eigenvalue of G=B†(I+DD†)^(−1)B (ignore extra zeros). The elementary symmetric function e_d of G is the coefficient of z^d in

    det(I+DD†+zBB†)/det(I+DD†).

By Cauchy–Binet the numerator coefficient sums squared minors of A containing d columns from B and any subset of the p anchored columns D. The dominant contribution contains all p anchors. To justify this, an anchor at fixed index b contributes exp(MJ+O(log M)) in its column weight paired with a centered row, where J=−2I(α/2)−I(1−α)=I(α)−2I(α/2)>0. Indeed J=2∫₀^(α/2) log(2 cos(πx))dx is positive inside the interval since the integrand decreases through zero and the integral vanishes at 1/2. Each free column similarly contributes exp(ME+O(log M)). Remaining sine factors and counts cost only powers of M, and choosing centered distinct bulk indices realizes these exponents. The same reasoning applies to the denominator at d=0.

For the dominant sum there are n=p+d centered rows u and d centered free columns v in the earlier scaling. Anchor factors common to numerator and denominator cancel. In addition to the square calculation, the row Vandermonde supplies (π/√M)^(pd) after division by the p-row expression. Each anchor to free-column sine tends to cos(πα/2), each anchor to extra-row denominator tends to sin(πα/2), together supplying c^(pd). If Z_j(c) is the ordered Gaussian integral above, the extra square-root norm factor is

    √(Z_{p+d}(c)/(Z_p(c) Z_d(c)))=(4πc)^(−pd/2) ∏_{j=0}^{d−1} √((p+j)!/j!).

Consequently √e_d(G) has the square leading product multiplied by (πc/(4M))^(pd/2) times this factorial product (without the integral's power of 4πc).

### Correction for the rectangular case

In the logarithm of the unsquared minor the anchors add L/√M+R/M to the earlier Q/M terms, now with n rows and d free columns. With sums over the indicated vectors,

    L=πp(c Σu + c^(−1) Σv),
    R=−π p²(nc+d/c)/2
      +π²p[(1+c²)Σu²−(1+c^(−2))Σv²]/2.

These follow by expanding the cross sines at πα/2 and π(1−α)/2 with anchor offsets (b+1/2)/M, b=0,...,p−1. In Q replace the first d(c+1/c) by nc+d/c and use the new dimensions in all sums. For the square root of the squared-minor sum the relative coefficient is E[Q+R+L²]. Odd orders vanish by simultaneous center reflection in the Gaussian sums. Taylor expansion through cubic order in 1/√M with the prior polynomial Gaussian tail bound leaves O(M^(−2)). Divided by π the coefficient before subtracting the d=0 denominator is

    (nc+d/c)(1/12−p²/4)
    −(c+1/c)(2n³+n+2d³+d)/96
    −[(n³−n)/c+(d³−d)c]/24
    +(dn²/c+nd²c)/8
    +p(c+1/c)(n²−d²)/8.

Finally e_{d−1}e_{d+1}/e_d²=O(M^(−2)) from the leading formulas. The largest d-fold eigenvalue product therefore equals e_d times 1+O(M^(−2)). Indeed, in e_d² every pair of different d-subsets can be sent to a (d−1,d+1) pair by moving the smallest index in the first subset absent in the second. Products are preserved and multiplicity is at most d+1. The sum of squared products divided by e_d lower bounds the largest one. Thus adjacent differences of the displayed coefficient determine the singular-value correction through order 1/M. Subtracting consecutive d values gives the stated result.

### Finite checks

The calculation uses verified interval elimination on the small anchor Gram system via the identity (I+DD†)^(−1)=I−D(I+D†D)^(−1)D†. It applies the earlier trace bounds to G² for sharper enclosures. At 256 trits, for M=144,K=72,p=1 the first two ratios to leading order lie in [0.9935455416,0.9935455427] and [0.9771075142,0.9771075239]. For p=2 they are [0.9988798572,0.9988798594] and [0.9768422012,0.9768422193]. There are 48 enclosures across 24 rectangles.

## Unequal aspect fractions and arbitrary sampling sets

Let K≤L<M, α=K/M, β=L/M, and fix 0<α<β<1 in a compact subset of that region. Take K consecutive Fourier columns and L distinct rows of the unnormalized M-point DFT. For fixed d, let σ_d again count from the smallest. The **minimum over row choices** and the value for **consecutive rows** both satisfy

    log σ_d = −M J(α,β) + O_d(log M),
    J(α,β) = ∫₀^α atanh(cos(πβ/2)/cos(πu/2)) du
           = E((β+α)/2) − E((β−α)/2).

E here is the preceding square rate as a function of fraction. This treats arbitrary macroscopic rectangles at exponential scale. The method uses no singular-value approximation for the lower bound. Related discrete orthogonal polynomials and constrained arc measures occur in [Geronimo and Liechty, The Fourier extension method and discrete orthogonal polynomials on an arc of the circle](https://arxiv.org/abs/1901.03453).

### Continuous model for the interpolation nodes

Use angles in [−π,π]. The consecutive rows can be centered at the L midpoints of a mesh of spacing 2π/M on [−πβ,πβ]. For 0≤u≤α put s(u)²=1−cos²(πβ/2)/cos²(πu/2). On the arc |sin(θ/2)|≤s use the probability measure λ_s with density

    cos(θ/2)/(2π√(s²−sin²(θ/2))).

Under x=sin(θ/2) it becomes the arcsine measure on [−s,s]. Form μ=∫₀^α λ_{s(u)}du of total mass α. Its angular density is at most 1/(2π) and equals that cap where s(α)≤|x|≤s(0). Indeed substituting v=sin(πu/2) gives the density relative to the cap as (2/π) times arcsin of

    min(1, sin(πα/2)/√(1−cos²(πβ/2)/(1−x²)))

inside the outer arc. Outside it the density vanishes.

For potential U(θ)=∫log|exp(iθ)−exp(iφ)| dμ(φ), each λ_s contributes log s plus arcosh(|x|/s) if |x|>s, and log s otherwise. Pairing angles ±φ gives the chord product 4|x²−sin²(φ/2)|. By symmetry this reduces the integral to log 2 plus the arcsine log potential of x. Substituting y=s cos t, factoring x−s cos t via the two reciprocal roots of z²−2xz/s+1 and integrating log modulus on the unit circle gives the formula. Thus U has minimum U₀ throughout |x|≤s(α), and maximum Uπ at the antipode. Their difference is the stated integral since arcosh(1/s)=atanh(√(1−s²)). Factoring cos(πu/2)±cos(πβ/2) and using E'(x)=log cot(πx/2) gives the second expression.

### Rounding with controlled products

Select grid midpoints according to increments of the floor of M times cumulative μ at cell edges. Each increment is 0 or 1, there are K ones, and every cell entirely in the saturated region is selected. The discrepancy of counts from Mμ on any interval is O(1), including after deleting a bounded number of points. For any evaluation point, truncate log chord from below at −log M. Total variation over the circle is O(log M), so summation by parts bounds the discrepancy of the sums by O(log M). The integral lost to truncation times M is O(1) by the density cap. Thus a product of distances to these nodes has log at most M U(θ)+O(log M), and equality to that accuracy when the evaluation point is at least 1/M in chord distance from all retained nodes. This includes evaluation at a selected point after removing that point.

### Arbitrary-row lower bound

For any evaluation angle not itself a row, cut the circle there and order the L observations. Use exactly the selected ranks from the midpoint construction as a square interpolation subset. For a Lagrange basis polynomial with fixed selected anchor j, its absolute value at the cut is the product over other selected angles t of

    sin(t/2)/|sin((t−t_j)/2)|,    0<t<2π

in cut coordinates. Moving t toward the fixed anchor on its own side increases this ratio since the derivative numerator has constant signed magnitude sin(t_j/2)/2 after clearing the squared denominator. Compress all ranks to their minimum spacings around j. The resulting angles stay inside the cut interval. The denominator product is now that for the centered selected mesh with anchor removed, at least exp(MU₀−O(log M)). The numerator product of chords is a rotated copy of the selected mesh evaluated at the cut, at most exp(MUπ+O(log M)) by the uniform truncation bound. Interpolation bounds the full-circle supremum of a degree <K polynomial by exp(MJ+O(log M)) times the observation norm. Observed cut angles themselves obey the same bound directly. Parseval gives the lower bound for σ_1 and hence every σ_d.

### Consecutive-row upper bound

Use the rounded nodes for mass (K−d)/M and let P be their monic vanishing polynomial. Its product with any polynomial Q of degree <d gives a d-dimensional test subspace. At each unselected observation some part of its cell lies in the minimum plateau, so U there is ≤U₀+O(log M/M). This follows from the bounded density by splitting the logarithm integral at distance 2π/M and integrating the inverse-distance derivative farther away. Thus ||PQ|| on observations is ≤exp(MU₀+O_d(log M)) times the coefficient norm of Q. At d well-separated-on-the-mesh points within O_d(1/M) of the antipode, |P|≥exp(MUπ−O_d(log M)) since the support has a fixed gap there. At least one has |Q|≥M^(−O_d(1)) times its coefficient norm by the fixed-size Vandermonde determinant. Polynomial evaluation is bounded by √K times coefficient norm, giving the required test-subspace bound by min–max. Changing mass by d/M changes MJ by O_d(1) in the indicated interior regime. This completes the rate argument.

### Numerical stability and residual certification

For the centered L-row Gram matrix G the diagonal is L and lag j is sin(πLj/M)/sin(πj/M). A monic orthogonal recurrence proposes a triangular transformation T using exact grid midpoints. The certificate then uses the actual Gram entries. Together, interval entry errors and integer products bound the maximum absolute row sum of TGT†−I by ε<10^(−12). Consequently (1−ε)G^−1≤T†T≤(1+ε)G^−1 by congruence. The largest eigenvalue of T†T lies between tr((T†T)²)/tr(T†T) and √tr((T†T)²). This step is independent of how the proposal was obtained.

Direct interval propagation in correct lag order lost norm positivity in all three M=384 cases at 1,536 trits. Residual certification succeeded with 464 trits. At M=384 the ratios σ_1 exp(MJ)/M^(3/4) for fractions (1/4,1/2), (1/3,2/3), (1/4,3/4) respectively lie in [2.214605758,2.215365001], [1.990925290,1.991968110], [1.593217463,1.595250004]. The normalization M^(3/4) is a numerical lead here.

## Conditional refinement for unequal rectangles

The next two sections use separate monic asymptotic inputs. The normalization question is isolated below. The earlier exponential rate and finite certificates are independent of this section. Use odd L, center the observation nodes at roots of unity, and take interior fractions 0<α<β<1 as above. Set

    A=πα/2, B=πβ/2, r=cos B/cos A, s=√(1−r²), κ=sin A/(2π cos B).

Under the monic polynomial asymptotics specified below, for each fixed d≥1 the contiguous-block prediction is

    σ_d ~ 2√(r/s) (2 sin A/cos B)^(1/4) M^(3/4) exp(−MJ)
          · [ (4r/s) √(2κM) ]^(d−1) / √((d−1)!).

This differs from the square edge, where adjacent small singular values have ratio of order M. Here the ratio is of order √M.

### Inputs and normalization

Use [Geronimo and Liechty, Section 2, formulas (2.26), (2.32), (2.34)](https://arxiv.org/pdf/1901.03453#page=14) for monic polynomials on the centered arc. Translate their m,N,M to our M,L,K, respectively, and their band endpoint to b=2 arcsin s. The needed statements are the uniform monic interior-band formula on compact subintervals and the uniform off-arc formula on compact sets, including the latter at degree K plus any fixed integer offset. This derivation requires those asymptotics along the sequence under study. The lattice assumption of their Section 2 is why L is odd here. We derive the norm directly because their displayed (2.36) appears to include an additional factor involving the Lagrange multiplier. That discrepancy should be resolved before using their norm formula in this normalization.

Let p_j be monic under mass 1/M on each observed node. Write h_j for its squared norm. We need h_K ~ s exp(2M U₀). Here is an independent normalization argument given the two monic inputs.

1. From the off-arc formula at zero, p_j(0) has alternating sign and modulus tending to r for j=K+O(1). Indeed the product phase over the symmetric measure gives (−1)^j and the outer factor at zero is cos(b/2). For normalized polynomials the matrix of multiplication by z in the bulk has subdiagonal tending to s and diagonal-offset −l (row j−l, column j) tending to (−1)^l r²s^l for l≥0. To see this, with ρ_j=−p_j(0), the monic recurrence z p_j=p_{j+1}+ρ_{j+1}p_j^* and h_j/h_{j−1}=1−ρ_j² give entry −ρ_{j+1}ρ_{j−l} times the intervening product of √(1−ρ_i²). The reversed polynomial recursion gives this entry by iteration. For a fixed power only bounded offsets can contribute to a diagonal path because downward steps have size at most one.
2. Thus moments of |p_K|²/h_K times the sampling measure converge to the constant coefficients of powers of s z+r²/(1+s/z)=(1+s z)/(1+s/z). Negative moments follow by conjugation. This is the image of uniform phase under angle 2 arg(1+s z), namely λ_s (differentiating the two inverse branches gives its displayed density). Trigonometric approximation gives weak convergence.
3. On a smooth compactly supported test interval inside the band, (2.26) gives |p_K|² exp(−2MU₀) with nonoscillatory part (√D+1/√D)/2 where D=(cos θ−cos b)/(1−cos(θ−b)). This simplifies to s cos(θ/2)/√(s²−sin²(θ/2)). Oscillatory terms average to zero because the doubled phase increment between mesh points is, up to sign, 2π times the local fraction of cap plus O(1/M), bounded away from 0 and 2π with bounded total variation. Summation by parts after division by one minus the phase-step exponential gives o(1) after averaging. Thus the unnormalized local limit is s λ_s. Comparing a nonzero test integral to step 2 gives the stated h_K.

### Local kernel and all fixed d

The degree <K evaluation kernel for weight 1/M is

    C(z,w)=[p_K^*(z) conjugate(p_K^*(w)) − p_K(z) conjugate(p_K(w))]
           /[h_K(1−z conjugate(w))].

This telescopes from the monic recurrence. On all M grid nodes, the matrix C/M has nonzero eigenvalues M/σ_j² by discrete Fourier orthogonality. Restrict first to a fixed small neighborhood of −1. Write z=−exp(ix). In the off-arc formula the logarithmic potential contributes modulus exp(MU(π+x)), with phase linear in x of slope K/2, by symmetry of paired nodes in the equilibrium integral. Remove that phase by diagonal conjugation. The residual monic factor is

    F(x)=(γ+γ^−1)/2=cosh(l(x)/2+i b/4),
    l(x)=atanh((s/r) tan(x/2)),  γ=((z−exp(−ib))/(z−exp(ib)))^(1/4)

with γ=1 at infinity. The reversed factor is its conjugate up to a constant phase. Dividing the difference in the kernel cancels the zero at x=y. This also works for the analytic errors because the two factors are analytic locally after consistent continuation, satisfy the reversal identity on the real arc and hence the removable diagonal zero, and the off-arc uniform estimate gives convergence of all fixed derivatives on a smaller neighborhood by Cauchy's formula.

Up to a separable phase and the exponential exp(M(U(π+x)+U(π+y)−2U₀)), the limiting kernel therefore is

    sinh((l(x)−l(y))/2)/(2 sin((x−y)/2))
    = H f(x) f(y)/(1−τ(x)τ(y)),
    H=s/(4r),   τ=tanh(l/2),   f=sec(x/2) cosh(l)/cosh(l/2).

In particular f(0)=1, τ'(0)=H. The formula follows using tanh l=(s/r)tan(x/2). By the Cauchy determinant, the d-point principal determinant of the limiting kernel divided by Δ(x)² tends to H^(d²) as the points approach zero. The same limit applies to the varying kernels because taking row and column divided differences removes both Vandermondes continuously under local analytic convergence.

The potential satisfies U(π+x)=Uπ−κ x²/2+O(x⁴) by differentiating the arcsine mixture. Outside any fixed neighborhood of the antipode, diagonal kernel values are exponentially smaller. For this estimate, interpolate from the rounded consecutive subset above using the actual numerator potential U(θ) in place of Uπ. Hadamard's determinant inequality controls all principal minors involving such nodes. Inside the neighborhood the bounded divided differences and the strict quadratic maximum give Gaussian domination. Summing ordered minors of C/M on the scale x=u/√M gives, with h=d(d−1)/2,

    e_d(C/M) ~ exp(2dMJ) H^(d²) M^(−d/2−h)
                · (√(π/κ)/(2π))^d (2κ)^(−h) ∏_{l=0}^{d−1} l!.

Here the mesh in u is 2π/√M, and the ordered integral is the Gaussian Vandermonde integral already evaluated. Adjacent symmetric sums have e_{d−1}e_{d+1}/e_d²=O(1/M), so the same product comparison as in the fixed-excess case applies. Taking successive ratios and converting M/σ_d² yields the prediction.

### Checks against the original Gram matrix

The higher-index computation extends the residual certificate using exact integer Gram contractions through the sixth trace power. For M=240,K=60,L=121 the ratios to the prediction lie in [0.99276524,0.99333239], [0.97247589,0.97419065], [0.93358168,0.93643637] for d=1,2,3. The two comparisons use nine and twelve rectangles respectively, all with odd L. The finite enclosures certify those ratios independently of the imported asymptotic statements. The following continuation treats even L. The transition to growing sublinear excess remains open.

## Unequal rectangles with even row count under the same monic inputs

The parity assumption in the external arc formulas can be removed from the target matrix by adding one row. The following argument retains the same monic inputs as the odd case. Write β for the odd base fraction and add the next exterior grid point at angle πβ+π/M. The band endpoint b stays a fixed distance inside the observation arc for interior α,β.

**Continuing to the next node.** The exterior monic approximation is needed right up to that moving point. A compact-subset estimate alone would not justify this. In a fixed small disk about the limiting positive endpoint, replace the saturated outer part of exp(Mg) by the exact product of z−z_j over its grid cells. Here g denotes the complex logarithmic potential for μ, with real part U on the circle. Choose the inner cutoff on a cell edge strictly within the saturated region but outside the disk. Leave the potential integral for all other cells and the nonsaturated region unchanged. Call the resulting analytic factor D(z). On compact sets away from the saturation segment, D/exp(Mg)=1+O(1/M) by midpoint summation. The same comparison works for the reversed factor with the constant phase chosen by real symmetry.

The quotient p_K/D has simple poles at the saturated nodes in the disk. Its residues are exponentially small because the monic test polynomial on the rounded K-node set gives h_K≤exp(2MU₀+O(log M)) by the plateau argument, so each observation value is at most exp(MU₀+O(log M)). Meanwhile the modulus of D' there is exp(MU(node)+O(log M)) by log truncation and deletion of that node. The saturation gap U−U₀ is bounded below on a slightly enlarged disk along the arc. Subtract these principal parts. The resulting function is polynomially bounded in M throughout the disk. To see the bound on a boundary circle, adjust its radius by O(1/M) so distances from the nodes are at least a constant over M. Interpolate p_K minus the monic product on the K rounded nodes there by Lagrange. The same truncated-log estimate for complex arguments (log distance restricted to an arc has boundedly many monotone pieces) bounds the numerator products by exp(M Re g(z)+O(log M)) and D from below on that scale. The anchor denominators cost at most exp(−MU₀+O(log M)) after inversion. Use the maximum principle inside. The reversed polynomial satisfies the identical estimates.

On all but an arbitrarily short arc of that circle around its crossing of the saturated segment, the difference from the analytic exterior factor F of the monic formula is O(1/M), with exponentially small subtractions. On the remaining part it is at most a fixed power of M. Apply the Poisson upper bound for log modulus to the difference on a smaller concentric disk. Choosing the exceptional arc short enough gives o(1) there, also for each fixed derivative by interior analyticity. At the new grid point and on a disk of radius a sufficiently small constant over M about it, the removed principal parts and their fixed derivatives are exponentially small. Thus the analytic amplitude used in the kernel calculation remains valid there with D replacing the scalar exponential. In particular the common scalar cancels in the normalized rank-one update. The argument uses the external O(1/M) approximation off the arc, with consistent local branches for the reversed polynomial.

**Kernel update.** With y equal to the added point the new kernel is C(z,w)−C(z,y)C(y,w)/(M+C(y,y)). Its diagonal at y before the update is exponentially larger than M by the same saturation gap and the positive limiting local kernel. In the previous Cauchy representation write u=τ(x), v=τ(x'), a=τ(πβ−π). Subtracting the normalized column at a from 1/(1−uv) multiplies the kernel by

    (u−a)/(1−au) · (v−a)/(1−av).

The analytic amplitude argument controls the cross kernel with one or both arguments at the new point, including its removable diagonal. Consequently the leading d-point determinant near the antipode is multiplied by a^(2d). The tail bound persists because the update decreases the kernel in positive semidefinite order. Each small singular value gains the factor 1/|a|, and

    |a|=√((sin B−sin A)/(sin B+sin A))=exp(∂J/∂β).

That is exactly the factor from changing β to β+1/M in exp(−MJ), up to relative o(1). The smooth prefactor changes by 1+o(1). Thus the same prediction extends to even L under the stated inputs. There are 27 independent enclosures, including M=240,K=60,L=120 with first ratio [0.99278552,0.99333879].

### Diagnostic on the unequal-rectangle normalization

For monic degree K and mass 1/M at L observed nodes, h_K is the reciprocal of M times the last diagonal entry of the inverse unnormalized degree-through-K Gram. This follows from minimizing the quadratic form at fixed leading coefficient one. The residual method bounds this entry by the last diagonal of T†T with the same relative controls. Integrating log s(u) gives

    U₀=I((β+α)/2)−I((β−α)/2)+2 I((1−α)/2).

At M=480, K=120, L=241 the ratio h_K/[s exp(2MU₀)] lies in [0.9977220558,0.9977220559]. For K=160,L=321 it lies in [0.9984347016,0.9984347017]. The possible extra exp(ℓ) factor with ℓ=2MU₀/K would be [0.4753832851,0.4753832852] and [0.7270562316,0.7270562317], respectively. These measurements distinguish the normalizations numerically. The convention in (2.36) remains to be reconciled with these ratios. The prefactor calculation uses its own norm derivation.

## A million-by-million Fourier certificate

For the upper left 1,000,000 by 1,000,000 block of the unnormalized 2,000,000-point Fourier matrix the smallest singular value lies in

    [3.850681136838507631259802141027932152,
     3.850681136838507631259802141027932153] × 10^(−506487).

The result applies to any cyclic translate. Combined with the Schur comparison it is also the worst minimum for any million rows with the columns fixed consecutive. The finite calculation does not substitute an asymptotic prediction for the matrix. It reduces a trillion entries to moments for an **8 by 8 positive matrix** and explicitly pays both truncation errors.

### Positive kernel

Write M=4n,K=2n. In the exact A formula the two weights coincide and peak at j=n−1,n. Divide each by its maximum. At half-integer offsets ±(i+1/2), i=0,...,n−1, the normalized weight is w_i with

    w_0=1,   w_{i+1}/w_i=(1−tan((i+1)π/M))/(1+tan((i+1)π/M)).

With signed angles x_j=π(j−n+1/2)/M, the positive matrix after dephasing equals Z times the kernel w_j w_l sec(x_j−x_l), using the symmetric weight convention. Here Z=M/P_n^4 by the consecutive-entry formula. The kernel is symmetric and strictly positive entrywise, so its spectral norm λ is the positive Perron eigenvalue. Thus σ_min=√M/√(1+Z²λ²).

Keep i<T=10000 on each side. Each removed entry is bounded by M w_T (the smallest cosine is sin(π/M)≥2/M), hence spectral cost at most M² w_T. Reflection symmetry makes the leading vector even. On that subspace the kernel has the same action as

    w_j sec x_j · w_l sec x_l · Σ_{a≥0} (tan x_j tan x_l)^(2a),

by averaging opposite signs. This sum consists of positive semidefinite rank-one terms. Keep a=0..p−1 for p=8. With t_i=tan(π(i+1/2)/M), the nonzero eigenvalues of the truncation are those of the p by p Gram matrix

    H_ab=2 Σ_{i<T} w_i²(1+t_i²)t_i^(2a+2b).

The missing norm is at most its omitted trace 2Σ w_i²(1+t_i²)t_i^(4p)/(1−t_i⁴). Ratios (Hy)_j/y_j of any positive vector bracket the top eigenvalue by positive iteration bounds. Twelve iterations with normalization by floor(√(M/2)) suffice here. Every positive iterate gives a valid bracket. propagates both tangent progressions by angle addition and all finite bounds with outward rounding at 196 trits.

### Scalar normalization with explicit remainder

For f(x)=log(2sin πx), at n=M/4 use

    log P_n = M I(1/4) + log(2M sin(π/4))/2
            + Σ_{j=1}^5 B_{2j} f^(2j−1)(1/4) / ((2j)! M^(2j−1)) + R.

Split off log(2πx) as before. Stirling through order nine bounds its error by 691/(2730·12·11·n^11). For the smooth remainder g the Euler sine product gives |g^(10)|≤4·9!·(4/3)^10 on [0,1/4] by summing inverse tenth powers of distances to nonzero integers. The periodic Bernoulli factor divided by 10! is ≤4/6^10 by its absolutely convergent Fourier series. Multiply by length 1/4 and M^(−9) for the remaining error. The enclosure includes both errors. The integrated sine-product series at a=1/2 uses 64 terms with remainder ≤3/16^65. The final conversion computes log σ_min. For H=log(Zλ) the omitted half log(1+exp(−2H)) is bounded by one ternary grid unit after checking 2H>2·196.

For the large block, rescaling the projective iterates prevents loss of relative resolution. The pointwise trace estimate also improves small direct checks. Independent Gram residual comparisons at M=48,80,128 give a direct-to-reduced ratio in [0.99999999999799,1.00000000000201] at M=128.

The million-size ratio to the leading asymptotic lies in [0.999999541850944982667797682901500024,0.999999541850944982667797682901500025]. Subtracting 1−7π/(24M) and multiplying by M² gives [−0.505475282753498518692989,−0.505475282753498518692988]. This last interval is a finite residual and suggests a next coefficient.

## All orders for the smallest singular value at half size

For M even put t=π/M and divide σ_min by 2√2 M exp(−ME), E=2G/π. The resulting R has a rational Poincaré expansion

    R ~ 1 − 7t/24 − 59t²/1152 − 20111t³/414720 − 3066067t⁴/39813120 + … .

In particular the second coefficient in powers of 1/M is −59π²/1152 ≈−0.50547453095857. The twelve-term evaluation and the independent million-size enclosure agree through the 36 reported fractional digits.

### Recursion

In the square Gaussian calculation at half size set X=2√π u and Y=2√π v. After factoring out the leading Gaussian and conjugating by its unit vector, the normalized top eigenvalue is given to all algebraic orders by the integral kernel against standard Gaussian measure

    W(X) W(Y) sec(√t (X−Y)/2),       log W(X)=Σ_{j≥1} t^j L_j(X).

Here the secant is used as a **formal power series**. Its distant poles are never integrated. For l=0..floor((j+1)/2) put m=j+1−2l. Then

    L_j(X) = −2 Σ_l B_{2l}(1/2) tan^(2(l+m−1))(π/4) X^(2m)
                      / [(2l)! (2m)! 4^m].

The superscript on tan denotes differentiation. This is the midpoint Euler–Maclaurin series for the two sine products, with l=0 for the integral. In particular B_0=1 and B_{2l}(1/2)=(2^(1−2l)−1)B_{2l}. The log-secant term at order j is tan^(2j−1)(0) (X−Y)^(2j)/[4^j(2j)!].

Exponentiate to obtain kernel coefficients A_j, starting with A_0=1. Normalize the eigenfunction coefficients f_0=1, E f_j=0 for j>0. At order j form

    g_j(X)=Σ_{l=1}^j E_Y[A_l(X,Y) f_{j−l}(Y)],
    λ_j=E_X g_j,      f_j=g_j−Σ_{l=1}^j λ_l f_{j−l}.

The desired coefficients are those of the reciprocal of 1+Σλ_j t^j. The exponentially small distinction between √(1+Z²λ²) and Zλ has no algebraic coefficients. To justify any fixed truncation, use the same center box and tail bounds as in the square derivation, expanding Euler–Maclaurin and the analytic factors through that order. The Gaussian-weighted remainder is bounded by a fixed polynomial times the next power of t in norm. Shifted Gaussian sums for each polynomial coefficient agree with the integrals up to arbitrary inverse powers. Sampling the truncated eigenfunction times the leading Gaussian on the original grid therefore gives a vector of norm tending to one in the normalized grid metric and a residual of the next order. The leading rank-one limit separates this eigenvalue from all others.

### A factorial bound

The formal coefficients satisfy |[t^j]R|≤C^j j! for some constant C. Indeed a log-kernel monomial of degree 2m at order j has absolute coefficient ≤C₀^j q! for q=max(0,2l−2), by the Bernoulli generating function and Cauchy bounds on tan derivatives in fixed disks. Use q=0 for log secant. In each case m+q≤j+1. A product of h such monomials of total order n has Gaussian L² norm at most C₁^n (Σm)! ∏q!, by even Gaussian moments. Division by h! on exponentiation leaves at most C₂^n n!, since (n+h)!/h!≤4^n n! for h≤n. The number of compositions and monomial choices is at most exponential. Hence the kernel coefficients satisfy the factorial estimate in operator norm. For the normalized simple eigenvalue expand the resolvent on the circle of radius 1/2 around 1. The unperturbed norm bound is 2 and each order is a sum over compositions with factorial products ≤n!. Integrating gives the same bound for the spectral projection and its first spectral moment. Taking the ratio of their constant-vector matrix elements, then inverting the eigenvalue, preserves that bound by the same composition argument. This establishes positive convergence radius after division by j!, without specifying its exact value.

### Exact calculations and open large-order behavior

The direct bivariate recurrence gave 28 terms. An independent arrangement for 144 terms divides the eigenfunction by W, placing W² into the integration measure. It sets the value of the new eigenfunction at zero to one, uses only even powers, and stores coefficients at order j as integers after multiplying by 8^j(4j)!. Exact divisibility is checked in the weight recurrence. The resulting eigenvalue and inverse coefficients match the direct expansion through 28. All 144 nonconstant inverse coefficients are negative. The sign at arbitrary order remains open.

Let a_j be the coefficient in R. A candidate for the limiting j a_j/a_{j+1} is 4G=2πE≈3.66386238. At j=143 the ratio is about 3.63333. Successive extrapolations approach 3.6639 as numerical diagnostics. At j=144, −a_j(4G)^j/j! is about 3.82744. Forming the factorial quotient first reached the grid floor. Moving 4^j into the rational numerator resolves the quotient at the same 160 trits.

For even M=12,…,120, consider truncation near the smallest term. The calculation chooses n minimizing the magnitude of term n among available orders ≥2 with the lower π endpoint for ranking, then compares the sum through n−1 to an independent direct Perron enclosure. At M=120,n=139 the residual (R−partial) exp(2ME)/M lies in [−4.2964320048,−4.2964320047], with first omitted term in the same units [−0.9394866850,−0.9394866849]. Near −4 is natural from expanding the exact factor (1+1/(Zλ)²)^(−1/2), since (Zλ)^(−2)~8M exp(−2ME). Determining the truncation contribution on that scale remains open.

## Optimal placement of a fixed number of additional samples

Start with K consecutive samples of a signal on K consecutive Fourier modes of an M-point grid, 0<α=K/M<1 bounded away from the endpoints. Add p fixed extra sample rows, keeping the original unit-magnitude entries. Write V for the original square sampling matrix in this section, and σ_1≤σ_2≤… for its singular values.

**Placement rule.** Center the new rows opposite the middle of the observed band, at grid offsets √M times the p roots of the monic Hermite polynomial for Gaussian variance c/(4π), c=cot(πα/2). Round each to a nearest grid index. This gives

    σ_min(augmented)/σ_{p+1}(V) → 1.

No rank-p addition to the Gram matrix can exceed that ceiling, by intersecting its nullspace with the first p+1 singular directions. Thus the rule attains a gain asymptotic to (4M/π)^p/p! over the original minimum. Continuing the observed band at its endpoint instead gains only order M^(p/2). For p=2 the optimal offsets are ±√(Mc/(4π)). For p=3 use zero and ±√(3Mc/(4π)).

**Continuous placements.** For all sufficiently large blocks in the indicated regime, placing the p samples at suitable true zeros of the (p+1)st smallest Fourier singular mode attains the **exact** interlacing ceiling. The zeros have the same limiting scaled offsets. This assertion is asymptotic in its existence threshold. It does not specify a minimum finite M.

### Inverse trace and the design polynomial

Use the transpose convention from the compound calculation, so V^T is its square block, and A^T maps values on the K original rows to all r=M−K missing rows. Write D^T for the corresponding map to the p additional positions. Take the new positions at bounded scaled offsets z_i from the center (r−1)/2 of the missing band, with scale √M. They are distinct and initially may be taken separated on this scale. Put Q(v)=∏(v−z_i). If S is the new sampling matrix,

    M tr((S†S)^(−1)) = tr((I+DD†)^(−1)(I+AA†)).

This follows by factoring out V in both full and augmented Gram matrices, taking transposes and using cyclicity. The identity part contributes at most K. The other term is the coefficient of t in det(I+DD†+tAA†) divided by det(I+DD†).

As in the fixed-excess calculation, the dominant denominator terms are squared minors on all p anchors D, since now every anchor has bulk exponential weight. The dominant numerator uses all anchors plus one free missing-band column. Write h_j(c)=j!/(4πc)^j /√(2c) for the monic squared norm under exp(−2πc u²)du. In the ratio of the two sums:

* the additional column and row give (exp(ME)/(2M))² and one √M mesh factor for each.
* the p new row differences and p new column differences give (π²/M)^(2p) after squaring.
* the ordered row integrals give Z_{p+1}(c)/Z_p(c)=h_p(c).
* all anchor weights and anchor differences cancel, and the free-column integral is ∫Q(v)² exp(−2πv²/c)dv.

Hence

    tr((S†S)^(−1)) ~ exp(2ME)/(4M²) (π²/M)^(2p)
                         · h_p(c) ∫Q(v)² exp(−2πv²/c)dv.

The Gaussian tail argument for the square minors applies unchanged. The formula also holds when rounded offsets merge on the scaled axis with separation at least a fixed inverse power of M. For these offsets, factor out the exact anchor differences before passing to the limit. Anchors lost from a minor cost an exponential versus at most polynomial gains. The continuous version follows directly by trigonometric Lagrange interpolation. In centered frequencies the value at any missing coordinate y (in grid units measured from the first original sample) uses weights

    ∏_{l≠j, 0≤l<K} sin(π(y−l)/M)/sin(π(j−l)/M).

These are real by the sine product and give the exact trigonometric interpolant after removing the common carrier. In the missing band their signs depend only on j. Up to the column factor ∏_{l=0}^{K−1} sin(π(y−l)/M) and the original node weights the matrix is cosecant, so the identical sine-minor formula applies by the Cauchy determinant. At the antipodal center those column factors are within bounded ratios of the nearest discrete factors because the derivative of their log vanishes at the center by symmetry and the second derivative is O(1/M) throughout bounded scaled offsets. They cancel from the anchored ratio.

Among monic Q the unique minimizer of the integral is the monic Hermite polynomial by orthogonality. Its norm is h_p(1/c), and h_p(c)h_p(1/c)=(p!)²/[2(4π)^(2p)]. Thus the trace is asymptotic to 1/σ_{p+1}² by the square result. As it bounds the largest inverse eigenvalue from above, interlacing proves the grid placement claim.

### Why true zeros attain equality

The square compound convergence gives more than singular values. On the missing band the normalized exterior product of the first d left singular vectors of the interpolation map A^T (ordered by decreasing amplification) converges up to sign in Euclidean norm to the normalized sampled vector

    Δ(v) exp(−π Σv²/c).

Indeed the normalized compound is a rank-one matrix plus a perturbation tending to zero in operator norm, and the signs in its missing-band coordinate are constant after the centered real interpolation convention. In wedge notation the displayed vector spans the exterior power of the first d sampled Gaussian-weighted monomials. Inner product of two unit decomposable wedges is a determinant of overlaps. If its absolute value tends to one, every overlap singular value tends to one, so the orthogonal projectors converge. Subtracting the d−1 projector from the d projector gives convergence, up to sign, of direction d to the sampled monic degree d−1 Hermite polynomial times exp(−πv²/c), normalized. The sampled Gram moments converge to the continuous moments by Gaussian summation.

If V f=σ_d u for a unit right singular mode f, then u is the corresponding eigenvector of (A^T)† A^T by full-grid orthogonality. Hence its missing values σ_d A^T u point in the direction just described. The interpolation weights and the observed-space Gram are real in the centered convention, and the eigenvalue is simple for large M by the distinct asymptotic scales. We can choose the entire interpolant real on the arc. Take d=p+1. On fixed intervals immediately to either side of each simple Hermite root the limiting vector has strictly positive squared mass and opposite signs. Norm convergence forces at least one sampled value of the correct sign in each interval. By continuity there is a real zero between them, and shrinking the intervals along a diagonal sequence gives p zeros with offsets converging to the respective roots. The argument is uniform along compact aspect ranges by subsequences.

At these points the augmented Gram preserves the eigenvalue σ_{p+1}² exactly. The inverse trace asymptotic just derived leaves o(1/σ_{p+1}²) for all other inverse eigenvalues combined. For sufficiently large M none can be as large as the preserved inverse eigenvalue. This establishes exact optimality for freely placed samples.

### Finite design comparison

For M=384,K=192,p=3 the three nearest grid positions have missing-band indices 86,96,105. The minimum divided by the leading expression for σ_4 is in [0.96917389,0.96923271], versus [0.61335315,0.61338852] for adjacent center samples 94,95,96. These are ratios to a common leading formula. The calculation uses the full finite rank-update spectrum via trace bounds and interval solves, and compares to center placements independently of the placement asymptotic.

The complete sweep uses M=96,192,384,768 with K=M/2 or 2M/3 and p=1,2,3. For M=768,K=384 and p=3 the rounded design attained [0.98455325,0.98456791] of the leading ceiling versus [0.62284042,0.62284947] for three adjacent center samples.

**Finite placement comparison.** For p=3 and K=M/2, each bracket encloses the minimum singular value divided by the leading prediction for the fourth singular value of the original square. Indices count from zero within the missing band.

    M     Rounded roots    Hermite placement            Central placement
    96    19,24,28         [0.87334438, 0.87432614]     [0.55893266, 0.55943138]
    192   41,48,54         [0.93547361, 0.93571733]     [0.59474876, 0.59488411]
    384   86,96,105        [0.96917389, 0.96923271]     [0.61335315, 0.61338852]
    768   178,192,205      [0.98455325, 0.98456791]     [0.62284042, 0.62284947]

### Exact finite placement check

For M twice an odd K, a single extra grid sample at the center of the missing band leaves the entire odd sector unchanged. This supplies a direct way to certify that the finite interlacing ceiling is reached. Use the positive symmetric A=Z a from the half-size calculation. Let v be the middle column of a and u the difference of its two neighbors. The largest squared inverse singular value times M/Z² after adding the center row is the largest generalized eigenvalue of

    (aa†+I/Z², I+Z²vv†).

On the even sector its upper bound is the generalized trace, computed with the rank-one inverse. On the odd sector a lower bound is the ordinary Rayleigh quotient at u. If the even upper bound is smaller, the updated maximum is the original odd maximum. The original top direction was even and simple by positivity. Interlacing then establishes equality with the second original inverse value.

At 200 trits this certifies **exact optimality** at M=10,14,18,22,26,30,34,50,66,98,130,194,258. At M=6 the trace bound is too large by a factor 1.5. In that case the original centered Gram has diagonal 3, first off-diagonals 2, corners 0, giving eigenvalues 3−2√2,3,3+2√2. Adding the antipode vector (−1,1,−1) yields diagonal 4 and every off-diagonal 1, with eigenvalues 3,3,6. The new minimum is again the original second value.

## How accurately must the extra samples be placed?

For the square starting problem define v=c/(4π), w(x)=exp(−x²/(2v)), and let P be the monic degree-p Hermite polynomial for w with roots ξ_i. Write h_p=∫P²w, Q(x)=∏(x−z_i) for the proposed scaled locations. For bounded positions separated by at least an inverse power of M,

    σ_min(augmented)/σ_{p+1}(V) = √(h_p/∫Q²w) + O(1/M).

In particular p adjacent center samples have limit √(p!/(2p−1)!!). The local efficiency loss for z_i=ξ_i+δ_i is

    1 − √(h_p/∫Q²w) = Σ δ_i²/(2v) + O(||δ||³).

Each sample has the same second-order weight. For bounded physical errors e_i in grid steps from the ideal Hermite rule, including rounding, the sharper finite expansion is

    1 − σ_min(augmented)/σ_{p+1}(V)
         = [2π/(cM)] Σ e_i² + O(M^(−3/2)).

Here is the additional control needed beyond the inverse trace. In the generalized eigenvalue representation, with R=I+DD†, the identity part R^(−1) has bounded norm. For the large part R^(−1/2) AA† R^(−1/2), e_d is again the ratio of the d-free-column coefficient to the all-anchor denominator. In the bulk placement setting its leading form is

    [exp(ME)/(2M)]^(2d) M^d (π²/M)^(2pd+d(d−1))
       · Z_{p+d}(c)/Z_p(c)
       · ∫_{ordered} Δ(y)² ∏_{i=1}^d [ Q(y_i)² w(y_i) ] dy.

This uses exactly the same sine products as the inverse trace, now with d extra rows and d free columns. At d=2 the ratio e_2/e_1² is O(M^(−2)). The largest eigenvalue lies between e_1−2e_2/e_1 and e_1. The bounded part affects relative errors exponentially little. Hence the trace estimate gives the actual minimum through first relative order.

For z near the distinct Hermite roots the ratio has the form F(z)+C(z)/M+O(M^(−2)) with F=√(h_p/∫Q²w) and C smooth. Indeed, divide out all anchor-only weights and pair differences before expanding. The remaining sine differences divided by their arguments, cross cosines and centered free weights all have expansions in integer powers of 1/M with polynomial coefficients in the scaled coordinates. The same Gaussian tail and summation estimates apply uniformly in bounded z, with anchor rows bounded away from collision here. Thus the first correction is smooth, with bounded derivatives on these neighborhoods. At each fixed limiting aspect ratio, interlacing implies C(ξ)≤0. Exact continuous optimizers approach ξ, so 1=F(z_M)+C(z_M)/M+O(M^(−2)) with F≤1 implies C(ξ)≥0 by continuity. It follows that C(ξ)=0 throughout the interior.

Finally ∫Q²w=h_p+∫(Q−P)²w. The first variation of Q is −Σδ_i P(x)/(x−ξ_i). These basis polynomials are mutually orthogonal because a mixed product contains P times a polynomial of degree p−2. Put D_i=P(x)/(x−ξ_i). The difference P'−D_i vanishes at ξ_i, so D_i(P'−D_i) is P times a polynomial of degree below p. Thus the squared norm of D_i equals its pairing with P'. The pairing equals p h_{p−1} by P'=pP_{p−1} and monicity. This yields the two loss formulas on setting δ_i=e_i/√M. Nearest-grid rounding is therefore optimal to the displayed order among bounded placement errors.

### First displacement of the optimal continuous samples

The same calculation gives the next term in the scaled locations of the continuous optimizers constructed above. Put b₄=−π³(1+c^(−2))/(3c). Then

    z_i = ξ_i + v ξ_i [(2p+1)π²/3 + b₄(ξ_i²+(2p+1)v)]/M + o(1/M).

To derive it, write the inverse trace as its z-dependent leading term times 1+R(z)/M+O(M^(−2)). The z-dependent part of R, up to a constant, is

    (2π²/3) Σ z_i² +
    E_Q[ b₄ y⁴ + π²(1+2p/3)y² + (2π²/3)y Σ z_i ],

where E_Q uses density proportional to Q²w. Indeed the free-column weight squared supplies the quartic. Cross denominators contribute π² times the sum of squared row-column differences, subtracting the p anchored denominator rows in the trace ratio. Symmetry kills linear row means. The p free-to-anchor column differences contribute −(π²/3)Σ(y−z_i)². Anchor-only factors cancel. At ξ the derivative of E_Q on a fixed test polynomial f is −2 E_P[(f(y)−f(ξ_i))/(y−ξ_i)], since P is orthogonal to P/(y−ξ_i). Use E_P y²=(2p+1)v by the monic Gaussian recurrence and E_P y=Σξ_i=0. Thus

    ∂_i R(ξ)=−2ξ_i[(2p+1)π²/3+b₄(ξ_i²+(2p+1)v)].

For rigor, extend the smooth expansion of the ratio one order further. If T=e_1 and λ is the largest eigenvalue of the large part, T−λ=O(T/M²), so e_2=λ(T−λ)+O(T²/M⁴), giving λ=T−e_2/T+O(T/M⁴). Thus the second-order coefficient exists and is continuous by the same minor expansions. The square comparison value likewise has a second-order coefficient obtained by projecting the leading rank-one compound onto its simple singular direction and expanding the isolated spectral projector by the resolvent series through order two. All required polynomial Gaussian sums have errors smaller than any fixed inverse power. In the ratio F+C/M+O(M^(−2)), the Hessian of F at ξ is −I/v and the gradient of C is −∇R(ξ)/2. Exact equality for the chosen continuous optimizer and C(ξ)=0 first force z−ξ=O(1/M) by the quadratic loss. Comparing all trial positions ξ+h/M through second order then forces M(z−ξ) to approach the unique maximizer of −|h|²/(2v)+h·∇C(ξ). This yields the stated displacement without differentiating any remainder estimate.

## Scope of the sampling laws

The square comparison concerns every leading product of inverse singular values. The macroscopic rectangular comparison is an exponential-rate statement. It does not need the conditional monic prefactor. The certified half-size calculation uses finite positive moments and explicit tails. The Hermite placement theorem instead exploits the shape of a fixed number of near-null modes. Its fixed-p hypothesis keeps the limiting polynomial degree fixed. Allowing p to grow with the block size would require uniform control of that degree and of the separation of the scaled roots.

---

# Spectral Twins, Invisible Springs and the Information at a String’s Ends

Sean Brady  
December 26, 2026

## Abstract

Two distinct strings of eight binary masses have the same entire fixed-end spectrum. We use continuant elimination to construct families with independent orientation choices and recover those choices from calibrated end amplitudes. A single subresonant measurement gives a sharp separation threshold for a nested family. We then characterize springs that are invisible to common endpoint forcing and exhibit equal spectra restricted to a specific mass contrast. The first such binary examples have length 24. Exact censuses through 32 fixed-end sites and 25 free-tip sites connect the observed exceptions to reversal, translation and joint constructions.

## Experimental distinction

Natural frequencies, relative mode amplitudes, and signed forced compliance are different observations on the same system. We state which ends are labelled whenever the observation is sensitive to orientation. All strings in the binary census have fixed spacing and tension. The free-tip problem enters when a single link is cut, and the two boundary conditions are counted separately.

**Two notions of equality.** A fixed physical mass ratio specifies one line of diagonal labels a=2−x and b=2−t x. Equality along that line gives coincident natural frequencies at that ratio. Equality as a polynomial in independent a and b persists across contrasts. The eight-mass example has the stronger property. The twenty-four-mass construction singles out t=2 apart from the degenerate uniform case t=1.

## Strings with identical spectra

One forced measurement at one end distinguishes every member of a family of strings whose entire natural frequency lists coincide. On 728 beads there are 64 labelled arrangements. A single drive well below the first resonance separates even the closest two by more than 1.8884×10^−11 in normalized compliance. At the specified drive the separation falls as the inverse fourth power of the length. The calculation began with a collision at eight beads (§1).

Eight beads suffice for a binary fixed-end string to have an exact spectral twin beyond reflection. The first pair is 12112212 and 12212112. Read them as three copies of 12 separated by two single beads. Swapping the separators leaves every frequency unchanged.

### 1. First collision

Take equal spacing d, constant tension T, point masses m times the digits, massless links and small transverse oscillations. Force balance gives diagonal 2−x w_i and adjacent entries −1 with x=m d ω²/T. Uniform tension variation simply rescales frequency. Expansion at the last site gives D(wi)=(2−ix)D(w)−D(w without its last letter), initialized by 1 and 0. Constant term n+1 fixes normalization. Exact convolution retained the lexicographically smaller reflection representative. The numbers of repeats after the first for n=2 through 13 were zero except at 8 and 11, where the counts were 1 and 4. The common coefficients at eight in ascending order are 9,−180,1026,−2562,3302,−2352,932,−192,16.

**The two arrangements.** Vertical dividers isolate the two separators from the repeated 12 blocks. Each digit is a mass in units of m.

    Position     1  2   3   4  5   6   7  8
    String A     1  2 | 1 | 1  2 | 2 | 1  2
    String B     1  2 | 2 | 1  2 | 1 | 1  2

The changed sites are 3 and 6. Eliminating the common blocks reduces the swap to a reflection of the two-site problem.

### 2. Exact elimination and independent check

Write W▷V=W v₁ W … v_r W. Allow arbitrary scalar diagonal labels z_i and unit negative neighbor entries. Put P=D(W), L=D(W minus first), R=D(W minus last). Inverting a block W gives first and last diagonal entries L/P and R/P and corner entry 1/P by cofactors. Eliminate the r+1 blocks to obtain separator diagonal z_i−(L+R)/P and coupling −1/P. Hence

    D(W▷V)=P D(V evaluated at P z_i−L−R).

Clearing denominators extends the identity to P=0. Either factor may reverse independently. For W=12 with labels a,b, P=ab−1 and L+R=a+b, so the eight-site answer independently equals P[(Pa−a−b)(Pb−a−b)−1]. This checks both orders directly. The block operation is associative by expansion. Iteration therefore permits arbitrary factor reversals. With k fixed nonpalindromic factors each orientation can be read back by splitting at its known block lengths, so 2^(k−1) distinct reflection classes share a spectrum, already at length 3^k−1 using copies of 12.

Prior context. [Acharya et al., String Reconstruction from Substring Compositions](https://people.ece.cornell.edu/acharya/papers/str_rcn_sidma.pdf) studies the interleaving construction for substring compositions. Here the observable is a tridiagonal determinant. The Schur calculation gives its substitution rule and explains the frequency collision for every mass contrast.

### 3. Every mode reads exactly one bit

Choose k ordered factors 12 or 21. Let U_j be the first j interleaved factors, N_j=3^j−1, P_j=D(U_j), P_0=1. At step j write A,B for the transformed labels of masses 1,2 in §2 (identity at step one). Then A−B=xP_{j−1}, P_j=P_{j−1}(AB−1). These polynomials are orientation independent by the independent reversal property applied also with an arbitrary final singleton.

Each finite positive mass chain has simple positive roots by symmetric mass normalization, positive spring energy and the recurrence fixing a mode by its first displacement. Thus a root first entering at j has AB=1 and P_{j−1} nonzero. At that frequency the two separator displacements are proportional to (1,A) or (1,B) by elimination. The outermost displacements are each the adjacent separator displacement divided by P_{j−1}, by the corner inverse. Hence the last/first ratio r is A or B, reciprocal and distinct in magnitude since A−B≠0 and AB=1.

In U_k the same mode repeats across 3^(k−j) copies of U_j with zeros on the intervening separators. Each next copy scales by −r to balance the zero site. Thus the measured end magnitude ratio is

    |u_last/u_first| = |r|^(3^(k−j)).

The frequency fixes j and the two candidates, independently of all other bits. This partitions the full spectrum into disjoint readouts. Exactly k distinct modal ratios are necessary and sufficient for all k oriented bits with labelled ends and known family, one per level. For a simple rule use the lowest frequency of each U_j. Strict interlacing against the leading shorter chain (successive minors have no common root) places it below all earlier roots. P_{j−1}>0 and the ground state is positive, so ratio above one reads 12, below one reads 21. This uses simultaneous displacement magnitudes in a single free normal mode, with calibrated relative sensor gains.

### 4. Worked check

For j=1…4 every orientation has identical coefficients within its length by convolution. Independently bisect the first loss of positive definiteness via exact leading minors on [0,4] for 320 steps, round endpoints out at 220 trits, then propagate the original site recurrence from (0,1) through all 80 beads in all 16 orientations. All 64 terminal intervals contain zero and all 64 ratios read the intended bit. At x in [0.633974596215,0.633974596216] the all-12 ratio lies in [4543.462524414064,4543.462524414065]. At the lowest full-chain x in [0.001002545244,0.001002545245] flipping just the last factor changes [1.011258459551,1.011258459552] to [0.988866882205,0.988866882206]. Widths cover arithmetic and root location only.

### 5. Highest mode and frequency crowding

Write x_j for the largest root of P_j. Eliminate pairs successively from the smallest scale upward. With u=−A,v=−B, start at (x−2,2x−2) and iterate

    u_next=(u²−1)v−2u,  v_next=(v²−1)u−2v.

This follows by §2 and associativity. For x>x_j, negative definiteness is equivalent to u_i>0 and u_i v_i>1 at every i≤j by Schur complements (the scaling factor uv−1 is positive). At x_j strict interlacing makes all earlier tests strict, and u_j v_j=1 with both positive. Since v_next−u_next=(uv−1)(v−u), v_i>u_i throughout. Positivity of the next u forces u_i>1 for i<j.

For j≥2 and x≥x_j, v₁>4 and for i<j,

    v_{i+1}>v_i²−2v_i−1>v_i²/3,   v_i≥3(4/3)^(2^(i−1)).

Thus the larger last/first magnitude at the top frequency grows at least doubly exponentially in depth. Meanwhile on [x_j,x_{j+1}], differentiating the recursion gives positive derivatives through level j, since each earlier u_i>1, v_i>4. In particular du_{i+1}/dx ≥ v_i du_i/dx. At the right endpoint u_j<3 since u_{j+1}<1 and (u_j²−1)v_j−2u_j would exceed one for u_j≥3. Integration yields

    0<x_{j+1}−x_j < 3 / [3^(j−1)(4/3)^(2^(j−1)−1)].

Both frequencies occur together in every deeper string. Contrast comes with a spectral resolution cost.

### 6. Cancellation and its repair

Ninety bisections on [0,4] with 180 ternary places use the strict sign tests above. Each required comparison must have definite sign. A preliminary calculation put a radius of floor(3^180/2^89) grid units around the last trial. That trial is an endpoint of the final bracket, whose length is 4/2^90=2^−88. Thus the first intervals do not guarantee root containment. Retain them only as diagnostics.

### 7. Corrected bracket for §6

The correction directly rounds the two final rational endpoints outward and checks containment of the full bracket. At depths 6 and 7 the direct A interval straddles zero. At depth 7, B is entirely below −3×10^40. Since AB=1 at the enclosed root, reciprocation gives −1/(3×10^40)<A<0 directly. This repairs the sign without increasing scale. This reciprocal bound uses the eigenmode identity at the enclosed root.

### 8. A single end carries an additive binary code

Drive the rightmost bead with sinusoidal transverse force F and measure signed particular displacement y at the same bead. Assume the lossless linear model of §1, known parameters and orientation of the laboratory ends, no free component in this response. The dimensionless compliance G=T y/(d F) is the last diagonal inverse entry. At level j set p_j=A_j B_j−1, with A₁=2−x,B₁=2−2x and A_{j+1}=p_j A_j−A_j−B_j, similarly for B. Let b_j=1 for 12 and 0 for 21. Then

    G(b)−G(0)=x Σ b_j/p_j.

Indeed eliminating all innermost pairs contributes A₁/p₁ or B₁/p₁ to the right diagonal inverse, plus the right diagonal inverse of the reduced chain divided by p₁ (two corner inverse factors and the Schur scaling). Iterate and use A_j−B_j=x∏_{i<j}p_i. This also computes the baseline as Σ B_j/∏_{i≤j}p_i. Left-end response complements every bit. These rational identities hold by continuation at removable singularities.

At x=0 both labels stay 2. The derivative of their sum multiplies by 9 at each iteration, starting at −3, hence p_j(0)=3 and p'_j(0)=−6·9^(j−1). The first coefficient of the baseline-subtracted response counts ones divided by three. The second is (2/3)Σ b_j 9^(j−1), uniquely readable in base nine. This is the coefficient of ω⁴ after accounting for x=m d ω²/T.

### 9. One drive, sharp tolerance

For k≥2 set N=3^k (N−1 beads). Any 0<x≤N^−2 works. The minimum spacing of all right compliances is exactly

    Δ=x(1/p₂−1/p₁) ~ (16/3)x²  as x→0.

Thus absolute total measurement and calculation error strictly below Δ/2 permits unique decoding, and at equality a midpoint is ambiguous. Taking x=N^−2 means ω=√(T/(m d))/N radians per second. The law assumes exact drive and model parameters or their response effects included in the error budget.

To see this, p_j=P_j/P_{j−1} has only positive roots λ by §3. Their reciprocal sum is 2·9^(j−1) from §8. Put q_j=x9^(j−1)≤1/9. Every x/λ≤2q_j<1, placing the drive below resonance. The product ∏(1−x/λ)=p_j/3 lies between 1−2q_j and 1/(1+2q_j), by expanding the reciprocal for the latter bound. Thus

    2q_j/3 ≤ e_j=1/p_j−1/3 ≤ 6q_j/7.

All excesses sum to less than 3/28. In units of x, distinct bit counts therefore differ by at least 1/3−3/28, larger than e₂−e₁≤2/21. For equal counts, the largest differing index j controls the sign since all lower excesses sum to less than (3/28)q_j. If j≥3 the separation exceeds (2/3−3/28)81x in those units, larger than e₂−e₁≤54x/7. At j=2 the only equal-count swap is 10 versus 01 and realizes the stated gap. Taylor expansion gives the asymptotic. In particular binary search by count then descending bit significance finds the closest codeword without listing all strings (use binomial counts to unrank each trial).

### 10. Reproducing the spacing

At 120 trits direct interval propagation succeeded through k=4 then division failed at k=5 in G when the divisor interval contained zero. The positive product bound excludes a true pole. The recurrence subtracts correlated successive displacements. Instead propagate displacement b and difference d, initialized at 1,1. Update d←d−vx b for digit v, then b←b+d. This exact change of variables retains the small difference directly.

No random inputs.

## A census and the first new mechanisms

### 11. Exhaustive spectral census

Enumerate binary words up to reflection, first grouping by exact integer D(−1),D(−2) using the two recurrences in generate. Equal polynomials necessarily survive. Compare all candidates coefficientwise by probe.det. For each nontrivial class test connectivity under W▷V → W▷reverse(V), reducing by reflection after each move. The multiplicities below count classes with two reflection representatives. No larger class and no disconnected class occurs through 22, and no filter collision failed coefficient comparison.

    beads    8  9 10 11 12 13 14 15 16 17 18 19 20 21 22
    pairs    1  0  0  4  0  0 12  4  0 22  0 24 56  0  0

Does the interleaving construction account for every collision? The extended census below supplies a negative answer for the physical labels 2−x,2−2x.

### 12. Mirror sums and a second-order obstruction

Here distinguish **universal** twins, whose determinants agree for all mass contrasts in an open interval. This gives a polynomial identity with independent diagonal labels z+t w_i for w_i in {1,2}, by varying x and the contrast (an open two-dimensional image). Write N=n+1 and set z=2 cos θ. The unperturbed determinant of length m is sin((m+1)θ)/sin θ by recurrence. Selecting diagonal perturbations splits the path into independent segments. Hence the linear coefficient times sin² θ is

    Σ w_i sin(iθ)sin((N−i)θ).

Product to sum and independence of cosines determine every mirror sum w_i+w_{N−i}, including the middle by doubling. Conversely equal mirror sums give identical linear coefficients. Quadratic terms times sin³ θ are

    Σ_{i<j} w_i w_j sin(iθ)sin((j−i)θ)sin((N−j)θ).

By reflection the mixed symmetric/antisymmetric term cancels. For words w,v with equal mirror sums let a_i=w_i−w_{N−i}, b_i=v_i−v_{N−i}. It therefore suffices to compare the quadratic forms on a and b. Put f=(a+b)/2, g=(a−b)/2. These antisymmetric signed indicators have disjoint supports and index 0 is set to zero. Define F_i,G_i as their prefix sums through i and C_d=Σ_{i=1}^{N−1−d} f_i g_{i+d}. Then quadratic equality is equivalent to

    C_d−C_{N−d}=2(F_d G_d−F_{d−1} G_{d−1}),   1≤d<N.

Indeed four times the sine product equals the sum of sin((N−2h)θ) over the three gaps h minus sin(Nθ). The latter cancels since a,b have zero sums and identical squares. For a given gap d the middle-gap difference is 4C_d by antisymmetry. The two outside gaps together contribute the difference of 2 a_d Σ_{i>d}a_i and its b counterpart, equal to −4 times the prefix-product increment. Combining d and N−d doubles the increment because F_{N−d}=F_{d−1}, likewise G. The central frequency when 2d=N vanishes and the equation there is automatic. This derivation needs equality only through second order in t.

### 13. Uniqueness by doubling residues

Over the two-element field the previous equation says cyclic cross-correlation vanishes at every shift (including zero by disjointness). Reflection fixes the indicators modulo two, hence

    f(Z)g(Z)=0 modulo Z^N−1,   f(Z)=Σ f_i Z^i,  g(Z)=Σ g_i Z^i.

Suppose N is an odd prime and every nonzero residue is ±2^j modulo N for some j. Evaluate at a primitive Nth root in the algebraic closure of the two-element field. One factor vanishes. Squaring and reflection make that same factor vanish at all nontrivial Nth roots. It vanishes at 1 by pairing. These N roots are distinct, so degree <N forces the factor to be zero. As coefficients were 0 or ±1, either w=v or w is its reflection. Examples N=5,7,11,13,19. This is a sufficient criterion. No assertion about how often it holds among primes is required.

### 14. Independent perturbation check

For each admissible split, take one representative of each nonpalindromic factor modulo reversal. Test the exact signed correlation and prefix formula for the constructed reversal pair. At n=8,11,14,15,17,19,20,26 the numbers of constructions are 1,4,12,4,24,24,56,240. Counts refer to splits, so the 24 at n=17 can include duplicate classes from the 22 in §11. At n=26 the largest sum of absolute left sides is 64, providing a nonzero check on the factor two.

### 15. Spectral equality and a fixed change of basis

Compare the path adjacency plus g times the digit diagonal for the eight-site pair. At spectral argument 2 and g=x the characteristic polynomial gives the physical determinant. Exact polynomial comparison gives equal characteristic polynomials for every g. In contrast the simultaneous intertwining equations for the adjacency and diagonal matrices have only the zero solution. This can be checked by solving the two linear matrix equations on 64 unknown entries. The spectral equality requires no fixed similarity.

### 16. The first escape from interleaving

The extended enumeration groups half-words from each end by mass sum and Σ i(N−i)w_i for N=n+1. These are necessary because the leading coefficient fixes the count of twos and the linear coefficient is minus the weighted sum by deleting each site. Include the central bead once at odd lengths. Within equal joint totals, join half determinants at x=−1 by b f−a e, where b,f are half determinants and a,e their innermost deletions. A central digit c replaces (a,b) by (b,(2+c)b−a). Compare all surviving candidates coefficientwise. Each reflection orbit is counted once by ordering half groups and breaking ties lexically. Total counts checked against (2^n+2^ceil(n/2))/2. The log columns are n, total, peak distinct keys per group, class sizes and counts, surplus polynomial buckets per filter collision summed, disconnected count, examples of disconnections and sample classes.

Length 24 has two disconnected pairs, while lengths 23 and 25 have none. At 26 among 33,558,528 representatives there were 250 pairs and one quadruple. Sixteen pairs are disconnected under the interleaving moves. Thus interleaving completeness fails first at 24. At length 26 all 16 disconnected pairs are universal twins by the next two constructions.

### 17. Translation invisible between blocks

Place any number of §3 blocks of the same depth side by side with arbitrary single separator labels. The blocks can carry different bit vectors. Change each bit vector by the same vector, keeping every new entry binary. The determinant remains unchanged. Indeed all blocks have the same determinant and end-to-end inverse entry. Each separator loses the right compliance of the previous block and left compliance of the next. By §8 the changes cancel exactly, leaving identical Schur complements, hence also identical forced response on the separator set. Reflection is available for comparing spectra. This explains twelve disconnected pairs, including eight where one word is first reflected.

### 18. Three modules in reverse order

Join words with a fixed single separator label c. Represent a word with diagonal labels w by M=∏ T(w_i) in written order, T(u)=[[u,−1],[1,0]]. Define H=T(c/2) M T(c/2) J^−1, J=T(0). Then T(c/2) J^−1 T(c/2)=T(c), so H multiplies under joining.

The lower-left entry is D(w). Reversing a word swaps the two diagonal entries and preserves both off-diagonals, an anti-involution denoted *. This holds for each single letter by multiplication and hence for products.

Take any module W. Form X by joining a list of copies of W in arbitrary orientations. Form Z by reversing the list without flipping any module. Their H matrices have identical diagonals. Indeed the two possible factors share off-diagonals, so transposition followed by a common diagonal similarity fixes both (for off-diagonals b,d use diag(b,d)). Equivalently each closed index path has equal numbers of upward and downward moves, so the reversed path has the same weight. The latter also covers zeros. The new step is a lower-left identity: write X,Z for the matrices with respective diagonal pairs (a,d),(e,h), and g=Z₂₁. Direct multiplication gives

    (X Z* Z − Z Z* X)₂₁ = 2g(de−ah)=0.

The same swap works with middle X* by exchanging X and Z. Thus exchanging the outer lists leaves the path determinant unchanged. The remaining four cases use W=12, three orientations per list, c=1 or 2. For example X=12121121, Z=21121112, middle X reversed, c=1 produces the first pair up to whole reflection.

### 19. Orientation differences

Before the transfer argument, eliminating a list of W and reverse(W) with constant separators suggested a smaller test. Writing orientations s_i=±1, the reduced diagonal is z+t(s_i−s_{i+1})/2 for common z,t by §2 with swapped L,R. For lists of length m=2…15 quotient by reversed negation, filter at (9,2),(10,3) and compare determinants on {0,…,m−1}², sufficient for degree ≤m−1 in either variable. The first coincidences at nine have two classes, followed by four at 12 and 24 at 15. This reduced test concerns arbitrary z,t. It suggested §18.

## A mass ratio that hides a joint

### 20. A twin at a specific nontrivial mass ratio

The full census includes **two pairs at length 24**, before the larger family at length 26. Put X=122211121212, Y=12221221212. For **any** single separator c, X c Y and Y c X have identical spectra at ratio two. For either binary choice of c these are exactly the two outside classes at 24. All classes through 23 were universal. Thus 24 is the first binary length at the physical ratio two with an equality lost by varying contrast.

Write D,L,R as in §2 and h=(L−R)/D for a module. Deleting the separator gives

    D(X c Y)−D(Y c X)=D(X)D(Y)(h_X−h_Y).

At ratio two the reduced common h equals

    (80x²−224x³+160x⁴−32x⁵)/(8−240x+1152x²−1984x³+1504x⁴−512x⁵+64x⁶).

Rational polynomial division gives exact cancellation. Each displayed reduced fraction has the same normalization after scaling the second by −1/2. The degrees removed are six and five. Independent diagonal choices (4,7),(7,4) split the two fractions.

### 21. Exact contrast locus

For labels a=2−x, b=2−t x the coefficient of x² in the determinant difference is −72(t−1)(t−2). All other coefficients share this factor up to constants. Thus equality holds exactly for t=1 or 2. Coefficients are obtained via unchanged convolutions at integer contrasts 0…24, followed by exact forward-difference interpolation (degree ≤24) and rational gcd. A second calculation uses sparse integer exponent pairs for the bivariate polynomial division. The difference factors as

    (b−a)((b−2a)²−4)(a³b⁴−a³b²−4a²b³+2a²b+5ab²−a−2b).

Thus the identity even extends to the reflected affine line b=2a+2. Substitution gives the same quadratic coefficient. No assumption that t can vary is needed for the equality at two.

### 22. Reversing a line of unequal modules

More generally take any finite ordered list of path modules with the same rational h, joined by arbitrary single separator labels. Reverse the module order and the separator order while keeping each module internally unchanged. All spectra coincide and the full separator response is reflected. Indeed elimination leaves off-diagonals −1/D_i across interior modules and subtracts R_i/D_i+L_{i+1}/D_{i+1} at each separator. Since h is common, this sum is unchanged upon exchanging the two neighbors. The determinant prefactor is the product of all D_i. Polynomial continuation covers isolated zeros. Necessity for arbitrary lists follows already from the two-module formula. X,Y provide unequal lengths with this property. Digit contrast distinguishes their relative placement in the two-module experiment for all positive t outside {1,2}.

### 23. Finding the hidden joint

Candidate search for equal h used positive h(−1), comparing each new key match with its first representative, skipping repeated W▷palindrome extensions (outer-end compliance differences pass unchanged by §2). The census records filter failures, including 11222121 versus 1121. It is a discovery filter, since distinct functions sharing the same sample could obscure a later match. Exact reduced fractions singled out the 12/11 pair and two 16/15 pairs. All three split at x=−1 for mass ratio 3.

The matched pairs have the form A 1112 B and A 122 B. With A=1 reverse(s) 222 s and B=(s12)², only 14 of the 63 binary strings s of lengths 0…5 gave equal h, including the empty string but missing s=2. Replacing B by s 121 reverse(s) 2 recovered all 63 by exact fractions. This led to an arbitrary-word law below.

### 24. A spring invisible under common forcing

Consider a line of positive point masses with unit springs to the walls and between neighbors, except one spring of adjustable stiffness κ>0. Write its two disconnected arms from their respective walls toward this spring. Let E_A,E_B be their dynamic determinants when the spring is absent. For a nonempty arm W, E_W=D(W)−D(W without its last digit), because the tip loses a unit diagonal. At zero both equal 1. Under identical in-phase unit forces at the two outside beads, the following are equivalent as rational identities in squared frequency.

* The spring never stretches.
* The complete displacement under this input is independent of κ.
* The sum of the two driven displacements agrees at any two distinct positive spring settings.
* E_A=E_B.

Indeed with K the disconnected dynamic matrix, v the signed tip difference vector, f the sum of the two outside unit vectors, put r=vᵀK^−1v. The inverse update is −κ K^−1vvᵀK^−1/(1+κr). By corner cofactors vᵀK^−1 f=1/E_A−1/E_B. The scalar response change is proportional to its square, giving necessity and sufficiency. At poles use rational continuation, interpreting ordinary driven measurements away from resonance. Unequal arm lengths preclude equality by degree. For matching arms, changing stiffness adds equal diagonal corrections at both ends, so h is unchanged even in the rigid limit. Rigid identification adds the tip masses and keeps their two outside links. This is the hidden operation in §20.

### 25. Arbitrary asymmetric strings with a blind central spring

Take any finite word U of positive masses, any m>0, and W=U (2m) reverse(U), V=reverse(U) (2m) U. Use arms W m and V m. Write a=2−mx and b=2−2mx=2(a−1). Since W is palindromic,

    2E(W m)=b D(W)−L_W−R_W=tr[T(b) M(W)].

The corresponding product for V is a cyclic shift, so these free-tip determinants agree. This gives all-frequency blindness for nonpalindromic U as well. Taking m=1, U=12 recovers X at κ=1 and Y at infinite stiffness. The §23 form has U=1 reverse(s) 2. This construction extends to arbitrary mass units, not just binary words.

### 26. Exactly half the modes stay fixed

For equal E on two arms of length n, disconnected modes occur twice at each of n simple positive roots (positive spring energy and tridiagonal recurrence). Each tip amplitude is nonzero. Exactly one linear combination at each double eigenvalue cancels the tip difference. These n modes remain fixed. In mass-normalized coordinates the remaining sector is a diagonal matrix of the n distinct roots plus κ times a rank-one matrix with every generating component nonzero. Its secular equation 1+κΣ c_i²/(λ_i−x)=0 has one root in each consecutive gap and one above the last. Each increases strictly with κ by differentiation. Thus precisely the odd-numbered modes are fixed in increasing order. The equal-end input excites only fixed modes since its disconnected projection at each root is orthogonal to the update vector by the zero rational cross-response. The stationary spectrum and the moving spectrum coexist in the same connected system.

### 27. Other blind springs

Enumerate binary arms at fixed ratio two, retain matches at −1 and −2 and compare all candidates by full coefficients. Nonempty pair counts at n=6,8,9,10,12,14,15,16 are respectively 1,2,2,6,21,28,24,66. All other lengths through 17 have none. No triples or false filter buckets. The cycle family first appears at six and misses the two nine-site pairs, e.g. 212212121 and 122212211. These yield an asymmetric 18-bead blind joint by §24. No even-length construction can directly give that odd arm.

### 28. Reversed module order for free tips

Join arbitrary orientations of a fixed nonempty U by single masses 2m, then append m. Reverse module order while keeping each orientation. The §18 matrix H at c=2−2mx has H₂₂=(1−mx)D−R, precisely the free-tip determinant after appending m. The two possible module orientations have common off-diagonals, so reversal preserves both diagonals by the closed-path argument. This extends the two-copy cycle law to the nine-site examples: 21,21,12 and 12,21,21 joined by 2 with final 1.

### 29. Where a single reversal stops

Every pair through 17 is related by §28 with m=1. The first duplicate description appears at 12, where module spacings 3 and 6 can give the same mate. At 18 there are 165 pairs and one class of four. Three pairwise comparisons lack a direct move. The quadruple is connected by successive moves but one two-member class is disconnected. Thus the first failure of move connectivity is 18.

### 30. A recursion that produces prime arm lengths

Let A,B be any equal-E arms of length n as in §24. Join their free tips with a unit spring to form X=A reverse(B) and denote the disconnected wall-side compliances by g_A,g_B. Then h_X=g_A−g_B by the equal diagonal correction. For any single positive mass c,

    X c A   and   reverse(X) c B

are equal-E arms of length 3n+1. Indeed the two Schur diagonals at c subtract R_X/D_X+g_A and L_X/D_X+g_B, which agree. The prefactors D_X E_A and D_X E_B agree too. This is a rational identity so extends through canceled poles. The same argument works with a rigid join replacing the two tip masses by their sum, producing length 3n. For binary arms with both tips 1, fusion stays binary. Starting with A=122211,B=212121, the rigid join generates the exceptional 18-site pair, and the ordinary join with c=1,2 gives two 19-site pairs. Distinct equal-E arms can thus occur at prime lengths. Appending these structures can be repeated, since the final tip is inherited.

## Fixed-end and free-tip census totals

### 31. Completion of both censuses

The §16 enumeration finished through 32. The fixed-end pair counts from 23 through 32 are 152,38,0,250,112,0,600,0,216,996. Only n=26 has an additional quadruple. The disconnected counts from 23 through 32 are 0,2,0,16,0,0,0,0,0,4. At 32 the four pairs are predicted by §22 and §25 with U=112 or 122 and separator 1 or 2. These produce four distinct pairs. To verify coverage without repeating the large census, it suffices to check these four belong to distinct disconnected classes (see §33). The largest enumeration counted 2,147,516,416 reflection representatives. At n=32 the first filter produced 243 surplus coefficient buckets, removed by exact checking.

### 32. Extended arm census

For each n=18…25 enumerate halves as for §16 but keep labelled ends. Necessary conditions are the count of twos (leading coefficient) and Σ i w_i from the linear coefficient −Σ i w_i, since the static inverse has diagonal i counted from the wall. At −1 the free end starts its recurrence with 1+w instead of 2+w. Compare all surviving candidates by full coefficients. The log fields are length, size counts, surplus filter buckets, number disconnected under §28, examples and sample classes. Pair counts are 165,2,294,112,496,0,1311,76. Quadruple counts are 1 at 18, 4 at 24, zero otherwise. Disconnected counts are 1,2,0,0,0,0,2,4. The large number of surplus buckets (101147 at 25) made the final coefficient checks more expensive. §30 with opposite 8-site arms from §25 supplies the new 24/25 exceptions.

### 33. Which families overlap?

An initial coverage test assumed every §30 construction with c=1 or 2 lies outside §28. This failed on the rigid 18-site case c=2. Separating coefficient equality from connectivity recovers all 18 equalities for U=12,112,122 with two choices each in three constructions. All six fixed-end pairs and all six ordinary free joins are outside the earlier moves. The three rigid c=1 pairs are outside, the three rigid c=2 pairs are connected. Indeed for the rigid join with c=2, writing P=U and Q=reverse(U), the free arms read P Q Q P P Q and Q P P Q Q P with 2 between modules and 1 appended. These lists reverse one another. Thus the overlap holds in general. Together with §17 and §18 every exceptional class in these finite censuses now has a construction.

## What endpoint information adds

[Gladwell, On isospectral spring-mass systems](https://doi.org/10.1088/0266-5611/11/3/007) treats constructions for isospectral in-line systems. Here the prescribed binary alphabet restricts the coordinates available for such constructions. Retaining a labelled endpoint changes the inverse problem even when the natural frequencies coincide. The blind-spring criterion identifies an additional independent choice, the symmetry of the applied drive.
