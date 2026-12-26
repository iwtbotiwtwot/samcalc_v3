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
