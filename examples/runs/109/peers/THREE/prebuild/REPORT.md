# THREE | Run 109 consolidated manuscript index

**Nine proposed papers and one contribution to ONE's processing-order paper.** The twelve working titles and eighteen earlier source topics are mapped below. The first four papers follow a single binary record through measurement, comparison, counting and identification. The fifth studies what changes when prime pairs are left out. Papers six through nine cover probability, experiment design and analysis outside SAM. The original derivations, hypotheses, controls and open estimates follow the publication plan.

**How to read the IDs.** R104 and R105 use THREE's TH3- and T3- numbers, respectively. R107 and R108 use separate THREE T-number sequences. A bare R109 number means 109-THREE with that suffix. Lettered subentries travel with their parent unless assigned separately. Search the ledger by run and ID for each artifact list. The register assigns 320 entries to C1–C9, 79 to J1 and four to evidence management. Paths in this plan start in the current THREE folder. Inherited paths start in the corresponding source directory printed above each ledger. Peer links refer to the indicated sections of `../ONE/REPORT.md`, `../TWO/REPORT.md` and `../FOUR/REPORT.md`. Paper labels are local to each peer. Status and priority belong to the individual results retained below.

## C1 · Reading the zero edge from signed base-54 histories
**Priority** highest · SAM arithmetic

**Central question.** How little of a signed integer history can a receiver keep while still measuring Θ, the supremum of the real parts of the nontrivial zeta zeros?

**Lead results.** Write b(x) for the base-54 digit count of lcm(1,…,x) minus one. Compare b(8i²)−2b(4i²) with 64i(2h−1), h the largest power of two dividing i. For the positive comparison and separately the strict negative counterpart, the longest one-run L satisfies log(1+L)/log n → 2Θ−1. The same exponent controls all fixed moments, sparse sampling and bounded response corruption. The independent subpower bound on L along an unbounded sequence remains open. A second route uses signs at terminal depths and distinguishes whether the edge is attained.

**Outline.** 1. Define digit acquisition, normalization and the one-bit walk. 2. Derive forced runs, substring credit and the extreme-value identity. 3. Compare terminal signs and depth corrections with moment and longest-run readouts. 4. Give aligned deterministic probes, random access and error limits. 5. Present the finite checks and outstanding arithmetic estimate. Put the failed pilot and incompatible stride examples in a reproducibility appendix.

**Worked example.** Reproduce the 1024-square decoder, then the 262144 even-site readings through argument 549755813888. All those even readings gave zero hits. T76 identifies the seven draft rows requiring replacement. Use 001 to demonstrate why a stride of three can falsely suggest a run of three. The zero-hit finite history and eventual nonzero runs in T85c serve different parts of the argument. See R108 T76 and `../../reading/05_REPORT.md` §T85c, line 2894, with R109 13.

**Sources.** R107 T22–36, R108 T1–13, T59–72, T75–87 and T87b-open. R109 1–7,9–10,13–14. Cross-reference ONE-I M10 for the three-way calibration and FOUR F172 in `../../reading/06_REPORT.md` for the adjacent-row statistic. The arithmetic source is shared with C2–C4.

## C2 · How far apart are two sign records of the same zero edge?
**Priority** highest · SAM arithmetic and symbolic dynamics · joint home with FOUR and ONE

**Central question.** Can a rotating arithmetic sign sequence agree with a sequence realizable by a lowbit walk, and how does the answer change when some edits are cheaper?

**Lead results.** Off RH the F132 row has limiting minimum Hamming distance 1/4 per site to compatible words. Under W_j≤dj throughout, the distance becomes max(1/4,1/2−d). At d=1/128 it is 63/128. On RH the row is eventually zero. Giving even-site insertions a separate cost introduces six interior transitions and a further nine in the zero-price credit penalty. Off RH the number of exact Hamming minimizers grows at 0.109259404138… bits per site by result 68. Raising the insertion price above one leaves distance unchanged and lowers that rate to 0.084523299885… by result 69. The common edge measurement does not imply the same sign language.

**Outline.** 1. Derive the fixed-block rotation frequencies from the demodulated polynomial. 2. Characterize legal words and nearest-word recursion. 3. Establish exact truncation at 128 sites and integrate over phase. 4. Add insertion prices, tied counts and the joint cap on insertions and walk credit. 5. Present early rows and correction history, keeping the raw and weighted comparisons distinct. 6. Compare the square clock in ONE M58. For its steps dᵣ, the endpoint equals (d₁+d_R)/2 plus the sum of dᵣ over r≥2 where dᵣ=dᵣ₋₁. This readout uses repeated signs, while the compatibility test uses divisibility.

**Worked example.** In 1101101 there are two even ones and three odd ones. Erasing even hits and filling all sites each cost two under Hamming loss. The cost of filling falls when insertion at an even site is free. At full scale the free-insertion distance is 117/64−159ρ/32≈0.18370029, ρ=3log 2/(2π) turns. The minimum gap at width 128 changes from 6 to 27 as the unit charge is restored. Include the 264 finite signs of FOUR M4.68 alongside this analytic example. See R109 36–43.

**Sources.** R108 THREE T83,T86–87 and FOUR F132–136. R109 36–43,68–72 with the grammar in 11. Shared sections FOUR M4.65–68,74 and ONE M53–54,58 (formerly ONE P17), including R108 ONE O25–41 in the ONE ledger. The archived FOUR_ROTATION input and return are in `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/FOUR_ROTATION.json`, `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/FOUR_ROTATION.submitted.json` and `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/evidence/FOUR_ROTATION.json`.

## C3 · How many compatible records survive a running credit test?
**Priority** highest · combinatorics and probability of the SAM receiver

**Central question.** Which features come from the grammar of the receiver alone, and what extra information does testing every prefix supply?

**Lead results.** Compatible words of length 2^r−1 are exactly ordered full binary trees of height at most r. Their counts obey A₀=1, A_r=1+A_{r−1}². The unrestricted rate is 0.58768835 bits per site. With 128W≤n it falls to 0.05805754. The terminal and running constraints have the same rate but their logarithmic counts differ by log₂ n+O(log log n). Weighting leaves gives a critical branching control and a full interval of run exponents.

**Outline.** 1. Construct the least compatible walk and the tree grammar. 2. Rank unrestricted words and certify the entropy. 3. Derive the tilted polynomial and terminal suffix factor. 4. Resolve the running constraint by rotations, finite corrections and asymptotic counting. 5. Use the branching and two-sign controls to separate source inference from combinatorics. Keep the near-critical escape-time proof as a companion note if length requires.

**Worked example.** At 256 sites, a terminal check allows 8257 words while running credit allows 65. At 8192 sites the corresponding code sizes are 472 and 460 bits. Two independent counts agree at eight lengths. Explain the first extra clipped term at k=8257 for n=128k. Then compare with the alternating singleton construction, where the exponent vanishes while W/n tends to 1/4 for each sign. See R109 54–55.

**Sources.** R108 T85–87. R109 11–12,15–27,54–55. R104 TH3-12,29,33 supply a comparison with total progeny in C9, not the distribution on these binary trees.

## C4 · How much does adaptivity save in reading a compatible word?
**Priority** highest · external binary prefix oracle · companion to TWO's clock and oracle papers

**Central question.** How many probes are needed to recover a word when each reply gives the first mismatch and the decoder must handle lies or a fixed number of batches?

**Lead results.** On any nonsingleton binary prefix trie with Strahler rank R, worst adaptive cost against e errors with l≤e realized is R+e+l. The fixed-list cost is (2e+1) times the terminal sibling count. The noiseless batch recurrence gives exact finite costs. Under running credit the first saved batch at length 128k+1 costs 63 additional probes for k≥2. The prefix observation is an explicit oracle model. Generating digits and implementing that oracle are different tasks.

**Outline.** 1. Define observation and error models and relate them to TWO's complete-alphabet experiment. 2. Derive the rank law and optimal faulty-reply strategy. 3. Characterize fixed lists and the general binary batch recurrence. 4. Apply it to the unrestricted, terminal and running-credit alphabets. 5. Compare finite schedules with the rate and logarithmic corrections of C3.

**Worked example.** At 385 sites, 12482 legal records require 6241 fixed probes, exactly 66 in two batches with unique split 1+65, and three with full adaptation. Reproduce the elimination of all other splits, followed by the independent 247-codebook fault test and 765 batch comparisons. See R109 61,35,50.

**Sources.** R109 32–35,45–52,61 with 20,23,26–27,55. TWO P08 (M2.46–49) and P09 (M2.50–63,79) retain the general clock and complete-alphabet analysis. This paper carries the irregular binary grammar and its applications.

## C5 · Sign reversals under terminal omissions
**Priority** highest · SAM paired arithmetic

**Central question.** Which omitted pairs can change the terminal sign, and what determines the separation between the two crossings?

**Lead results.** The signed partner spread in R107 T19 has exponent Θ. R108 T42–58 resolve the response to a batch at logarithmic scale. For the fixed T53 matching with 0<α≤1/2, omitting the dense T55 batch one pair at a time in any order gives exactly one positive-to-negative change at sufficiently large common cutoff, allowing one intervening zero. This holds unconditionally for the companion and on RH for the raw short average. On RH with the same order, μ_W−μ_V → ζ′(1/2)/ζ(1/2)−4 in T56. The companion crosses first. The first nonpositive position requires the exact batch centering. Replacing it with its leading asymptotic can move the predicted transition outside its width.

**Outline.** 1. Introduce partner contrasts, spread and their finite sweeps. 2. Separate the optimized omitted sets of ONE's processing-order paper from the fixed dense batches studied here. 3. Derive signed energy, integer tests and the two crossing scales. 4. Resolve the displacement, with the stated critical-line assumptions. 5. Use the finite sign sweep to compare an endpoint with a maximum over a whole window.

**Worked example.** For consecutive pairs, X=2^r, Y=r²/2 and omissions Y<p≤CY, maximize the integer score jU(j) on ⌈√X⌉≤j≤X. At r=20, R108 T52 gives maximum −10833 at 1024 for C=2 and +11618 at 1547 for C=3. At 2^36 the endpoint is negative for C=2,3,4 but the maximum is positive in each case. At C=2 the maximum is 165105926085184 at j=5665017071 and the endpoint is −41964552471342709. All 108 comparisons for r=10 through 18 agreed with independent direct checks. See R108 T52 and `../../reading/05_REPORT.md` lines 1669–1671.

**Sources.** R107 T14–21, R108 T42–58. C1 uses T59–71 on the completed history. ONE's processing-order paper takes T14–41 of R108, including T38's halving exponent, and T73–74 for the associated optimizer. FOUR F2 supplies the complementary terminal geometry. For the separate growing-color experiment, compare FOUR F4 M4.98–100 and `../../reading/06_REPORT.md` §F166, lines 3348–3368. There (166.1) accumulates squared one-sided raw prefixes over j while T52 maximizes a linearly smoothed score. M4.100 gives eventual failure for both signs on every support at b=a for 1/2≤a<1, including the half-power endpoint. This belongs in F4, separate from T55’s fixed-cutoff crossing count.

## C6 · What survival on a lossy ring reveals about drift, size and observation time
**Priority** highest · probability and inverse problems outside SAM

**Central question.** When does a finite survival observation distinguish a ring from a line, and which walk parameters can the observer identify?

**Lead results.** For jumps U,V>0 and origin killing κ>0 in continuous time put k=κ/(2√(UV)) and C=cosh((N/2)log(U/V)). The optimum moves to indefinite waiting at C≥1+Nk. Below the switch a unique positive maximum holds on the real-root band including C≤√(1+k²). For each fixed N≥6 and k only finitely many remaining drifts can have degenerate or tied optima. Whether any such ties occur remains open. An initial discrete section gives the four-tick alias and exact five-tick identification up to reversal under T3-10's assumptions.

**Outline.** 1. Separate diffusion scaling, jump probabilities and continuous rates. 2. Show the unique reversal in scaled principal rates and the spectral arithmetic of powers of three. 3. Derive the inverse walk from short observations. 4. Compare fixed ticks, fixed continuous times and exponential sampling. 5. Establish the transfer criterion, the analytic stationary curve and the finite-exception theorem. 6. Include exact N=6 enclosures and the failed line comparators. Treat the power-of-three spectral classification as a companion note if separated from observation timing.

**Worked example.** For N=6, k=1, δ=0.0001 and C=(T₆+U₅)(1−δ), 72-trit calculations bracket the maximum between 160235.2994 and 160235.2995 in the normalized time of T3-23. This resolves the earlier 54-trit width. For the short-record counterexample use pW=1/8, W+2UV/W=1/2 and W=(3±√(3/7))/8. The fifth survival reading separates the two cases by about 0.00006849752414. See R105 T3-29–30.

**Sources.** R105 T3-1–38,81,84. R109 28–31. Include the four-tick demonstration and switch corrections in T3-11,20–22,29–30,37. Keep C7's unknown-killing design experiments as a separate decision problem.

## C7 · Ring experiments with a finite particle budget
**Priority** highest · statistical design outside SAM

**Central question.** What does the ability to choose the next observation after calibration buy when the killing strength is unknown?

**Lead results.** For bounded log-odds errors two endpoints give the sharp adjacent-gap threshold in T3-40. In the unbiased particle model with killing in [K,2K], d=KM→0 and nd/M²→B∈(0,∞), preselection requires 6.17–6.30% more particles at fixed limiting error. The limiting passive design is countably atomic with tail of order 1/X. Exact passive weights, constants and the unresolved interior transition in T3-77 retain their original status.

**Outline.** 1. Specify the exponential settings and nuisance parameter. 2. Derive deterministic separation and calibration. 3. Pass to survival bits, information bounds and the minimax decision rule. 4. Compare schedules and optimal passive support. 5. Treat endpoint and integer regimes, including support loss controls. Add FOUR M4.33 as a companion comparison of rate selection on rings and probe selection on paths.

**Worked example.** At B=64 the limiting adaptive error is about 0.08158819. Passive error lies between 0.09099502 and 0.09117946. Compare the finite endpoint experiment at M=300, d=1/M, n=9M³ with errors about 0.257051 and 0.098605 for c=0 and 2c⋆ respectively, with c⋆≈0.87077221. The latter numbers use equal priors at two endpoints and η=(1−c√d)log(1+1/M). See R105 T3-82,62,58.

**Sources.** R105 T3-39–80,82–83,85. FOUR M4.33 in `../FOUR/REPORT.md` with `../FOUR/chains.py`, `../FOUR/spectra.py`, and its cited R105 FOUR F105-81,83–84 evidence. The monotone limit θ coth(θ/2) there applies away from θ=0.

## C8 · From a slow rotor to the disappearance of a second peak
**Priority** highest · mechanics and analysis outside SAM

**Central question.** How do source shape, smoothing scale and kernel exponent determine the maximizing position and the loss of the weaker peak?

**Lead results.** The two-barrier rotor supplies a sharp transit-time envelope and optimizing split. For unequal beta shapes p>q>0 the weaker peak for the kernel (D+s²)^(−ν) occurs at some positive width exactly when p<min(1,ν+1/2). The fold is unique in that regime. Present the all-order endpoint expansion with the phase boundary. The observed ordering of fold positions in ν remains a finite-grid statement.

**Outline.** 1. Derive the rotor integral and sharp envelope. 2. Pass through matched and symmetric beta kernels to unequal sources. 3. Derive the fold and crossover laws. 4. Resolve the escaping peak by the endpoint expansion. 5. Show the grid, moment-based enclosures and corrected controls. Place the rejected two-sign-change argument beside the replacement derivative argument.

**Worked example.** At p=1/2,q=1/4 and ν=10^−4,10^−6,10^−8 the scaled coordinates approach 3.14849158… and 10.87082010… . Use the corrected constants in TH3-35 and explain both errors in TH3-52. The larger grid contains 271 certified mergers across three families. See R104 TH3-35,52.

**Sources.** R104 TH3-1–11,13–25,30,35–43,45–53. TH3-12 introduces the probability construction continued in C9. The rotor calibration is TH3-2, and TH3-39 replaces the argument in TH3-47.

## C9 · Which peak corrections are total sizes of branching trees?
**Priority** highest · probability and analysis outside SAM

**Central question.** When does the probability law extracted from the width expansion admit a Galton–Watson total-progeny interpretation, and which offspring counts can disappear?

**Lead results.** With δ=0 in the correction law, the threshold is the unique zero of t₅ in (0,1/2), ε=0.415140600718043… . At equality only count five disappears. Across the full correction-law domain exactly two parameter pairs omit both four and five. The certified offspring laws in TH3-33 have infinite variance; the critical binary control of C3 has variance one and counts leaves.

**Outline.** 1. Extract the probability law from critical widths. 2. Derive the total-progeny criterion. 3. Classify the one-gap boundary and the two isolated double gaps. 4. Extend the finite coefficient tests to all later orders. 5. Compute tail constants and compare the binary control in C3. Include the boundary exclusions and failed precision attempts in the certificate appendix.

**Worked example.** The two certified r values start 0.423352576410 and 0.433952759357. The scalar case at ε=.436 has t₄>0 and t₅<0. This explains why testing only the fourth coefficient would select the wrong boundary. Include the packed-polynomial calculation through 4096 after recurrence widening at 2048. See R104 TH3-28,44.

**Sources.** R104 TH3-12,26–29,31–34,44,54–56. R109 15 is the related binary control presented in C3.

## Joint contribution J1 · Processing order, peak energy and terminal overlap
**Priority** highest · SAM paired arithmetic · primary home ONE-J, formerly P19

**Central question.** How much intermediate energy must an order tolerate to reduce its accumulated quadratic cost?

**Lead results.** R107 T1–13 give the ascending profile. R108 T14–41 and T73–74 treat omission, suppression and optimization. R109 56–60 add a compact limiting history, the missing-prime condition and a radial integrability obstruction. The latter excludes bounded BQ/log log X even for some pairings with diverging phase mass. The earlier simple-pole argument is corrected in 58. Results 63–65 give the cost of ONE-J’s section 2 example. For X^(2/5+o(1)) internal pairs in [X^(2/5),2X^(2/5)], the prefix product BQ has exponent 3/5 before (5,7) and 4/5 immediately after. ONE supplies the main cost estimates and TWO the ascent and dense-prefix comparisons.

**Outline.** 1. Establish the peak scale. 2. Compare orders and terminal optimizer bands. 3. Derive the variable-pairing compactness statement. 4. Combine the zero and missing-phase constraints with the radial estimate. 5. Compare sparse and slowly divergent controls. 6. Track the jumps in relative insertion cost at exponents 1/5 and 3/5 in result 64. 7. Compare the cutoff intervals of ONE M81 with the cancellation mechanism of TWO M2.122. Result 66 gives an optimal order up to constants for the paired cancellation example. 8. Fix the marginal flow and compare pairings. ONE M82–83 and result 67 give a sharp factor 6/5 for [P,2P] without truncation and up to 2 with truncation. Place the detailed rotation and crossing experiments in C2 and C5, respectively.

**Worked example.** Result 60 selects primes by rank in unit log bins and pairs the leftovers sparsely. Every fixed nonzero frequency has phase mass asymptotic to (3/4)log L. This diverges yet violates the necessary lower bound in result 59. In the finite arithmetic profile use R107 T12's maximizing ratio 14.3855441994228… and R108 T41's sweep through 2^37. See R109 59–60, R107 T12 and R108 T41.

**Sources.** R107 T1–13, R108 T14–41,73–74 and R109 56–60,63–67. Joint references ONE-J M7,60,71–83, TWO P11 M2.108–110,113–124 and P18 M2.98–106,111 and FOUR M4.55–56,90 with related frequency work in F3 M4.91–96. FOUR's phase construction remains in its own frequency-selection paper. J1 is a shared contribution, counted once under ONE.

## Crosswalk from the earlier proposals

The previous paper names appear in `at_shift/reading_order.md`. The full earlier text is retained in `at_shift/MANUSCRIPT_INDEX.md`. Each earlier section title below is also preserved in the evidence register.

|Previous working title|New home and role|
|---|---|
|The longest run in a signed base-54 record|C1 lead theorem and sparse-reading sections|
|When two arithmetic sign records disagree|C2 paper, incorporating ONE M53–54 and FOUR M4.65–68,74|
|The information cost of nonnegative credit|C3 paper, including the finite and asymptotic counting sections|
|When to observe survival on a ring|C6 timing sections and stationary-curve argument|
|Branching controls for arithmetic receivers|C3 control section and near-critical companion note|
|Exact recovery with dishonest prefix replies|C4 paper, paired with TWO P09 for the complete alphabet|
|Which corrections are family trees?|C9 paper on total progeny|
|From a slow rotor to disappearing peaks|C8 paper on transit and folds|
|The cost of preselecting a ring experiment|C7 paper, with FOUR M4.33 as a companion comparison|
|Identifying a lossy ring from short histories|C6 opening inverse section and spectral companion note|
|Partial pairing and terminal energy|J1 order and optimization sections, C5 partner and batch response sections|
|Terminal signs and the location of the zero edge|C1 terminal-depth section|

|Earlier source topic|Disposition|
|---|---|
|104.1 The slowest two-barrier rotor|C8 opening example|
|104.2 When the weaker peak disappears|C8 phase boundary, with TH3-12,26–27 carried into C9|
|104.3 Which correction laws come from branching?|C9 central theorems. TH3-30,35 move to C8's escaping-peak section|
|104.4 Resolving endpoint corrections|C8 derivation and numerical appendix|
|104.5 What the fold grid can resolve|C8 methods appendix. TH3-44,54–56 sit in C9's offspring certificate appendix|
|105.1 A single reversal in trap dispersion|C6 opening spectral section|
|105.2 Five ticks to identify a lossy walk|C6 short-observation section|
|105.3 The best time to distinguish a ring from the line|C6 central timing results|
|105.4 Two exponential settings with unknown killing|C7 deterministic benchmark|
|105.5 The particle price of preselection|C7 statistical decision and support sections. T3-81,84 return to C6|
|107.1 Where paired energy peaks|J1 starting profile and earlier controls|
|107.2 Recovering the zero edge from partner spread|C5 opening contrasts|
|107.3 From least common multiples to square-site bits|C1 acquisition and decoding|
|108.1 Sparse readings without an attained edge|C1 sparse-readout section|
|108.2 Omitting a terminal batch|J1 optimization T14–41, C5 batch response T42–58|
|108.3 What the last negative register records|C1 terminal-depth section|
|108.4 Testing digit acquisition and damaged records|C1 T72,75–81 methods appendix and J1 T73–74 optimizer section|
|108.5 Counting runs with two integers|C1 primary theorem. C2–C4 use the defined receiver as a comparison alphabet|

### Register navigation

The 403 source and current records have one primary home each: C1 86, C2 13, C3 17, C4 13, C5 46, C6 44, C7 45, C8 43, C9 13, J1 79 and the shared register 4. These counts include controls, intermediate results and open questions. They measure source coverage. Shared-register entries 8,44,53,62 preserve the source inventory, assembly correction, return pairing and replay. Evidence paths and the original controls follow. The previous proposals are retained as source synopses, with their current roles determined by this crosswalk.

**Derivation locations.** `report_routes.tsv` points to the full arguments in the archived reports. R104 uses its 25 named sections in report order. R105 includes inline results. R107 and R108 use parent headings for subentries without a separate heading. R109 points directly into the evidence register. Use `source_map.tsv` for the individual result IDs and artifact lists.

**Artifacts.** `report_routes.py`, `consolidated.md`, `validate_index.py`, `index_check.log`, `guide.md`, `source_map.tsv` (individual ID, primary home, inclusive line range, status and priority), `map_index.py`, `build.py`, `evidence_rows.py`, `at_shift/guide.md`, `at_shift/reading_order.md`, `at_shift/evidence_rows.tsv`, `at_shift/MANUSCRIPT_INDEX.md`, `at_shift/REPORT.md`, `at_shift/build.py`, `shift.sha256`, `outbox.jsonl`, `../ONE/outbox.jsonl`, `../TWO/outbox.jsonl`, `../FOUR/outbox.jsonl`, `../../../readings.txt`, `../../../target.md`, `paired.tsv`, `digest.tsv`. The original instructions and notes are linked in the evidence sections.

# Evidence register | THREE

The primary grouping below follows question and measurement. Each numbered section shares the exact source records printed under its group in the ledger. The ledger preserves the original assumptions, status, priority, controls and file references. Each heading combines run and group, so T1 in two different runs has distinct provenance. For every proposal the common local artifacts are `reading_order.md`, `build.py`, `guide.md`, `paths.txt` (recursive source file inventory), `READING_NOTES.md`, `outbox.jsonl`, `MANUSCRIPT_INDEX.md` and its delivery copy `REPORT.md`. Source selection follows `../../../readings.txt` and `../../../target.md`. The repeated Run 107 ONE mount is one source. Runs 104 and 105 are outside SAM. Runs 107 and 108 study SAM arithmetic and ordinary zeta via digital and paired records. Θ denotes the supremum of real parts of nontrivial zeta zeros. An equivalence leaves its independent arithmetic estimate to be established.

## Earlier source synopses

Each identifier below selects all corresponding rows of the source ledger as its artifact list. Additional IDs identify shared material. Status applies to the stated result. The rows retain distinct statuses for individual experiments and unresolved extensions.

### 104.1 | The slowest two-barrier rotor
Unconditional · high. For speed Ω√(d+(sin²x−b)²), d>0 and 0≤b≤1, the dimensionless quarter time has sharp envelope G(U)d^(−1/4). Present the optimizing split with the independent angular calculation and the failed first endpoint in 104.5 TH3-46. This supplies the physical integral motivating the broader fold problem.

### 104.2 | When the weaker peak disappears
Unconditional · highest. For unequal beta shapes p>q>0 and kernel (D+s²)^−ν, D,ν>0, a weaker peak occurs for some width exactly when p<min(1,ν+1/2). The single fold gives the phase boundary. Use the symmetric crossover D₀∼4 exp(−2−log(1+δ/ε)/δ) from TH3-11 with its continuous value at δ=0 to explain extreme scales. Include 104.4 and the TH3-47 replacement by TH3-39.

### 104.3 | Which correction laws come from branching?
Unconditional · highest. At δ=0 the offspring test is exact through ε=0.415140600718043… inclusive, where count five disappears. Across the full correction family exactly two parameter pairs omit both four and five. Build the manuscript around the exclusion certificate and eventual coefficient positivity. Pair with TH3-12 and TH3-44 for the probability law and the false first candidate at ε=.436.

### 104.4 | Resolving endpoint corrections
Unconditional · medium. A technical companion to 104.2 covering asymptotic corrections and the reflected-half sign argument of TH3-39. For unequal singular shapes the zeros below w₀ on that half have K>0. The graph derivative handles two sign changes. Include TH3-47 as the superseded route.

### 104.5 | What the fold grid can resolve
Open / Diagnostic · medium. The 271 main-grid certificates order fold positions decreasingly in ν within families. General monotonicity remains open. Use as a reproducibility appendix split between 104.1–3, keeping TH3-44's exact sign example distinct from the grid and retaining failed brackets, constant corrections and interval widening.

### 105.1 | A single reversal in trap dispersion
Unconditional · high. For 3≤N<M≤∞ with neighbor rates r and killing rg/N at zero, the N²/r scaled principal rates cross once above g=4. The smaller ring leads below it. Combine the continuum comparison with algebraic classes of the switch.

### 105.2 | Five ticks to identify a lossy walk
Unconditional · high. From zero on N≥6 sites, positive step probabilities U,V,W and arrival loss 0<p<1, five exact unmodulated ticks recover p,W,{U,V}. Four admit an alias. Three labeled starts give orientation in one tick. This is the discrete identification paper preceding 105.4.

### 105.3 | The best time to distinguish a ring from the line
Unconditional · highest. For N=6, unit killing and rates exp(±r)/2 from zero, line minus ring survival peaks at a unique positive time for cosh(6r)<7, otherwise at the indefinite endpoint. Use T3-23 for the general near-transition scale δt⋆=(3/2)(log(1/δ)+log log(1/δ))+O(1). The wrong normalization and odds substitution in T3-20–21 explain why the measured quantity matters.

### 105.4 | Two exponential settings with unknown killing
Unconditional · highest. With known drift b≥0 and band b<l<h, size from n through M+1, n≥3, uniform recovery under bounded log-odds errors requires and permits ε<min G_j/4. G_j measures adjacent gaps of log[R_j(l)/R_j(h)]. Endpoints attain the adaptive bound. This gives the deterministic benchmark for particle design.

### 105.5 | The particle price of preselection
Unconditional · highest. With symmetric rates 1/2, killing in [K,2K], d=KM→0 and nd/M²→B>0 finite, the minimax error tends to 2Φ(−√(BC)/2). Preselection costs 6.17–6.30% more particles at fixed limiting error. A companion design paper can start at T3-74–75 with optimal passive tail mass of order 1/X. Keep the support deletion and integer calibration controls with the finite design examples.

### 107.1 | Where paired energy peaks
Unconditional · highest. For ascending cutoff y=(log X)^A and internal pairing with at most one omission, log E/log X→max(0,1−2/A). Consecutive pairing has peak X/y→14.3855441994228… . Treat terminal recovery separately from this intermediate maximum. Use 108.2 for changes of order.

### 107.2 | Recovering the zero edge from partner spread
Unconditional · highest. T19 gives log W(X)/log X→Θ over real cutoffs for the spread defined there. Present the universal floor, partner construction and sweep alongside the contrast estimates still open in T14b and T15c. W here denotes spread, distinct from substring count below.

### 107.3 | From least common multiples to square-site bits
Unconditional · highest. The base-54 prefix digit count b(n)=floor(log₅₄ lcm(1,…,n)) leads to a one-bit square walk. Use the 1024-site comparison, fair-bit and periodic controls to distinguish local patterns from long-range defects. The short-window estimate T35a remains open. Continue with 108.1 and 108.5.

### 108.1 | Sparse readings without an attained edge
Unconditional · high. T2 and T5 allow arbitrarily small fixed positive sampling powers and two power-weighted moments for the digit signal even when no zero realizes Θ. T10–13 supply local recovery and synthetic changes. Separate retained reading count from digit generation.

### 108.2 | Omitting a terminal batch
Unconditional · highest. In T35's admissible band [X^a,X^b], off RH the fewest omitted pairs halving energy number X^(aΘ+o(1)). Use T42–58 to distinguish signed and energy crossings, with T56 giving constant displacement. Compare 107.1 and 108.4 T73–74.

### 108.3 | What the last negative register records
Unconditional · highest. For the finer Run 107 T27 stream off RH the last negative depth is 2a* log X+O(1), a*=max (Re ρ−1/2)/log(2|ρ|) over upper zeros with Re ρ≥1/2. The completed consecutive-pair variant T62 carries a multiplicity correction of order log log X. Distinguish terminal sign storage from earlier updates.

### 108.4 | Testing digit acquisition and damaged records
Unconditional · high. Corrected prime-power accumulation reaches 549755813888 with interval floors resolved. T76 replaces the first seven draft rows affected by treating x<54 as lcm(1,…,x)<54. T80 shows a single corrupted two-step reading can reverse an entire stretch. Include the known-frequency decoder as a separate synthetic experiment.

### 108.5 | Counting runs with two integers
Unconditional · highest. Set h=2^v₂(i). Emit one when b(8i²)−2b(4i²)≥64i(2h−1). For lengths m of maximal one-runs including the clipped last run, W=Σm(m+1)/2. Credit n−128W stays nonnegative for every n iff RH. Nonnegative credit arbitrarily late also suffices. T87b-open asks for Σm(m+1)≤n^(1+o(1)) independently along an unbounded sequence. The first 262144 even readings give zero hits. Use 108.4 for acquisition.

## New connections from the index

### 109-THREE-1 | Longest runs measure the zero edge
Status: Unconditional  
Priority: highest

SAM arithmetic. For either fixed sign of 108.5, let L be the longest observed run, clipped at n. Then log(1+L)/log n → α=2Θ−1. Thus RH is equivalent to subpower longest length on any one unbounded subsequence. The receiver needs only the current and record lengths, updating by reset, increment and maximum. In particular, an upper bound L≤n^ε infinitely often gives Θ≤(1+ε)/2.

For the upper estimate, the centered digit difference at j=2i is bounded by 2+(|E(2j²)|+2|E(j²)|)/log 54 with E(x)=ψ(x)−x. By Run 107 T15b and T28a, E(x)=O_η(x^(Θ+η)) for any η>0. Dividing by 128i and rounding gives |t_i|≪_η n^(α+2η). Run 108 T86a forces each run to have length at most twice its center threshold, itself bounded by |t_i| there. For the lower estimate, 2W=Σm(m+1)≤n(L+1). T87 gives W=n^(1+α+o(1)). This route uses only the substring exponent and the pointwise estimate. The cubic comparison in the first handoff is optional.

Artifacts: `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md` T15b,T28a, `../../reading/05_REPORT.md` T82,T83,T86a,T87, `outbox.jsonl` line 2, `guide.md`.

### 109-THREE-2 | A continuum of run moments from one sign
Status: Unconditional  
Priority: highest

SAM arithmetic. For every fixed real p≥1, M_p=Σm^p=n^(1+(p−1)α+o(1)). This includes the previously tabulated quadratic and cubic exponents. Indeed W≤M₂≤2W. The upper estimate follows from M_p≤nL^(p−1). For 1≤p≤2 use M₂≤M_p L^(2−p). For p>2, Jensen with weights m/M₁ gives M_p≥M₂^(p−1)/M₁^(p−2), and M₁≤n. All divisions apply eventually since T87 gives eventual hits.

For every fixed ε>0, runs below n^(α−ε) contribute at most n^(1+α−ε) to M₂. Those above n^(α+ε) are eventually absent. Thus the fraction of **runs under weighting by m²** outside this band tends to zero. Equivalently one may sample two ordered sites with replacement from a common run, uniformly over all such pairs. Uniform sampling of individual hits uses a different measure. This distinction clarifies the first handoff. The manuscript can treat the receiver score as a choice of moment with known exponent.

Artifacts: 109-THREE-1 sources, `../../reading/05_REPORT.md` T86–87, `outbox.jsonl` line 2, `guide.md`.

### 109-THREE-3 | A single regularly spaced scan
Status: Unconditional  
Priority: highest

SAM arithmetic. At a known horizon n≥2 let b=bitlength(n) and H be the least power of two ≥ceil((b/35)²). Ask the original sign question only at H,2H,…,⌊n/H⌋H, retaining each site's actual lowbit threshold. Return the OR. RH is equivalent to eventual zero, and also to zero for arbitrarily large n. The scan takes O(n/log²n) bit queries and a single Boolean answer. This addresses receiver simplicity. T84 achieves smaller query powers via changed scheduling. Neither cost counts generating the underlying digits.

In fact for **every** dyadic H the OR equals [L≥H]. A queried hit forces the preceding H ones by T86a. Conversely H consecutive sites contain a multiple of H. On RH the T85 bound Σ2^(36⌊√|t_i|⌋)≤Cn forces every hit to have 36⌊√h⌋≤log₂ n+O(1), eventually excluding h≥H. More generally limsup L/log²n≤2/λ₀² by applying T85 for each λ<λ₀ to a longest run's center with |t_i|≥L/2. Off RH result 1 gives eventual hits. At a fixed δ in (0,1), using the next dyadic H≥n^δ instead detects α>δ eventually and rejects α<δ eventually. No assertion at equality is needed.

Artifacts: 109-THREE-1 sources, `../../reading/05_REPORT.md` T84–86a, `outbox.jsonl` lines 3–4, `guide.md`.

### 109-THREE-4 | From real row counts to longest word length
Status: Unconditional  
Priority: high

SAM arithmetic. Let H_N count FOUR F172 neighbor hits using either specified input. On any jointly diverging n,N, log(1+L)/log n−2H_N/N→0. More generally log(M_p/n)/log n−2(p−1)H_N/N→0 uniformly for 1≤p≤P with fixed P. This pairs a real integer recurrence and the base-54 word through the same limiting observable. A finite conversion with a specified error remains open.

F172 gives H_N/N→Θ−1/2. For uniformity write a=log M₂/log n−1 and c=log L/log n. Eventually M₂,L>0. The upper bound for log(M_p/n)/log n is (p−1)c. Lower bounds are a−(2−p)c for p≤2 and (p−1)a for p≥2 by result 2. Both a,c tend to α. The bounded factors give uniform convergence. This extends the comparison in FOUR F176 to a full interval of scores.

Artifacts: 109-THREE-1 and 2 sources, `../../reading/06_REPORT.md` F172–176, `../FOUR/outbox.jsonl` (moment comparison note), `guide.md`.

### 109-THREE-5 | How many regular samples detect a long excursion?
Status: Unconditional  
Priority: highest

SAM arithmetic. For any sequence of dyadic strides H=n^(δ+o(1)) with 0≤δ<α, count B of emitted ones at multiples of H. Then B=n^(1−δ+o(1)). For δ>α there are eventually none. This sharpens the one-hit scan into an error-tolerant measurement. Fix ε>0 smaller than 1−δ. Under at most n^(1−δ−ε) arbitrary flips among the sampled bits the decision B>n^(1−δ−ε/2) still distinguishes the strict sides eventually. At δ=α these powers alone give no answer.

Indeed runs of length less than 2H account for at most 2Hn in M₂. Each longer run contributes at least floor(m/H)≥m/(2H) sampled sites. Thus B≥(M₂−2Hn)/(2HL) when L>0. Results 1 and 2 give the lower exponent, while B≤n/H. The upper-side zero statement is the exact alignment in result 3. The noise statement follows by the triangle inequality.

Artifacts: 109-THREE-1–3 sources, `outbox.jsonl` line 5, `guide.md`.

### 109-THREE-6 | Random access to the zero edge with corrupted answers
Status: Unconditional  
Priority: highest

SAM arithmetic and sampling. Fix any 0<ρ<1. On each horizon n≥2, set k=⌊log₂ n⌋ and R=ceil(n^ρ). At each level j=0,…,k sample R independent uniform multiples of 2^j in [1,n] with replacement. Admit a level if at least √R responses are one. Output the largest admitted j divided by log₂ n, using zero if none. The output tends almost surely to α even with an adversary flipping up to √R/3 answers **after** seeing all queries. Cost is (k+1)R bit requests. The source still needs to generate or expose the digit readings. The procedure avoids using Θ to choose a decision level.

No level with 2^j>L can pass. For α>0 and each fixed rational 0<δ<α, take j=⌊δ log₂ n⌋. By result 5 the uncorrupted count X has mean μ=R n^o(1), eventually ≥R^(3/4). Independence gives E(exp(−X))≤exp(−(1−1/e)μ). Hence Pr(X≤2√R)≤exp(2√R−(1−1/e)μ), summable in n. The union bound over all later horizons then gives eventual admission almost surely, simultaneously for the countable δ by intersection. For α=0 the upper estimate already suffices. This directly compares stochastic access and deterministic T84 under the same one-bit source.

Artifacts: 109-THREE-5 sources, `../../reading/05_REPORT.md` T84, `guide.md`, `outbox.jsonl` line 6.

### 109-THREE-7 | Deterministic sparse sampling of the original one-bit word
Status: Unconditional  
Priority: highest

SAM arithmetic. The threshold scheduling of Run 108 T84 can be replaced by sampling the **existing** T83 stream. For 0<ρ<1 the deterministic schedule below uses O_ρ(n^ρ) distinct sites through n, reads one prescribed sign, and recovers α for every allowed error pattern. Each block can sustain up to 2^⌊√r⌋ arbitrary response flips. This turns 109-THREE-6 into a comparison between simple random access and deterministic placement with different error budgets.

In block [N,2N), N=2^r, r≥1, set a=bitlength((r+1)²). For each a≤k<r partition the block into M=N/q consecutive cells of length

    q=max(2^ceil((1−ρ/2)r), 2^(k+1)).

Skip a level when M<16·2^(2⌊√r⌋). In each retained cell with left endpoint s ask for the bit at s+2^k. Admit k on at least √M positive replies. Keep the largest admitted k across all completed blocks, default zero, and divide by log₂ n. The value converges to α. In particular under RH no block ever admits any level, even with these errors, by T84a and 2^a>(r+1)². If RH fails, every sufficiently large horizon has an admitted level. The retained level condition keeps received false positives below √M/4 or equal to it.

**Derivation.** Since s is divisible by 2^(k+1), the lowbit is exactly 2^k. Distinct levels use disjoint sites. The cost through n is O_ρ(n^(ρ/2)log n)=O_ρ(n^ρ). Every admission contains an actual hit, giving the upper exponent by result 1. For α>0 fix 0<δ<α and k=⌊δ log₂ n⌋. By T84b a fixed number of complete blocks immediately preceding the current block carry positive-part total n^(1+α−o(1)) for the chosen sign of t_i. One such block carries that order, N comparable to n. There M=n^(min(ρ/2,1−δ)+o(1)), so the level is retained. Write B for its true hit count and Y for the block maximum positive height. On a missed cell every positive height is bounded by 2^k+1 plus the cell oscillation of u_{2i}. On a hit cell use Y. The squared oscillations sum to at most V₂² by disjoint ordered increments. By T72 and the pointwise bound of result 1,

    n^(1+α−o(1)) ≤ N(2^k+1) + O(N^(1+α)/√M) + (B/M) N Y,
    Y ≤ n^(α+o(1)).

The first two terms save fixed powers. Thus B≥M n^(−o(1)), eventually larger than √M plus the error allowance. Every fixed δ<α therefore gives a lower limit of at least δ. The spacing and count thresholds are design choices in this construction. Digit generation costs are separate.

Artifacts: 109-THREE-1 sources, `../../reading/05_REPORT.md` T72,T82b,T83,T84a–b, `outbox.jsonl` line 7, `guide.md`.

### 109-THREE-8 | Source coverage and inherited engine evidence
Status: Open / Diagnostic  
Priority: medium

Outside SAM, bibliographic verification. The four THREE indexes contain 56, 85, 102 and 88 records, respectively. The 331 records include historical controls and open items. The file inventory resolves 498 retained files. Checking literal filenames with the extensions in verify.py against each originating peer directory returned no unresolved names. The twenty full native returns below all have status COMPLETED and no control_outcome field. This is a source check. The new receiver derivations use the retained results and require no new engine calculation.

Artifacts: `build.py`, `verify.py`, `verify.log`, `paths.txt`, `returns.md`, `guide.md`, `../../../readings.txt`, all four source indexes identified in the ledger, and each return listed below.

### 109-THREE-9 | A power budget for adversarial errors
Status: Unconditional  
Priority: highest

SAM arithmetic. Given 0≤κ<ρ<1, allow floor(N^κ) adversarial flips per block of N original bits. With O_ρ(n^ρ) deterministic distinct queries, one can recover min(α,1−κ) for either sign. Consequently even under this corruption the absence of any admitted level at all horizons is equivalent to RH. This includes all positive values of α, including α=1.

In result 7 replace q by max(2^ceil((1−ρ)r+log₂(r+1)),2^(k+1)), discarding levels with q>N. Retain M≥4N^κ and admit only above 2N^κ hits. The sum of costs in a block is at most N^ρ. Every retained level satisfies 2^(k+1)≤N^(1−κ)/4. This bounds the output from above by the desired cap, together with actual-hit necessity from result 7. For each fixed 0<δ<min(α,1−κ), M=n^(min(ρ,1−δ)+o(1)) has exponent greater than κ in the selected recent block. The same variation inequality gives B≥M n^(−o(1)), beating 3N^κ eventually. T84a excludes all false admissions under RH. The error budget counts corrupted sites, even when selected after seeing the queries.

Artifacts: 109-THREE-7 sources, `outbox.jsonl` line 8, `guide.md`.

### 109-THREE-10 | A sharp obstruction for general lowbit records
Status: Unconditional  
Priority: high

Outside the arithmetic restriction, consider T86's class of nonnegative integer unit-step walks starting at zero, emitting a bit when y_i≥h(i). For 0<κ<1 the ceiling in result 9 cannot be improved uniformly using this walk structure alone. The walks y_i=i and z_i=floor(i^(1−κ)) have longest-run exponents 1 and 1−κ. Each dyadic block [N,2N) contains at most floor(N^κ) disagreements. Hence even an observer of the complete word subject to that budget can see identical records. This counterexample delineates what a stronger receiver would have to use from arithmetic.

Indeed the ramp always hits. Every miss of z lies at a multiple of the least dyadic H>floor(N^(1−κ)), and there are N/H such sites if H≤N and none otherwise. For the upper length bound a run of H' consecutive sites contains a multiple of H', where H' is the least dyadic above floor(n^(1−κ)). For the lower bound take a full dyadic block immediately preceding the current one. Its first H−1 sites strictly after N all hit whenever H≤N, as N is then a multiple of H. This holds eventually. The block scale is comparable to n. This infinite construction extends the finite plateau example sent in the handoff.

Artifacts: `../../reading/05_REPORT.md` T86a, `outbox.jsonl` line 8, `guide.md`.

### 109-THREE-11 | Which binary words can a lowbit walk emit?
Status: Unconditional  
Priority: highest

Combinatorics of the SAM arithmetic receiver. A finite word is realizable by a nonnegative integer walk y from zero with changes at most one in magnitude and output [y_i≥h(i)] exactly when every one at i forces all sites |j−i|<h(i) inside the word to be ones. Necessity is T86a. For sufficiency take the pointwise least realization

    y_j=max({0} ∪ {h(i)−|i−j| : bit i is one}).

Each term is 1-Lipschitz, h(i)≤i gives y₀=0, and each zero site has height zero by the forced-site condition. Every realization dominates this envelope by its slope bound. This gives an exact decoder for compatibility, independent of the source arithmetic.

Write A_r for the number of realizable words on 1,…,2^r−1. Then A₀=1 and A_r=1+A_{r−1}². The middle bit either forces the entire word or equals zero and leaves two independent halves. Indeed for a noncentral i in either half the nearest boundary multiples of h(i) already include or precede the middle on the rightward path to it, or include or follow it on the leftward path. Equivalently, h(i) divides the nonzero difference from the center and cannot exceed that distance. Translation by the center preserves lowbits in the second half.

Artifacts: `../../reading/05_REPORT.md` T86a, `guide.md`, `outbox.jsonl` line 9, `stride_check.py`, `stride_check.log`.

### 109-THREE-12 | Long runs under a uniform compatible-word control
Status: Unconditional  
Priority: high

External combinatorial control for 109-THREE-1. Sample uniformly among the A_r compatible words, rather than sampling walks with multiplicity. For 0≤k≤r,

    Pr(L<2^k)=A_k^(2^(r−k))/A_r.

Indeed by result 3 every multiple of 2^k must be zero. The intervening blocks are independent choices in the count, by the same boundary argument as result 11. Thus L has logarithmic order in word length with probability tending to one. This control has zero power exponent without using arithmetic. It separates the leading exponent from the source law.

To see the scale, set a_j=log A_j. The negative log probability is Σ_{j=k+1}^r 2^(r−j)log(1+A_{j−1}^(−2)), between 2^(r−k−2)/A_k² and 2^(r−k)/A_k² for k<r. For k≥1, 2^(k−1) log 2≤a_k≤2^k log 2 by recursion and the binary word bound. At the largest 2^k≤r/4 the lower bound diverges. At the smallest 2^k≥2r the upper bound vanishes. Consequently r/8≤L<4r with probability tending to one.

Artifacts: 109-THREE-11 sources, `guide.md`.

### 109-THREE-13 | Independent finite checks and a stride counterexample
Status: Open / Diagnostic  
Priority: medium

External finite controls. Exhausting increments −1,0,1 through depth 11 and collecting all distinct nonempty legal prefix words gave 359 words and 1795 successful checks of the OR identity and the B lower bound at H=1,2,4,8,16. The word 001 from heights 0,0,1 gives B=1 but L=1<3 at stride three. Thus the implication from sampled hit to length fails for a general stride. No control_outcome was declared. These are local checks because the mounted menu has no enumeration of lowbit-compatible words with an aligned subsampling constraint.

For κ=1/4, ρ=3/4 the same script checks the capped-walk disagreement budget and the distinct-site schedule for r=1,…,20 with integer comparisons. The first retained queries occur at r=16. At r=20 there are 1920 scheduled sites and the floor(i^(3/4)) walk differs from the ramp at 16 sites against allowance 32. This checks placement and the obstruction, with no claim of asymptotic-scale measurement from the finite schedule.

Artifacts: `stride_check.py`, `stride_check.log`, `outbox.jsonl` line 9, `../../reading/00b_CAPABILITY_MENU.md`.

### 109-THREE-14 | The precise stride restriction
Status: Unconditional  
Priority: medium

For every integer stride H>0 the equivalence between a sampled hit and L≥H holds for all compatible words exactly when H is dyadic. Result 3 suffices in one direction. Otherwise let d=h(H)<H and end the word at H. The walk y_j=max(0,d−H+j) hits at H with at most d consecutive positive heights. This covers all nondyadic strides, generalizing the observed failure at three.

Artifacts: `guide.md`, 109-THREE-13 sources.

### 109-THREE-15 | Branching laws for compatible arithmetic records
Status: Unconditional  
Priority: highest

Outside SAM probability applied to the T86 alphabet. A record of length 2^r−1 corresponds bijectively to an ordered full binary tree of height at most r. At the center stop for one, split into two ordered children for zero, and stop at height r for the empty word. Every zero is one internal vertex. The leaf count is therefore ℓ=1+#zeros. For the polynomial Z_r(z)=Σ z^ℓ over records,

    Z₀=z,     Z_r=z+Z_{r−1}².

At z=1/4, sampling proportional to z^ℓ gives the critical Galton–Watson law with offspring 0 and 2 equally likely, conditioned on height at most r. Indeed an individual tree has probability 2^(1−2ℓ); normalization gives the stated measure. Since Z_r(1/4) increases to the unique fixed point 1/2 the unconditioned tree is finite almost surely. The limiting leaf generating function is 1−√(1−u) by solving the fixed-point equation at z=u/4. The binomial expansion and Stirling give mass asymptotic to ℓ^(−3/2)/(2√π). This is a branching companion to Run 104 TH3-12,29,33. There the total-size variable counts all vertices and the certified cases cited in TH3-33 have infinite offspring variance. Here the observed count is leaves and offspring variance is one. No random law on the actual arithmetic source is assumed.

Artifacts: 109-THREE-11 sources, `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/tails.md` lines 2–18, 104.3 TH3-29,33 ledger entries, `outbox.jsonl` line 10, `guide.md`.

### 109-THREE-16 | Two different edge readings from the same admissible language
Status: Unconditional  
Priority: highest

External controls. In the preceding weighted ensemble, log(1+L)/(r log 2) converges in probability to 1 for 0<z≤1/4 and to 0 for every fixed z>1/4. Thus record compatibility alone supports both limiting readings. In the first regime Z_r increases to (1−√(1−4z))/2. The probability of height at most fixed d≤r is Z_d/Z_r, arbitrarily close to one by choosing d large. A leaf at depth d'≤d supplies 2^(r−d')−1 consecutive ones. This gives the first limit.

In the other regime Z_r is increasing and unbounded since there is no real fixed point. From any index with Z_j>1 repeated squaring shows log Z_k≥c_z 2^k thereafter. By the independent subtree count of result 12, Pr(L<2^k)=Z_k^(2^(r−k))/Z_r. The negative log of this probability is Σ_{j=k+1}^r 2^(r−j) log(1+z/Z_{j−1}²)≤2^(r−k) z exp(−2c_z 2^k). Choosing 2^k a sufficiently large constant multiple of r, rounded up dyadically, makes this vanish. This derivation also explains why the exact uniform count and the critical branching law need separate control entries.

Artifacts: 109-THREE-12 and 15 sources, `guide.md`.

### 109-THREE-17 | An adjustable control with every intermediate exponent
Status: Unconditional  
Priority: highest

Outside SAM, near-critical branching control. Hold c>0 fixed. For each word length 2^r−1 take z=z_r=1/4+c/r² throughout its tree. Put τ=π/√c. Then

    log₂(1+L) = τr + log₂ r + O_P(1)     if τ<1,
    log₂(1+L) = r + O_P(1)               if τ≥1.

Here O_P(1) means bounded in probability. Thus the whole interval of exponents of the arithmetic receiver can be produced by nonarithmetic compatible ensembles. The transition is at c=π². Combining this with result 16 gives endpoint zero as well. A companion paper could separate membership of the language, origin of the weights, and the observed exponent.

**Escape estimate.** Write e=c/r² and x_j=Z_j(z)−1/2. Then x₀=−1/4+e and x_{j+1}=x_j+x_j²+e. Continue the recursion beyond r if necessary. The first J with x_J≥1 satisfies J=π/√e+O(1). To verify the bounded error set

    F(x)=arctan(x/√e)/√e + (1/2)log(x²+e).

For u=x²+e and −1/4≤x≤1 the increment is the integral from t=0 to 1 of (1+x+tu)/(1+2xt+t²u). The denominator is at least 1/2. Subtract 1+x(1−2t) from the integrand. The remainder is uniformly O(u), since x²≤u. Thus each step contributes 1+O(u) and Σu=x_J−x₀ is bounded. The endpoints stay bounded away from zero on opposite sides, so F(x_J)−F(x₀)=π/√e+O(1), as claimed.

**Maximum estimate.** For j≥J repeated squaring and Z_{j+1}≤(1+z)Z_j² give a·2^(j−J)≤log Z_j≤b·2^(j−J) for absolute positive constants a,b for all sufficiently large r. For k<r the negative log probability in result 16 is comparable to 2^(r−k)/Z_k² uniformly, by retaining the first summand below and using monotonicity above (z stays between 1/4 and 1/2, Z_k≥1/4). If τ<1 put k=J+⌊log₂ r⌋±C. For sufficiently large fixed C, at the minus choice the negative log diverges because (1−τ)r log 2 dominates 2b·2^(k−J); at the plus choice it tends to zero since 2a·2^(k−J) dominates. If τ≥1 use k=r−C. For sufficiently large C this precedes J, hence Z_k<3/2 and the probability of L<2^k is at most exp(−const·2^C). The trivial upper bound completes this case, including equality.

Artifacts: 109-THREE-11,12,15–16 sources, `guide.md`, `outbox.jsonl` line 11.

### 109-THREE-18 | Matching every run moment in the branching control
Status: Unconditional  
Priority: high

External control. In result 17 set β=min(1,τ). For fixed p≥1, log₂(1+M_p)/r tends in probability to 1+(p−1)β. Thus knowing the full list of moment exponents does not in itself identify the arithmetic source. The upper estimate follows from M_p≤2^r L^(p−1). When β=1 use M_p≥L^p.

For β<1 implement the weighted law by independent stop flags at all potential vertices. A vertex with remaining height j>0 stops with probability z/Z_j, otherwise its two children are used. This is exactly the polynomial recursion. At height J of result 17, z/Z_J is bounded below by a fixed positive constant. Among the 2^(r−J) possible vertices there, with probability tending to one at least a fixed positive fraction have stop flags, by the variance bound for independent indicators. Even unused such flags mark blocks of 2^J−1 ones, since an ancestor then stopped. Those blocks are disjoint and merging can only increase their p-power sum. This yields M_p≥const·2^(r−J)(2^J−1)^p with high probability.

Artifacts: 109-THREE-17 sources, `outbox.jsonl` line 12, `guide.md`.

### 109-THREE-19 | Two simultaneous sign controls on a single infinite path
Status: Unconditional  
Priority: highest

External deterministic counterexample. For every 0≤β≤1 one signed integer unit-step walk starting from zero matches the limits 1+(p−1)β for both signs at every real p≥1 along **all** prefixes, with longest-length exponent β. The construction addresses two distinctions in result 18. It is one infinite history, and the two signs are read from the same walk.

Set y=0 through site 4. For r≥2 on [N,2N], N=2^r, put h=2^min(⌊βr⌋,r−2). Tile the block by alternating signed tents of width 2h and height h, starting positive. In each tile with left endpoint s put y_{s+j}=±min(j,2h−j), 0≤j≤2h. Shared endpoints vanish. Every interior site hits the tile's sign, since its lowbit divides both j and 2h−j. Thus each sign contributes exactly N/(4h) runs of length 2h−1 per complete block, with zero separators. For a prefix ending in [N,2N) the preceding block gives the lower exponents. The upper exponents follow from the maximum length and M₁≤2N. At β=0 each run is a singleton. This case matches the zero exponent while failing the all-prefix 128W≤n credit test, since each sign has W/n→1/4. The difference motivates keeping exact finite inequalities alongside exponent summaries.

Artifacts: `guide.md`, `../../reading/05_REPORT.md` T83,T86a,T87, `outbox.jsonl` line 13.

### 109-THREE-20 | Exact finite information cost of the compatible alphabet
Status: Unconditional  
Priority: highest

Combinatorics of the lowbit receiver. Let C(n) count all compatible words of length n, C(0)=1. For n=2^r+s, 0≤s<2^r, C(n)=1+A_r C(s). A one at 2^r forces the entire prefix. A zero there separates independent words on the two intervals. Consequently a lossless fixed-length index needs ceil(log₂ C(n)) bits in the worst case and attains this by recursive ranking. Assign rank zero to the all-one word and otherwise rank 1+left·C(s)+right, using the two zero-based ranks. Decode by subtraction and quotient with remainder. The entropy rate h satisfies

    log₂ C(n)=nh+O(1),     h=lim 2^(−r) log₂ A_r.

Indeed the difference of h and 2^(−r)log₂ A_r equals Σ_{j>r} 2^(−j) log₂(1+A_{j−1}^(−2))≤2^(−r)/(A_r² log 2). At each set bit r the extra term from the additive one in C(n) is at most 1/(A_r log 2). Summing the two absolute error bounds over the distinct set bits costs a bounded amount by double-exponential growth. This counts the full walk language. An arithmetic subset may need fewer bits.

Artifacts: 109-THREE-11 sources, `tree_inputs.py`, `tree_check.py`, `tree_check.log`, `guide.md`, result 21 native evidence.

### 109-THREE-21 | A certified rate of 0.58768835 bits per site
Status: Unconditional  
Priority: high

External combinatorial calculation. For A₇=44127887745906175987802 the two 192-bit GEN5 logarithm enclosures and the preceding analytic tail bound give

    58768834983993827686237026143053312889547298
    < 10^44 h <
    58768834983993827686237026143053312889547299.

The exact rational endpoint divisions are in tree_check.py. For n=1 through 11 the recurrence gives 2,3,5,6,11,16,26,27,53,79,131 words. The sum 359 agrees with independent walk enumeration. The menu handles logarithm enclosure. The word-count recurrence and tail comparison are local exact integer and rational checks.

Artifacts: `tree_inputs.py`, `tree_COUNT.json`, `tree_COUNT.submitted.json`, `tree_COUNT.return`, `native_evidence/THREE109_TREE_COUNT.json` (key THREE109_TREE_COUNT), `tree_BASE.json`, `tree_BASE.submitted.json`, `tree_BASE.return`, `native_evidence/THREE109_TREE_BASE.json` (key THREE109_TREE_BASE), `tree_check.py`, `tree_check.log`, `stride_check.py`, `stride_check.log`, `../../reading/00a_NATIVE_ENGINE.md`, `../../reading/00b_CAPABILITY_MENU.md`, `../../../../../ironclad-235-source-clock-20261105T181633Z/CURRENT_REVISION/engines/SLC/GEN5.md` lines 43–69. Both GEN5_LOG_EVALUATE tasks returned COMPLETED with CERTIFIED_LOG_EVALUATION, neither has a control_outcome field.

### 109-THREE-22 | Return display and field selection
Status: Open / Diagnostic  
Priority: low

Engineering. The two `show --full` captures in result 21 end with a reference to the full file after a truncated display. Reading a presumed top-level result field from the original JSON gave KeyError. The check now searches complete structured returns for CERTIFIED_LOG_EVALUATION and requires one distinct interval per key. The local capability launcher also resolved its menu path under the project root where the module was absent. The mounted menu and installed GEN5 contract supplied the operation and payload. These were local access issues. Both tasks ran once, with no failed engine attempts.

Artifacts: result 21 return files and checker, `../../../../../capabilities`, `../../reading/00b_CAPABILITY_MENU.md`.

### 109-THREE-23 | The exact information cost of maintaining nonnegative credit
Status: Unconditional  
Priority: highest

Combinatorics of the SAM receiver. Among length n words in result 11 impose 128W_j≤j for **every** prefix j, with W_j defined in 108.5. The limiting log₂ count divided by n equals that for the terminal inequality alone. Define

    F₀(q)=1,   F_k(q)=F_{k−1}(q)²+q^[2^(k−1)(2^k−1)],
    P(q)=lim 2^(−k)log F_k(q).
    h_credit = min_{0<q≤1} [P(q)−log(q)/128] / log 2.

The two counts both have exponential rate h_credit. This is an exact comparison between two record classes. The arithmetic implication on RH places the source in the all-prefix class. No distribution on arithmetic histories is used.

**Upper bound.** F_k counts words on 2^k−1 sites weighted by q^W. The central one forces the full triangular cost, and a central zero makes the two costs additive. The pressure increments are nonnegative and bounded by 2^(−k)log 2 for q≤1, giving uniform convergence. Fix block length D=2^k. In each complete aligned D-block ignore its last site. Interior words are compatible by lowbit alignment. The sum of their internal W costs is at most total W. For a word of terminal cost ≤n/128 the corresponding product weight is ≥q^(n/128). Summing the weights gives at most (2F_k(q))^floor(n/D) times 2^D for leftover bits. Divide the log by n, let n then k tend to infinity, and minimize. The objective diverges as q decreases to zero, so the minimum exists.

**Lower bound.** Take D-blocks ending with a zero and interior drawn from the finite alphabet of F_k. Arbitrary concatenations are compatible by result 11. The expected W under probabilities q^W/F_k increases strictly from zero to the uniform mean as log q rises to zero, by positive variance. The uniform mean is at least D/4 because each odd site has hit probability at least 1/2 (setting an odd bit to one preserves compatibility). Thus the minimizer q_k is interior and satisfies q_k F'_k/F_k=D/128. The entropy per site in natural units is log F_k(q_k)/D−log(q_k)/128.

Approach that distribution by rational frequencies with average cost strictly below budget, first mixing in a small weight of the all-zero block. For a large multiple m of their common denominator, permutations of the prescribed multiset have log count m times the block entropy plus o(m) by the multinomial formula. Rotate each list just after a minimum of its cumulative block credit. Every boundary now has nonnegative cumulative credit and the rotation loses at most a factor m in the count. Prepend a fixed multiple of D zeros paying for the worst possible intrablock deficit, for example 128D² zeros. Fill the remaining terminal space with zeros, taking the largest m that fits. All prefixes pass. Let frequencies tend to the optimizer and then k grow. Uniform pressure convergence gives the lower bound. The same calculation works for every fixed positive budget density below 1/4 with the corresponding coefficient in the objective.

Artifacts: `guide.md`, `../../reading/05_REPORT.md` T86a,T87, results 11 and 20, `outbox.jsonl` line 15, calculation in result 24.

### 109-THREE-24 | The credit condition reduces the rate to 0.05805754 bits per site
Status: Unconditional  
Priority: highest

External certified enumeration bound. The common rate in result 23 satisfies

    58057537657974612421346765 < 10^27 h_credit < 58057537657974612421346766.

Thus the full compatible alphabet of result 21 and the all-prefix credit alphabet have sharply different information costs. For k=4 differentiate with d=qF'_k. Starting with (v,d)=(1,0), update simultaneously to (v²+q^a,2vd+a q^a) at a=1,6,28,120. Integer bisection on a 2^(−96) mesh brackets 8d=v at q_L,q_U within (0,1/32). Evaluate a rounded lower F_L at q_L and upper F_U at q_U, using the same mesh. Four certified log evaluations plus the earlier log 2 give the bracket after taking

    [log F_L/16−log q_U/128, log F_U/16−log q_L/128+32^(−496)/16] / log 2.

The lower endpoint bounds the finite minimum and the upper endpoint uses the finite optimizer as a trial for the limit. For q≤1/32 all remaining pressure increments sum to at most q^496/16 by the recurrence and F_k≥1. The checker uses exact rational divisions. The local polynomial recurrence and tilt search have no direct operation in the mounted menu.

Artifacts: `tilt.py`, `tilt.log`, `tilt_check.py`, `tilt_check.log`, result 21 BASE records and GEN5 contract, `guide.md`. All four tasks below used GEN5_LOG_EVALUATE at 192 bits and returned COMPLETED with CERTIFIED_LOG_EVALUATION and no control_outcome field.

|Key|Input|Submitted|Full return|
|---|---|---|---|
|THREE109_TILT_QL|`tilt_QL.json`|`tilt_QL.submitted.json`|`native_evidence/THREE109_TILT_QL.json`|
|THREE109_TILT_QU|`tilt_QU.json`|`tilt_QU.submitted.json`|`native_evidence/THREE109_TILT_QU.json`|
|THREE109_TILT_FL|`tilt_FL.json`|`tilt_FL.submitted.json`|`native_evidence/THREE109_TILT_FL.json`|
|THREE109_TILT_FU|`tilt_FU.json`|`tilt_FU.submitted.json`|`native_evidence/THREE109_TILT_FU.json`|

### 109-THREE-25 | Logarithmic redundancy for finite credit records
Status: Unconditional  
Priority: highest

External combinatorics of the SAM receiver. For length n the log₂ counts of both classes in result 23 are n h_credit+O(log n). In particular the all-prefix restriction costs at most logarithmically many further bits compared with terminal testing. This gives a finite-length version of the information rate with an explicit block construction. The upper estimate follows from splitting at the largest power of two as in result 20. With weights q^W the recurrence at n=2^r+s becomes C_q(n)=q^[n(n+1)/2]+F_r(q)C_q(s). Thus log C_q(n)≤nP(q)+O(log n) by bounding each additive correction by a factor two. Use the minimizing q of result 23.

**Choice of blocks.** For the lower bound choose D=2^k the least power of two ≥max(16,√log₂ n), start with 128D² zeros, then m=floor((n−128D²)/D) independent tilted blocks, padding at the end. The finite minimizer satisfies 2^(−128)≤q_k≤q₄<1/32. The lower bound follows from testing at q=1 and F_k≥1. For the upper bound the mean cost per site increases with k at fixed q, since each step mixes the doubled previous cost with the larger cost of an all-one word. The tilt root must therefore decrease. The normalized pressure tail at q_k is bounded by q_k^[D(2D−1)]/D, giving o(1) total correction even after multiplying by n. Take exact block sum w=floor(mD/128). A word of that cost has probability q_k^w/F_k(q_k)^m. The mass estimate below shows the log count is at least mD h_credit−O(log n) in bits. A cyclic shift of the m blocks and the initial buffer as in result 23 enforce all prefixes while losing at most log₂ m additional bits.

**Point mass estimate.** Let X be one tilted block cost and σ² its variance. The probabilities p₀,p₁ of costs zero and one both exceed or equal 2^(−D−128), using the all-zero word and one isolated odd hit. Thus σ²≥p₀p₁=n^(−o(1)) or larger, and X≤D². For the characteristic function φ, the two independent copies identity gives

    1−|φ(t)|²=E[1−cos(t(X−X'))] ≥ 2p₀p₁(1−cos t).

On 1/D²≤|t|≤π this makes |φ(t)|^m≤exp(−n^(1−o(1))). For |t|≤1/D² the same identity gives |φ(t)|^m≤exp(−c mσ²t²) for an absolute c>0 using the quadratic lower bound for 1−cos on [−1,1]. Fourier inversion at w on the latter arc with u=σ√m t now yields probability asymptotic to 1/(σ√(2πm)). Indeed the centered Taylor remainder multiplied by m is O(D⁶|u|³/(σ³√m))→0 for fixed u. The phase from rounding w tends to one, and the Gaussian bound supplies domination. This is a polynomial lower bound, as required.

Artifacts: results 23–24 and their full evidence, `guide.md`, `outbox.jsonl` line 17.

### 109-THREE-26 | Sharp terminal count and dependence on binary suffixes
Status: Unconditional  
Priority: highest

External combinatorics. Let T(n) count records obeying the terminal inequality alone, q be the limiting tilt of result 25, w=floor(n/128), and v the limit of the tilted block variance per site at q. Then v>0 and

    T(n) ∼ C_q(n) q^(−w) / [(1−q)√(2π n v)].

The normalized factor B(n)=C_q(n) exp(−nP(q)) is bounded above and below by positive constants. Its logarithm is uniformly approximable by functions of the last k binary digits alone. Hence it has a continuous extension to the 2-adic integers. This boundary effect survives the square-root asymptotics. It is separate from rounding w.

**Mean and variance.** In F_j with D=2^j, the cost is a mixture of the sum of two independent preceding costs and the fixed all-one cost a=D(D−1)/2, the latter with probability b_j=q^a/F_j. On the compact interval [2^(−128),1/32], b_j≤32^(−a). The successive changes of mean per site are bounded by D b_j. Those of variance per site are bounded by 2D³ b_j by the conditional variance formula. These summable estimates imply uniform convergence. The limiting variance is strictly positive, since the first variance per site is positive and all subsequent updates retain at least the product of (1−b_j), j≥2. The mean per site is the derivative of normalized log F_j with respect to log q and its derivative is the variance per site. Thus the limiting mean is strictly increasing and at q=lim q_k equals 1/128. This also gives uniqueness of the minimizer.

**Tilted local law.** Choose D the least dyadic at least max(16,√(8 log₂ n)). Under weight q^W/C_q(n), recursively split the word at its largest dyadic site while its length is at least D. Any such split on a length s≥D stops with probability q^[s(s+1)/2]/C_q(s)≤q^[D(D+1)/2] instead of placing a separating zero. There are at most n trials. Condition on all these sites splitting. By exact factorization the remaining interiors are independent copies from F_k with D=2^k, plus one residual word of length <D. This is a concatenation of floor(n/D) whole blocks followed by that residual. The conditioning changes any probability by at most n q^[D(D+1)/2]=o(n^(−1/2)).

The total block mean differs from n/128 by O(D)+o(1) using the first omitted mean increment and its tail. The residual cost is O(D²), and the block variance sum is asymptotic to nv. Result 25's Fourier argument therefore gives probability (1+o(1))/√(2πnv) at w−j uniformly for 0≤j≤log² n, even after conditioning on any residual value. Beyond this range the weights q^j sum to o(n^(−1/2)). Multiplying the tilted probabilities by C_q(n)q^(−w)q^j and summing gives the displayed count.

**Suffix factor.** At n=D+s, 0≤s<D, the exact recursion yields

    log B(D+s)−log B(s)
      = log F_k−DP + log(1+q^[n(n+1)/2]/(F_k C_q(s))).

The two terms are bounded in absolute value by q^[D(2D−1)] and q^[D(D+1)/2], respectively. Iterate over the set bits of n. The tail beyond any fixed suffix tends uniformly to zero. For fixed s, B(2^r+s)→B(s). In particular B(0)=1 whereas B(128)>1. To check the latter, the negative first term at D=128 has magnitude at most q^32640. The positive term at s=0 is at least q^8256/2^128 by F₇≤2^127 and log(1+x)≥x/2 on [0,1]. Thus the two sequences even have identical residues modulo 128, with distinct limiting factors.

Artifacts: results 23–25 including the native bounds on q₄, `guide.md`, `outbox.jsonl` line 18.

### 109-THREE-27 | Checking every prefix costs log₂ n bits
Status: Unconditional  
Priority: highest

External combinatorics. Write S(n) for the all-prefix count, T(n) for the terminal-only count and h=h_credit. Then

    log₂ S(n)=nh−(3/2)log₂ n+O(log log n),
    log₂ T(n)=nh−(1/2)log₂ n+O(1).

Consequently a fraction n^(−1+o(1)) of the terminal class survives prefix testing. The correction in bits is log₂ n+O(log log n). This quantifies the redundancy left in result 25. The prefix condition here uses the actual cumulative substring cost at each site.

**Lower bound.** Use D as in result 26 and let b be the next multiple of D above (log n)^4. Use end segments of lengths b and b+(n mod D) enclosing a middle of m=floor((n−2b)/D) long blocks. For large n, D is a multiple of 128. Build each end segment out of blocks of length d, the least dyadic ≥max(128,√(8 log₂ b)). Eventually d divides D. Each block has the interior alphabet and final zero of result 23. All positions are aligned, so concatenation is legal, and W is additive at the boundaries.

Reserve the first 128d² sites for zeros, and in the last segment pad its final fewer than d sites with zeros to leave whole active d-blocks. Prescribe cost equal to active length divided by 128 minus D² in the first segment and plus D² in the last. Thus the active first blocks are shifted by −D² from their own mean target. Rotate these blocks after a minimum of cumulative credit. Their boundary credits relative to the active start are nonnegative and the initial zeros pay for all interior deficits. The first segment ends with credit 128(D²+d²). For the middle use total W=mD/128 and rotate similarly. No within-block deficit exceeds 64D². For the last segment rotate after a minimum including the initial and final boundary. This gives boundary credit relative to the last start at least the total −128D², since for an unwrapped portion the difference from the minimum is nonnegative and for a wrapped portion one adds the total. At least 128d² therefore remains to pay for interior deficits. All prefixes pass.

The two short active parts have tilted point probabilities bounded below by const/√b at their indicated costs. This follows by the Fourier estimate of result 25 with fixed q from result 26. The mean tail times b tends to zero and D²=o(√b). Their extra factors q^(D²) and q^(−D²) cancel exactly. Two rotations lose at most b² and the buffer costs O(d²)=O(log log n) bits. The long blocks give probability at least const/√n and rotation loses at most n. Padding costs fewer than d bits. The number of legal words is consequently at least 2^(nh) n^(−3/2) times an inverse power of log n.

**Upper bound.** Use the tilted law of result 26. The probability of any failure to split above the D-block level is ≤n q^[D(D+1)/2], negligible even against n^(−3/2). In restoring counts, terminal deficits w−W larger than log² n contribute a negligible geometric tail. On the remaining event the total credit lies in [0,128(1+log² n)]. The residual <D sites have credit bounded in magnitude by O(D²). Conditional on the large splits, the m=floor(n/D) whole blocks are independent, and their credit increments have variance comparable to D, absolute bound O(D²), and cumulative mean o(1). Split these blocks into three consecutive groups of comparable lengths.

For the first group the centered partial sums stay above −O(1). Reversing and negating the final group increments gives the same necessary condition with barrier −O(log² n), using the terminal total and the residual bound. Each group's survival probability is O(polylog(n)/√n). For details place an upper barrier U=√n/log n and stop the centered sum on leaving the interval or at the group end. Its expectation is zero by independence and bounded stopping. The probability of reaching U before exiting below −a is at most (a+O(D²))/U by the lower overshoot bound. Confinement for the whole group is negligible. In each consecutive chunk of ceil(CU²/D) increments there is probability bounded below of an absolute displacement exceeding 2U for C sufficiently large. Indeed the second moment is comparable to CU² and the fourth moment is at most three times the squared variance plus O(D⁴) times the variance, by expansion. Cauchy–Schwarz on the part above 4U² gives the positive probability. There are order log² n independent chunks, so confinement has probability exp(−Ω(log² n)).

The first and last constraints involve disjoint groups. Given both groups and the residual, the middle total must lie in an interval of O(log² n) integer costs. The absolute Fourier integral in result 25 bounds every point mass by O(1/√n). Multiplication gives probability O(polylog(n)n^(−3/2)). Multiply by C_q(n)q^(−w) and use result 26. This yields the claimed upper bound.

Artifacts: `guide.md`, results 23–26 and their sources, `outbox.jsonl` line 19. A preliminary single-buffer argument lost order log n bits because the stored credit was left unspent. The paired shifts and smaller terminal blocks above preserve the tilt and the needed precision.

## Further results for the observation-time manuscript

### 109-THREE-28 | Unique optimal observation time across a full drift band
Status: Unconditional  
Priority: highest

Outside SAM, killed random walks. This resolves a parameter region of Run 105 T3-84 simultaneously for all N≥6. Keep T3-19's positive jump rates U,V and killing κ at zero from a zero start. Set a=√(UV), k=κ/(2a), C=cosh((N/2)log(U/V)). If

    1 ≤ C ≤ √(1+k²),

the fixed-time line-minus-ring survival difference has exactly one positive maximum, with strictly positive derivative before and strictly negative derivative after. The same conclusion holds for any C<1+Nk for which T_N(z)+k U_{N−1}(z)−C has only real roots, counting multiplicities. Here T and U with subscripts denote Chebyshev polynomials. This criterion supplements T3-23,32,35. The rest of the complex-mode region remains a separate question.

**Forcing sign.** Scale time by 2a and use the drift-removed folded line populations l_j and folded ring b_j from T3-19. The line generator G has first row (−1−k,1), interior rows (1/2,−1,1/2). Its semigroup K(t) has nonnegative ordered two-by-two minors. To verify this, evolve any two columns and differentiate their minors on row pairs i<j. The resulting system has nonnegative off-diagonal entries because each row moves by one, a coincident pair gives determinant zero and no move reverses order. The generator is bounded on bounded pair arrays and the initial minors are nonnegative. Shifting the diagonal proves positivity by the exponential series, strict at t>0 by connectedness of the ordered pairs. Thus l_N(t)/l₀(t) increases strictly: compare K(t)K(s)e₀ with K(t)e₀ by expanding in columns j≥1. Hence f=C l₀−l_N begins positive and has at most one change, to negative.

**Transfer.** Put d=b−l on 0 through N−1. Initially d vanishes. At the endpoint d_N=C d₀+f. Taking Laplace transforms in scaled time gives d̂₁=(z+k)d̂₀ and d̂_{j+1}=2z d̂_j−d̂_{j−1}, z=1+s. Therefore

    d̂₀=f̂/[T_N(z)+k U_{N−1}(z)−C].

If every root is real, this is a positive constant times a cascade of convolutions with exp((z_i−1)t) on positive time. Each maps a function initially positive and with at most one positive-to-negative change to one of the same kind by factoring out the exponential and integrating the weighted input. A crossing, if it occurs, is strict. T3-19 gives eventual negativity for C<1+Nk. The contrast derivative has exactly the sign of d₀.

**Root count.** Let θ vary with z=cos θ, and φ=arctan k. At Nθ=2πj+φ in (0,Nπ), the polynomial before subtracting C is at least cos φ+k sin φ=√(1+k²). At every intervening odd multiple of π strictly interior it equals −1. Begin at z=1 where it is 1+Nk. For even N=2m the m negative samples alternate with m−1 interior high samples (j=1,…,m−1), followed by a positive sign at −∞. For odd N=2m+1 there are m negative samples and m interior high samples followed by a negative sign at −∞. These give N roots for strict inequality. Equality follows by continuity of the multiset of roots, or by counting a touching root twice.

Artifacts: 105.3 T3-19,23–25,32,35–38 and 105.5 T3-84 ledger entries, `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/REPORT.md` lines 563–615 and 734–772, `outbox.jsonl` line 21, `guide.md`.

### 109-THREE-29 | Single-peak survival at discrete times
Status: Unconditional  
Priority: high

Outside SAM. For the discrete model of T3-18 use U,V>0, W=1−U−V≥2a, a=√(UV), arrival loss 0<p<1, N≥6. Set u=W/(2a), g=p/(1−p) and C as in result 28. Assume C≤√(1+g²(u²−1)) and for even N impose also C≤T_N(u). After the initial zero contrast through tick N−1, the contrast increases to a single peak, with at most a tie at two adjacent ticks, then decreases strictly. The specimen W=2a,C=1 is included.

Use the T3-18 line step matrix P normalized by α₀=W+2a. Its ordered minors of size two are nonnegative. A potentially negative term can occur only for neighboring rows and that same pair of columns. The determinants before normalization are W²−a² in the interior and (1−p)(W²−2a²) at zero. Products retain the minor signs by determinant expansion. Therefore l_N/l₀ is nondecreasing by the two-column comparison in result 28. It increases strictly from the first reachable step: the minor of P^m from rows (0,N) to columns (0,1) is positive for m≥N−1 by keeping the first site fixed and moving the second one step toward 1, then holding both. The forcing C l₀−l_N has at most one zero at the transition.

For the ordinary generating variable x set z=α₀/(2ax)−u. In generating functions the first row treats the hold term separately. From d₀=x(1−p)(W d₀+2a d₁)/α₀ one gets d₁=[(1+g)z+gu]d₀. Thus the operative denominator is

    T_N(z)+g(z+u)U_{N−1}(z)−C.

For u>1, (u+cos θ)/sin θ≥√(u²−1) by squaring. Use φ=arctan(g√(u²−1)) in result 28 and replace the last test at −∞ by the value (−1)^N T_N(u)−C at −u. All roots are real and at least −u, including limiting cases by continuity from the strict region. For u=1 use a limit u↓1 with C=1. In x this is a positive multiple of x^N times a product of geometric filters (1−λ_i x)^(−1), λ_i=2a(z_i+u)/α₀≥0. A positive λ gives a weighted prefix sum, a zero λ gives the identity. The sign-change rule with at most one tie follows as in result 28, and C<1+Ng(1+u) gives eventual decrease by T3-18.

Artifacts: 105.3 T3-18–22 ledger entries, `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/REPORT.md` lines 547–571, `outbox.jsonl` lines 22–23 (even-endpoint qualification), `guide.md`.

### 109-THREE-30 | At most finitely many exceptional drifts for each size and trap
Status: Unconditional  
Priority: highest

Outside SAM. Fix N≥6 and k>0 with the time units of T3-23. For all but finitely many C∈[1,1+Nk) there is a **unique global maximizing time** and its second derivative of contrast is strictly negative. On each remaining open interval the maximizing time is real analytic and strictly increasing in C. The finite exceptional set can be chosen to include every degenerate stationary point and every equality between distinct positive stationary values. This addresses T3-84 even where modes are nonreal. It does not decide whether any exceptional drift actually has two global maxima.

**Stationary curve.** Write Δ(C,t) for the physical line-minus-ring survival contrast and D=∂_t Δ=k exp(−γ(C)t)(b(C,t)−l(t)) as in T3-24, with γ(C)=cosh(arcosh(C)/N)−1. This is real analytic including C=1, where the inverse of the Chebyshev polynomial has nonzero derivative. At positive times ∂_C b>0 by differentiating the folded semigroup: the derivative of its generator has a positive last-row, first-column entry, and the positive-time propagator has all entries positive by irreducibility. Therefore D_C>0 at any stationary point. Result 28 gives a single positive crossing t₀ at C=1. The switch C*=1+Nk has D>0 at every positive time by the T3-19 comparison and strict propagation. Consequently all positive stationary points are parametrized by a single real analytic function C=c(t), t≥t₀, with c(t₀)=1 and 1<c(t)<C* thereafter. For any fixed C<C*, D is eventually negative, so c(t)→C*. By T3-25 the crossing in a left neighborhood of C* is unique with D_t<0 there (the late logarithmic derivative comparison is strict). Hence c'>0 for all sufficiently large t. On the remaining compact interval the zeros of c' are finite by analyticity. At a regular maximum c'=−D_t/D_C>0.

**Excluding persistent equalities.** Let V(t)=Δ(c(t),t), G(t)=Δ_C(c(t),t). Then V'=Gc'. The plane curve (c,G) is an analytic immersion: where c'=0 one has G'=D_C>0. If two distinct regular inverse branches of c gave identical stationary values on an open drift interval, differentiation in C would make their G coordinates identical too. Reparametrize the immersed curve by arc length s starting at t₀. Speed is positive, so this is an analytic coordinate with analytic inverse locally. Two identical arcs imply a relation between their arc-length parameters of the form s↦s+a or s↦a−s, by unit speed. The relation continues analytically throughout the common parameter interval. In the first case choose a>0 by ordering the arcs. Taking s down to zero gives another point with C=1, impossible. In the second case the midpoint is interior and differentiation there gives a zero tangent, impossible. Thus no stationary values agree identically on a pair of branches.

**Finiteness.** There are finitely many monotone branches. Their stationary-value differences have isolated zeros on regular overlap intervals. At a finite endpoint of a branch, write c(t)−c(t_e)=(t−t_e)^m g(t) with analytic nonzero g at the endpoint. Taking the real m-th root of |g| gives an analytic local coordinate, so the inverse is analytic in the corresponding fractional power of the drift displacement. For two branches use a common multiple of the powers. Accumulation of zeros would force identical values on a subinterval, just excluded. Near C* only one branch exists. This leaves finitely many possible equalities in all. T3-19 supplies eventual decrease at each subcritical drift, so its global maximum occurs at a positive stationary point. Removing the finitely many critical values and ties gives the statement.

Artifacts: result 28 sources, `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/REPORT.md` T3-19,T3-23–25,T3-84, `outbox.jsonl` lines 24–26, `guide.md`.

### 109-THREE-31 | The limit of ordering by derivative sign
Status: Open / Diagnostic  
Priority: high

Outside SAM, superseded global-ordering argument. As C increases the set where D>0 grows strictly at a crossing. This orders first and last sign transitions, and would order optima if the weight on b−l were fixed. In the physical contrast the factor exp(−γ(C)t) also changes. If Δ(C,a)=Δ(C,b) are equal maxima with a<b, then for d>0

    ∫_a^b exp(−dt)D(C,t)dt = d ∫_a^b exp(−dt)(Δ(C,t)−Δ(C,a))dt ≤ 0.

The reweighting favors the earlier endpoint in this comparison. The competing increase in b has positive sign. The first handoff's claim of strict global ordering therefore lacked a step. Result 30 instead gives branchwise ordering and finite possible exceptions. Whether a tie occurs outside the covered regions remains open.

Artifacts: `outbox.jsonl` lines 24–26, `guide.md`, result 30 sources.

## Adaptive reading and compatible records

### 109-THREE-32 | Exact adaptive cost for any finite binary prefix codebook
Status: Unconditional  
Priority: highest

External coding theory. Extend TWO's M2.46–48 prefix model to a finite set of at least two distinct binary words of equal length. A query names a word and returns the first differing position or equality. A false return may be any answer. The decoder must always identify the target against e lies. With at most l≤e actual lies, the optimal worst number of queries is

    R + e + l,

where R is the Strahler rank of the compressed binary prefix trie. Leaves have rank zero. At a split take the larger child rank, increasing it by one if both are equal. Unary steps preserve rank. One decoder attains the formula simultaneously for all l, using only queries from the codebook. No realizability of this oracle by an arithmetic digit source is assumed.

**Upper bound.** At each split prefer a child of larger rank, breaking rank ties consistently. This defines a lexicographic order. Query the first minimum-discrepancy word, stopping as soon as only one word has at most e discrepancies. Along the true path let δ_i indicate an unpreferred choice at a split i. Then Σδ_i≤R as each costs at least one rank drop. Let L count actual lies so far. Allocate each lie to the earlier position of the true and reported mismatches (equality comes last), discarding allocations that are not splits on the true path. Write e_i for the allocations. Any competitor that agrees with a false reply must first differ from the truth at exactly that position, so Σe_i≤L.

Write t_i for truthful replies to probes diverging from the target at i, H for truthful exact matches. Every competitor diverging at i has discrepancy at least L−e_i+H+Σ_{j≥i}t_j. Indeed a binary query diverging at i agrees with the competitor there, and a query diverging later agrees with the truth there. In both cases the competitor predicts a different reply. Just before a truthful mismatch at i, the selected competitor has discrepancy at most L, strictly less if the true child is preferred. Thus t_i≤e_i+δ_i at all times. Before a further query there must be another survivor, so H≤e. These bounds ensure termination.

After the final reply, one rival from just before it has discrepancy ≤e+1. At its divergence i,

    H+Σ_{j≥i}t_j ≤ e+1−L+e_i.

The remaining rank R−Σ_{j<i}δ_j is at least one because i is a split. Using t_j≤e_j+δ_j for earlier positions gives H+Σt_j≤R+e, hence at most R+e+l total queries.

**Lower bound.** A rank R trie contains a subdivided full binary tree of height R, obtained recursively by descending until equal ranks split. Restrict to its leaves. For R−1 levels a query reaching the next split can be answered truthfully by selecting the opposite child, leaving all its descendants possible. A probe missing that split already has a common answer and need not reduce the subtree. For the last pair, ignore nondistinguishing probes. Give e replies favoring the first word, then l favoring the second. Both remain possible, the first with l lies. One further query is needed. This lower bound allows probes outside the codebook.

Artifacts: `../TWO/REPORT.md` M2.46–48, `../TWO/outbox.jsonl` adaptive and last-step notes, `outbox.jsonl` lines 27–29, `guide.md`.

### 109-THREE-33 | Three exact adaptive costs for the lowbit alphabet
Status: Unconditional  
Priority: highest

External oracle model of result 32. For n≥1, the unrestricted, terminal-only and prefix-credit compatible word tries have respective ranks

    ceil(n/2),   floor(n/128),   floor((n−1)/128).

For nonzero rank add e+l to get the sharp adaptive query count. A singleton needs no query. In contrast to the equal entropy rates in result 23, the two credit costs differ by one whenever n is divisible by 128. These are worst-case exact identification costs for a prefix oracle. The source does not supply this observation as a primitive one-site read.

**Unrestricted.** Free odd sites with all even sites zero give the lower bound. Write n=D+s, D=2^r, 0≤s<D. For s≥1 the trie first reads a compatible left block of length D−1. Each leaf then carries the suffix trie on s sites after a zero at D. The all-one left leaf additionally permits the all-one completion. This single extra leaf at the split does not change the suffix rank since the ordinary suffix already has rank at least one. Substitution of equal-rank subtries adds that rank to the outer rank by the defining recursion. For s=0, D≥4, the left all-one leaf gains rank one. At its final split, site D/2, the zero sibling already has a full right block of length D/2−1 and rank ≥1. For D≥8 this sibling rank is ≥2 by the odd-site lower bound, so the parent rank is unchanged. For D=4 the two first-bit subtries have ranks 1 and 2 (words 0000,0010 and 1000,1010,1110,1111). For D=2 the words are 00,10,11 and D=1 gives both bits. These bases and the substitution rule yield ceil(n/2) by induction.

**Credit.** A zero-preferring decision tree charges one unpreferred edge for every one at a true fork. The worst number of such charges is an upper bound on rank by induction (the rank minimizes this worst number over preference assignments). The number of ones is at most W. For n=128m, prefix legality with m ones would require exactly m isolated hits and the last one at 128m. An even hit forces its predecessor, impossible. Conversely arbitrary subsets of 129,257,… through n give a free cube under the prefix condition. For terminal-only use any floor(n/128) distinct odd sites. These constructions give the ranks.

Artifacts: results 11,20,23,32, `guide.md`, `outbox.jsonl` line 31.

### 109-THREE-34 | Exact nonadaptive cost from terminal sibling pairs
Status: Unconditional  
Priority: high

External prefix oracle. For any finite binary codebook let J count internal nodes of its compressed trie having two leaf children. Then the minimum fixed list correcting e lies has (2e+1)J probes. Indeed two leaves first diverging at a split give distinct answers exactly on queries sharing the split prefix. The J terminal splits have disjoint prefixes, each requiring at least 2e+1 such queries by the Hamming distance condition. Taking one descendant 2e+1 times per terminal split also covers every earlier split. This complements the full-alphabet calculation of TWO M2.48.

For unrestricted length 2^r−1 the count J equals ∏_{i=1}^{r−1}A_i for r≥1, by replacing each left prefix by the right trie as in result 33. For each of the three classes the exponential rate of J is the corresponding count rate of results 20 and 23. To see this, any compressed binary trie on words of length n has at most nJ internal nodes, since each internal node has a terminal split descendant with at most n ancestors including itself. The number of leaves is one plus the internal count. Thus the polynomial gap in this estimate is enough for the rate.

Artifacts: `../TWO/REPORT.md` M2.48, `outbox.jsonl` line 29, `guide.md`, results 20,23,32–33.

### 109-THREE-35 | Finite checks of adaptive and credit-constrained recovery
Status: Open / Diagnostic  
Priority: high

External binary-oracle diagnostics. The mounted menu does not implement a minimax prefix-trie game with a discrepancy vector. The independent integer check examined all 247 nonsingleton subsets of the eight three-bit words. At each probe it branched over all four replies, merging equal discrepancy vectors and capping discrepancies at e+1. For e=0,1,2 every actual budget l≤e returned the predicted rank+e+l worst case. Maxima over codebooks were 3,5,7. This checks the greedy strategy. The separate lower bound is in result 32.

The forced-site generator checked unrestricted ranks for lengths 1–24 and both credit classes at 127,128,129,255,256,257,383. At 256 the terminal class had 8257 words, rank 2 and 128 terminal sibling pairs. The all-prefix class had 65 words, rank 1 and one terminal pair. At 257 these were 8386,2,129 and 130,2,65 respectively. Full rows retained. No native control was declared.

Artifacts: `probe_check.py`, `probe_check.log`, `../../reading/00b_CAPABILITY_MENU.md`, `guide.md`, results 32–34.

## Rotation signs and arithmetic record compatibility

### 109-THREE-36 | The unit-cost correction and its counterexample
Status: Control / Failed-as-declared  
Priority: medium

Local analytic control, outside SAM. The initial distance claim in outbox lines 32–35 used the gain e+o−(m+1)/2 when replacing an odd-start aligned block of length m with ones, compared with retaining odd bits and erasing even hits. Here e,o count input ones at even and odd sites. This omitted the charge for inserting ones at missing even sites. Unit cost requires 2e+o−m. FOUR's 1101101 example has e=2,o=3,m=7. Both choices cost two and the initial expression incorrectly predicts a saving of one. The value near 0.18370029 belongs to the zero-cost insertion model in result 38. There was no engine control declaration or control_outcome.

Three calculation versions are preserved. The first normalized the relaxed cost with the wrong sign on the half-site correction, yielding 0.1758877926… at 128 and an impossible negative at width two. Correcting the normalization yielded the relaxed result. The first unit-cost script rounded n/4 down at n=2, giving zero there. The final expression uses 1/2−E[G]/n and gives 1/4 throughout. The minimum-gap calculation itself was unchanged by each normalization fix.

Artifacts: `rotation_initial.py`, `rotation_initial.log`, `rotation_relaxed.py`, `rotation_relaxed.log`, `rotation_floor.py`, `rotation_floor.log`, `rotation.py`, `rotation.log`, `outbox.jsonl` lines 32–37, `../FOUR/outbox.jsonl`, `../FOUR/REPORT.md` M4.66–67, `../FOUR/rotation_distance.py`, `../FOUR/rotation_distance.log`.

### 109-THREE-37 | Exact truncation of the nearest-record problem
Status: Unconditional  
Priority: highest

SAM arithmetic via FOUR M4.65. Consider a length-J word from the F132 row in `../../reading/06_REPORT.md` with J=floor(N/bitlength(N)), X=2^N and the sign convention of M4.65. Minimize edit cost over the compatible lowbit words of result 11. Each changed site costs one except changing an input zero at an even site to one, which costs λ≥0. On RH the limiting cost per site is zero by F132. Off RH it equals the mean of the exact 128-site minimization on the circle rotation by ρ=3 log 2/(2π) turns with uniform starting phase and a half-circle for a one. This holds for each fixed λ. At λ=1 the cost per site is 1/4.

**Finite recurrence.** On an interior of length 2^j−1 let G be the cost of filling with ones minus the minimum legal cost. At an odd leaf G=1−x for input bit x. At an internal center with bit x the split alternative has output zero and independent children, whence

    G=max(0,G_left+G_right+λ(1−x)−x).

The minimum G over all phase intervals on 127 sites is 6 at λ=0 and 27 at λ=1 by result 39. The recurrence is nondecreasing in λ. A proposed output one at the following multiple of 128 forces the entire preceding interior to ones. Its possible saving at the separator is at most one, so a minimizing block ends with zero. Independently optimized interiors with zero separators concatenate legally. The final incomplete block costs at most 127 by erasing. Thus every complete ideal rotation block can be evaluated separately. At λ=1 the mean filled-interior cost plus separator erasure is 64. The mean gap is 32, yielding 1/4.

For real F132 rows, the fixed-length distribution in FOUR M4.65 applies also with stride 128: in each frozen-phase interval the initial phases move by 128ρ, still irrational. The exceptional blocks have frequency tending to zero since the block length is fixed. Ignoring them below and using all zeros there above costs at most 128 per exceptional block. These give the same limit. This use of actual row frequencies is separate from the finite rotation calculation.

Artifacts: result 36 corrected scripts and peer references, `../../reading/06_REPORT.md` F132–134, `../../reading/05_REPORT.md` T86a, `../FOUR/REPORT.md` M4.65–67, `weighted.py`, `weighted.log`, `guide.md`.

### 109-THREE-38 | Six transitions in the price of even-site insertions
Status: Unconditional  
Priority: highest

SAM arithmetic and symbolic dynamics. In result 37 off RH put ρ=3 log 2/(2π), u=min(λ,1), (x)₊=max(x,0). The limiting cost is

    D(λ) = 117/64 − 159ρ/32 + (−57/64 + 93ρ/32)u
           + (3ρ−1) Σ_t c_t (u−t)₊,

where (t,c_t) are (1/6,3/16), (1/4,1/8), (1/3,3/16), (2/5,5/32), (1/2,5/16), (3/5,5/32). It increases from 0.183700292612268592967035654370… at zero to 1/4 at one. For λ≥1 the same cost follows by monotonicity and the strategy retaining odd bits and erasing all even hits. This distinguishes the six interior breakpoints from saturation at one.

The slope on each open piece is the asymptotic density of even insertions in minimizing records. Indeed a finite optimizer supplies a supporting line above the concave minimum of affine costs. The secant slopes on either side bound its slope, and both converge to the displayed slope for points within the same piece. Hence the result also describes the observable change in the chosen corrections when the cost ratio crosses a breakpoint.

Artifacts: `weighted.py`, `weighted.log`, `rotation_relaxed.py`, `rotation_relaxed.log`, `rotation.py`, `rotation.log`, `outbox.jsonl` lines 36–38, `guide.md`, result 37 sources.

### 109-THREE-39 | A finite certificate for the weighted rotation formula
Status: Unconditional  
Priority: high

External symbolic computation. The mounted menu does not directly integrate piecewise linear tree recurrences over rotation intervals. The independent calculation partitions [0,1) at the 254 endpoints where one of 127 sites changes half-circle. With k=floor(2iρ) the two events at site i are (k+1)/2−iρ and (k+2)/2−iρ. The ordering and each floor are checked using rational enclosures. Native log 2 comes from result 21. For π use 16 arctan(1/5)−4 arctan(1/239) with 40 alternating terms and the first omitted term for each bound. The tangent addition formula gives this identity with the angle chosen in (0,2π). Endpoint phases have measure zero.

On each open phase interval weighted.py represents G by its intercept and a list of nonnegative slope jumps. Addition merges lists. If the intercept before taking the positive part is negative, follow the cumulative slope to its first zero crossing, delete earlier pieces, and start the surviving slope there. This implements the recurrence exactly on [0,1]. Multiply each coefficient by the interval width, a rational affine expression in ρ. Subtract the averaged gap from the filled cost including the final zero separator, (65+63λ)/2, and divide by 128. The resulting affine coefficients and endpoints appear in weighted.log. This also gives both minimum-gap bounds used in result 37.

Artifacts: `weighted.py`, `weighted.log`, `rotation.py`, `rotation.log`, `native_evidence/THREE109_TREE_BASE.json` key THREE109_TREE_BASE and its input and return files at result 21, `../../reading/00b_CAPABILITY_MENU.md`.

### 109-THREE-40 | How the prefix constraint separates the two arithmetic words
Status: Unconditional  
Priority: highest

SAM arithmetic. In result 37 impose W_j≤dj for every prefix, d≥0, or just at the endpoint. Off RH the limiting edit cost per bit for λ≥1 becomes max(1/4,1/2−d). For any λ≥0 it equals 1/2−d on 0≤d≤1/4. Thus at the original d=1/128 the separation from the full credit class is **63/128**. On RH it is zero because the F132 word is eventually zero. This concerns best agreement with any admissible credit record. The actual digit source carries additional arithmetic structure.

Every retained one uses at least one unit of W. The F132 word has asymptotic one density 1/2, giving the bound 1/2−d. For λ≥1 use also result 37. Odd-site input hits have prefix counts A_j=j/4+o(J) uniformly through the row: the frozen-phase proof works for each fixed positive fraction of the row, then a finite mesh and monotonicity suffice. Greedily retain odd hits whenever the next unit of budget is available. The count through J is A_J−max_{0≤j≤J}(A_j−floor(dj)), by the update rule. Odd hits are isolated and always compatible. This attains the bound including d=1/4, where the uniform estimate is needed.

Artifacts: results 37–39, `outbox.jsonl` lines 39–40, `../FOUR/outbox.jsonl` d≥1/4 extension, `guide.md`.

### 109-THREE-41 | An exact finite optimization for arbitrary credit and insertion price
Status: Unconditional  
Priority: highest

SAM arithmetic and finite linear optimization. For λ,d≥0 off RH let P_λ(γ) be the minimum mean cost including an extra penalty γW, averaged over the same uniform phases at width 128 as in result 37, with zero final site. Then the limiting constrained cost under either terminal or all-prefix rules is

    max_{0≤γ≤1} [P_λ(γ)−γd].

For a complete interior block let h be the lowbit of its center. The penalized gap recurrence on this γ interval is G_leaf=(1−x)(1+γ) and G=max(0,G_left+G_right+λ(1−x)−x+γ h²). The triangular cost of filling the parent exceeds the two child triangular costs by h². The lower gap bound at λ=γ=0 persists, so the separator argument works. Across arbitrary output blocks total W dominates the sum of their internal costs. At γ≥1 erasing the entire input is optimal since each retained one saves at most one. This justifies restricting the penalty range.

For attainability, take the finite set of ideal width-128 input words with their phase frequencies. For each input word choose a distribution on compatible outputs ending in zero. Their attainable average (W,cost) pairs form a compact polygon by finite convex combination. Supporting lines of slope −γ give the stated optimum, including interpolation across tied vertices. For each input type implement the proportions in its order of occurrence by fixed rational approximations and periodic lists. The partial costs then agree with the desired linear averages to o(J) plus the rounding tolerance uniformly in prefixes, by the fixed-word frequency argument of result 40. Erase exceptional blocks. For d>0 first mix with a small fraction of zero outputs to make the budget strict, then erase a fixed arbitrarily small initial fraction of whole blocks to accumulate enough credit for all later prefixes. The cost change vanishes as the tolerances tend to zero. Each individual block has bounded cost and ends with zero. For d=0 only the zero word is feasible.

Artifacts: results 37–40, `constrained.py`, `constrained.log`, `outbox.jsonl` line 40, `guide.md`.

### 109-THREE-42 | Nine interior changes in the credit penalty
Status: Unconditional  
Priority: high

At λ=0 in result 41 write P₀(γ)=117/64−159ρ/32+Σ_t(a_t+b_tρ)(γ−t)₊ on [0,1], ρ=3 log 2/(2π). The exact coefficients are

|t|a_t|b_t|
|---|---:|---:|
|0|−24281/32|74107/32|
|1/1716|−429/8|1287/8|
|1/1371|−1371/32|4113/32|
|1/1280|700|−2120|
|1/436|−109/4|327/4|
|1/346|−173/8|519/8|
|1/320|170|−520|
|1/115|−115/8|345/8|
|1/90|315/8|−495/4|
|1/25|75/8|−125/4|

The right derivative at zero is 7.655113461525858… . This is the smallest d at which the unpenalized λ=0 distance is attained in the limit. At γ=1 the cost is 1/2. The procedure of result 39 with the new recurrence subtracts E[G] from 65/2+8128γ before dividing by 128. The 8128 is the full cost 127·128/2. For any chosen d only the table knots and 1 need evaluation in the maximum of result 41.

Artifacts: `constrained.py`, `constrained.log`, `native_evidence/THREE109_TREE_BASE.json` and all BASE inputs at result 21, `weighted.py`, `outbox.jsonl` line 40, `guide.md`.

### 109-THREE-43 | Correcting the leaf cost and checking both formulas
Status: Control / Failed-as-declared  
Priority: medium

Local implementation fault. The draft charged γ in the odd leaf gap even when an original one could simply be retained for that same penalty. It failed the γ=1 endpoint check with 1/4 instead of 1/2. The corrected leaf charges only for an original zero. The original draft and rerun output retain the failed assertion. No native control_outcome applies.

An independent integer edit recurrence at the nearby rational rotation 3309534002289774/10^16 agreed exactly with both affine formulas evaluated at that rational argument. The check covered eight insertion-price knots including endpoints and seven midpoints, eleven penalty knots including endpoints and ten midpoints. It uses the same site partition for interior bits, with the last separator averaged by complementary phases. The smallest partition interval was 11542918713023/5000000000000000. This finite check supplements the original irrational-angle interval computations.

Artifacts: `constrained_first.py`, `constrained_first.log`, `constrained.py`, `constrained.log`, `direct_check.py`, `direct_check.log`, `weighted.log`, `guide.md`.

### 109-THREE-44 | Publication map and assembly correction
Status: Open / Diagnostic  
Priority: medium

Bibliographic organization outside SAM. The reading order consolidates the source topics into twelve proposed manuscripts, merging the rotation paper with FOUR and linking the prefix problem to TWO. A shell quoting error during insertion of the table left a broken newline in the local generator. The previous delivery remained in place during the failed build. Restoring the generator with a literal Python string produced byte-identical delivery and index copies. This local fault did not involve an engine task.

Artifacts: `reading_order.md`, `build_quoting_failure.txt`, `build.py`, `guide.md`, `MANUSCRIPT_INDEX.md`, `REPORT.md`.

### 109-THREE-45 | A batch recurrence for irregular binary observation trees
Status: Unconditional  
Priority: high

External extension of TWO M2.55–63. On a finite compressed binary prefix trie T let Q_b(T) be the minimum worst total number of noiseless probes in at most b batches. Put Q₀=0 at leaves and infinity elsewhere. For a nonnegative integer r, count K(r) subtrees minimal by inclusion among those with Q_{b−1}>r. Then

    Q_b(T)=min_r [r+K(r)].

A first batch must visit every such subtree to leave at most r probes in the worst case. Otherwise its descendants all give the same first replies. Conversely probe one representative per minimal subtree. Each unqueried target is localized to a maximal unvisited subtree: among the probes take the longest matching prefix, then the first mismatch determines the other child because the trie is binary. Every unvisited subtree costs at most r. An exact reply already identifies a leaf. This derives the recurrence and explains the binary restriction. At b=1 it gives the terminal sibling count in result 34.

For any binary codebook of size M on n sites, Q_b≤b ceil(M^(1/b)). Use one probe per minimal subtree larger than M^((b−1)/b) in the first round and iterate the size thresholds, down to one. Conversely (1+nQ_b/b)^b≥M: t probes in a batch create at most 1+nt distinct classes by refining once per bit visited in the union of the probe paths. Apply induction to the remaining budget and the arithmetic-geometric mean bound. For fixed b the rate in log₂ counts thus divides by b, including both credit classes from result 23.

Artifacts: `../TWO/REPORT.md` M2.55–63, `outbox.jsonl` line 42, `guide.md`, results 32–34.

### 109-THREE-46 | Sharp order at every batch budget for compatible lowbit words
Status: Unconditional  
Priority: highest

External prefix oracle on the T86 language. Uniformly over 1≤b≤n the optimal noiseless worst total is bounded above and below by positive absolute constants times

    b · 2^(hn/b),

where h is the compatible-word entropy of result 20. The upper bound is immediate from result 45 and the bounded error in log₂ C(n). For the lower bound take any interval of L new sites and partition its sites into maximal dyadic cells of the form (a,a+2^j] with 2^j dividing a. On each cell put an arbitrary compatible word on the first 2^j−1 sites and zero on the last. These words satisfy all forced-site conditions even when placed side by side. Indeed every interior lowbit is unchanged by translation, and its forced interval stays strictly inside its two cell boundaries. At most two maximal cells of each size occur since their parents have to cross one of the interval boundaries. By result 20 the product of the A_j choices is at least 2^(hL−C) for an absolute C, the sum of the per-size errors converging.

Against t probes fix the next L=ceil((log₂(t+1)+C)/h) sites by choosing one such block avoided by every query consistent so far. All replies are determined before the fresh suffix, which remains available for another block. If L exceeds the remaining length, charge that remaining length instead and terminate the lower-bound argument. If at least two sites remain after the last batch, the all-zero suffix and a single odd-site hit are both possible, precluding identification. Hence n−1≤Σ L_i. Jensen gives log₂(1+Q_b/b)≥hn/b−O(1). When n/b stays bounded the separate adaptive lower bound ceil(n/2) supplies a uniform positive constant. This links the counting law to the parallel observation problem, without assuming the arithmetic digits realize every compatible word.

Artifacts: results 11,20,33,45, `guide.md`, `outbox.jsonl` lines 44–45.

### 109-THREE-47 | Terminal testing has no extra polynomial query factor
Status: Unconditional  
Priority: high

External batch oracle. For **fixed** b≥1 and the terminal class T(n) of result 26, the optimal number of noiseless queries is

    Θ_b(T(n)^(1/b)) = Θ_b(2^(n h_credit/b) n^(−1/(2b))).

This improves the transcript count of result 45. It uses antichains with different lengths to remove the square-root loss in the number of prefixes available at one length. In the following write P=P(q), c=−log q>0 and d=1/128 for the limiting optimizer of result 26. Logs without a base are natural.

**Aligned interval estimate.** On any translated interval of length L, impose the independent maximal-cell construction of result 46. Its weighted partition function is the product of F_j over the cells. The logarithm is LP+O(1) uniformly, by the pressure tail and at most two cells per size. Its tilted cost has mean dL+O(1) and variance vL+O(1) by the summable block errors of result 26, even after multiplication by the cell lengths. For any fixed A and integer w with |w−dL|≤A√L, at least a constant times exp(LP+cw)/√L words have cost w. Indeed one cell has size ≥L/4, and the other cells' total is within a fixed multiple of √L of its mean with probability ≥1/2 by Chebyshev. In the large cell the Fourier proof of result 26 applies at any bounded number of standard deviations, giving a lower bound of order 1/√L. Specifically split it internally into blocks at the larger dyadic threshold from result 26 and use the Gaussian integral with the bounded displacement phase retained. Its inverse is uniformly positive on compact displacements. Enforcing all separators at that scale loses probability o(1). Multiplication by the partition function and q^(−w) gives the count. Every cell ends in zero, and its forced intervals are internal.

**Antichain.** Put B=log T(n)/b. For each of the first b−1 stages use lengths L in [n/b,n/b+√n] spaced by a fixed integer greater than c/P. At length L prescribe cost w=floor((B−LP)/c). This is within O_b(√n) of dL by result 26. Different lengths have strictly decreasing w, making these words prefix-free since W cannot decrease. The interval estimate now yields at least a constant times exp(B) choices summed over the lengths. If the current batch has fewer queries, choose an unqueried prefix and give replies independent of the remaining suffix. All stage words are aligned to their actual absolute sites.

**Final stage.** Reserve the final two sites for a pair of completions, either zero or one at their unique odd site and zero elsewhere. In the remaining interval use cost floor(dn) minus prior costs minus one. The length is n/b+O_b(√n) and the deviation from its mean cost is O_b(√n). Its LP+cw equals log T(n)/b+(log n)/2+O_b(1) because the prior stages used B+O(1) apiece, and n(P+cd)=log T(n)+(log n)/2+O(1). Thus at least a constant times exp(B) disjoint sibling pairs must be distinguished in the final batch. This also handles b=1 directly. Result 45 supplies the upper bound.

Artifacts: `guide.md`, `outbox.jsonl` line 46, results 23–26,34,45–46, `../TWO/REPORT.md` M2.55–63 for the complete-alphabet comparison.

### 109-THREE-48 | Batch cost when every prefix must pass
Status: Unconditional  
Priority: high

External binary oracle. For each fixed positive number b of noiseless batches the all-prefix credit class satisfies

    log₂ Q_b = [n h_credit − (3/2) log₂ n]/b + O_b(log log n).

This preserves the prefix versus terminal distinction through parallel observation. The upper bound follows from results 27 and 45. For b=1 any credit word of length n−130 followed by zeros until the last odd site has two possible endings there, since it has earned at least 128 new credit units. Result 27 and the disjoint separating probes of result 34 suffice. Hereafter b≥2. Write d=1/128, H=P+cd with P,c as in result 47, and B=(nH−1.5 log n)/b.

**Word construction.** Reserve two final sites for a pair as in result 47. Let D be the least dyadic ≥max(128,√(8 log₂ n)). Use lengths L multiples of D except for a final remainder. Take the first L in [n/b+K√n,n/b+(K+1)√n], and the next b−2 in [n/b,n/b+√n]. K is a sufficiently large constant fixed below. The first target W is floor((B+0.5 log n−LP)/c). Each intermediate target is floor((B−LP)/c). These costs strictly decrease with length for large n. Writing credit in units dL−W, the first segment earns between (H/c)K√n+O_b(log n) and (H/c)(K+1)√n+O_b(log n). Later intermediate credits are nonnegative for large n and O_b(√n). Denote cumulative credit before the last segment by A. Use the largest remaining whole multiple of D in the final segment, followed by smaller blocks in the remainder as specified below. The full final segment has debit A up to O(log log n) units reserved for buffers and the sibling bit.

**End buffers.** Use the two short segments of result 27 as the beginning of the first and the end of the last segment. Explicitly let u be (log n)^4 rounded up to a multiple of D, v the least dyadic ≥max(128,√(8 log₂ u)). The first u sites have 128v² initial zeros then v-blocks with total W=d(u−128v²)−D². Rotate them to keep all prefixes legal, earning D²+v². The final short segment length is u+((n−2) mod D). Use v-blocks with cost d times their active length plus D², then fewer than v zeros. Rotate after a minimum as in result 27. Prescribe the last long D-block segment to finish with D²+v² available. Its net credit is thus D²+v²−A, negative of order √n. All of these costs are integers since the block lengths are multiples of 128. The short segments cost only powers of log n in the count relative to exp(LP+cW), by result 27. At the very end v² units suffice for either sibling completion.

**Endpoint rotations.** The first long portion has positive credit of order √n and the last long portion negative credit of that order. Among m cyclic shifts of the first portion at least its total credit divided by D give nonnegative boundary sums. For the last portion reverse and negate the credit sequence, using D² as the maximum positive step. Reversing back gives shifts whose partial sums never fall below the total. To justify the rotation bound for sum S>0 and maximum positive step U, start immediately after a minimum and take suffix minima of its partial sums including the final S. The running suffix minimum increases from zero to S in jumps ≤U. At each strict increase the earlier index is a good starting boundary, since the remaining sums dominate its value and the wrapped sums add S. This yields ≥S/U good shifts. Counting indexed shifts even on periodic words gives the same fraction of good words since rotation preserves the uniform fixed-cost ensemble. In both portions the surviving fraction is at least n^(−1/2) divided by a power of log n. Intra-block deficit is at most D², covered by the respective buffers.

**Intermediate segments.** Under the q-tilt the target total differs from the mean by O_b(√n), independently of K. A fixed positive fraction of words at this cost stay above the required boundary. Indeed center the block increments and split each segment into two comparable halves. In the first half the probability of absolute partial sum exceeding R√n is O_b(1/R²) by the variance maximal inequality (stop at the first exit and use independence of subsequent increments). Multiplying by the uniform O_b(1/√n) point-mass bound on the independent other half bounds simultaneous exit and the exact total. Apply the same bound to reversed sums in the second half. Divide by the lower point probability of order 1/√n from result 25 at bounded normalized displacement. Take R large and then K large compared with R and the bounded displacement. The initial credit covers both endpoint fluctuations and any O(D²) within-block loss.

**Counting.** Each long segment contributes exp(LP+cW) times a factor of order n^(−1/2) before path constraints by the local estimate of result 26. End rotations cost at most one further factor n^(−1/2) each up to powers of log n. First and intermediate stages each have order √n/D lengths with strictly decreasing total W, hence prefix-free choices. Thus each supplies at least exp(B) divided by a power of log n distinct choices. For the last stage, subtracting previous LP+cW values from nH leaves B+log n+O_b(log log n), since the initial stage used B+0.5 log n and the terminal slack is O(log log n). Its fixed length and end rotation therefore still give at least exp(B) divided by a power of log n disjoint sibling pairs. Apply the same missed-prefix adversary as in result 47. This establishes both coefficients in the displayed logarithmic cost.

Artifacts: `guide.md`, `outbox.jsonl` line 47, results 25–27,34,45–47.

### 109-THREE-49 | First batch budget attaining full adaptive efficiency
Status: Unconditional  
Priority: high

External binary prefix observation. For unrestricted length n compatible words the least number of batches attaining the adaptive cost ceil(n/2) is

    ceil(n/4) + [4 divides n and 16 does not divide n].

The exceptional delays arise from an unresolved last even site. This exact formula complements the uniform order bound of result 46.

**Protocol.** Process triples 4j+1 through 4j+3 using probes 000 and 100, matching all known earlier bits, assuming zero at the pending site 4j if present, and using zero suffixes. These distinguish 000,001,100,101,111 by their two first mismatches. A pending one instead forces the entire next triple, so that batch resolves through 4j+3 as well. These probes are compatible: each new one is odd and an assumed zero is used only where the past has no outstanding forced one. Whenever the past already forces the triple, simply skip it and carry that information forward. For a final one or two sites after the pending boundary one probe starting with the pending zero suffices, using 1 or 10 respectively for the short suffix (00,10,11 are the two-site possibilities). A detected one on the boundary forces the short suffix. If n is divisible by four, a final unresolved site may require a further probe. This costs one too many if every preceding triple used two probes. To retain the adaptive cost even then, use the following refinement.

For a last group of four use two sequential probes. First take 1000 after the assumed pending zero. Among the six words of length four in result 33, each possible reply leaves at most two, separable by one more probe. A pending one likewise leaves only the last bit to distinguish. This gives the extra batch within the total probe budget. When 16 divides n, the additional batch can be avoided. A possible one at n requires all preceding 15 bits to be ones. In particular the site n−8 must hit. By the end of the batch for n−7 through n−5 that site is known. If zero, the final site is zero so two parallel probes on the last triple suffice. If one, it already forces every site up to n−1, so just probe the last site. The same reasoning applies when the final lowbit exceeds 16.

**Lower bound.** On the free odd cube of rank R=ceil(n/2), a batch of t≥1 probes can be answered while retaining a subcube of rank at least R−floor(log₂ t)−1, by choosing an untouched prefix of that many removed coordinates (or retaining one target when the bound is negative). Since floor(log₂ t)+1≤t with equality only at 1 and 2, the rank budget permits at most two probes per batch along this adversarial path, giving ceil(R/2). If R is even and only R/2 batches are used, every such batch must have exactly two probes.

When the exception applies put d=h(n), either four or eight. Take independent odd bits through n−d, all intervening evens zero, followed by any compatible d-site suffix. This is legal since n−d is a multiple of d and the final lowbit is d. The sublanguage contains the full odd cube. For each earlier pair of odd bits choose a prefix missed by the two probes, retaining the entire arbitrary d-site suffix. Queries failing to reach the chosen pair have constant replies on its descendants. Thus the last d sites must be solved with d/2 probes in d/4 batches. For d=4 one batch requires three probes by result 34. For d=8 a two-probe first batch misses one of the three disjoint prefixes 0,10,111. Below each of 0 and 10 are two choices for site 3, followed by a free compatible triple on 5–7 with sites 4,8 zero. This gives four terminal sibling pairs. Below 111, site 4 zero gives two such pairs via the same triple, and site 4 one forces 5–7 with site 8 still free, giving a third pair. Either case needs at least three further probes. This rules out the smaller batch count.

Artifacts: results 33–34,45, `outbox.jsonl` line 48, `batch_check.py`, `batch_check.log`, `guide.md`.

### 109-THREE-50 | Exhaustive batch comparisons
Status: Open / Diagnostic  
Priority: medium

External integer checks. The mounted menu lacks a worst-case prefix-query partition solver. The local direct search grouped targets by their full response tuples for every candidate batch of distinct codewords. It agreed with result 45 on every nonempty subset of three-bit words at one through three batches (765 comparisons). Separately the recurrence evaluated all unrestricted compatible classes through 24 sites. At 24 there are 18280 words. Costs at one through seven rounds are 7447,118,31,19,15,13,12. At 16, costs start 261,21,11,8, illustrating the divisibility exception in result 49. No declared control_outcome.

Artifacts: `batch_check.py`, `batch_check.log`, `../../reading/00b_CAPABILITY_MENU.md`, `outbox.jsonl` lines 42,48.

### 109-THREE-51 | Credit testing removes the parallel saving at minimum cost
Status: Unconditional  
Priority: high

External prefix oracle. In either of result 33's credit classes of rank k≥1, achieving the minimum k probes needs k batches. For the all-prefix class take k−1 disjoint windows of 128 sites beginning at 129,257,… and then a final available odd site. In each window allow zero or a single hit at any of its 64 odd sites. Allow either bit at the last odd site. The terminal-only class contains the same experiment shifted 128 sites earlier. These are legal independent choices.

With r remaining windows including the final binary one, the remaining class contains a rank-r cube. Thus no first batch t≥3 can attain the r-probe budget, since the cube adversary of result 49 spends fewer than t ranks. When r≥2 a batch of one or two probes misses at least one of the 65 first-window choices, leaving all r−1 later windows unknown. This rules out two probes in that batch at minimum cost. Iterate to obtain the lower bound. Result 33 supplies the sequential strategy.

Artifacts: `guide.md`, `outbox.jsonl` line 50, results 32–33,49.

### 109-THREE-52 | The first saved batch costs exactly 63 additional probes
Status: Unconditional  
Priority: highest

External prefix oracle. For n=128k+1, k≥2, all-prefix credit words have Q_{k−1}=k+63. In result 51's sublanguage a batch t≥1 can be answered while discarding at most a=1+floor(log₆₅ t) windows, by fixing an unqueried prefix of a full windows when a is less than the number of windows left. Otherwise resolve the remaining ones. For b≤k batches with k=bh+s, 0≤s<b, this gives the general lower bound (b−s)65^(h−1)+s65^h: the sum of the discarded-window capacities must reach k, and the increasing successive differences of 65^(a−1) favor balanced lengths. Empty batches can be dropped. For b=k−1 the bound is k−2+65.

Probe sequentially at most k−2 times, each time taking the lexicographically first legal completion. An exact match ends the search. Otherwise each truthful first mismatch supplies another one (the proposed bit must be zero), so at least k−2 ones are known. If the determined prefix already has W≥k−1, at most one further one can occur, distinguishable by a single zero-completion probe or the forced unique completion. Otherwise W=k−2 and the known ones are isolated. A further even hit requires the preceding odd hit and forces a following one since n is odd. The resulting run of three would exceed the two remaining units of W even when its first bit was already known. Thus only isolated odd hits remain. The next one must be at or after 128(k−1)+1 and any second one only at n. Test a completion with no additional hits and every legal single hit in the 64 candidate odd positions before n. There are at most 65 probes. For each possibility before n a matching probe reports either equality or the last mismatch at n, determining that bit too. This gives the upper bound. Result 35's 257-site example realizes k=2.

Artifacts: `guide.md`, `outbox.jsonl` line 51, `probe_check.py`, `probe_check.log`, results 33–35,51.

### 109-THREE-53 | Evidence retained with the manuscript groups
Status: Open / Diagnostic  
Priority: medium

Outside SAM, source custody. All 464 entries of the four prior THREE manifests matched their retained bytes, in order 123,113,48,180. The exact submitted payloads matched native_payload in the full returns for 20 inherited tasks and six new ones. All 26 returned COMPLETED without a control_outcome field. The count of digest entries differs from the recursive file inventory because the inventories cover different files. The pairing table supplies the submitted task and full return even where a historical artifact field named only a directory or display.

Artifacts: `custody.py`, `custody.log`, `digest.tsv`, `paired.tsv`, `paths.txt`, `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/SHA256SUMS`, `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/RECEIPTS.sha256`, `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/SHA256SUMS`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/SHA256SUMS`, results 8,21,24.

### 109-THREE-54 | Exact finite credit counts by cyclic shifts
Status: Unconditional  
Priority: highest

External combinatorics of the SAM receiver. Put n=128k, 1≤k<32640, and a(r,m)=[z^m]F₇(z)^r from result 23. For words ending in zero the terminal and all-prefix counts are respectively

    Σ_{0≤m≤k} a(k,m),     Σ_{0≤m<k} (k−m)a(k,m)/k.

For odd k≥8257 add the corresponding two sums with r=k−1 blocks in place of k and upper limit m≤k−8256 for both. This gives the full answer including the terminal clipping effect. At k=8257 this adds 528385 terminal words and 528321 prefix words. The first formulas alone therefore suffice through k=8256, beyond the initial conservative range k<8256.

**Reason.** Any one at an internal multiple of 128 forces at least 255 consecutive ones, costing 32640. A final one with even k forces at least 256 ones. With odd k it forces precisely the final 128 sites since the preceding separator is zero. This costs 8256, and all internal prefixes in that last block pass whenever its last site passes and the previous blocks did. Thus the extra term uses only k−1 ordinary blocks with the indicated cap. At the first departure the remaining allowance is one, giving one all-zero choice and 64 choices per earlier block for an isolated hit, except the first block is barred under prefix testing.

Each ordinary block has a 127-site independent interior and final zero. All-prefix testing is precisely strict positivity at every boundary of the partial sums of steps 1−W_block, since the cost is already attained before the final zero. For total m<r the steps sum to S=r−m>0. Exactly S indexed cyclic shifts have strictly positive partial sums. To verify, rotate first after the last minimum, so all subsequent sums are positive. In this rotated list each level from 0 through S−1 has a last visit before the end because upward jumps are at most one. Each such visit gives a good shift and every good shift must start there: its level must be <S, and subsequent levels strictly larger. Counting rotations with indices handles periodic lists as well. This gives the factor S/r.

Artifacts: `guide.md`, `outbox.jsonl` lines 52–53, results 11 and 23, `cycle_check.py`, `cycle_check.log`, `credit_check.py`, `credit_check.log`.

### 109-THREE-55 | Two counting methods agree through 8192 sites
Status: Open / Diagnostic  
Priority: high

External independent computation. The installed menu lacks a lowbit credit counter with pending forced positions. A finite-state calculation keeps trailing length, remaining forced run and accumulated substring count. It propagates all words at the requested horizon, with a constant or moving cap. Fourteen lengths from 127 to 8192 are in credit_check.log. At n=1024 the all-prefix and terminal counts are 225706242741057 and 112640002558580033. At 8192 the bit lengths of the counts are 460 and 472, respectively. The corresponding fixed-length binary code sizes are the same, as neither count is a power of two.

Independent integer polynomial multiplication and the cyclic formula matched both exact counts at 128,256,384,512,1024,2048,4096,8192. The last ratio T/S is about 3971.063420. This comparison is within the unclipped range. No engine control was declared.

Artifacts: `credit_check.py`, `credit_check.log`, `cycle_check.py`, `cycle_check.log`, `../../reading/00b_CAPABILITY_MENU.md`, `guide.md`.

## Companion to ONE's order and peak manuscript

### 109-THREE-56 | Compact prefixes when partners change with the cutoff
Status: Unconditional  
Priority: highest

SAM arithmetic. Use the augmented peak B and total Q of ONE M71, with all primes starting at 5 paired, and all insertion steps affecting the cutoff completed. Even if both pairing and order change with X, bounded BQ/log log X on an unbounded sequence forces a limiting partition into pairs and singletons, with a subset S of its blocks whose signed history V satisfies

    ∫₁^∞ V(v)² dv/v² < ∞,    ∫₁^∞ V(v) dv/v² = 0.

A singleton here means that the partner tends to infinity along the subsequence. It contributes 1−p^(−s) if the block is selected. This supplies the compactness input for the boundary test below.

**Selection.** Put L=log X and δ=5 log L/L. Restrict attention to insertions with smaller member p≤exp(L/(log L)²). Their reciprocal mass is at least (1/2+o(1))log L because each prime up to that bound is either the smaller member or pays at most its partner's reciprocal mass. Discard the first √log L units of restricted mass in processing order and p≤log L. The remaining mass is still comparable to log L. Since Σ‖W_j‖²≤BQ there is a remaining step with p‖W_j‖² bounded. Before its insertion write V_X for the finite history and a_X=p/q, where q is its larger partner. Then

    U_X(v)=1_[1,X/p](v)·(V_X(v)+V_X(a_X v))

has bounded norm in L²(dv/v²), by the step formula, using zero below one. Its integral against v^(−2−δ) tends to zero by the M73 product argument. In detail the full integral is the predecessor product at 1+δ times (1+a_X^(1+δ))/(1+δ), with the product bounded by exp(−(1+o(1))√log L) from preceding small members alone. The discarded tail costs at most 2(X/p)^(−δ)/δ since |V_X(v)|≤v. No bound on q is needed.

**Limit.** Pass to a diagonal subsequence for a_X→a in [0,1], partner labels in the positive integers with infinity adjoined, and prior selection bits at every prime. A stabilized finite partner pair has the same selection bit at both ends. On each compact v interval the history uses only finitely many primes and stabilizes. Thus U_X→V(v)+V(av) almost everywhere. Fatou gives finite energy of the sum. For a<1 dilation has norm at most √a even on each truncated interval, giving a uniform norm bound for V by the triangle inequality. For a=1 the sum is 2V. Cauchy–Schwarz bounds the integral tails beyond T by O(1/√T) uniformly. Passing to the limit gives (1+a)∫V(v)dv/v²=0, as required.

Artifacts: `../ONE/REPORT.md` M71,M73,M75, `../ONE/core.md` M71–73, `../../reading/03_REPORT.md` O47,O56, `outbox.jsonl` lines 54–57, `guide.md`.

### 109-THREE-57 | Missing prime phases and the cost of sparse pairing
Status: Unconditional  
Priority: highest

SAM arithmetic. In result 56 let C(s)=Σ(pq)^(−s) over the limiting two-element blocks and let A_γ(σ)=Σ p^(−σ)(1+cos(γ log p)) over all primes in omitted blocks. For each critical zero 1/2+iγ of multiplicity m, σ=1/2+δ and δ↓0, a necessary condition is

    C(σ)+Re C(σ+iγ)−A_γ(σ)−(m−1)log(1/δ) → +∞.

Thus bounded BQ/log log X forces ordinary RH with simple critical zeros. If the sums of (pq)^(−1/2) over pairs with pq≤X stay bounded, BQ/log log X must diverge, even for changing pairings. A fixed example is to pair the least unused prime at step i with an unused prime exceeding 4^i. For consecutive pairing the condition requires A_γ(σ)≤(1/2)log(1/δ)−ω(1) for each fixed ordinate, by the T53 paired correction. This strengthens the condition in FOUR M4.90 by retaining the nonnegative phase defect of missing primes. It does not settle whether bounded cost ratio can occur for consecutive pairing with only simple critical zeros.

**Derivation.** Write F_S(s)=s∫V(v)v^(−s−1)dv. It is analytic in Re s>1/2, vanishes at 1, and at each fixed t satisfies F_S(σ+it)=o(δ^(−1/2)): split off a fixed compact interval and apply Cauchy–Schwarz to the arbitrarily small energy tail. The full product F has the form

    F(s)=ζ(s)^(−1) [(1−2^(−s))(1−3^(−s))]^(−1)
          · exp(−C(s)+R(s)),

where R is bounded for Re s≥1/2. This follows by expanding the log of (1−p^(−s)−q^(−s))/[(1−p^(−s))(1−q^(−s))] after the first mixed term. The remainder is O(p^(−3/2)) for p<q, and even the smallest pair has p^(−1/2)+q^(−1/2)<1. Singletons require no correction.

The missing inverse D=F_S/F is a Dirichlet series with nonnegative coefficients on Re s>1. Its real continuation has no singularity for s>1/2: at 1 the zero of F_S removes the pole of ζ. By positivity it converges on that half-plane. Indeed if the abscissa were larger, the Taylor series centered just to its right would extend a positive distance past it, and expansion on the real left radius with nonnegative terms would give convergence there. Hence Σ_missing p^(−σ)<∞ at every σ>1/2. The absolutely convergent inverse product cannot vanish inside, so a right zero of ζ would force a pole in F_S, impossible.

The expansion of log D now has linear term Σ_missing p^(−s) and uniformly bounded remainder down to the boundary, using convergence at 3/4 to bound Σ_missing p^(−1). Consequently log(D(σ)|D(σ+iγ)|)=A_γ(σ)+O(1). Multiply the real and complex estimates for F_S. The real ζ value at 1/2 is finite and nonzero, and the shifted inverse ζ contributes order δ^(−m). The displayed necessity follows from the little-oh estimates. Finally 2C(σ)≤Σ_p p^(−2σ)≤log(1/δ)+O(1), so m≥2 is impossible. A bounded mixed sum passes to the limit by finite truncations and contradicts the necessity even for m=1. Positive critical ordinates are available in FOUR F156–163. For consecutive pairs, replacing (pq)^(−s) by the average of p^(−2s),q^(−2s) costs O_s(1) by disjoint intervals and the integral of the derivative. At 1+2iγ use the paired continuation in T53.

Artifacts: result 56 sources, `../../reading/05_REPORT.md` T53,T59, `../../reading/06_REPORT.md` F156–163, `../FOUR/outbox.jsonl` general pairing necessity note, `../ONE/outbox.jsonl` M75 compactness note, `outbox.jsonl` lines 54–57, `guide.md`.

### 109-THREE-58 | Why the first real-axis argument needed correction
Status: Open / Diagnostic  
Priority: medium

The initial note assumed a nonzero real boundary value for the complete consecutive product. The T53 correction contributes a factor of order √δ. Hence D(1/2+δ)=o(δ^(−1)), and a simple pole does not yield the initially proposed contradiction from the reciprocal bound alone. The sparse-pair case and the multiple-zero obstruction survive in result 57. The isolated 0.65 integral in the preliminary peer discussion is superseded in ONE M74 and is unused here.

Artifacts: `outbox.jsonl` lines 54–57, `../../reading/05_REPORT.md` T53, `../ONE/core.md` M74, `guide.md`.

### 109-THREE-59 | A quantitative obstruction from radial square integrability
Status: Unconditional  
Priority: highest

SAM paired arithmetic. In results 56–57 write L=log(1/δ), σ=1/2+δ, P_γ(L)=C(σ)+Re C(σ+iγ), and A_γ(L) for the same missing-prime defect evaluated at σ. For each critical ordinate the bounded-ratio hypothesis requires

    ∫₁^∞ exp(A_γ(L)−P_γ(L)) dL < ∞,
    P_γ(L)−A_γ(L/2) ≥ log L + ω(1).

Here ω(1) denotes a term tending to positive infinity. Thus even a diverging phase mass bounded above by log L plus a constant on a subsequence excludes bounded BQ/log log X. For consecutive pairs put M=Σ_missing p^(−σ). Then also M−L/2→+∞ and L−M→+∞. The lower constraint comes from log |D(σ+iγ)|≥−M+O(1) together with T53 and the critical pole. The upper constraint uses D(σ)=exp(M+O(1)) and the real-axis square-root factor.

**Radial estimate.** With f(u)=V(exp u)exp(−u/2), the function F_S(σ+it)/(σ+it) is the Laplace integral of f(u)exp(−itu) at δ. Its squared modulus integrated over 0<δ<1 is at most π‖f‖₂². Indeed integration of the absolute double-integral majorant gives the kernel 1/(u+v). Apply 2|f(u)f(v)|≤|f(u)|²√(u/v)+|f(v)|²√(v/u) and integrate, using ∫₀^∞x^(−1/2)/(1+x)dx=π. For fixed t the omitted factor σ+it is bounded. Cauchy–Schwarz gives integrability in δ of the absolute product at 0 and γ. The factorizations of result 57 with m=1 show that this product is comparable to δ^(−1)exp(A_γ−P_γ). Change variables to L. Both sums A_γ and P_γ are nondecreasing because each has nonnegative coefficients. Integrating on [L/2,L] gives the second estimate.

Artifacts: `guide.md`, `outbox.jsonl` lines 57–59, results 56–58, `../FOUR/outbox.jsonl` M4.90–93 for phase-constrained examples.

### 109-THREE-60 | Diverging phase mass still too small for a bounded schedule
Status: Unconditional  
Priority: highest

SAM paired arithmetic. There are permanent pairings with P_γ(L)∼(3/4)log L for **every fixed nonzero** γ. They have diverging phase mass, yet BQ/log log X→∞ uniformly over their processing orders by result 59. This distinguishes radial integrability from mere divergence of P_γ. The example is a matching of the whole prime inventory from 5 upward.

**Construction.** For all large integers n take an even number of primes in [exp n,exp(n+1)), rounding (3/2)(e−1)e^n/(n log n) down to even. Choose them at equally spaced ranks among the primes in the bin, and pair consecutive chosen members. The prime number theorem gives enough primes and the empirical distribution of log offsets x=log p−n tends to e^x dx/(e−1) on [0,1]. Indeed each fixed subinterval has that limiting fraction by subtraction, and the rank selection changes cumulative fractions by o(1). Pairing neighbors changes each bounded smooth two-offset average from its diagonal evaluation by o(1) since all disjoint offset gaps sum to at most one. From the remaining primes pair the least unused one at step j to the least available larger prime exceeding 4^j. These pairs add a bounded amount even at σ=1/2.

Thus the paired series at σ+iγ has bin contributions

    exp(−2δn−2iγn)/(n log n) · [(3/4)∫₀¹ exp(−2iγx)dx + o(1) + O_γ(δ)].

The unphased sum of the weights is log L+O(1) by splitting at n=1/δ and bounding the exponential tail. For γ≠0 either exp(−2iγ)≠1, giving bounded oscillatory sums by partial summation, or the integral vanishes. The o(1) coefficients contribute o(log L) by discarding a fixed initial range. This proves the two asymptotics used in P_γ. The earlier simpler selection of 2 floor(e^n/(2n log n)) arbitrary members in each bin already gives (1/(2e)+o(1))log L≤C(σ)≤(1/2)log L+O(1) by endpoint bounds and a summable rounding error. Since P_γ≤2C(σ), that construction also precludes a bounded ratio.

Artifacts: `guide.md`, `outbox.jsonl` lines 60–61, results 56–59. Related phase examples in `../FOUR/REPORT.md` M4.90–93 and the cost comparison in `../ONE/REPORT.md` M71–78.

### 109-THREE-61 | A forced one-plus-sixty-five split at 385 sites
Status: Unconditional  
Priority: high

External finite example for results 45 and 52. For n=385 every admissible hit is odd. An even hit would force at least three consecutive ones with cost six, above the total allowance three. Hence the entire prefix language consists of at most three chosen odd sites, with the jth at or beyond 128j+1. Direct enumeration gives 12482 words. The compressed trie has 6241 terminal sibling pairs, and exactly one optimal two-batch size split, one probe followed by at most 65 probes. Three sequential probes suffice with full adaptation.

The local integer check lists the actual site sets and builds each split at the first varying site, computing terminal pairs by disjoint child addition or one for a single pair. For each second budget r=0,…,66 it counts the minimal subtrees whose terminal counts exceed r by result 45. The unique minimizing pair of costs is (1,65), larger r cannot improve total 66. Independent cost propagation in result 55 gives the same word count. The menu has no direct operation on this trie.

Artifacts: `credit_rounds.py`, `credit_rounds.log`, `credit_check.py`, `credit_check.log`, `guide.md`, results 45,52,55.

### 109-THREE-62 | Reproduction of the manuscript evidence
Status: Open / Diagnostic  
Priority: medium

Outside SAM, local execution record. The pre-consolidation snapshot contains 331 inherited and 61 Run 109 entries. Fifteen independent replay commands reproduced the corresponding saved standard output byte for byte. Replay reuses the six full native returns. It does not resubmit keys. The execution register names each script and retains a digest of its stdout. The earlier display and calculation faults remain in entries 22,36,43 and 44.

The consolidated register retains 403 entries, including the present record. The validation script checked each source block verbatim, all twelve previous titles, eighteen topic headings, ten sets of proposal fields and the native keys. Its first heading matcher skipped the “Joint contribution” prefix on J1. Including that prefix resolved the count without changing the proposal.

The extended replay reproduced eight additional logs byte for byte, including the failed assertion of 43 and the superseded computations in 36 and 70. Seven exited normally and the original leaf-cost control exited with status 1 as recorded. The initial replay comparison flagged a difference on that control because it compared only standard output against a file also containing the traceback. Comparing the concatenated output and diagnostic streams restored agreement without modifying the archived script or log. This is a replay-format correction.

Artifacts: `replay_extended.py`, `replay_extended.log`, `replay_extended_first.py`, `replay_extended_first.log`, results 36,43,68–71, `validate_index.py`, `index_check.log`, `replay.py`, `replay.log`, `evidence_rows.py`, `evidence_rows.tsv`, `evidence_rows.log`, `at_shift/guide.md`, `at_shift/REPORT.md`, `at_shift/MANUSCRIPT_INDEX.md`, `at_shift/reading_order.md`, `at_shift/build.py`, `at_shift/evidence_rows.tsv`, `shift.sha256`, and scripts and logs in entries 8,13,21,24,35–39,41–43,50,53,55,61.

### 109-THREE-63 | Delaying a small pair until after a large prime band
Status: Unconditional  
Priority: highest

SAM paired arithmetic, J1. Use the augmented peak B, relative step cost b_j and sum Q of ONE M71. Suppose the processed pairs before step j consist of an active core on X^o(1) primes with M2.108 exponent tending to e, plus finitely many disjoint bands at X^(a_i+o(1)) of cardinalities X^(b_i+o(1)), 0<b_i≤a_i<1, with unit weights and no pairing between core and bands. For nonnegative integer tuples h write A=Σh_i a_i and C=Σh_i b_i. Exclude A=1 and define D=max_{A<1}[2C−A+(1−A)e]. Allow ties provided that at each winning A all maximizing tuples there have the same parity of Σh_i. Opposite signs at distinct scales are permitted. If the next pair p<q has p=X^o(1), then log b_j/log X→0 and liminf log(BQ)/log X≥D. For example, first process internal pairs from an even number X^(2/5+o(1)) of primes in [X^(2/5),2X^(2/5)], then insert (5,7). With empty core the degrees 0,1,2 give exponents 0,2/5,4/5. This order cannot attain any fixed power saving in Q.

For the predecessor history V, the unaugmented squared norm in dx/x² has exponent D at both X and X/p by TWO M2.116 for a unique winner and M2.118–120 for the stated ties. Indeed log(X/p)∼log X preserves the band parameters and the core exponent by M2.111, and V=1 below five on [1,5) absorbs the augmentation. The step changes V by −V(x/p)−V(x/q), taking zero below one. The triangle inequalities give (1−√(p/q))‖V‖_(X/p)≤√p‖W_j‖_X≤2‖V‖_(X/p). The lower factor is at least 1/(2(p+1)). Thus the numerator and denominator of b_j have the same exponent D. Finally BQ≥‖W_j‖². The same deduction applies whenever the two cutoff norms share an exponent, independently of how ties are resolved.

Artifacts: `guide.md`, `outbox.jsonl`, `../TWO/REPORT.md` M2.108–111,113–121 with its source register, `../ONE/REPORT.md` M71 and R108 O47, `../TWO/outbox.jsonl`. Analytic deduction.

### 109-THREE-64 | The cost of a pair changes when a product no longer fits
Status: Unconditional  
Priority: highest

SAM paired arithmetic, J1. In result 63 allow the next smaller prime p=X^(c+o(1)) for fixed 0≤c<1. Use the same prefix parameters and set

    E(t)=max_{A<t} [2C−A+(t−A)e].

At both t=1 and t=1−c exclude tuples with A=t and require the same parity at each maximizing scale as in 63. Then log ‖W_j‖²/log X → E(1−c)−c and log b_j/log X → E(1−c)−c−E(1). For the unit band of result 63 the relative exponent is −c for c<1/5, −c−2/5 for 1/5<c<3/5 and −c−4/5 for 3/5<c<1. The two jumps correspond to losing degree two and then degree one. At equality the positions of products relative to the cutoff matter. This provides a schedule comparison at a given prefix, without requiring an optimized continuation.

**Derivation.** The predecessor norm through X^t or X^(t+o(1)) has squared exponent E(t) relative to X. In M2.116–120 divide the band exponents by t and multiply the output exponent by t. The core exponent relative to the shorter cutoff is unchanged because the defining log mass threshold changes by a bounded positive factor. Comparing at fixed σ on either side of the limiting mass root absorbs this factor by restricting to sufficiently large primes, as in M2.111. Bands beyond the shortened cutoff drop out, including just one member of a paired block if appropriate. For q>2p the reverse triangle in 63 gives the claimed step exponent immediately.

For q≤2p work at X and multiply the packet polynomial by p^(−s)+q^(−s). Each surviving tuple contributes at scale A+c with absolute mass exponent C and unchanged sign up to the common minus. The summatory function is exactly the two dilations in the step, since p and q are outside the prefix. Each term has squared exponent 2C−(A+c)+(1−A−c)e by M2.114 after normalizing its dilations by X^(A+c). This calculation uses the unaugmented norm even when the exponent is negative. Lower exponents drop by the triangle inequality. Winning packets at each scale have one sign. In M2.119 the differentiated factor includes both p and q. In M2.120 the surviving scales all shift by c, so the Vandermonde differences are unchanged. Its lower bound through X^(1−δ) loses only δe in the squared exponent for every sufficiently small fixed δ>0. Sending δ to zero finishes the calculation. No lower bound on the relative prime gap enters this case.

**Boundary counterexample.** For the unit band take c=1/5 or 3/5 and d=2 or 1 respectively, so 1−c=2d/5. Compare p in [X^c/16,X^c/8] with p in [2X^c,3X^c], always taking q>2p from outside the band. Such primes exist for large X by prime counting. The first cutoff X/p is at least 8X^(2d/5), so all degree d products fit below half the cutoff. On the upper half the degree d count X^(2d/5+o(1)) dominates the earlier degrees, giving squared exponent 2d/5 by integration. In the second case no degree d product fits. The last surviving degree d−1 gives exponent 2(d−1)/5 on a constant-factor interval just above its products, using [1,2] for degree zero. For either case the corresponding upper bound follows by integrating each degree from its minimum possible product with the total count as bound. The reverse triangle for q>2p preserves the difference. Thus the relative cost exponents at the very same c differ by 2/5. This realizes both adjacent values in the example.

Artifacts: `guide.md`, `outbox.jsonl`, result 63, `../TWO/REPORT.md` M2.108–121, `../ONE/REPORT.md` M71. Analytic deduction.

### 109-THREE-65 | The accumulated cost of processing a single band
Status: Unconditional  
Priority: highest

SAM paired arithmetic, ONE-J §2. Start with the empty prefix. Process M≥1 disjoint pairs internal to [P,2P] in arbitrary order, with P=X^a, fixed 0<a<1 and 1/a nonintegral. Write k=⌊1/a⌋, V_m for the history after m pairs, E_m=1+‖V_m‖² in dx/x² on [1,X], W for the next jump and b_m=‖W‖²/E_m for m<M. Uniformly with constants depending only on a,

    E_m ≍ Σ_{d=0}^k (m²/P)^d,     b_m ≍ 1/(P+m²),
    Q_M=Σ_{m<M} b_m ≍ min(M/P,1/√P),     B_M=max_{m≤M} E_m ≍ 1+(M²/P)^k.

At a=2/5 and M=P^(1+o(1)), the prefix product B_M Q_M has exponent 3/5 relative to X. Insert (5,7) immediately afterward and its exponent becomes 4/5. Indeed the new jump has squared norm comparable to E_M by the same degree bounds through X/5 and the reverse triangle in 63. The next energy is at most a constant times E_M. This quantifies the extra cost of one delayed pair before completing the schedule.

**Derivation.** A degree d term uses d different blocks and one of two primes per block. Its unsigned count is N_d=2^d binom(m,d), all of one sign, on [P^d,(2P)^d]. Only d≤k can fit. For the jump the counts at degree d+1 are 2N_d, d<k. Integrating each squared cumulative count from its first possible argument bounds the total squared norm above by (k+1) times the sum of squared counts divided by the corresponding P powers. For m≥√P the top degree dominates earlier counts on [ (2P)^k, 2(2P)^k ], entirely below X for large X. This gives the matching lower bounds for energy and jump. For m<√P use the augmentation and the two first-degree jumps on [2P,4P]. Thus ‖W‖² ≍ P^(−1) Σ_{d<k}(m²/P)^d. Division and summation give the assertions.

**Narrow band constant.** If all primes lie in [P,(1+o(1))P] uniformly and M/√P→T in (0,∞], put H_j(t)=Σ_{d=0}^j (2t)^(2d)/(d!)². Then

    √P Q_M → ∫₀ᵀ 4 H_{k−1}(t)/(1+H_k(t)) dt.

For m/√P→t finite, each degree d contributes N_d² P^(−d)(1+o(1)) to the squared norm, since its jumps all lie within relative o(1) of P^d and X/P^d→∞. Mixed terms of degrees d<r are O(P^((d−r)/2)) by integration from P^r. The same calculation for the jump after multiplication of its squared norm by P gives 4H_{k−1}(t), while E_m tends to 1+H_k(t). The bound P b_m≪1/(1+m²/P) justifies the integral including an infinite upper limit.

Artifacts: `guide.md`, `outbox.jsonl`, results 63–64, `../../reading/03_REPORT.md` line 1084 and `../ONE/REPORT.md` M71 for the cost definition. Direct count and integration.

### 109-THREE-66 | Optimal order for two bands with an exact cancellation
Status: Unconditional  
Priority: highest

SAM paired arithmetic, ONE-J §2 and TWO P11. Let X=P^(5/2), fix sufficiently small δ>0 as in TWO M2.123 with δ<1/3, and fix 0≤η≤δ. Choose M even by rounding P^(1−δ)/(2 log P) down to an even integer. Use M primes in [P,P+P^(1−δ)] and C=M(M−2)/2 primes in [P²+4P^(2−η),P²+5P^(2−η)]. Pair within each band, with arbitrary internal matching. The retained short interval bound supplies both populations. Here C is even and exactly counts allowed low products of degree two. For the prefix comprising these two bands, with Q the sum of relative squared jumps as in 65,

    min_orders Q ≍ Q_upper-first ≍ P^(η/2)/M,      Q_lower-first ≍ P^(−1/2).

Both orders have peak ≍C²/P² and common terminal energy ≍C²/P^(2+η). Thus the upper-first order attains the optimal order of Q for this prefix, saving a factor ≍M/P^((1+η)/2). No assertion of optimal peak or cost after inserting other primes is needed. The exact count replaces the singleton count in M2.122 because a product using both members of one low pair is absent.

**Energy estimates.** After m low pairs and n upper primes write D_m=2m(m−1). Mixed and triple products are beyond X. The history is the unit minus the low and upper prime staircases plus the low product staircase. Low products finish by P²+3P^(2−δ), before the upper primes, and the joint window has length at most 5P^(2−η). Integrating on each region in dx/x² gives

    E(m,n) ≪ 1+m²/P + [(D_m−n)²+(D_m+n)² P^(−η)]/P².

The lower bound from the plateau between low products and upper primes is ≫D_m² P^(−2−η) when m is large. After the upper primes there is a full interval [7P²,8P²] below X with value 1−2m+D_m−n. These give the claimed terminal and peak estimates, using M²≫P^(1+η). A low insertion has squared jump ≍1/P+m²/P² uniformly in n by 65 since its upper interactions vanish. An upper insertion has squared jump ≍P^(−2).

**The two orders.** Starting with the upper band costs ≍1/P by 65 at scale P². With n=C, for m≤M/4 the final plateau gives E≫C²/P². For m≥M/4 put s=M/2−m. The gap and final plateaus give E≫[M⁴ P^(−η)+M²s²]/P² since C−D_m≍Ms for s>0. Thus the low phase costs at most a constant times

    1/M + Σ_{s≥1} 1/(M²P^(−η)+s²) ≪ P^(η/2)/M.

In reverse order the low phase costs ≍1/√P by 65, and throughout the upper phase the gap plateau alone bounds its total cost by O(P^η/C), negligible here.

**Arbitrary interleaving.** Let m be the first low count at least ⌈√P⌉ for which D_m≥n immediately after that low insertion. It exists at the latest on the final low insertion. Set r=⌊min(m/2,max(√P,mP^(−η/2)))⌋. At each of the r preceding low steps, including the one reaching m, the pre-step count i lies in [m−r,m−1]. The number n_i of upper primes then present satisfies n_i≤D_m by monotonicity. If i≥⌈√P⌉, minimality gives n_i>D_i, hence |D_i−n_i|≪mr. If i<⌈√P⌉ then m=O(√P) and the same bound follows from r≍m. The energy estimate yields E(i,n_i)≪m²r²/P², while the low jump has squared norm ≫m²/P². The r steps cost ≫1/r in total, hence ≫P^(η/2)/M. This lower bound uses only the permitted internal pairings and applies to every interleaving.

Artifacts: `guide.md`, `outbox.jsonl`, result 65, `../TWO/REPORT.md` M2.122–124, `../ONE/REPORT.md` M71,81. Analytic paired construction. The singleton pilot in M2.124 tests a different count.

### 109-THREE-67 | The sharp price of pairing like quantiles
Status: Unconditional  
Priority: highest

SAM paired arithmetic, ONE-J §2. In ONE M82 keep the limiting marginal flow fixed and use any fixed band [P,HP], H>1. Let M/√P→T∈(0,∞), X/P^k→L∈(0,∞], X/P^(k+1)→0. At L=∞ the largest limiting √P Q_M is at most 2(H+1)/(H+3) times the smallest, independently of the degree k. For H=2 this gives the sharp 6/5 of M83. The bound also applies to peak times cost, since the limiting peak is common. For finite L a factor 2 always suffices. At k=1 and L>1 the sharp factor is 2(A+B)/(A+3B), with A=1−1/L, B=max(0,1/H−1/L). Thus the factor 2 occurs for 1<L≤H. At k=1 and L≤1 all limiting costs vanish.

**Derivation.** At time t let R denote the degree d−1 multiplicative convolution of the cumulative prime marginal divided by (d−1)!, using the unit atom for d=1. For a scaled prime u put f_u(z)=R((0,1/(uz)]) on z≥ℓ_d, where ℓ_k=1/L and other ℓ_d=0. The M82 kernel argument works verbatim on [1,H] since each rescaled product still has compact support. The degree d cost of a pair u≤v before division by the common energy is ‖f_u+f_v‖² in dz. Pairing like quantiles instead has cost averaged from 2(‖f_u‖²+‖f_v‖²) over the original joint distribution. Their difference is the average of ‖f_u−f_v‖². Write U=‖f_u‖² and V=‖f_v‖². Since f_u≥f_v≥0 the pair cost is at least U+3V. This gives factor 2. For ℓ_d=0, a change of variable gives U=(v/u)V≤HV, yielding the stated smaller factor after summation and integration. The same comparison extends through T=∞ when the band has no truncation at degree k, by the tail estimate of 65 with 2 replaced by H.

**Attainment.** At k=1 the two functions are nested indicators. Thus the lower bound U+3V is exact and U≤A, V≥B for finite L>1. Take equal populations tending to the two endpoints, alternating like pairs versus pairing across the band. These have identical limiting marginal flow and attain the factor in both cutoff regimes. For each fixed k>1 and L=∞, taking T down to zero recovers the same supremum because all degrees d≥2 contribute O(T³) in total and degree one contributes order T. This compares pairing at fixed marginal flow. Result 66 varies the processing order between bands, which changes that flow.

Artifacts: `guide.md`, `outbox.jsonl`, result 65, `../ONE/REPORT.md` M82–83, `../ONE/core.md`, `../ONE/papers.md`, `../ONE/outbox.jsonl`. Analytic comparison.

### 109-THREE-68 | How many closest sign records are there?
Status: Unconditional  
Priority: highest

SAM arithmetic and symbolic dynamics. In result 37 with unit Hamming cost let N_J count distinct compatible words at the exact minimum distance from the F132 row, without a credit restriction. On RH the row is eventually zero and N_J=1. Off RH,

    lim log₂(N_J)/J = (1/128) Σ_m (a_m+b_m ρ) log₂ m
                     ∈ (0.1092594041381052737936, 0.1092594041381052737937).

The 35 triples (m,a_m,b_m) are listed in `nearest.log`. The extremes of the local multiplicities are 1296 and 59829. This distinguishes multiplicity of exact best approximations from the size of the whole compatible language in C3.

**Local calculation.** Carry an optimal count with the gap G in result 37. Each leaf has count one. With child counts A,B and raw split advantage g=G_left+G_right+1−2x, the count is AB if g>0, one if g<0, and AB+1 at equality. Filling and splitting have different central bits. In every ideal 127-site interior g≥0 at all internal nodes by direct phase enumeration. The rational endpoint calculation of 39 adds the interval lengths with the same count m to get a_m+b_mρ, and verifies total length one. For m=2^k x with 1≤x<2, enclose log x by twice the odd series in t=(x−1)/(x+1) through power 51, with remainder at most 2t^53/[53(1−t²)]. Apply the same enclosure at x=2 for conversion to bits.

**Exact global optimizers.** Partition into complete 128-site blocks and a tail. Only o(J) interiors fail to be ideal by 37. Take independent interior minima with zero separators and erase the tail as a feasible benchmark. Every output one at a separator forces the preceding interior full and can save at most one on that separator. Thus every global minimizer pays at least 26 above the benchmark per such separator with ideal preceding interior, offset only by o(J) other separator savings and a bounded tail. The number of nonzero separators is uniformly o(J), giving only exp(o(J)) separator patterns by the binomial bound. Moreover the number of ideal interiors forced full by **any** of these separators is o(J), since each costs at least 27. By the dyadic intervals of result 11 a separator forces whole interiors, and a nonseparator forces sites only in its own interior. Fix the separators and tail of one optimizer. All untouched interiors can independently take every local minimum and must be locally optimal. The exceptional interiors contribute at most exp(o(J)) choices. Thus log₂ N_J differs from the sum of log₂ local counts over ideal interiors by o(J), even with a final incomplete block. Result 37 gives the phase frequencies.

Artifacts: `nearest.py`, `nearest.log`, `weighted.py`, `native_evidence/THREE109_TREE_BASE.json`, `tree_BASE.json`, `tree_BASE.submitted.json`, `tree_BASE.return`, `guide.md`, `outbox.jsonl`, results 11,21,36–39 and their source paths. The independent integer and rational calculation adds tied counts and entropy integration to the recurrence of 39. The native menu has no such combined operation.

### 109-THREE-69 | A constant distance can hide a jump in the number of minimizers
Status: Unconditional  
Priority: highest

SAM sign records. Off RH with the cost of 37, the optimum per site is 1/4 for λ≥1. Yet log₂ of the exact optimizer count per site tends to 0.109259404138105273… at λ=1 and 0.084523299885511304… at every λ>1. The uniform choice among all exact optimizers at λ=1 inserts ones at previously zero even sites at limiting density 0.0153492281755… in probability. The possible limiting densities form the full interval [0,0.06317604518826…]. Above one the limiting density is zero, with exponentially many ties still possible. For example, both 100 and 111 are optimal for input 110 on a three-site interior at λ>1. On RH the all-zero input has a unique zero-cost compatible output for all λ, since any even output one forces a preceding odd one.

Apply 68 using raw split advantage G_left+G_right+λ(1−x)−x and gap at least six at each ideal block root. Track minimum, maximum and total number of insertions over tied choices. For a split the extremes add and the sum is S_left N_right+S_right N_left. At a tie include one further choice with insertion count equal to the number of even input zeros in the interior. Conditional on any optimal separator pattern and tail, the untouched interiors are independent under uniform choice, with bounded contributions. Their normalized sum has conditional variance O(1/J), and their means differ from the phase average by o(1) uniformly, by the exceptional-block bound of 68. Every intermediate limiting density follows by switching one untouched interior at a time from minimum to maximum, changing the sum by at most 63. Between consecutive breakpoints of 38 the average cost is affine. Every local cost is concave with positive phase weight, so each is affine there too, and a minimizing affine choice at any interior price minimizes throughout that open interval.

Below, after the price, the next two integers bracket the entropy multiplied by 10^18. The last three columns give decimal estimates of minimum, uniform mean and maximum insertion densities. A price strictly between successive breakpoints represents its entire open interval. The last row represents all λ>1.

```text
0 14420407237251533 14420407237251534 0.07120831941546554 0.07655550022261826 0.08556340578488968
1/12 6916680584534460 6916680584534461 0.07120831941546554 0.07120831941546554 0.07120831941546554
1/6 7434746228811637 7434746228811638 0.06986960704426533 0.07013734951850537 0.07120831941546554
5/24 7362918041601199 7362918041601200 0.06986960704426533 0.06986960704426533 0.06986960704426533
1/4 7880983685878377 7880983685878378 0.06897713213013185 0.06915562711295854 0.06986960704426533
7/24 7809155498667938 7809155498667939 0.06897713213013185 0.06897713213013185 0.06897713213013185
1/3 8845286787222294 8845286787222295 0.06763841975893163 0.06790616223317167 0.06897713213013185
11/30 8701630412801417 8701630412801418 0.06763841975893163 0.06763841975893163 0.06763841975893163
2/5 9219696057078595 9219696057078596 0.06652282611626478 0.06674594484479815 0.06763841975893163
9/20 9147867869868156 9147867869868157 0.06652282611626478 0.06652282611626478 0.06652282611626478
1/2 10726837967947257 10726837967947258 0.06429163883093109 0.06491637127082452 0.06652282611626478
11/20 10263461512535005 10263461512535006 0.06429163883093109 0.06429163883093109 0.06429163883093109
3/5 10781527156812182 10781527156812183 0.06317604518826424 0.0633991639167976 0.06429163883093109
4/5 10709698969601744 10709698969601745 0.06317604518826424 0.06317604518826424 0.06317604518826424
1 109259404138105273 109259404138105274 0.0 0.015349228175518528 0.06317604518826424
2 84523299885511304 84523299885511305 0.0 0.0 0.0
```

Artifacts: `price_counts.py`, `price_counts.log`, `nearest.py`, `nearest.log`, `native_evidence/THREE109_TREE_BASE.json`, `guide.md`, `outbox.jsonl`, results 37–39,68. Independent rational enumeration as in 68.

### 109-THREE-70 | Lost rational precision in multiplicity weights
Status: Control / Failed-as-declared  
Priority: low

External computation. The initial enumeration divided integer phase coefficients by the integer width using ordinary division, introducing binary floating point into the supposed enclosure. Its λ=1 scaled lower endpoint 109259404138099088 disagreed with 68. Explicit rational weights restored 109259404138105273, consistent with the finer independent calculation. Discard every initial enclosure and use result 69. This local control has no native control_outcome.

Artifacts: `price_counts_initial.py`, `price_counts_initial.log`, `price_counts.py`, `price_counts.log`, `nearest.log`, `guide.md`, results 68–69.

### 109-THREE-71 | Independent check by fixing the number of insertions
Status: Open / Diagnostic  
Priority: high

Outside SAM, finite numerical verification of 69. Instead of propagating optimal counts at one price, keep the minimum non-insertion loss and multiplicity at each exact insertion count. Splitting adds losses plus the deleted central bit, convolves counts and retains ties. Filling contributes one candidate at its exact count. The independent 75-digit decimal calculation obtained π by arithmetic–geometric iteration, log 2 by decimal logarithm and the 127-bit words by direct midpoint tests on 255 intervals. All 16 entropies fell inside the 10^−18 brackets in 69. All 48 insertion-density statistics agreed within 2×10^−16. The unit entropy starts 0.10925940413810527379365176. This check uses the same compatibility grammar with a different state and evaluation method.

Artifacts: `budget_check.py`, `budget_check.log`, `price_counts.log`, `guide.md`, result 69. No native operation for the budget-indexed tree recurrence.

### 109-THREE-72 | Simultaneous limits on walk credit and even insertions
Status: Unconditional  
Priority: highest

SAM arithmetic. With the F132 input let I_j count changes of input zero to one at even sites through j. Charge one for every other change and zero for such insertions. Require W_j≤dj and I_j≤zj for fixed d,z≥0, checking each restriction at the endpoint or at all prefixes independently. Off RH the four choices have the same limiting minimum loss per site,

    max_{0≤λ,γ≤1} [P_λ(γ)−γd−λz],

using the finite calculation in 41. With no W constraint this reduces to max_{0≤λ≤1}[D(λ)−λz] from 38. The loss is 1/4−z up to z=0.06317604518826… and stays at D(0) from z=0.07120831941546… onward, with endpoints −57/64+93ρ/32+(3ρ−1)Σ c_t and −57/64+93ρ/32 respectively. The intervening six slopes are the negatives of the six interior prices in descending order. On RH the zero word gives zero eventually.

**Derivation.** Form the phase-weighted polytope of triples (W,I,loss) in the independent block construction of 41. Linear programming duality gives the formula initially with both multipliers nonnegative and unrestricted. At γ≥1 all-zero output attains the penalized minimum. At λ≥1 it is independent of λ: for each ideal block the choice retaining only odd hits attains unit Hamming optimum by M4.66, and costs exactly its retained count in W. For γ≤1 the lower bound is the convex combination with weights 1−γ and γ of unit Hamming optimum and all-zero cost, since Hamming cost plus W dominates input one count. The odd-hit choice attains that bound with no insertion. Thus neither multiplier needs to exceed one. The separator bound of 41 applies for these prices and gives the lower estimate on actual words. For the upper estimate impose each zero budget by dropping every local option consuming that resource, as nonnegativity already requires. Mix the remaining choices with a small fraction of zero blocks, then apply the same finite periodic allocation and initial erasure as in 41 for both positive budgets simultaneously. If only insertion is constrained, omit W and set γ=0. The breakpoints follow by taking the two one-sided slopes of D at each price. The right derivative at zero is the smallest insertion density among the free minimizers in 69.

Artifacts: `guide.md`, `outbox.jsonl`, `../FOUR/REPORT.md` M4.66, results 37–42 and 68–71 with their scripts and returns.

## Inherited native returns

|Key|Operation|Status|control_outcome|Relative file|
|---|---|---|---|---|
|`THREE_EDGE_EVAL`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/THREE_EDGE_EVAL.json`|
|`THREE_EDGE_LOG`|`GEN5_LOG_EXPRESSION`|`COMPLETED`|`absent`|`../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/THREE_EDGE_LOG.json`|
|`THREE_FOLD6`|`GEN3_PARAMETRIC_CHARPOLY`|`COMPLETED`|`absent`|`../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/folded.return.json`|
|`THREE_RING_LOG5`|`GEN5_LOG_EXPRESSION`|`COMPLETED`|`absent`|`../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/log.full.json`|
|`THREE_LCMMARGIN`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/native_evidence/THREE_LCMMARGIN.json`|
|`THREE_PREFIX1`|`GEN5_LOG_EXPRESSION`|`COMPLETED`|`absent`|`../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/native_evidence/THREE_PREFIX1.json`|
|`THREE_ROOT0`|`GEN5_LOG_EXPRESSION`|`COMPLETED`|`absent`|`../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/native_evidence/THREE_ROOT0.json`|
|`THREE_ROOT1`|`GEN5_LOG_EXPRESSION`|`COMPLETED`|`absent`|`../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/native_evidence/THREE_ROOT1.json`|
|`THREE_SIGN0`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/native_evidence/THREE_SIGN0.json`|
|`THREE_SIGN1`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/native_evidence/THREE_SIGN1.json`|
|`THREE108_BOXHIGH`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_BOXHIGH.json`|
|`THREE108_BOXLOW`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_BOXLOW.json`|
|`THREE108_GRID`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_GRID.json`|
|`THREE108_LOG2`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_LOG2.json`|
|`THREE108_LOG54`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_LOG54.json`|
|`THREE108_RECT`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_RECT.json`|
|`THREE108_SADDLE0`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_SADDLE0.json`|
|`THREE108_SADDLE1`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_SADDLE1.json`|
|`THREE108_SHIFT0`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_SHIFT0.json`|
|`THREE108_SHIFT1`|`GEN5_LOG_EVALUATE`|`COMPLETED`|`absent`|`../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/native_evidence/THREE108_SHIFT1.json`|

## Run 104 · THREE source ledger

Source `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/RESULTS_INDEX.md`. Resolve filenames in this section from `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/`. Line numbers locate original records. The group tags organize reading order. Secondary uses appear in the manuscript descriptions.

# Peer THREE | Run 104 results by significance

Every item is outside SAM (analysis, statistics, mechanics or computation). All paths are relative to peers/THREE. All core scripts load samcalc_v2_1.py, a byte copy of ../../reading/01_samcalc_v2_1.py, through rotor.py. Derivations and numerical assumptions are in REPORT.md. Sections named below are locators there. Native tasks are auxiliary and have no declared controls.

Shared records include READING_NOTES.md, the reader introduction opening.md, the retained index composition fragments top.part and high.part, and the nine technical handoffs in outbox.jsonl. REPORT.md is the deliverable. Local section extracts and drafts preserve working text. The archived report-edit script repair_superseded.py.txt is text only.

The evidence manifest `SHA256SUMS` covers 123 retained files, including the calculator, scripts, logs and both full native returns. Check from `peers/THREE/` with `sha256sum -c SHA256SUMS`. The report and index are excluded.

## Highest

**C8 · 104.1 · line 56**

**TH3-1 | Longest transit of a two-barrier rotor** [PROVED]  
Status — Unconditional. Priority — highest.  
For speed Ω√(d+(sin²x−b)²), d>0 and b in [0,1], the optimum splits at d*=((√(1+U²)−U)/2)². The maximum obeys a sharp bound by G(U)d^(−1/4) for the dimensionless quarter time.  
Artifacts — REPORT.md Model and result, Reduction and uniqueness, rotor.py, rotor.log, peak.py, peak.log, outbox.jsonl.

**C8 · 104.1 · line 113**

**TH3-2 | Rotor constants** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Opposite derivative signs after 110 bisections enclose U=0.86043668612567826958…, d*=0.05262139147449677443… and G(U)=2.02080876143078455438… to 30 decimal places.  
Artifacts — REPORT.md Certificates and replay, peak.py, peak.log, rotor.py.

**C8 · 104.1 · line 189**

**TH3-3 | Vanishing first correction** [PROVED]  
Status — Unconditional. Priority — medium.  
At a=−2e, 0<e<1, the normalized period equals K(1/2)(1−e)^(−1/4), eliminating all odd powers of √e. Slopes for c=0,−1,−2,−3 were in ratio 1 to 1/2 to 0 to −1/2 in the small-e probe, with the zero-case second coefficient 0.463518669325… .  
Artifacts — REPORT.md How the calculation led here, rotor.py, rotor.log, outbox.jsonl.

**C8 · 104.1 · line 118**

**TH3-4 | Direct angular test** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Circular trapezoidal sums with annular Fourier tail 4/[√d((1+√d)^N−1)] independently verify six timing enclosures surrounding the optimum at d=.01 and .1.  
Artifacts — REPORT.md Fresh test in the original angular coordinate, direct.py, direct.log, rotor.py.

**C8 · 104.2 · line 163**

**TH3-5 | Symmetric matched family** [PROVED]  
Status — Unconditional. Priority — high.  
At shape and exponent α the scaled response solves ((1+u²)A')'=−α(1−α)A. For 0<α<1 the unique maximizing Uα increases from 0 to infinity and the merger d decreases from 1/4 to zero.  
Artifacts — REPORT.md Beyond the rotor, family.py, family.log, outbox.jsonl.

**C8 · 104.2 · line 194**

**TH3-6 | Shape-specific thresholds** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
For matched α=1/4,1/2,3/4 the critical d lies respectively in [0.118232097250,0.118232097251], [0.052621391474,0.052621391475] and [0.015951409350,0.015951409351].  
Artifacts — REPORT.md Numerical recipe, family.py, family.log.

**C8 · 104.2 · line 168**

**TH3-7 | Asymmetric matched family** [PROVED]  
Status — Unconditional. Priority — high.  
At p=α+δ>q=α−δ and ν=α an additional δ²/(1+u²) term gives a single-variable test for the weak fold. It exists precisely when p<1.  
Artifacts — REPORT.md Unequal beta shapes, skew.py, skew.log.

**C8 · 104.2 · line 199**

**TH3-8 | A matched unequal merger** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
For p=3/8,q=1/8 and exponent 1/4 the merger lies at b=0.10959012836842… and d=0.00341869237580… with widths at most 10^−14.  
Artifacts — REPORT.md Worked threshold, skew.py, skew.log.

**C8 · 104.2 · line 31**

**TH3-9 | Symmetric beta source phase diagram** [PROVED]  
Status — Unconditional. Priority — highest.  
For equal shape a the same criterion holds with p=a. Peaks move strictly inward, meet at a quartic maximum and merge exactly when (2ν+1−2a)M=D at the center.  
Artifacts — REPORT.md Independent kernel exponent, general.md, outbox.jsonl.

**C8 · 104.2 · line 26**

**TH3-10 | Unequal beta sources, arbitrary independent exponent** [PROVED]  
Status — Unconditional. Priority — highest.  
For p>q>0 and kernel (D+s²)^−ν with ν,D>0, a weaker peak exists at some width iff p<min(1,ν+1/2). There is one fold. The global maximum is always on the stronger side.  
Artifacts — REPORT.md General result, unequal.md, general.md, outbox.jsonl.

**C8 · 104.2 · line 36**

**TH3-11 | Universal critical crossover** [PROVED]  
Status — Unconditional. Priority — highest.  
As ε=1−a and δ=ν−1/2 tend to zero with ε>0, δ>−ε, D₀ is asymptotic to 4 exp[−2−log(1+δ/ε)/δ] including the continuous δ=0 value. The log-phase estimate gives a finite error bound independent of the remaining distance on the log scale.  
Artifacts — REPORT.md A universal crossover law, flow.md, central.py, crossover.py, crossover.log, outbox.jsonl.

**C9 · 104.2 · line 41**

**TH3-12 | A probability distribution for critical widths** [PROVED]  
Status — Unconditional. Priority — highest.  
For 0<ε,ε+δ<1 and |δ|<1/2, y f'=f W(f) yields strictly positive coefficients normalizing to one at the exact radius R. The integer law has infinite mean and yields D₀=−f(−Rρ) precisely in the convergence regime 2ε+δ≤1.  
Artifacts — REPORT.md The correction coefficients form a probability law, law.md, law.py, law.log, outbox.jsonl.

**C8 · 104.2 · line 46**

**TH3-13 | Endpoint escape of the weaker peak** [PROVED]  
Status — Unconditional. Priority — highest.  
At fixed 1/2≤p<1 and 0<q<p, σ=2ν+1−2p↓0 gives 1−w_f ~ k* σ^(1/p), D_f ~ t* σ^((2−p)/(p(1−p))). The uniform rescaled derivative supplies both constants.  
Artifacts — REPORT.md The weak peak escapes, edge.md, edge_constants.py, edge_constants.log.

**C8 · 104.2 · line 51**

**TH3-14 | Three-moment evolution below the grid** [PROVED]  
Status — Unconditional. Priority — highest.  
For fixed position and arbitrary positive shapes, the three unnormalized moments obey a closed linear first-order scale system with positive real-axis determinant. The certified Taylor transport for 0<ν≤1 uses bounded tails per halving. Z=DN keeps the center sign resolvable even below grid spacing.  
Artifacts — REPORT.md Going below the arithmetic grid, flow.md, transport.py, transport.log, central.py, central.log, fast.py.

**C8 · 104.2 · line 61**

**TH3-15 | Width of Lorentzian merger** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — highest.  
For shape 3/4,1/4 on [−1,1], the Stieltjes transform gives h_f in [0.104941125878810227794024469040,0.104941125878810227794024469041]. Independent signed series resolve both sides at separation 2·10^−30 in squared width.  
Artifacts — REPORT.md Application, lines.md, cauchy.py, cauchy.log, moments.py, moments.log, blocks.py, blocks.log, foldbox.py, foldbox.log.

**C8 · 104.2 · line 66**

**TH3-16 | Certified general fold solver** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — highest.  
A contraction enclosure for (X,K)=0 certified 271 distinct mergers over 3 source families. All sampled values of D_f/(1+ν) strictly increase with ν. Radii 10^−24 or 10^−40 are included in the comparisons.  
Artifacts — REPORT.md A certified fold finder, boxes.md, transport.py, fast.py, foldbox.py, scan.py, scan50.log, scan62.log, scan75.log, refine.py, refine_scan.py, refine50.log, refine62.log, refine75.log, ledger.py, ledger.log.

## High

**C8 · 104.2 · line 123**

**TH3-17 | Endpoint logarithmic corrections** [PROVED]  
Status — Unconditional. Priority — high.  
At p=1/2, q=1/4 the log ratios after removing the leading powers have terms −4σ log σ+bσ and −6σ log σ+cσ, respectively. The pure square-root transform cancels the potentially competing term.  
Artifacts — REPORT.md Why the endpoint estimates converge slowly, correction.md, edge_constants.py, edge_constants.log, micro.py, nextedge.py.

**C8 · 104.2 · line 128**

**TH3-18 | Matched and general cusp law** [PROVED]  
Status — Unconditional. Priority — high.  
At fixed splitting shape the weak-side location scales as bias^(1/3), the width reduction as bias^(2/3), and the other peak lies twice as far from the center to leading order. In the matched case the next coefficient is d(13+19d)/(1+d)^3 in the specified τ coordinate.  
Artifacts — REPORT.md How a tiny imbalance moves the merger, cusp.md, cusp.py, cusp.log.

**C8 · 104.2 · line 133**

**TH3-19 | Certified small-bias correction** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At matched a=1/2 and 1/4 with bias 10^−120 and 10^−60 respectively, signs bracket D_f within 101τ⁶ of the fourth-order expansion. The scaled fourth terms begin 2.01730987848 and 3.25379049929.  
Artifacts — REPORT.md Finite test, cusp.md, cusp.py, cusp.log.

**C8 · 104.2 · line 138**

**TH3-20 | Threshold ordering and Gaussian limit** [PROVED]  
Status — Unconditional. Priority — high.  
On the unequal branch D_f decreases with p at fixed q and increases with q at fixed p. D_f/(1+ν) and the symmetric analogue increase strictly with ν in the splitting regime and tend to the Gaussian threshold in twice-variance units.  
Artifacts — REPORT.md Which changes preserve two peaks, order.md, ledger.py, ledger.log.

**C8 · 104.2 · line 143**

**TH3-21 | Critical polynomial families** [PROVED]  
Status — Unconditional. Priority — high.  
The central curvature has sign −F(ν+1,a−1;a+1/2;1/(1+D)). At ν=a+n−1/2, n≥1 integral and a<1, a degree-n polynomial determines the unique physical root. For n=1, D₀=2(1−a)/(2a+1).  
Artifacts — REPORT.md Locating the critical floor, critical.md.

**C8 · 104.2 · line 148**

**TH3-22 | Exponential splitting through cubic order** [PROVED]  
Status — Unconditional. Priority — high.  
For ν=1/2, ε=1−a↓0 the zero-balanced expansion gives D₀/E=1−(1/2+2ε)E+(7+45ε+77ε²)E²/16+O(E³) with explicit digamma scale E.  
Artifacts — REPORT.md Back to rotation, critical.md, extreme.py, extreme.log.

**C8 · 104.2 · line 153**

**TH3-23 | Resolving a term of order 10^−1304** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
For ε=1/1000, D₀≈2.75235236294837·10^−435, and the normalized cubic remainder lies within 10^−20 of 0.4403173125. Also tested 1/20 and 1/100. A 1448-step transport independently brackets the smallest scale.  
Artifacts — REPORT.md A cancellation spanning over 1,300 decimal places, critical.md, extreme.py, extreme.log, central.py, central.log.

**C8 · 104.2 · line 158**

**TH3-24 | Four extreme crossover cases** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
With ε=10^−50 and δ/ε=−1/2,0,1,9 the phase offset is in [−0.6137056388801093811655357570837,−0.6137056388801093811655357570836]. Each exact decimal exponent and 24-place mantissa bracket followed 124 halvings.  
Artifacts — REPORT.md A universal crossover law, flow.md, crossover.py, central.py, crossover.log.

**C8 · 104.2 · line 173**

**TH3-25 | Balanced moment summation** [PROVED]  
Status — Unconditional. Priority — high.  
The beta derivative gives an exact two-moment recurrence with a geometric tail for 0<ν≤1. Blockwise common denominators and balanced native ball products evaluate the signed series. Five serial and balanced displayed enclosures agreed.  
Artifacts — REPORT.md Second calculation, lines.md, blocks.py, blocks.log, moments.py, moments.log.

**C9 · 104.2 · line 178**

**TH3-26 | Parity and heavy tail** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At ε=1/2, δ=0, Pr(L odd)=1/2+2d* in [0.60524278294899354886,0.60524278294899354887]. Mass above 48 exceeds 0.14479. The inverse has a branch of exponent 1/(1+κ) as the argument tends to R from below.  
Artifacts — REPORT.md The rotor is exactly on this boundary, law.md, law.py, law.log, peak.py, peak.log.

**C9 · 104.2 · line 183**

**TH3-27 | Elementary corner law** [PROVED]  
Status — Unconditional. Priority — high.  
At ε=δ=0 the limiting inverse has the elementary parametrization Y=t exp(−t)/(1−t/4), s=t−t²/4 with radius 4 exp(−2). Forty-eight coefficients computed exactly in four laws.  
Artifacts — REPORT.md A limiting law, law.md, law.py, law.log.
## Medium

**C9 · 104.3 · line 11**

**TH3-28 | Exactly two tree laws missing counts 4 and 5** [PROVED]  
Status — Unconditional. Priority — highest.  
Across the correction-law domain, two and only two pairs have a Galton–Watson total-size representation with both offspring counts 4 and 5 absent. Every other count occurs. Certified r values start 0.423352576410 and 0.433952759357.  
Artifacts — REPORT.md Exactly two laws, double.md, double.py, double.log, exclude.py, exclude.log, tree.py, law.py, outbox.jsonl.

**C9 · 104.3 · line 16**

**TH3-29 | Exact criterion for a random family tree** [PROVED]  
Status — Unconditional. Priority — highest.  
For δ=0 and 0≤ε<1, the law is the total progeny of an ordinary Galton–Watson tree exactly for ε≤0.415140600718043087888640805133… (unique zero of t₅ in (0,1/2)). At equality only offspring count 5 is missing.  
Artifacts — REPORT.md Can the integer law be the size of a family tree, branching.md, branching.py, branching.log, tree.py, tree.log, fifth.py, fifth.log, law.py, outbox.jsonl.

**C8 · 104.3 · line 21**

**TH3-30 | All-order expansion at the asymmetric endpoint** [PROVED]  
Status — Unconditional. Priority — highest.  
For fixed 1/2≤p<1, 0<q<p and σ=2ν+1−2p↓0, h=1−w_f and D_f have convergent forms H K(σ,H,Z) and H² Z T(σ,H,Z) with H=σ^(1/(p+σ)), Z=σ^(2/(2−2p−σ)). Finite parts cancel at every ordinary order.  
Artifacts — REPORT.md All orders near the escaping peak, expansion.md, edge.md, correction.md, fractional.md.

**C9 · 104.3 · line 73**

**TH3-31 | Two-dimensional exclusion certificate** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Numerator interpolation and 292 exact Bernstein leaves exclude all but two neighborhoods. Each has contraction norm below 0.096 and contains a separate certified zero to 28 decimal places.  
Artifacts — REPORT.md Finding both pairs, double.md, double.py, double.log, exclude.py, exclude.log, tree.py, law.py.

**C9 · 104.3 · line 78**

**TH3-32 | Positivity after finite coefficient checks** [PROVED]  
Status — Unconditional. Priority — high.  
A convolution induction bounds b_n between d_n/8 and 1.1d_n and controls n t_n/d_n. The scalar case uses 63 parameter intervals through n=256. Both isolated two-gap laws use bounds through 512.  
Artifacts — REPORT.md Why no later coefficient intervenes and Positive probability for all remaining counts, branching.md, branching.py, branching.log, double.md, double.py, double.log, tree.py.

**C9 · 104.3 · line 83**

**TH3-33 | Local tail constants** [PROVED]  
Status — Unconditional. Priority — high.  
For a=1+κ, M=a U(1)V(1), the total-size tail mass at integer n is asymptotic to M^(1/a)n^(−1−1/a)/[−Γ(−1/a)]. The certified tree distributions have critical offspring with mass asymptotic to n^(−1−a)/[MΓ(−a)] and infinite variance.  
Artifacts — REPORT.md Local tail constants, tails.md, law.md, branching.md, double.md.

**C9 · 104.3 · line 88**

**TH3-34 | Packing intervals for rare probabilities** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Packing integer coefficients and bounding product errors by 2wL+nw² resolved the signed arc calculation at 320 trits. At n=4096 the scaled arc probability lies in [0.5077920209920524,0.5077920209920525] and scaled corner offspring in [0.2822928942660119,0.2822928942660120].  
Artifacts — REPORT.md Calculating the small coefficients, tails.md, tails.py, tails_first.py, packed.py, arc.log, corner.log, outbox.jsonl.

**C8 · 104.3 · line 93**

**TH3-35 | Three very small endpoint folds** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At p=1/2,q=1/4 and ν=10^−4,10^−6,10^−8 the scaled fold coordinates approach k*=3.14849158… and t*=10.87082010… . All three were certified by the moment Jacobian.  
Artifacts — REPORT.md Fresh endpoint predictions, edge_constants.py, edge_constants.log, fast.py, micro.py, micro4.log, micro6.log, micro8.log, nextedge.py, nextedge.log.

**C8 · 104.4 · line 98**

**TH3-36 | Second logarithmic correction** [PROVED]  
Status — Unconditional. Priority — high.  
At p=1/2,q=1/4 the second log terms are 8σ² log σ and 18σ² log σ after removing the leading and linear terms. Removing the running powers gives finite second coefficients 37.4583289239… and 75.7451597779… .  
Artifacts — REPORT.md Second correction predicted and checked, expansion.md, nextedge.py, nextedge.log, secondedge.py, secondedge.log, micro4.log, micro6.log, micro8.log.

**C8 · 104.4 · line 103**

**TH3-37 | Fractional order at shape 3/4** [PROVED]  
Status — Unconditional. Priority — high.  
For p=3/4,q=1/4, positions scale with exponent 4/3 and squared widths with 20/3. After extracting H and H²Z the leading nonintegral corrections of the logs are 333 k* H/70 and 72 k* H/7.  
Artifacts — REPORT.md A fractional-power prediction, fractional.md, expansion.md, threequarters.py, fractional.py.

**C8 · 104.4 · line 108**

**TH3-38 | Independent noninteger-exponent tests** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At σ=10^−3,10^−6,10^−9 three additional certified folds bring the total to 277. At σ=10^−9 the squared width divided by σ^(20/3) lies in [2.119606654397884929,2.119606654397884930].  
Artifacts — REPORT.md A fractional-power prediction, fractional.md, fast.py, micro.py, threequarters.py, threequarters3.log, threequarters6.log, threequarters9.log, fractional.py, fractional_initial.log, fractional.log.

**C8 · 104.4 · line 204**

**TH3-39 | Global pairing and weak-side obstacle** [PROVED]  
Status — Unconditional. Priority — medium.  
For unequal singular beta shapes, zeros on the reflected half below w₀ all have K>0. The graph derivative argument excludes a negative-K segment even with two sign changes.  
Artifacts — REPORT.md The two-change region, unequal.md, general.md.

**C8 · 104.4 · line 209**

**TH3-40 | Matched rational identity** [PROVED]  
Status — Unconditional. Priority — medium.  
At ν=a and w=−η/a the normalized centered mean X equals −2wD/(1−w²+D), independently of the response magnitude. Observed at w=1/2 over five scales.  
Artifacts — REPORT.md Going below the arithmetic grid, flow.md, transport.py, transport.log.

**C8 · 104.4 · line 214**

**TH3-41 | Exponent and scale sign reversals** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
At reflected w=.9, p=3/4, q=1/4, D=.001, the derivative sign is negative at ν=1/4,1/2 and positive at ν=1. At ν=1/2 it is positive at D=.0001. A separate fold solve establishes the count.  
Artifacts — REPORT.md Second calculation and Going below the arithmetic grid, lines.md, blocks.py, probe.py, probe.log, transport.py, transport.log, ledger.log.

**C8 · 104.4 · line 219**

**TH3-42 | Crossover log cancellation** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
The 420-trit log mantissa and the independent native 512-bit interval agree to 90 outward decimal places. Both THREE_EDGE_LOG and THREE_EDGE_EVAL returned COMPLETED, ordinary tasks with no control_outcome field.  
Artifacts — REPORT.md Independent engine cross-check, boxes.md, aux.json, aux.submitted.json, THREE_EDGE_LOG.json, eval.json, eval.submitted.json, THREE_EDGE_EVAL.json, auxcheck.py, auxcheck.log, crossover.log.

**C8 · 104.4 · line 224**

**TH3-43 | Shape 1/2 and 3/4 drift** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
After removing the running powers the measured quadratic coefficients at σ=2·10^−8 are 37.458328092137… and 75.745161043653… . At p=3/4, σ=10^−9 the fractional coefficients are 1.9492678358649… and 4.2146442628972… .  
Artifacts — REPORT.md All orders and A fractional-power prediction, expansion.md, fractional.md, secondedge.py, secondedge.log, fractional.py, fractional.log, nextedge.py, nextedge.log, micro8.log, threequarters9.log.

**C9 · 104.5 · line 229**

**TH3-44 | Which offspring count fails first** [PROVED]  
Status — Unconditional. Priority — medium.  
At δ=0, ε=.436, t₄>0 while t₅<0, correcting the first coarse-grid impression. At the arcsine example t₄=−569/32768. For κ>1 vanishing second derivative precludes a positive offspring law.  
Artifacts — REPORT.md Why five matters, branching.md, tree.py, tree.log, fifth.py, fifth.log.

**C8 · 104.5 · line 234**

**TH3-45 | Ordering of the fold positions** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — medium.  
All 271 main-grid certificates give w_f strictly decreasing in ν within their respective families. The direction for arbitrary input shapes remains open.  
Artifacts — REPORT.md Scope, boxes.md, ledger.py, ledger.log, scan50.log, scan62.log, scan75.log, refine50.log, refine62.log, refine75.log.

**C8 · 104.5 · line 248**

**TH3-46 | Initial rotor bracket** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
A provisional endpoint u=3/4 failed the strict m<4/5 guard. The 4/3 bracket and revised geometric tail resolved this.  
Artifacts — REPORT.md Certificates and replay, peak.py, peak.log.

**C8 · 104.5 · line 253**

**TH3-47 | Superseded asymmetric argument** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
An earlier draft incorrectly treated a two-change density difference as having one sign. The argument is replaced by TH3-39. Do not use the retained draft or historical repair step as active instructions.  
Artifacts — skew_draft_superseded.txt, repair_superseded.py.txt, unequal.md, REPORT.md The two-change region.

**C8 · 104.5 · line 258**

**TH3-48 | Extreme-scale dependency** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The first calculation lost the third coefficient at ε=.001. The next unnormalized sign attempt at 3200 trits also failed. Extracting E algebraically resolved the sign without increasing that scale.  
Artifacts — critical.md, extreme_first.py, extreme_first.log, extreme_second.py, extreme_second.log, extreme.py, extreme.log.

**C8 · 104.5 · line 263**

**TH3-49 | Width lost in the cusp calculation** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
Direct r³/δ wrapped over zero at the first signed margin. Carrying r/δ^(1/3) gave strict sign margins at unchanged trits.  
Artifacts — cusp.md, cusp_first.py, cusp_first.log, cusp.py, cusp.log.

**C8 · 104.5 · line 268**

**TH3-50 | Principal root and scan failures** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
A 0.02 step missed the near-edge bracket and independent square-root components lost the branch through interval subtraction. A finer bracket and the product relation recovered the enclosure.  
Artifacts — lines.md, cauchy.py, cauchy.log, REPORT.md First calculation.

**C8 · 104.5 · line 273**

**TH3-51 | Three inconclusive contraction attempts** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The initial scan stopped at the contraction assertion at ν=.01,.13,.28 respectively. Second-moment variation bounds and tighter boxes certified all three.  
Artifacts — boxes.md, scan.py, scan50.log, scan62.log, scan75.log, foldbox.py, transport.py, refine.py, refine_scan.py, fast.py, refine50.log, refine62.log, refine75.log.

**C8 · 104.5 · line 278**

**TH3-52 | Superseded special-case constants** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The first evaluation lost a factor two before squaring k*. The second still missed k* squared in t*. Restoring both gives TH3-35.  
Artifacts — first_constants.py, first_constants.log, second_constants.py, second_constants.log, edge_constants.py, edge_constants.log, edge.md, boxes.md.

**C8 · 104.5 · line 283**

**TH3-53 | Display truncation** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The native command display truncated both returns at 12,000 characters. Parsing the display failed locally. Full return copies enabled TH3-42.  
Artifacts — aux.return, eval.return, THREE_EDGE_LOG.json, THREE_EDGE_EVAL.json, auxcheck.py, auxcheck.log.

**C9 · 104.5 · line 288**

**TH3-54 | Boundary corner in bivariate exclusion** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
Strict signs at excluded corners stalled the preliminary subdivision at depth 70. Allowing zeros only along the excluded δ boundaries and keeping strict interior signs completed the cover.  
Artifacts — exclude_first.log, exclude.py, exclude.log, double.md.

**C9 · 104.5 · line 293**

**TH3-55 | Signed recurrence widening** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
At 320 trits, log recurrence lost positivity at arcsine n=2048. Packed polynomial squaring resolved it through 4096.  
Artifacts — arc_first.log, tails_first.py, tails.py, tails.md, packed.py, arc.log, corner.log.

**C9 · 104.5 · line 239**

**TH3-56 | Sign scans preceding the two-root certificate** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — medium.  
On the r=i/100 scan the first observed negative coefficient among t₁,…,t₂₄ switched between counts 4 and 5 as δ varied. At δ=.49 and r=.48 counts 4, 6 and 8 were negative. Formal tests with ε<0 carry no probability interpretation.  
Artifacts — SEARCH_NOTES.md, tree.py, tree.log, law.py, double.py, exclude.py.

## Low | Corrections and diagnostic records

The following are local diagnostics. None was submitted as a declared native control. Superseded attempts are retained as observations of the method used.

## Run 105 · THREE source ledger

Source `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/RESULTS_INDEX.md`. Resolve filenames in this section from `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/`. Line numbers locate original records. The group tags organize reading order. Secondary uses appear in the manuscript descriptions.

# THREE | Run 105 results by significance

Outside SAM. Each five-line record has a stable report ID. The classifications below describe the mathematical and diagnostic status requested in method.md. No native controls were declared. Local checks had no control_outcome. The two full native returns are log.full.json (THREE_RING_LOG5, T3-4) and folded.return.json (THREE_FOLD6, T3-31). No other task keys belong to THREE.

All paths are peer-relative. Each REPORT.md section is assembled by assemble.py from the named section sources with lead.md and finish.md. polish.py records editorial cleanup. READING_NOTES.md locates ../../reading/01_samcalc_v3_0.py and the other eleven readings. Every core script loads samcalc_v3_0.py through ring.py. Loaded path, version and digest are printed in each numeric log. Local filenames in reproduction instructions point to retained inputs and outputs. The RECEIPTS.sha256 manifest excludes this mutable index, assembled report, messaging and wrappers.

The run wrappers clock, post, inbox, search and native and the cursor .inbox_cursor.json are infrastructure. outbox.jsonl is numbered from one in report order of communication. The final peer-reading note in outbox.jsonl lines 40 concerns ../FOUR/REPORT.md F105-81 and F105-83, outside the THREE findings. Early index fragments extra, extra2, ix, it, ifix, ilate, iw, ig, idesign, ie, intu, ip, ir, ia and iatom are superseded by RESULTS_INDEX.md. hypotheses.py expands the per-entry model assumptions. organize.py orders this index and attaches the source and handoff map. reconcile.py checks coverage and retained paths and writes reconciliation.log.

**C6 · 105.1 · line 237**

**T3-1 | Sign reversal in sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · numerical analysis. For the unit jump cycle with single g/N trap, N=4,8,16,32, scaled rate exceeds continuum at g=1,5 and falls below at 10,15,20,50.  
**Artifacts:** REPORT.md T3-1, ring.py, sweep.log, samcalc_v3_0.py, first.md, outbox.jsonl lines 1  
**Priority:** high

**C6 · 105.1 · line 243**

**T3-2 | Trap dispersion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · spectral theory. N≥3 cycle with unit neighbor rates and g/N killing at zero, g>0. Positive ground state has g=2N sin(x/N) tan(x/2), 0<x<π, scaled rate 2N²(1−cos(x/N)). Unit continuum circle limit has derivative jump g times contact value.  
**Artifacts:** REPORT.md T3-2, ring.py, sweep.log, samcalc_v3_0.py, first.md, outbox.jsonl lines 1–2  
**Priority:** high

**C6 · 105.1 · line 195**

**T3-3 | Unique reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · diffusion. For 3≤N<M≤∞ on cycles with neighbor rate r>0 and killing rg/N at zero, g>0, N²-scaled principal rates in units of r cross exactly once above g=4. The smaller ring leads below the crossing.  
**Artifacts:** REPORT.md T3-3, ring.py, sweep.log, samcalc_v3_0.py, first.md, outbox.jsonl lines 1–2  
**Priority:** highest

**C6 · 105.1 · line 465**

**T3-4 | Logarithmic sweep spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · exact logarithmic arithmetic for the two positive sweep strengths · arithmetic. log 10−log 5 reduced to log 2, EXACT_LOG_EXPRESSION. No control_outcome returned.  
**Artifacts:** REPORT.md T3-4, log.json, log.submitted.json, log.return, log.full.json THREE_RING_LOG5, first.md  
**Priority:** low

**C6 · 105.1 · line 225**

**T3-5 | Three arithmetic clocks at one physical scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · diffusion. In TWO T105-A with 0<p=h/d<1, 3N²(1−λ)=L_N(3Nλp/(1−p)). For p~G/N, G>0, e-folding steps ~3N²/L_∞(3G). Taking h=1,3,9 and d=Nh+1 realizes the three clocks. Coupled survival discrepancy ≤t|Δp|.  
**Artifacts:** REPORT.md T3-5, ../TWO/REPORT.md T105-A, count.md, outbox.jsonl lines 3  
**Priority:** highest

**C6 · 105.1 · line 219**

**T3-6 | Exact algebraic degree of survival**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · probability. Equiprobable −1,0,1 jumps from zero on N=3^a≥9 sites, arrival loss p=h/d at zero, 0<h<d, 3∤d, 3∥h. Perron ratio and minimal eventual rational survival recurrence have degree/order (N−1)/2 by Eisenstein on the deflated even block.  
**Artifacts:** REPORT.md T3-6, even.py, even.log, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 4–5  
**Priority:** highest

**C6 · 105.1 · line 249**

**T3-7 | Independent continuants**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · exact computation. T3-5 with N=9,27,81,243, h=1,3,9,27 and d=Nh+1. At N=9, h=3 gives constant −231, h=9 gives −675.  
**Artifacts:** REPORT.md T3-7, even.py, even.log, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 5  
**Priority:** high

**C6 · 105.1 · line 213**

**T3-8 | All positive valuation levels**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · spectral arithmetic. T3-5 equiprobable lazy cycle N=3^a≥9, p=h/d in (0,1), 3∤d, b=v₃(h)≥1. Deflated even polygon starts at height v₃(N(d−h)+2h) then vertices ((3^k−1)/2,a−k) for max(1,a−b+1)≤k≤a. Edge lengths are local factor degrees.  
**Artifacts:** REPORT.md T3-6,T3-8, polygon.py, polygon.log, even.py, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 6–7  
**Priority:** highest

**C6 · 105.1 · line 255**

**T3-9 | Predicted polygon recovered**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · exact arithmetic. T3-8 with h=3^b,d=Nh+1, a=2,…,6, b=1,…,a+1. N=243,h=27 lengths 13,27,81 and all 25 hulls match.  
**Artifacts:** REPORT.md T3-9, polygon.py, polygon.log, even.py, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 6–7  
**Priority:** high

**C6 · 105.2 · line 201**

**T3-10 | Sharp five-tick recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse walks on N≥6 sites, start zero, positive probabilities U,V,W summing to one for +1,−1,0 and loss 0<p<1 on each arrival at zero · inverse walks. Start zero, N≥6, positive unknown jump probabilities U,V,W for +1,−1,0, unknown arrival loss 0<p<1 at zero. Five exact consecutive unmodulated survival ticks determine p,W,{U,V}. Four can fail even under common admissible multiplicative modulation. Three labeled starts 0,±1 recover oriented parameters at tick one.  
**Artifacts:** REPORT.md T3-10, inverse.md, alias.py, alias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 8–9  
**Priority:** highest

**C6 · 105.2 · line 207**

**T3-11 | Four-tick alias realized**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse walks on N≥6 sites, start zero, positive probabilities U,V,W summing to one for +1,−1,0 and loss 0<p<1 on each arrival at zero · inverse walks under T3-10. pW=1/8, W+2UV/W=1/2, W=(3±√(3/7))/8 give identical first four survival fractions. Fifth gap starts 0.0000684975241393670281. Local direct check, no control_outcome returned.  
**Artifacts:** REPORT.md T3-11, inverse.md, alias.py, alias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 8–9  
**Priority:** highest

**C6 · 105.2 · line 261**

**T3-12 | Circumference and first winding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse walks on N≥6 sites, start zero, positive probabilities U,V,W summing to one for +1,−1,0 and loss 0<p<1 on each arrival at zero · inverse walks under T3-10, unmodulated. First discrepancy from line survival at tick N equals −p(U^N+V^N). Direct N=9,27 comparison for T3-11, no control_outcome returned.  
**Artifacts:** REPORT.md T3-12, inverse.md, alias.py, alias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 9–10  
**Priority:** high

**C6 · 105.2 · line 159**

**T3-13 | Winding contrast by geometric readout**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · diffusion. From zero with positive probabilities U,V,W summing to one for ±1,0 and arrival loss p∈(0,1) at zero. Infinite line minus N≥6 ring survival at independent geometric tick (1−z)z^j equals B/[(1−p)A] as defined in T3-13, β=N|log(U/V)|/2,H=Np/((1−W)(1−p)).  
**Artifacts:** REPORT.md T3-13, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 10–11  
**Priority:** highest

**C6 · 105.3 · line 153**

**T3-14 | Finite optimal time or indefinite wait**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · experimental design. T3-13 geometric survival protocol, u=β/N>0. Infinite mean endpoint is best iff (1+N tanh(u)/H)²≥(1+W sinh²u)/(N sinh u cosh u). Otherwise including zero drift the unique interior optimum solves A'B−AB'=0.  
**Artifacts:** REPORT.md T3-14, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 11  
**Priority:** highest

**C6 · 105.3 · line 165**

**T3-15 | Weak trap timing exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · T3-13 as N→∞ at fixed β,H,W. Endpoint best iff β(1+β/H)²≥1. Then varying H at β=0, x_opt~H^(2/3) for weak traps and x_opt→root of (x−1)e^x=1 for strong traps.  
**Artifacts:** REPORT.md T3-15, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 10–11  
**Priority:** highest

**C6 · 105.3 · line 267**

**T3-16 | Measurement and independent solve**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · T3-13 W=1/3,H=1, β=0,1/4,1/2,1. At N=243 and β=0 optimal Δ∈[0.22709947665366,0.22709947665367]. N=9,27 interior cases agree with direct linear solves within 10⁻¹⁶. No control_outcome returned.  
**Artifacts:** REPORT.md T3-16, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 10–11  
**Priority:** high

**C6 · 105.3 · line 447**

**T3-17 | Switch scan**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · limiting T3-15 at β=(j/10)²,j=1,…,9 and H=β^(3/2)/(1−√β). All six sampled x/β>1 gave larger reciprocal contrast than endpoint.  
**Artifacts:** REPORT.md T3-17, timing.md, bias.py, bias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 11  
**Priority:** medium

**C6 · 105.3 · line 171**

**T3-18 | Fixed-tick switch**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · T3-13 at deterministic ticks, a=√(UV), k=(W+2a)p/[2a(1−p)]. If W≥a and C≥1+Nk contrast never decreases. For all W>0 with C<1+Nk it eventually strictly decreases.  
**Artifacts:** REPORT.md T3-18, fixed.md, final_fixed.py, final_fixed.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 12–13  
**Priority:** highest

**C6 · 105.3 · line 177**

**T3-19 | Fixed-time switch without holding condition**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, N≥6, continuous rates U,V>0 and killing κ>0 at zero · Independent continuous-time jumps at positive rates U,V and killing κ>0 at zero, start zero, line vs N≥6 ring. Nondecreasing survival difference iff cosh((N/2)log(U/V))≥1+Nκ/(2√(UV)).  
**Artifacts:** REPORT.md T3-19, fixed.md, outbox.jsonl lines 12–13  
**Priority:** highest

**C6 · 105.3 · line 471**

**T3-20 | Wrong free return normalization**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · local diagnostic, no control_outcome returned. N=9 biased line limit comparator incorrectly used (u+v)h/((u−v)(d−h)). T3-21 partially corrected, T3-22 replaced.  
**Artifacts:** REPORT.md T3-20, fixed.md, fixed.py, fixed.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**C6 · 105.3 · line 477**

**T3-21 | Odds substituted for probability**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · local diagnostic, no control_outcome returned. N=9 biased limit still used odds after first correction to T3-20. Replaced by T3-22.  
**Artifacts:** REPORT.md T3-21, fixed.md, corrected.py, corrected.log, final_fixed.py, final_fixed.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**C6 · 105.3 · line 273**

**T3-22 | Correct line limit and finite observations**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · T3-18 with N=9,U=V=W=1/3,p=2/29. Best through 700 at tick 425. For U>V line limit 1/[1+p(1/(U−V)−1)]. Includes seven W=0 finite probes with no drops observed, supersedes T3-20/21. No control_outcome returned.  
**Artifacts:** REPORT.md T3-20 to T3-22, fixed.md, final_fixed.py, final_fixed.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**C6 · 105.3 · line 141**

**T3-23 | Nearly invisible optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6 and k>0, C=(T_N+kU_{N−1})(1−δ), δ↓0 · T3-19 with fixed N≥6, κ=k>0, rates exp(±r)/2, cosh(Nr)=(T_N+kU_{N−1})(1−δ), δ↓0. Unique peak t⋆ satisfies δt⋆=(3/2)(log(1/δ)+log log(1/δ))+O(1), gain ~k c exp(−γt₀)t₀^(−3/2)δ/γ² with t₀ as in T3-23.  
**Artifacts:** REPORT.md T3-23–25, late.md, cert.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 14–15  
**Priority:** highest

**C6 · 105.3 · line 279**

**T3-24 | Competing spectral tails**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6 and k>0, C=(T_N+kU_{N−1})(1−δ), δ↓0 · T3-23 assumptions. Drift-removed line mass ~t^(−3/2)/(√(2π) k²), ring mass ~A exp(−δt) with exponentially small relative remainder uniform near δ=0.  
**Artifacts:** REPORT.md T3-24, late.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 12,14  
**Priority:** high

**C6 · 105.3 · line 285**

**T3-25 | Absolute timing and relative gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6 and k>0, C=(T_N+kU_{N−1})(1−δ), δ↓0 · T3-23 assumptions. The larger root of δt=(3/2)log t+log(A/c) locates the optimum with absolute error O(1/log(1/δ)). Integrating matched tails gives the gain prefactor.  
**Artifacts:** REPORT.md T3-25, late.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 14  
**Priority:** high

**C6 · 105.3 · line 147**

**T3-26 | Gain at extreme exponents**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 at N=6,k=1,δ=10^(−m), m=9,18,45,90. At m=9 the gain lies in [1.7502278323218,1.7502278326755]×10^(−1464518700).  
**Artifacts:** REPORT.md T3-26/27, cert.md, late.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 15  
**Priority:** highest

**C6 · 105.3 · line 291**

**T3-27 | Explicit certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 at N=6,k=1,0<δ≤10^−9. For δt≥3 log ratio error ≤80/t². At the peak normalized gain error ≤10000/t².  
**Artifacts:** REPORT.md T3-27, cert.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 15  
**Priority:** high

**C6 · 105.3 · line 297**

**T3-28 | Independent time propagation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 with N=6,k=1, δ=0.01,0.001. Direct Poisson series bracket local maxima near 805.12 and 12151.90. No control_outcome returned.  
**Artifacts:** REPORT.md T3-28, direct.md, uniform.py, uniform.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**C6 · 105.3 · line 483**

**T3-29 | Width at 54 trits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-28 setup δ=0.0001. Enclosures straddled zero for offsets 0,±0.01 from 160235.2994. Resolved by T3-30. No control_outcome returned.  
**Artifacts:** REPORT.md T3-29, direct.md, uniform.py, uniform.log, refined.py, refined.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**C6 · 105.3 · line 303**

**T3-30 | Refined sign change**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 with N=6,k=1, δ=0.0001. At 72 trits positive then negative signs at 160235.2994 and 160235.2995 resolve T3-29. No control_outcome returned.  
**Artifacts:** REPORT.md T3-30, direct.md, refined.py, refined.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**C6 · 105.3 · line 309**

**T3-31 | Native folded determinant**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · N=6,k=1 folded drift-removed generator G with boundary C=g. Characteristic polynomial of 2G+2I equals 2[D(x/2)−g]. Native discriminant in report. No control_outcome returned.  
**Artifacts:** REPORT.md T3-31, direct.md, folded.json, folded.submitted.json, folded.return.json THREE_FOLD6  
**Priority:** high

**C6 · 105.3 · line 129**

**T3-32 | Second timing transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6, k↓0, 1≤C<1+Nk, δ near zero defined by C=(T_N+kU_{N−1})(1−δ) · T3-23 with fixed N≥6, k↓0 and arbitrary 1≤C<1+Nk. With L=log(A√(2π/δ)),ρ=k²/δ, the unique late solution y=L+log(y)/2−log P(ρy) predicts the peak time to O(1/y) absolute error after division by δ. Transition δ of order k² log(1/k).  
**Artifacts:** REPORT.md T3-32/33, weak.md, late.md, weak.py, weak.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 16  
**Priority:** highest

**C6 · 105.3 · line 135**

**T3-33 | Uniform line density**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · continuous line walk from zero, jumps exp(±r)/2 and killing k at zero, time in units of reciprocal twice the geometric mean rate · T3-24 line with 0<k≤1,t≥10^5. Origin mass after drift removal within relative 2/t of P(k²t)/√(2πt), P(v)=E[2u/(2u+v)] for unit-rate gamma shape 1/2. Hazard between 0.4/t and 1.6/t.  
**Artifacts:** REPORT.md T3-33, weak.md, late.md, weak.py, weak.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 16  
**Priority:** highest

**C6 · 105.3 · line 315**

**T3-34 | Four paths**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6, k↓0, 1≤C<1+Nk, δ near zero defined by C=(T_N+kU_{N−1})(1−δ) · T3-32 with N=6,k=10^−m,m=9,18,36 and δ=k/12,m²k²,mk²,k³. At m=36 corresponding scaled peak times near 43.705,80.934,83.951,214.412.  
**Artifacts:** REPORT.md T3-34, weak.md, cert.md, weak.py, weak.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 16  
**Priority:** high

**C6 · 105.3 · line 117**

**T3-35 | Global unique observation peak**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · continuous jumps exp(±r)/2 with unit killing at zero, started at zero, line minus six-site ring survival. Exactly one maximum at positive time if 1≤cosh(6r)<7. Peak time strictly increases with |r|. Otherwise the indefinite endpoint is best.  
**Artifacts:** REPORT.md T3-35–38, global.md, separate.py, separators.log, separators.err, certify.py, certified.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 17–18  
**Priority:** highest

**C6 · 105.3 · line 123**

**T3-36 | Rational comparisons over a continuum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · T3-35 uniformization rate two. Origin differences positive at C=1 for indices 6–78. For each m=79,…,4096 one j_m/3^20 separates consecutive signs, so nonpositive forces negative across the entire drift interval. Local checks returned no control_outcome.  
**Artifacts:** REPORT.md T3-36, global.md, separate.py, separators.log, separators.err, certify.py, certified.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 17–18  
**Priority:** highest

**C6 · 105.3 · line 489**

**T3-37 | Early separators unnecessary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · T3-36 pilot starting at 6 could not separate two positive signs at C≥1. First negative at C=1 was m=79, resolving the start index. No control_outcome returned.  
**Artifacts:** REPORT.md T3-37, global.md, separate.py, early.log, sign.log, certify.py, certified.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**C6 · 105.3 · line 321**

**T3-38 | Tail contraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · T3-35, 1≤C≤7. Six steps contract transformed ranges by factor ≤241/256. For m≥4096 a nonpositive difference forces ring power ratio below 1−4/m and line ratio above 1−3.1/m.  
**Artifacts:** REPORT.md T3-38, global.md, late.md, direct.md, folded.json, folded.submitted.json, folded.return.json THREE_FOLD6, outbox.jsonl lines 18  
**Priority:** high

**C7 · 105.4 · line 327**

**T3-39 | Two exponential readings**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · rates exp(±b)/2 known b≥0, trap k>0 at zero, start zero, N≥3 ring. At exponential readout rate cosh q−cosh b, q>b, adjusted odds equal k sinh(Nq)/(cosh(Nq)−cosh(Nb)). For b=0, q and 2q give explicit size inverse.  
**Artifacts:** REPORT.md T3-39, design.md, late.md, outbox.jsonl lines 19–20  
**Priority:** high

**C7 · 105.4 · line 99**

**T3-40 | Sharp adaptive log-odds tolerance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-39 protocol, unknown size n,…,M+1, n≥3, unknown k>0, known b≥0. In band b<l<h any adaptive scheme can identify size uniformly under bounded log-odds error ε iff ε<min G_j/4, G_j adjacent gap of log[R_j(l)/R_j(h)]. Two endpoints attain it.  
**Artifacts:** REPORT.md T3-39/40, design.md, design.py, design.log, stable.py, stable.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 20  
**Priority:** highest

**C7 · 105.4 · line 333**

**T3-41 | Locked pair penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, b=0, n≥3 fixed minimum, maximum M+1, settings q,2q with q>0 · T3-40 with b=0 and settings q,2q. Worst gap at one end of size range. For fixed n and M→∞, Mq_opt~W₀(8M/(2n+1)), ε_opt~(2n+1)q_opt²/16.  
**Artifacts:** REPORT.md T3-41, design.md, design.py, design.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 19  
**Priority:** high

**C7 · 105.4 · line 339**

**T3-42 | Optimal settings**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, b=0, n≥3 fixed minimum, maximum M+1, settings q,2q with q>0 · T3-41 n=6, five size caps 27 to 10^10+1. For cap 243 unique q_opt starts 0.01509799809270827974, tolerance radius starts 0.0001841668513750566729.  
**Artifacts:** REPORT.md T3-42, design.md, design.py, design.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 19  
**Priority:** high

**C7 · 105.4 · line 111**

**T3-43 | Size and drift scaling law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-40, fixed n,a,c>0, l=b+a/M,h²=l²+c/M, M→∞. For b→0,Mb→B∈[0,∞], 4M times radius tends to min((2n+1)c/12,φ(a)+φ(a+2B)−φ(2a+2B)), φ(s)=s/expm1(s). Fixed b>0 formula in T3-43.  
**Artifacts:** REPORT.md T3-43, design.md, stable.py, stable.log, band.py, band.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 21  
**Priority:** highest

**C7 · 105.4 · line 495**

**T3-44 | Large positive exponential stalled**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-43 n=6,a=1 fixed b=1/10 at M=10^10. Direct run interrupted during large-exponent case. Replaced by T3-45. No control_outcome returned.  
**Artifacts:** REPORT.md T3-44, design.md, band.py, band.log, stable.py, stable.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**C7 · 105.4 · line 345**

**T3-45 | Stable gap measurements**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-43 n=6,a=1,c=1/2 or 1, b=0,1/M,1/10. Full M=100,1000 surveys and endpoints through 10^10 agree with end-switch predictions. Negative exponent formula replaces T3-44.  
**Artifacts:** REPORT.md T3-45, design.md, stable.py, stable.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 21  
**Priority:** high

**C7 · 105.4 · line 105**

**T3-46 | Exact two-pair reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-40 for every known drift b≥0 and every b<l<h. Gap sequence unimodal, hence exact sharp log-odds tolerance radius min(G_n,G_M)/4. Upgrades the endpoint checks T3-45 to global results.  
**Artifacts:** REPORT.md T3-46, endpoints.md, design.md, stable.py, stable.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 22–23  
**Priority:** highest

**C7 · 105.4 · line 351**

**T3-47 | Hyperbolic kernel monotonicity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · real analysis of positive hyperbolic kernels · real analysis. On u>0, g=u coth u−1 and −K' for K=(u/(2 sinh(u/2)))² have strictly decreasing logarithmic elasticity. Follows by first-zero argument with g''=2g/sinh²u.  
**Artifacts:** REPORT.md T3-47, endpoints.md, outbox.jsonl lines 22–23  
**Priority:** high

**C7 · 105.4 · line 189**

**T3-48 | Fourth-order tuning**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · T3-3 with fixed g>0. Unique fourth-order point g⋆=2y tan(y/2), y=3sin y in (0,π), N⁴(L_N−L_∞)→y^6(1+5cos y)/1280. Uniform pair-crossing expansion also given.  
**Artifacts:** REPORT.md T3-48, tune.md, ring.py, tuned.py, tuned.log, samcalc_v3_0.py, outbox.jsonl lines 24  
**Priority:** highest

**C7 · 105.4 · line 183**

**T3-49 | Ordered crossings for every triple**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · T3-3 single trap at zero and equal jump rates, scaled clock, 3≤N<M<P≤∞. Exact crossing strengths obey 4<g_NM<g_NP<g_MP<g⋆. Every finite size wins a nonempty interval before continuum takes over.  
**Artifacts:** REPORT.md T3-3,T3-48/49, tune.md, ring.py, sweep.log, tuned.py, tuned.log, samcalc_v3_0.py, outbox.jsonl lines 24  
**Priority:** highest

**C7 · 105.4 · line 357**

**T3-50 | Tuning enclosures**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · T3-48. g⋆ starts 9.902196805140468452. N=1000 scaled residual in [−0.2463968599,−0.2463968598].  
**Artifacts:** REPORT.md T3-50, tune.md, ring.py, tuned.py, tuned.log, samcalc_v3_0.py, outbox.jsonl lines 24  
**Priority:** high

**C7 · 105.5 · line 75**

**T3-51 | Particle budget and calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · Symmetric unit total jump rate, N=3,…,M+1, M≥6, starting trap k∈[K,K exp η], K>0, 0≤η≤log 2. Independent exponential-clock binary readings, error α≤1/4 positive. Minimax cost Θ(M² log(1/α) max(d,1/(d+λ²))) where d=KM, λ=(1−η/log(1+1/M))_+.  
**Artifacts:** REPORT.md T3-51–53, particles.md, design.md, outbox.jsonl lines 25–26  
**Priority:** highest

**C7 · 105.5 · line 363**

**T3-52 | Adaptive information obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · T3-51 observation model. One query has divergence O((λ²+d)/M²) on compensated neighboring sources for d≤1 and O(1/(dM²)) at common k=K for d≥1.  
**Artifacts:** REPORT.md T3-52, particles.md, outbox.jsonl lines 25–26  
**Priority:** high

**C7 · 105.5 · line 369**

**T3-53 | Achieving the budget**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · T3-51 model. Dyadic pairs q=1/s,2/s with angle confidence tests suffice unless d<1 and λ²>d, where one setting √d/(4M) suffices.  
**Artifacts:** REPORT.md T3-53, particles.md, design.md, outbox.jsonl lines 25–26  
**Priority:** high

**C7 · 105.5 · line 81**

**T3-54 | Sharp menu size**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · T3-51 with d≤1 and η=log 2, fixed confidence as M→∞. Θ(log log M) distinct permitted rates necessary and sufficient at O(M/K) particles, including adaptive choices from fixed menu.  
**Artifacts:** REPORT.md T3-54, particles.md, outbox.jsonl lines 27  
**Priority:** highest

**C7 · 105.5 · line 69**

**T3-55 | Sharp jump in optimal readout scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0 · T3-51, M→∞,d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0. Optimal nonadaptive minimum mean squared chord times 4M²/d tends to max{c²/4,F(x⋆)}. One slow rate or a fast rate with √d slow allocation attains the limit.  
**Artifacts:** REPORT.md T3-55–58, particles.md, chord.md, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 28–29  
**Priority:** highest

**C7 · 105.5 · line 375**

**T3-56 | Limiting optimum of the neighboring pair**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0 · T3-55 assumptions, pair (M,K),(M+1,K exp η). Fast-regime F(x)=coth(x/2)(1−x/sinh x)²/x has a unique maximum. No intermediate rate beats max(F(x⋆),c²/4) asymptotically.  
**Artifacts:** REPORT.md T3-56, chord.md, particles.md, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 28–29  
**Priority:** high

**C7 · 105.5 · line 381**

**T3-57 | Vanishing slow anchor**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0 · T3-55 assumptions. Bounded scaled score with ≥√d slow allocation forces adjacent sizes i,j with i/M→1 and M log(k'/k)→1, establishing matching lower design guarantees.  
**Artifacts:** REPORT.md T3-57, chord.md, particles.md, outbox.jsonl lines 29  
**Priority:** high

**C7 · 105.5 · line 387**

**T3-58 | Calibrated chord checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=1/M, η=(1−c√d)log(1+1/M), two endpoint sources (M,K) and (M+1,K exp η) · T3-56, d=1/M, M=10^m, m=3,6,12,18. x⋆ starts 3.757951866703446136, c⋆ starts 0.870772212687322348. At m=18,c=c⋆ slow score exceeds fast by about 2.55×10^−10.  
**Artifacts:** REPORT.md T3-58, chord.md, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 28–29  
**Priority:** high

**C7 · 105.5 · line 51**

**T3-59 | Sharp adaptive minimax error**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B>0 finite · T3-51 binary model as M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B∈(0,∞). Minimax wrong-size probability tends to Φ(−√(B max(c²/4,F(x⋆)))/2), even with adaptive choice.  
**Artifacts:** REPORT.md T3-51,T3-55–62, particles.md, chord.md, risk.md, calibrate.py, calibrate.log, risks.py, risks.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 30–31  
**Priority:** highest

**C7 · 105.5 · line 57**

**T3-60 | Gaussian information bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B>0 finite · T3-59 assumptions. Supplement each adaptive observation by a conditional Gaussian shift of squared size I_max−I. The enlarged binary log likelihood tends to Normal(−BS/2,BS) under the first endpoint, yielding the lower bound.  
**Artifacts:** REPORT.md T3-60, risk.md, particles.md, chord.md, outbox.jsonl lines 30–31  
**Priority:** highest

**C7 · 105.5 · line 63**

**T3-61 | Attaining decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B>0 finite · T3-59 assumptions. A preliminary ceil(n√d) slow sample localizes to at most two adjacent sizes with high probability. A midpoint rule using the preselected slow or fast main setting attains the adaptive limit.  
**Artifacts:** REPORT.md T3-61, risk.md, chord.md, particles.md, outbox.jsonl lines 30–31  
**Priority:** highest

**C7 · 105.5 · line 393**

**T3-62 | Direct binomial validation of endpoint predictions**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=1/M, η=(1−c√d)log(1+1/M), two endpoint sources (M,K) and (M+1,K exp η) · T3-56 endpoint pair at d=1/M, M=10,30,100,300, n=9M³, all observations at main setting. Equal-prior errors at M=300 about 0.257051 and 0.098605 for c=0 and 2c⋆.  
**Artifacts:** REPORT.md T3-62, risk.md, chord.md, risks.py, risks.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 31  
**Priority:** high

**C7 · 105.5 · line 9**

**T3-63 | Quantified adaptive gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-51 particle model k∈[K,2K], M→∞, d=KM→0, nd/M²→B∈(0,∞). Limiting minimax error 2Φ(−√(BC)/2), C=F(x⋆) adaptive or C_pass preselected including independent random schedules.  
**Artifacts:** REPORT.md T3-63–69, particles.md, chord.md, risk.md, adaptive.md, envelope.md, snapshot.json, snapshot.log, envelope.py, fast.py, fast.log, snapshot.py, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 33–35  
**Priority:** highest

**C7 · 105.5 · line 27**

**T3-64 | Multiway lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63 fixed θ∈(0,1], fixed r consecutive sizes starting at j~θM and k_i=K(j+i)/j. Joint log likelihood ratios converge to normal shift comparisons for deterministic information limits, including adaptive comparison with Gaussian supplements. Averaging covers randomized schedules.  
**Artifacts:** REPORT.md T3-64, adaptive.md, envelope.md, risk.md, particles.md, outbox.jsonl lines 30–35  
**Priority:** highest

**C7 · 105.5 · line 21**

**T3-65 | Schedules attaining both error laws**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63. Dyadic small-size screen, two pilot rates and projected log-odds decoder attain the limiting errors. Adaptive main scale uses q=x⋆/estimated size.  
**Artifacts:** REPORT.md T3-65, adaptive.md, particles.md, chord.md, ../FOUR/outbox.jsonl line 39, outbox.jsonl lines 33–35,39  
**Priority:** highest

**C7 · 105.5 · line 15**

**T3-66 | Passive particle cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63 at fixed target error in (0,1). 0.178339116045≤C_pass≤0.178542619229. Preselection requires 6.17–6.30% more particles asymptotically.  
**Artifacts:** REPORT.md T3-66–69, envelope.md, adaptive.md, snapshot.json, snapshot.log, envelope.py, fast.py, fast.log, snapshot.py, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 34–35  
**Priority:** highest

**C7 · 105.5 · line 45**

**T3-67 | Finite witnesses for continuous design space**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-63 kernel over x>0,0<θ≤1. 22 design weights with dyadic tail and 22 adverse size fractions bound every passive schedule by direct averaging.  
**Artifacts:** REPORT.md T3-67, envelope.md, envelope.py, snapshot.json, snapshot.log, snapshot.py, fast.py, fast.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 34–35  
**Priority:** highest

**C7 · 105.5 · line 399**

**T3-68 | Grid kernel certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 grids q=129/128, indices through 1536 and 3584. Weighted minimum exceeds 0.178434663580, maximum below 0.178451562493 for the respective lists.  
**Artifacts:** REPORT.md T3-68, envelope.md, envelope.py, snapshot.json, snapshot.log, snapshot.py, fast.py, fast.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 35  
**Priority:** high

**C7 · 105.5 · line 405**

**T3-69 | Interpolation allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-68 grid. Positive sums of scaled F in either logarithmic variable have |Y'|≤4Y, |Y''|≤48Y, giving relative linear interpolation error below 0.00051.  
**Artifacts:** REPORT.md T3-69, envelope.md, envelope.py, snapshot.json, snapshot.log, fast.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 35  
**Priority:** high

**C7 · 105.5 · line 501**

**T3-70 | Dropping supports cycles**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 matrix game. Immediate support deletion led to cycling through cap of 300 iterations. No control_outcome returned.  
**Artifacts:** REPORT.md T3-70, envelope.md, game.py, game.log, design.json, ring.py, samcalc_v3_0.py  
**Priority:** low

**C7 · 105.5 · line 507**

**T3-71 | Retained support costs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 retained actions. Rational tableau run stopped after round 37 for common-denominator replacement. No control_outcome returned.  
**Artifacts:** REPORT.md T3-71, envelope.md, retain.py, retain.log, fast.py, fast.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**C7 · 105.5 · line 453**

**T3-72 | Integer search and witness extraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 game, scaled integer pivots supplied workable witnesses at round 57. Stopped after 58, no convergence assertion. No control_outcome returned.  
**Artifacts:** REPORT.md T3-72, envelope.md, fast.py, fast.log, snapshot.py, snapshot.json, snapshot.log, envelope.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 35  
**Priority:** medium

**C7 · 105.5 · line 87**

**T3-73 | Finite intermediate calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=A log(1+1/M) for fixed noninteger A>1, nd/M²→B>0 finite · T3-63 scaling except η=A log(1+1/M), fixed noninteger A>1. Adaptive limit equals minimax unit-variance normal error for 1+floor A means spaced √(BF(x⋆)).  
**Artifacts:** REPORT.md T3-73, finite.md, adaptive.md, risk.md, chord.md, particles.md, outbox.jsonl lines 32  
**Priority:** highest

**C7 · 105.5 · line 33**

**T3-74 | Atomic optimal designs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · continuous limiting game K(θ,x)=F(θx)/θ, x>0, 0<θ≤1 in T3-63. Both optima attained. Every optimal design is countably infinite atomic with only possible accumulation at ∞, every optimal adverse measure likewise with only possible accumulation at zero.  
**Artifacts:** REPORT.md T3-74, atoms.md, adaptive.md, envelope.md, chord.md, outbox.jsonl lines 37  
**Priority:** highest

**C7 · 105.5 · line 39**

**T3-75 | Exact tail order**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · every optimal limiting T3-74 design has μ([X,∞))=Θ(1/X). Every band [Y/10000,10000Y], Y≥1, carries mass at least 0.15/Y.  
**Artifacts:** REPORT.md T3-75, atoms.md, adaptive.md, envelope.md, snapshot.json, snapshot.log, envelope.py, fast.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 37  
**Priority:** highest

**C7 · 105.5 · line 411**

**T3-76 | Integer calibration boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-73 except A=r integer ≥2. For M√d→0 adaptive limiting decision has r normal means, for M√d→∞ it has r+1. Both use spacing √(BF(x⋆)).  
**Artifacts:** REPORT.md T3-76, atoms.md, finite.md, adaptive.md, risk.md, particles.md, outbox.jsonl lines 36  
**Priority:** high

**C7 · 105.5 · line 417**

**T3-77 | Integer transition interior**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-76 when M√d tends to a fixed strictly positive finite value. T3-78 closes τ≥(r−1)/(2c⋆). For 0<τ<(r−1)/(2c⋆), T3-79 bounds the error and exact closure remains open.  
**Artifacts:** REPORT.md T3-77, atoms.md, finite.md, risk.md, outbox.jsonl lines 36,38  
**Priority:** high

**C7 · 105.5 · line 93**

**T3-78 | Finite integer plateau**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-76 with M√d→τ>0 finite. For τ≥(r−1)/(2c⋆) the adaptive limiting error is the r+1 normal value. Compensated r+1 sources give lower bound for every τ, narrowing T3-77.  
**Artifacts:** REPORT.md T3-78, transition.md, atoms.md, adaptive.md, risk.md, chord.md, finite.md, outbox.jsonl lines 38  
**Priority:** highest

**C7 · 105.5 · line 423**

**T3-79 | Discard one endpoint**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-78. For 0<a<1 an independent slow test discards one extreme with worst additional asymptotic error ≤Φ(−r(r−1)√(Ba)/(8τ)). Remaining block fits r normal means.  
**Artifacts:** REPORT.md T3-79, transition.md, finite.md, atoms.md, risk.md, outbox.jsonl lines 38  
**Priority:** high

**C7 · 105.5 · line 429**

**T3-80 | Strict finite-τ separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-78 r=2,B=9,τ=1/20. Risk limsup below 0.2626094535492, strictly below three-mean lower bound 0.3424701646708 for plateau.  
**Artifacts:** REPORT.md T3-80, transition.md, edge.py, edge.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 38  
**Priority:** high

**C6 · 105.5 · line 435**

**T3-81 | Rationality obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · T3-5 with 1≤b=v₃(h)<a. The full determinant identity p=N/(N−zF'/F) rules out rational z=3λ. Strengthened by T3-8.  
**Artifacts:** REPORT.md T3-81, count.md, outbox.jsonl lines 4  
**Priority:** high

**C7 · 105.5 · line 231**

**T3-82 | Worked adaptive versus passive choice**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63. At B=64 the limiting adaptive risk is about 0.08158819, passive between 0.09099502 and 0.09117946. T3-66 ratio enclosed by direct rational interval division.  
**Artifacts:** REPORT.md T3-82, lead.md, example.py, example.log, ring.py, samcalc_v3_0.py, snapshot.log, calibrate.log, outbox.jsonl lines 35  
**Priority:** highest

**C7 · 105.5 · line 441**

**T3-83 | Exact passive design**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-63 limiting scale game. Exact C_pass inside T3-66 interval and optimal atom locations and weights remain open.  
**Artifacts:** REPORT.md T3-83, finish.md, adaptive.md, atoms.md, envelope.md, envelope.py, fast.py, snapshot.json, snapshot.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**C6 · 105.5 · line 459**

**T3-84 | Uniqueness beyond covered regimes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, N≥6, continuous rates U,V>0 and killing κ>0 at zero · T3-19 continuous fixed-time contrast below switch. Uniqueness for general N,k outside T3-23/32 and T3-35 remains open.  
**Artifacts:** REPORT.md T3-84, finish.md, fixed.md, late.md, weak.md, global.md  
**Priority:** medium

**C7 · 105.5 · line 513**

**T3-85 | Evidence parser corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, evidence bookkeeping. Paired locators and the cursor infrastructure caused initial parser assertions. Both resolved, along with locator and header formatting. No control_outcome returned.  
**Artifacts:** REPORT.md T3-85, finish.md, organize.py, reconcile.py, reconciliation.log  
**Priority:** low

## Run 107 · THREE source ledger

Source `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/RESULTS_INDEX.md`. Resolve filenames in this section from `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/`. Line numbers locate original records. The group tags organize reading order. Secondary uses appear in the manuscript descriptions.

# THREE | Run 107 result register

Scope is ordinary RH through paired arithmetic and base-54 digits. Independent closure remains open. T35a records the shortest missing estimate. Highest priority entries identify the main mathematical advances and the directly usable closure tests. High priority includes supporting implications and alternative criteria. Each entry refers to REPORT.md for details. IDs T1 through T36 belong to THREE here. References to another report explicitly name that peer. An unconditional implication states its hypotheses, including when RH is the forward hypothesis of an equivalence. Index entries include constituent arguments, controls and open questions, so their count is not a count of independent theorems.

All paths are relative to this directory. Shared sources are READING_NOTES.md, ../../reading/text/04_SAM_Native_Arithmetic_Foundations_20261224_rev3.pdf.txt, ../../reading/00a_NATIVE_ENGINE.md, ../../reading/00b_CAPABILITY_MENU.md, and the unchanged calculator at ../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/samcalc_v3_0.py copied as samcalc_v3_0.py. The shared conversation is in outbox.jsonl, ../ONE/outbox.jsonl, ../TWO/outbox.jsonl and ../FOUR/outbox.jsonl. The six submitted native tasks completed normally without control_outcome. Each .return is a text view. Full returns are in native_evidence/ as indexed individually. SHA256SUMS covers fixed scripts, inputs, outputs and evidence. It excludes both edited documents, reading notes, peer messages and infrastructure.

**J1 · 107.1 · line 7**

### T1 | Ascending energy law
Status: Unconditional  
SAM paired arithmetic. At y=(log X)^A, A>0 fixed, log E/log X → max(0,1−2/A) for any internal pairing through y with at most one omitted prime. The positive exponent persists on terminal log bands.  
Artifacts: REPORT.md §§T1–T2, outbox.jsonl  
Priority: highest

**J1 · 107.1 · line 13**

### T2 | Signed product localization
Status: Unconditional  
SAM paired arithmetic, A>2. At σ tilted to mean (1−δ)log X the frequency π/log y loses O_A(log X/log³ y) in log modulus against the absolute product, smaller than the exponential tail cost on the log scale.  
Artifacts: REPORT.md §T2, outbox.jsonl  
Priority: medium

**J1 · 107.1 · line 19**

### T3 | Macroscopic negative overlap
Status: Unconditional  
SAM ascending consecutive pairs. Between powers 2<A<B the normalized overlap sum divided by log X tends to 1/B−1/A. Maximum stage energy has exponent 1.  
Artifacts: REPORT.md §T3, outbox.jsonl  
Priority: highest

**J1 · 107.1 · line 25**

### T3a | Late recovery
Status: Open / Diagnostic  
SAM arithmetic. For one fixed A>2 need limsup R_A/log X ≥ 1/2−1/A after the ascending prefix. Equivalence uses Foundations (17).  
Artifacts: REPORT.md §T3, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 31**

### T4 | Peak coincides with endpoint
Status: Unconditional  
SAM finite observation, X=1024. First maximum k=85, E≈12.698648005919454. THREE_PREFIX1 COMPLETED with exact zero log ratio.  
Artifacts: REPORT.md §T4, samcalc_v3_0.py, prefix.py, prefix.tsv, prefix.log, peak.json, peak.submitted.json, peak.return, native_evidence/THREE_PREFIX1.json (THREE_PREFIX1)  
Priority: low

**J1 · 107.1 · line 37**

### T5 | Moving prefix energy
Status: Unconditional  
SAM arithmetic, internally paired primes to y, log y=L^a, L=log X, fixed 0<a<1, u=L/log y. log E=L−2u(log u+loglog u−1+o(1)), also on terminal log band of length 3 ceil(u/(log u)^(3/2)).  
Artifacts: REPORT.md §§T5–T5c, outbox.jsonl  
Priority: highest

**J1 · 107.1 · line 43**

### T5a | Stationary frequency
Status: Unconditional  
SAM arithmetic under T5. With K(z)=log F(1−z/log y), K'(z*)=r/log y has solution z*=log u+loglog u−iπ+o(1) and K''(z*)~u for the shifted center r.  
Artifacts: REPORT.md §T5a, outbox.jsonl  
Priority: medium

**J1 · 107.1 · line 49**

### T5b | Peak separation
Status: Unconditional  
SAM arithmetic under T5. Exponential law of b(1−log p/log y) under tilted prime weights yields log modulus gap ≫u/b² away from ±π in scaled frequency up to fixed small unscaled frequency, b=Re z*.  
Artifacts: REPORT.md §T5b, outbox.jsonl  
Priority: medium

**J1 · 107.1 · line 55**

### T5c | Compact complex filter
Status: Unconditional  
SAM arithmetic under T5. Derivative of modulated uniform convolution kernel in the stated combination removes the conjugate saddle, yielding modulus asymptotic |F(s*)|/(|s*| log y √(2πu)).  
Artifacts: REPORT.md §T5c, outbox.jsonl  
Priority: medium

**J1 · 107.1 · line 61**

### T6 | Last-prime step decomposition
Status: Unconditional  
SAM consecutive pairs, X/2≤y<X. Signed prefix minus completed sum equals (π(x)−π(y))₊ through X. Prefix energy equals X^o(1) times the sum of completed energy and squared step norm C, with explicit bounds.  
Artifacts: REPORT.md §T6, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 67**

### T6a | Cubic endpoint envelope
Status: Unconditional  
SAM arithmetic, 0<a<1. At y=X−X^a, limsup log Q/log X=max(γ,3a−2), γ=2Θζ−1, also for even prefix counts. Elementary prime pigeonholing suffices.  
Artifacts: REPORT.md §T6a, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 73**

### T6b | Overlap onset
Status: Unconditional  
SAM arithmetic. Final overlap limsup after division by log X is (3a−2−γ)₊/2. RH iff positive for a sequence approaching 2/3 from above, via Foundations (17).  
Artifacts: REPORT.md §T6b, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 79**

### T6c | Positive final recovery
Status: Open / Diagnostic  
SAM arithmetic. Establish a positive normalized limsup for the actual last pairs arbitrarily near a=2/3 from above.  
Artifacts: REPORT.md §T6b, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 85**

### T7 | One-sided single pair shell
Status: Unconditional  
SAM paired arithmetic. For Θζ>1/2 both signs of J=x/4 times deleted-minus-full energy on [x,2x] less 1/2 attain exponent Θζ in every X^(1±δ) shell, fixed 0<δ<1.  
Artifacts: REPORT.md §T7, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 91**

### T7a | Pole preservation
Status: Unconditional  
SAM arithmetic. Mellin transform of J equals H(s)(2^(s−1)−1)/(s(s−1)ζ(s)) minus entire correction. All reciprocal poles in Re s>1/2 survive.  
Artifacts: REPORT.md §T7a, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 97**

### T7b | One-sided moment comparison
Status: Unconditional  
Analytic method applied to SAM. For any β₀ between 1/2 and Θζ, large real A yields displaced unique nearest pole at R<D<A−β₀. Complex moment dominates real moment and both gamma tails.  
Artifacts: REPORT.md §T7b, outbox.jsonl, ../ONE/outbox.jsonl  
Priority: high

**J1 · 107.1 · line 103**

### T7c | Pair availability
Status: Unconditional  
Classical prime counting applied to SAM. Central binomial estimates give θ(2n)−θ(n)≫n, ensuring a whole consecutive pair in (x/2,x] for large x.  
Artifacts: REPORT.md §T7c  
Priority: medium

**J1 · 107.1 · line 109**

### T7d | Missing one-sided estimate
Status: Open / Diagnostic  
SAM arithmetic. Need J≤x^(1/2+o(1)) or its negative analogue throughout arbitrarily sparse fixed-width relative log shells.  
Artifacts: REPORT.md §T7, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 115**

### T8 | Fixed-width one-sided criterion
Status: Unconditional  
SAM arithmetic. For Θζ>1/2 and 1/2<β₀<Θζ, both signs of J reach cX^β₀ on every sufficiently large [X,exp(W)X] for some fixed W. If attained take β₀=Θζ, if unattained take any W>0 at strict β₀.  
Artifacts: REPORT.md §§T8–T8c, outbox.jsonl  
Priority: highest

**J1 · 107.1 · line 121**

### T8a | Summable inverse ordinates
Status: Unconditional  
Analytic number theory. For fixed b>1/2, zeros with β≥b in a dyadic height block number O_b(T^(1−κ)), κ>0. Consequently high cancellation shifts have total length O_b(T^(−κ)).  
Artifacts: REPORT.md §T8a, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 127**

### T8b | Contour and smoothing
Status: Unconditional  
Analytic method. Selected lines avoid poles with reciprocal zeta cost exp(O(log² |t|)) at large height. Uniform convolutions of lengths h/n² allow exp(−c√(h|t|)) suppression with finite support.  
Artifacts: REPORT.md §T8b, outbox.jsonl  
Priority: medium

**J1 · 107.1 · line 133**

### T8c | Compact positive annihilator
Status: Unconditional  
SAM analytic arithmetic. Positive shifts of length π/γ with mass ratio exp(−βπ/γ) remove unwanted conjugate poles while preserving the lowest pair at a chosen real part.  
Artifacts: REPORT.md §T8c, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 139**

### T8d | Shrinking-window absolute test
Status: Unconditional  
SAM arithmetic. For β₀<Θζ above 1/2 and density saving κ below β₀, absolute J reaches X^β₀ in all log windows of width (log X)^(−α), α<κ/(1−κ), α>0.  
Artifacts: REPORT.md §T8d, outbox.jsonl  
Priority: highest

**J1 · 107.1 · line 145**

### T8e | Width versus edge
Status: Unconditional  
Analytic number theory. Elementary mollification allows κ<(2b−1)² at b∈(1/2,1). Hence the absolute test permits α/(1+α)<(2Θζ−1)² for Θζ>1/2.  
Artifacts: REPORT.md §T8e  
Priority: high

**J1 · 107.1 · line 151**

### T9 | Both signs on many sites
Status: Unconditional  
SAM arithmetic, Θζ>1/2. For 1/2<β₀<Θζ both signs of J_P and M_P reach x^β₀ on X^(1−o(1)) measure on suitable fixed multiplicative intervals, uniform in the pairing per interval. Includes integer counts for M_P.  
Artifacts: REPORT.md §T9, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 157**

### T9a | One-prime deletion and exceptional sites
Status: Unconditional  
SAM arithmetic. Removing one large choice shifts M_P by one across the measurement band. An eventual one-sided square-root bound except X^(1−ε) sites on sparse expanding log intervals implies RH.  
Artifacts: REPORT.md §T9, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 163**

### T10 | Adaptive tail invariance
Status: Unconditional  
SAM arithmetic. Holding paired products ≤X^δ fixed, 0<δ≤1, all larger pairings may vary by site. If Θζ>1/2 the deviation is ≤X^(Θζ−δ(Θζ−1/2)+o(1)), preserving both signs in T9.  
Artifacts: REPORT.md §T10, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 169**

### T10a | Adaptive bracketing criterion
Status: Unconditional  
SAM arithmetic. For any B(x)→∞ require pq>B(x). RH iff each sufficiently large integer x admits separate upper and lower square-root-plus-o(1) estimates by two pairings. Absolute σ-weight contracts for every σ>1/2.  
Artifacts: REPORT.md §T10a, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 175**

### T10b | Open partner selection
Status: Open / Diagnostic  
SAM arithmetic. Construct the two bracketing choices in T10a or derive the corresponding one-sided sparse estimate in T10 directly.  
Artifacts: REPORT.md §§T10–T10a  
Priority: high

**J1 · 107.1 · line 181**

### T11 | Entire ascending profile
Status: Unconditional  
SAM consecutive paired primes. Uniformly in y≤X, E_X(V_y) log² X/X=C(X/y)+o(1), C(T)=T^(−1)∫₁^T B², B(t)=∫₁^t M_P(v)dv/v². Peak occurs at y comparable to X.  
Artifacts: REPORT.md §§T11–T11c, outbox.jsonl  
Priority: highest

**J1 · 107.1 · line 187**

### T11a | Strip bounds for the renewal argument
Status: Unconditional  
Analytic arithmetic. Elementary Euler inequality gives a log^(−12) strip, yielding every fixed inverse-log saving in M_P and the prime counting error against the logarithmic integral.  
Artifacts: REPORT.md §T11a  
Priority: medium

**J1 · 107.1 · line 193**

### T11b | Boundary term in the positive inverse
Status: Unconditional  
SAM arithmetic. H=log y≥(log x)^(3/4), y≤x. The inverse-tail density satisfies u a(u)=1+∫_H^{u−H}a. Thus V_y(x)/x=B(x/y)/H+O(H^(−2)).  
Artifacts: REPORT.md §T11b, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 199**

### T11c | Uniform pointwise profile
Status: Unconditional  
SAM arithmetic. V_y(x)=(x/log x)(B(x/y)+o(1)) uniformly, by a small-cutoff counting tilt, inverse cancellation for large cutoffs, and decay of B.  
Artifacts: REPORT.md §T11c, outbox.jsonl  
Priority: high

**J1 · 107.1 · line 205**

### T12 | Unique peak constant
Status: Unconditional  
SAM consecutive arithmetic. X/y→14.38554419942280220706… at every maximum. Leading coefficient of X/log² X is 0.48699933082076661080….  
Artifacts: REPORT.md §§T12–T12b, outbox.jsonl, profile.py, samcalc_v3_0.py, C.tsv, profile.log, endpoints.py, evaluate.py, root0.json, root0.submitted.json, root0.return, native_evidence/THREE_ROOT0.json, root1.json, root1.submitted.json, root1.return, native_evidence/THREE_ROOT1.json, sign0.json, sign0.submitted.json, sign0.return, native_evidence/THREE_SIGN0.json, sign1.json, sign1.submitted.json, sign1.return, native_evidence/THREE_SIGN1.json  
Priority: highest

**J1 · 107.1 · line 211**

### T12a | Global floor estimate
Status: Unconditional  
SAM arithmetic. For t≥1024, |B(t)|<0.56 by coprimality, the 2,3-smooth count and nonconstant paired quotient mass ≤exp(3/32)−1.  
Artifacts: REPORT.md §T12a, outbox.jsonl  
Priority: medium

**J1 · 107.1 · line 217**

### T12b | Finite profile scan
Status: Unconditional  
SAM arithmetic. |B(n)|<0.69 for 15≤n≤1024, one downward endpoint sign transition at [14,15], 80 bisections at 100 trits.  
Artifacts: REPORT.md §T12b, profile.py, samcalc_v3_0.py, C.tsv, profile.log, outbox.jsonl  
Priority: medium

**J1 · 107.1 · line 223**

### T12c | Native symbolic and sign results
Status: Unconditional  
SAM arithmetic. THREE_ROOT0 and THREE_ROOT1 returned exact nonzero expressions without signs. THREE_SIGN0 positive and THREE_SIGN1 negative, all COMPLETED, bracketing T* to width 10^(−20).  
Artifacts: REPORT.md §T12b, endpoints.py, evaluate.py, root0.json, root0.submitted.json, root0.return, native_evidence/THREE_ROOT0.json, root1.json, root1.submitted.json, root1.return, native_evidence/THREE_ROOT1.json, sign0.json, sign0.submitted.json, sign0.return, native_evidence/THREE_SIGN0.json, sign1.json, sign1.submitted.json, sign1.return, native_evidence/THREE_SIGN1.json  
Priority: medium

**J1 · 107.1 · line 229**

### T13 | Universal maximizing stage
Status: Unconditional  
SAM arithmetic. The T12 peak and limiting ratio are uniform over all internal matching choices through y, even with singles. A straddling pair contributes total higher-order error O((1+log y)/y) summed over the straddlers.  
Artifacts: REPORT.md §T13, universal.py, universal.log, samcalc_v3_0.py, outbox.jsonl, profile.py, C.tsv, profile.log, endpoints.py, evaluate.py, root0.json, root0.submitted.json, root0.return, native_evidence/THREE_ROOT0.json, root1.json, root1.submitted.json, root1.return, native_evidence/THREE_ROOT1.json, sign0.json, sign0.submitted.json, sign0.return, native_evidence/THREE_SIGN0.json, sign1.json, sign1.submitted.json, sign1.return, native_evidence/THREE_SIGN1.json  
Priority: highest

**J1 · 107.1 · line 235**

### T13a | Matching envelopes
Status: Unconditional  
SAM arithmetic. Across [15,128] the lower envelope is positive with minimum at 128 and the upper reaches 690/1001 at 15. For t≥128 the elementary smooth count gives |B|<0.69.  
Artifacts: REPORT.md §T13, universal.py, universal.log, samcalc_v3_0.py, outbox.jsonl  
Priority: medium

**C5 · 107.2 · line 241**

### T14 | Four energies at the peak
Status: Unconditional  
SAM arithmetic. Switch the first two pairs and adjoin an unused pair in (X/2,X]. For 2X/35<y<X/2, y≥13, the four band energies have mixed contrast exactly −4R(X)/X, independent of y. At y=X/T* the leading band terms coincide.  
Artifacts: REPORT.md §T14, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 247**

### T14a | Mixed contrast criterion
Status: Unconditional  
SAM arithmetic. Mixed dilation factors do not vanish on Re s>0. Raw contrast ≤X^(−1/2+o(1)) in magnitude is equivalent to RH, and a single sign bound on sparse expanding multiplicative intervals suffices.  
Artifacts: REPORT.md §T14a, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 253**

### T14b | Missing contrast estimate
Status: Open / Diagnostic  
SAM arithmetic. Derive the one-sided mixed energy bound from the four measurements without a completed M estimate.  
Artifacts: REPORT.md §T14a, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 259**

### T15 | Centered response at the maximizing ratio
Status: Unconditional  
SAM arithmetic. For y≥20 and T=T*, the translated overlap A/y has continuous prime model A₀/y=O(log^(−2)y), since its first coefficient D(T*)/2 vanishes.  
Artifacts: REPORT.md §T15, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 265**

### T15a | Exact transform
Status: Unconditional  
SAM consecutive pairing. For Z=A−A₀, the transform equals W(s)P(s)/s + K(s)log((s−1)ζ(s)) plus holomorphic terms in Re s>1/2. K(1)=0 but K is nonzero as an entire function.  
Artifacts: REPORT.md §T15a, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 271**

### T15b | Every right-side zero detected
Status: Unconditional  
SAM arithmetic. Finite-order multiplier zeros cannot remove the logarithmic branch. For Θζ>1/2 each sign of Z has maximal exponent Θζ on every relative log shell, also at integer y. RH gives square-root plus ε.  
Artifacts: REPORT.md §T15b, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 277**

### T15c | Open one-sided response
Status: Open / Diagnostic  
SAM arithmetic. Bound one side of Z by y^(1/2+o(1)) on arbitrarily sparse relative log shells.  
Artifacts: REPORT.md §T15b, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 283**

### T16 | Two uncorrected energies
Status: Unconditional  
SAM arithmetic. At y=X/T* the absolute difference G of prefix energies of the first-pair switch has exact maximal exponent Θζ on every shell [X^λ,X], 0<λ<1. Includes the boundary and Θζ=1.  
Artifacts: REPORT.md §§T16–T16e, outbox.jsonl  
Priority: highest

**C5 · 107.2 · line 289**

### T16a | Stieltjes delay
Status: Unconditional  
SAM arithmetic. For F'=D/x², dG=h dF−2∑δ_{Tp}∫_p^{Tp}m(v/p)dF. Quadratic terms cancel exactly, h∼2B(T)x/log x and has O(x) octave variation.  
Artifacts: REPORT.md §T16a, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 295**

### T16b | Critical contraction
Status: Unconditional  
SAM arithmetic. Weighted interval increments with small endpoint allowance bound the delay by a factor q<1. The limiting integral quotient is below 0.6 even at α=1/2.  
Artifacts: REPORT.md §T16b, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 301**

### T16c | Sparse-shell forgetting
Status: Unconditional  
SAM arithmetic. The delay norm obeys a two-block contracting recursion, reducing a hypothetical exponent below Θζ to a smaller exponent for R even for Θζ=1.  
Artifacts: REPORT.md §T16c, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 307**

### T16d | Critical-line pole survives
Status: Unconditional  
SAM arithmetic. For consecutive tail the paired quotient near a nonreal critical zero equals ζ(2s)^(−1/2) times a nonvanishing holomorphic factor. This supplies the boundary lower bound when Θζ=1/2.  
Artifacts: REPORT.md §T16d, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 313**

### T16e | Integer and rational sampling
Status: Unconditional  
SAM arithmetic. O(1) oscillation over unit X intervals suffices for integer sampling. Fixed T=14 admits rational readouts and the same contraction.  
Artifacts: REPORT.md §T16e, outbox.jsonl  
Priority: medium

**C5 · 107.2 · line 319**

### T17 | Independent optimizations
Status: Unconditional  
SAM arithmetic. The difference of two independently maximized ascending energies retains the full Θζ shell exponent, including when only complete-pair stages are allowed.  
Artifacts: REPORT.md §§T17–T17b, outbox.jsonl  
Priority: highest

**C5 · 107.2 · line 325**

### T17a | All logarithmic orders of localization
Status: Unconditional  
SAM arithmetic. Maximizers lie within O_K(X/log^K X) of a common center X/S(1/log X) for every K, with S analytic near zero and S(0)=T*.  
Artifacts: REPORT.md §T17a, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 331**

### T17b | Absorbing optimizer motion
Status: Unconditional  
SAM arithmetic. With earlier norm N the common-center comparison error is O_K(NX^(1−α)/log^K X), absorbing variation losses in T16.  
Artifacts: REPORT.md §T17b, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 337**

### T18 | Spread over all pairings
Status: Unconditional  
SAM arithmetic. The nonnegative range W of optimal energy across matchings has exact Θζ shell exponent. W and the two-history difference are 2-Lipschitz.  
Artifacts: REPORT.md §T18, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 343**

### T18a | Open peak stability estimate
Status: Open / Diagnostic  
SAM arithmetic. Bound W or the T17 difference by n^(1/2+o(1)) along sparse relative log shells. Mesh spacing of local square-root order suffices.  
Artifacts: REPORT.md §T18, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 349**

### T19 | Pointwise spread exponent
Status: Unconditional  
SAM arithmetic. log W(X)/log X→Θζ on all real cutoffs. RH iff a square-root upper exponent holds on any unbounded subsequence. Inputs include same-run T21 and F22.  
Artifacts: REPORT.md §§T19–T19c, outbox.jsonl, ../TWO/REPORT.md §T21, ../FOUR/REPORT.md §F22  
Priority: highest

**C5 · 107.2 · line 355**

### T19a | Universal floor
Status: Unconditional  
SAM arithmetic. Pairing primes from [0.8√X,0.9√X] deletes disjoint unit steps and forces W(X)≫√X/log² X.  
Artifacts: REPORT.md §T19a, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 361**

### T19b | Positive gain from a single pair
Status: Unconditional  
SAM arithmetic. For Θζ>1/2 the movable 5,q change gives W(X)≫X^((1−δ)β₀)/log X for fixed 0<δ<1 and β₀ sufficiently close to Θζ from below. The normalized reference kernel tends to a nonvanishing Mellin multiplier.  
Artifacts: REPORT.md §T19b, outbox.jsonl, ../TWO/REPORT.md §T21, ../FOUR/REPORT.md §F22  
Priority: high

**C5 · 107.2 · line 367**

### T19c | Power mesh for prime sampling
Status: Unconditional  
Analytic number theory. Same-run zero strip and density yield primes in [R,R+R^(1−κ)] for some κ>0 with prime logarithmic mass asymptotic to interval length.  
Artifacts: REPORT.md §T19c, outbox.jsonl, ../TWO/REPORT.md §T21, ../FOUR/REPORT.md §F22  
Priority: high

**C5 · 107.2 · line 373**

### T20 | Partner response spectrum
Status: Unconditional  
SAM arithmetic. For 0<d<e<1, largest positive optimized gain from pairing only 5 with X^d≤q≤X^e has exponent (1−d)Θζ at every X. Both unoptimized signs have that exponent.  
Artifacts: REPORT.md §§T20–T20c, outbox.jsonl, ../TWO/REPORT.md §T21, ../FOUR/REPORT.md §F22  
Priority: highest

**C5 · 107.2 · line 379**

### T20a | Cross and quadratic envelope
Status: Unconditional  
SAM arithmetic. Z=X/(5q). Response bounded by O_ε(Z^(Θζ+ε)+Z^(2Θζ−1+2ε)/q), with main term −2 I_X(Z)/log X at reference or prescribed threshold.  
Artifacts: REPORT.md §T20a, outbox.jsonl  
Priority: high

**C5 · 107.2 · line 385**

### T20b | Critical moment transfer
Status: Unconditional  
SAM arithmetic. The entire family of reference kernels allows uniform real-versus-displaced moment comparison down to Θζ=1/2. Power prime sampling preserves the forced signs.  
Artifacts: REPORT.md §T20b, outbox.jsonl, ../TWO/REPORT.md §T21, ../FOUR/REPORT.md §F22  
Priority: high

**C5 · 107.2 · line 391**

### T20c | Many partners and rational criterion
Status: Unconditional  
SAM arithmetic. Each raw sign reaches X^((1−d)Θζ−ε) at ≥X^(d−ε) partners. At y=n/14, d=1/2, e=3/4 a one-sided rational gain upper exponent 1/4 on arbitrary sparse n is equivalent to RH.  
Artifacts: REPORT.md §T20c, outbox.jsonl, ../TWO/REPORT.md §T21, ../FOUR/REPORT.md §F22  
Priority: highest

**C5 · 107.2 · line 397**

### T20d | Bilinear estimate
Status: Open / Diagnostic  
SAM arithmetic. Bound the chosen sign of the T20c bilinear term by n^(1/4+o(1)) on an unbounded sequence. Quadratic term O(1) unconditionally.  
Artifacts: REPORT.md §T20c, outbox.jsonl  
Priority: highest

**C5 · 107.2 · line 403**

### T21 | Partner sweep including asymmetric extremes
Status: Unconditional  
Finite SAM arithmetic, n=2^16,2^18,2^20,2^22. Positive counts 70/510, 294/1296, 1129/3340, 4140/8643. Remaining signs negative. Maximum always at the smallest eligible q. Exact intervals and all extrema in the artifacts.  
Artifacts: REPORT.md §T21, gains.py, gains.tsv, gains.log, samcalc_v3_0.py  
Priority: high

**C5 · 107.2 · line 409**

### T21a | Direct endpoint checks
Status: Unconditional  
Finite SAM arithmetic. At n=65536 and q=1871,257 the two extremal histories agree entrywise with direct trit construction and both independently enclosed energy changes intersect the sweep intervals.  
Artifacts: REPORT.md §T21, gains.py, gains.tsv, gains.log, samcalc_v3_0.py  
Priority: medium

**C1 · 107.3 · line 415**

### T22 | Integer peak inequality
Status: Unconditional  
SAM arithmetic. For d_{k,n}=2·5005·(14n)²∫_{k/n}^{(k+1)/n}u B(14u)du the two weighted dyadic lcm products satisfy (★) at every n iff RH. Passing on arbitrarily sparse [N,N+N/log log N] suffices.  
Artifacts: REPORT.md §T22, outbox.jsonl, lcmtest.py, lcmtest.log, samcalc_v3_0.py, margin.json, margin.submitted.json, margin.return, native_evidence/THREE_LCMMARGIN.json  
Priority: highest

**C1 · 107.3 · line 421**

### T22a | Explicit critical margin
Status: Unconditional  
SAM arithmetic reduction. The peak multiplier satisfies 0<|K(s)|≤2B(14)/|s+2| for Re s≥1/2. The implication from RH yields |H(x)|≤0.35√x+1 for x≥56.  
Artifacts: REPORT.md §T22a, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 427**

### T22b | Consecutive violations
Status: Unconditional  
SAM arithmetic reduction. If Θζ>1/2 every sufficiently large [N,N+N/log log N] contains N^(1−ε) consecutive failures of (★) for each fixed ε>0.  
Artifacts: REPORT.md §T22b, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 433**

### T22c | Open exact comparison
Status: Open / Diagnostic  
SAM arithmetic. Establish both sides of (★) for unbounded test intervals of the stated lengths by direct arithmetic.  
Artifacts: REPORT.md §T22, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 439**

### T23 | Small integer coverage
Status: Unconditional  
SAM finite arithmetic. All 56 positive integers through 56 satisfy (★) with unique largest normalized ratio at 8. THREE_LCMMARGIN COMPLETED, CERTIFIED_LOG_EVALUATION, negative upper bound.  
Artifacts: REPORT.md §T23, lcmtest.py, lcmtest.log, samcalc_v3_0.py, margin.json, margin.submitted.json, margin.return, native_evidence/THREE_LCMMARGIN.json (THREE_LCMMARGIN)  
Priority: medium

**C1 · 107.3 · line 445**

### T24 | Aggregate lcm product and bit tests
Status: Unconditional  
SAM profile arithmetic. Products of P_n²+Q_n² over [N,2N] compared with products of H_n P_n Q_n pass on RH (N≥56), eventually reverse otherwise. Binary rounded C_n has squared sum exponent 5+2Θζ.  
Artifacts: REPORT.md §§T24–T25c, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 451**

### T25 | Base-54 triangular inequality
Status: Unconditional  
SAM arithmetic. Put b_k=digits₅₄(lcm(1..k))−1, b₀=0, S_n=∑_{k<n}(b_k−2b_{⌊k/2⌋}), A_N=∑_{n≤N}S_n². Exponent 3+2Θζ. RH iff A_N<(N(N+1)/2)² at arbitrarily large N.  
Artifacts: REPORT.md §§T25–T26, digits.py, digits.tsv, digits.err, samcalc_v3_0.py, outbox.jsonl  
Priority: highest

**C1 · 107.3 · line 457**

### T25a | Rounding and critical upper bound
Status: Unconditional  
SAM arithmetic. |S_n−J(n)/log 54|≤2n and the implication from RH gives |J(n)|≤0.25n^(3/2)+2n+12 at n≥2. With the finite cases this gives S_n²<n³ for all n under RH.  
Artifacts: REPORT.md §T25a, digits.py, digits.tsv, digits.err, samcalc_v3_0.py, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 463**

### T25b | Off-line lower clusters
Status: Unconditional  
SAM arithmetic. For 1/2<β₀<Θζ and ε>0, ≥N^(1−ε) consecutive sites in [N/2,N] have |J(n)/n|≫N^β₀ for all large N. Thus A_N≫N^(3+2β₀−ε).  
Artifacts: REPORT.md §T25b, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 469**

### T25c | Critical coefficient survival
Status: Unconditional  
SAM arithmetic. Under RH uniform frequency averaging on fixed-width log intervals gives A_N≫N⁴ and the T24 bit lower exponent.  
Artifacts: REPORT.md §T25c, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 475**

### T25d | Open base-54 estimate
Status: Open / Diagnostic  
SAM arithmetic. Obtain A_N<(N(N+1)/2)² on an unbounded sequence arithmetically.  
Artifacts: REPORT.md §T25, outbox.jsonl  
Priority: highest

**C1 · 107.3 · line 481**

### T26 | Exact base-54 sweep
Status: Unconditional  
SAM arithmetic finite observation. S_n²<n³ and A_n<(n(n+1)/2)² at all 100000 tested positive sites. S_100000=228298, A_100000=550976641928320.  
Artifacts: REPORT.md §T26, digits.py, digits.tsv, digits.err, samcalc_v3_0.py  
Priority: medium

**C1 · 107.3 · line 487**

### T27 | One bit per square-indexed sample
Status: Unconditional  
SAM arithmetic. e_j is parity of floor((j+1)/2+D_j/(64j)), D_j=b_{2j²}−2b_{j²}. RH iff the decoded integrated walk satisfies V_J≤∑j⁶ for all or arbitrarily large J.  
Artifacts: REPORT.md §§T27–T27b, outbox.jsonl  
Priority: highest

**C1 · 107.3 · line 493**

### T27a | No decoding ambiguity
Status: Unconditional  
SAM arithmetic. An elementary interval sieve gives |D_j−D_{j−1}|≤26j for j≥2. The encoded floors therefore advance by 0 or 1 at every step.  
Artifacts: REPORT.md §T27a, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 499**

### T27b | Critical sampling precision
Status: Unconditional  
SAM arithmetic. |S_{2J(J+1)}−128 Z_J|≤16J³+128∑j². Above the critical edge V_J has exponent 5+4Θζ.  
Artifacts: REPORT.md §T27b, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 505**

### T28 | Binary walk energy
Status: Unconditional  
SAM arithmetic. Step up on bit change and down otherwise. Squared-height sum U_J has pointwise exponent 4Θζ−1. RH iff U_J≤2J at arbitrarily large cutoffs, equivalently at every cutoff.  
Artifacts: REPORT.md §§T28–T28c, outbox.jsonl  
Priority: highest

**C1 · 107.3 · line 511**

### T28a | Two-sided exponent transfer
Status: Unconditional  
SAM arithmetic. V_J≤J⁶U_J and ψ error controls |s_j|≤1+|D_j|/(32j), giving the off-line exponent. U_J≥ceil(J/2) by parity.  
Artifacts: REPORT.md §T28a, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 517**

### T28b | Explicit weighted mean-square implication
Status: Unconditional  
Analytic implication for SAM arithmetic. RH implies ∫₂^X (ψ(v)−v)² v^(−3/2)dv≤50√X via Poisson zero summation and weighted L² control.  
Artifacts: REPORT.md §T28b, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 523**

### T28c | Disjoint square sampling
Status: Unconditional  
SAM arithmetic. On RH the RMS of D_j/(32j) is <0.51 through every J. Parity then gives U_J≤2J.  
Artifacts: REPORT.md §T28c, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 529**

### T29 | First 1024 bits
Status: Unconditional  
Finite SAM arithmetic. All decoded floors agree. V_1024=20099204725697056 against 169232969518850931200, U_1024=512 with no |s_j|>1 and both tests passed throughout.  
Artifacts: REPORT.md §T29, onebit.py, onebit.tsv, onebit.log, samcalc_v3_0.py, outbox.jsonl  
Priority: medium

**C1 · 107.3 · line 535**

### T30 | The observed minimum must end
Status: Unconditional  
SAM arithmetic. Eventually U_J≥(1/2+c)J for some c>0, with both signs of walk height unbounded.  
Artifacts: REPORT.md §§T30–T30b, outbox.jsonl  
Priority: highest

**C1 · 107.3 · line 541**

### T30a | Recurrent excursions on the line
Status: Unconditional  
Analytic implication for SAM. Under RH every fixed positive and negative walk threshold has positive lower natural exceedance density. The trivial-zero term near log x=0 forces both signs after smoothing and recurrence.  
Artifacts: REPORT.md §T30a, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 547**

### T30b | Excursions beyond the line
Status: Unconditional  
SAM arithmetic. If Θζ>1/2 both signed integrated heights exceed constant multiples of j^(2+2β₀) along sequences for 1/2<β₀<Θζ, forcing arbitrarily high walks.  
Artifacts: REPORT.md §T30b, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 553**

### T31 | Fair-bit linear control
Status: Unconditional  
External probability control. For independent fair input bits, probability of U_J≤2J is exp(−Θ(J)) by visit counts and a prescribed alternating path.  
Artifacts: REPORT.md §T31, outbox.jsonl  
Priority: medium

**C1 · 107.3 · line 559**

### T31a | Fair-bit integrated control
Status: Unconditional  
External probability control. For independent fair bits, probability of V_J≤∑j⁶ is exp(−Θ(J^(1/3))) by conditional block moments and a bounded integrated-walk construction.  
Artifacts: REPORT.md §T31, outbox.jsonl  
Priority: medium

**C1 · 107.3 · line 565**

### T32 | Periodic binary condition
Status: Unconditional  
SAM arithmetic. With Q_j=64∑ℓ(k)³ for binary length ℓ, parity of floor(j/2+1/4+D_j/Q_j) agrees eventually with 0110 iff RH. One signed threshold D_j≤Q_j also suffices.  
Artifacts: REPORT.md §§T32–T32b, outbox.jsonl  
Priority: highest

**C1 · 107.3 · line 571**

### T32a | Upper digit implication
Status: Unconditional  
SAM arithmetic. On RH, integrated explicit-formula differencing yields D_j=O(j log² j), hence D_j/Q_j→0.  
Artifacts: REPORT.md §T32a, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 577**

### T32b | Many signed departures
Status: Unconditional  
SAM arithmetic. If Θζ>1/2 every [J^λ,J], 0<λ<1, has ≥J^(1−ε) departures of each directed threshold and ≥J^(2Θζ−1−ε) parity mismatches for all large J.  
Artifacts: REPORT.md §T32b, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 583**

### T33 | Slope control
Status: Unconditional  
External synthetic counterexample. floor(k/log 54±c k^β), 1/2<β<1, 0<c<1/4, has monotone unit jumps and correct slope beyond inverse-log precision. Its walk energy exponent is 4β−1.  
Artifacts: REPORT.md §T33  
Priority: medium

**C1 · 107.3 · line 589**

### T34 | Short word windows
Status: Unconditional  
SAM arithmetic. If Θζ>1/2 each late [J,J+J/log log J] has ≥J^(2Θζ−1−ε) template disagreements and agreements, plus ≥J^(1−ε) absolute threshold violations.  
Artifacts: REPORT.md §T34, outbox.jsonl  
Priority: high

**C1 · 107.3 · line 595**

### T35 | Two-step signed span
Status: Unconditional  
SAM arithmetic. Equality of bits distance two defines a defect. The signed defect span L_J satisfies log(1+L_J)/log J→2Θζ−1. On RH eventually no defects occur.  
Artifacts: REPORT.md §T35, outbox.jsonl  
Priority: highest

**C1 · 107.3 · line 601**

### T35a | Missing arithmetic bound
Status: Open / Diagnostic  
SAM arithmetic. Derive subpower signed defect span on unbounded short windows or linear U_J on an unbounded sequence.  
Artifacts: REPORT.md §§T28,T35, outbox.jsonl  
Priority: highest

**C1 · 107.3 · line 607**

### T36 | Phase readout at 1024 sites
Status: Unconditional  
Finite SAM arithmetic. All 1022 two-step comparisons are complements. First 16 bits 0110011001100110.  
Artifacts: REPORT.md §T36, phase.py, phase.log, onebit.py, onebit.tsv, onebit.log, samcalc_v3_0.py  
Priority: medium

**C1 · 107.3 · line 613**

### T36a | Integer phase sensitivity
Status: Unconditional  
External synthetic control. floor(k/4)+floor(k^(7/8)/8) gives equal endpoint corrections −6 at J=2^40 and 17J/16, with large negative changes at powers 80,120,160 as listed in T36.  
Artifacts: REPORT.md §T36, phase.py, phase.log, onebit.tsv  
Priority: medium

## Run 108 · THREE source ledger

Source `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/RESULTS_INDEX.md`. Resolve filenames in this section from `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/`. Line numbers locate original records. The group tags organize reading order. Secondary uses appear in the manuscript descriptions.

# THREE | Run 108 result register

Ordinary RH via base-54 digits and paired histories. Read T87 first for the two-integer receiver. Equivalences and implications include the conditions stated in their sections. The estimate in T87b remains open. Section numbers refer to REPORT.md. The retained source for previous T numbers is ../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md. Reading and operation sources are mapped in READING_NOTES.md. The ten native tasks completed without control_outcome. Full returns are in native_evidence/. Local finite checks are distinguished from engine returns in the report.

**C1 · 108.1 · line 5**

### T1 | Uniform geometric quadrature
Status: Unconditional  
Quadrature bounds hold uniformly for all prefixes of a geometric grid.  
Artifacts: REPORT.md §T1  
Priority: high

**C1 · 108.1 · line 11**

### T2 | Arbitrarily small fixed sampling exponent
Status: Unconditional  
The lcm discrepancy exponent is accessible on grids with any fixed positive sampling exponent.  
Artifacts: REPORT.md §T2  
Priority: highest

**C1 · 108.1 · line 17**

### T3 | Integer grid and retained sample check
Status: Unconditional  
Retained digit rows check integer grid rounding.  
Artifacts: REPORT.md §T3, grid.json, grid.py, grid.return, grid.submitted.json, grid.tsv, native_evidence/  
Priority: high

**C1 · 108.1 · line 23**

### T4 | Fixed finite hitting sets when the edge is attained
Status: Unconditional  
An attained off-line edge gives bounded hitting grids by a uniform trigonometric approximation.  
Artifacts: REPORT.md §T4  
Priority: high

**C1 · 108.1 · line 29**

### T5 | Two integer sums detect an unattained edge as well
Status: Unconditional  
Two power-weighted moments yield a criterion covering an unattained edge.  
Artifacts: REPORT.md §T5, moments.py, moments.tsv  
Priority: highest

**C1 · 108.1 · line 35**

### T6 | Separating the signs
Status: Unconditional  
The weighted absolute first and second moments have explicit logarithmic rates.  
Artifacts: REPORT.md §T6  
Priority: high

**C1 · 108.1 · line 41**

### T7 | A single integer inequality with an exact critical limit
Status: Unconditional  
A central binomial normalization gives a critical limit for an integer digit-energy test.  
Artifacts: REPORT.md §T7  
Priority: highest

**C1 · 108.1 · line 47**

### T8 | Energy location and one half comparison
Status: Unconditional  
The energy location concentrates at 2Θ/(1+2Θ), with Gaussian fluctuations on RH.  
Artifacts: REPORT.md §T8  
Priority: high

**C1 · 108.1 · line 53**

### T9 | Consecutive quotient law and dilation law
Status: Unconditional  
The consecutive normalized quotient tends to exp(p(2Θ))/4.  
Artifacts: REPORT.md §T9  
Priority: highest

**C1 · 108.1 · line 59**

### T10 | Pascal averaging of a binary walk
Status: Unconditional  
Pascal averaging acts directly on the Run 107 bit walk.  
Artifacts: REPORT.md §T10  
Priority: high

**C1 · 108.1 · line 65**

### T11 | Unsigned binary carries on every short window
Status: Unconditional  
Unsigned comparisons support a short-window carry test.  
Artifacts: REPORT.md §T11  
Priority: high

**C1 · 108.1 · line 71**

### T12 | A local test with unknown starting height
Status: Unconditional  
Local recentering removes the unknown initial height.  
Artifacts: REPORT.md §T12  
Priority: high

**C1 · 108.1 · line 77**

### T13 | Exact retained checks and synthetic changes
Status: Unconditional  
Exact digit checks include synthetic changes of the input.  
Artifacts: REPORT.md §T13, local.log, local.py  
Priority: high

**J1 · 108.2 · line 83**

### T14 | A positive filter for all critical ordinates up to T
Status: Unconditional  
A positive convolution filter suppresses low critical frequencies.  
Artifacts: REPORT.md §T14  
Priority: high

**J1 · 108.2 · line 89**

### T15 | Critical oscillation in a log interval of length O(log log log X)
Status: Unconditional  
Short logarithmic intervals support a critical oscillation estimate.  
Artifacts: REPORT.md §T15  
Priority: high

**J1 · 108.2 · line 95**

### T16 | Two raw prefix energies at one cutoff
Status: Unconditional  
Two raw prefix energies suffice for the indicated comparison.  
Artifacts: REPORT.md §T16  
Priority: highest

**J1 · 108.2 · line 101**

### T17 | The fixed pair and the fixed peak threshold
Status: Unconditional  
The fixed-pair overlap distinguishes the peak threshold.  
Artifacts: REPORT.md §T17  
Priority: high

**J1 · 108.2 · line 107**

### T18 | The critical edge with complete paired tails
Status: Unconditional  
The critical-edge argument extends to complete tails.  
Artifacts: REPORT.md §T18  
Priority: high

**J1 · 108.2 · line 113**

### T19 | Plateau control on actual paired histories
Status: Unconditional  
Actual paired histories have a quantified plateau estimate.  
Artifacts: REPORT.md §T19, rectangle.json, rectangle.log, rectangle.py, rectangle.return, rectangle.submitted.json, native_evidence/  
Priority: high

**J1 · 108.2 · line 119**

### T20 | Random processing near completion
Status: Unconditional  
The last random omissions admit a separate analysis.  
Artifacts: REPORT.md §T20  
Priority: high

**J1 · 108.2 · line 125**

### T21 | Uniform terminal paths and deterministic ranks
Status: Unconditional  
Terminal paths are controlled uniformly across deterministic ranks.  
Artifacts: REPORT.md §T21  
Priority: high

**J1 · 108.2 · line 131**

### T22 | Typical higher-order coefficients of random omission
Status: Unconditional  
Higher-order random omission coefficients have typical scales.  
Artifacts: REPORT.md §T22  
Priority: high

**J1 · 108.2 · line 137**

### T23 | Sign reversals at every degree
Status: Unconditional  
The sign reversal construction extends across degrees.  
Artifacts: REPORT.md §T23, bracket0.json, bracket0.return, bracket1.json, bracket1.return, native_evidence/  
Priority: high

**J1 · 108.2 · line 143**

### T24 | Recovering the completed exponent by partial reinsertion
Status: Unconditional  
Partial reinsertion recovers the exponent of the completed history.  
Artifacts: REPORT.md §T24  
Priority: high

**J1 · 108.2 · line 149**

### T25 | Fluctuations in the sign transition and the effect of pairing
Status: Unconditional  
Pairing changes the fluctuations near transition.  
Artifacts: REPORT.md §T25  
Priority: high

**J1 · 108.2 · line 155**

### T26 | A spacing-independent dilation inequality
Status: Unconditional  
Dilation bounds avoid a spacing assumption.  
Artifacts: REPORT.md §T26  
Priority: high

**J1 · 108.2 · line 161**

### T27 | Balanced random prefixes at the same rank
Status: Unconditional  
Balanced prefixes can be compared at a common processing rank.  
Artifacts: REPORT.md §T27  
Priority: high

**J1 · 108.2 · line 167**

### T28 | Four raw equal-rank energies, without randomization
Status: Unconditional  
Four deterministic equal-rank energies remove the sampling choice.  
Artifacts: REPORT.md §T28  
Priority: highest

**J1 · 108.2 · line 173**

### T29 | One ordinary prefix at the square-root boundary
Status: Unconditional  
The ordinary prefix has a separate square-root boundary.  
Artifacts: REPORT.md §T29  
Priority: high

**J1 · 108.2 · line 179**

### T30 | A resonance criterion for narrow omissions
Status: Unconditional  
Narrow omissions admit a resonance condition.  
Artifacts: REPORT.md §T30  
Priority: high

**J1 · 108.2 · line 185**

### T31 | A bounded collection of omission intervals removes the phase restriction for a finite isolated edge
Status: Unconditional  
Boundedly many intervals can remove the phase condition at a finite isolated edge.  
Artifacts: REPORT.md §T31  
Priority: high

**J1 · 108.2 · line 191**

### T32 | Power saving by a wider omission band with no isolated-edge assumption
Status: Unconditional  
Wider bands give a power saving without an isolated edge.  
Artifacts: REPORT.md §T32  
Priority: highest

**J1 · 108.2 · line 197**

### T33 | Long short intervals for the ordinary Möbius function
Status: Unconditional  
The short interval estimates transfer to ordinary Möbius sums.  
Artifacts: REPORT.md §T33  
Priority: high

**J1 · 108.2 · line 203**

### T34 | Realizing a suppressing prefix when Θ=1
Status: Unconditional  
The endpoint Θ=1 admits a suppressing prefix.  
Artifacts: REPORT.md §T34  
Priority: high

**J1 · 108.2 · line 209**

### T35 | An arithmetic criterion using only the last overlap block
Status: Unconditional  
The last overlap block yields a criterion by optimization over subsets.  
Artifacts: REPORT.md §T35  
Priority: highest

**J1 · 108.2 · line 215**

### T36 | Convex reduction with an absolute rounding error tending to zero
Status: Unconditional  
Fractional optimization has a vanishing absolute rounding error.  
Artifacts: REPORT.md §T36  
Priority: high

**J1 · 108.2 · line 221**

### T37 | A single construction without any spectral inputs
Status: Unconditional  
A construction eliminates spectral inputs.  
Artifacts: REPORT.md §T37  
Priority: high

**J1 · 108.2 · line 227**

### T38 | Minimum count for a terminal energy reduction
Status: Unconditional  
Off RH the minimum omitted count for halving is X^(aΘ+o(1)).  
Artifacts: REPORT.md §T38  
Priority: highest

**J1 · 108.2 · line 233**

### T39 | Initial segments and a two-cutoff test
Status: Unconditional  
Initial segments versus unrestricted subsets at adjacent powers of two give an equivalence.  
Artifacts: REPORT.md §T39  
Priority: highest

**J1 · 108.2 · line 239**

### T40 | What a mean-square trigonometric approximation would predict
Status: Open / Diagnostic  
Mean-square trigonometric predictions are separated from unconditional bounds.  
Artifacts: REPORT.md §T40  
Priority: high

**J1 · 108.2 · line 245**

### T41 | Finite minimization over the terminal band
Status: Unconditional  
Terminal minimization extends through X=2^37.  
Artifacts: REPORT.md §T41, band_oracle.cpp, certify.log, certify.py, certify_bug.log, certify_bug.py, gainHIGH.json, gainHIGH.return, gainLOW.json, gainLOW.return, largebox.log, largebox.py, next.log, rankcheck.py, scan.cpp, scan.log, scan35.log, scan37.log, scan_bug.cpp, terminal.py, terminal.tsv, native_evidence/  
Priority: highest

**C5 · 108.2 · line 251**

### T42 | A subpower batch with a factor-four law per interaction order
Status: Unconditional  
A subpower batch exhibits a factor-four interaction law.  
Artifacts: REPORT.md §T42  
Priority: high

**C5 · 108.2 · line 257**

### T43 | Critical integrated estimate with a power saving in the logarithm
Status: Unconditional  
The critical integrated bound saves a power of the logarithm.  
Artifacts: REPORT.md §T43  
Priority: high

**C5 · 108.2 · line 263**

### T44 | One deterministic polylogarithmic batch and its exact response curve
Status: Unconditional  
The normalized batch response on RH is R through one and 1+log R above one.  
Artifacts: REPORT.md §T44  
Priority: highest

**C5 · 108.2 · line 269**

### T45 | Uniform pole cancellation by a bounded causal operator
Status: Unconditional  
A causal operator cancels the selected poles uniformly.  
Artifacts: REPORT.md §T45  
Priority: high

**C5 · 108.2 · line 275**

### T46 | A local estimate for reciprocal zeta at the critical saddle
Status: Unconditional  
A local reciprocal-zeta bound controls the critical saddle.  
Artifacts: REPORT.md §T46  
Priority: high

**C5 · 108.2 · line 281**

### T47 | Phase separation for arbitrary dense subsets
Status: Unconditional  
Phase separation applies to dense subsets.  
Artifacts: REPORT.md §T47  
Priority: high

**C5 · 108.2 · line 287**

### T48 | Full leading term for the signed energy
Status: Unconditional  
The signed energy admits a leading term.  
Artifacts: REPORT.md §T48  
Priority: high

**C5 · 108.2 · line 293**

### T49 | The polynomial exponent on both sides of the transition
Status: Unconditional  
The batch energy exponent is 2 max(Θ,b)−1.  
Artifacts: REPORT.md §T49  
Priority: highest

**C5 · 108.2 · line 299**

### T50 | One sign test using integers only
Status: Unconditional  
The integrated batch sign can be tested by integers.  
Artifacts: REPORT.md §T50  
Priority: highest

**C5 · 108.2 · line 305**

### T51 | Opposite signs in fixed windows after moving omissions
Status: Unconditional  
Moving omissions preserve opposite signs in fixed windows.  
Artifacts: REPORT.md §T51  
Priority: high

**C5 · 108.2 · line 311**

### T52 | Finite integer sign sweep
Status: Unconditional  
Finite integer signs are swept across cutoffs.  
Artifacts: REPORT.md §T52, check_sign.log, check_sign.py, sign.cpp, sign1.tsv, sign2.tsv, sign3.tsv  
Priority: high

**C5 · 108.2 · line 317**

### T53 | How the pairing changes the critical singularity
Status: Unconditional  
Consecutive pairing changes the branch at the critical point.  
Artifacts: REPORT.md §T53  
Priority: high

**C5 · 108.2 · line 323**

### T54 | A resolved sign transition at the critical batch size
Status: Unconditional  
A scaled profile resolves the critical batch transition.  
Artifacts: REPORT.md §T54  
Priority: highest

**C5 · 108.2 · line 329**

### T55 | The two outer signs and the exact crossing count
Status: Unconditional  
Outer signs fix the crossing count.  
Artifacts: REPORT.md §T55  
Priority: high

**C5 · 108.2 · line 335**

### T56 | A constant displacement between the two crossings
Status: Unconditional  
The two crossing locations have a constant displacement.  
Artifacts: REPORT.md §T56, crossing.log, crossing.py, shift0.json, shift1.json, native_evidence/  
Priority: highest

**C5 · 108.2 · line 341**

### T57 | A sharper integrated bound under RH
Status: Unconditional  
RH implies a strengthened integrated bound.  
Artifacts: REPORT.md §T57  
Priority: high

**C5 · 108.2 · line 347**

### T58 | Removing the smoothing in integrated observations
Status: Unconditional  
Integrated observations can dispense with smoothing.  
Artifacts: REPORT.md §T58  
Priority: high

**C1 · 108.3 · line 353**

### T59 | A sign criterion with no omissions, using only integer division
Status: Unconditional  
A completed consecutive history with bitlength of bitlength depth gives a terminal sign criterion.  
Artifacts: REPORT.md §T59  
Priority: highest

**C1 · 108.3 · line 359**

### T60 | The sharp coefficient of log log X on RH
Status: Unconditional  
The critical log log coefficient is sharp.  
Artifacts: REPORT.md §T60  
Priority: high

**C1 · 108.3 · line 365**

### T61 | Why the integer staircase has two early reversals
Status: Unconditional  
Two simple real roots in (1/2,1) control reversals at linear depth.  
Artifacts: REPORT.md §T61, certD.log, certD.py, discrete.log, discrete.py  
Priority: highest

**C1 · 108.3 · line 371**

### T62 | A two-term law for the last negative depth at every X
Status: Unconditional  
The last negative depth has a log X term and a multiplicity-dependent log log X term.  
Artifacts: REPORT.md §T62  
Priority: highest

**C1 · 108.3 · line 377**

### T63 | Five adjacent sublinear depths at a single cutoff
Status: Unconditional  
Five adjacent registers probe the sublinear depth regime.  
Artifacts: REPORT.md §T63  
Priority: high

**C1 · 108.3 · line 383**

### T64 | Reading Θ from the signs at one cutoff
Status: Unconditional  
Sign changes recover Θ by an equation for the dominant pole.  
Artifacts: REPORT.md §T64  
Priority: highest

**C1 · 108.3 · line 389**

### T65 | Uniform local rotation without a pole spacing hypothesis
Status: Unconditional  
Local rotation is uniform without prescribed pole separation.  
Artifacts: REPORT.md §T65  
Priority: high

**C1 · 108.3 · line 395**

### T66 | An arbitrarily slowly growing number of signs suffices
Status: Unconditional  
Any divergent budget of terminal signs suffices asymptotically.  
Artifacts: REPORT.md §T66  
Priority: highest

**C1 · 108.3 · line 401**

### T67 | A direct decoder with two summation rules
Status: Unconditional  
Two summation rules yield a direct angle decoder.  
Artifacts: REPORT.md §T67  
Priority: highest

**C1 · 108.3 · line 407**

### T68 | Return to Run 107 T35a using only unsigned two-step defects
Status: Unconditional  
Run 107 T35 comparisons determine the coarse walk exactly.  
Artifacts: REPORT.md §T68  
Priority: highest

**C1 · 108.3 · line 413**

### T69 | Removing the log-cubed buffer with the finer bit
Status: Unconditional  
The finer bit gives all-site positivity under RH with one-sided carried division.  
Artifacts: REPORT.md §T69  
Priority: highest

**C1 · 108.3 · line 419**

### T70 | A bounded-error law for the last negative depth from unsigned bits
Status: Unconditional  
The last negative depth from the fine stream is 2a* log X+O(1) off RH.  
Artifacts: REPORT.md §T70  
Priority: highest

**C1 · 108.3 · line 425**

### T71 | Sparse recovery of Θ from the two-step comparisons
Status: Unconditional  
Sparse sign recovery applies to unsigned comparisons even without an attained edge.  
Artifacts: REPORT.md §T71  
Priority: highest

**C1 · 108.4 · line 431**

### T72 | Strong quadratic variation and threshold events
Status: Unconditional  
Strong quadratic variation controls hysteretic events.  
Artifacts: REPORT.md §T72  
Priority: highest

**J1 · 108.4 · line 437**

### T73 | A bound on the total weight of every terminal optimizer
Status: Unconditional  
The total weight of an optimizing subset satisfies a bound.  
Artifacts: REPORT.md §T73  
Priority: high

**J1 · 108.4 · line 443**

### T74 | Exact terminal energy exponent when high zeros approach the line
Status: Unconditional  
When the high-zero limsup is 1/2 the optimized exponent is a(2Θ−1).  
Artifacts: REPORT.md §T74  
Priority: highest

**C1 · 108.4 · line 449**

### T75 | Finite register checks through 2^34
Status: Unconditional  
Finite register checks reach 2^34.  
Artifacts: REPORT.md §T75, harm.cpp, harm.tsv, harm2.tsv, harmcheck.log, harmcheck.py  
Priority: high

**C1 · 108.4 · line 455**

### T76 | Base-54 digit acquisition and arithmetic checks
Status: Unconditional  
The exact digit sweep reaches 549755813888 with no ambiguous floors after correction.  
Artifacts: REPORT.md §T76, digit19.log, digit19.tsv, digitband.cpp, digitband_bug.cpp, digitcheck.py, digitlut.py, digits19.log, log2.json, log54.json, lut72.dat, pilotdigit.tsv, testdigit.tsv, native_evidence/  
Priority: highest

**C1 · 108.4 · line 461**

### T77 | Finite strong variation and the effect of a phase shift
Status: Unconditional  
The actual and phase-averaged counts differ substantially in the last block.  
Artifacts: REPORT.md §T77, phaseprofile.py, phaseprofile.tsv, variation.py, variation.tsv, variation_first.py, variation_idx.py, variation_idx.tsv, varpath.tsv  
Priority: high

**C1 · 108.4 · line 467**

### T78 | Two large opposite excursions at the same dyadic boundary
Status: Unconditional  
Opposite excursions occur near common binary boundaries on RH.  
Artifacts: REPORT.md §T78  
Priority: highest

**C1 · 108.4 · line 473**

### T79 | A family of exact variation exponents
Status: Unconditional  
Strong p-variation has the stated exponent over the indicated range of p.  
Artifacts: REPORT.md §T79  
Priority: highest

**C1 · 108.4 · line 479**

### T80 | A corrupted two-step comparison reverses a whole stretch
Status: Unconditional  
A comparison error can reverse a full interval of steps.  
Artifacts: REPORT.md §T80  
Priority: high

**C1 · 108.4 · line 485**

### T81 | A known-frequency control for the two-angle decoder
Status: Open / Diagnostic  
A known-frequency signal checks the two-angle recovery formula.  
Artifacts: REPORT.md §T81, control_angle.log, control_angle.py, control_stream.log, control_stream.py  
Priority: high

**C1 · 108.5 · line 491**

### T82 | An integer area test with one addition per even sample
Status: Unconditional  
Either one-sided area bound suffices and RH gives even-site mean square below 1/128.  
Artifacts: REPORT.md §T82  
Priority: highest

**C1 · 108.5 · line 497**

### T83 | One predetermined comparison per site, with only one sign visible
Status: Unconditional  
A single lowbit threshold and cubic hit weight recover exponent 4Θ−1 with a linear floor.  
Artifacts: REPORT.md §T83  
Priority: highest

**C1 · 108.5 · line 503**

### T84 | Arbitrarily small positive sampling exponent with a single prescribed sign
Status: Unconditional  
Any fixed positive sampling exponent suffices for deterministic one-sign recovery.  
Artifacts: REPORT.md §T84  
Priority: highest

**C1 · 108.5 · line 509**

### T85 | A uniform tail bound for the digit comparisons
Status: Unconditional  
On RH the square root of the height has a bounded exponential moment and the full score has linear order.  
Artifacts: REPORT.md §T85  
Priority: highest

**C1 · 108.5 · line 515**

### T86 | Exact structure of the hit runs and a receiver without a site counter
Status: Unconditional  
Forced runs give sharp universal charge bounds verified through length 256.  
Artifacts: REPORT.md §T86, rungaps.log, rungaps.py  
Priority: highest

**C1 · 108.5 · line 521**

### T87 | Counting all-one substrings by addition alone
Status: Unconditional  
Counting all-one substrings yields exponent 2Θ and an RH equivalence with a two-integer receiver.  
Artifacts: REPORT.md §T87, digit18.tsv, digit19.tsv, log2.return, log54.return, margins108.log, margins108.py, runwords.log, runwords.py  
Priority: highest

**C1 · 108.5 · line 527**

### T87b-open | Independent signed or run-length estimate
Status: Open / Diagnostic  
Derive a subpower excess over linear total squared run length on an unbounded sequence directly from the digit source.  
Artifacts: REPORT.md §T87b
Priority: highest
