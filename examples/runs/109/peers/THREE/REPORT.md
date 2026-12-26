# THREE | Run 109 consolidated manuscript index

**Nine manuscript drafts and one contribution to ONE's processing-order paper.** The twelve working titles and eighteen earlier source topics are mapped below. The first four papers follow a single binary record through measurement, comparison, counting and identification. The fifth studies what changes when prime pairs are left out. Papers six through nine cover probability, experiment design and analysis outside SAM. The original derivations, hypotheses, controls and open estimates follow the publication plan.

**How to read the IDs.** R104 and R105 use THREE's TH3- and T3- numbers, respectively. R107 and R108 use separate THREE T-number sequences. A bare R109 number means 109-THREE with that suffix. Lettered subentries travel with their parent unless assigned separately. Search the ledger by run and ID for each artifact list. The register assigns 329 entries to C1–C9, 81 to J1 and four to evidence management. Paths in this plan start in the current THREE folder. Inherited paths start in the corresponding source directory printed above each ledger. Peer links refer to the indicated sections of `../ONE/REPORT.md`, `../TWO/REPORT.md` and `../FOUR/REPORT.md`. Paper labels are local to each peer. Status and priority belong to the individual results retained below.

### Delivery and coverage

**Jump to a manuscript** · [C1 Runs](#three-c1) · [C2 Edits](#three-c2) · [C3 Counts](#three-c3) · [C4 Queries](#three-c4) · [C5 Omissions](#three-c5) · [C6 Ring timing](#three-c6) · [C7 Particle budget](#three-c7) · [C8 Rotor and peaks](#three-c8) · [C9 Branching laws](#three-c9)

**Evidence** · [Current register](#three-register) · [Run 104](#three-r104) · [Run 105](#three-r105) · [Run 107](#three-r107) · [Run 108](#three-r108)

The nine complete draft texts follow the source ledgers under the heading “THREE | Manuscript drafts”. J1 is integrated into ONE-J. For the new results read the 109-THREE entries first. The source ledger then supplies the inherited arguments and their individual artifact references.

| Record set | Unconditional | Control / Failed-as-declared | Open / Diagnostic | Total |
|---|---:|---:|---:|---:|
| Runs 104, 105, 107 and 108 | 294 | 0 | 37 | 331 |
| Run 109 THREE | 67 | 4 | 12 | 83 |
| All records | 361 | 4 | 49 | 414 |

The four current control records are 1h (failed height coefficients), 36 (unit-cost counterexample), 43 (leaf-cost correction) and 70 (precision loss). Earlier ledgers retain their original statuses, including historical controls classified as diagnostics. Priorities among the 83 current records are 46 highest, 22 high, 13 medium and 2 low. Counts include intermediate results and checks. Each paper's cited hypotheses apply to its conclusions.

## C1 · Reading the zero edge from signed base-54 histories
**Priority** highest · SAM arithmetic

**Central question.** How little of a signed integer history can a receiver keep while still measuring Θ, the supremum of the real parts of the nontrivial zeta zeros?

**Lead results.** Write b(x) for the base-54 digit count of lcm(1,…,x) minus one. Compare b(8i²)−2b(4i²) with 64i(2h−1), h the largest power of two dividing i. For the positive comparison and separately the strict negative counterpart, the longest one-run L satisfies log(1+L)/log n → 2Θ−1. The normalized pth moment has exponent (p−1)(2Θ−1) for p≥1. Every p>1 recovers the edge. Sparse sampling also recovers it under the stated error budgets. R109 1a–g identify the three most ambiguous words for n≥3, recover the exact interval of hidden masses and prove the sharp upper bound ⌊n/2⌋+4W_n, where W_n counts all-one substrings. Normalizing the largest mass interval by n² gives a full limit interval [2/5,104/243]. In contrast every running-credit word has width between ⌊n/2⌋ and 135n/256. The independent subpower bound on L along an unbounded sequence remains open. A second route uses signs at terminal depths and distinguishes whether the edge is attained.

**Outline.** 1. Define digit acquisition, normalization and the one-bit walk. 2. Derive forced runs, substring credit and the extreme-value identity. 3. Compare terminal signs and depth corrections with moment and longest-run readouts. 4. Give aligned deterministic probes, random access and error limits. 5. Present the finite checks and outstanding arithmetic estimate. Put the failed pilot and incompatible stride examples in a reproducibility appendix.

**Worked example.** Reproduce the 1024-square decoder, then the 262144 even-site readings through argument 549755813888. All those even readings gave zero hits. T76 identifies the seven draft rows requiring replacement. Use 001 to demonstrate why a stride of three can falsely suggest a run of three. The zero-hit finite history and eventual nonzero runs in T85c serve different parts of the argument. See R108 T76 and `../../reading/05_REPORT.md` §T85c, line 2894, with R109 13.

**Sources.** R107 T22–36, R108 T1–13, T59–72, T75–87 and T87b-open. R109 1–7,9–10,13–14. Cross-reference ONE-I M10 for the three-way calibration and FOUR F172 in `../../reading/06_REPORT.md` for the adjacent-row statistic. The arithmetic source is shared with C2–C4.

## C2 · How far apart are two sign records of the same zero edge?
**Priority** highest · SAM arithmetic and symbolic dynamics · joint home with FOUR and ONE

**Central question.** Can a rotating arithmetic sign sequence agree with a sequence realizable by a lowbit walk, and how does the answer change when some edits are cheaper?

**Lead results.** Off RH the F132 row has limiting minimum Hamming distance 1/4 per site to compatible words. Under W_j≤dj throughout, the distance becomes max(1/4,1/2−d). At d=1/128 it is 63/128. Among asymptotically optimal outputs the attainable mass width divided by J can converge to any value in [65/128,66/128] by 43a. On RH the row is eventually zero. Giving even-site insertions a separate cost introduces six interior transitions and a further nine in the zero-price credit penalty. Off RH the number of exact Hamming minimizers grows at 0.109259404138… bits per site by result 68. Raising the insertion price above one leaves distance unchanged and lowers that rate to 0.084523299885… by result 69. The common edge measurement does not imply the same sign language.

**Outline.** 1. Derive the fixed-block rotation frequencies from the demodulated polynomial. 2. Characterize legal words and nearest-word recursion. 3. Establish exact truncation at 128 sites and integrate over phase. 4. Add insertion prices, tied counts and the joint cap on insertions and walk credit. 5. Present early rows and correction history, keeping the raw and weighted comparisons distinct. 6. Compare the square clock in ONE M58. For its steps dᵣ, the endpoint equals (d₁+d_R)/2 plus the sum of dᵣ over r≥2 where dᵣ=dᵣ₋₁. This readout uses repeated signs, while the compatibility test uses divisibility.

**Worked example.** In 1101101 there are two even ones and three odd ones. Erasing even hits and filling all sites each cost two under Hamming loss. The cost of filling falls when insertion at an even site is free. At full scale the free-insertion distance is 117/64−159ρ/32≈0.18370029, ρ=3log 2/(2π) turns. The minimum gap at width 128 changes from 6 to 27 as the unit charge is restored. Include the 264 finite signs of FOUR M4.68 alongside this analytic example. See R109 36–43.

**Sources.** R108 THREE T83,T86–87 and FOUR F132–136. R109 36–43a,68–72 with the grammar in 11. Shared sections FOUR M4.65–68,74 and ONE M53–54,58 (formerly ONE P17), including R108 ONE O25–41 in the ONE ledger. The archived FOUR_ROTATION input and return are in `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/FOUR_ROTATION.json`, `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/FOUR_ROTATION.submitted.json` and `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/evidence/FOUR_ROTATION.json`.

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

**Sources.** R109 32–35,45–52,61 with 20,23,26–27,55. TWO P08 (M2.46–49) and P09 (M2.50–63,79,139) retain the general clock and complete-alphabet analysis. This paper carries the irregular binary grammar and its applications.

## C5 · Sign reversals under terminal omissions
**Priority** highest · SAM paired arithmetic

**Central question.** Which omitted pairs can change the terminal sign, and what determines the separation between the two crossings?

**Lead results.** The signed partner spread in R107 T19 has exponent Θ. R108 T42–58 resolve the response to a batch at logarithmic scale. For the fixed T53 matching with 0<α≤1/2, omitting the dense T55 batch one pair at a time in any order gives exactly one positive-to-negative change at sufficiently large common cutoff, allowing one intervening zero. This holds unconditionally for the companion and on RH for the raw short average. On RH with the same order, μ_W−μ_V → ζ′(1/2)/ζ(1/2)−4 in T56. The companion crosses first. The first nonpositive position requires the exact batch centering. Replacing it with its leading asymptotic can move the predicted transition outside its width.

**Outline.** 1. Introduce partner contrasts, spread and their finite sweeps. 2. Separate the optimized omitted sets of ONE's processing-order paper from the fixed dense batches studied here. 3. Derive signed energy, integer tests and the two crossing scales. 4. Resolve the displacement, with the stated critical-line assumptions. 5. Use the finite sign sweep to compare an endpoint with a maximum over a whole window.

**Worked example.** For consecutive pairs, X=2^r, Y=r²/2 and omissions Y<p≤CY, maximize the integer score jU(j) on ⌈√X⌉≤j≤X. At r=20, R108 T52 gives maximum −10833 at 1024 for C=2 and +11618 at 1547 for C=3. At 2^36 the endpoint is negative for C=2,3,4 but the maximum is positive in each case. At C=2 the maximum is 165105926085184 at j=5665017071 and the endpoint is −41964552471342709. All 108 comparisons for r=10 through 18 agreed with independent direct checks. See R108 T52 and `../../reading/05_REPORT.md` lines 1669–1671.

**Sources.** R107 T14–21, R108 T42–58. The c=0 weighted singleton comparison uses TWO P11 M2.141 in `../TWO/REPORT.md`. C1 uses T59–71 on the completed history. ONE's processing-order paper takes T14–41 of R108, including T38's halving exponent, and T73–74 for the associated optimizer. FOUR F2 supplies the complementary terminal geometry. For the separate growing-color experiment, compare FOUR F4 M4.98–100 and `../../reading/06_REPORT.md` §F166, lines 3348–3368. There (166.1) accumulates squared one-sided raw prefixes over j while T52 maximizes a linearly smoothed score. M4.100 gives eventual failure for both signs on every support at b=a for 1/2≤a<1, including the half-power endpoint. This belongs in F4, separate from T55’s fixed-cutoff crossing count.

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

**Sources.** R105 T3-39–80,82–83,85. FOUR M4.20 and M4.33 in `../FOUR/REPORT.md` with `../FOUR/chains.py`, `../FOUR/spectra.py`, and its cited R105 FOUR F105-81,83–84 evidence. The monotone limit θ coth(θ/2) there applies away from θ=0.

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

**Outline.** 1. Establish the peak scale. 2. Compare orders and terminal optimizer bands. 3. Derive the variable-pairing compactness statement. 4. Combine the zero and missing-phase constraints with the radial estimate. 5. Compare sparse and slowly divergent controls. 6. Track the jumps in relative insertion cost at exponents 1/5 and 3/5 in result 64. 7. Compare the cutoff intervals of ONE M81 with the cancellation mechanism of TWO M2.122. Result 66 gives an optimal order up to constants for the paired cancellation example. Results 73–74 give the leading minimum and peak tradeoff for 0<η<δ. 8. Fix the marginal flow and compare pairings. ONE M82–83 and result 67 give a sharp factor 6/5 for [P,2P] without truncation and up to 2 with truncation. Place the detailed rotation and crossing experiments in C2 and C5, respectively.

**Worked example.** Result 60 selects primes by rank in unit log bins and pairs the leftovers sparsely. Every fixed nonzero frequency has phase mass asymptotic to (3/4)log L. This diverges yet violates the necessary lower bound in result 59. In the finite arithmetic profile use R107 T12's maximizing ratio 14.3855441994228… and R108 T41's sweep through 2^37. See R109 59–60, R107 T12 and R108 T41.

**Sources.** R107 T1–13, R108 T14–41,73–74 and R109 56–60,63–67,73–74. For uniform quantile ranks the example in 73 gives G→13/3 for 0<η<δ and G→31/10 for η=δ. Joint references ONE-J M7,60,71–102,104, TWO P11 M2.107–110,113–127,129–131,140 and P18 M2.98–106,111,128 and FOUR M4.55–56,90 with related frequency work in F3 M4.91–96. FOUR's phase construction remains in its own frequency-selection paper. J1 is a shared contribution, counted once under ONE.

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

### Which result replaces an earlier calculation?

The IDs in this table point to the full records and artifact lists below. Each row keeps the original outcome visible alongside the version used in the paper. Current numbers have prefix 109-THREE. The TH3 and T3 prefixes identify Runs 104 and 105 respectively.

| Paper | Earlier result or control | Calculation used in the manuscript |
|---|---|---|
| C1 | Run 108 T76 pilot treated small arguments as small least common multiples | T76 corrected the first seven rows. The corrected sweep had no hits through 262144. T87 gives the asymptotic substring count. |
| C1 | 13 gives the stride-three counterexample. 1h rejects height coefficients 2 and 3. | Proposition 4 requires dyadic stride. Theorem 1c sharpens 1a–b to coefficient 4 and allowance ⌊n/2⌋. |
| C2 | 36 omitted the price of missing even hits | The seven-site test separates Hamming loss from free insertion. Use 37–39 for the price curve. |
| C2 | 43 charged an extra penalty to an odd leaf, giving 1/4 at unit penalty | The corrected gap (1−x)(1+γ) gives 1/2. See C2 §5. |
| C2 | 70 introduced a floating-point value during integer division | 69 uses rational weights. 71 checks the answer independently by insertion count. |
| C3 | 22 records the truncated native display and failed field lookup | Use the full return paths in 21 and 24. See 53 for input and payload matching. |
| C4 | 35 and 50 provide independent finite checks | The proof covers arbitrary binary trees. The checks exhaust the three-bit codebooks and compare adaptive and batched costs separately. |
| C5 and J1 | 58 assumed a nonzero real boundary value for the consecutive product | C5 §3 supplies the square-root factor. Use 57 for the surviving obstruction and ONE M74 for the corrected integral. |
| C6 | T3-20 misnormalized free return. T3-21 still used odds for probability. | Use T3-22 for the biased nine-site limit. |
| C6 | T3-29 failed to separate nearby signs at 54 trits. T3-37 started the separator search too early. | T3-30 resolves the near-peak signs at 72 trits. T3-37 locates the first negative at m=79. |
| C6 | 31 shows why ordering derivative signs alone cannot settle global ties | Use §6 for the finite exceptional set. Full uniqueness outside the covered regions remains open. |
| C7 | T3-44 stalled on the large exponential. T3-70 cycled for 300 iterations. T3-71 stopped at round 37. | T3-45 replaces the exponential calculation. T3-66–72 give the design enclosure using saved witnesses and continuum bounds. |
| C8 | TH3-46 failed its initial bracket. TH3-47 assigned one sign in the two-change region. | §5 uses the extended bracket. TH3-39 and §10 give the integrated derivative argument. |
| C8 | TH3-48–51 lost signs, branch information or contraction | Factor out the exponential, scale the cusp variable, track the square-root product and use second-moment bounds. See §§12–17. |
| C8 | TH3-52 lost a factor two and then a square. TH3-53 encountered display truncation. | Use TH3-35 for the constants and full native copies for TH3-42. |
| C9 | TH3-54 stalled on excluded boundary corners. TH3-55 lost positivity at order 2048. TH3-56 records preliminary sign scans. | Use §3 for exact interior exclusion and §4 for packed squaring through 4096. |
| Register | T3-85 and 44 describe parser and assembly corrections | 62 verifies the embedded records and replay streams. The superseded snapshots are retained separately. |

### Reproducing the delivery

In the Run 109 THREE directory, these commands check the retained experiments and reassemble the delivery. They reuse saved native returns. The expected assertion in the superseded leaf-cost script is checked by the replay driver along with its diagnostic output.

```bash
set -eo pipefail
sha256sum --quiet -c prebuild.sha256
sha256sum --quiet -c shift.sha256
python3 replay_extended.py | cmp - replay_extended.log
python3 hidden_check.py | cmp - hidden_check.log
python3 build.py
python3 report_routes.py
python3 validate_index.py | cmp - index_check.log
cmp REPORT.md MANUSCRIPT_INDEX.md
```

The replay covers 23 earlier local checks plus the hidden-walk computation. Record 53 checks the 464 historical manifest entries and 26 raw, submitted and returned native tasks. Record 62 describes the assembly checks. The original peer files remain in their source directories.

### Primary assignment by source run

Each record appears in one row. Sources reused by another paper are listed on that paper’s card. A zero here means the paper draws on that source through a cross-reference or has no assigned records from it. The two priority columns include the inherited records.

| Paper | 104 | 105 | 107 | 108 | 109 | Total | Highest | High |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 0 | 0 | 34 | 41 | 19 | 94 | 44 | 37 |
| C2 | 0 | 0 | 0 | 0 | 14 | 14 | 7 | 4 |
| C3 | 0 | 0 | 0 | 0 | 17 | 17 | 12 | 4 |
| C4 | 0 | 0 | 0 | 0 | 13 | 13 | 4 | 8 |
| C5 | 0 | 0 | 29 | 17 | 0 | 46 | 11 | 33 |
| C6 | 0 | 40 | 0 | 0 | 4 | 44 | 19 | 18 |
| C7 | 0 | 45 | 0 | 0 | 0 | 45 | 21 | 19 |
| C8 | 43 | 0 | 0 | 0 | 0 | 43 | 9 | 17 |
| C9 | 13 | 0 | 0 | 0 | 0 | 13 | 3 | 6 |
| J1 | 0 | 0 | 39 | 30 | 12 | 81 | 27 | 41 |
| Register | 0 | 0 | 0 | 0 | 4 | 4 | 0 | 0 |
| All | 56 | 85 | 102 | 88 | 83 | 414 | 157 | 187 |

### Register navigation

Shared-register entries 8,44,53,62 preserve the source inventory, assembly correction, return pairing and replay. Evidence paths and the original controls follow. The previous proposals are retained as source synopses, with their current roles determined by this crosswalk.

**Derivation locations.** `report_routes.tsv` points to the full arguments in the archived reports. R104 uses its 25 named sections in report order. R105 includes inline results. R107 and R108 use parent headings for subentries without a separate heading. R109 points directly into the evidence register. Use `source_map.tsv` for the individual result IDs and artifact lists.

**Artifacts.** `report_routes.py`, `consolidated.md`, `validate_index.py`, `index_check.log`, `guide.md`, `source_map.tsv` (individual ID, primary home, inclusive line range, status and priority), `map_index.py`, `build.py`, `evidence_rows.py`, `at_shift/guide.md`, `at_shift/reading_order.md`, `at_shift/evidence_rows.tsv`, `at_shift/MANUSCRIPT_INDEX.md`, `at_shift/REPORT.md`, `at_shift/build.py`, `shift.sha256`, `outbox.jsonl`, `../ONE/outbox.jsonl`, `../TWO/outbox.jsonl`, `../FOUR/outbox.jsonl`, `../../../readings.txt`, `../../../target.md`, `paired.tsv`, `digest.tsv`. The original instructions and notes are linked in the evidence sections.


**Pre-build snapshot.** The 403-entry register and its assembly files are preserved under `prebuild/MANUSCRIPT_INDEX.md`, `prebuild/REPORT.md`, `prebuild/build.py`, `prebuild/consolidated.md`, `prebuild/guide.md`, `prebuild/index_check.log`, `prebuild/map_index.py`, `prebuild/report_routes.tsv`, `prebuild/source_map.tsv`, `prebuild/validate_index.py` with checksums in `prebuild.sha256`.


<a id="three-register"></a>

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

### 109-THREE-1 | Longest runs measure the zero edge and control hidden mass
Status: Unconditional  
Priority: highest

SAM arithmetic. For either fixed sign of 108.5, let L be the longest observed run, clipped at n. Then log(1+L)/log n → α=2Θ−1. Thus RH is equivalent to subpower longest length on any one unbounded subsequence. The receiver needs only the current and record lengths, updating by reset, increment and maximum. In particular, an upper bound L≤n^ε infinitely often gives Θ≤(1+ε)/2.

For the upper estimate, the centered digit difference at j=2i is bounded by 2+(|E(2j²)|+2|E(j²)|)/log 54 with E(x)=ψ(x)−x. By Run 107 T15b and T28a, E(x)=O_η(x^(Θ+η)) for any η>0. Dividing by 128i and rounding gives |t_i|≪_η n^(α+2η). Run 108 T86a forces each run to have length at most twice its center threshold, itself bounded by |t_i| there. For the lower estimate, 2W=Σm(m+1)≤n(L+1). T87 gives W=n^(1+α+o(1)). This route uses only the substring exponent and the pointwise estimate. The cubic comparison in the first handoff is optional.

Artifacts: `hidden_check.py`, `hidden_check.log`, `manuscripts/C1.md`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/rungaps.py`, `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md` T15b,T28a, `../../reading/05_REPORT.md` T82,T83,T86a,T87, `outbox.jsonl` line 2, `guide.md`.

### 109-THREE-1a | Layer estimate for the mass of a hidden walk
Status: Unconditional  
Priority: medium

SAM arithmetic, compatible unit walks in C1. For all such walks Σ y_i≤n+18W_n, improving T87a’s 2n+36W_n. The layer y_i≥3H−1 charges at most 2H sites per hit of exact dyadic threshold H by using the preceding odd multiple of H. Summing the layers with weights 3H gives n+6Σ_hits h²≤n+18W_n by the dyadic run partition. See `manuscripts/C1.md` Lemma 1a.

Artifacts: `manuscripts/C1.md`, `guide.md`, `hidden_check.py`, `hidden_check.log`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/rungaps.py`, `../../reading/05_REPORT.md` T86a,T87a, `outbox.jsonl`.

### 109-THREE-1b | Improvement by successive misses
Status: Unconditional  
Priority: medium

SAM arithmetic, compatible unit walks in C1. The stronger bound Σ y_i≤n+5W_n follows by grouping each missed site with its m following hits. With r hits between that miss and the previous miss, its height is at most 2r+1 since one endpoint has threshold at most r+1 or is the origin. Sum the slope contribution W_n and use 2r(m+1)≤r²+m²+2r, whose sum is at most 4W_n. This includes the clipped last run. See `manuscripts/C1.md` Lemma 1b.

Artifacts: `manuscripts/C1.md`, `guide.md`, `hidden_check.py`, `hidden_check.log`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/rungaps.py`, `../../reading/05_REPORT.md` T86a,T87a, `outbox.jsonl`.

### 109-THREE-1c | Sharp deterministic upper bound for hidden mass
Status: Unconditional  
Priority: highest

SAM arithmetic, compatible unit walks in C1. Σ y_i≤⌊n/2⌋+4W_n by carrying (y−2)²/6 between misses, including a final clipped run. The even-site unit spikes give equality at W=0. The ramp y_i=i−1 through D+⌊D/3⌋ for dyadic D forces coefficient four. Independent integer recursion confirmed the bound through 256. With linear allowance n, coefficients two and three first fail at lengths five and nine respectively on that ramp. See `manuscripts/C1.md` Theorem 1c. The mounted menu has no optimizer over walk height and trailing length. The check extends Run 108 rungaps.py.

Artifacts: `manuscripts/C1.md`, `guide.md`, `hidden_check.py`, `hidden_check.log`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/rungaps.py`, `../../reading/05_REPORT.md` T86a,T87a, `outbox.jsonl`.

### 109-THREE-1d | The exact interval of attainable masses
Status: Unconditional  
Priority: highest

SAM arithmetic, compatible unit walks in C1. Every integer mass between the sums of the lower hit tents and upper miss constraints is achievable. Lower a highest site still above its minimum by one repeatedly. Twice the mass is at least W_n+Σ_runs ⌈m/2⌉ by summing the end tents, sharp on complete runs. Running credit gives mass at most 17n/32 by 1c. Enumeration through length eleven matched all intervals. At eleven, 00101110111 realizes the largest width 46 among 131 words, from 9 to 55. See Theorem 1d in the same paper.

Artifacts: `manuscripts/C1.md`, `guide.md`, `hidden_check.py`, `hidden_check.log`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/rungaps.py`, `../../reading/05_REPORT.md` T86a,T87a, `outbox.jsonl`.

### 109-THREE-1e | All maximizers of hidden-mass ambiguity
Status: Unconditional  
Priority: high

SAM arithmetic, compatible unit walks in C1. The maximum width is n(n−1)/2 minus the least mass of the ramp word missing exactly powers of two. On each block [D,2D−1] with dyadic D a miss at D permits no sitewise gain, while a hit at D sacrifices D−1 at the start for at most one per later site. Only changing site 1 or changing 1 and 2 together (n≥3) can tie the ramp. Width is asymptotic to 5n²/12 at n=2^m−1. Direct enumeration through 24 matched the maximizing sets, with three of 18280 words attaining 219 at length 24. See Theorem 1e.

Artifacts: `manuscripts/C1.md`, `guide.md`, `hidden_check.py`, `hidden_check.log`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/rungaps.py`, `../../reading/05_REPORT.md` T86a,T87a, `outbox.jsonl`.

### 109-THREE-1f | Cutoff dependence of maximum ambiguity
Status: Unconditional  
Priority: high

SAM arithmetic, compatible unit walks in C1. The normalized maximum width has full limit interval [2/5,104/243], attained at its ends along ⌊5D/3⌋ and 9D/8 with D dyadic. Subtract the mass of a clipped tent from the ramp sum after the completed tents. Corollary 1f derives the continuous profile from this exact formula. Envelope sweeps matched through 512. At D=2²⁴ the two integer checks give 0.399999978 and 0.427983509 truncated to nine decimals.

Artifacts: `manuscripts/C1.md`, `guide.md`, `hidden_check.py`, `hidden_check.log`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/rungaps.py`, `../../reading/05_REPORT.md` T86a,T87a, `outbox.jsonl`.

### 109-THREE-1g | Typical and credit-constrained ambiguity
Status: Unconditional  
Priority: highest

SAM arithmetic, compatible unit walks in C1. Hidden-mass width is between ⌊n/2⌋ plus odd hits minus initial run length and ⌊n/2⌋+7W_n/2. Raise all hits and even misses after the initial run on the least walk. This yields [⌊n/2⌋,135n/256] under running credit. Under C3 uniform word counting, width is typically linear and exceeds (3/4−η)n with probability tending to one for every η>0, by conditioning on even bits and the split recurrence for W. The same enumeration verified the lower comparison through 24. See C1 Theorem 1g.

Artifacts: `manuscripts/C1.md`, `guide.md`, `hidden_check.py`, `hidden_check.log`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/rungaps.py`, `../../reading/05_REPORT.md` T86a,T87a, `outbox.jsonl`. See also `manuscripts/C3.md` Lemma 1.

### 109-THREE-1h | Failed coefficients two and three
Status: Control / Failed-as-declared  
Priority: medium

SAM arithmetic, compatible unit walks in C1. With linear allowance n, the proposed inequalities Σ y_i≤n+cW_n fail at c=2 and c=3. The ramp y_i=i−1 first violates them at n=5 with mass 10 and W=2, and n=9 with mass 36 and W=8 respectively. The merged-state search maximized each discrepancy separately through length 256. The replacement is 1c. These are integer counterexamples with no native control declaration.

Artifacts: `manuscripts/C1.md`, `guide.md`, `hidden_check.py`, `hidden_check.log`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/rungaps.py`, `../../reading/05_REPORT.md` T86a,T87a, `outbox.jsonl`.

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

### 109-THREE-43a | Range of hidden mass at the optimal credit-constrained edit rate
Status: Unconditional  
Priority: high

SAM arithmetic, conditional branch of the distance theorem. If Θ>1/2, among compatible words with running or terminal W≤J/128 and Hamming cost (63/128+o(1))J relative to the sign row in C2, the normalized width of attainable walk masses has full limit interval [65/128,66/128]. Near-optimality forces only o(J) substring cost in nonsingleton runs. The envelopes of 1d then give width J/2+J/128+2P+o(J), with P counting multiples of four flanked by hits. The disjoint pairs occur in the input at rate (2ρ−1/2)/4>1/128, ρ=3 log 2/(2π). Mixing double and single choices across two segments realizes all limits while respecting prefix credit. This separates agreement in edit cost from recovery of hidden mass. When J is divisible by four and all H hits are odd, the exact width is J/2+H+2P−w₁+2w_{J−1}. Direct envelope sweeps matched all 21844 such words for J=4,8,…,28 combined.

Artifacts: `hidden_check.py`, `hidden_check.log`, `manuscripts/C2.md` Corollary 5a and Proposition 2, `manuscripts/C1.md` Lemma 1a and Theorem 1d, `guide.md` records 1a,1d,36–43, `../FOUR/REPORT.md` M4.65, `../../reading/06_REPORT.md` F132–135. Analytic derivation.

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

Outside SAM, source custody. All 464 entries of the four prior THREE manifests matched their retained bytes, in order 123,113,48,180. Submission preserved every original payload field and added only source_binding inside the payload, matching the outer binding in each case. The exact submitted payloads matched native_payload in the full returns for 20 inherited tasks and six new ones. All 26 returned COMPLETED without a control_outcome field. The count of digest entries differs from the recursive file inventory because the inventories cover different files. The pairing table supplies the submitted task and full return even where a historical artifact field named only a directory or display.

Artifacts: `validate_index.py`, `index_check.log`, `custody.py`, `custody.log`, `digest.tsv`, `paired.tsv`, `paths.txt`, `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/SHA256SUMS`, `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/RECEIPTS.sha256`, `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/SHA256SUMS`, `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/SHA256SUMS`, results 8,21,24.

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

The consolidated register retains 414 entries, including the present record. The validation script checked each source block verbatim, all twelve previous titles, eighteen topic headings, ten sets of proposal fields and the native keys. Its first heading matcher skipped the “Joint contribution” prefix on J1. Including that prefix resolved the count without changing the proposal. Each of the nine manuscripts appears once in the assembled text, in card order and under its corresponding title. The file check resolved 208 distinct names counted separately by paper. The initial parser also matched the inner .py in repair_superseded.py.txt. Checking the full archived suffix removed that spurious missing file.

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

### 109-THREE-73 | The leading cost of crossing a cancellation
Status: Unconditional  
Priority: highest

SAM paired arithmetic, ONE-J. In 66 restrict to 0<η<δ, keep any admissible inventories and internal matchings, and put w=P^(−η/2). For the upper primes let F(x) be the fraction exceeding P²(1+w²x), and G=∫₀⁵ F(x)² dx, so 4≤G≤5. Write E for augmented energy, and Q for the cost of processing just these bands. Then

    min_orders Q ∼ Q_upper-first ∼ 2π/(Mw√G).

No convergence of the rescaled upper inventory is required. The constant uses the empirical G at each P. The leading cost comes from a vanishing proportion of the low insertions near cancellation. This supplies the endpoint term of the peak tradeoff in 74.

**Upper bound.** After all C upper primes, let m=M/2−s low pairs already be present, s≥1. Uniformly for s=O(Mw), the next squared jump is (4+o(1))M²/P² and

    P² E(m,C) = 4M²s²+C²w²G+o(M⁴w²).

Indeed the new products have count 4m, all at P²(1+O(P^−δ)). The two newly inserted low primes alone cost O(1/P) in squared norm. Integrating the squared product staircase from its last jump to X gives the leading jump, since X/P²→∞. For the energy, below P² the contribution after scaling is O(P²+M²P)=o(M⁴w²). The low product window has relative width O(P^−δ)=o(w²). Elsewhere in the upper window the staircase is CF(x)+O(Ms+M), and the weight in x after scaling is w²(1+o(1)). Beyond the window the final plateau is 1−2m+D_m−C with D_m=2m(m−1) and C−D_m=2Ms+O(s²+s). These estimates give the expansion. Thus the step costs on this scale are asymptotic to

    1/[s²+M²w²G/16].

Sum through s≤K Mw and then send K to infinity. The remaining cost is O(1/(K Mw)+1/M) by 66. The preliminary upper insertions cost O(1/P). Integration on the half-line gives the displayed constant.

**First-crossing lower bound.** Take m as in 66. Along a subsequence with m/M→0 the bound there is ≫1/max(√P,mw), which exceeds 1/(Mw) by a diverging factor. Otherwise pass to m/M bounded below. Write r=D_m/C∈(0,1]. Immediately before low insertion i+1, i=m−s with 1≤s≤K Mw, the upper count n_i satisfies D_i<n_i≤D_m. Thus the deficit is at most 4ms. In the upper window the remaining upper staircase divided by C is bounded by min(F(x),r). Replacing its count by the actual signed history adds O_K(M²w+M) before division outside the negligible low-product window. The key inequality is

    ∫₀⁵ min(F(x),r)² dx ≤ rG.

On [0,4) the difference from rF² is −r(1−r), and on [4,5] it is at most r²(1−r) by considering F≤r and F≥r separately. The energies are consequently bounded above after scaling by (4ms)²+rC²w²G+o_K(M⁴w²). Each squared step is (16+o(1))m²/P². As rC²/(16m²)∼M²/16, the same half-line sum gives the lower bound, uniformly over all interleavings. This proof also localizes the bound to o(M) steps by taking K to infinity sufficiently slowly.

**Worked example for 73 and ONE-J §5.5, uniform prime ranks.** Use TWO M2.140 with δ sufficiently small and 0<η≤δ. It gives (1+o(1))P^(1−δ)/log P low primes and (1+o(1))P^(2−η)/(2 log P) upper primes, with the same proportions in every fixed subinterval of either rescaled band. This also resolves the population margin in 66, since the first count is asymptotic to 2M and the second dominates C. From each sorted list of length N take ranks ⌈jN/m⌉ for j=1,…,m with m=M or C respectively. The ranks are distinct and their empirical distributions in the normalized bands tend to uniform by the subinterval estimate. Consequently F tends to one up to x=4 and to 5−x on [4,5]. In 73 with η<δ this gives G→4+1/3=13/3.

At equality η=δ use the extended functional of ONE-J (5.6), G=∫₀⁵(A+F−1)² dx, with A the fraction of permitted low products at or below P²(1+w²x). For low primes P(1+P^(−δ)u) the product coordinate is u+v+P^(−δ)uv. Removing the diagonal and each forbidden partner changes the ordered empirical product distribution by O(1/M) in total variation. The remaining scaled sums thus converge in distribution to the sum of two independent uniforms on [0,1]. The limiting A equals x²/2 on [0,1] and 1−(2−x)²/2 on [1,2]. Dominated convergence gives

    ∫₀² A² dx → 1/20 + (1−1/3+1/20) = 23/30,
    G → 23/30 + 2 + 1/3 = 31/10.

Thus Mw times the unrestricted minimum Q tends to 2π√(3/13) for fixed η<δ and 2π√(10/31) for η=δ, independently of the internal matching. The difference comes from resolving the low-product distribution on the same scale as the upper primes.

Artifacts: `guide.md`, `outbox.jsonl`, results 65–66, `../TWO/REPORT.md` M2.122–123,140, `../TWO/manuscripts/P11.md` §7, `../ONE/REPORT.md` M71,97–98,104, `../ONE/manuscripts/ONE-J.md` §§5.5,5.7, `../ONE/outbox.jsonl` (constant-deficit schedule). Analytic derivation.

### 109-THREE-74 | A sharp peak and cost curve for the paired bands
Status: Unconditional  
Priority: highest

SAM paired arithmetic under 73. Let B be the maximum augmented energy of the two-band prefix. For Cw√G≤R≤C, among schedules with B≤(1+o(1))R²/P² the sharp achievable cost is

    Q ∼ (2/3)M³/R² + 2π/(Mw√G).

That is, the right side times 1−o(1) is a lower bound for every such schedule, and a schedule exists with asymptotic equality and B∼R²/P². The terminal energy forces the minimum possible peak to be asymptotically C²w²G/P². At this end the leading product BQ is (2/3)M³/P². At the other end 73 gives the minimum Q. These conclusions concern the specified paired prefix.

**Lower bound.** The squared low jumps sum to (2/3+o(1))M³/P² by summing 16m²/P² for 0≤m<M/2. For m=o(M) use 66's upper estimate, and for m comparable to M use the narrow window estimate in 73. Removing any o(M) terms leaves the leading sum unchanged. Remove the steps providing the localized lower bound of 73 and divide the remaining squared jumps by the allowed peak. Adding back the localized cost gives the two terms without double counting. The terminal lower bound follows from the same expansion with s=0.

**Construction.** Arrange the upper pairs so every prefix of n primes approximates nF(x) in upper-tail counts with uniform error o(C). To see existence, take a uniform permutation of the pairs. At each of finitely many prefix and prime-rank grid points the count has variance O(C) by sampling bounded pair counts without replacement. Chebyshev and a union bound give o(C) errors on every fixed grid. Monotonicity between grid points and a slowly refining grid suffice, allowing any fixed internal matching.

Put R′=(1+w)R. After m low insertions track the even upper count obtained by rounding down to an even number

    n(m)=min(C, D_m + √(R′²−D_m²w²G)).

Preload n(0), and after each low insertion add the upper pairs needed to reach the next target. The untruncated derivative with respect to D is 1−Dw²G/√(R′²−D²w²G), between 1−O(√w) and 1. Thus the targets are nondecreasing and an update changes the count by O(M). This is o(R). The slack in R′ avoids a singular derivative near the terminal peak.

Before clipping and after preload the scaled energy is uniformly

    P²E(m,n) = (n−D_m)² + D_m² w²G + o(R²) = R²(1+o(1)).

Indeed the argument of 73 applies with upper tails nF+o(C) and deficit O(R). Replacing n by D_m in the window costs O(w²(CR+R²))+o(C²w²)=o(R²). The error below the window is o(C²w²), and the intermediate updates change the main expression by O(MR+M²). During preload the upper-only peak is at most (1+o(1))R²/P² by direct integration, and the cost is O(1/P) as in 65. Once clipped the deficit C−D_m is at most the square root in the target, giving the same peak upper bound. If clipping starts at preload the peak is attained there. Otherwise the first untruncated target attains it asymptotically.

The low steps before clipping cost at most (2/3+o(1))M³/R². The upper steps following preload cost O(C/R²) because their squared jumps are O(1/P²) and the updates start at energy asymptotic to R²/P². At the first clipped update this remains true by the O(M) increment bound. All subsequent low costs form a suffix of the upper-first schedule, hence cost at most (1+o(1))2π/(Mw√G). The lower bound already established makes this upper bound sharp.

Artifacts: `guide.md`, `outbox.jsonl`, `../ONE/outbox.jsonl` (peak tradeoff and fixed deficit construction), `../ONE/REPORT.md` ONE-J, results 65–66,73. Analytic derivation.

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

<a id="three-r104"></a>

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

<a id="three-r105"></a>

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

<a id="three-r107"></a>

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

<a id="three-r108"></a>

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

# THREE | Manuscript drafts

- C1 · Reading the zero edge from signed base-54 histories (`manuscripts/C1.md`)
- C2 · How far apart are two sign records of the same zero edge? (`manuscripts/C2.md`)
- C3 · How many compatible records survive a running credit test? (`manuscripts/C3.md`)
- C4 · How much does adaptivity save in reading a compatible word? (`manuscripts/C4.md`)
- C5 · Sign reversals under terminal omissions (`manuscripts/C5.md`)
- C6 · What survival on a lossy ring reveals about drift, size and observation time (`manuscripts/C6.md`)
- C7 · Ring experiments with a finite particle budget (`manuscripts/C7.md`)
- C8 · From a slow rotor to the disappearance of a second peak (`manuscripts/C8.md`)
- C9 · Which peak corrections are total sizes of branching trees? (`manuscripts/C9.md`)

<a id="three-c1"></a>

# Reading the zero edge from signed base-54 histories

Sean Brady  
26 December 2026

## Abstract

At each site a single comparison of two base-54 digit counts emits a bit. Fix either sign before reading the sequence. If Θ is the supremum of the real parts of nontrivial zeta zeros, the longest run of ones through n has logarithmic exponent 2Θ−1. The receiver needs only the current and record lengths. Each fixed real run moment of order p>1 recovers the same parameter. The first moment has exponent one for every Θ. We derive an exact dyadic sampling rule, a deterministic sparse schedule and a worst-case error bound. For a fixed word the possible total heights are consecutive integers. Their largest value is bounded by half the prefix length plus four times the all-one substring count, with both coefficients sharp. The arithmetic inputs include the previously established exponent of the all-one substring count. Obtaining an independent subpower bound for the longest run on an unbounded sequence remains open.

## 1. From digits to a binary walk

The least common multiple of 1 through x acquires a factor p at each prime power p^a≤x. Thus its natural logarithm is ψ(x)=Σ_{p^a≤x} log p. For integer x≥1 write b(x)=⌊ψ(x)/log 54⌋, the number of base-54 digits minus one. At i≥1 set

    D_{2i} = b(8i²)−2b(4i²),     u_{2i}=D_{2i}/(128i),
    t_i = ⌊1/2+u_{2i}⌋,         h(i)=2^v₂(i).

Here v₂ counts factors of two. Choose ε=+1 or −1 permanently and transmit z_i=1{εt_i≥h(i)}. The positive comparison is D_{2i}≥64i(2h(i)−1). The negative comparison is D_{2i}<−64i(2h(i)−1). The strict inequality comes from rounding the half-integer upward.

The following results are arithmetic inputs to this paper. Their source locations are given at the end.

1. The positive part y_i=max(0,εt_i) is an integer walk from zero with changes of size at most one. The centered error E(x)=ψ(x)−x satisfies E(x)≪_η x^(Θ+η) for every η>0.
2. For maximal runs of ones in the observed prefix, with a final run clipped at n, put W_n=Σ_m m(m+1)/2, summing over run lengths with multiplicity. The all-one substring theorem gives W_n=n^(2Θ+o(1)) for either sign. Under RH, 128W_n≤n for every n. In particular W_n is eventually positive even on RH.
3. The tail and variation estimates used below give additional information about placement. The main longest-run and moment identities use only inputs 1 and 2.

The statistic W_n counts nonempty all-one intervals by position. For instance 111 contributes six. The update on a one adds the new trailing length to W. The receiver studied here can instead remember just the maximum of those lengths.

## 2. Extreme length and all finite moments

Let L_n denote the maximum length, zero for an empty set of runs. Write α=2Θ−1, so 0≤α≤1. All logs without a subscript are natural.

**Lemma 1.** A hit at i forces every site j of the prefix with |i−j|<h(i) to be a hit. Each maximal run has a unique site of largest h, and if that site is i its interval is

    [i−h(i)+1, min(n,i+h(i)−1)].

Indeed the slope bound gives y_j≥h(i)−|i−j|. For a nonzero displacement shorter than h(i), h(j) equals the largest power of two dividing the displacement. It divides the positive difference on the right, so it cannot exceed that difference. The sites at distance h(i), when present, are divisible by 2h(i). Choosing a site with largest h in the run excludes these neighbors and gives the interval. Its other sites have smaller h.

**Lemma 1a.** Every nonnegative integer walk starting at zero with increments of magnitude at most one satisfies

    Σ_{i≤n} y_i ≤ n + 18W_n.

This strengthens the upper comparison 2n+36W_n of Run 108 T87a. The additive term matters because height one at isolated even sites can be invisible.

For each dyadic H, if y_i≥3H−1 then i≥3H−1. The last site j≤i congruent to H modulo 2H exists and is at distance at most 2H−1. Thus y_j≥H=h(j), a hit. Each such j serves at most 2H sites. For every nonnegative integer y,

    y ≤ 1 + Σ_{H dyadic} 3H · 1{y≥3H−1}.

Indeed if the largest qualifying H is H₀ then y≤6H₀−2, the value of the right side. If none qualifies, y≤1. Summing these levels gives Σ y_i≤n+6Σ_{hits j} h(j)².

For a run centered at i with H=h(i), its first H sites ending at i contribute H²+(H/2)Σ_{d<H dyadic}d≤3H²/2 to the squared thresholds. Partition the remaining sites greedily into blocks of decreasing dyadic lengths given by the binary expansion of the remaining length. Each block starts immediately after a multiple of twice its length, so the identical square-sum estimate applies to it. A block of length d contributes d(d+1)/2 internal substrings. Summing over these disjoint blocks gives Σ_{hits j} h(j)²≤3W_n and proves the claim.

**Lemma 1b (successive misses).** The stronger bound

    Σ_{i≤n} y_i ≤ n + 5W_n

uses only the distances between successive zeros of the output. In particular it applies when the last run ends at the current observation time.

Call a zero bit a miss and include site zero as an initial miss with height zero. For each miss a let m be the number of consecutive hits immediately following it in the prefix. For a>0 write b for the preceding miss, r=a−b−1 and d=r+1. Then

    y_a ≤ 2r+1.

Indeed if h(a)≤d then y_a≤d−1. Otherwise, for b>0, h(b)=h(d)≤d so that y_a≤y_b+d≤2d−1. When b=0 use y_a≤a. Thus the estimate does not require an observation after a.

Group each miss with its following m hits. The sum of heights in the group is at most (m+1)y_a+m(m+1)/2 by the slope bound. At a=0 the first term vanishes. Over positive misses the constant part of (2r+1)(m+1) sums to at most n. The rest satisfies

    2r(m+1) ≤ r²+m²+2r.

The preceding lengths r and following lengths m each use any particular run at most once. Therefore their quadratic terms plus 2r sum to at most 2Σ(m²+m)=4W_n over all runs. The slope terms sum to W_n. This proves the strengthened estimate. The layer argument above remains useful when only counts at individual thresholds are retained.

**Theorem 1c (sharp hidden mass).** For every prefix,

    Σ_{i≤n} y_i ≤ ⌊n/2⌋ + 4W_n.

Both coefficients are optimal. The proof carries a quantity between misses to pay for a possible clipped run. Put P(s)=(s−2)²/6. For consecutive misses a,b, including the initial miss a=0, let s=y_a, t=y_b, d=b−a. We claim

    Σ_{a<i≤b}(y_i−1/2) + P(t)−P(s) ≤ 2d(d−1).

The right side is four times the substring count between misses. At least one endpoint height is ≤d−1 by the divisibility argument of Lemma 1b. For d=1 one endpoint is zero and the other is zero or one, yielding the claim directly. For d≥2 and t≤d−1, bounding backwards by t+b−i gives a sum at most 3d²/2−2d. The potential increase is at most max(4,(d−3)²)/6≤d²/2. Otherwise s≤d−1 and d≤t≤s+d. Bounding forwards by s+i−a gives a sum at most ds+d²/2. The potential increase is at most d(2s+d−4)/6. Adding and substituting s≤d−1 gives the claim.

The first gap saves at least 1/2. For d=1 both endpoints are zero. For d≥2 with t≥d the forward estimate saves 4d(d−1)/3 because s=0. With t≤d−1 the backward estimate saves at least d²/2−max(4,(d−3)²)/6≥1/2. If the final miss has height s and m hits follow, then

    Σ_tail(y_i−1/2) − 2m(m+1) ≤ m(s−2)−3m²/2 ≤ P(s).

After telescoping, the excess over n/2+4W_n is at most P(0)−1/2=1/6, which rounds down as claimed. If there is no positive-index miss, y_i≤i immediately gives the result.

For sharpness set y_i=1 at even positive sites and zero elsewhere. This word has no hits and mass ⌊n/2⌋. Next set y_i=i−1 at positive sites, so precisely the powers of two miss. With D a large power of two and n=D+⌊D/3⌋, the completed runs have lengths 2^j−1 for 1≤2^j<D. Hence

    W_n = D²/6 + (n−D)²/2 + O(D),     Σ y_i=n(n−1)/2.

Their ratio tends to four, even after subtracting any fixed linear allowance from the numerator.

An independent integer check extended the Run 108 walk recursion. For each (height, trailing hits) it kept the separate maxima of Σ y_i−n−cW_n for c=2,3,4,5. The next increment is the new height minus one minus c times the new trailing length, so merging states is exact. The first failures for 2 and 3 occur at n=5 and 9 respectively, witnessed by the ramp with (mass,W)=(10,2) and (36,8). The sharp bound held at every length through 256. See `hidden_check.py` and `hidden_check.log` in Run 109 THREE.

### Recovering the full interval of possible masses

**Theorem 1d.** Given any compatible word z of length n, define

    l_i=max({0} ∪ {h(j)−|i−j| : z_j=1}),
    u_i=min({i} ∪ {h(j)−1+|i−j| : z_j=0}).

Among nonnegative integer walks starting at zero and emitting this word, the set of sums of heights consists of every integer from Σ l_i to Σ u_i inclusive. This statement is about the walk class. The digit source supplies one particular member.

Indeed both envelopes have increments of magnitude at most one and start at zero. Any realizing walk lies between them. The lower envelope enforces hits and the upper enforces misses, so both realize the word. Starting at the upper envelope, take a site of greatest current height among those still strictly above the lower envelope. A taller neighbor would also lie strictly above its own lower bound by the slope condition, contradicting the choice. Lowering the selected site by one therefore preserves the slope bound and its bit. Repetition reaches the lower envelope in unit changes of total mass.

For a run centered at threshold H with r sites to its right, its least walk rises from one to H and falls to H−r. The single central tent attains this because it forces all the run's hits by Lemma 1. The mass contribution is H(H+1)/2+rH−r(r+1)/2. For any length m the tent from the two ends alone gives heights at least min(j,m+1−j) at position j, hence

    W_n + Σ_runs ⌈m/2⌉ ≤ 2Σ y_i ≤ 2⌊n/2⌋ + 8W_n.

Equality on the left holds for the least walk when every run is complete. A single complete tent with H tending to infinity shows the leading lower coefficient cannot increase. In particular the running credit test 128W_n≤n implies Σ y_i≤17n/32 at every such prefix. The two envelopes can be evaluated by sweeps from the left and right, propagating a lower bound down by one and an upper bound up by one at each step.

The independent check in Theorem 1c also enumerated unmerged walks through length eleven, grouping by observed word. Every set of masses matched its full predicted interval. Among the 131 words at eleven sites, the widest difference was 46 for 00101110111. The ramp i−1 gives total 55 and the three tents give 1+4+4=9.

**Theorem 1e (maximum ambiguity).** At every length n≥1 the word z⁰ of the ramp y_i=i−1 at positive sites maximizes the width Σ(u_i−l_i). It misses exactly the powers of two. The other maximizers change just bit 1, or, when n≥3, both bits 1 and 2 to hits. In particular the maximum is

    n(n−1)/2 − Σ l_i(z⁰).

For n=2^m−1 the subtracted sum is (4^(m−1)−1)/3 by adding complete tents. Thus a record of bits can leave a range of masses of width asymptotic to 5n²/12 along those lengths.

Partition the prefix into blocks [D,2D−1] starting at powers of two, clipping the last block at n. The ramp itself is the upper envelope for z⁰ since a miss at 1 imposes y_i≤i−1. Its lower envelope vanishes at D. At D<i<2D it is bounded by both i−D and 2D−i, since no nonpower tent reaches a power of two, including one beyond the prefix.

If a competing word misses at D then u_i≤i−1 throughout the block. At i>D take a nonpower j whose tent attains l_i(z⁰)>0. If j still hits, the lower envelope at i cannot have decreased. Otherwise

    u_i ≤ h(j)−1+|j−i| ≤ i−1−l_i(z⁰),

since j≥3h(j) and |i−j|<h(j) imply i>2h(j). The second inequality is strict. In particular any missing nonpower i gives a strict loss at that site, since l_i(z⁰)>0 and l_i=0. Thus this block cannot improve on the ramp.

If D hits, the lower envelope is at least 2D−i throughout the block, while the upper envelope is at most i. At D the width falls from D−1 to zero. Each later site gains at most one, so even the full block cannot improve. For D≥4 the site D+1, if present, has ramp lower height at most one and forced height at least D−1, ruling out equality. For D=2 equality requires the complete block including site 3. A hit at 2 also forces site 1. These restrictions give precisely the listed possibilities. To see attainment, raise the ramp to y_i=i through the initial one or three sites respectively and leave the rest unchanged. The new upper envelopes are attained, and the extra lower height imposed by site 2 at site 3 is already required by the nonpower hit there.

The same check script separately generated all compatible words through length 24 by the forced-interval rule and computed both envelopes by sweeps. The maximizing sets agreed at each length. At 24 sites exactly three of 18280 words attained width 219.

**Corollary 1f (dependence on the cutoff).** Denote the largest interval width by A(n). The set of subsequential limits of A(n)/n² is exactly

    [2/5, 104/243].

For n≥2 let D be the largest power of two at most n, r=n−D. If r>0 let H be the largest power of two at most r. The exact width is

    A(n)=n(n−1)/2 − (D²−4)/12 − H² + (2H−r−1)(2H−r)/2,

omitting the last two terms when r=0. The completed tents before D contribute (D²−4)/12. After D the largest threshold present is H at D+H. Its tent of total mass H² loses precisely the descending tail beyond r, giving the formula.

Write x=r/D and h=H/D. Then A(n)/n²=1/2−F(x)+O(1/n) uniformly, where

    F(x)=[1/12+h²−(2h−x)²/2]/(1+x)²,    h≤x≤2h,    h=1/2,1/4,…
    F(0)=1/12.

The two expressions at shared endpoints agree and F is continuous at zero, with F(1)=F(0). On each interval the derivative has the sign of

    (2h−x)(1+2h)−1/6−2h².

Hence each minimum occurs at an endpoint. The endpoint expression (1/12+h²/2)/(1+h)² decreases until h=1/6 and then increases. Comparing h=1/8 and 1/4 gives the global minimum 35/486 at 1/8. For h≤1/4 the upper bound (1/12+h²)/(1+h)² has maximum 7/75 on [0,1/4] by differentiation. For h=1/2 the derivative changes sign at x=2/3 with F=1/10. This gives both claimed limits. Every intermediate value occurs by continuity, since the grids r/D become dense. The oscillation here depends on the leading binary digits of n. The pressure correction in C3 instead depends on the trailing digits.

The exact formula matched direct envelope sweeps through length 512. For D=2²⁴ the normalized widths at ⌊5D/3⌋ and 9D/8 truncated to nine decimal places are respectively 0.399999978 and 0.427983509. The check uses integer division throughout.

**Theorem 1g (typical and credit-constrained ambiguity).** Let A(z) be the width for one word, O the number of hits at odd sites and b the length of the initial run, possibly zero. Then

    ⌊n/2⌋ + O − b ≤ A(z) ≤ ⌊n/2⌋ + (7/2)W_n.

In particular every running-credit word satisfies

    ⌊n/2⌋ ≤ A(z) ≤ 135n/256.

The lower endpoint is attained on the all-zero word. With terminal credit alone the lower bound decreases by at most √n/8. Under uniform sampling of distinct unrestricted compatible words, A(z) is of linear order with probability tending to one, and for every fixed η>0 it exceeds (3/4−η)n with probability tending to one. This sampling law counts words as in C3. It makes no probabilistic assumption on the arithmetic input.

The upper bound subtracts the lower mass estimate of Theorem 1d from the upper estimate of Theorem 1c. To see the lower bound, start at the least walk. Beyond the initial run raise each hit and each even miss by one. An even miss starts at zero and has threshold at least two. An odd miss stays at zero. Across a boundary of the raised set the unchanged odd miss has an even neighbor, which must be a miss since an even hit would force the odd site. The exit from an initial nonempty run, when present, is an even miss with preceding height one. Hence no slope exceeds one, including the first step from the origin. This adds one per even site or odd hit except the initial b sites. Running credit forces b=0, and terminal credit gives b(b+1)/2≤n/128.

For uniform sampling, condition on all even bits. Every odd site is either forced to hit or is a free fair bit, independently over the free sites, since odd hits impose no further requirements. Thus O dominates a binomial variable with ⌈n/2⌉ trials of probability one half.

Choose the largest dyadic D≤n. The all-one alternative has probability 1/C(n), exponentially small by the free odd sites. Otherwise the D−1 prefix is uniform and independent of the suffix by the split in C3. For a dyadic j≤D repeat on that prefix until reaching the split at j. Since hitting j requires the all-one alternative at some split of size at least j, its probability is at most Σ_{d≥j dyadic} 2^(−d/2). This gives b=o(n) in probability and proves the lower estimate.

Finally W_n has mean O(n) and variance O(n) under this law. On lengths D−1 the split mixes the sum of two independent child costs with an exceptional constant of order D² at probability 1/C(D−1). After dividing by D the mean and variance are bounded above by the preceding normalized bounds plus O(D³/C(D−1)), summable by the free odd choices. At general length n split at the largest D≤n. The mean and variance are at most the sums of the corresponding child quantities plus O(n⁴/C(n)), by conditioning. Recursing only down the remaining suffix sums the complete-block lengths to at most n and the exceptional terms to a bounded constant. Chebyshev's inequality now puts W_n below a fixed multiple of n with probability tending to one, giving the linear upper estimate.

**Theorem 2.** For either choice of sign,

    lim log(1+L_n)/log n = α.                                      (1)

The linear terms in D_{2i} cancel. The floors cost at most two, giving

    |D_{2i}| ≤ 2+(|E(8i²)|+2|E(4i²)|)/log 54.

After division and rounding, max_{i≤n}|t_i|≪_η n^(α+2η). At a run center h(i)≤|t_i|. Lemma 1 gives the upper exponent by letting η decrease to zero. Conversely 2W_n≤n(L_n+1). Input 2 gives the lower exponent, including the endpoint α=0.

A receiver starts both counters at zero. On a zero reset the trailing length. On a one increment it and raise the record to that length if necessary. For any β≥0, a bound L_n≤n^β on an unbounded sequence implies Θ≤(1+β)/2. In particular RH is equivalent to log(1+L_n)=o(log n) along some unbounded sequence. A direct estimate of this size from the digit comparisons would supply the missing arithmetic step.

**Theorem 3.** Put M_p(n)=Σ_m m^p for real p≥1. Uniformly on every fixed compact interval of such p,

    log(M_p(n)/n)/log n → (p−1)α.                                (2)

Since W_n≤M₂≤2W_n, the assertion at p=2 is the substring exponent. The upper estimate M_p≤nL_n^(p−1) works throughout. For 1≤p≤2 use M₂≤M_p L_n^(2−p). For p≥2 apply Jensen's inequality to the weights m/M₁ and the convex power p−1, obtaining M_p≥M₂^(p−1)/M₁^(p−2). Now M₁≤n. On taking logs the errors are bounded by the errors in the exponents of M₂ and L_n times bounded coefficients. This proves uniformity.

For every fixed η>0 the fraction of M₂ carried by lengths outside [n^(α−η),n^(α+η)] tends to zero. Longer runs eventually disappear by (1). Shorter ones contribute at most n^(1+α−η). This is the distribution obtained by sampling ordered pairs of sites with replacement from a common run, giving equal weight to every eligible pair. It need not describe a uniformly chosen run.

## 3. Reading a record length at a regular stride

**Proposition 4.** For every power of two H,

    OR_{1≤j≤⌊n/H⌋} z_{jH} = 1{L_n≥H}.                            (3)

Indeed h(jH)≥H, so a sampled hit forces the preceding H sites including itself. Every interval of length H contains a multiple of H. These are exactly the strides giving (3) on all threshold walks. If H is not a power of two, let d=h(H)<H and take y_j=max(0,d−H+j) through j=H. The last site hits and at most d sites are positive. The first failure occurs at H=3, with heights 0,0,1 and output 001.

Let B_H count the hits sampled in (3). For L_n>0,

    (M₂−2Hn)/(2HL_n) ≤ B_H ≤ n/H.                                (4)

Runs shorter than 2H contribute at most 2Hn to M₂. Each longer run of length m contains at least ⌊m/H⌋≥m/(2H) multiples. Applying m≤L_n gives (4). If H=n^(δ+o(1)) is dyadic with 0≤δ<α, then B_H=n^(1−δ+o(1)). For δ>α it is eventually zero. For 0<η<1−δ the test B_H>n^(1−δ−η/2) still separates the strict cases after at most n^(1−δ−η) flips. Equality δ=α requires finer information.

**A single Boolean scan.** On RH the retained arithmetic tail estimate gives Σ_{i≤n}2^(36⌊√|t_i|⌋)≪n. Put b=⌊log₂ n⌋+1 and take H to be the least power of two at least (b/35)². A sampled hit would require 36⌊√H⌋≤log₂ n+O(1), impossible eventually. Off RH (1) implies L_n≥H eventually. Thus a zero response for arbitrarily large n is equivalent to RH. The scan takes O(n/log² n) queries to the existing word.

More precisely put μ₀ equal to the circular average of |1−√2 exp(iu)| and λ₀=√(256π log 54/(√8 μ₀)). The tail estimate holds with exp(λ√|t_i|) for every λ<λ₀ positive. Applying it at the center of a longest run gives limsup L_n/(log n)²≤2/λ₀² on RH.

## 4. Sparse access to the original bits

The following costs count requests to an existing word. Generating the underlying digits is a separate computation. A strategy may select sites but must use the original h(i) at each selected site.

### Random placement

Fix 0<ρ<1. At horizon n sample R=⌈n^ρ⌉ independent uniform multiples of 2^j with replacement for each j from zero to ⌊log₂ n⌋. Admit a level on at least √R positive replies. Return the largest admitted j divided by log₂ n, using zero when none pass.

**Proposition 5.** The estimate converges almost surely to α even if an adversary changes up to √R/3 replies after seeing the requests.

No level above L_n in stride can pass by (3). For any rational 0<δ<α choose j=⌊δ log₂ n⌋. By (4) the true count X has mean μ=R n^o(1), eventually at least R^(3/4). Independence gives

    Pr(X≤2√R) ≤ exp(2√R−(1−1/e)μ).

Indeed apply Markov's inequality to exp(−X) and multiply the Bernoulli expectations. The bound is summable in n. The level therefore passes eventually almost surely, simultaneously for the countable set of rational δ by intersection. When α=0 the upper bound alone suffices.

### Deterministic placement

Two further arithmetic estimates enter here. On RH one has |t_i|≤(r+1)² on [2^r,2^(r+1)). Off RH, for either sign, the positive heights y_i have sum n^(1+α−o(1)) over a fixed number of consecutive completed binary blocks immediately before the block containing n. On each such block of scale N the strong quadratic variation of u_{2i} is O(N^α), where

    V₂(u) = sup (Σ_j |u(t_{j+1})−u(t_j)|²)^(1/2)

over ordered samples. These inputs are Run 108 T72 and T84a–b. The localization of positive mass, which uses both signs of a partial sum on separated logarithmic intervals, is stronger than a prefix exponent alone.

**Theorem 6.** For each fixed 0<ρ<1 a deterministic schedule uses O_ρ(n^ρ) distinct sites through n to recover α under as many as 2^⌊√r⌋ adversarial bit errors in each block [N,2N), N=2^r. On RH no level ever passes.

Start with r=1. Write a for the bit length of (r+1)². For every a≤k<r set

    q=max(2^⌈(1−ρ/2)r⌉,2^(k+1)),      M=N/q.

Skip levels with M<16·2^(2⌊√r⌋). Divide the block into M cells of length q. In the cell starting at s read only s+2^k. Admit k on at least √M positive replies. Retain the largest admitted k across all completed blocks, default zero, and divide by log₂ n.

The sampled site has h=2^k because s is divisible by 2^(k+1). Different levels are disjoint. Summing the counts gives O_ρ(n^(ρ/2)log n) queries. Errors account for at most √M/4 positive replies. Every admission thus includes a true hit and is bounded above in exponent by (1). On RH even the lowest threshold exceeds the block bound.

Off RH fix 0<δ<α and take k=⌊δ log₂ n⌋. Some recent complete block with N comparable to n carries the stated positive mass. There M=n^(min(ρ/2,1−δ)+o(1)), so this level is retained. Let B be the true number of hits among these M cells and Y the maximum height on the block. In a missed cell all heights are bounded by 2^k+1 plus the oscillation of u_{2i} on that cell. The squared oscillations sum to at most V₂² by using the two extrema in each cell as ordered increments. On hit cells use Y. Cauchy–Schwarz gives

    n^(1+α−o(1)) ≤ N(2^k+1) + O(N^(1+α)/√M) + (B/M)NY.

The first two terms save fixed powers, and Y≤n^(α+o(1)) by the digit estimate. Consequently B≥M n^(−o(1)), enough to pass after the allowed errors. Sending δ up to α finishes the argument.

### A power budget and its obstruction

For 0≤κ<ρ<1 allow ⌊N^κ⌋ changes per block. Replace the cell length by

    q=max(2^⌈(1−ρ)r+log₂(r+1)⌉,2^(k+1)).

Skip q>N or M<4N^κ and admit only above 2N^κ replies. The sum of retained query counts is at most N^ρ per block. The output tends to min(α,1−κ). Indeed every retained threshold satisfies 2^(k+1)≤N^(1−κ)/4. For δ strictly below both bounds, M=n^(min(ρ,1−δ)+o(1)) has exponent greater than κ. The preceding oscillation argument then gives more than 3N^κ true hits eventually. Absence of any admission at all horizons remains equivalent to RH.

This ceiling is sharp using the walk structure alone. For 0<κ<1 compare the ramp y_i=i with the walk y_i=⌊i^(1−κ)⌋. The ramp hits everywhere. In [N,2N) any miss of the second walk lies at a multiple of the least power of two H above ⌊N^(1−κ)⌋. There are N/H such multiples if H≤N and none otherwise. Thus the two words differ at at most ⌊N^κ⌋ sites. Their longest-run exponents are 1 and 1−κ. For the latter, the height bound and Lemma 1 give the upper estimate. The first H−1 sites strictly after N hit whenever H≤N, giving the lower estimate in a preceding complete block. Even a full reader can receive identical corrupted words. An improvement for the digit source would have to use additional arithmetic structure.

## 5. Other measurements of the same parameter

### Adjacent integer readings

For a_n equal to the Möbius function or the Liouville function, fix an integer N. For each N/2<j<N initialize H=1 and U=0. For n=1,…,2^N update H first and then U by

    H ← (Nn−j)H,      U ← NnU+a_n H.

Write U_j for the final value. Count H_N indices with j+1<N and 2|U_j|>3|U_{j+1}|. The adjacent-reading theorem of Run 108 F172 gives H_N/N→Θ−1/2. Thus for independently diverging n,N,

    log(1+L_n)/log n − 2H_N/N → 0,
    log(M_p(n)/n)/log n − 2(p−1)H_N/N → 0.

The second limit is uniform on fixed compact p intervals in [1,∞). The calibration follows from (1)–(2) without synchronization between the two experiments. A finite conversion with a prescribed error remains open.

### Two-step comparisons and terminal depths

There is a different observation of the same digit differences. Set e₀=s₀=0 and for j≥1 put

    e_j = ⌊(j+1)/2 + D_j/(64j)⌋ mod 2,     D_j=b(2j²)−2b(j²),
    s_j = s_{j−1} + 2·1{e_j≠e_{j−1}}−1.

The rounding estimate of Run 108 T10 gives |s_j−D_j/(32j)|≤1. Consecutive steps are equal exactly when e_j=e_{j−2}. Thus the latter comparisons and the initial step determine the path. Corrupting a single equality can reverse every later step. Yet after q errors the path splits into at most q+1 stretches, each a translation or reflection of its true counterpart. For true and observed spans S,S′ on the interval,

    S/(q+1) ≤ S′ ≤ (q+1)S.

Split the segment between extrema at the errors and sum the absolute displacements, assigning each increment to one stretch. Interchanging the paths gives the reverse estimate. Subpower error counts preserve the exponent of one plus the span. This deals with damaged orientation information, whereas Section 4 deals with changes to individual emitted bits.

The terminal registers of Run 108 T62 and T68–T71 offer a complementary measurement. Let d_ρ=log(2|ρ|) for an upper zeta zero ρ=β+iγ with β≥1/2 and put a*=max (β−1/2)/d_ρ. Off RH the maximizers have bounded height even if the supremum Θ is unattained. For the T69 construction from the finer comparisons, the last negative depth through half the bit length of X is 2a* log X+O(1). For the T68 construction from the coarser comparisons the correction is −(3/d_max)log log X+O(1), with d_max the largest d_ρ among maximizers. On RH the former depth is zero at every site and the latter eventually zero. The completed consecutive-pair construction of T62 instead has last negative depth a* log X+c* log log X+O(1) through a quarter of the bit length, with c*=max (m_ρ+1/2)/d_ρ over maximizers and m_ρ the zero multiplicity. These are three source-specific depth rules. Formula (1) reads Θ directly from a different statistic.

## 6. Worked observations and reproducibility

The digit calculation resolves floors by accumulating interval bounds on the prime-power contributions. At scale B=2^72, with S the accumulated integer approximation after m terms, the test is equality of the two floors

    ⌊(S−10m)/(⌊B log 54⌋+1)⌋,      ⌊(S+10m)/⌊B log 54⌋⌋.

The retained calculation uses native interval evaluations for log 2 and log 54, a mantissa table, and four alternating correction terms after truncation of the mantissa. A segmented sieve handles the odd integers. On ties the prime-power event precedes the reading.

The pilot assigned zero whenever x<54, confusing x with lcm(1,…,x). Correcting the first seven rows restored agreement on all 1024 overlapping square-site pairs. The corrected larger computation reached argument 549755813888 with 21151968921 prime-power terms and no ambiguous floor decisions. The first 262144 even-site comparisons gave no hits for either sign. The finite record is therefore silent about the late-time size of positive runs. The arithmetic input W_n=n^(2Θ+o(1)) entails eventual hits for both signs.

For a separate structural check, enumerating steps −1,0,1 through depth 11 yielded 359 distinct nonempty compatible prefixes. All 1795 checks of (3) and (4) at H=1,2,4,8,16 passed. The control 001 fails (3) at stride three. With κ=1/4 and ρ=3/4, checking the deterministic schedule through block r=20 found the first retained queries at r=16. At r=20 there were 1920 scheduled sites. The capped walk disagreed with the ramp at 16 sites against an allowance of 32.

### Source locations

Paths start in the Run 109 directory `peers/THREE`. The index gives the individual script, data and native return paths.

- Run 107 `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md` T15b,T22–36, particularly T27–28 for the walk and T28a for the centered estimate.
- Run 108 `../../reading/05_REPORT.md` T1–13 for sparse digit measurements and walk reconstruction, T59–72 for terminal depths and variation, T75–81 for acquisition and error controls, T82–87 for thresholds, tails and substring counts. The independent subpower estimate is T87b-open. The adjacent integer input is `../../reading/06_REPORT.md` F172–176.
- In `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/` see `digitband_bug.cpp`, `pilotdigit.tsv`, `digitband.cpp`, `digitlut.py`, `digitcheck.py`, `testdigit.tsv`, `digit19.tsv`, `digit19.log` and `digits19.log`. Native evaluations THREE108_LOG2 and THREE108_LOG54 completed without control_outcome. Inputs and returns are recorded in T76.
- Run 109 evidence register 1–7,9–10,13–14 and `stride_check.py`, `stride_check.log` supply the proofs and finite schedule checks. The related calibration is in `../ONE/REPORT.md` M10. The distance to a compatible word and the information content of the full alphabet are treated separately in C2 and C3.


<a id="three-c2"></a>

# How far apart are two sign records of the same zero edge?

Sean Brady  
26 December 2026

## Abstract

Two arithmetic observations can detect the same boundary of the zeta zeros while producing quite different binary records. One observation takes the sign of a finite Möbius polynomial. The other compares a walk with a threshold determined by divisibility by two. We compute the minimum fraction of sign changes needed to make the first observation compatible with any walk of the second kind. Conditional on the Riemann hypothesis (RH) this fraction eventually vanishes. Off RH it tends to 1/4. Requiring the walk to maintain the original credit limit raises the distance to 63/128. The minimizing word need not be unique. At the credit-constrained optimal rate the normalized range of hidden masses can approach any value in [65/128,66/128]. Off RH, without a credit constraint, the number of exact Hamming minimizers grows at 0.109259404138… bits per site. We give a finite calculation of the distance and multiplicity when inserting an even-site one has a separate price.

## 1. Two binary observations

Let Θ be the supremum of the real parts of nontrivial zeros of ζ. The distinction between Θ=1/2 and Θ>1/2 can be read from several arithmetic histories. The question here is whether matching that distinction also makes the underlying words close.

For a positive integer N put X=2ᴺ, B=⌊log₂ N⌋+1, J=⌊N/B⌋, a=⌊√B⌋ and σ=1/2+1/a. At sites 1≤j≤J read

    s_j = σ + 3ij/N,      Z_X(s) = Σ_{n≤X} μ(n) ∏_{r=1}^n (1−s/r),
    x_j = 1{Re Z_X(s_j)>0}.                                      (1)

Here i is the imaginary unit and μ is the Möbius function. The strict comparison assigns zero to a tie. All finite decisions in (1) can use rational arithmetic.

For the second observation define h(j) as the largest power of two dividing j. A nonnegative integer walk y starts at y₀=0 and has |y_j−y_{j−1}|≤1. It emits

    w_j = 1{y_j≥h(j)}.                                             (2)

Write C_J for the set of emitted words. We compare (1) with the entire set C_J. An arithmetic walk is a particular member of this family. Minimizing over the family gives a lower bound for the distance to any particular member. The distinction matters when the comparison word is constrained by further arithmetic information.

**Proposition 1.** A word belongs to C_J exactly when every one at j forces ones at all sites k of the word satisfying |k−j|<h(j). Its least realizing walk is

    y_k = max({0} ∪ {h(j)−|k−j| : w_j=1}).                        (3)

Indeed, at a nonzero distance r<h(j), the largest power of two dividing j±r equals that dividing r. It divides h(j)−r and is at most h(j)−r. The slope bound therefore forces a one at that distance. Conversely the envelope (3) has the required slopes and starts at zero since h(j)≤j. At every zero site it vanishes by the stated condition. At a one it reaches the threshold. Each admissible walk dominates every term of the envelope.

On an aligned interval between consecutive multiples of 2^s, omit the endpoints. Its center either emits one and forces the entire interior, or emits zero and leaves two independent smaller interiors. This gives a recursive description of all admissible words between zero endpoints. The credit rule below charges for consecutive ones in the output.

## 2. From arithmetic to circle frequencies

We use the arithmetic estimates of Run 108, F132–F135, as inputs. They give eventual zero throughout (1) on RH. Off RH the sampled line eventually stays a fixed distance to the left of Θ. In that regime, for every fixed sufficiently small η>0, outside o(J) sites the signs agree with those of a cosine with phase

    φ_j − 3j log 2 + o(1),       Σ_{j<J}|φ_{j+1}−φ_j| = O(ηJ)+O(1),

using the phase variation estimate including root crossings. The next step explains why these estimates suffice for a distance to a language defined by exact integer positions.

**Proposition 2.** Off RH the frequencies of fixed finite words, even for starting sites on any fixed arithmetic progression, converge to their phase measures for a circle rotation by ρ=3 log 2/(2π) turns, coded by a half circle. The same holds on every fixed positive fraction of the row.

To see irrationality, a rational log 2/π would make −i log 2/π algebraic irrational. The value of (−1) raised to this exponent using argument π is 2, contradicting the Gelfond–Schneider theorem. On any fixed progression, the sums of each nonconstant Fourier mode of the rotation are bounded independently of the starting phase, by the geometric sum formula. Continuous upper and lower approximation of interval indicators therefore gives uniform convergence of the frequencies for finite unions of intervals. A fixed word has just such a set of starting phases.

Partition the arithmetic row into pieces of fixed length H. Discard pieces meeting an exceptional site or with variation greater than τ. The lost fraction is o(1)+O(Hη/τ). Freeze the phase in each remaining piece. A coding decision can change only within τ+o(1) radians of an endpoint. For word length m the boundary loss is O(m/H), and at most m times the single-site exceptional frequency is lost to changes in the coding. Let N grow first, then decrease η, increase H and decrease τ in that order. Restriction to a fixed positive fraction changes the error bounds only by fixed factors. This establishes the assertion. A finite mesh of prefix lengths and monotonicity give uniform o(J) errors for prefix counts.

In particular the even input hits have count J/4+o(J). Keeping the odd bits and erasing all even hits is always admissible by (3). It remains to decide whether retaining some even hits can save more than their forced neighbors cost.

## 3. A sharp Hamming bound

**Theorem 3.** The minimum Hamming distance from x to C_J divided by J tends to 1/4 off RH and is eventually zero on RH.

Only the lower bound off RH remains. In a rotation word, three successive sites cannot all be ones, either at stride one or at stride two. Indeed 1/4<ρ<1/3 and all three circular gaps for each of the two triples are strictly smaller than half a turn. By Proposition 2 the actual row has o(J) violations at each stride.

Partition at multiples of K=2^r for fixed r. Discard the separator sites, a final incomplete block and the interiors touching a violation. On each remaining interior the recursive description in Proposition 1 applies. Consider filling an aligned subinterval of length m=2^s−1, s≥2, containing e even and o odd input hits. Filling costs m−e−o. Erasing even hits costs e. For a strict improvement one needs

    2e+o ≥ m+1 = 2E+2,      E=(m−1)/2.                           (4)

The E−1 triples beginning at an even site and ending at the next even site contain at most 2(E−1) ones in total, counting multiplicity. Adding the first two and last two sites counts 2e+o. Equality in (4) thus requires both endpoint pairs to be 11 and each such triple to contain two ones. For m=3 this is already impossible.

For m≥7 each intervening triple centered at an interior even site also contains two ones. A zero center forces both odd neighbors to be one by the previous equalities. A one center cannot have two zero neighbors, since the preceding and following even sites would then both be one, a stride-two violation. The end triples are tight by the endpoint condition. Equal sums on consecutive triples imply period three. The block starts in 110 and ends in 11, requiring m≡2 modulo 3. This is impossible for 2^s−1.

Consequently filling never beats the odd-only choice. Splitting cannot beat it either by induction on s, starting with the one-site interval. Restoring the discarded sites costs at most a fraction 1/K+o(1) in the lower estimate. Let K grow to conclude.

A change to one input bit alters its distance to C_J by at most one. Hence a threshold J/8 distinguishes the two eventual cases under any fixed fraction of adversarial changes below 1/8. If the sole aim is to distinguish the two branches in (1), counting ones instead tolerates any fraction below 1/4 with threshold J/4. The language distance answers the additional question of agreement with a walk.

### The seven-site scoring control

The word 1101101 has two even hits and three odd hits. Deleting the two even hits and filling both missing sites each cost two. If a missing even one can be inserted for free, the filling cost drops to one. The gain under unit cost is 2e+o−m. The expression e+o−(m+1)/2 omits every missing even-site charge. This explains why the lower distance in the next section belongs to a different loss function.

## 4. An exact edit-price curve

Let an insertion of one at an even zero cost λ≥0. Charge one for every other change. Write D(λ) for the limiting minimum cost per site off RH. On RH the limit is zero for every λ.

**Theorem 4.** With u=min(λ,1) and (v)₊=max(v,0),

    D(λ) = 117/64 − 159ρ/32 + (−57/64 + 93ρ/32)u
           + (3ρ−1) Σ_t c_t (u−t)₊.                               (5)

| t | 1/6 | 1/4 | 1/3 | 2/5 | 1/2 | 3/5 |
|---|---:|---:|---:|---:|---:|---:|
| c_t | 3/16 | 1/8 | 3/16 | 5/32 | 5/16 | 5/32 |

Thus D(0)=0.183700292612… and D(1)=1/4. The derivative on each open piece is the limiting insertion density of every sequence of optimal words. Indeed the cost of an optimizer at a fixed price gives an affine upper bound on the minimum at any other price, with slope equal to the insertion count. The normalized slopes are squeezed by the two secants on the same affine piece.

**Finite reduction.** On an aligned interior let G be the cost of filling minus the optimal cost. For an odd leaf of input x the gap is 1−x. At a center of input x with two children,

    G = max(0, G_left+G_right+λ(1−x)−x).                           (6)

The split sets the central bit to zero. The gap is nondecreasing in λ. At length 127 the minimum over all ideal phases is 6 for λ=0 and 27 for λ=1. These two finite bounds are obtained by the enumeration below.

Separate at multiples of 128. A one on a separator forces the preceding 127 sites to ones, losing at least six on an ideal interior to save at most one on the separator. Optimizing each ideal interior and setting the separator to zero therefore gives a lower bound for that complete block and a feasible concatenation. Only o(J) interiors have words outside the rotation support. Ignoring them in the lower bound and erasing them in the upper bound makes a vanishing normalized difference. Erasing the last incomplete block costs at most 127. Proposition 2 applies to starts at stride 128. Hence the answer equals the phase mean on a single complete block divided by 128.

**Finite certificate.** Orient the circle so that the input at site i is one when the fractional part of θ+iρ is below 1/2. For 1≤i≤127 let k_i=⌊2iρ⌋. Sort the endpoints

    (k_i+1)/2−iρ,   (k_i+2)/2−iρ

together with 0 and 1. The 255 intervals carry constant interiors. Each width is rational affine in ρ. The mean cost of the filled interior and erased separator is 65/2+(63/2)λ. Subtract the phase average of (6) and divide by 128. To calculate this average, store each child gap as its intercept plus a sum of slope changes times (λ−t)₊, including t=0. Add the child lists and the central affine term. Where the result starts negative, discard the part before its first zero and insert the slope there. All surviving knots are rational. The resulting coefficients give (5) on [0,1]. Above one monotonicity and the odd-only construction coincide.

The endpoint order uses the interval for log 2 in the retained 192-bit evaluation THREE109_TREE_BASE and π=16 arctan(1/5)−4 arctan(1/239), bounding each arctangent by 40 alternating terms and the next term. The accompanying calculation checks each floor and adjacent endpoint difference before accumulating weights. The earlier width-two and half-site normalization errors are retained with the scoring control in the evidence register.

## 5. Running credit and an insertion budget

Let W_j be the sum of m(m+1)/2 over the maximal one-runs of the output through site j, including a run clipped at j. The motivating example is the digit test of Run 108, T86–T87. Let b(n) be the number of base-54 digits of lcm(1,…,n) minus one. The test reads

    1{b(8j²)−2b(4j²) ≥ 64j(2h(j)−1)}.

The credit is j−128W_j. We ask for agreement with any compatible word satisfying a credit bound. This leaves open the independent arithmetic estimate for the digit word itself.

**Theorem 5.** Off RH, requiring W_j≤dj at every prefix or just at the end gives the same limiting unit cost,

    max(1/4, 1/2−d).                                              (7)

For 0≤d≤1/4 the expression 1/2−d applies at every price λ≥0. In particular the original credit limit d=1/128 gives 63/128.

Each retained input one consumes at least one unit of W, so the original half density gives the second lower bound. For unit price Theorem 3 supplies the first. Odd input hits occur with uniform prefix counts j/4+o(J) by Proposition 2. Keep an odd hit whenever doing so stays within budget. With A_j the number available through site j, the number skipped by the end is max_{0≤j≤J}(A_j−⌊dj⌋), since a skip occurs exactly when a new maximum is reached. The kept count is min(d,1/4)J+o(J). These isolated ones have no additional run charge.

### The same edit cost can conceal different masses

For an output w let A(w) be the difference between the largest and smallest possible sums of walk heights through J. These are integer walks realizing w, with the full interval of sums described in C1 Theorem 1d.

**Corollary 5a.** Off RH take d=1/128. Among compatible outputs satisfying either credit rule and having Hamming cost (63/128+o(1))J, the set of possible limits of A(w)/J is exactly

    [1/2+d, 1/2+2d] = [65/128, 66/128].

This concerns asymptotically optimal outputs. The number of exact minimizers without a credit constraint is a separate question in §6.

To prove necessity, let H be the number of output hits, R the number coinciding with input hits and I the number of insertions, of either parity. The Hamming cost is J/2−R+I+o(J) and R≤H≤W_J≤dJ. Hence H=dJ+o(J), I=o(J) and W_J−H=o(J). All runs of length at least two have total substring charge o(J), since m(m+1)/2≤3m(m−1)/2 for m≥2. In particular even hits are exceptional. Discard the sites within distance four of these longer runs and both ends. These o(J) sites contribute o(J) to any realizing mass. Indeed in C1 Lemma 1a the layers H′≥2 are charged only to even hits and contribute at most six times the sum of squared thresholds at those hits. The dyadic partition bounds this sum by three times the substring charge of the longer runs. The remaining layers bound the height by four per discarded site after removing the higher contributions.

At the other sites every even bit is zero. For the least walk the height is one at an isolated hit and zero otherwise. For the greatest walk every odd hit reaches two, since one adjacent even site has threshold two. Every miss at threshold two reaches one. At a multiple of four the height reaches three if both odd neighbors hit and one otherwise. These values follow from the upper envelope in C1 Theorem 1d. In particular for height three the nearest possible caps are at distance two with height one or distance three with height zero. Thus with P the number of multiples of four flanked by hits,

    A(w)=⌊J/2⌋+dJ+2P+o(J).

The neighboring pairs are disjoint, so 0≤2P≤H. This proves the bounds.

**Finite endpoint check.** For J a positive multiple of four and no even hits, the exact identity is

    A(w)=J/2 + H + 2P − w₁ + 2w_{J−1}.

Here P counts interior multiples only. The first hit, if present at site 1, has upper height one because the walk starts from zero. This removes its usual unit of ambiguity. The last site J can rise to three when the preceding odd site hits, since there is no following site to cap it. Every other even site has the interior cap just described. The upper walk is attained by putting height two on each odd hit except the first site, zero on odd misses, one on the even sites and then raising the qualifying multiples of four to three. The least walk is the word itself. The independent sweep in `hidden_check.py` and `hidden_check.log` matched this identity on all 21844 odd-only words for J=4,8,…,28 combined.

For attainment use only multiples of four whose two neighboring input bits are one. These opportunities have density (2ρ−1/2)/4 by Proposition 2, since the two samples are separated by 2ρ turns. This exceeds d. In an initial fixed positive fraction of the row accept both neighbors of an opportunity whenever the running budget at the first neighbor allows two. In the rest accept only the left neighbor when affordable. No other hits are kept. The opportunity counts in every prefix differ from their linear means by o(J). On each of the two segments the unused credit at its end is o(J). Indeed after the last rejection the unused amount grows by d times elapsed length minus the accepted count, whose linear rate exceeds d up to o(J) error. At a rejection less than two units are available. If there is no rejection, apply the same comparison from the segment start. Consequently a fraction f of the row assigned to double choices gives 2P=fdJ+o(J), including f=0,1 by using only one segment. This construction satisfies running credit and hence terminal credit. It attains every stated limit.

### Two resources at once

Let I_j count even zero-to-one changes through j. Charge one for each other edit. Impose bounds I_j≤zj and W_j≤dj, each either for all prefixes or at the end alone. Define P_λ(γ) by minimizing this loss plus λI+γW on each ideal block of width 128 ending with a forced zero, then averaging over the phase and dividing by 128.

**Theorem 6.** Off RH the limiting minimum loss per site is

    max_{0≤λ,γ≤1} (P_λ(γ)−λz−γd).                               (8)

Without a W bound set γ=0, giving P_λ(0)=D(λ). Without an insertion bound but with price λ fixed, maximize only over γ.

At an odd leaf the new gap is (1−x)(1+γ), since retaining an original one is optimal for γ≤1. At an internal center of lowbit h the gap becomes

    max(0,G_left+G_right+λ(1−x)−x+γh²).                          (9)

The credit increment for filling is h² because the triangular cost of 2h−1 exceeds twice that of h−1 by h². Thus the separator estimate persists. Runs crossing between blocks can only increase W beyond the sum of internal charges. This gives a lower bound for the true optimum from every pair of nonnegative penalties.

The possible mean triples of credit use, insertions and loss from independently randomized choices on the finitely many block types form a compact polytope. Finite linear programming duality gives (8) initially with unbounded nonnegative multipliers. Erasing everything is optimal at γ≥1. When λ≥1 and γ≤1, interpolate between the minimum Hamming cost and the number of input ones with weights 1−γ and γ. This is a lower bound since Hamming cost plus W covers every input hit. Retaining only the odd hits attains it on every ideal block by Theorem 3 and uses no insertions. Hence neither multiplier needs to exceed one.

For attainability discard options using any resource with zero budget. Mix a small proportion of zero outputs into the minimizing distributions to make the positive bounds strict. Approximate each distribution by a rational one and use a periodic list in order of occurrences of that type. Prefix totals have uniform o(J) discrepancies from their prescribed linear averages by Proposition 2. Erase an arbitrarily small fixed initial fraction of whole blocks to absorb the discrepancies and the bounded within-block costs. Erase exceptional blocks as well. Each retained block ends with a zero, so its run charge adds exactly. Sending the initial fraction, mixing and rounding errors to zero yields all four versions of (8).

At unrestricted credit the cost is 1/4−z up to z=0.06317604518826… and D(0) from z=0.07120831941546… onward. The six intervening slopes are the negatives of the six interior prices in descending order. With free insertions the credit penalty itself has nine interior transitions. In the expansion

    P₀(γ) = D(0) + Σ_t (a_t+b_tρ)(γ−t)₊,    0≤γ≤1,

the coefficients from (9) are as follows.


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

The mean filled cost including separator erasure before subtracting the gap is 65/2+8128γ. The right derivative at zero is 7.655113461525858… and P₀(1)=1/2. Using an extra leaf charge γ even for a retained input one would give 1/4 at the endpoint, contradicting the erasure bound.

## 6. Counting the closest records

**Theorem 7.** Let N_J(λ) count distinct optimal words without credit or insertion caps. On RH it is eventually one. Off RH, log₂ N_J(λ)/J tends to 0.1092594041381052737936… at unit price and 0.084523299885511304… above unit price.

Carry a count with (6), starting at one for a leaf. If the child counts are A,B, the split has AB optimal combinations and filling has one. The alternatives have different central bits. Use AB for positive raw split advantage, one for negative advantage and AB+1 for a tie. For an ideal interior w denote the resulting count by m(w) and its phase weight by π(w). The rate is

    (1/128) Σ_w π(w) log₂ m(w).                                   (10)

For the global argument compare any optimizer with the feasible construction using all zero separators, local minima and an erased tail. Each nonzero separator after an ideal interior costs at least six in forced filling and saves at most one. Exceptional preceding interiors and the tail can offset only o(J) of this cost. There are therefore o(J) nonzero separators, and only exp(o(J)) possible separator patterns by the binomial bound. The same cost comparison shows that only o(J) ideal interiors can be forced full by any separator. A separator forces entire aligned interiors where its influence reaches them. No nonseparator can force sites in a different interior. Fixing the separators and tail of an optimizer therefore leaves independent local minima on every untouched interior. Counting these choices gives the lower bound in (10). Exceptional sites and separator patterns contribute only o(J) to the logarithm for the upper bound.

At λ=1 there are 35 different local counts, from 1296 to 59829. For the numerical enclosure write m=2^k x, 1≤x<2, and t=(x−1)/(x+1). Use twice the sum of t^j/j over odd j through 51 with remainder bounded by 2t^53/[53(1−t²)] for log x. The same estimate at x=2 converts to bits. The result lies between 1092594041381052737936 and 1092594041381052737937 in units of 10^−22.

For a uniform choice among the optimal words, the insertion density at unit price converges in probability to 0.0153492281755…. Its attainable limiting range is [0,0.06317604518826…]. At a split with child insertion totals S and T across their minimizing choices, the combined total is SB+TA. At a tie include the full option's count of missing even ones. Conditional on an optimal separator pattern and tail the untouched choices are independent, so the variance of the density is O(1/J). Their mean differs uniformly from the phase mean by o(1). Passing from minimum to maximum insertion choices one interior at a time changes the count by at most 63 each time and realizes the full limiting interval.

An independent calculation kept the minimum remaining loss and multiplicity at every fixed insertion count. It compared all six interior knots, zero, one, the seven intervening midpoints and a price above one. All 16 entropy calculations fell within the rational enclosures of width 10^−18. All 48 minimum, average and maximum density comparisons agreed within 2×10^−16. The full table is in the evidence register, result 69.

## 7. Finite arithmetic and a comparison clock

The retained finite test used 66 sites and 264 real signs across Möbius, Liouville, constant one and squarefree-indicator coefficients. At N=25 the literal a=2 produced 11111 for both arithmetic signs and 00100 for both comparisons. Substituting a=6 gave 00111 and 01111 for Möbius and Liouville respectively. The smallest cleared margin was 4593673323459147857679/2^80 at (N,a,j)=(20,6,2) for Möbius. These finite examples illustrate the effect of the line position. The asymptotic distances use the prescribed sequence of positions in (1).

A second sign comparison helps explain the role of the alphabet. Let M(x)=Σ_{n≤x} μ(n), y_r=M(r²)/(3r) and s_r the nearest integer of parity r to y_r, taking the higher value at a tie. Start at zero. The square-clock estimate of Run 108 O28 gives |y_r−y_{r−1}|≤1/2. Hence d_r=s_r−s_{r−1} is ±1. Four identical steps would move four units while the input moves at most two, impossible because each rounding error lies in (−1,1]. At R≥1 the endpoint admits the exact reconstruction

    s_R=(d₁+d_R)/2 + Σ_{2≤r≤R, d_r=d_{r−1}} d_r.

Indeed each adjacent half sum vanishes at a switch and equals the shared step at a repeat. With d₁=1 the repeat positions alone fix all subsequent signs. The 1024-site record in O29 had 86 repeats of signed sum zero. Thus here repeats recover the endpoint, while in (2) the position of a one determines which neighboring sites must also be one.

The measurements separate three properties of a binary record. The rotation frequencies determine the input statistics, divisibility determines which edits are compatible, and run credit determines which compatible outputs are affordable. The exact minimizer count changes even when the minimum distance stays fixed.

## Source and computation notes

Paths in this section start in the Run 109 directory `peers/THREE`. The companion evidence register preserves original inputs, failed controls and complete returns.

- Arithmetic inputs and finite comparisons are in `../../reading/06_REPORT.md` F126–F136, `../../reading/05_REPORT.md` T83–T87 and `../../reading/03_REPORT.md` O25–O41. The rotation-frequency argument and triple bound are in `../FOUR/REPORT.md` M4.65–68,74. The scoring correction and square-clock comparison are in `../ONE/REPORT.md` M53–54,58.
- The Run 108 finite experiment is in `../../../../Run_108/duck_run_20261226T080141Z/peers/FOUR/` under `rotation.cc`, `rotation`, `rotation.log`, `rotation_check.py`, `rotation_check.log`, `FOUR_ROTATION.json`, `FOUR_ROTATION.submitted.json` and `evidence/FOUR_ROTATION.json`. The native return FOUR_ROTATION was COMPLETED with EXACT_SIGNED_LOG sign 1 and no control_outcome.
- Run 109 results 11,21,36–43,68–72 contain the walk criterion, interval input, price and credit calculations, independent checks and optimizer counts. Run `python3 weighted.py`, `python3 constrained.py`, `python3 nearest.py` and `python3 price_counts.py` from the indicated directory. The corresponding logs have the same stems. The scripts reuse `native_evidence/THREE109_TREE_BASE.json`. Run `python3 direct_check.py` and `python3 budget_check.py` for the independent comparisons. The full artifact list includes the initial precision failure in result 70.


<a id="three-c3"></a>

# How many compatible records survive a running credit test?

Sean Brady  
26 December 2026

## Abstract

A walk transmits one bit at each positive integer by comparing its height with the largest power of two dividing the index. The set of possible records has information rate 0.5876883498399… bits per site. Charging 128 units for each nonempty all-one substring while earning one unit per site reduces the rate to 0.0580575376579…. Requiring a nonnegative balance at every prefix instead of only at the end reduces the count by a further factor n^(1+o(1)). We determine the logarithmic corrections, give exact finite counts including a clipped last block, and construct nonarithmetic controls with the full range of longest-run exponents.

## 1. What is counted

Let h(i) be the largest power of two dividing i. A compatible word of length n is the sequence of indicators y_i≥h(i) of a nonnegative integer walk from zero with increments in {−1,0,1}. Count words once regardless of how many walks emit them. The signed base-54 receiver in the companion study of longest runs is an arithmetic example. Its all-one substring test motivates the following three counts.

- C(n) counts all compatible words.
- T(n) requires 128W_n≤n, where W_j is the number of nonempty intervals of ones among the first j sites.
- S(n) requires 128W_j≤j for every j≤n.

A run of length m contributes m(m+1)/2 to W. In particular a final incomplete run contributes according to its observed length. No probability law on the digit source is assumed.

A hit at i forces all sites at distance less than h(i) inside the record. Indeed the height there is at least h(i) minus the distance, which for nonzero distance is a positive multiple of that site's threshold. Conversely the maximum of zero and the tents h(i)−|i−j| over hit sites i gives a walk at j realizing any word with this property. Every tent starts at a nonpositive value at j=0 and vanishes or is negative at every prescribed zero.

**Lemma 1.** Write A_r=C(2^r−1). Then

    A₀=1,    A_r=1+A_{r−1}²,    C(2^r+s)=1+A_r C(s)    (0≤s<2^r).

At 2^r a one forces the whole word. A zero leaves independent choices on either side, since h(2^r+i)=h(i) for 0<i<2^r and no interior force crosses the separator. Applying this split at the center gives the square recurrence.

A fixed-length lossless index needs exactly ⌈log₂ C(n)⌉ bits. Give the all-one word rank zero and every other word rank 1+left·C(s)+right with zero-based subranks. Quotient and remainder decode recursively. Through lengths 1 to 11 the counts are 2,3,5,6,11,16,26,27,53,79,131. Their sum 359 agrees with exhaustive walk enumeration.

**Theorem 2.** With h₀=lim 2^(−r)log₂ A_r,

    log₂ C(n)=nh₀+O(1),     h₀=0.58768834983993827686237026143….

The difference between h₀ and the rth approximation is the tail sum of 2^(−j)log₂(1+A_{j−1}^(−2)) for j>r, bounded by 2^(−r)/(A_r² log 2). At a set bit r of n, the extra term in the recursion for log₂ C is at most 1/(A_r log 2). The sum of these errors and the scaled tail bounds over distinct set bits converges by repeated squaring. At r=7 the integer A₇=44127887745906175987802, combined with certified natural logarithms of A₇ and 2, determines the rate to 44 decimal places.

## 2. Exact counts before the first internal separator can fire

Let F_j(q) count words of length 2^j−1 weighted by q^W. By the same split,

    F₀=1,   F_j=F_{j−1}²+q^a,    a=2^(j−1)(2^j−1).               (1)

The second term is the all-one word. Define a(r,m)=[q^m]F₇(q)^r. For n=128k with 1≤k<32640 the contributions from words ending in zero are

    T₀(128k)=Σ_{m=0}^k a(k,m),
    S₀(128k)=Σ_{m=0}^{k−1} (k−m)a(k,m)/k.                        (2)

For odd k≥8257 add to T₀ and S₀ respectively

    Σ_{m=0}^{k−8256} a(k−1,m),
    Σ_{m=0}^{k−8256} (k−1−m)a(k−1,m)/(k−1).                      (3)

In every other case in range (2) suffices.

An internal one at a multiple of 128 forces at least 255 consecutive hits and costs at least 32640. A final one with even k forces at least 256 hits. With odd k it forces the last 128 hits, costing 8256. The preceding separator is zero. That last run spends more than the incoming credit at every step, so its final check suffices after the earlier blocks pass. This explains the correction (3).

An ordinary 128-block consists of a 127-site interior and a final zero. At the penultimate site its entire cost is already incurred. Thus prefix testing is equivalent to strict positivity of the block partial sums with steps 1−W_block. If the total of r such steps is s=r−m>0, exactly s indexed cyclic shifts have strictly positive partial sums. Rotate first after the last minimum. In the resulting positive list the levels 0 through s−1 each have a last visit before the end, since upward jumps are at most one. Every such visit gives a good shift. Conversely a good shift must leave from a level below s with all subsequent levels strictly higher. Counting indexed shifts also treats periodic lists. This gives (2) and (3).

At 256 sites the counts are S=65 and T=8257. At k=8257 the clipped block first adds 528321 and 528385 words respectively. Only one isolated earlier hit can fit, with 64 possible odd positions per block and the first block barred under prefix testing.

## 3. The common exponential rate

For 0<q≤1 let C_q(n) be the unrestricted weighted count. Write

    P(q)=lim_{j→∞} 2^(−j) log F_j(q),
    h=min_{0<q≤1} [P(q)−(log q)/128]/log 2.                       (4)

Here log is natural. The pressure increments lie between zero and 2^(−j)log 2 by (1), giving uniform convergence. For arbitrary n=2^r+s with 0≤s<2^r,

    C_q(n)=q^[n(n+1)/2]+F_r(q)C_q(s),       C_q(0)=1.             (5)

In particular T(n)≤q^(−⌊n/128⌋) C_q(n). Each addition in (5) costs at most a factor two, so the upper rate is at most h.

To see attainability, use independent aligned blocks of length D=2^k with a zero final site. The distribution proportional to q^W has entropy log F_k−E[W]log q in natural units. At the finite minimizer its mean is D/128. Approximate it by rational frequencies with mean strictly below this target, first mixing in a little all-zero mass. Permuting m blocks in these frequencies gives the exponential of m times the block entropy plus o(m) in the exponent, by the multinomial formula. Rotate after a minimum of cumulative credit. This loses at most a factor m and ensures every boundary passes. Prepend 128D² zeros to absorb any within-block deficit and pad the end with zeros. Passing first to large m, then to the optimal frequencies and finally to large k yields the lower rate h for S(n). The same construction applies to any fixed positive budget density below 1/4 in place of 1/128.

### The optimizing parameter

In (1) the tilted cost is a mixture of two independent preceding costs added together and a constant a with probability b_j=q^a/F_j. The mean per site increases with j at fixed q. The derivative of the normalized log polynomial with respect to log q is this mean, and its derivative is the variance per site. At q=1 the mean per site is at least its first value 1/4. Therefore the finite optimizing parameters decrease with j. They are at least 2^(−128) by comparing with q=1, and from j=4 on they are below 1/32 by the calculation below.

On this compact interval the successive changes in mean and variance per site are bounded by D b_j and 2D³ b_j respectively, D=2^j, by the conditional variance formula. These are summable since b_j≤32^(−a). The limiting variance per site v is positive because the initial positive variance retains at least the product of 1−b_j for j≥2. Thus the limiting mean is strictly increasing there. The limiting optimizer q is unique, has mean density 1/128 and minimizes (4) by convexity in log q.

### Numerical enclosure

At k=4 compute (F_k,qF′_k) by starting at (1,0) and updating (v,d) simultaneously to (v²+q^a,2vd+a q^a) for a=1,6,28,120. Integer bisection at mesh 2^−96 brackets the equation 8d=v at q_L,q_U within (0,1/32). Use rounded outward bounds F_L,F_U at those two arguments. The tail in (4) is at most 32^−496/16 in pressure. Consequently h is enclosed by

    [log F_L/16−log q_U/128, log F_U/16−log q_L/128+32^−496/16]/log 2.

The finite minimum supplies the lower bound. The upper uses its optimizer as a trial parameter. The resulting rational comparison gives

    58057537657974612421346765 < 10^27 h < 58057537657974612421346766.

## 4. Why the prefix condition costs another logarithm

**Theorem 3.** At the minimizing q of (4), with w=⌊n/128⌋,

    T(n) ∼ C_q(n) q^(−w) / [(1−q)√(2πnv)],
    log₂ T(n) = nh−(1/2)log₂ n+O(1),
    log₂ S(n) = nh−(3/2)log₂ n+O(log log n).                      (6)

Thus n^(−1+o(1)) of the terminal class passes at every prefix. The rate is common but the two fixed-length code sizes differ by log₂ n+O(log log n) bits.

### The suffix effect

Put B(n)=C_q(n)exp(−nP(q)). For n=D+s, D=2^k and 0≤s<D, equation (5) gives

    log B(n)−log B(s)
      = log F_k−DP + log(1+q^[n(n+1)/2]/(F_k C_q(s))).

The first term is bounded in magnitude by q^[D(2D−1)] from the pressure tail, the second by q^[D(D+1)/2]. Iterating over set bits bounds B above and away from zero. The sum beyond any fixed binary suffix tends uniformly to zero as the suffix length grows. Thus B extends continuously to the 2-adic integers and B(2^r+s)→B(s) at fixed s. This is a genuine dependence even after fixing n modulo 128. Indeed B(0)=1 while B(128)>1. At D=128 the first term has magnitude at most q^32640, whereas the second at s=0 is at least q^8256/2^128 since F₇≤2^127.

### A local probability estimate

Choose D=2^k least dyadic at least max(16,√(8 log₂ n)). Under probabilities proportional to q^W, split recursively at the largest power of two while the current length is at least D. At each such split a forced full word occurs with probability at most q^[D(D+1)/2]. The union bound n q^[D(D+1)/2] is o(n^−3/2). Conditional on every split placing a zero, the interiors of ⌊n/D⌋ blocks are independent with polynomial F_k, followed by a residual shorter than D with its own tilted law. This follows by multiplying the factors in (5).

Let X be one tilted block cost, σ² its variance and φ its characteristic function. Both probabilities p₀,p₁ of costs zero and one are at least 2^(−D−128), using a single odd hit for cost one. Independent copies give

    1−|φ(t)|² ≥ 2p₀p₁(1−cos t).

For m comparable to n/D the mth power of |φ| is therefore exponentially small in n^(1−o(1)) on 1/D²≤|t|≤π. On the smaller arc, |X−X′|≤D² gives the bound exp(−c mσ²t²) by the same identity and a quadratic lower bound for 1−cos. At u=σ√m t the centered Taylor remainder multiplied by m is O(D⁶|u|³/(σ³√m)), vanishing for each fixed u. Fourier inversion and Gaussian domination yield point probabilities asymptotic to 1/√(2πmσ²) at distances o(√n) from the mean. The absolute integral bounds every point probability by O(1/√n).

For all complete blocks together the variance is asymptotic to nv. Their mean differs from mD/128 by o(1) by the tail estimate on the mean increments. The residual costs O(D²), so the local probability at w−j is asymptotic to 1/√(2πnv) uniformly for 0≤j≤log² n, even after fixing the residual. Restore the counts by multiplying by C_q(n)q^(−w)q^j. The remaining geometric tail is negligible. This gives the first two conclusions in (6).

### Upper bound for S

Only terminal deficits w−W≤log² n matter at the required precision. The total credit is then between zero and 128(1+log² n). At the complete block boundaries the independent credit increments have variance comparable to D, size O(D²) and cumulative mean o(1). Divide the blocks into three consecutive groups of comparable sizes. In the first, centered partial sums must stay above −O(1). Reversing and negating the final increments gives a necessary barrier −O(log² n), allowing also for the residual. Each survival probability is O(polylog(n)/√n).

Here is the barrier estimate. For barrier −a put U=√n/log n. Stop the centered sum on leaving the interval or at group end. Its expectation remains zero by independence and bounded stopping. The chance of reaching U first is at most (a+O(D²))/U by the lower overshoot bound. Confinement is negligible. In each chunk of ⌈C U²/D⌉ increments, with sufficiently large constant C, the second moment exceeds 8U². The fourth moment is at most three times the variance squared plus O(D⁴) times the variance by expansion. Cauchy–Schwarz applied above squared displacement 4U² gives a fixed positive chance of displacement exceeding 2U in magnitude. There are order log² n independent chunks. Thus confinement has probability exp(−Ω(log² n)).

The first and last necessary events involve disjoint groups. Given these groups and the residual, the middle must land in an interval of O(log² n) integer costs. The local point bound supplies a third factor O(polylog(n)/√n). Multiplication and restoration of counts give the claimed upper bound.

### Lower bound for S

A single initial reserve of order D² zeros would lose order log n bits. Instead use smaller blocks at both ends and cancel the two tilting costs. Let b be the next multiple of D above (log n)^4. Put end segments of lengths b and b+(n mod D) around m=⌊(n−2b)/D⌋ middle blocks. In each end segment use block length d, the least dyadic at least max(128,√(8 log₂ b)). Eventually d divides D, both divide their intended active lengths after padding, and all blocks are aligned.

Reserve the first 128d² sites for zeros. Pad the last segment at its end by fewer than d zeros. On the active parts prescribe costs equal to their lengths divided by 128, decreased by D² on the left and increased by D² on the right. In the middle prescribe mD/128. Rotate each list of blocks after a minimum of boundary credit, including the initial and final boundary. In a list with negative total, the resulting boundary credit relative to the start is at least that total since only a wrapped portion adds the total.

The first reserve pays the small interior deficits. The middle starts with 128(D²+d²) credit and spends at most 64D² inside any one block beyond the boundary allowance. In the last segment the boundary loss is at most 128D², leaving 128d² for small interior deficits. The entire word passes.

The two end probabilities are bounded below by a constant times 1/√b by the local estimate at scale b since D²=o(√b). The weights q^(D²) and q^(−D²) cancel. The middle costs a probability of order 1/√n. Rotation loses at most b²n in multiplicity. Pressure tails contribute o(1) to the log count and the buffer and padding cost O(log log n) bits. The lower bound is therefore 2^(nh)n^(−3/2) divided by a power of log n, completing (6).

## 5. Controls on the same alphabet

### Uniform words and branching

On length 2^r−1 a word corresponds to an ordered full binary tree of height at most r. A one at the center ends the branch and a zero splits it. At remaining height zero the word is empty and the branch ends. The number of leaves ℓ equals one plus the number of zeros. Weighting by z^ℓ gives

    Z₀=z,     Z_j=z+Z_{j−1}².

For the longest run L, the event L<2^k is precisely that all multiples of 2^k are zero, by the forcing rule. Thus

    Pr(L<2^k)=Z_k^(2^(r−k))/Z_r,        0≤k≤r.                    (7)

At z=1 this is the uniform law on words. For k<r the negative logarithm of (7) is between 2^(r−k−2)/A_k² and 2^(r−k)/A_k² by expanding the recursion and keeping its first correction for the lower bound. Using 2^(k−1)log 2≤log A_k≤2^k log 2 for k≥1 gives r/8≤L<4r with probability tending to one.

At z=1/4 this is the critical binary Galton–Watson process conditioned on height at most r. Each tree of ℓ leaves has probability 2^(1−2ℓ) for offspring zero or two with equal probabilities. Since Z_r→1/2, the unconditioned tree is finite almost surely. Its leaf generating function is 1−√(1−u), giving mass asymptotic to ℓ^(−3/2)/(2√π). The offspring variance is one. The separate branching study C9 counts total progeny and includes infinite offspring variance.

For fixed 0<z≤1/4 the recursion converges to the smaller root of Z=z+Z². Equation (7) gives log₂(1+L)/r→1 in probability. For fixed z>1/4 the sequence escapes to infinity and then grows at least by repeated squaring. Taking k a fixed positive fraction of r in (7) gives limit zero for the exponent.

### Every intermediate exponent

Let z=1/4+c/r² with fixed c>0 and put τ=π/√c. Then

    log₂(1+L) = τr+log₂ r+O_P(1)    for τ<1,
    log₂(1+L) = r+O_P(1)             for τ≥1.                       (8)

Here O_P(1) means bounded in probability. Write e=c/r² and x_j=Z_j−1/2. The update is x↦x+x²+e starting at −1/4+e. The first J with x_J≥1 satisfies J=π/√e+O(1). Indeed set

    F(x)=arctan(x/√e)/√e + (1/2)log(x²+e).

With u=x²+e, the change F(x+u)−F(x) is the integral from 0 to 1 of (1+x+tu)/(1+2xt+t²u). Subtracting 1+x(1−2t) leaves O(u) uniformly until the crossing, since the denominator is at least 1/2. The errors sum to O(1) by telescoping the increments u. The two endpoint values of F differ by π/√e+O(1).

Thereafter log Z_j is between positive constants times 2^(j−J), using Z_j²≤Z_{j+1}≤(1+z)Z_j². For k<r the negative log of (7) is comparable to 2^(r−k)/Z_k². For τ<1 take k=J+⌊log₂ r⌋±C. The negative log diverges at the lower choice and tends to zero at the upper for C sufficiently large. For τ≥1 take k=r−C before escape. The probability in (7) is at most exp(−const·2^C). These estimates yield (8).

Put β=min(1,τ). For every fixed p≥1 the run moment Σm^p has log₂ exponent per r tending in probability to 1+(p−1)β. The upper estimate follows from 2^r L^(p−1), and for β=1 the lower follows from L^p. Otherwise independently mark each potential vertex of remaining height j to stop with probability z/Z_j. At height J this probability is bounded below. With high probability a positive fraction of the 2^(r−J) vertices there are marked. Each marks a full interval of 2^J−1 ones even if some ancestor has stopped. Those disjoint intervals give the required lower bound since merging cannot decrease the moment.

### A single deterministic walk

For 0≤β≤1 start at zero through site four. In each block [N,2N], N=2^r, r≥2, set h=2^min(⌊βr⌋,r−2). Tile by tents of width 2h with values ±min(j,2h−j) at offsets 0≤j≤2h, alternating signs. Each interior site hits its tent's sign since its threshold divides both distances to the endpoints. Each sign contributes N/(4h) runs of length 2h−1. For prefixes ending inside the next block the preceding complete block supplies the lower bound, and the maximum length supplies the upper bound. Both signs on this one path reproduce every moment exponent 1+(p−1)β. At β=0 each sign has W_n/n→1/4 and violates the credit test despite having longest-run exponent zero. This explains why the finite inequalities and the exponent carry distinct information.

## 6. Numerical checks and source register

An independent state calculation tracks the trailing length, remaining forced positions and cumulative substring count. At n=1024 it gives S=225706242741057 and T=112640002558580033. At 8192 the required code sizes are 460 and 472 bits. Integer polynomial multiplication and the cyclic formula agreed with the state calculation at 128, 256, 384, 512, 1024, 2048, 4096 and 8192 sites.

Paths below start in Run 109 `peers/THREE`. The full source records are 109-THREE-11–12,15–27,54–55. The arithmetic inputs are in `../../reading/05_REPORT.md` T83,T86–87. The branching comparison uses Run 104 TH3-12,29,33.

- The finite checks are `stride_check.py`, `credit_check.py`, `cycle_check.py` and their matching logs. The tilt and entropy calculations use `tree_inputs.py`, `tree_check.py`, `tilt.py`, `tilt_check.py` and the recorded outputs.
- Six GEN5_LOG_EVALUATE tasks at 192 bits returned COMPLETED with CERTIFIED_LOG_EVALUATION. Their keys are THREE109_TREE_BASE, THREE109_TREE_COUNT, THREE109_TILT_QL, THREE109_TILT_QU, THREE109_TILT_FL and THREE109_TILT_FU. The complete returns are `native_evidence/<key>.json`. None has a control_outcome field. The input and submission paths are in records 21 and 24. The initial display truncated the output. The checkers read the full structured returns and require a unique interval per key.


<a id="three-c4"></a>

# How much does adaptivity save in reading a compatible word?

Sean Brady  
26 December 2026

## Abstract

A query proposes a binary word and returns its first differing position from a hidden word, or equality. For an arbitrary finite binary codebook with at least two words, a decoder required to withstand e false replies has sharp worst cost R+e+l when at most l≤e lies occur. Here R is the Strahler rank of the compressed prefix tree. A fixed list instead needs 2e+1 probes per terminal sibling pair. For noiseless batches we give a recursive minimax formula, solve the first reduction in rounds under a running credit constraint and obtain sharp asymptotic bounds. At 385 sites the same 12482 legal words require 6241 fixed probes, 66 probes in two batches or three sequential probes.

## 1. The observation model

Let the target belong to a known nonempty subset of the binary words of length n. A probe returns the first differing index from 1 to n, using n+1 for equality. Upper bounds below use codewords for queries. Lower bounds even allow arbitrary binary probes of the same length. A batch consists of probes chosen before any reply in that batch is available. Cost is the worst total number of probes.

The example comes from a walk emitting a hit when its height at i reaches the largest power h(i) of two dividing i. The nonnegative integer walk starts at zero and changes by at most one per site. The source alphabet C(n) consists of all distinct words obtainable in this way. A word is compatible precisely when each one at i forces ones at all sites of distance less than h(i) inside the record. The slope bound gives necessity because the threshold at any such other site divides h(i) minus its distance. The upper envelope of zero and the tents h(i)−|j−i| over prescribed hits gives sufficiency.

Put W_j equal to the sum of m(m+1)/2 over maximal one-runs in the first j positions, with a final run clipped at j. The terminal alphabet T(n) requires 128W_n≤n. The running alphabet S(n) requires 128W_j≤j throughout. We use the same letters for cardinalities when no confusion occurs. These restrictions are motivated by the base-54 arithmetic history. A single comparison with an entire proposed word is an additional observation primitive. The cost here counts those comparisons.

## 2. Adaptive probes with false replies

Compress the prefix tree by suppressing unary vertices. A leaf has rank zero. An internal node has the larger child rank, increased by one if the two ranks agree. Denote the root rank by R. A discrepancy for a candidate means a reply different from that candidate's prediction for the probe actually issued.

**Theorem 1.** For a nonsingleton codebook the sharp worst cost is R+e+l for every 0≤l≤e, when the decoder must always be correct against e arbitrary false replies and the actual number is at most l. A single decoder attains all these bounds. A singleton requires no probes.

At each fork prefer the larger-rank child, breaking ties consistently. Order the words by these preferences. Probe the first word of minimum discrepancy and stop when exactly one candidate has at most e discrepancies. The true word always survives.

Along its path put δ_i=1 at each unpreferred move and zero otherwise. Then Σδ_i≤R since every such move drops the rank. Write L for the number of lies so far. Charge a lie to the smaller of the truthful and reported indices, discarding it if the index is not a fork of the true path. Let e_i count these charges. To avoid a discrepancy on a lie, a competitor must predict the reported index. Both words then agree with the probe strictly before the smaller index. There, exactly one agrees with the probe, including when the larger index denotes equality. Hence a competitor benefiting from the lie must first diverge from the target exactly at the charged index. In particular Σe_i≤L.

Let t_i count truthful replies to probes diverging at i and let H count truthful equalities. A competitor diverging at i has at least

    L−e_i + H + Σ_{j≥i} t_j                                       (1)

discrepancies. For a probe diverging at i the binary alphabet forces agreement with the competitor at i. For a later divergence it forces agreement with the target there. Either way the competitor's answer differs from the truth.

Immediately before a truthful mismatch at i the selected competitor has discrepancy at most L, strictly less if the true child is preferred. Indeed the two words share all higher preference decisions, so the true word wins any tie at a preferred true child. Inserting the selected competitor into (1) gives H+Σ_{j≥i}t_j≤e_i−1+δ_i immediately before the mismatch. Incrementing t_i proves t_i≤e_i+δ_i after this mismatch. Between such mismatches t_i stays fixed and e_i cannot decrease. Before another probe a rival must survive, so H≤e. These bounds ensure termination. Take a surviving rival just before the final reply. Such a rival exists by the stopping rule. Its discrepancy afterward is at most e+1 even if the final reply is false. In the following inequality all counts include that last reply. If its divergence is i, (1) gives

    H+Σ_{j≥i}t_j ≤ e+1−L+e_i.

At that split R−Σ_{j<i}δ_j≥1 because the remaining suffix of the true path still contains this fork, and each preceding unpreferred edge has consumed at least one rank unit. Splitting the sum at i therefore gives

    H+Σt_j ≤ Σ_{j<i}(e_j+δ_j) + e+1−L+e_i
            ≤ (R−1)+e+1−(L−Σ_{j≤i}e_j) ≤ R+e.

Adding the L false replies gives at most R+e+l probes.

For the converse, a rank R tree contains a subdivision of a full binary tree of height R. Descend to equal-rank splits recursively to construct it. On the first R−1 levels answer truthfully by retaining the opposite child whenever the probe reaches the current split. A probe missing it has a common reply. At the final pair ignore nondistinguishing probes. Give e distinguishing replies favoring the first word and then l favoring the second. Both candidates survive, and the first has needed only l lies. At least one more probe is necessary. This establishes sharpness.

### Relation to coordinate flags

For a complete binary cube of depth B, R=B. The bound becomes B+e+l. The block model of TWO P09 returns the first differing block and the coordinate equality flags within it. At alphabet size p and B nonempty blocks it gives (p−1)(B+l)+e probes. M2.139 removes the earlier restriction on the last block by fixing all but one coordinate per block. A query on the whole word can then be simulated from one comparison on its free coordinates. The first mismatching block is the earlier of the free mismatch and the first mismatch among public coordinates. In that block the free flag is determined by whether the free mismatch occurs there, and the remaining flags are known. One corrupt reply therefore induces at most one corrupt simulated reply. For p=2 the complete-cube costs agree. Theorem 1 also covers irregular binary subtrees, whose rank can be substantially smaller than the number of positions.

## 3. Three ranks and the cost of preselection

**Theorem 2.** The ranks of C(n), T(n) and S(n), for n≥1, are respectively

    ⌈n/2⌉,       ⌊n/128⌋,       ⌊(n−1)/128⌋.                       (2)

Arbitrary odd bits with zero even bits give the first lower bound. Write n=D+s, D the largest power of two at most n. If s>0, each left word on D−1 sites has the same suffix trie on s sites after a zero at D. The all-one left word also permits an all-one completion through D+s. This extra leaf does not raise the suffix rank since the ordinary suffix already has rank at least one. Substituting equal-rank subtrees adds that rank to the outer rank by induction.

At s=0 the left all-one leaf acquires rank one. For D≥8 its sibling at the split at D/2 already has rank at least two from the free odd choices in the right half. The parent rank is unchanged. At lengths one and two the words are respectively 0,1 and 00,10,11. At four they are 0000,0010,1000,1010,1110,1111 with rank two. These bases complete the induction.

Rank also equals the minimum over preference assignments of the maximum number of unpreferred forks on a path, by the same child recursion. Preferring zero bounds rank by the maximum number of ones, at most W_n. When n=128m, reaching m ones under running credit would require isolated hits and the last hit at the even site 128m. That would force the preceding one. Conversely arbitrary subsets of sites 129,257,… through n form a free binary cube for running credit. Under terminal credit any ⌊n/128⌋ odd sites suffice.

**Theorem 3.** Let J be the number of forks both of whose children are leaves. An optimal fixed list correcting e lies has (2e+1)J probes.

Two words first diverging at a split predict unequal replies exactly for probes sharing its prefix up to that split. Their predicted reply vectors need distance at least 2e+1, since otherwise one vector of replies can lie within e of each. The terminal splits have disjoint prefixes. Repeating a representative below each terminal split 2e+1 times also covers every earlier fork, establishing sufficiency.

For C(2^r−1), J=∏_{i=1}^{r−1} C(2^i−1) by substituting suffix tries at the central split. For any compressed tree of M words, M−1≤nJ because every fork has a terminal fork below it with at most n ancestors including itself. Thus the exponential rate for a fixed list equals the rate for the word count at fixed e.

## 4. An exact recursion for noiseless batches

Write Q_b(T) for the minimum worst cost with at most b noiseless batches on tree T. Set Q₀=0 on leaves and infinity otherwise. For r≥0 let K(r) count subtrees minimal by inclusion among those with Q_{b−1}>r.

**Theorem 4.** For integer r,

    Q_b(T)=min_{r≥0} [r+K(r)].                                    (3)

To leave continuation budget r a first batch must reach each such subtree. Otherwise its targets all return identical replies. Conversely probe one representative per minimal subtree. An exact reply ends the search. For any other target take the probe with longest common prefix. The mismatch identifies the other child uniquely and this child is unvisited. That subtree costs at most r, since otherwise it contains a minimal expensive subtree. This is the point at which binary branching matters.

For M words,

    (1+n Q_b/b)^b ≥ M,        Q_b ≤ b⌈M^(1/b)⌉.                     (4)

For the lower estimate t probes induce at most 1+nt reply classes, one refinement per visited bit in the union of paths. Induct on the remaining budget and use the arithmetic–geometric mean inequality. For the upper bound use one representative per minimal subtree above size M^((b−1)/b), then decrease this exponent by 1/b per stage.

### A worked example at 385 sites

At most three hits fit. Any even hit would force a run of at least three because the last site is odd. Thus only odd sites occur, and the jth hit must be at or beyond 128j+1. The windows 129–256 and 257–384 each contain 64 candidate odd sites. Position 385 supplies the final binary choice. The first window admits at most one hit. The second can contain two if the first is empty. The number of prefixes before the last bit is

    65² + binom(64,2) = 6241.

Each prefix permits both final bits, giving 12482 words and 6241 terminal forks. The rank is three. One probe with an all-zero prefix leaves at most 65 sibling pairs, since once the earliest hit is known at most one further hit before site 385 is possible. Hence two batches need at most 1+65 probes. We show below why this split is forced.

If the first batch uses fewer than 65 probes, one first-window choice remains untouched. Its descendants include all 65 choices in the second window with both final bits. The second batch therefore needs at least 65 probes. If precisely 65 probes visit every first-window choice, just one visits the empty first window. Choose the opposite bit to that probe at 257. Even when this selects a hit there, 64 choices for the rest of the second window remain, each with both final bits. A single remaining probe cannot suffice. A larger first batch with total cost at most 66 could only be a fixed list. Thus the only optimal split is 1+65.

## 5. The fewest batches at minimum probe cost

**Theorem 5.** For the unrestricted compatible language, the least number of batches attaining ⌈n/2⌉ probes is

    ⌈n/4⌉ + 1{4 divides n and 16 does not divide n}.               (5)

Process triples at 4j+1 through 4j+3 with probes 000 and 100 on the triple, agreeing with the known prefix, assuming zero at a pending boundary 4j and padding by zeros. When the boundary is zero the two replies distinguish 000,001,100,101,111. When it is one, it forces the whole triple. Skip portions already forced by earlier hits. For one or two final sites following a boundary use one probe with suffix 1 or 10. If the assumed boundary is wrong it already forces the short suffix.

When n is divisible by four, the last boundary can cost an extra probe. Instead process the last four positions with two sequential probes. First use 1000 after the assumed pending zero. Of the six possible four-bit words listed in Section 3, each reply leaves at most two. A pending one also leaves at most the last bit unresolved. One more probe separates the survivors. If 16 divides n an extra batch is unnecessary. A one at n forces its previous 15 sites including n−8. That site is known after the batch for n−7 through n−5. If zero, the last site is zero and two parallel probes settle the last triple. If one, it already forces all sites up to n−1 and only the last site needs a probe.

For the lower bound take the free odd-bit cube of rank R=⌈n/2⌉. A batch of t≥1 probes can be answered after fixing at most ⌊log₂ t⌋+1 free coordinates by choosing an untouched prefix on that many coordinates, or one remaining target if fewer remain. This number is at most t with equality only for t=1,2. At total cost R every batch on this path has at most two probes. Thus at least ⌈R/2⌉ batches are needed. If R is even and R/2 batches suffice, every batch on this path must have two probes.

In the exceptional case let d=h(n), either four or eight. Allow free odd bits through n−d with preceding even bits zero and append an arbitrary compatible d-site suffix. The suffix is aligned and the final threshold equals d. Choosing missed two-coordinate prefixes retains the entire suffix until only d/4 batches remain. For d=4 the six-word tree has three terminal forks, requiring three fixed probes. For d=8 a two-probe batch misses one of 0,10,111. Below 0 and 10 there are two choices at site 3 followed by a free triple at 5–7 with zeros at 4 and 8, giving four terminal forks. Below 111 a zero at 4 gives two terminal forks by the same triple. A one there forces 5–7 and leaves 8 free, providing another. In every case the last batch needs at least three probes. This establishes (5).

### Running credit removes the saving

**Theorem 6.** In either credit class of rank k>0 the minimum k probes require k batches. For S(128k+1), k≥2, the first reduction costs exactly 63 extra probes,

    Q_{k−1}=k+63.                                                  (6)

Use k−1 disjoint 128-site windows starting at 129,257,… and one final available odd site. In each window allow no hit or a single hit at one of its 64 odd positions. Either final bit is allowed. For terminal credit shift these windows 128 sites earlier. The choices are independent and legal. With r windows remaining including the last binary one, the cube bound excludes batches of three or more at total remaining cost r. A batch of one or two misses a first-window choice when r≥2, leaving rank r−1. Only one probe can therefore be spent in that batch.

More generally t probes can fix at most 1+⌊log₆₅ t⌋ windows against a suitable adversary. Choose an unqueried prefix of that many full windows when fewer than the remaining number, and otherwise allow resolution of the remaining words. For b≤k with k=bh+s and 0≤s<b this yields the lower bound

    (b−s)65^(h−1)+s65^h.

Indeed the capacities must sum to at least k, and the increasing differences of the power function favor balanced allocations. Empty batches can be dropped. At b=k−1 the lower bound is k−2+65.

For the upper bound take at most k−2 sequential probes, each the lexicographically first legal completion. A nonequality discovers another one because a first mismatch must replace a proposed zero. If the determined prefix has already used k−1 units of W at most one more hit can occur. Otherwise it has exactly k−2 isolated hits. A later even hit would require a preceding and a following hit because n is odd. Even if the preceding hit were known, the three-site run would cost more than the remaining two units. Thus only isolated odd hits remain. The next can occur no earlier than 128(k−1)+1 and any second one only at n. Probe a completion with no further hits and each legal single hit at the 64 candidate odd positions before n. A probe agreeing up to n−1 distinguishes both final options. This uses at most 65 probes in the final batch.

## 6. The asymptotic cost of batches

Use the counting constants and tilted polynomial of the companion paper on credit records. In its notation h₀=0.587688349839… is the unrestricted rate and h=0.058057537657… the credit rate. The estimates below use its local probability argument also at bounded standard deviations from the mean. In the Fourier integral this retains a bounded displacement in the phase, giving a Gaussian density bounded away from zero on compact sets.

**Theorem 7.** Uniformly for 1≤b≤n, the unrestricted cost is comparable with b·2^(nh₀/b) by absolute positive factors. For fixed b the credit costs satisfy

    Q_b(T(n)) ≍_b 2^(nh/b)n^(−1/(2b)),
    log₂ Q_b(S(n)) = [nh−(3/2)log₂ n]/b + O_b(log log n).         (7)

The upper bounds follow from (4) and the counts. We detail the three lower bounds because simply counting reply transcripts loses a polynomial factor.

### Aligned choices on any interval

Divide an interval of L sites into maximal dyadic cells (a,a+2^j] with a divisible by 2^j. At most two cells of each size occur since their parents must cross an endpoint. On each place a compatible interior and a zero at the right end. Forces never cross a cell boundary. The error in log₂ A_j relative to 2^j h₀ is summable in j by the counting recurrence A_j=1+A_{j−1}². Thus at least 2^(Lh₀−C) choices fit for an absolute C.

Against a batch of t probes fix an untouched interval word of length ⌈(log₂(t+1)+C)/h₀⌉ after the known sites. If this length exceeds the remaining length simply charge the remaining length. Otherwise all replies are fixed independently of the suffix. With at least two sites left at the end both zero and an odd-site hit remain possible. Hence the sum of the charged lengths is at least n−1. Concavity of the logarithm gives log₂(1+Q_b/b)≥nh₀/b−O(1). For bounded n/b use the rank lower bound instead.

### Terminal credit

Let q be the minimizing tilt in C3, P the limiting log partition function per site, c=−log q, d=1/128, and H=P+cd=h log 2. On the aligned cells the tilted log partition function is LP+O(1), the mean cost dL+O(1) and the variance vL+O(1), by the summable errors in C3. At any integer w within a fixed multiple of √L of the mean there are at least a constant times exp(LP+cw)/√L choices. One cell has length at least L/4. The other cells are within a constant times √L of their mean with probability at least half by Chebyshev. The large cell supplies the local estimate by splitting internally as in C3.

Put B=log T(n)/b, with natural logarithms here. At each of the first b−1 stages take lengths L between n/b and n/b+√n spaced by a fixed integer greater than c/P. Prescribe w=⌊(B−LP)/c⌋. This is within O_b(√n) of dL. The costs strictly decrease with length, making all these choices prefix-free since cumulative cost cannot decrease. Summation over lengths gives at least a constant times exp(B) choices. A smaller batch misses a prefix, leaving all continuations unresolved.

Reserve the last two sites for a sibling pair, with the unique odd site optional. In the last remaining interval use cost ⌊dn⌋ minus earlier costs minus one. It differs from the interval mean by O_b(√n). Here LP+cw=B+(log n)/2+O_b(1) by the terminal count in C3. Thus a constant times exp(B) sibling pairs must be separated in the last batch. This also handles b=1.

### Running credit

For b=1 append zeros to each legal length n−130 word and allow a choice at the last odd site. At least 128 new credit units are available. For b≥2 put B=(nH−1.5 log n)/b. Let D be the least power of two at least max(128,√(8 log₂ n)). Use multiples of D for the first b−1 lengths. Take the first between n/b+K√n and n/b+(K+1)√n and the intermediate lengths between n/b and n/b+√n. The first target cost is ⌊(B+0.5 log n−LP)/c⌋ and intermediate costs are ⌊(B−LP)/c⌋. The first earns credit dL−w of order K√n, later intermediate credits are nonnegative and O_b(√n). The targets strictly decrease in each length range. Again reserve two sites for the final sibling pair.

Use the two short end segments of the proof of C3 Theorem 3. More explicitly set u to (log n)^4 rounded up to a multiple of D and v the least dyadic at least max(128,√(8 log₂ u)). The first u sites have 128v² initial zeros followed by v-blocks with total cost d(u−128v²)−D². Their ending credit in units dL−w is D²+v². The last short portion has length u+((n−2) mod D), using whole v-blocks of total cost d times their active length plus D² and then fewer than v zeros. Rotate the small blocks after a minimum. Require the last long portion to leave D²+v² available so the short portion and optional sibling hit pass. These end constructions each cost only powers of log n relative to their exponential weights by C3.

The first long portion has positive net credit of order √n, the last negative credit of that order. For a list of m steps with sum A>0 and positive jumps at most U, at least A/U indexed rotations have nonnegative partial sums. Start after a minimum and take successive suffix minima including the last boundary. They rise from zero to A by jumps of at most U. Each strict rise gives a starting point whose later sums dominate its value and whose wrapped sums add A. Apply this with U=D for the first portion and to the reversed negated steps with U=D² for the last. In the latter case forward sums stay above the total. The surviving fraction at each end is at least n^−1/2 divided by a power of log n. The buffers cover all within-block deficits.

An intermediate portion has target displacement O_b(√n) independent of K. Split into two comparable halves. In the first the probability of a centered excursion beyond R√n is O_b(1/R²) by the maximal variance inequality. The independent second half has every point probability O_b(1/√n). Apply the same argument backward for the other half. Dividing by the target point probability, bounded below by a constant times 1/√n, shows that at fixed cost a positive fraction stays within the required barriers. Take R large and then K sufficiently large to cover these excursions and the within-block losses.

Each long portion contributes its exponential weight times order n^−1/2 before the path constraints. The first and intermediate stages each sum over order √n/D lengths. The extra first-stage half logarithm pays for its rotation. Each stage therefore supplies exp(B) choices up to powers of log n. Subtracting the previous exponential weights from nH leaves B+log n+O_b(log log n) for the final stage. This pays both its local mass and rotation factors even at fixed length. The same missed-prefix argument now gives (7).

## 7. Independent finite checks

The adaptive check exhausted every nonsingleton subset of the eight three-bit words. For each of the 247 codebooks it branched over all four replies and merged discrepancy vectors capped at e+1. For e=0,1,2 every l≤e agreed with Theorem 1. The maxima over actual budgets and codebooks were 3,5,7 respectively.

A separate search grouped targets by reply tuples for every batch of distinct codewords. It matched (3) on all 255 nonempty three-bit codebooks at one, two and three batches, giving 765 comparisons. At 24 sites the unrestricted class has 18280 words. Costs for one through seven batches are 7447,118,31,19,15,13,12. At 16 sites the first four costs are 261,21,11,8. The 385-site calculation independently enumerated legal hit sets and evaluated every continuation budget from zero through 66. It returned only the minimizing split (1,65).

Paths start in Run 109 `peers/THREE`. Technical records 32–35,45–52,61 contain the algorithms and checks. See `probe_check.py`, `probe_check.log`, `batch_check.py`, `batch_check.log`, `credit_rounds.py`, `credit_rounds.log`, `credit_check.py` and `credit_check.log`. The underlying word counts and local estimates are in C3 and records 20,23–27,54–55. For the general alphabet comparison see `../TWO/REPORT.md` P09, especially M2.46–63,79,139. The arithmetic motivation is `../../reading/05_REPORT.md` T83,T86–87. These checks are independent integer calculations. No native control was declared.


<a id="three-c5"></a>

# Sign reversals under terminal omissions

Sean Brady  
26 December 2026

## Abstract

Pair the primes starting at five and form a signed summatory function by allowing at most one prime per pair. At a fixed large cutoff X, omit pairs in a band beginning at (log X)². As the omitted set grows in any order through the dense range, a short average of a transformed history changes once from positive to negative. The corresponding average of the original history has the same property on the Riemann hypothesis (RH). For the same order the two crossing means differ by ζ′(1/2)/ζ(1/2)−4, approximately −1.31390829. The result holds for fixed matchings with a specified positive branch exponent. We relate this transition to the energy response, an integer sign test and finite examples in which a negative endpoint conceals a positive interior maximum.

## 1. Signed histories and changes of partner

Let each prime at least five belong to exactly one unordered pair, written p<q. For a fixed matching put

    P(s)=∏(1−p^(−s)−q^(−s)),   M(x)=Σ_{m≤x} f(m).

The coefficient f is zero except on squarefree products using neither 2 nor 3 and at most one member per pair. On a permitted product its sign is (−1) to the number of factors. The empty product contributes one. Deleting the factors in a finite set S of pairs gives

    B(s)=∏_{S}(1−p^(−s)−q^(−s))^(−1),    V_S(x)=Σ_{m≤x} f_S(m).

Initially these identities hold by absolute convergence to the right of one. The Mellin transform of V_S with measure dx/x is B(s)P(s)/s. We use augmented energy

    E_X(U)=1+∫_[1,X] |U(v)|² dv/v²,                                 (1)

A step history at integer X has exact integral Σ_{j<X}|U(j)|²/[j(j+1)].

Three changes of the operands matter. One can alter the matching, change the order in which factors enter a history, or omit specified factors from a completed history. The first gives a useful scale for comparison. The second is the subject of the companion paper on processing order. We study the third at a common terminal cutoff.

For a threshold y include only the primes through y, with one available member of any straddling pair. Write Π(X) for the maximum energy over y for a given matching. The pointwise spread theorem of Run 107 T18–T19 gives

    max_matching Π(X)−min_matching Π(X)=X^(Θ+o(1)),

where Θ is the supremum of real parts of nontrivial zeta zeros. Any finite collection of singletons through X can be paired beyond X. The leading peak is common across matchings, while the spread retains the zero exponent. The pointwise lower bound at the square-root scale is visible by pairing primes in [0.8√X,0.9√X]. Each new pair deletes a positive product step at pq≥0.64X and no permissible further cofactor fits.

Even a single change can be measured. From a reference with all primes through X single, pair only 5 with q in [X^d,X^e], 0<d<e<1. The maximum positive gain in optimized energy has exponent (1−d)Θ. At threshold X/14 each sign of the unoptimized change separately has this exponent by T20. For d=1/2,e=3/4 and integer X=n the raw gain is

    Σ_{k<n} (w_{k,q}²−2u_k w_{k,q})/[k(k+1)].

Here u_k sums Möbius coefficients through k on integers with prime factors in [5,n/14], and w_{k,q} sums the singleton coefficients with factors at least five through ⌊k/(5q)⌋. The cofactor is too small to contain q. The formula follows by subtracting the two squares. The exponent 1/4 is the critical-line value for each sign. The following retained sweep uses the raw gain.

| n | partners | positive | negative | minimum | maximum |
|---:|---:|---:|---:|---:|---:|
|65536|510|70|440|−0.27272704|1.14761480|
|262144|1296|294|1002|−0.24929028|2.38521739|
|1048576|3340|1129|2211|−0.22519782|4.10940516|
|4194304|8643|4140|4503|−0.19535659|6.22935034|

There were no sign-indeterminate intervals. In each row the smallest eligible prime gave the maximum. The finite imbalance between the signs and their common limiting exponent describe different features.

## 2. The number of interactions and the scale of the omitted band

The analysis below uses the arithmetic energy and phase estimates of Run 108 T42–T49 and T54–T58. We state where these enter and derive the crossing profile and its displacement from them. Write L=log X throughout.

### A batch with increasing product degree

Put k=⌊(log log X)^(1/8)⌋, Y=X^(1/(k+1/2)) and n=⌊Y^(1/2+1/k)⌋. Among pairs with Y<p≤3Y bin log p and log min(q,X) separately at width Y^(−1/8). Take n pairs from a most populated double cell. At least π(3Y)/2−π(Y)−O(1) pairs are available before binning, and the number of cells is O(Y^(1/4)log² X). Let F(t) be the expected energy when each designated pair is independently omitted with probability t.

For a term of the squared history involving j distinct designated pairs in the union of its two products, the survival weight is (1−t)^j. Integrating from zero to one gives 1/(j+1), and integrating to 1/2 gives (1−2^(−j−1))/(j+1). Thus the comparison is deterministic. The interaction theorem T42 gives

    R_X=∫₀¹ F(t)dt / ∫₀^(1/2) F(t)dt,
    R_X∼2·4^k on RH,       log R_X=o(k) off RH.

### A deterministic response curve

Now take Y=L² and K=L/log Y. For any subset S with Y<p≤CY, C>1 fixed, define R=Σ_S(p^(−1/2)+q^(−1/2))/K. The response theorem T44 gives uniformly, even with changing matchings,

    log[E_X(V_S)/E_X(M)]/(2K)
      = min(R,1)+log(max(1,R))+o(1)     on RH,
      = o(1)                             off RH.                 (2)

For instance, among Y<p≤3Y take the first ⌊L²/(5 log L)⌋ pairs in order of p. Then 2/(5√3)+o(1)≤R≤4/5+o(1). The inequality E_X(V_S)>exp(K/3)E_X(M) along an unbounded sequence is equivalent to RH. At smaller scales Y=L^A, 1<A<2, the integrated bound of T57 yields log E_X(V_S)∼2Σ_S(p^(−1/2)+q^(−1/2)) on RH for a batch of size comparable to Y/log Y.

For Y=L^A with A≥2, put b=1−1/A and again K=L/log Y. For a dense batch of size comparable to Y/log Y let R_b=Σ_S(p^(−b)+q^(−b))/K. On the polynomial scale the raw energy satisfies

    log E_X(V_S)/log X → 2 max(Θ,b)−1.                            (3)

The dependence on R at A=2 in (2) resolves behavior that (3) cannot distinguish. The sharper transition uses the mean and variance of the multiplier B.

A comparison with the weighted-prime model in TWO P11, Theorem 9 (M2.141), shows why the exponent alone does not identify the change made to the history. In that model the baseline consists of singletons including 2 and 3. On [Y/2,Y] with A>2, weights 1+λ_X cos(t_X log p) at selected heights in [Y⁵,2Y⁵], with 0<λ_X=L^(−c+o(1))≤1, give energy exponent max(2Θ−1,1−2(1+c)/A). For c=0 this equals (3), even though the oscillatory correction there converges to one on compact subsets of Re s>1/2. A positive constant increment of the same amplitude also gives that exponent. The sign transition below uses the specific omitted-pair multiplier and its local derivatives.

## 3. A companion history and a tunable branch point

Define the companion W_S by multiplication of the Mellin transform of V_S by

    D(s)=(s−1)ζ(s)/(s+1)³.

It is available using only the history through X. Indeed in the logarithmic coordinate u,

    D(s)=s/(s+1)³ − [s(s−1)/(s+1)³] ∫₀^∞ {exp u} exp(−su)du.

The rational factors invert to polynomials times exp(−u) on u≥0. The kernel is bounded and vanishes at negative arguments. Weighting by exp(−u/2) makes it integrable, so the companion norm is bounded by a constant times the raw norm. Its transform is B(s)J(s) where

    h(s)=ζ(s)P(s),      J(s)=(s−1)h(s)/[s(s+1)³].

The reciprocal zeta factor cancels. This accounts for the different hypotheses on the two histories.

For any 0≤α≤1/2 choose a fixed matching with h(s)=(s−1/2)^α h₀(s), where h₀ is analytic and positive at 1/2, using the branch positive on the right real axis. To construct one, mark primes starting at five by successive increments of ⌊2αj⌋ in their indices. Pair marked primes consecutively within their list. Within the unmarked list reserve indices 1,2,4,8,… and match those primes in order to the remaining unmarked primes in order. Omit this last operation if every prime is marked.

The log correction per pair, after division by the two singleton factors, is −(pq)^(−s) plus terms summable locally for Re s>1/3 after removing finitely many factors. Remote pairs have summable product powers at every positive real part by the exponential index gaps. For consecutive marked pairs replace (pq)^(−s) by half the sum of p^(−2s) and q^(−2s). The total error is analytic for Re s>0 by integrating O_s(u^(−1−2 Re s)) over disjoint prime intervals. Summation by parts with bounded marking discrepancy replaces the marked sum by the fraction 2α of the full prime sum, again up to an analytic correction. Since Σ_p p^(−2s) differs from log ζ(2s) by a regular term near 1/2, the stated branch follows. The finitely many factors there are positive and nonzero. Consecutive pairing gives α=1/2.

For the raw transform put G=P/s, and for the companion put G=J. In both cases g=lim_{s↓1/2}G(s)/(s−1/2)^α is negative. For dense batches with A>2 the saddle solving −(log B)′(σ)=L satisfies

    σ=b+(log R_b+o(1))/log Y,    λ_σ²=(log B)″(σ)∼K(log Y)².

The leading energy from T48 is X^(2σ−1)B(σ)²|G(σ)|²/[2πλ_σ²(2σ−1)] for the companion, and for the raw profile when b>Θ. At A=2 and R≥1+ε with fixed ε>0 it holds for the companion and, on RH, for the raw profile. The equivalent requires the exact saddle. We next study the region where that saddle approaches the branch point.

## 4. Resolving the transition

Return to Y=L². Define the exact parameters

    μ=−(log B)′(1/2),   λ²=(log B)″(1/2),   z=(L−μ)/λ.

The derivative estimates of T48 give μ∼RL and λ²∼RK(log Y)². Substituting RL for μ in z can move the predicted center by more than the transition width. All crossing locations below use the exact derivatives.

Fix a positive integer d, put N=⌈L⌉ and δ=N^(−d). Take A to be the sum of N independent uniforms on [0,δ/N]. Define V*(x) as the average of V_S(x(1−A)) and W* likewise. The averaging rule is deterministic. For instance an integer m≤x in the raw history receives weight

    (1/N!) Σ_{j=0}^N (−1)^j binom(N,j) ((1−m/x)N/δ−j)_+^N

by inclusion-exclusion. All weights below the last relative fraction δ equal one.

**Theorem 1.** For a fixed matching of Section 3 and dense batches, uniformly at bounded z,

    Z(X)=√X B(1/2) g λ^(−1−α) [F_α(z)+o(1)],
    F_α(z)=(1/(2πi)) ∫_{1−i∞}^{1+i∞} w^α exp(wz+w²/2) dw.          (4)

Here Z=W* unconditionally, or V* on RH. The error is additive within the brackets, including at zeros.

### Why arbitrary ordering preserves phase separation

The short average lets us use only a fixed-order version of the phase argument in Run 108 T47. Put H=log Y, T=L^(d+4) and σ=1/2+1/λ. For the dense sets here |S|≥cY/H. Expansion of the logarithm of each inverse factor has nonnegative coefficients. Keeping only the linear smaller-prime terms gives

    log[B(σ)/|B(σ+it)|] ≥ Σ_S p^(−σ)(1−cos(t log p)).

For |t|≤1/H the right side is at least a constant times K(tH)² because log p=H+O(1) and p^(−σ) is comparable to Y^(−1/2). For 1/H≤|t|≤T it is at least a constant times K/H⁶. To see this, count all integers m in [Y,CY] for which t log m lies within H^(−3) of 2π times an integer. When |t|≤Y^(3/4), the total is

    O_C((1+|t|)(1+Y/(|t|H³))) = o(Y/H).

Indeed there are O_C(1+|t|) relevant multiples, each with a preimage interval of length O_C(Y/(|t|H³)). For larger frequencies majorize the exceptional indicator by twice

    |Σ_{j=0}^{J−1} exp(iju)|²/J²,     u=t log m,    J=⌊H²⌋.

On the exceptional arc each summand has real part at least cos(1/H). The polynomial has constant coefficient 1/J, nonnegative Fourier coefficients summing to one and nonconstant frequencies τ with |t|≤|τ|≤J|t| after substitution. Uniformly at these frequencies the exponential sum of exp(iτ log m) is o(Y/H).

Here are details of the last estimate. Choose k with 1/2≤k−log|τ|/H<3/2. Then k≥2 and k is bounded in terms of d. Apply k−2 van der Corput differences with positive shifts at most Q=⌊Y^(1/(10k))⌋. The second derivative of the resulting phase is the integral of the original kth derivative over the shift box. Its magnitude is comparable, with constants depending only on C and k, to

    Λ=|τ| Y^(−k) times the product of the shifts.

Since Y^(−3/2)≤Λ≤Y^(−2/5), the second derivative bound O(Y√Λ+1/√Λ) saves a fixed power of Y. At each reverse step a normalized bound v for the shifted sums gives O_C((1/Q+v)^(1/2)) for the preceding sum by averaging shifts and applying Cauchy–Schwarz, normalizing by Y. Finitely many steps preserve a power saving. The exceptional count therefore remains o(Y/H). A positive fraction of every dense set lies outside these arcs, proving the asserted loss without a distribution assumption on the selected primes.

### Contour and averaging bounds

The averaging multiplier E(1−A)^s is 1+O(δ) on compact sets and bounded by one on the right. Integrating the N uniforms successively gives an alternating binomial sum of (1−jδ/N)^(s+N) divided by (δ/N)^N times the product of s+1 through s+N. Thus its modulus is at most (2N/(δ|Im s|))^N. On the strip from σ to 2 the reciprocal estimate of Run 108 T43,T54a under RH gives

    log⁺|P(s)| ≪ (1+log(2+|Im s|))(1+log L).

For the companion, direct comparison of the product for h with the singleton factors gives log⁺|h(s)|=O(log λ) using Σ_p p^(−2σ)≤log ζ(2σ). These bounds allow the shift from 2 to σ on finite rectangles followed by passage to infinite height. Beyond T the averaging bound wins against the growth of either prefactor and exp(L/λ), leaving an error smaller than any inverse power of L after division by √X B(1/2).

For bounded z the real multiplier exp(L/λ)B(σ)/B(1/2) equals exp(z+1/2+o(1)) by Taylor expansion. The intermediate range 1/H≤|t|≤T costs only O((log L)²) in the logarithm of the prefactor, dominated by the loss of order K/H⁶. On the inner interval use |G(s)|≪|s−1/2|^α and λ² comparable to KH² to get an integrable Gaussian bound in λt.

Set w=λ(s−1/2). Uniformly for bounded w, Taylor expansion yields

    (s−1/2)L + log[B(s)/B(1/2)] = wz+w²/2+O(|w|³/√K).

The prefactor becomes g(w/λ)^α(1+o(1)) and ds=dw/λ. Gaussian domination with the additional power |w|^α now gives (4).

### A unique root

Let φ(z)=exp(−z²/2)/√(2π). Then F₀=φ. For 0<α≤1/2, integrate the representation of w^α against the Gaussian to obtain

    F_α(z)/φ(z) = [α/Γ(1−α)] ∫₀^∞ [1−exp(zu−u²/2)] du/u^(1+α).    (5)

Indeed integration by parts with 1−exp(−wu) gives the power representation and the Gaussian inversion shifts z to z−u. The ratio in (5) has strictly negative derivative, is positive at zero and tends to negative infinity as z grows. Thus there is a unique simple positive zero z_α. The sign of g reverses that of F_α. At α=0 the whole bounded transition range retains negative sign. This supplies a control for the role of the paired branch.

### The two outer regimes

The outer estimates of T55a–b complete the sign information. For z→+∞ write u=L−μ. For 0<α≤1/2,

    Z(X) ∼ √X B(1/2) g u^(−1−α)/Γ(−α) > 0.

The local contour moves to the left of 1/2 with a slit along the branch. The jump contributes −sin(πα)/π times the integral of v^α exp(−uv+O(λ²v²))(g+o(1)) on 0<v<1/λ. Substitution y=uv and λ/u→0 give the gamma factor. For z→−∞ the saddle σ>1/2 solves −(log B)′(σ)=L, and

    Z(X) ∼ X^σ B(σ)G(σ)/(√(2π)λ_σ) < 0.

Here (σ−1/2)λ→∞, allowing the regular Gaussian approximation on the saddle scale.

**Theorem 2.** Fix 0<α≤1/2. In any order of pairs with Y<p≤16Y, start at ⌊K√Y/8⌋ omissions and add the remaining omissions one at a time. At a sufficiently large common X the sign changes exactly once from positive to negative, with at most one zero at the change. The assertion holds for W* unconditionally and V* on RH.

At the initial count R≤1/4. At the end the prime number theorem gives at least (7+o(1))Y/log Y eligible pairs by counting endpoints, so R≥7/4+o(1). As omissions are added, μ and λ increase. Where z≥0 it decreases, and once μ>L it remains negative. The step in z near the root is o(1).

The leading estimate alone leaves a possible ambiguity inside its error. To resolve it put Q=Z(X)/(√X B(1/2)g). Adding a pair with a(s)=p^(−s)+q^(−s) changes the normalized transform by the factor

    C(s)=(1−a(1/2))/(1−a(s)),    Δμ=−a′(1/2)/(1−a(1/2)).

Uniformly Δμ is comparable to log Y/√Y. Even for remote q, the larger member contributes no larger order to the derivative bounds. At bounded w, (C(1/2+w/λ)−1)λ/Δμ tends to −w, and its modulus on the scaled line is O(|w|). Applying the inversion estimates directly to this difference yields

    Q_new−Q = −Δμ λ^(−2−α) [F_α′(z)+o(1)].

This is strictly positive in a fixed neighborhood of z_α. Outside that neighborhood (4) and the outer estimates fix the sign. Since g<0 this gives the stated single crossing for the original reading.

## 5. Separation of the two crossing means

Write κ₃=−(log B)‴(1/2) and let g₁ be the logarithmic derivative of G(s)/(s−1/2)^α at 1/2. At the first nonpositive reading evaluate every parameter using the omitted set at that reading. One additional Taylor term gives

    λ^(1+α)Q = F_α(z)+(g₁/λ)F_α′(z)
                 −κ₃ F_α‴(z)/(6λ³)+O(K^(−1)+δ).

The fourth derivative of log B is O(K(log Y)^4). On |w|≤K^(1/12) the exponential expansion after the cubic term has error bounded by a constant times (|w|^4+|w|^6)/K against the Gaussian. The complementary tails are exponentially small by the same phase bounds. The preceding one-step estimate bounds the left side by O(Δμ/λ) at the first nonpositive reading. Thus z−z_α=O(K^−1/2). Integrating by parts in (4) yields F_α″+zF_α′+(1+α)F_α=0. Differentiation at the root gives F_α‴/F_α′=z_α²−α−2. Since λ/K and λδ tend to zero, the location is

    L−μ = λ z_α + [κ₃/(6λ²)](z_α²−α−2) − g₁ + o(1).             (6)

**Corollary 3.** On RH use the same order for W* and V*. Their first nonpositive means obey

    μ_W−μ_V → D′(1/2)/D(1/2)
             = ζ′(1/2)/ζ(1/2)−4
             = (log π+γ_E+π/2+3 log 2)/2−4.                     (7)

Here γ_E is Euler's constant. The companion crosses first. This constant measures displacement in μ, not a count of omitted pairs.

In (6) the two sets of omitted factors differ. Each step changes λ² and κ₃ by O(log Y) and O((log Y)²) times its mean increment respectively. Between the crossings the change in λ is therefore O(|μ_W−μ_V|/√K) and that of κ₃/λ² is O(|μ_W−μ_V|/K). Absorbing these terms in the subtraction gives bounded displacement first and then the limit. The quotient of the prefactors is D, giving the first equality in (7). Logarithmic differentiation of the completed zeta functional equation at the center and the gamma duplication and reflection formulas give the last.

For consecutive pairing the positive root lies between 0.764950867389759566027391419412588525 and that number plus 10^−36. The displacement lies between −1.313908290387167208883522 and −1.313908290387167208883521. The retained root computation expands (5) after normalization by a positive moment. It uses t=2√2 Γ(3/4)/Γ(1/4), u₀=−t, u₁=1 and u_{k+2}=(k−1/2)u_k in t−Σ_{k≥1}u_k z^k/k!. The tail from k=99 on [0,1] is bounded by twice the first two omitted magnitudes at one. The calculation used 140 bisection steps.

For integrated observations T58a removes the short averaging. With z bounded below and the same raw or companion hypotheses, the unsmoothed energies satisfy

    E_X(U) ∼ B(1/2)²g² λ^(−1−2α) ∫_{−∞}^z F_α(y)²dy.

At z→+∞ the integral tends to Γ(α+1/2)/(2π) by Plancherel. This concerns an integrated square. The one-step signed crossing uses the short averages specified in Section 4.

## 6. When the endpoint gives the wrong sign for the window

For one omitted set held fixed over the entire observation define

    U(x)=x^(−1)∫_[1,x] V_S(v)dv = Σ_{m≤x} f_S(m)(1−m/x).

For integer j the score jU(j)=Σ_{m<j}(j−m)f_S(m) uses integers only. With Y=L² and R≥1+ε for a fixed positive margin, the integer sign theorem of T50 gives the following alternatives for fixed 0<a<1. On RH every reading on [X^a,X] is negative for sufficiently large X. Off RH the maxima of both signs of U on the integers in that interval are X^(Θ+o(1)). In particular the full batch through 16Y supplies a comparison on [√X,X]. The quantifiers matter. The omitted set is fixed as j varies in this test. In Theorem 2 the cutoff is fixed while the omitted set changes.

The retained finite sweep used consecutive pairs, X=2^r and Y=r²/2, approximately 1.041 times (log X)². It maximized jU(j) for ⌈√X⌉≤j≤X with Y<p≤CY. Among C=1,2,3,4,6,8,12,16,24,32,48,64 the following lists give every strictly negative maximum. The completed history is C=1.

| r | C with negative maximum |
|---|---|
|10–12|1,2,3,4|
|13–15|1,2,3|
|16|2,3|
|17–23|2|
|24–26|2,3|
|27–29|2|
|30–32|none|

At r=20 the maximum changed from −10833 at j=1024 for C=2 to 11618 at j=1547 for C=3. The C=2 negative sequence ended after twenty tested cutoffs. The C=16 series included positive readings throughout. In the extension through r=33,…,36 all sixteen tested maxima for C=2,3,4,16 were positive. The final row shows why a window test needs interior observations.

| C at r=36 | omitted pairs | maximum | maximizing j | endpoint |
|---:|---:|---:|---:|---:|
|2|46|165105926085184|5665017071|−41964552471342709|
|3|89|1297394579107578|8820010933|−225537910601094199|
|4|130|6792526544459750|14299064209|−389053558519230780|
|16|577|853394993219004355|68719476736|853394993219004355|

The segmented calculation tracked Σf_S and Σmf_S. The score is linear between coefficient jumps, so it suffices to test the knots and interval endpoints. Independent direct enumeration of every integer score for the 108 cases through r=18 agreed on maxima, attaining arguments and endpoints. These measurements give a finite comparison of the two observation rules. The cutoff at which either asymptotic alternative becomes permanent is not determined by this sweep.

## 7. Technical sources

The paths below start in Run 109 `peers/THREE`. The surrounding index includes the complete records and evidence paths.

- The partner comparisons are in `../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md` T14–21. The finite experiment in that directory uses `gains.py`, `gains.tsv`, `gains.log` and `samcalc_v3_0.py`.
- The terminal omission analysis is in `../../reading/05_REPORT.md` T42–58. The integrated and phase estimates used in Sections 2–5 are T43–49,T54a,T55a–c,T57–58. The sign and integer comparisons are T50–52. The branch construction and displacement are T53–56.
- In `../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/` the sweep is recorded in `sign.cpp`, `sign1.tsv`, `sign2.tsv`, `sign3.tsv`, `check_sign.py` and `check_sign.log`. The constants use `crossing.py`, `crossing.log`, `shift0.json`, `shift1.json` and their submitted and return files. The 256-bit GEN5_LOG_EVALUATE evaluations THREE108_SHIFT0 and THREE108_SHIFT1 returned COMPLETED without a control_outcome field. The full JSON paths are in the inherited native register.
- For the singleton modulation comparison see `../TWO/REPORT.md` M2.141 and P11 §10. For the distinct question of minimizing accumulated processing cost see ONE-J in `../ONE/REPORT.md`. Interior estimation of terminal energy is treated in F2 of `../FOUR/REPORT.md`.


<a id="three-c6"></a>

# What survival on a lossy ring reveals about drift, size and observation time

Sean Brady  
26 December 2026

## Abstract

A nearest-neighbor walker on a ring may be removed at the origin. On rings of at least six sites, five exact survival readings determine the local discrete walk and its trap strength up to reflection. Four can fail even if the ring size is known. We compare the ring with a line and optimize their survival difference under geometric and fixed observation times. In continuous time the transition to indefinite waiting occurs at cosh((N/2)log(U/V))=1+Nκ/(2√(UV)). Below this boundary we obtain a unique maximum throughout a real-root region. At fixed size and trap only finitely many drifts can have a degenerate stationary point or tied maxima. We also give a discrete single-peak region, a resolved six-site example and the behavior of a very late optimum.

## 1. What five ticks determine

Let U,V,W>0 sum to one. Starting at zero on a ring of unknown size N≥6, move by +1,−1,0 with those probabilities. On each arrival at zero, including a hold, remove the walker with probability p∈(0,1). There is no initial removal. Let S_n be the exact probability of survival after n ticks and R_j the free return probability. Put f_j=pR_j for j≥1.

**Theorem 1.** The five values S₁,…,S₅ determine p,W and the unordered pair {U,V}. Four do not suffice in general. The first departure from the line prediction occurs at tick N and determines N.

To see why changing the trap strength between observations does not resolve the four-tick ambiguity, allow common multipliers c_i with 0≤c_i p≤1. Expanding the survival product over visits and using independent increments gives

    S_n=1+Σ_{0<i₁<⋯<i_k≤n, k≥1} (−1)^k ∏_{j=1}^k c_{i_j} f_{i_j−i_{j−1}},   i₀=0.

Identical f through tick n give identical readings under all such shared modulations, even if chosen from earlier observations. Conversely c_i=1 determines f recursively because the only new term is −f_n.

Before winding, R_j is the constant coefficient of (W+Uz+V/z)^j. Write A=f₁=pW, B=f₂/A=W+2UV/W and x=W/B. Then 0<x<1 and UV=W(B−W)/2. Expansion gives

    f₃/(AB²)=3x−2x²,
    f₄/(AB³)=(−7x³+6x²+3x)/2,
    f₅/(AB⁴)=(−3x⁴−10x³+15x²)/2.

Two distinct candidates x,y agreeing through three satisfy x+y=3/2. At four the divided difference is 7xy/2−15/8. Thus the only alias has xy=15/28, equivalently x,y=(3±√(3/7))/4. The fifth divided difference is 3/112 there. Recover W=Bx, p=A/W and solve for U,V using their sum and product. Reflection preserves the readings. With three separate starts at 0,+1,−1 the first losses instead give pW,pV,pU, which fix orientation and p.

For an explicit alias take A=1/8 and B=1/2. Both candidates give 1/4<W<1/2 and 4UV=2W(1/2−W)≤1/8<(1−W)². At tick five the smaller-W survival exceeds the other by (3/112)AB⁴√(3/7)/2, between 0.0000684975241393670281 and 0.0000684975241393670282. Direct propagation on nine sites agrees through four and separates at five.

After local recovery, predict the line. Through tick N−1 no extra return can occur. The two straight windings at N lower ring survival by p(U^N+V^N), since only the singleton term involves f_N. In the two examples the 27-site minus nine-site gaps at tick nine begin 0.00082006666 and 0.01026550548.

## 2. Choosing a geometric observation time

Let Δ be line survival minus ring survival averaged over an independent tick with probabilities (1−z)z^j, j≥0. The objective is maximum expected contrast with no time penalty. Define

    β=(N/2)|log(U/V)|,     H=Np/[(1−p)(1−W)],     C=cosh β,
    1/z=W+(1−W)cosh(x/N)/cosh(β/N),      x>β,
    t=(H/N)[(1−W)cosh(x/N)+W cosh(β/N)]/sinh(x/N).

The line return generating function including time zero is R=1/√((1−Wz)²−4UVz²). The spatial recurrence has decay factors exp((±β−x)/N) on the two sides. Summing the images at multiples of N gives ring return function R sinh x/(cosh x−C). The survival expansion in Section 1 gives 1/(1−p+pR) for either return function, and t=pR/(1−p). Hence

    1/[(1−p)Δ]=A/B,   A=(1+1/t)(cosh x−C+t sinh x),   B=C−exp(−x).

**Theorem 2.** For β>0 put u=β/N. The supremum occurs at indefinite waiting exactly when

    (1+N tanh(u)/H)² ≥ (1+W sinh²u)/(N sinh u cosh u).              (1)

Otherwise, including zero drift, there is one finite optimum solving A′B−AB′=0.

Indeed B is positive and strictly concave. In A the term t sinh x is convex because sinh x/sinh(x/N) is a sum of exponentials with exponents (N−1−2j)x/N for 0≤j<N. The remaining multiplier is a positive combination of cosh(x/N) and a constant. With v=x/N and a=W cosh(β/N)/(1−W), f=1/t is proportional to sinh v/(cosh v+a). It has f′>0 and f″/f′≥−2/N. Thus ((cosh x−C)f)″>0 since sinh x>cosh x−C. The other two terms cosh x−C and sinh x give A″>0. Consequently A′B−AB′ increases strictly. It becomes positive since A/B diverges at infinity. At zero drift A tends to H and B to zero at the left end. For positive drift use

    A/B=1+t+(2+t+1/t)(cosh x−C)/B.

The last quotient has derivative one at β. The endpoint condition is (1+1/t)²≥−t′/t there, giving (1).

At W=1/3, H=1, β=0, N=243, p=2/731 the first signal is 2p/3^243. At the optimum z lies between 0.99999814325934 and 0.99999814325935. The mean time is about 538577.18 ticks and the contrast lies between 0.22709947665366 and 0.22709947665367. Changing to β=1/4 retains a finite optimum. At β=1/2 or 1 waiting indefinitely gives the supremum.

In the zero-drift diffusion limit the reciprocal contrast is 1+H/x+(x+H)²(exp x−1)/(2Hx). Put x=H^(2/3)y, subtract one and divide by H^(1/3). The result tends locally uniformly to 1/y+y²/2 and is bounded below by that expression. Its minimum approaches 3/2 at y→1. Thus for weak traps x_opt∼H^(2/3) and the mean time in diffusion units grows on scale H^(−4/3).

## 3. A fixed time changes the switch

For continuous time U,V now denote positive rates per second. Kill at rate κ>0 while at zero. Write a=√(UV), r=|log(U/V)|/2, C=cosh(Nr), k=κ/(2a), and measure time t in units of 1/(2a) seconds. Set γ=cosh r−1. Use Δ(C,t) for the difference of physical survival probabilities.

Lift the ring populations periodically, multiply the population at j by (V/U)^(j/2), average at j and −j, and multiply by exp(γt). Denote the folded ring and line populations by b_j and l_j. Both start with unit mass at zero on sites 0 through N−1. Their equations in the interior are

    u′_j=(u_{j−1}+u_{j+1})/2−u_j,     u′₀=u₁−(1+k)u₀.

The ring closes with b_N=C b₀. The measured derivative is

    D(C,t)=∂_t Δ=k exp(−γt)(b₀−l₀).                              (2)

**Theorem 3.** At C≥C*=1+Nk the continuous contrast increases to its limiting value. For C<C* it eventually decreases strictly and has a finite positive maximum.

Divide the line populations by h_j=1+kj. The transformed generator has zero row sums and nearest-neighbor positive rates, so a decreasing initial profile stays decreasing. For example, the adjacent differences satisfy a system with nonnegative off-diagonal entries. Hence l_N≤h_N l₀, strictly at positive times by propagation from the first difference. If C≥h_N the line restriction is a subsolution for the ring. Strict propagation to zero gives (2) positive. For C<h_N the finite folded generator maps h to a nonpositive vector with strict inequality at the last row. Irreducibility gives strictly negative spectral bound. The normalized line return decays subexponentially, by restricting excursions to arbitrarily long finite intervals with top interior eigenvalue cos(π/(m+1))−1. Thus b₀<l₀ eventually. The initial winding contribution is positive.

In discrete time revert to probabilities and set a=√(UV), α₀=W+2a and k=α₀p/[2a(1−p)]. Divide the folded populations by α₀^n in place of the exponential adjustment. The interior update has weights (a,W,a)/α₀ and row zero uses (1−p)(W,2a)/α₀. The contrast increment at tick n is pα₀^n(b₀−l₀)/(1−p). For W≥a, division by h makes adjacent transition rows stochastically ordered. In the interior the required inequality is a(h_{j+1}/h_j+h_j/h_{j+1})≤α₀, using 1≤h_{j+1}/h_j≤2 for j≥1. At zero it is (1−p)W≥a/(1+k), following from (1−p)(1+k)=1+pW/(2a). Hence the contrast is nondecreasing for C≥1+Nk. For C<1+Nk the spectral comparison gives eventual strict decrease for every W>0. Its line lower bound uses the restricted rate (W+2a cos(π/(m+1)))/α₀. This differs from the geometric criterion (1).

## 4. A single maximum from a real-root condition

Let T_j and U_j denote Chebyshev polynomials of the first and second kinds, respectively. Define

    S(z)=U_{N−1}(z),      P(z)=T_N(z)+k S(z).

**Theorem 4.** In the continuous model with 1≤C<1+Nk, if P(z)−C has only real roots including multiplicities, the contrast rises strictly to one positive maximum and falls strictly thereafter. This includes every 1≤C≤√(1+k²).

First consider the folded line semigroup K(t). Every ordered two-by-two minor is positive at t>0. To see this, evolve two columns and differentiate their minors at row pairs i<j. The resulting bounded linear system on ordered pairs has nonnegative off-diagonal entries. Each row moves by at most one, a coincident pair contributes zero and no move reverses order. Initially the minors for ordered columns are nonnegative. Shift the diagonal by a sufficiently large constant and use the exponential series. Connectivity of the ordered pairs gives strict positivity. Expanding K(t)K(s)e₀ in columns of K(t) now shows l_N(t+s)/l₀(t+s)>l_N(t)/l₀(t) for s,t>0. Thus f=C l₀−l_N starts positive and can change sign only once, to negative.

Put d_j=b_j−l_j on the first N sites. At the boundary d_N=C d₀+f. With Laplace variable s and z=1+s the zero initial differences give

    d̂₁=(z+k)d̂₀,       d̂_{j+1}=2z d̂_j−d̂_{j−1},
    d̂₀=f̂/[P(z)−C].                                                (3)

If all roots z_i are real, the transfer in (3) is a positive constant times successive convolutions with exp((z_i−1)t) on positive time. Each convolution is an exponential times a running integral of the positively weighted input. Such an integral rises while its input is positive and then decreases while it is negative. It preserves the single-change property, with a strict crossing if one occurs. The eventual negative sign follows from Theorem 3. Equation (2) completes the proof under the root hypothesis.

For the explicit band write z=cos θ and φ=arctan k. At Nθ=2πj+φ in (0,Nπ), P≥cos φ+k sin φ=√(1+k²). At odd multiples of π strictly inside the same range P=−1. Begin at z=1 with P=1+Nk. For even N=2m use m negative samples alternating with m−1 interior high samples, followed by the positive sign at −∞. For odd N=2m+1 use m negative and m high samples followed by the negative sign at −∞. The alternation accounts for all N roots under strict inequality. Continuity of the roots as a multiset covers equality.

### A discrete single-peak region

In the discrete model assume W≥2a and put u=W/(2a), g=p/(1−p). Suppose

    C≤√(1+g²(u²−1)),     and additionally C≤T_N(u) for even N.

Then after the initial zero contrast through N−1 the contrast rises to a single maximum, allowing a tie at two adjacent ticks, then falls strictly.

The folded line step matrix has nonnegative ordered minors of size two. The potentially negative terms require adjacent rows and the same adjacent columns, with determinants before normalization W²−a² in the interior and (1−p)(W²−2a²) at zero. Products preserve these signs by determinant expansion. The ratio l_N/l₀ is nondecreasing and increases strictly from first reachability. Indeed the minor from rows (0,N) to columns (0,1) at m≥N−1 steps is positive by holding the first site and moving the second toward 1, then holding both.

With generating variable x set z=α₀/(2ax)−u. Row zero now gives d₁=[(1+g)z+gu]d₀ in generating functions. The denominator becomes T_N(z)+g(z+u)U_{N−1}(z)−C. For u>1 the inequality (u+cos θ)/sin θ≥√(u²−1) permits the preceding alternating-sign argument with φ=arctan(g√(u²−1)). End the test at z=−u where the value is (−1)^N T_N(u)−C. All roots lie on the real axis at or above −u. The case u=1,C=1 follows by taking a limit. The transfer is therefore a positive multiple of x^N times geometric filters (1−λ_i x)^−1 with λ_i=2a(z_i+u)/α₀≥0. A positive λ_i gives a weighted partial sum and a zero one gives the identity. The one-change property passes through these filters. Since C<1+Ng(1+u), eventual decrease is strict.

## 5. The late optimum and a vanishing trap

Return to continuous time. For s>0 write z=1+s. Solving the line recurrence with the decaying root exp(−arcosh z), and the ring recurrence with its closing boundary, gives the origin transforms

    l̂₀=1/[√(s(s+2))+k],        b̂₀=S(z)/[P(z)−C].

Near the switch parameterize C=P(1−δ) with δ>0 small. Here P′(1)=N²+kN(N²−1)/3>0. Put A=S(1−δ)/P′(1−δ) and c=1/(√(2π)k²). At fixed k the principal pole gives b₀=exp(−δt)(A+O(exp(−ηt))) for some η>0. At δ=0 the folded generator has a simple leading eigenvalue and a strict gap by positivity. These persist locally and the residue follows from the transform.

The line expression is a positive mixture of exponentials exp(−xt) with density √(x(2−x))/[π(k²+x(2−x))] on 0<x<2 and an atom of mass k/√(1+k²) at 1+√(1+k²). The density is minus the upper boundary imaginary part divided by π across the resolvent cut. The atom is the residue of the real pole. Expansion at zero gives

    l₀=c t^(−3/2)[1−(3/2)(1/4+2/k²)/t+O(t^−2)],
    −l₀′/l₀=3/(2t)+O(t^−2).

**Theorem 5.** At fixed N,k and sufficiently small δ>0 there is a unique maximum. Let t₀ be the larger solution of δt₀=(3/2)log t₀+log(A/c). Then

    t⋆=t₀+O(1/log(1/δ)),
    Δ(t⋆)−Δ(∞) ∼ k c exp(−γt₀)t₀^(−3/2) δ/γ².                    (4)

On a fixed early interval the forcing remains positive near the switch by the strict line comparison and continuity. At large fixed T through 3/δ, the ring term stays uniformly positive while the line tail can be made small by increasing T. Beyond 3/δ the log ratio b₀/l₀ decreases strictly by the derivative bounds. Its unique crossing satisfies the scalar equation up to O(1/t⋆), whose error in time is O(1/(δt⋆)). Finally integrate (2) from the maximum to infinity. After removing the common exponential factor, the line integral is l₀(t⋆)/γ+O(l₀(t⋆)/t⋆) and the ring integral is b₀(t⋆)/(γ+δ) up to exponentially small terms. At equality this yields (4). The value of γ must be taken at the actual drift in the exponential.

The regime k↓0 has a second scale. The uniform estimate of Run 105 T3-32–34, for fixed N and 1≤C<1+Nk, uses

    P₀(v)=E[2u/(2u+v)],   u∼Gamma(shape 1/2,rate 1),
    L=log(A√(2π/δ)),       ρ=k²/δ.

The unique late solution y₀>3 to y₀=L+(1/2)log y₀−log P₀(ρy₀) gives |t⋆−y₀/δ|=O(1/y₀) with a single positive peak for sufficiently small k. Since P₀(0)=1 and vP₀(v)→1, the residual after subtracting L+(1/2)log L from δt⋆ tends to −log P₀(v) when ρL→v<∞. If ρL→∞ put J=L+log ρ. Then δt⋆=J+(3/2)log J+o(1). The transition occurs at δ of order k² log(1/k). Thus a fixed-k expansion alone cannot extrapolate uniformly to a weak trap.

### Uniformity of the peak calculation

For fixed N, the implicit equation P(1−δ)=C gives 0<δ=O(k) throughout the specified drift range since P′(1) tends to N². The residue A tends to 1/N. At (k,C)=(0,1) the folded ring generator is an irreducible finite Markov generator. Its simple eigenvalue zero and strictly separated remaining spectrum give the uniform expansion for b₀ and its derivative. For instance one can enclose the remaining spectrum in a fixed contour strictly in the left half-plane and bound the resolvent there by continuity.

Approximate the continuous part of the line measure by the density √(2x)/[π(k²+2x)] on the positive half-line. Substitution u=tx gives the Laplace integral

    m(t)=P₀(k²t)/√(2πt).

For 0<x≤1 the ratio of exact to approximate densities lies between √(1−x/2) and its reciprocal, within x of one. Under the normalized approximate integral the density of u is an increasing reweighting of Gamma(1/2,1) and a decreasing reweighting of Gamma(3/2,1). Thus its first moment lies between 1/2 and 3/2 and its second moment is at most 15/4. This follows by taking covariance of a monotone weight with each increasing moment function. The portions above x=1 contribute exponentially little relative to m(t), since the true measure for k≤1 has mass one on [0,3], the approximate density is bounded by 1/√(2πx), and integrating over 1/2≤u≤1 gives m(t)≫t^(−3/2) uniformly for t≥2. Applying the density comparison to mass and first moment now gives

    l₀(t)/m(t)=1+O(1/t),
    −t l₀′(t)/l₀(t)=−t m′(t)/m(t)+O(1/t),    1/2≤−t m′(t)/m(t)≤3/2.

To verify the sign on [0,T] for any large fixed T, at k=0 and C=1 the line value l₀ strictly exceeds l_N throughout, by the adjacent differences argument of §3 including time zero. Continuity on the compact interval keeps C l₀−l_N positive for small k. Propagation gives b₀>l₀ for t>0 there. From T to 3/δ the uniform spectral expansion bounds b₀ below by exp(−3)/(2N) after increasing T and decreasing k. The decreasing line term is smaller by the uniform estimate. For t≥3/δ the log derivative of b₀/l₀ is at most −δ+1.6/t+O(exp(−ηt)), strictly negative for small k. This proves uniqueness.

In the variable y=δt the scalar residual is −log[A exp(−y)/m(y/δ)]. It starts negative at y=3 for small k, and its derivative is at least 1−3/(2y)≥1/2. Replacing the two leading terms by the true masses changes the residual by O(1/t). At the crossing the mean value theorem gives |δt⋆−y₀|=O(1/t⋆), proving the uniform absolute timing estimate.

### Four approaches to a weak trap

For N=6 and k=10^(−m), the retained calculations give δt⋆ rounded to six decimals. The first two paths have ρL→0, the third has ρL→log 10 and the fourth has ρL→∞.

| m | δ=k/12 | δ=m²k² | δ=mk² | δ=k³ |
|---|---:|---:|---:|---:|
| 9 | 11.973070 | 19.713370 | 21.823547 | 56.999918 |
| 18 | 22.653045 | 39.941896 | 42.518117 | 109.791381 |
| 36 | 43.704894 | 80.933792 | 83.950621 | 214.411684 |

Run 105 T3-34 uses 12m+120 trits and certifies opposing signs after a 6/t allowance in the log equation. At small v the calculation expands the incomplete Gaussian integral for P₀. At large v it integrates the finite geometric expansion of 2u/(2u+v), bounding the error by the next moment. The large-v bound works even where the infinite moment series diverges.

## 6. Finitely many possible exceptions at fixed size and trap

**Theorem 6.** Fix N≥6 and k>0. Outside a finite set of drift parameters 1≤C<1+Nk the maximum is unique with strictly negative second derivative. On each remaining open interval its time is real analytic and strictly increasing in C.

The ring term b₀(C,t) is strictly increasing in C at positive t. Differentiating its semigroup inserts a positive last-row, first-column entry between two positive propagators. At any zero of D in (2), D_C>0 since the term from differentiating the exponential vanishes there. Analyticity extends through C=1 by the locally analytic inverse of T_N at 1. Let t₁ be the unique crossing at C=1 from Theorem 4. All positive stationary points are parametrized by one analytic curve C=c(t) for t≥t₁. Indeed b₀−l₀ is strictly increasing in C and positive at C*. At t>t₁ it is negative at C=1. For every smaller fixed C<C* it eventually becomes negative, so c(t)→C*. Theorem 5 gives c′>0 for sufficiently large t. On the remaining compact interval c′ has finitely many zeros. At a regular maximum c′=−D_t/D_C>0.

To exclude a whole interval of equal stationary values write V(t)=Δ(c(t),t) and G(t)=Δ_C(c(t),t). Then V′=Gc′. The plane curve (c,G) has nonzero tangent everywhere since G′=D_C>0 when c′=0. If two regular inverse branches of c gave identical stationary values on an interval, differentiation in C would give identical G there too. Use analytic arc length s from t₁. Coincident arcs of a unit-speed curve have parameters related by translation or reflection. The equality extends analytically over the common parameter interval. For a positive translation, letting s decrease to zero gives a second point with C=1, impossible. For reflection the midpoint is interior and differentiation there forces a zero tangent.

There are finitely many monotone branches. At a finite endpoint t_e write c(t)−c(t_e)=(t−t_e)^m g(t) with analytic nonzero g there. Taking a real mth root of |g| gives an analytic coordinate in which inverse branches depend analytically on fractional powers of the drift displacement. A common multiple of the two powers rules out accumulation of ties at the endpoint by the same identity argument. Near C* only one branch exists. Removing the finite set of critical values and ties establishes the theorem.

This leaves open whether an actual global tie occurs outside the regions of established uniqueness. The sign pattern of D alone does not order all maxima globally. If two equal maxima occur at a<b, then for d>0 integration by parts gives

    ∫_[a,b] exp(−dt)D(C,t)dt
      = d∫_[a,b] exp(−dt)[Δ(C,t)−Δ(C,a)]dt ≤ 0.

The drift-dependent exponential favors the earlier endpoint in this comparison, while the change in b₀ contributes in the opposite direction. The analytic branch argument avoids assuming that either effect always dominates.

## 7. Six sites and the numerical controls

For N=6,k=1 the retained certificate T3-35–38 covers the entire subcritical region 1≤C<7, including nonreal modes. There is exactly one positive maximum. In the normalized time of Section 3 choose δ=0.0001 and C=(T₆+U₅)(1−δ). The maximum lies between 160235.2994 and 160235.2995. The original 54-trit interval evaluation gave opposite signs one unit away but contained zero near the center. The 72-trit calculation resolves the pair of signs.

The certificate expands the derivative as exp(−(γ+2)t) times an exponential generating function in 2t for the differences of ring and line origin coefficients. These are the return entries of powers of the folded generators shifted by twice the identity and divided by two. They vanish below six and the ring coefficient increases strictly with C thereafter. For indices 6 through 78 the difference is positive even at C=1. For each m from 79 to 4096 a rational separator j_m/3^20 gives positive difference at m and negative at m+1. Monotonicity makes the implication uniform over the drift interval. The earlier search starting at six stopped because both signs were positive at the left endpoint. The tail argument of T3-38 uses a positive eigenvector transform and a six-step contraction factor at most 1−15/256. Together these give a single coefficient sign change, hence one positive zero of the series by dividing by the power at the sign change and comparing the increasing and decreasing terms.

The much later optimum at δ=10^−9 occurs near 34441030564.23 normalized time units. The excess above the limiting contrast lies in [1.7502278323218,1.7502278326755] times 10^(−1464518700). The calculation propagates timing and spectral errors into the mantissa. A resolved time can therefore coexist with an extremely small improvement in survival probability.

For a discrete check on nine sites with U=V=W=1/3 and p=2/29, the largest observed contrast through tick 700 was at 425, between 0.333191709755 and 0.333191709756. For jump weights 10,9,10 normalized by their sum and p=1/10, the maximum through tick 450 was at 363. Neither scan bounds later times. Two preliminary line-limit columns were superseded. For probabilities proportional to u,v,w with u>v and p=h/d the denominator increment is p(R(1)−1)=(2v+w)h/((u−v)d). The earlier calculations omitted the hold contribution or used trap odds in place of p. The exact finite propagations were independent of that column.

## Appendix. Two spectral measurements

### A reversal in the scaled principal rate

For an unbiased continuous ring with rate r per neighbor and removal rg/N at zero, let L_N be the late negative log survival slope divided by r/N². The positive eigenvector cos((j−N/2)x/N) gives

    g=2N sin(x/N) tan(x/2),     L_N=4N² sin²(x/(2N)),    0<x<π.

The trap row yields the first equation. The positive eigenvector has nonzero weight in survival from any nonzero nonnegative initial population. For the unit circle the corresponding pair is g=2x tan(x/2), L_∞=x².

Set y=√L_N and u_N=asin(y/(2N)). The inverse function is G_N(y)=2y cos u_N tan(Nu_N) up to Y_N=2N sin(π/(2N)), with G_∞=2y tan(y/2). Differentiation gives

    yG′_N/G_N=2+y²/G_N+(G_N/4−1)sec²u_N.

For N<M≤∞ the difference D=G_N−G_M starts negative by the fourth-order coefficient (1−1/N²)/12 and ends positive since Y_N<Y_M. Its differential equation is

    yD′=[2+((G_N+G_M)/4−1)sec²u_N]D
         +G_M(G_M/4−1)(sec²u_N−sec²u_M).

A positive integrating factor makes the difference decrease up to G_M=4 and increase beyond. Thus there is exactly one crossing at a strength above four. Inverting, the smaller ring has the larger scaled rate before the crossing and the smaller rate afterward.

### A power-of-three ring

Take N=3^a≥9 and three equiprobable moves. For arrival loss p=h/d in lowest terms with 3∤d the limiting one-step survival ratio λ satisfies

    3N²(1−λ)=L_N(3Nλp/(1−p)).

Indeed the step matrix is (I−pE)(I+adjacency)/3 with E the origin projection. Multiplication of its positive eigenvector equation by (I−pE)^−1 gives the continuous trap equation. For p∼G/N the e-folding time is asymptotic to 3N²/L_∞(3G).

Let m=(N−1)/2. When 3 divides h exactly once, the algebraic degree of λ over the rationals is m. To verify this, restrict the unnormalized step matrix to reflection-even vectors. Its free part has diagonal one except for a final two, upper diagonal one except for a first two and lower diagonal one. Multiply row zero by 1−p. The block has a simple zero by similarity to a symmetric matrix and unchanged rank. Let H_p be its characteristic polynomial divided by z. If F is the full unfiltered characteristic polynomial, the filtered one is (1−p)F+pzF′/N by translation equality of principal cofactors. The odd block is unchanged. The double zero of F gives H_p(0)=H₀(0)(1−p+2p/N). Expanding F=2[T_N((z−1)/2)−1] at zero gives leading term −N²z²/3. The even nonzero spectrum adds 3 to the odd spectrum, so |H₀(0)|=N.

The free matrix modulo three is S^−1(S−I)² for cyclic shift S with (S−I)^N=0. Filtering preserves this reduction when 3 divides h. Hence dH_p reduces to d z^m while its constant has magnitude N(d−h)+2h, divisible by three exactly once under the stated assumption. Eisenstein gives the degree. An eventual rational recurrence for survival must vanish at λ by the leading exponential, and the image of the even block gives order m. At N=9,p=3/28 the polynomial in z=3λ is 28z⁴−165z³+243z²+78z−231.

More generally the coefficient valuation calculation of T3-8 uses b=v₃(h)≥1. The lower convex boundary begins at (0,v₃(N(d−h)+2h)) and continues through ((3^j−1)/2,a−j) for j=max(1,a−b+1),…,a. The free factors arise from the orders of the roots of unity. Filtering changes coefficients by multiples of 3^b and the constant by the explicit amount above. At N=243,h=27,d=Nh+1 the vertices are (0,3),(13,2),(40,1),(121,0). This distinguishes spectral structure within a common leading diffusion scale.

## Sources and replay

The full historical derivations and finite checks are in `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/REPORT.md` relative to Run 109 `peers/THREE`. In that directory `RESULTS_INDEX.md` T3-1–38,81,84 gives each input, script, output and native return. The real-root criteria and finite-exception argument are in Run 109 `guide.md` records 28–31.

- For short-time recovery and geometric timing use `alias.py`, `timing.py`, `bias.py` and the corresponding logs.
- For discrete contrast compare `fixed.py`, `corrected.py` and `final_fixed.py` with their logs. The last supersedes the limiting comparisons.
- For the late optimum and six-site checks use `weak.py`, `weak.log`, `late.py`, `refined.py`, `separate.py`, `certify.py`, `late.log`, `refined.log`, `early.log`, `separators.log` and `certified.log`. The interval and tail bounds are in T3-23–38.
- For the spectral comparisons see T3-1–9,81, `even.py`, `even.log`, `polygon.py` and `polygon.log`. The separate finite-particle design problem is treated in C7.


<a id="three-c7"></a>

# Ring experiments with a finite particle budget

Sean Brady  
26 December 2026

## Abstract

A particle starts at the only trap on a ring of unknown integer size. A measurement records whether the particle is still present at an independently randomized observation time. If the trap strength is unknown within a factor of two, a pilot measurement followed by a size-dependent setting saves particles. For the unbiased walk in the weak-trap limit, preselecting all rates requires between 6.17% and 6.30% more particles at the same limiting worst-case error. The corresponding design problem with bounded errors in log odds needs only two settings. We derive the difference between these experiments, give the limiting decision rules and describe the change in optimal sampling scale as calibration improves.

## 1. What is observed

Use time units in which the continuous jump rates are exp(±b)/2 with known b≥0. The particle starts at zero on N sites and dies at rate k>0 while at zero. Choose q>b and draw an independent exponential readout time of rate cosh q−cosh b. Keep the chosen setting and the bit indicating survival. The elapsed time and the death time are discarded. Each particle starts afresh. The rate k is common to all trials.

Let S denote the survival probability and define the adjusted log odds

    Z(q)=log[(1/S−1)sinh q]=log k+log R_N(q),
    R_N(q)=sinh(Nq)/[cosh(Nq)−cosh(Nb)].                          (1)

Indeed the free line resolvent at the origin is 1/sinh q. The two spatial factors are exp(−q±b), so summing images at multiples of N gives the free ring value G=R_N(q)/sinh q. The single-site loss changes the resolvent to G/(1+kG) by the resolvent identity. Multiplying by k gives the transformed absorption density kG/(1+kG), the probability of death before readout. This yields (1). Reversing the bias leaves every reading unchanged.

At zero bias R_N(q)=coth(Nq/2). Then exp(Z(2q)−Z(q))=cosh(Nq)/(1+cosh(Nq)). This determines N directly and either reading determines k. A single setting permits k to compensate for any proposed size.

## 2. A deterministic calibration bound

For this section suppose the readings themselves are supplied with independent absolute error bounds ε in log odds. Allow any settings in [l,h], b<l<h, and candidate sizes n,…,M+1 for n≥3. Define

    F_j=log R_j(l)−log R_j(h),        G_j=F_j−F_{j+1}.

**Theorem 1.** Uniform identification for arbitrary k>0 is possible exactly when ε<min(G_n,G_M)/4. Two endpoint readings attain the bound. Adaptive measurements cannot increase it.

For i<j the negative derivative of log(R_i/R_j) in q is

    H(q)−[H((q−b)/2)+H((q+b)/2)]/2,     H(x)=j coth(jx)−i coth(ix).

The expression follows by factoring cosh(Nq)−cosh(Nb) into two hyperbolic sines. The function H increases since x/sinh x decreases. Thus adjacent gaps are positive. Endpoint differencing eliminates log k with error at most 2ε. Conversely shift the two log strengths at a closest adjacent pair so that the endpoint differences are opposites. The curves then differ by at most half the gap everywhere. Their pointwise midpoint is an admissible transcript for either source at one quarter of the gap, even when choices depend on earlier replies.

To locate the smallest gap, continue F to positive real sizes and write

    K(t)=[t/(2 sinh(t/2))]²,
    w(s)=1_[l−b,h−b](s)+1_[l+b,h+b](s)−1_[2l,2h](s).

Differentiation gives x²(−F″(x))=x∫w(s)K′(xs)ds. The weight changes sign once from positive to negative, ignoring zero regions. For x₂>x₁ the ratio (−K′(x₂s))/(−K′(x₁s)) decreases strictly in s. Hence once the integral against −K′ becomes nonnegative it stays positive. Near zero −F″ tends to (h²−l²)/6, and for large x the smallest argument (l−b)x gives the opposite sign. Thus −F′ rises then falls. Its integral over [j,j+1] is unimodal, so the minimum occurs at an endpoint.

For the ratio assertion define E_f=u f′/f and g=u coth u−1. The series g=u²/3−u⁴/45+O(u⁶) gives E_g′<0 initially. If a first zero occurred at a, then g″=2g/sinh²u would give E_{g″}=E_g−2u coth u strictly decreasing through a. Integration preserves strict decrease here. For H(u)=∫₀ᵘ f(v)dv, integration by parts gives E_H=1+∫₀ᵘ E_f(v)f(v)dv/H(u), whose derivative is negative if the endpoint value is below its weighted average. Apply this twice to contradict the proposed zero. Now E_K(t)=−2g(t/2) and −K′=2Kg(t/2)/t, so E_{−K′} decreases as required.

As l decreases to b and h tends to infinity the supremal radius becomes log(1+1/M)/4. A restriction to q and 2q gives a different optimum. With b=0 put f(x)=log(cosh x/(1+cosh x)). The gap becomes f((j+1)q)−f(jq). Its derivative kernel f′(x)=tanh(x/2)/cosh x has strictly concave logarithm. Each gap has one maximum since x f″/f′=x/sinh x−x tanh x decreases. For fixed n and large M the rising small-size gap balances the falling large-size gap. Expanding the former at zero and the latter at infinity gives Mq∼W₀(8M/(2n+1)) and ε_opt∼(2n+1)q²/16, with W₀ the positive inverse of w exp w.

## 3. Paying for each particle

From here take b=0 and N∈{3,…,M+1}, M≥6. The unknown k lies in [K,K exp η] with K>0 and 0≤η≤log 2. For target worst-case error 0<α≤1/4, write

    d=KM,      λ=max(0,1−η/log(1+1/M)).

**Theorem 2.** Up to universal constant factors the required number of particles is

    M² log(1/α) × d              if d≥1,
    M² log(1/α) / (d+λ²)         if d≤1.                          (2)

With factor-two uncertainty this is comparable to (KM³+M/K)log(1/α). The minimum order is attained with K of order 1/M. A fully calibrated weak trap still allows order M² particles at fixed confidence. The budget counts particles and assigns no cost to waiting.

### Lower bound with adaptive rates

The death log odds at size j are z_j=log k+log coth(jq/2)−log sinh q. Let V=exp z/(1+exp z)² be the variance. A logit change u of magnitude at most two costs at most exp(2)Vu²/2 in relative entropy by differentiating log(1+exp z) twice and using |(log V)′|≤1.

Compare M and M+1. For d≥1 take k=K in both. With x=Mq the logit separation is at most x/(M sinh x), by integrating q/sinh(tq) from M to M+1. Also V≤sinh q/K≤sinh x/d. Each sample costs O(1/(dM²)) in relative entropy. For d≤1 give the larger ring strength K exp(min(η,log(1+1/M))). Subtracting the same integral from ∫dt/t bounds the separation by a constant times [λ+min(x²,1)]/M. Here V≲min(1,d(1+1/x)/x). The resulting bound is O((λ²+d)/M²).

Conditional divergences add along a transcript since the same past selects the same query rule. Grouping the outcomes by the decision on the smaller ring gives divergence at least (1−2α)log((1−α)/α). This yields both lower bounds.

### Achievable schedules

For death probability p use angle arcsin √p, whose logit derivative is √V/2. A logit difference at least a≤1 in magnitude separates angles by at least exp(−1/2)a√V/2, integrating the first a units from the true value. The empirical angle from R bits has error at least u with probability at most 2exp(−Ru²), by the binomial exponential bound and the affinity cos u.

For dyadic s from two through the largest power of two at most M+1 use q=1/s and 2/s. At j∈[s,2s] the adjusted difference f(j/s) separates any other size by at least c/s because f′ is positive on [1/2,5/2]. At least one logit differs by c/(2s) regardless of the alternative trap. Both true variances are comparable to Ks/(1+Ks)². Allocate at each setting

    ⌈C₀(s/K+Ks³) log(C₁M/(αs))⌉

particles. Accept a size if some allowed k fits every confidence interval. Failure allocations proportional to αs/M suffice. At the true scale all wrong sizes are excluded by angle separation. Summing the geometric costs gives the factor-two bound. If λ²>d with d<1 use q=√d/(4M) alone. Neighboring logit intervals are separated by at least (λ/2)log(1+1/j). The odds are comparable to M/j, giving angle margin at least a constant times λ/M. This completes (2).

### How many settings?

At fixed confidence with d≤1 and η=log 2, a fixed menu attaining order M/K particles needs order log log M settings. For adjacent sizes j,j+1 compare k=K and K(1+1/j). Per-sample divergence is bounded by a constant times (K/j)min(x²,1/x), x=jq. A menu must therefore meet [u/2−O(1),2u+O(1)] in v=log(Mq) for each u=log(M/j). Choosing u in geometric progression of ratio five gives the lower bound.

For sufficiency pair 1/M with exp(v)/M for v=1,3/2,(3/2)²,… capped at log M. The first pair covers u up to 1.2 and later pairs cover [0.8v,1.2v]. The size derivative magnitude of the adjusted difference at t is [J(t/M)−J(t exp(v)/M)]/t, where J(x)=x/sinh x. For t within one step of j this is bounded below by a constant times min((j exp(v)/M)²,1)/j. The variance calculation then bounds the particle cost before the confidence factor by a constant times

    j² max(1,exp(4(u−v))) [1+d exp u+exp(v)/d].

Relative to M²/d this is O(exp(−0.4v)) on the specified later intervals. Allocating failure probabilities proportional to α exp(−0.2v) makes the sum finite at the required order.

## 4. Two optimal observation scales

Let M tend to infinity, d=KM tend to zero and nd/M² tend to B∈(0,∞), with n particles. Put

    J(x)=x/sinh x,    F(x)=coth(x/2)[1−J(x)]²/x.

The unique maximum occurs at x⋆=3.7579518667… satisfying

    x²(2 cosh x+1)−2x sinh x−sinh²x=0.

Differentiation gives the sign of F′ as the sign of the left side. Its coefficient at x^(2j) for j≥2 is [8j(j−1)−2^(2j−1)]/(2j)!, positive at 2 and 3 and negative thereafter. Earlier coefficients vanish. Division by x⁶ gives a strictly decreasing function crossing zero once.

Consider calibration width η=(1−c√d)log(1+1/M) for fixed c≥0. Write I⋆=F(x⋆) and S=max(c²/4,I⋆). The optimal limiting minimax probability of a wrong size, including adaptive choices, is

    Φ(−√(BS)/2),                                                   (3)

where Φ is the standard normal distribution function. The switch occurs at c⋆=2√I⋆=0.8707722127…. The two settings are q_s=√(2d)/M and q_f=x⋆/M. Their mean times are asymptotic to M²/d and 2M²/x⋆².

To derive the upper limit on information take the two sources (M,K) and (M+1,K exp η). Their logit difference is log(1+1/M)[1−c√d−R], where R is the average of J(tq) on [M,M+1] under normalized dt/t. For a bit with variance V and logit displacement D write I=VD². At fixed positive x=Mq the scaled information M²I/d tends to F(x). As x→∞ the bound V/d≤coth(x/2)/x makes the contribution vanish. As x→0 we have 1−R=O(x²) and √(V/d)(1−R)=O(x). The remaining contribution is at most c²/4, attained by the slow setting where odds tend to one. The same comparison applies to the squared chord between the two unit vectors (√p,√(1−p)) multiplied by 4M²/d, since a small logit shift changes the angle by √V D/2 to first order.

For the adaptive lower bound let I_max denote the largest single-bit information for this pair. Under the first source each bit Y has log likelihood increment D(Y−p)−I/2+O(I/M). Supplement the experiment at each step by an independent unit-variance normal observation with mean zero under the first source and √(I_max−I) under the second. This makes the conditional score variance exactly I_max. The total conditional absolute third moments are O(n(I_max/M+I_max^(3/2)))=o(1). Iterating the conditional characteristic function expansion therefore gives a normal limit of variance BS and mean −BS/2 for the log ratio. The equal-prior error is half the expectation of the minimum of one and the likelihood ratio. Its limit is (3), a lower bound even with the extra observations.

For attainment use ⌈n√d⌉ preliminary slow particles. Keep every size with some allowable trap whose angle lies within d^(1/8)/M of the measured angle. The chance of excluding the truth vanishes. For i<j the slow logit separation is at least (1−O(d))log(j/i)−η with odds comparable to M/i at i. The angle comparison therefore permits ambiguity only at two adjacent sites with i/M→1. Their log trap values are within o(1/M) of the lower and upper endpoints. For c<c⋆ the remaining fast observations distinguish this pair by a midpoint threshold, with standardized separation tending to √(BI⋆). For c≥c⋆ use slow observations alone, separating the closest endpoints of the two logit ranges. The smallest limiting separation in standard deviation units is c√B/2. Binomial standardization gives (3). The setting schedule can be selected before the observations in both cases.

At d=1/M, M=300 and n=9M³, direct equal-prior binomial comparisons at the main setting gave errors about 0.257051 and 0.098605 for c=0 and c=2c⋆. These are two-source finite tests. The next regime allows many competing neighbors.

## 5. What a pilot saves under factor-two uncertainty

**Theorem 3.** For k∈[K,2K] in the preceding weak limit define

    V(μ,θ)=∫ F(θx)/θ dμ(x),      C_pass=sup_μ inf_{0<θ≤1} V(μ,θ),

where μ ranges over probability measures on positive settings x=Mq. Limiting minimax error is

    adaptive         2Φ(−√(B I⋆)/2),
    preselected      2Φ(−√(B C_pass)/2).                          (4)

Preselection includes randomized schedules independent of the outcomes. The two tails reflect competitors on both sides of an interior size.

### Lower bound

Take r consecutive sizes j+i near j/M→θ>0 and k_i=K(j+i)/j, choosing j so all sizes fit. For fixed r these strengths are allowed eventually. Their logit differences from i=0 are i h(q)(1+O_r(1/j)), where h(q)=[1−J(jq)]/j. Indeed the derivative of the compensated logit is [1−J(tq)]/t, and the logarithmic derivative of 1−J lies between zero and two. Uniformly over q the scaled information for one step is

    (M²/d)V₀ h(q)² = F(θ Mq)/θ+o(1).

Substitution suffices on compact positive settings. At both ends use the bound in Section 3 by a constant depending on θ times min((jq)²,1/(jq)).

For adaptive rates add normal shifts i√(I_max−I) as in Section 4. For a deterministic list retain its actual total information T. Along any subsequence with convergent total information, the joint log ratios under the base source are iZ−i²T/2+o_P(1) with a common centered normal limiting score of variance lim T. Replacing the exact logit shifts in the centered sum costs variance O_r(T/j²) and the higher terms cost O_r(T/j). The equal-prior normal error for r equally spaced means is 2(r−1)Φ(−√T/2)/r. Take θ=1 and then r large for the adaptive bound.

For randomized preselection condition on the list. The approximation is uniform by subsequence compactness of the bounded information totals. Convexity of Φ(−√T/2) bounds the average error from below using expected T. Pass to a weak limit of the expected empirical setting measures on the compactified positive axis. Endpoint mass gives zero information for each fixed θ. Choosing a fraction approaching the worst payoff and then r large gives the second lower bound.

### The pilot and final decoder

First screen sizes below εM with the dyadic tests of Section 3 and failure allocation ε. Their cost is O((εM/K+K(εM)³)log(1/ε)), a vanishing fraction as ε decreases after the limit. A feasible small size on the confidence event must be the truth. Otherwise work with θ=N/M bounded away from zero.

Use ⌈n√d⌉ observations at q_s and ⌈n√d⌉+⌈n/M⌉ at 1/M. Put ξ=k/K. Slow odds approach ξ/θ and the slow logit error is O_P(d^(1/4)/M). Fast odds at 1/M are of order d. The extra n/M particles ensure order M expected deaths even for arbitrarily small d. The ratio of the fast odds to the slow odds, divided by d, tends to

    θ coth(θ/2).

Its derivative is (sinh θ−θ)/(2 sinh²(θ/2))>0. Thus inversion consistently estimates θ on the screened range and the slow odds then estimate ξ. This step uses the two time scales to resolve the nuisance parameter. In a path experiment with exact spectral probes the choice of subsequent probes can also depend on earlier readings. For example, in the sparse spring setting of FOUR M4.20, with m≥3 altered links among n−1, one full measurement followed by at most m−2 chosen scalar readings suffices under the stated path assumptions. There the resource is a count of exact measurements. Here accuracy itself consumes independent particles.

Choose the adaptive main setting x=x⋆/estimated θ. This gives a mean observation time about 0.142N². For passive operation use a fixed finite mixture approximating the optimal payoff on ε≤θ≤1. Uniform continuity on that compact fraction range and the compactified setting axis permits this approximation.

Subtract the slow empirical logit from each main logit. The theoretical vector m(t) of differences at real size t eliminates k exactly. Its derivative at j is [J(jq_s)−J(jx_a/M)]/j at setting x_a. For mixture weights w_a the main empirical logit variances are asymptotic to

    1/[n_main w_a d ξ coth(θx_a/2)/x_a].

Conditionally on pilots the main counts are independent. Project onto m(t) by solving for a zero weighted inner product of observed minus predicted logits with the derivative at the pilot estimate. Use weights proportional to w_a times the pilot estimate of ξ coth(θx_a/2)/x_a. Clip to the size range and round. A half-step threshold has standardized mean displacement tending in magnitude to √(B ξ V(μ,θ))/2. This follows by the binomial central limit theorem and first-order expansion on the half step. The adaptive payoff is I⋆/θ, and the passive payoff is at least C_pass−ε on the retained range. The slow pilot error is negligible. Taking ε down to zero proves (4).

## 6. Enclosing the price of preselection

The retained rational certificates in Run 105 T3-66–69 give

    0.178339116045 ≤ C_pass ≤ 0.178542619229,
    0.189561061597093837 ≤ I⋆ ≤ 0.189561061597093838.

At equal target error, inverting (4) gives particle ratio I⋆/C_pass. Preselection therefore costs 6.17% to 6.30% more particles. At B=64 the adaptive limit is about 0.08158819 and the passive limit lies between 0.09099502 and 0.09117946. These comparisons hold at equal particle cost. The time spent waiting or changing settings is outside this objective.

The lower certificate uses 22 design atoms and the upper certificate 22 adverse fractions. With grid ratio q₀=129/128 use x_j=q₀^j for 0≤j≤3584 and θ_i=q₀^(−i) for 0≤i≤1536. Normalize the integer lists in `snapshot.json` separately. The design payoff exceeds 0.178434663580 at every grid fraction. The adverse average is below 0.178451562493 at every grid setting. Averaging against the adverse list bounds any design above by the largest adverse average over settings.

Here is how the grid bounds extend to the continua. For logarithmic differentiation E=z d/dz, set g=z coth z−1, r=1−J and a=Jg/r. Direct differentiation gives

    E log F=−J−1+2a,
    E² log F=Jg−2Jg²/r²+2J(g+1−J²)/r.

The power series inequality z² cosh z+z sinh z≤2 sinh²z gives 0<a≤2. For z≤3 use J>1/4 to bound Jg²/r² by 16. For z≥3 use J≤1/3, g≤z and z³/sinh z≤6. These give absolute first and second log derivative bounds 3 and 32. For any positive weighted sum Y of the payoffs, differentiating in log x or log(1/θ) therefore gives |Y′|≤4Y and |Y″|≤48Y. On a log interval of width h≤1/128 the interpolation error is at most 48 exp(4h)h²Y/8 at the evaluation point.

For t=q₀^(−1536) append settings 4·2^j/t of mass 2t/2^j for j≥0 to the lower certificate. Each θ≤t has an atom alone supplying payoff above 0.24 before normalization. Divide by 1+4t. In the upper certificate x<1 gives payoff at most 1/12 by the small-argument estimates and x>q₀^3584 gives at most 2q₀^(3072−3584)<1/20 on the adverse list. These bounds and interpolation give the stated enclosure.

The original restricted game discarded unused actions and cycled between extremes for 300 rounds. Retaining past actions reduced the gap but slowed exact fractional tableaux. Common-denominator integer updates supplied the round-57 witnesses before the search was interrupted after round 58. The inequalities above depend on the retained lists and the interval calculations.

## 7. Why the limiting passive design needs infinitely many settings

Every optimal probability μ on scaled rates x consists of isolated atoms bounded away from zero, with

    μ([X,∞)) = Θ(1/X)       as X→∞.                                (5)

Thus even though the total allocation above X vanishes, the optimal mean scaled rate is infinite. All positive moments below order one exist. These statements concern the limiting design. The finite schedules used to approach its value can each have finitely many settings.

**Existence and support.** Write H(θ,x)=F(θx)/θ. Compactify the x axis by adding zero and infinity, with zero payoff at each for fixed positive θ. The infimum over θ of continuous linear averages is upper semicontinuous on the compact space of probability measures. An optimizer exists and cannot charge either endpoint, since deleting such mass and renormalizing would increase its positive minimum.

To obtain an adverse distribution, impose the first m constraints of a dense list in (0,1]. Separate the compact convex set of achievable m-vectors from the open orthant strictly above the best minimum in all coordinates. The separating weights are nonnegative and normalize to a probability ν_m on the list. Its average at every x is at most the finite optimum. These optima decrease to C_pass by weak subsequential compactness of the designs, persistence of each imposed constraint and continuity in θ away from zero. Take a subsequential limit ν on [0,1]. At fixed finite x we can extend H to θ=0 by zero. No mass escapes there. Indeed the first constraint gives a uniform bound D on all finite optima, and x=4/t supplies H≥0.12/t on [t/2,t]. Dyadic summation bounds ν_m((0,t]) by 2Dt/0.12. Continuous cutoffs near zero give ν({0})=0.

Integration in either order now gives equality to C_pass on each opposing support, since the averages are continuous and their bounds have opposite directions. Both averages are real analytic on their positive axes. For the ν average use the double zero of F at zero. For the μ average, on compact subsets of the complex right half-plane the small-argument expansion and large-argument hyperbolic estimates bound the integrands uniformly in x, permitting integration of Cauchy's formula. The ν average tends to zero as x decreases to zero, while the μ average tends to zero as θ tends to infinity. Their level sets at C_pass are therefore isolated. Bounded x support would yield vanishing payoff as θ decreases to zero. Finite adverse support would yield vanishing payoff along the unbounded x support. This proves both supports are infinite, with adverse atoms accumulating only at zero.

**Tail size.** For X≥4, θ≥4/X and x≥2X we have F(θx)≤3F(θX)/4 since zF(z) exceeds 0.72 for z≥4 and is below 1.01 for z≥8. Replace the entire mass P on [2X,∞) by 3P/4 at X and add the dyadic tail of §6 with t=4/X. This costs 16/X in mass and protects the smaller θ. If P>64/X the total mass falls below one while the minimum is preserved, contradicting optimality after renormalization. Hence μ([Y,∞))≤128/Y for all Y>0.

At θ=1/Y, Y≥1, take R=10000. Below Y/R use F(z)≤z² and the truncated second moment bound ∫_{x≤Z}x²dμ≤256Z obtained by integrating the tail. Above RY use F(z)≤2/z. The two contributions are at most 256/R and 256/R². The enclosure in §6 leaves at least 0.15 in the intervening band. Since F<1, that band has mass at least 0.15/Y. Set Y=RX to finish (5). Exact optimal weights and atom locations remain open.

## 8. Calibration at an integer number of size steps

Write E_j(h) for the minimax probability of error from a unit-variance normal observation with possible means 0,h,…,(j−1)h. Set h=√(B I⋆). With η=A log(1+1/M) for fixed noninteger A>1 the adaptive limiting error is

    E_r(h),       r=1+floor(A).                                     (6)

For the lower bound take sizes j+i starting at j=M+2−r with trap rates K(j+i)/j for 0≤i<r. They fit since r−1<A. The supplemented normal experiment of §5 works for any fixed prior by weighting the likelihood ratios in the maximum. Taking the supremum over priors gives the minimax risk by separation of the closed convex risk set from the open box below a proposed risk level.

Conversely, the preliminary slow measurement in §4 confines any unresolved sizes to fractions θ bounded away from zero. For two surviving sizes the log rate difference agrees with the log size difference up to o(1/M), giving a span at most Aθ+o(1) sites. At each size the log rate uncertainty is o(1/M). For smallest surviving size i, probe at x⋆/i. Center the death count at its prediction for i and divide by its predicted standard deviation, using any retained rate at each size. Given the pilot, the standardized observation at size j has limiting variance one and mean displacement (j−i)h/√θ+o(1) by the log odds expansion. Multiply by min(1,√(i/M)) and restore the missing variance with independent normal noise. A nearly minimax rule for r labels suffices, assigning unused labels arbitrarily. Such rules can use finite interval partitions by truncating the tails and approximating the finitely many densities on a common partition. This justifies passing to the limit in the decision error.

For integer A=r≥2 there is room for a further candidate at first order. The narrowest r-step log range exceeds η by

    e=log[(M+1)/(M+1−r)]−η=r(r−1)/(2M²)+O(M⁻³).

When M√d→∞ the risk tends to E_{r+1}(h). Clipping the rates of the top r+1 sources to the permitted interval costs O(n/M⁴)=o(1) in transcript divergence. The pilot already gives the matching upper bound. When M√d→0 the risk tends to E_r(h). Allocate fraction M√d to the pilot, whose sample size then exceeds M⁴ by a diverging factor. An angle radius M⁻²(M√d)^(1/4) retains the truth with probability tending to one. At positive fractions this yields log odds precision o(M⁻²), resolving e since the slow correction is O(d/M).

For M√d→τ finite and positive let c₀=(r−1)/(2τ). For adaptive minimax error R_M we obtain

    max{E_r(h), E_{r+1}(√(B max{I⋆,c₀²/4}))}
        ≤ liminf R_M ≤ limsup R_M ≤ E_{r+1}(h).                      (7)

Indeed at j=M+1−r choose log rates log K+log((j+i)/j)−ie/r for 0≤i≤r. The common score coefficient becomes [1−J(jq)]/j−e/r. The remainder per step is O_r([1−J(jq)]/j²), negligible in accumulated squared score by §5. As je/(r√d)→c₀ the scale comparison in §4 yields the larger information in (7). Normal supplementation gives the second lower bound, and the shorter block gives the first. Thus E_{r+1}(h) is exact for c₀≤c⋆.

For any 0<a<1 a complementary upper bound is

    limsup R_M ≤ E_r(h√(1−a)) + Φ(−r c₀√(Ba)/4).

After localization, a surviving span of r steps must have θ→1. Use an independent fraction a at the slow setting to discard one extreme by a midpoint test between closest endpoint probabilities. Interior truths survive either decision. For extreme truths the log odds gap is at least e−O(d/M), with limiting bit variance 1/4. This gives the displayed normal tail. Use the remaining particles for the shorter block. At r=2, B=9, τ=1/20 and a=1/20 the limiting lower and upper bounds are respectively above 0.2568526235031 and below 0.2626094535492. The three-mean risk is at least 0.3424701646708 by equal priors. The transition thus occurs at finite τ. The exact risk in the remaining region c₀>c⋆ is open.

## Evidence and reproduction

Paths here are relative to the Run 109 THREE directory. Under `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/`, consult `REPORT.md` and `RESULTS_INDEX.md` T3-39 through T3-80, T3-82, T3-83 and T3-85. The deterministic and particle bounds lead into the normal comparisons T3-56 through T3-65. For the design enclosure T3-66 through T3-72 retain the sequence `game.py`, `retain.py`, `fast.py`, then `snapshot.py`, `snapshot.json` and `envelope.py`. The search history includes cycling and an interrupted calculation. Use the saved lists for the bound. The finite comparisons and tail integrals use `risks.py`, `risks.log`, `example.py`, `example.log`, `edge.py` and `edge.log`. Sections 7 and 8 use T3-73 through T3-80. The accompanying index preserves individual artifact lists and the unconditional pilot comparison M4.33 and the exact path design M4.20 in `../FOUR/REPORT.md`.


<a id="three-c8"></a>

# From a slow rotor to the disappearance of a second peak

Sean Brady  
26 December 2026

## Abstract

At fixed minimum speed a two-barrier rotor has either one or two settings of maximum transit time. An elliptic integral gives the exact switch and a sharp upper bound. The same transition belongs to a family of beta densities smoothed by powers (D+s²)^(−ν). Two peaks occur for some D>0 exactly when both shape parameters are below min(1,ν+1/2). With unequal shapes the weaker maximum and the intervening minimum disappear together at a unique width. For a Lorentzian profile and shapes 3/4 and 1/4 the critical half-width is 0.10494112587881022779… times half the band span. We derive the endpoint and crossover expansions and give interval calculations for 277 distinct mergers.

## 1. Starting point | A rotor at fixed minimum speed

A rotor with two adjustable barriers takes longest to turn at a symmetric setting when it runs fast. At low speed the longest delay occurs at either of two asymmetric settings. **The switch is exact and the settings have a closed formula** involving one universal number. The same number gives a sharp upper bound on delay.

## 2. Model and result

Let angular speed be Ω√(d+(sin²x−b)²), Ω>0 in radians per second, d>0, 0≤b≤1. This is conservative rotation with inertia J, potential −JΩ²(sin²x−b)²/2 and energy JΩ²d/2. Adjust b while keeping Ω and the minimum speed Ω√d fixed. The observable is the duration of a full turn, T=4I/Ω seconds, where I integrates the reciprocal dimensionless speed from 0 to π/2.

Write U=0.860436686125678269583292322410… and d⋆=((√(1+U²)−U)/2)²=0.052621391474496774434119259905… . Then

* d≥d⋆ gives a unique maximum at b=1/2.
* d<d⋆ gives exactly two maxima b=1/2 ± √(1/4−d−U√d).
* In all cases I ≤ G(U)d^(−1/4), G(U)=2.020808761430784554387598782485… . Equality holds precisely at the maximizing settings for d≤d⋆.

For example d=1/100 gives b(1−b)=0.01+U/10 at either optimum. The two choices exchange the roles of the two endpoints under a quarter turn. This predicts timing for the specified ideal speed law.

## 3. Reduction and uniqueness

Put e=d+b², a=−2b, f=e+1+a, h=e+a/2. The tangent substitution gives I=∫₀^∞ dt/√(e+2ht²+ft⁴). Rescale t=(e/f)^(1/4)y, then y=tan θ. The residual denominator becomes √(1−m sin²(2θ)), m=(1−h/√(ef))/2. Thus I=(ef)^(−1/4)K(m), with K the complete first elliptic integral in **parameter** convention. Since ef=h²+d, set

    u=(b(1−b)−d)/√d, z=1+u², m=(1+u/√z)/2,
    I=d^(−1/4)G(u), G=z^(−1/4)K(m).

Expanding the integrand and integrating even sine powers gives 2K/π=Σ c_j m^j, c₀=1, c_j/c_{j−1}=((2j−1)/(2j))². Matching coefficients yields (m(1−m)K')'=K/4. Substituting m'=1/(2z^(3/2)) and m(1−m)=1/(4z) gives

    (z G')' = −G/4.

Positivity makes zG' strictly decreasing. The sign bracket below therefore locates the only critical point U and proves global maximality. Accessible u ranges from −√d to (1/4−d)/√d. Inverting this interval proves all three statements. At the switch the peak is quartically flat since u−U=−(b−1/2)²/√d⋆ and G''(U)=−G(U)/(4(1+U²)).

## 4. How the calculation led here

In rotor.py, a=c e and t=√e. Removing the leading e^(−1/4) divergence left slopes −0.42360654…, half that, zero and the opposite half for c=0,−1,−2,−3. At c=−2 the quadratic coefficient was 0.4635186693… even at t=10^−100. Indeed h=0 identically, leaving K(1/2)(1−t²)^(−1/4) after normalization. This cancellation suggested tracking h relative to √d and varying the shape at fixed minimum speed.

## 5. Certificates and replay

From the Run 104 calculation directory run python3 -B rotor.py and python3 -B peak.py. Logs rotor.log and peak.log record the loaded path and SHA-256 of the unchanged reading 01 copy samcalc_v2_1.py, d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480. Deterministic inputs, no random seeds. Native Fraction and TernaryBall at 900 and 360 trits respectively. K uses the arithmetic-geometric mean bracket after 16 iterations with native π ([DLMF §19.8](https://dlmf.nist.gov/19.8), modulus √m).

The script peak.py independently uses the series above. The sign of G' equals that of K'−u√z K. Truncate at j=1100. For m<9/10 both omitted normalized sums are bounded by 10(N+10)m^N from the differentiated geometric tail since c_j≤1. The initial search stopped with its upper endpoint still at 3/4 and a strict m<4/5 guard failing. Extending to 4/3 and increasing the tail allowance resolved it. After 110 bisections both rational endpoints are rechecked for strict opposite signs. The three constants printed above are enclosed between the displayed truncation and that value plus 10^−30. See peak.log for exact endpoints and sign margins.

## 6. Fresh test in the original angular coordinate

Run python3 -B direct.py (direct.log, 210 trits). For d=0.01 the predicted smaller b lies in [0.107627305502240417,0.107627305502240418]. Direct integration gives I=6.390358401745102061… there, versus 6.387304144654328826… and 6.387740908957864620… at b shifted by −0.01 and +0.01. For d=0.1 the central setting gives 3.544536957400900867… versus 3.544447753735722453… at both shifts. Each displayed value has error below 10^−18 and all six enclosures overlap the separate elliptic evaluations.

To bound discretization, write I as π/2 times the circular average of [d+((1−cos θ)/2−b)²]^(−1/2). In the annulus 1/ρ≤|exp(iθ)|≤ρ with ρ=1+√d, the change in (1−cos θ)/2 from the corresponding unit-circle point is at most (ρ−1)/2 by the Laurent formula. Each linear factor with imaginary shift ±i√d therefore has modulus ≥√d/2 and stays in one half-plane. Their inverse square roots give an analytic branch bounded in product by 2/√d. Cauchy bounds the Fourier coefficients by (2/√d)ρ^(−|j|). Only nonzero multiples of N alias into the mean, so add ±4/[√d(ρ^N−1)] before multiplying by π/2. The two tests use N=1024 and 256 respectively.

## 7. Beyond the rotor | A monotone phase diagram for smoothed beta laws

For X distributed as Beta(α,α), α>0, ask where the response

    R(b)=E[(d+(X−b)²)^(−α)]

is largest over the whole real line. At α=1/2 this is 2I/π. For α>1/2 the response is proportional to the density after adding independent noise of density proportional to (d+y²)^(−α). For smaller α the kernel still defines a finite response on the compact source. The exponent matching the beta shape is essential to this derivation.

**Phase diagram.** For α≥1 the only mode is the center for every d>0. For 0<α<1 the rotor formulas apply unchanged with U replaced by Uα. This number increases strictly from zero to infinity as α goes from 0 to 1. Hence the critical d decreases strictly from 1/4 to zero. For any fixed d between these limits there is exactly one shape where the modes merge.

**Proof.** Substitute t=x/(1−x) into the beta integral. The factors of 1+t cancel, leaving t^(α−1)dt/(e+2ht+ft²)^α divided by B(α,α). Put t=√(e/f) exp(v). Then

    R=(2√d)^(−α) A(u)/B(α,α),
    A=∫_{−∞}^∞ H^(−α) dv,  H=√z cosh v−u, z=1+u².

The identity z H_u=uH−1 gives z A'=α∫(1/H−u)H^(−α)dv. Differentiating once more,

    (z A')' + α(1−α)A
      = (α/z) ∫ ∂_v [√z sinh v H^(−α−1)] dv = 0.

All derivatives used are dominated locally in u by constant multiples of exp(−α|v|), and both boundary terms vanish. For u≤0, A'>0 directly. For u>0 and α≥1, zA' stays positive. For α<1 it decreases strictly, and must cross zero since otherwise A≥A(0) forces at least linear decrease. This proves the mode count by the same quadratic inversion as before.

**Why the switch moves in one direction.** Let S=z A'/(α A). Then

    S'=α−1−α S²/z,    S(0)=∫sech^(α+1)v dv / ∫sech^α v dv.

The initial value lies in (0,1) and increases strictly with α by positive covariance of sech v and log sech v under the normalized weight sech^α v (pair two independent draws). While S≥0 for α<1 it decreases and stays below 1. At any first meeting the larger α would have strictly larger derivative since 1−S²/z>0. Thus its first zero is later. Roots vary continuously by the nonzero derivative there. As α increases to 1 they escape every compact interval since the limiting solution is positive there. As α decreases to zero, S(0) tends to zero and S'≤α−1.

**Numerical recipe [CERTIFIED ENCLOSURE].** Substitute y=tanh(v/2) in A, then integrate even powers, or use H=2√z cosh²(v/2)(1−m sech²(v/2)). Up to a positive α-dependent constant A=z^(−α/2)Σ c_j m^j where c₀=1 and c_{j+1}/c_j=(j+α)²/[(j+1)(j+α+1/2)] by beta integration. For 0<α<1 coefficients decrease, so both value and derivative tails through degree N are bounded by m^N[(N+1)/(1−m)+m/(1−m)²]. Test the derivative of the series minus 2αu√z times its value. Run python3 -B family.py (family.log, 240 trits, N=1024, 54 bisections, strict endpoint checks). The resulting brackets are

| α | Uα | critical d |
|---|---|---|
| 1/4 | [0.38321450309365, 0.38321450309366] | [0.118232097250, 0.118232097251] |
| 1/2 | [0.86043668612567, 0.86043668612568] | [0.052621391474, 0.052621391475] |
| 3/4 | [1.85313261730232, 1.85313261730233] | [0.015951409350, 0.015951409351] |

## 8. Unequal beta shapes | Exact disappearance of a weaker peak

Let p=α+δ, q=α−δ, p>q>0 (otherwise reflect), take X~Beta(p,q), and retain exponent α=(p+q)/2. Then:

* There is exactly one global maximum, to the right of 1/2.
* If p≥1 there is no second maximum at any d.
* If p<1 there is a unique threshold d_f. Below it there is a second, smaller maximum and an intervening minimum on the left. At equality they merge into a stationary inflection. Above it the left side is strictly increasing.

Thus matching does not require symmetry. A pair of peaks survives some positive smoothing exactly when **both** beta endpoints are singular. Here is a scalar procedure for locating the merger without scanning the response.

Set c=2√d, w=2b−1, u=(1−w²−c²)/(2c), z=1+u² and λ=α(1−α). The same substitution gives the preceding expression for R with B(p,q) replacing B(α,α), an extra factor (e/f)^(δ/2), and weight exp(δv) in A. Integration by parts in the displayed differential identity gives an additional −δ² A/z on the right, since ∂_v H^(−α)=−α√z sinh v H^(−α−1). Boundary terms vanish as δ<α. Hence

    P=z A'/A,     P'=−λ−(δ²+P²)/z,
    cz ∂_w log R = L = δ(c+u)−wP.

The last equality follows by differentiating log(e/f), using (c+u)²+w²=z. At any zero of L, w≠0 and

    2cw ∂_w L = −δ(1+w²+c²)−2δ²w−2λw³.

This follows by replacing P with δ(c+u)/w after differentiation. Endpoints w=−1,+1 have positive and negative derivatives respectively by the original integral. Outside that range the derivative points inward. At zero L>0. For q<1 and 0<w<1 every zero crosses down, since α<1+δ implies −λ<δ(1+δ) and 2w³≤1+w², w³≤w. Thus the right maximum is unique. Every reflected left point has strictly smaller response by pairing x and 1−x in the integral.

For p≥1>q the density increases, so on the left pairing equal distances from b gives positive derivative, with excess mass on the right. For q≥1 the density is log concave. To see uniqueness directly, write R'(b)=∫K'(t)f_X(b−t)dt, K(t)=(d+t²)^(−α). Divide by f_X(b) for interior b. The density ratio increases with b for t>0 and decreases for t<0 by concavity of log density, including zero extension. Since K' has opposite sign to t, the quotient decreases strictly (moving support gives strictness). Reflection again locates the maximum.

It remains to analyze p<1. Write r=−w on the left and Q=P+δ(c+u)/r, so L=rQ. At zeros

    2cr² Q_r = D(r,c) = 2λr³−δ(1+r²+c²)+2δ²r.

D/r³ increases strictly since 3(1+c²)+r²−4δr>0 (δ<1/2). Thus Q, positive near both ends, can cross down at most once and up at most once. A zero at D=0 is a strict quadratic minimum of Q since there Q_rr=D_r/(2cr²)>0 (the substituted identity differentiates along a tangency, where Q=Q_r=0). Hence no other zero coexists with such a contact.

For u≤0, P>0 by the integral, and c+u>0. For fixed u>0, r=√(1−2cu−c²) decreases as c grows from zero to √z−u. Q increases strictly from P+δu to infinity. The limiting quantity W=P+δu is negative somewhere, since

    (z^(−δ) W)' = z^(−δ)[−q(1−p)−W²/z]

and the integral of z^(−δ) diverges at infinity because δ<1/2. Thus negative Q exists for small c and ceases exactly once. At the limiting c a zero is attained by compactness in r (L is positive at both ends and for c≥1 throughout the left half). Strict increase at fixed u excludes any later zero. Equivalently

    2√d_f = max over u>0 with W<0 of −u−√z P/√(δ²+P²).

The maximizer is unique by the contact count. This proves the diagram.

**Worked threshold [CERTIFIED ENCLOSURE].** For p=3/8, q=1/8 solve D=0 by c²=2λr³/δ−1−r²+2δr, then bracket Q=0. In the earlier series the numerator (j+α)² becomes (j+α)²−δ² by integrating exp(δv) sech^(2j+2α)(v/2) using the beta integral. For sum F, P=−αu+F'/(2√z F). The previous tail majorant applies. Run python3 -B skew.py (skew.log, 220 trits, initial scan N=400, N=900 for 50 bisections and endpoint signs). The merger occurs at

    0.00341869237580 < d_f < 0.00341869237581,
    0.10959012836842 < b_f < 0.10959012836843.

The scalar bracket along D=0 suffices because only the unique merger can have Q=D=0.
## 9. Independent kernel exponent | Full symmetric phase diagram

The same two-mode question has an exact answer even when the elliptic reduction disappears. Use coordinates on [−1,1] in this section. For shape a>0, exponent ν>0 and squared smoothing scale D>0, define

    R(w,D)=∫_{−1}^1 (1−t²)^(a−1) [D+(t−w)²]^(−ν) dt.

Here w=2b−1 and D=4d in the earlier convention. This includes arbitrary Student smoothing for ν>1/2, with the noise scale adjusted to D. For ν=1 the kernel is proportional to a Lorentzian line. The conclusion is

* **Two modes occur at some D if and only if a<min(1,ν+1/2).**
* In that range there is exactly one critical D₀. Below it the two maxima move strictly inward as D increases, from the ends to the center. Above it only the center maximizes. At D₀ the maximum is quartically flat.
* Otherwise the center is always the unique maximum.

One scalar moment equation below suffices to compute D₀. The change of behavior at a=ν+1/2 matters for integrable singularities (ν<1/2). A divergent source density at both ends can still give just one peak for every positive smoothing scale.

### Proof by tracking critical points

For a≥1 symmetric monotone density gives a strictly negative derivative at 0<w<1 by pairing t=w±s, counting the unpaired left tail. Assume a<1. Put s=t−w, B=D+s². Normalize the weight (1−t²)^(a−1) B^(−ν−1) by its integral N. Under this weight define

    X=E s, M=E s², C=E(s/B), K=2(ν+1)E(s²/B)−1,
    A=1−w²+D, β=2ν+1−2a.

Then R_w=2ν N X. Direct differentiation gives

    X_w=K−2(ν+1)CX,     M_w=2νX−2(ν+1)C(M+D).

At any X=0 (including w=0) integrate the t derivatives of (1−t²)^a B^(−ν−1) and s times that expression. Both vanish at the endpoints. Using s³/B=s−Ds/B and s⁴/B=s²−Ds²/B gives

    (ν+1) A C = w(K+1−a),
    A K = βM−D−4(ν+1)wD C.

Consequently at a zero of X

    (A+4w²D/A) K = H := βM−D−4w²D(1−a)/A.       (1)

Off the zero set the same two integration identities only add smooth multiples of X, since the integrands reduce to the same moments plus s. Thus (1) may also be differentiated at X=X_w=0. If β≤0 every zero crosses down, including the center, proving unimodality.

Suppose β>0. At the center the transition equation is βM(0,D)=D. For large D its left side is bounded. For small D, M/D tends to infinity when ν≤1/2 and to 1/(2ν−1) otherwise. To verify this, rescale t=√D y on |t|<1/2. The normalizer divided by D^(−ν−1/2) tends to ∫(1+y²)^(−ν−1)dy by domination, with bounded outer contribution before scaling. The scaled second moment has extra y², hence diverges by truncation for ν≤1/2, or gives the stated ratio by integrating the derivative of y(1+y²)^(−ν) otherwise. Thus H>0 for small D. At a root K=0,

    M_D=(ν+1)[(M+D)E(1/B)−1],    D E(1/B)=1−1/[2(ν+1)],

so H_D=a−1<0. There is exactly one central threshold D₀.

For each fixed 0<w<1, the unnormalized moment NX pairs distances s>0 with density difference f(w+s)−f(w−s), f(t)=(1−t²)^(a−1) extended by zero. This difference is positive up to 1−w and negative thereafter up to 1+w. At a zero multiplication by 1/B makes the integral strictly positive, hence X_D=−(ν+1)C<0. At large D the sign is negative by symmetry. At small D it is positive:

* For ν≥1/2 the paired density difference near zero is asymptotic to 2s f'(w)>0 for s>0 small. The positive contribution diverges at least logarithmically, while the negative one remains bounded.
* For ν<1/2, on any compact 0≤w≤w₁<1, M/D tends uniformly to infinity. Indeed N=O(D^(−ν−1/2)) by separating a fixed neighborhood of w from the integrable endpoints, and NM is bounded below by integrating on a fixed negative subinterval away from w. Thus (1) gives K>0 at every zero on that compact for small D. Since X starts upward at zero it cannot cross back there.

It follows that each w has precisely one scale D(w) with X=0. This curve is smooth, extends at the center to D₀ by applying the implicit function theorem to X/w, and tends to zero at w=1 because X(1,D)<0 for D>0 (all roots have D≤βM≤4β by (1)).

At an interior stationary point D'=0, X=X_w=K=0. Then C=w(1−a)/[(ν+1)A]>0 and M_w<0. Differentiating (1) at fixed D gives K_w<0 since w²/A increases. Hence X_ww<0 and D''=−X_ww/X_D<0. Every possible interior stationary point would be a strict maximum.

Finally at D₀, X=O(w³) by oddness. The first integration identity yields C=w(1−a)/[(ν+1)(1+D₀)]+O(w³), so M has a strictly negative quadratic coefficient. Equation (1), valid up to O(X), gives a strictly negative quadratic coefficient for K and hence for X_w. Thus R has a negative quartic leading variation. Since X_wD(0,D₀)=(a−1)/(1+D₀)<0, D(w) starts strictly decreasing. It cannot have a first stationary point that is a strict maximum. This proves strict inward motion and the full classification.


## 10. General result | Unequal shapes and independent exponent

The symmetric moment argument and an endpoint rescaling remove the last matching restriction. On [−1,1] use

    f(t)=(1+t)^(p−1)(1−t)^(q−1),     p>q>0,
    R(w,D)=∫ f(t)[D+(t−w)²]^(−ν)dt,   ν,D>0.

Reflection covers q>p. The right maximum is unique and globally dominant. **A second mode exists for some scale exactly when p<min(1,ν+1/2).** In that case there is one threshold D_f. For 0<D<D_f there is one additional left maximum and one minimum between it and the center. They meet in a stationary inflection at D_f and disappear. Thus for Student noise of any positive degrees of freedom (ν>1/2), two modes survive weak smoothing exactly when both endpoint densities diverge. The response for ν≤1/2 is a kernel average without a probability normalization on the real line.

### Critical curves

Set a=(p+q)/2, δ=(p−q)/2. Use the previous notation with f replacing the symmetric weight. On the right use position w>0 and bias η=δ. On the reflected left use w>0 and η=−δ. Write l=(1−a)w+η. The derivative of (1−t²)f is 2(η−at)f in these oriented coordinates. The preceding integrations at X=0 give

    (ν+1)AC=wK+l,
    (A+4w²D/A)K=βM−D−4Dw l/A.                        (2)

These are again identities up to smooth multiples of X. The update is explicit because the new term in the second integration is 2ηX.

First suppose p<1. Put w₀=δ/(1−a) on the reflected side. On the right the paired difference f(w+s)−f(w−s) is positive for 0<s<1−w, then negative out to 1+w. Indeed f is increasing for positive t and f(t)>f(−t) there. On the reflected left the log ratio on the paired part is

    2(1−p) atanh(s/(1−w)) − 2(1−q) atanh(s/(1+w)).

The ratio of the two atanh terms increases strictly from (1+w)/(1−w) to infinity. This follows by cross multiplying their power series derivatives and pairing indices, since ratios of corresponding coefficients increase geometrically. Thus when l≥0 the difference is positive on the paired part and negative on the remaining tail. When l<0 there can be two changes, so the single-crossing argument alone is insufficient. A preliminary draft incorrectly excluded this region. The argument below accounts for it.

On either side with l≥0 a zero of X has X_D<0 by the same decreasing weight argument. At fixed w every such root is unique. These roots form smooth graphs D(w) over open subintervals. Every interior stationary point of a graph is a strict maximum. At X=K=0 equation (2) requires β>0, C>0, M_w<0 and (w l/A)_w>0. Thus K_w<0, giving X_ww<0 and D''<0 exactly as before. In particular at l=0 any zero has K>0 by the first identity.

On the right, for each fixed D the sign at w=0 is positive by reflection, and at 1 negative. At large D the sign at any fixed w is that of μ−w with μ=δ/a the source mean (unless equal). Thus the graph can only exist for w>μ. For w<μ a root crossing down with increasing D is impossible, and at μ openness excludes a root. Near μ from above, roots exist and tend to infinity because X(μ,D)>0 for each finite D. Starting at infinity, this branch cannot turn upward since all stationary points are strict maxima. To exclude disconnected components, observe that for each fixed interior w>0 there is positive X at sufficiently small D when ν≥1/2 by f'(w)>0. When ν<1/2 and β>0 the compact argument following (1) works on any [0,w₁] since X(0,D)>0, M/D diverges uniformly, and the last term of (2) is O(D). When β≤0 all zeros cross down in w by (2) directly. This proves right uniqueness. Reflection proves dominance.

On the reflected left the large-D sign is always negative. If p≥ν+1/2 compare to symmetric shape p. The ratio of reflected density to symmetric density is (1+t)^(q−p), decreasing. Multiplying the symmetric derivative integrand by this factor gives a strictly smaller result than multiplying by its value at w, since the integrand has sign t−w. The symmetric theorem therefore excludes a left mode.

For p<min(1,ν+1/2) and ν≥1/2, X is positive at small D at every fixed w>w₀ by the paired derivative argument. For ν<1/2 the unnormalized first moment NX converges as D decreases to zero to the finite paired integral

    J(w)=∫₀^∞ [f(w+s)−f(w−s)] s^(−2ν−1) ds

with the reflected density extended by zero. This limit follows by domination using cancellation at s=0. Near w=1 put ε=1−w and s=ε y. Dividing J by ε^(p−1−2ν) gives a limit of

    2^(q−1) ∫₀¹ [(1−y)^(p−1)−(1−y)^(2ν−p)] y^(−2ν−1) dy >0.

Indeed the negative half before substitution has factor (1+y)^(p−1) for y>0. Substitute y=x/(1−x) there. A common small cutoff changes by O(cutoff²), with vanishing cost because 2ν<1. For passage to the limit the paired difference is uniformly O(y) near zero, the endpoint y=1 is integrable, and for 2<y<1/ε the tail is bounded by a constant times y^(p−2−2ν). The remaining region s≥1 has bounded original mass and vanishes after division.

A preliminary proof assigned a single sign to the paired density difference in the following region. Two sign changes prevent that inference. We instead track zeros of the integrated derivative. The preliminary argument is preserved in `skew_draft_superseded.txt` with its historical replacement step in `repair_superseded.py.txt`.

**The two-change region.** On the reflected left let w₀=δ/(1−a), so l=(1−a)(w−w₀). Assume p<min(1,ν+1/2), hence β>0. We prove every zero with 0<w<w₀ has K>0. Suppose first K<0 at a zero. Then C<0 by (2), hence X_D>0. Following the implicit graph through this point in the region K<0 gives D'=−K/X_D>0. The maximal such segment has two finite ends, each with K=0 and 0<w<w₀:

* D is bounded above by the uniform large-D negative sign on this closed position interval (the reflected mean is negative). A positive limiting D cannot reach w=0 or w=w₀ by the strict central sign and the l=0 result. At an interior limit with K≤0, C<0 ensures continuation.
* A zero-scale limit at the lower end is impossible. For ν<1/2 the compact M/D bound gives K>0 at small scales. For ν≥1/2 the local derivative is strictly negative throughout any compact interval [0,w₂] with w₂<w₀. The divergent negative short-distance contribution dominates uniformly there by the paired estimate used above.

At X=K=0 on this segment boundary differentiation of (2) at fixed D yields

    (A+4w²D/A) K_w = −(2D/A)[(β+3+4w(w+l)/A)l+2(1−a)w].

Thus K_w has the sign of L−2 with

    L=(w₀−w)(β+3+4w(w+l)/A)/w.

At the lower end L≤2 and at the upper end L≥2, since D'=0 there. But L decreases strictly with w at fixed D. Indeed set y=w/√(1+D), m=w₀/√(1+D). Then

    L=(β+3)(m/y−1)+4(m−y)y/(1−y²)−4(1−a)(m−y)²/(1−y²).

The derivative of the second term is at most 4m/(1+y)² by m≤1. The third contributes at most 8m/(1+y)² since (m−y)(1−my)≤m(1−y)². Their sum is smaller than 3m/y². Moreover L≤2 forces w+l>0. If w+l≤0, then w≤1/2, (w₀−w)/w≥1 and 4w(w+l)/A≥−4w(1−2w)/(1−w²)>−1. Once w+l>0 it stays positive to the right and increasing D also decreases L. This contradicts the endpoint inequalities.

Finally an isolated K=0 with l<0 would have C<0 and lie on a smooth graph with K≥0, hence K_w=0 and D'=D''=0 there. The differentiated identity then gives K_ww<0 by strict negativity of L_w at L=2. To justify this differentiation, the formula for K_w on the graph differs from its displayed value by smooth multiples of K and D' after substituting (2) and M_w. Both terms have zero derivative at the putative contact. This excludes even a tangency and proves the assertion.

**Joining the regions.** On w>w₀ there are no gaps in the positions admitting a scale root. For ν≥1/2 all these positions admit one by the positive local derivative at small D. For ν<1/2 the preceding endpoint limit guarantees existence near 1. On each compact [w₀,w₁] with w₁<1, equation (2) gives K>0 at every zero for sufficiently small D by uniform divergence of M/D. Hence if a position admits a root then every larger position below 1 does too. Take D so small that X is positive at the first position and all intervening zeros would cross upward.

The graph over w>w₀ tends to zero at 1 by the strict endpoint sign and boundedness of D. At its lower end it either tends to zero or extends to a positive root at w₀ with positive slope (K>0 and X_D<0). Indeed any positive subsequential limit forces continuation by the implicit function theorem. It has exactly one maximum since all interior stationary points are strict maxima. For each fixed D the region 0<w≤w₀ starts with X negative and admits only upward crossings, so it supplies exactly the missing upward crossing if the graph starts above D, including a crossing at w₀ for equality. All other crossings are determined by the two monotone pieces of the graph. This proves the stated count and merger.

### Remaining density shapes

If p≥1>q the source increases, excluding a left mode. For right uniqueness set y=(t−w)/(1−w), L=(1+w)/(1−w), h=D/(1−w)². The derivative sign is that of

    ∫_{−L}^1 y (1−y)^(q−1) (1+y/L)^(p−1) (h+y²)^(−ν−1) dy.

At a zero, increasing h makes the derivative negative by pairing ±y (positive short-distance differences and a negative tail, with the multiplying ratio increasing in |y|). Increasing L preserves negativity. The ratio of new to old (1+y/L)^(p−1) is decreasing in y, equals one at zero, and the new interval adds only negative mass. Both h and L increase with w. For q≥1 the log-concavity proof in the matched section applies to every ν. This completes the proof.

## 11. Which changes preserve two peaks?

At fixed p>q with both modes possible, D_f decreases strictly as p grows at fixed q, and increases strictly as q grows at fixed p (while unequal). Indeed in reflected coordinates the source is multiplied by (1−t)^Δp or (1+t)^Δq. At a derivative zero the integral has sign factor t−w, so a strictly decreasing multiplier gives a strictly negative value and an increasing multiplier a positive one. Thus if the more adverse source is at its merger, the favorable source has a positive weak-side derivative somewhere and must still be split. This also shows the merger moves strictly earlier with increasing skew at fixed average shape.

A stronger comparison for exponent is

    D_f(ν₂)/(1+ν₂) > D_f(ν₁)/(1+ν₁),    ν₂>ν₁,

provided the smaller exponent admits a split. The same holds with D₀ for equal shapes. To compare, keep L=D/(1+ν) fixed. At a weak fold, l>0 in reflected coordinates, so the paired sign is positive out to distance 1−w_f and negative thereafter. The ratio of derivative weights

    (1+s²/[(1+ν₂)L])^(−1−ν₂) / (1+s²/[(1+ν₁)L])^(−1−ν₁)

strictly decreases with s>0 by logarithmic differentiation. At the old fold the new derivative is positive. For the symmetric case take w tending to zero along the critical graph of the old exponent. Strictness survives because the excess obtained by subtracting the weight ratio at 1−w is positive of order at least w on any fixed interior distance interval. The paired difference divided by w converges there to 2f'(s)>0 and the ratio difference stays positive. Dividing by w and passing to the limit gives strictly positive new central curvature at the old normalized scale.

The normalized thresholds remain bounded (K=0 implies L≤8 since |s|≤2) and tend to the critical value for Gaussian broadening with variance L/2. In fact for fixed L the derivative weights above converge uniformly on bounded distances to exp(−s²/L). At any L below the limiting threshold, a finite exponent is still split, hence replacement by the Gaussian ratio gives a positive weak-side derivative somewhere by the same strict comparison. Above the limit none can be positive by convergence, including at equality by continuity in L. These statements use as Gaussian splitting indicator the existence of a positive derivative on the reflected weak half. There cannot be additional strict peaks there or on the dominant side because any finite pattern of strict alternating derivative signs would transfer back to a large finite exponent. Analyticity excludes a flat interval. Thus the limiting threshold counts modes as well.

## 12. Application | Resolving a weak spectral peak under Lorentzian broadening

Suppose resonance frequencies scaled to [−1,1] have beta shapes p=3/4, q=1/4 and every line has the same Lorentzian half-width h in these units. Add intensities incoherently. The observed spectrum is hR/π for the normalized source at ν=1, D=h². In physical frequency units multiply h by half the support width. Two local peaks become one at

    0.104941125878810227794024469040 < h_f < 0.104941125878810227794024469041.

This is a statement about the number of peaks of the continuous profile. Experimental sampling and noise are separate. The normalized position w_f is in [−0.730805658448120624811750525943,−0.730805658448120624811750525942].

### First calculation [CERTIFIED ENCLOSURE]

For p+q=1 the normalized Stieltjes transform is

    G(z)=E[1/(z−t)]=(z+1)^(−q)(z−1)^(−p),
    −G'(z)=(z+p−q)/[(z+1)^(1+q)(z−1)^(1+p)].

Indeed expand about z+1 using E[((t+1)/2)^j]=(p)_j/j!, sum the binomial series and continue into the upper half-plane. Use principal powers there. At z=w+ih the intensity is −Im G/π. At the fold −G' is real and nonzero, and its logarithmic derivative is real, hence

    1/[(w+p−q)²+D]=(1+q)/[(w+1)²+D]+(1+p)/[(w−1)²+D].

Solving this quadratic for D on the positive branch and then zeroing Im(−G') suffices by the unique-fold proof. Run python3 -B cauchy.py (cauchy.log, 280 trits). The coarse 0.02 grid failed to bracket the sign near the edge of the quadratic chart. A finer search gave [−0.731,−0.730]. The script verifies D>0 across this bracket, bisects 128 times and checks opposite signs. Two successive principal square roots give fourth roots. Computing both components independently as √((|z|±Re z)/2) initially gave a negative lower bound inside a square root on the whole bracket. Computing the larger component directly and recovering the smaller from twice their product equal to Im z fixed it. The resulting D_f lies in [0.011012639900712293704729808592,0.011012639900712293704729808593].

### Second calculation, directly from the beta moments [PROVED method, CERTIFIED ENCLOSURE tests]

This check works for arbitrary shapes and 0<ν≤1. In reflected coordinates w≥0 put H=1+w, S=(t−w)/H, Y=1−S², r=H²/(D+H²), g=(η−aw)/H and c=2w/H. Use normalized beta expectations A_j=E[Y^j], C_j=E[S Y^j]. Then the sign of R_w is the sign of

    Σ_{j≥0} (ν+1)_j r^j C_j/j!.

All terms after j=N−1 together have absolute value at most (N+1)r^N/[1−r(ν+N+1)/(N+1)] when that denominator is positive, by |C_j|≤1 and the decreasing ratio of the majorant coefficients. Initialize A₀=1 and A_{−1}+C_{−1}=0 as an unused placeholder. Exact updates are

    (a+j) C_j=(g−jc)A_j+jc(A_{j−1}+C_{j−1}),
    (2a+1+2j)(A_j−A_{j+1})=(1−c−2g) A_j+(2g−c+2a+2j−2jc) C_j.

These follow by integrating the derivatives of (1−t²)f times Y^j and S Y^j respectively, using (1−t²)/H²=Y−c(1+S) and eliminating the preceding sum by the first relation. No evaluation of a beta function is needed.

Run python3 -B moments.py for serial exact integer updates and python3 -B blocks.py for triangular matrix products (moments.log, blocks.log). The latter carries the coefficient-weighted A_j and A_{j−1}+C_{j−1} together with the partial sum. Each 64-step block is multiplied in exact integers with a common denominator. Divide once per block, then use samcalc balanced_product on the resulting ball matrices. The two methods gave identical displayed enclosures at five positions for D=0.011, N=8000, 120 trits. In particular the reflected signs at 0.700, 0.731 and 0.760 were −,+,−, resolving both weak-side turning points.

At reflected w=0.7308056584481206248117505259425 and D=0.0110126399007122937047298085925 ± 10^−30, 27,000 terms at 240 trits gave the signed series multiplied by 10^30 in [393.3273303703,393.3273317685] for the smaller D and [−323.1612372738,−323.1612358756] for the larger. This tests the transform prediction without reusing its algebra.

A separate change-of-exponent test (python3 -B probe.py, probe.log, 90,000 terms, 240 trits) held D=0.001 and the same source fixed. At reflected position 0.9 the signed series was in [−2.199663,−2.189856] for ν=1/4, [−2.275433,−2.265526] for ν=1/2, and [81.945215,81.955329] for ν=1. The first exponent is exactly at the analytic exclusion boundary p=ν+1/2. The middle sign alone does not count all modes.

## 13. Going below the arithmetic grid | A three-moment evolution

The direct series can require many terms for narrow lines. The following evolution takes logarithmically many scale steps with a separately bounded remainder on each one. Use unnormalized moments N, J=NX, T=NM as in the independent-exponent proof. A constant common multiplier is harmless. Write U=(ν+1)NC and P=NK. Keeping the J terms in the two integrations gives

    A U−wP=lN+(ν+1−a)J,
    A P+4wD U=βT−DN+2[η+(2ν+1−a)w]J.

The determinant A²+4w²D=[D+(1+w)²][D+(1−w)²] is positive. Differentiating the weights with respect to D gives a closed system

    2D N_D=P−(2ν+1)N,    J_D=−U,    2T_D=−P−N.

For example in the matched case ν=a, integrating the derivative of (1−t²)f(t)[D+(t−w)²]^(−a) also gives

    a A X=(η−aw)D+(η+aw)M.

Thus at w=−η/a, X=−2wD/A is rational for rational w,D regardless of the response value. The simple fractions at w=1/2 in transport.log first suggested this cancellation.

**Reproducible step rule.** Run python3 -B transport.py. For 0<ν≤1 start at D=16 with common factor 16^(ν+1) and normalized density. Expand (1+s²/16)^(−ν−1) in raw moments of s=t−w. The beta derivative identity gives

    (2a+i) E s^(i+1)=i(1−w²) E s^(i−1)+2[η−(a+i)w] E s^i

under the original normalized density. Since |s|≤2, the tail from j=n for any of the three initial components is at most 8(n+2)4^(−n). At current D=d, Taylor expand at x=0 with D=d(1−x), taking 0≤x≤1/2. Solve the algebraic pair coefficient by coefficient, then

    2(j+1)N_{j+1}=(2ν+1+2j)N_j−P_j,
    (j+1)J_{j+1}=d U_j,     2(j+1)T_{j+1}=d(P_j+N_j).

Every coefficient has the original integral form times (ν+1)_j/j! [d/(d+s²)]^j, bounded in absolute value by 4(j+1)N₀. Thus add ±8(n+2)2^(−n)N₀ to each result. At reflected shapes 1/4,3/4 and ν=1/2, w=0.9, the sign switches from negative at D=0.001 to positive at 0.0001 (transport.log, n=144, 180 trits). The latter certifies a second peak by the endpoint signs.

**Center optimization.** At w=η=0, J=U=0. Carry Z=DN in place of N, so P=(βT−Z)/(1+D). During a Taylor step use dN_j, recovering Z at its end by multiplying by 1−x. Both dN and T have nonnegative coefficients, so their respective one-sided tail budgets are 2(n+2)2^(−n) times their own initial value. The starting expansion uses |s|≤1, hence a symmetric 2(n+2)16^(−n) budget. Run python3 -B central.py at 240 trits with n=146. After 1448 steps per endpoint, the script checks opposite strict signs of βT−Z at (0.275235236294837255911048 ± 10^−22) times 10^−434 for a=999/1000, ν=1/2. The rounded display in central.log reaches zero on one side of each interval. The assertions use the unrounded integer endpoints. This independently checks extreme.py using rational scale inputs far smaller than one grid unit.

## 14. A certified fold finder and 271-point test

The following makes the general result usable without matching, explicit transforms or quadrature rules. It encloses the reflected fold coordinates for p>q, p<min(1,ν+1/2), 0<ν≤1.

**Certificate.** At a candidate center evaluate (X,M) by the three-moment evolution. For every point in the square of radius r in both w and D, B=D+(t−w)² changes by relative amount at most e=6r/D_center provided r<1 and positions stay in [0,1]. Require e<1/4. Since the power is at most two, the normalized density ratio differs from one by at most [(1+e)/(1−e)]²−1≤16e. Thus X varies by at most r+16e√M by Cauchy–Schwarz and M by at most 5r+16eM, using the center M. Coarser bounds replace √M and M by 2 and 4. Substitute these boxes into the moment identities to enclose the Jacobian of F=(X,K). In particular with U and P normalized by N in this paragraph, K=P, and T=[K−(2ν+1)]/(2D),

    X_w=K−2UX,   X_D=−U−TX,    M_w=2νX−2U(M+D),    M_D=−(K+1)/2−TM.

The other row differentiates K=(A W−4wD V)/(A²+4w²D), V=l+(ν+1−a)X, W=βM−D+2[η+(2ν+1−a)w]X. Use inverse center Jacobian H. Verify sup norm |H F(center)|<r/2 and maximum absolute row sum of I−H F' below 1/2 throughout. Thus x↦x−HF(x) maps the closed square strictly inside itself and contracts. No accuracy assumption on the preliminary Newton steps enters the conclusion. Every logged done line gives exact rational center coordinates followed by an integer upper bound on the contraction norm in units of 3^(−k). The trailing decimal fields give center previews. Use the specified radius for the certificate.

**Evidence.** Run python3 -B foldbox.py for the Lorentzian case. The 240-trit certificate of radius 10^−21 agrees with the separate fourth-root result. For the main runs use these arguments after python3 -B scan.py:

    1/2 1/4 1/2 1/10 1
    5/8 1/2 2/5 1/8 13
    3/4 1/4 73/100 11/1000 26

See scan50.log, scan62.log, scan75.log respectively. Each descends in steps of 0.01 from ν=1 and preserves the first inconclusive certificate (ν=0.01, 0.13, 0.28 respectively) after 99, 87 and 72 successes. These initial solves use radius 10^−24 and the coarse derivative bounds. A tighter calculation uses the actual second moment bounds above, 400 trits, radius 10^−40 and fast.py, which stores the initial recurrence as E[(s/4)^j] to bound intermediate growth. For each corresponding scan log take the last successful w,D as W,D, and run python3 -B refine_scan.py with arguments

    1/2 1/4 W D 2/100 .02 .015 .01 .007 .005 .0035 .0025
    5/8 1/2 W D 14/100 .135 .132 .13
    3/4 1/4 W D 29/100 .28 .27 .265 .26

See refine50.log, refine62.log, refine75.log. This resolves all three stalled positions. The first refined point for shapes 1/2,1/4 overlaps the coarse run. Run python3 -B ledger.py for the interval comparison (ledger.log). Across 105, 90 and 76 distinct points, D_f and D_f/(ν+1) increased strictly with ν as predicted. In all three grids w_f decreased strictly with ν. The general monotonicity of this position is an open question. At ν=0.5 the three squared critical scales are 0.031905179710701685350…, 0.020456970310388619151…, and 0.000306484706609244332… respectively. Thus the negative signed samples for the third source at D=0.001 in probe.log indeed lie above its fold.

## 15. Locating the critical floor | Exact polynomial thresholds and an exponentially small splitting

At w=0 use z=1/(1+D), and normalize by the beta mass. Expanding R_ww/(2ν) in powers of z after factoring out (1+D)^(−ν−1) gives

    −F(ν+1,a−1; a+1/2; z),

where F is the Gauss hypergeometric function. Indeed the moments of (1−t²)^j are μ_j=(a)_j/(a+1/2)_j in rising factorial notation. At j≥1 the two differentiated terms give (ν+1)_j μ_j/j! times [j/(a+j−1)−1]. This gives a purely positive series after the initial −1 for a<1. The Euler transformation ([DLMF 15.8.1](https://dlmf.nist.gov/15.8.E1)) leaves the sign equal to that of

    −F(a−ν−1/2,3/2; a+1/2; z).

Hence for ν=a+n−1/2 with integer n≥1 the threshold comes from the unique root in (0,1) of a degree n polynomial when 0<a<1. At n=1, D₀=2(1−a)/(2a+1). In particular an arcsine distribution broadened by a Lorentzian has its peaks merge at squared half-width 1/2 on [−1,1].

### Back to rotation, near the uniform density limit

For ν=1/2 write ε=1−a. This kernel is the original travel-time law with a changed spatial weight. A uniform angular coordinate may realize the beta distribution by using its quantile for t, or one may average transit responses over the specified density. Define ψ as the logarithmic derivative of gamma and

    h=−1/ε−2+2 log 2+ψ(1)−ψ(1−ε),   E=exp(h).

As ε decreases to zero the exact critical squared scale satisfies

    D₀/E = 1 − (1/2+2ε)E + (7+45ε+77ε²)E²/16 + O(E³).

In particular D₀ is asymptotic to 4 exp(−2−1/ε). Even after absorbing all ordinary powers into E there are distinct exponentially small corrections.

**Derivation.** Set x=1−z=D/(1+D)=E exp(−y). The first F above has parameters 3/2,−ε and their sum. The zero-balanced continuation ([DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10), m=0) after division by its nonzero constant gives the root equation

    S=y + Σ_{j≥1} c_j x^j(y+J_j)=0,
    c_j=(3/2)_j(−ε)_j/(j!)²,
    J_j=Σ_{i=0}^{j−1} [2/(i+1)−1/(i+3/2)−1/(i−ε)].

Here h=2ψ(1)−ψ(3/2)−ψ(−ε) by the recurrence and duplication formulas. For 0<ε≤1/20, |c_j|≤3ε/2 for j≥1 by the ratio and |J_j|≤1/ε+5j. Thus the tail from j=3 is bounded by 40x³ for 0≤y≤1 and 0<x≤1/10, by geometric summation. The tail from j=2 similarly costs at most 40x². The products c_j J_j are regular at ε=0, and the series is locally analytic there with E treated independently (the product ratios give at most polynomial growth uniformly on a small complex neighborhood). At E=0 the derivative in y is one, so the implicit expansion is uniform. Matching powers gives y=A E+B E²+O(E³),

    A=3/2+2ε,
    B=−A²+(3/2)ε A+(15/16)ε(1−ε)(1/ε+4/3+3/5−1/(1−ε)).

Substitution into D=x/(1−x) gives the displayed result.

### A cancellation spanning over 1,300 decimal places [CERTIFIED ENCLOSURE]

Run python3 -B extreme.py (extreme.log). For a=999/1000 the critical D₀ lies strictly between 0.275235236294837255911048621011 and 0.275235236294837255911048621012 times 10^−434. The normalized remainder (D₀/E−1+0.502E)/E² lies in [0.44031731249999999999,0.44031731250000000001]. Thus the cubic term in D₀, of order 10^−1304, is resolved in a threshold near 10^−435. Separate ε=1/20 and 1/100 checks also enclose the predicted corrections within the logged intervals.

For each input, bracket y/E by A+E(B±100E) and test both signs of S/E including the 40x² bound after division, since x/E≤1. The code uses exact Bernoulli numbers, shifts ψ arguments by N, uses native_log with the asymptotic terms through index m−1 and widens each by the first omitted magnitude on the positive axis ([DLMF §5.11(ii)](https://dlmf.nist.gov/5.11.ii)). The tuples (1/ε, trits, m, N) are (20,260,24,48), (100,500,60,120), (1000,3200,260,700). All operations are integer, Fraction or native balls.

**What failed.** extreme_first.py and extreme_first.log enclosed the first correction but lost the next through independent occurrences of E in D/E. In extreme_second.py the unnormalized cubic sign check still failed at 3200 trits for ε=1/1000 (extreme_second.log). Keeping t=y/E as the independent variable, canceling E symbolically before sign testing, and evaluating (D/E−1)/E as [exp(−y)−1+x]/[E(1−x)] resolved the third term at the same scale. This separates arithmetic dependency from a missing analytic remainder bound.

## 16. A universal crossover law

Two exponents approach the boundary of peak splitting together. Write a=1−ε, ν=1/2+δ with ε>0 and δ>−ε. As (ε,δ) approaches (0,0) by **any** such path,

    D₀ ~ (4/e²) exp[−log(1+δ/ε)/δ],

where the exponent is −1/ε at δ=0 and e here is Euler's number. This ratio asymptotic includes paths arbitrarily close to the no-splitting boundary. It explains why even an extremely small change in kernel exponent can move the transition by many orders of magnitude.

**Proof and finite error bound.** Let Y=T/Z, τ=−log D and β=2(δ+ε). The center equations give

    2 dY/dτ = 1−2δY − D(1+Y)(1−βY)/(1+D).

Start at D=d with βY(d)<1 and follow to the unique transition βY=1. Set Φ(Y)=−log(1−2δY)/δ, with continuous value 2Y. Along the whole segment

    0 ≤ 1−dΦ/dτ = [D/(1+D)](1+Y)(1−βY)/(1−2δY) ≤ D(1+Y).

With r=max(−δ,0)<1, Y'≤1/2+rY. Integrating against exp(−τ) or using the explicit linear comparison solution gives

    log D₀ + Φ(1/β) = log d + Φ(Y(d)) − error,
    0 ≤ error ≤ d [1+(Y(d)+1/2)/(1−r)].

For fixed d>0, Y(d) varies continuously to its uniform-source value √(1+d) asinh(1/√d)−1 by elementary integration. Thus the starting condition holds eventually. Sending d to zero makes the error bound vanish and log d+2Y(d) tend to log 4−2. Since Φ(1/β)=log(1+δ/ε)/δ this proves the law.

**Finite tests [CERTIFIED ENCLOSURE].** Run python3 -B crossover.py (crossover.log, 320 trits, 182 coefficients, d=2^−120). At ε=10^−50 and δ/ε=−1/2,0,1,9 the common offset log D₀+Φ(1/β) lies in [−0.6137056388801093811655357570837,−0.6137056388801093811655357570836] in all four tests. The log records separate 24-place mantissa enclosures and exact integer decimal exponents. For example the first two exponents are −60205999132796239042747778944898605353637976292422 and −43429448190325182765112891891660508229439700580367. Only 124 halvings precede the bounded phase step. A fifth case, ε=1/1000, δ=0, independently returns mantissa [2.752352362948372559110486,2.752352362948372559110487] at exponent −435.

### Independent engine cross-check

For ε=10^−50, δ/ε=−1/2, write n=60205999132796239042747778944898605353637976292422. The leading log mantissa is log 4−2−2·10^50 log 2+n log 10. Duck GEN5_LOG_EXPRESSION (THREE_EDGE_LOG, COMPLETED) retained the exact expression and GEN5_LOG_EVALUATE (THREE_EDGE_EVAL, COMPLETED) returned rational endpoints at 512 bits. Both were ordinary tasks, with no control_outcome field. Their full local copies are THREE_EDGE_LOG.json and THREE_EDGE_EVAL.json. The display command clipped the longer JSON, so the comparison reads the actual return. Run python3 -B auxcheck.py. The 420-trit samcalc and independent intervals overlap and give identical 90-place outward decimal bounds (auxcheck.log). This checks the logarithmic cancellation. The finite parameter error is handled separately by the phase bound in crossover.py.

## 17. How a tiny imbalance moves the merger

Fix a symmetric shape a<min(1,ν+1/2) and let the shapes become a±δ, δ>0 small. Use reflected w>0 on the weak side. Denote the symmetric critical D by d. Define

    A=(1−a)/(1+d),   C=A d(β+5)/[3(1+d)],
    H=E[t log((1+t)/(1−t))] >0

where this expectation uses the normalized center weight proportional to (1−t²)^(a−1)(d+t²)^(−ν−1). Then with τ=(Hδ/(2C))^(1/3),

    w_f=τ+O(τ³),     D_f=d−3C τ²/A+O(τ⁴).

In particular a small imbalance reduces the squared merger width at order δ^(2/3). The strong mode at this width is at distance 2τ+O(τ³) from the center.

To derive this, set w=τz, D=d−τ²v and δ=2Cτ³/H. Taylor expansion of X from (1) and differentiation in bias gives

    X/τ³ = −2C+Avz−Cz³+O(τ²).

The cubic coefficient follows from the center calculation after (1), using βM=d. Reflection makes the series even after division. Its double root at z=1,v=3C/A solves both the scaled equation and its z derivative with nonsingular Jacobian. The simple root at −2 gives the strong mode. The implicit function theorem and the global count identify these solutions.

**A second coefficient for every matched shape.** For ν=a the matched identity for X yields H=2d/[a(1+d)], so τ³=(1+d)δ/[2a(1−a)]. More precisely

    D_f=d−6d τ²/(1+d)+d(13+19d) τ⁴/(1+d)³+O(τ⁶).

To see the coefficient, write λ=a(1−a), r=w_f. The matched contact equation is 2λr³=δ(1+D_f+r²−2δr). The even dependence of P on bias and its differential equation give P=−λ(u−U_a)+O((u−U_a)³+δ²) near the symmetric zero. Substituting into Q=0, with c=√D_f, gives

    1−D_f−2U_a√D_f = 3r²−4r⁴/(1+D_f)+O(r⁶).

Thus D_f=d−6d r²/(1+d)+d(17−d)r⁴/(1+d)³+O(r⁶). Substituting r²=τ²+[2(1−5d)/(3(1+d)²)]τ⁴+O(τ⁶) from the contact equation finishes the derivation.

**Finite test [CERTIFIED ENCLOSURE].** Run python3 -B cusp.py (cusp.log, 680 trits, 3700 series terms). The test first certifies symmetric U_a by strict signs around a numerical candidate. For a=1/2, δ=10^−120 the observed scaled fourth term lies in [2.017309878482224744,2.017309878482224745] to the printed resolution of the two bracketing evaluations. For a=1/4, δ=10^−60 it lies in [3.253790499291501410,3.253790499291501411]. The script evaluates Q on the exact contact curve with D within τ⁶ of each fourth-order prediction ±100τ⁶. The signs are opposite. Both points have r>0, D>0 and lie on the increasing part of that curve since 6λr²/δ−2r+2δ>0 there. This brackets D_f within 101τ⁶ of the predicted expansion. The initial computation of r³/δ in cusp_first.py lost the sign (cusp_first.log). Taking r/δ^(1/3) as the independent variable cured the cancellation at unchanged precision.

## 18. The weak peak escapes to an endpoint

A second singular limit appears in asymmetric sources. Fix 1/2≤p<1 and 0<q<p. Let σ=2ν+1−2p decrease to zero from above. The weak-side merger approaches the edge with one power and the critical squared smoothing width collapses with a different power:

    1−w_f ~ k⋆ σ^(1/p),
    D_f ~ t⋆ σ^[(2−p)/(p(1−p))].

Here w_f is reflected, so the actual weak peak lies near −1. Define positive constants

    I=∫₀¹ [−log(1−y)](1−y)^(p−1)y^(−2p) dy,
    B=2^(−p) (p−q)/p Beta(1−p,q),
    C=Beta(1/2,p),
    k⋆=[2(1−p)I/((2−p)B)]^(1/p),
    t⋆=[(2/C) k⋆^(2−2p)(I−B k⋆^p)]^(1/(1−p)).

This law predicts the merger without solving for a nearly invisible maximum.

### Endpoint derivation

Use x=1−t on the reflected side, h=1−w and source x^(p−1)(1−x/2)^(q−1) on (0,2). Divide the derivative by positive constants to form the integral of

    (h−x)[(h−x)²+D]^(−ν−1)

against this source. Set h=k σ^(1/p), D=t σ^[(2−p)/(p(1−p))], with k,t in any compact positive ranges. The derivative integral tends uniformly to

    I k^(−p) − B − (C/2) k^(p−2) t^(1−p).             (3)

Three contributions give this formula.

1. Subtract the pure power x^(p−1) extended to x>0. The difference g(x) is O(x^p) with derivative O(x^(p−1)) near zero. Its limiting contribution is −∫₀^∞ x^(−2p) g(x) dx=−B. To evaluate, scale x=2u. The subtracted beta integral ∫₀¹ u^(−p−1)[(1−u)^(q−1)−1]du−1/p is Beta(−p,q) by continuation of the convergent subtraction, or beta recurrence, giving the stated value. To justify the limit, pair |x−h|<h/2 using the derivative bound, costing O(h^(p−2ν)); the rest below 2h costs the same. Above 2h the integrable bound follows from x^(−2ν−1)|g(x)| with ν confined close enough to p−1/2.
2. For the pure power at D=0 use paired integration about h. Its contribution equals h^(−p−σ) times

       ∫₀¹ [(1−y)^(p−1)−(1−y)^(p−1+σ)] y^(−2p−σ) dy.

   The earlier endpoint substitution gives this identity. Dividing the integral by σ and taking the limit gives I by domination at both ends. Since σ log σ tends to zero, this yields the first term of (3).
3. The loss on smoothing this pure power is h^(−p−σ) times the integral over y>0 of

       [(1−y)_+^(p−1)−(1+y)^(p−1)] [y^(−2ν−1)−y(y²+z²)^(−ν−1)],  z=√D/h,

   where the first term in the difference is zero for y≥1. The first bracket is 2(1−p)y+O(y³) near zero. Rescale y=zv there. After division by z^(1−2ν) the limit is (1−p) times

       ∫_R [|v|^(−2ν₀)−v²(1+v²)^(−ν₀−1)]dv = C/(1−2ν₀),   ν₀=p−1/2.

   For the equality integrate the difference by varying the added squared scale from 0 to 1, using the beta integral at each scale. For domination use a multiple of v^(−2ν) near zero and v^(−2ν−2) at infinity. The part y≥1/2 costs O(z²), including the integrable singularity at one. Thus the coefficient is C/2, and h^(−p−σ) z^(1−2ν) tends to k^(p−2)t^(1−p). This proves (3).

For fixed k near k⋆, the limit has a unique positive zero in t. By uniform convergence and sign separation, the rescaled root graphs converge uniformly there to [(2/C) k^(2−2p)(I−Bk^p)]^(1/(1−p)). Elementary differentiation gives its strict interior maximum at k⋆. On any small closed neighborhood the finite-scale maximum must therefore occur in the interior for small σ. The unique-fold theorem identifies it as the global merger. Shrinking the neighborhood proves both equivalents without assuming in advance how quickly the peaks approach the edge.

**An elliptic return.** At p=1/2, q=1/4 one has I=π²/2 by expanding 1/(1−y) after reflection in the integral and summing inverse odd squares. Also C=π and B=K(1/2) by the beta integral for the lemniscatic period (equivalently substitute x⁴ into ∫₀¹ dx/√(1−x⁴), then x=sin θ and reflect θ). Therefore

    k⋆=π⁴/[9K(1/2)²]=3.14849158221815207881…,
    t⋆=π² (k⋆)²/9=10.87082010662833066872….

Run python3 -B edge_constants.py (edge_constants.log, 280 trits) for the enclosures.

### Why the endpoint estimates converge slowly [PROVED]

For p=1/2, q=1/4, let k=k⋆, t=t⋆ from the endpoint law. Two independent small parameters collapse to the single σ=2ν. The logarithms of the normalized merger coordinates satisfy

    log[(1−w_f)/(k σ²)] = −4σ log σ + b σ + o(σ),
    log[D_f/(t σ⁶)]     = −6σ log σ + c σ + o(σ),
    b=−6−π−2 log k,    c=3b+8+π−2 log 2+log t.

Here is the derivation, including the cancellation that makes the linear coefficients accessible. Use the same unnormalized edge source and let h=1−w_f, z=√D_f/h. The leading theorem gives h of order σ² and z of order σ. Define

    L(σ)=2^(1/2−σ) Beta(1/2−σ,q),  C(σ)=Beta(1/2,(1+σ)/2),
    I(σ)=Γ(−σ)Γ(1/2+σ)[cos(πσ)−1]/Γ(1/2),    β=1/4+σ.

The pure-power integral at zero smoothing in item 2 is h^(−1/2−σ) I(σ), by subtracting the two beta integrals with the same cutoff, then gamma reflection. At the merger the moment condition (2) and vanishing derivative give, respectively,

    C(σ) h^(−3/2) D_f^((1−σ)/2) = β L(σ)+o(σ),
    h^(−1/2−σ) I(σ) = β L(σ)/(1+2σ)
                          + C(σ) h^(−3/2) D_f^((1−σ)/2)/[2(1−σ)] + o(σ).

The following estimates justify retaining all terms through linear order.

* For the second raw weighted moment T, replacing the shifted, smoothed integrand by x^(−σ) gives L(σ)+o(σ). The unsmoothed shift costs O(σ h^(1/2−σ)) by rescaling x=hy below 2h (integrable logarithms at zero and one) and bounding the remaining difference by a constant times σh x^(−σ−1). The smoothing costs O(h^(−1/2)D_f^((1−σ)/2)) by scaling about h on |x−h|<h/2, with outer cost O(D_f h^(−3/2−σ)). Both are o(σ).
* N equals h^(−1/2) D_f^(-(1+σ)/2)[C(σ)+o(σ)]. For the pure power rescale x=hy and subtract the constant local density on the whole line. The remaining integral against [(1−y)²+z²]^(−1−σ/2) is o(1). After pairing about one the density difference is O((y−1)²), allowing domination. Its limit is zero since at σ=0 the normalized Cauchy convolution of the positive-half-line inverse square root at 1 is Re(1+iz)^(−1/2)=1+O(z²). This formula follows by partial fractions and ∫₀^∞ x^(−1/2)/(x+a) dx=π/√a. Restoring the source multiplier adds relative O(h) locally and O(h z^(1+σ)) on the outer region by its O(x) difference near zero and integrability elsewhere. Since 4w l/A=(1+O(h))/h here, (2) yields the first relation.
* For the residual g in item 1 the limiting subtraction at σ positive is −2^(−1/2−σ) Beta(−1/2−σ,q)=−βL(σ)/(1+2σ). The error is o(σ). Indeed subtract g(x)=a₁√x+O(x^(3/2)) near zero with a smooth cutoff. The remainder shifts by O(h) by integrating its derivative against the paired kernel locally and using the kernel derivative outside 2h. For the √x term divide the shift error by h^(1/2−σ) and rescale x=hy. Its limit is the principal value integral of y^(−1/2)/(1−y) on the positive axis, zero by inversion. Pairing around one bounds the singular part uniformly by a multiple of |y−1|^(−σ), and the subtracted tail is O(y^(−3/2)) uniformly.
* In the pure-power smoothing loss of item 3, after removing the linear term in the paired bracket on the whole positive axis, the remainder is o(z²) before multiplying by h^(−1/2−σ). Indeed dividing by z² gives an integrable majorant by the O(y³) difference at zero and linear growth at infinity. Its limit vanishes since the exact σ=0 paired integral is the real part of −π/√(−1−iz), an odd expansion in z for z>0 starting at −πz/2. The linear term of the loss at σ positive is C(σ) z^(1−σ)/[2(1−σ)]. This proves the second relation.

Finally I(σ)=(π²/2)σ[1−2σ log 2+O(σ²)], L'(0)/L(0)=π/2−2 log 2 and C'(0)/C(0)=−log 2 by gamma reflection and duplication. Taking logs of the two relations gives b and c. The log factors explain why a direct extrapolation linear in σ misses the observed drift.

**Correction recorded.** The first manual evaluation of the p=1/2,q=1/4 endpoint constants in first_constants.py lost a factor two inside the square defining k⋆. The next in second_constants.py restored it but still omitted the square on k⋆ in t⋆. The grid trend exposed the mismatch. The formulas in edge_constants.py now substitute directly into the general result. The original two logs are superseded.

### Fresh endpoint predictions [CERTIFIED ENCLOSURE]

Run python3 -B micro.py j for j=4,6,8 then python3 -B nextedge.py (micro4.log, micro6.log, micro8.log, nextedge.log). These use the tighter contraction method for p=1/2, q=1/4, ν=10^(−j) with radius 10^(−14j−14), starting from rounded leading-law estimates. Write n=14j+14. The precision is 8n+140 trits and the final series length is 5n+95. Including these radii, the estimates [log((1−w_f)/(k⋆ σ²))]/σ+4 log σ are −11.441573398958…, −11.435574644877…, −11.435441691545… to within 10^−12 of each printed value, approaching −11.435439604306… . The analogous estimates for c are −22.180445470702…, −22.165259288654…, −22.164943242379…, approaching −22.164938375369… . The numbers after subtracting b,c and dividing once more by σ in nextedge.log suggest a further logarithmic term. These three folds are additional to the 271 in ledger.log.

## 19. All orders near the escaping peak

The next residuals in nextedge.log led to a simpler coordinate system. In the whole endpoint regime 1/2≤p<1, 0<q<p put

    α=p+σ,  γ=2−2p−σ,  H=σ^(1/α),  Z=σ^(2/γ).

**Convergent form.** There are real analytic functions K,T of three independent arguments at (0,0,0) such that for all sufficiently small positive σ

    1−w_f=H K(σ,H,Z),       D_f=H² Z T(σ,H,Z),

with K(0)=k⋆, T(0)=t⋆. Thus these two running powers account for the logarithms, including those beyond the first correction. Taylor series in three variables suffice. The following coefficient construction gives an independent derivation.

### Splitting the derivative into three analytic pieces

Use the endpoint integral before (3), with z=√D/h and m=2ν=2p−1+σ. Its exact form locally for h,z>0 is

    h^(−α) [σ A(h,z²,σ) + z^γ B(h,z²,σ)] + G(h,z²,σ),

where all three functions inside this expression are analytic at zero. To derive it set x=hy locally, with the power series (1−x/2)^(q−1)=Σ d_j x^j. The pure y^(p+j−1) terms yield an ordinary series in z² and a second series multiplied by z^γ. For clarity the ordinary coefficient of h^j z^(2l) before extracting σ is

    d_j (−1)^l (1+ν)_l/l! times
    Γ(−M) Γ(r) Γ(1+M−r) [sin π(r−M)−sin πr]/π,
    r=p+j,   M=m+2l.

This is the finite part of the signed power integral at z=0. Indeed the pieces below and above one give Beta(r,−M)−Beta(1+M−r,−M) by inversion, first on the common convergence domain 0<r<1+M, −1<M<0, then by continuation. At σ=0 the sine difference vanishes for all j,l. If p=1/2 the sine difference has a double zero, canceling the simple gamma pole and leaving a zero. This explains the factor σ for the *entire* ordinary part.

Here are details ensuring that finite parts give convergent local series. Split the original x integral at x=4h and 1. On x≤4h substitute y=x/h and expand the source there. Outside |1−y|<1/2 expand the kernel in z². Inside that interval pair about one and expand the odd difference of y^(r−1) in powers of the distance u. The elementary integrals needed are

    ∫₀^{1/2} u^(2i+2) (u²+z²)^(−1−ν) du.

Their singular piece is z^(2i+γ) Beta(i+3/2,ν−i−1/2)/2, obtained by scaling and extending to infinity. The remaining part is the ordinary Taylor expansion integrated termwise with power primitives at the upper endpoint (first by subtraction for Re ν>i+1/2, then continuation). Denominators 2i+1−m−2l are uniformly separated from zero near the given m<1. Odd Taylor coefficients of the source on |u|≤1/2 are bounded using the circle |u|=3/4, with growth at most exponential in j. The singular beta factors have at most polynomial growth in i by their consecutive ratio. Hence both local series converge normally on a sufficiently small complex polydisk.

For x≥4h expand the kernel as −x^(−1−m) times the analytic series of (1−v)[(1−v)²+z²v²]^(−1−ν) at v=h/x. On [4h,1] expand the source too and integrate each x power. Denominators j−α−i for v^i are uniformly separated from zero. Upper limits and the integral from 1 to 2 give the analytic G. Lower limits give exactly the regularized tail from y=4 to infinity in the ordinary local coefficients displayed above. Convergence follows from |v|≤1/4, the source series radius 2, and integrability at 2. This also explains why the finite-part prescription is unambiguous at both ends.

### Recovering the merger

Divide the integral by σ h^(−α), set h=H k and z²=Z t/k². The equation for zero derivative becomes

    F=A+(√t/k)^γ B+k^α G=0,

all three analytic functions evaluated at (Hk,Zt/k²,σ). The fold condition is F_k=0 at fixed t. At zero small parameters this is exactly (3) multiplied by k^p, with F_t<0 and F_kk<0 at the optimum. The analytic implicit function theorem proves the representation. At H=Z=0 write a₀=A(0,0,σ), b₀=−B(0,0,σ), c₀=−G(0,0,σ). Then

    K^α=γ a₀/[(2−p)c₀],     T=K² [α a₀/((2−p)b₀)]^(2/γ).

The terms at all higher orders follow from ordinary implicit differentiation.

### Second correction predicted and checked

For p=1/2,q=1/4 write k=k⋆, t=t⋆, b,c as in the preceding logarithmic correction. Let G_C=Σ_{j≥0}(−1)^j/(2j+1)². Then

    log[(1−w_f)/(H k)] = bσ + b₂σ² + o(σ²),
    log[D_f/(H² Z t)]  = cσ + c₂σ² + o(σ²),
    P=11+π²−8G_C−2b,
    b₂=P+13k/36−π²/108,
    c₂=2P+2 log(π/3)−3−2 log 2+5π²/12+4k/3−π²/9.

To reproduce, a₀=I(σ)/σ, b₀=C(σ)/[2(1−σ)], c₀=βL(σ)/(1+2σ) in the earlier notation. The quadratic coefficients of their logarithms are π²/4, 1/2+π²/24, and 4G_C−π²/4−6 respectively by the reciprocal-square series for the trigamma function. Substituting into the H=Z=0 formulas gives P and the first five terms in c₂. Since H,Z are each asymptotic to σ² here, only first partials in h,z² are needed. Dividing each partial by its function value at the origin gives

| function | h | z² |
|---|---:|---:|
| A | 3/8 | −3/8 |
| B | −3/8 | −5/8 |
| G | 5/12 | 0 |

The A row uses the ordinary gamma coefficient ratios above. B uses the linear and cubic terms of the paired density and the two singular beta terms. G uses the first outer coefficients −x^(−1−m) and −(1+m)h x^(−2−m). In coordinates log k,log t the leading F divided by a₀ has derivatives F_t=−1/6, F_kk=−1/2 and F_kt=1/6 (subscripts here denote log derivatives after normalization). The additional normalized perturbation from the table is 2k/9−v²/6 with log k derivative −k/24+v²/8, v=π/3. Solving these two linear equations supplies the remaining terms in b₂,c₂.

Run python3 -B secondedge.py after the three micro runs. For G_C the code uses 200 forward differences in Euler's alternating sum with remainder ≤2^−200, since 1/(2j+1)² is the integral of x^(2j)(−log x) on [0,1] and each signed difference inserts a factor 1−x². At 280 trits the predicted constants are 37.458328923926969… and 75.745159777990384… . After removing the running powers and linear terms, the measured coefficients at σ=2·10^−8 are in [37.458328092137,37.458328092138] and [75.745161043653,75.745161043654]. The wider-scale tests are in secondedge.log. This explains the previously observed drift. Expanding log H and log(H² Z) contributes 8σ² log σ and 18σ² log σ respectively.

## 20. A fractional-power prediction away from p=1/2

For p=3/4, q=1/4, σ=2ν−1/2, the two endpoint powers are 4/3 and 20/3. The constants simplify via gamma reflection and the same complete elliptic integral K₀=K(1/2):

    I=π²/(√2 K₀),     B=8 K₀/(3·2^(3/4)),
    k⋆=[2I/(5B)]^(4/3),      t⋆=k⋆²(3π/5)^4.

The analytic coordinates predict a fractional correction between the first and second ordinary powers of σ. With H,Z as above and logs taken of the scaled observables,

    log[(1−w_f)/(H k⋆)] = bσ + (333/70) k⋆ H + o(H),
    log[D_f/(H² Z t⋆)]  = cσ + (72/7) k⋆ H + o(H),
    b = (4/3)[−2 + (π−log 2−2) − (π/2+2/3) − log k⋆],
    c = 2b + 4(4/3 + π−log 2−2−π/2) + 8 log(3π/5).

Indeed the three logarithmic derivatives of a₀,b₀,c₀ in the convergent expansion are π−log 2−2, π/2 and π/2+2/3 from the beta coefficients. The h derivatives divided by the origin values of A,B,G are 9/8, −9/8, 9/14 by the same ratios. Thus the coefficient of H in the normalized fold function F/I and its log k derivative are 54 k⋆/35 and 81 k⋆/80. The leading derivatives in log coordinates are F_t/I=−3/20, F_kk/I=−3/8 and F_kt/I=3/40. Solving gives the displayed coefficients since Z and σ² are o(H).

Run python3 -B threequarters.py j at j=3,6,9 (σ=10^(−j)), then python3 -B fractional.py. See threequarters3.log, threequarters6.log, threequarters9.log, fractional.log. These use the micro.py contraction with n=15j+10 digits of box radius, 8n+140 trits and 5n+95 final Taylor terms. At σ=10^−9 the squared scale divided by σ^(20/3) lies in [2.119606654397884929,2.119606654397884930], approaching t⋆=2.11960685344780309119… . Subtract the linear log terms and divide by H. The first test at 10^−3 gave 1.947035… and 4.318292… . The two narrower cases were still running at the time of fractional_initial.log. At 10^−9 the measured coefficients lie in [1.9492678358649,1.9492678358650] and [4.2146442628972,4.2146442628973], against predictions 1.949268231530737… and 4.214634014120513… . These three points bring the distinct contraction-certified total to 277.

## 21. Choosing a resolution calculation

For a spectrum with known band limits, first express the half-width in units of half the band span. Its square is D. The shape criterion decides whether there is a threshold to compute. In a symmetric source the center curvature suffices. An unequal source requires both stationarity and vanishing curvature on the weaker side. Near the endpoint the variables of §§18–20 separate the shrinking position scale from the still smaller width scale. The three-moment evolution of §13 then needs only a bounded Taylor step per halving.

At fixed unequal shapes the 271-point sweep orders the merger positions within each of three families. Whether increasing ν always draws the merger closer to the center remains open. The comparison for D_f/(1+ν) controls the first derivative at a fixed position. Ordering the positions also requires the curvature variation along the fold.

A separate consequence of the symmetric calculation is developed in *Which peak corrections are total sizes of branching trees?* The generating equation there explains why the critical rotor width can be computed from the parity of an integer random variable.

## Sources and calculation records

The derivations and calculation records in this draft are adapted from `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/REPORT.md`. The associated entries in `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/RESULTS_INDEX.md` are TH3-1–11, 13–25, 30, 35–43 and 45–53. Resolve script, data and log names in the text relative to `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/` from the Run 109 THREE directory. The original arithmetic uses samcalc 2.1, with exact rational arithmetic and directed trit intervals. The historical manifest `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/SHA256SUMS` covers the retained calculation files, including unsuccessful attempts. The Run 109 source register reproduces the individual artifact lists.


<a id="three-c9"></a>

# Which peak corrections are total sizes of branching trees?

Sean Brady  
26 December 2026

## Abstract

The critical-width series for a smoothed beta density defines an integer law with full support and infinite mean. At the arcsine boundary its parity recovers the rotor transition. We ask when its generating function describes total progeny of a Galton–Watson process. For kernel exponent one half the fifth offspring coefficient gives the exact boundary at ε=0.415140600718043… . Across the two-parameter domain exactly two distributions admit every offspring count except four and five. The proof combines algebraic elimination, finite interval certificates and sign bounds uniform over all later coefficients.

## The smoothing threshold

Start with a symmetric beta source on [−1,1] and response

    R_a(w,D)=∫_{−1}^1 (1−t²)^(a−1)[D+(t−w)²]^(−ν) dt.

For 0<a<min(1,ν+1/2) the two maxima coalesce at zero at a unique D₀>0, as established in *From a slow rotor to the disappearance of a second peak*. Only the center equation is needed below. Write F for the Gauss hypergeometric function, with (b)_n the rising factorial starting at b. To obtain the equation, differentiate twice in w at zero. Up to a negative constant the integral is the beta average of [D−(2ν+1)t²](D+t²)^(−ν−2). Expand at large D in powers of −t²/D. The coefficients after removing D^(−ν−1) are (2n+1)(ν+1)_n/n!, and the normalized even moments are (1/2)_n/(a+1/2)_n. Thus the equation is F(ν+1,3/2;a+1/2;−1/D)=0. Pfaff transformation and continuation to D>0 give F(ν+1,a−1;a+1/2;1/(1+D))=0. In the rotor specialization a=ν=1/2, the substitution t=2sin²x−1 gives D₀=4d⋆ where d⋆ is the critical squared minimum speed in dimensionless units.

## 1. The correction coefficients form a probability law

The threshold expansion led to a discrete distribution. Its support is all positive integers, its mean is infinite and its parity bias encodes the original rotor. This also gives the exact convergence boundary of the expansion.

Take ε=1−a in (0,1), δ=ν−1/2 in (−1/2,1/2) and 0<ε+δ<1. Put κ=1/2+δ+ε and define

    U(s)=F(−1/2,−ε;1+δ;s),
    V(s)=F(−1/2−δ,−ε−δ;1−δ;s),
    W(s)=U(s)V(s)/(1−s)^κ.

The uniqueness needed for the probability identity can also be checked directly. Put x=1/(1+D) and consider the center equation F(3/2+δ,−ε;3/2−ε;x)=0. The constant coefficient is one and every later coefficient is negative because (−ε)_n has exactly one negative factor. Their magnitudes are asymptotic to a positive constant times n^(δ−1) by the gamma ratio formula. Thus the function decreases strictly from one and tends to minus infinity as x increases to one if δ≥0. For δ<0 Gauss summation instead gives the negative endpoint value

    Γ(3/2−ε) Γ(−δ) / [Γ(−ε−δ) Γ(3/2)].

Here −1<−ε−δ<0. In both cases there is exactly one simple root. This argument identifies the scalar threshold independently of the spatial mode count.

In U and V both upper parameters lie between −1 and zero, so the two rising factorials have matching signs at every order. All three have nonnegative coefficients and constant term one, with strictly positive coefficients in W. Define f(y)=y+Σ_{n≥2} c_n y^n by

    y f'(y)=f(y) W(f(y)).

Equating coefficients determines (n−1)c_n from strictly positive lower-order terms. Its radius is

    R=[U(1)/V(1)]^(1/δ),

with continuous interpretation when δ=0. **The probabilities are Pr(L=n)=c_n R^n**, c₁=1. Define

    ρ=[sin(πε)/sin(π(ε+δ))]^(1/δ),   ρ|_{δ=0}=exp(−π cot(πε)).

Whenever 2ε+δ≤1 the original symmetric threshold is

    D₀=−f(−Rρ)=E[(−1)^(L−1) ρ^L].

Here E denotes expectation. The series converges absolutely also at equality. When 2ε+δ>1 it diverges at that argument. The threshold still exists by the mode theorem.

### Proof of the probability law and identity

For δ≠0 the two local Gauss equation solutions at s=0 are U and s^(−δ)V. Dividing the equation by its leading coefficient and integrating the Wronskian derivative gives the Wronskian −δ s^(−δ−1)(1−s)^κ. Thus

    Y(s)=s[U(s)/V(s)]^(1/δ),     sY'/Y=1/W(s).

Equivalently Y=s exp(∫₀^s (1/W(t)−1)dt/t), which also defines the δ=0 case. Its inverse at zero is f. On [0,1) this inverse continues increasingly to f(R)=1, with R=Y(1) finite and positive by the integral. For a direct convergence proof truncate the positive formal series at degree n to f_n. It satisfies y f_n'≤ f_n W(f_n) while f_n<1, by coefficient comparison through n and positivity beyond. Integrating gives Y(f_n(y))≤y. No partial sum can reach 1 before R. Thus the series converges inside R and equals the inverse, and monotone convergence yields Σ c_n R^n=1. Since W(s) diverges at 1, the derivative there is infinite, proving the exact radius and infinite mean. More precisely

    1−f(Rt) ~ [(κ+1) U(1)V(1)(1−t)]^(1/(κ+1))   as t increases to 1

by integrating the equation for Y. Finiteness at 1 follows from the positive excess 1+κ in each Gauss series.

To connect to the physical threshold set s=−D. Apply the connection formula [DLMF 15.8.4](https://dlmf.nist.gov/15.8.E4) to the center equation F(3/2+δ,−ε;3/2−ε;1/(1+D))=0, then the Pfaff transformation [DLMF 15.8.1](https://dlmf.nist.gov/15.8.E1) at D/(1+D). The resulting equation is

    D^δ = C V(−D)/U(−D),
    C = [ε/(ε+δ)] Γ(1+δ)Γ(1−ε−δ)Γ(3/2)
                      / [Γ(1−δ)Γ(1−ε)Γ(3/2+δ)].

This is Y(−D)=−C^(1/δ). By [Gauss summation](https://dlmf.nist.gov/15.4.E20) and gamma reflection, C/[U(1)/V(1)]=sin(πε)/sin(π(ε+δ)). For ρ≤1 the series path on −Rρ≤y<0 stays in −1<f(y)<0 by the strict triangle inequality (both parities have mass) and uniqueness for the ODE away from y=0. It cannot meet a zero of U or V, which would be an equilibrium. Thus inversion gives the physical root by uniqueness. The δ=0 formula follows by continuity of the simple central threshold and the integral for Y (or the zero-balanced formula). At the boundary the inverse continues locally on the negative axis because W there is finite and nonzero. Comparing the two sines gives ρ≤1 exactly for 2ε+δ≤1.

### Evaluating the boundary without division by zero

The two Gauss sums at one have a common factor Γ(1+κ). Cancelling it gives

    U(1)/V(1) = Γ(1+δ) Γ(3/2) Γ(1+ε)
                 / [Γ(1−δ) Γ(3/2+δ) Γ(1+ε+δ)].

Taking the derivative of its logarithm at δ=0, with ψ the logarithmic derivative of Γ, yields

    log R = 2ψ(1)−ψ(3/2)−ψ(1+ε).

The recurrence ψ(x+1)=ψ(x)+1/x and duplication identity ψ(1/2)=ψ(1)−2 log 2 give R=16 exp(−4) at ε=1/2 and the limiting R=4 exp(−2) at ε=0. To pass to δ=0 in the probability identity, each fixed coefficient is continuous by its recurrence. At the endpoint ρ=1, fix a finite cutoff with limiting tail probability below any prescribed tolerance. Continuity of that partial sum and total probability one then control the nearby tails uniformly. Thus the infinite mean causes no loss of probability in taking the limit.

**The rotor is exactly on this boundary.** At ε=1/2, δ=0 the factor ρ equals one. Odd L contributes +1 and even L contributes −1 to the threshold expectation. Hence D₀=2 Pr(L odd)−1. Since D₀=4d⋆,

    Pr(L odd)=1/2+2d⋆ ∈ [0.60524278294899354886,0.60524278294899354887].

The first coefficients before multiplying by R^n are 1, 3/2, 195/64, 1363/192. The mass above 48 is in [0.144794071728,0.144794071729]. The alternating partial sum through 48 lies in [0.209749730030,0.209749730031], while the complete sum is 4d⋆=0.210485565897987… . The parity identity includes the contribution of the entire tail.

### A limiting law and exact reproduction

At the corner ε=δ=0 the generating equation still makes sense, now W=(1−s)^(−1/2) and R=4 exp(−2). With t=2(1−√(1−s)), direct integration gives Y=t exp(−t)/(1−t/4) and s=t−t²/4. Hence

    c_n=[t^(n−1)] (1−t/2)(1−t/4)^n exp(nt) / n,

beginning 1, 1/2, 7/16, 23/48. This explains the first limiting correction coefficients obtained from the singular expansion. The corner law is defined by the limiting ODE, with no claim of a split at a=1.

Run python3 -B law.py (law.log). It computes 48 exact rational coefficients at four parameter pairs by series division of 1/W and Lagrange inversion

    c_n=[s^(n−1)] exp(−n Σ_{j≥1} [t^j](1/W(t)) s^j/j)/n.

The two explicit radii are evaluated at 480 trits. In particular the logged truncations include parity partial sums and omitted probability bounds. The full rotor parity uses the independent peak.py bracket through the proved identity.

## 2. Can the integer law be the size of a family tree?

The correction law yields a further sharp transition in probability theory. Set δ=0 and allow 0≤ε<1 including the limiting law at zero. An ordinary Galton–Watson tree starts with one individual, with each individual independently producing children from the same distribution. Its total size includes the ancestor.

**The law of L above is such a total size exactly for 0≤ε≤ε_b**, where

    0.415140600718043087888640805133 < ε_b < 0.415140600718043087888640805134.

At equality an individual can have every nonnegative number of children except five. The original arcsine example ε=1/2 lies beyond this threshold. This is an exact obstruction to this particular tree representation. The probability law for L itself remains valid.

### Why five matters

Write φ(s)=s/Y(s)=Σ t_n s^n. A probability generating function P(z)=f(Rz) for total size must satisfy P=z g(P), by conditioning on the ancestor's children. Its only possible offspring generating function is g=Rφ. Conversely nonnegative t_n suffice since g(1)=1, and the unique formal solution with zero constant term counts finite trees and sums to one. For nonnegative coefficients convergence up to one follows also by the absolute coefficient bound below. In this case g'(1)=1 from Y'(1)=0.

For κ=1/2+ε, U=V=F(−1/2,−ε;1;s) set

    1−1/W=Σ b_n s^n,    1−(1−s)^κ=Σ d_n s^n,    U²−1=Σ v_n s^n

with indices starting at one. Log differentiation gives

    b_n=d_n+v_n−Σ_{j=1}^{n−1}v_j b_{n−j},     n t_n=Σ_{j=1}^n b_j t_{n−j},     t₀=1.

The first sparse probe (tree.py, tree.log) suggested a failure around the fourth coefficient. At ε=0.436 coefficient four is positive but five is already negative. The recurrence gives

    t₅=43/2560 + 43ε/6144 −1537ε²/12288 −107ε³/2048
                      +2041ε⁴/12288 +821ε⁵/15360.

Indeed all coefficients at index n have degree at most n by the recurrences. Run python3 -B fifth.py (fifth.log) for exact interpolation and 128 rational sign bisections. This polynomial has two sign changes, is positive at zero, negative at one half and positive eventually. Thus only one root lies in (0,1/2), with t₅ negative strictly beyond that root up to and including one half. For ε>1/2, κ>1 gives Y'(1)=Y''(1)=0 by the differential equation, since U and its first derivative stay finite. Nonnegative offspring coefficients would force g''(1)=0 despite g(0)>0 and g'(1)=1, which is impossible.

### Why no later coefficient intervenes

The rest proves sufficiency including the root. Work on 0≤ε≤52/125=0.416 under the condition t₅≥0. Here d_n>0, Σd_n=1. Run python3 -B branching.py. Its 100-trit interval recursion covers this closed interval by 63 subintervals (branching.log). The only conditional clipping is at index five, replacing the endpoints there by their maxima with zero, which encloses every case satisfying the condition. Through index 256 the program certifies the following bounds.

* b_n>0 except possibly indices 2 and 4, with combined negative part ≤1/2.
* b_n≤1.1d_n for n≥32.
* t_n>0 except possibly index 5 and n t_n≤32d_n for n≥32.

Here are tail details for independent verification. Let u_n=[s^n]U. From the coefficient ratios,

    n u_n/d_n = [ε/(2κ)] ∏_{j=1}^{n−1} [1+ε/(2j(j−κ))] ≤1.

For the last bound take ε=0.416, separate j=1 and use Σ_{j≥2}1/[j(j−1)]=1, exp(ε/2)≤1/(1−ε/2). Also u_{j+1}/u_j≤(j/(j+1))^(5/2) when ε>0 by squaring the elementary factor (j−1/2)/j. At zero the positive-index coefficients vanish. Hence Σ_{j≥1}u_j≤u₁+(7/3)u₂<1/4 (bound u₁≤0.208, u₂≤0.416·0.584/16). Therefore Σv_j≤9/16 and Σj v_j≤0.72, using U'(1)=εU(1)/(2κ) by Gauss summation. For m≥128,

    v_m≤3 d_m/m.

Indeed v_m=2u_m+Σu_j u_{m−j}. Sum twice over j≤m/2. The ratio d_{m−j}/d_m is at most m(m−1)/[(m−j)(m−j−1)] by telescoping. Relative to d_m/m the bound for u_{m−j} is therefore ≤1.52 when j≤m/8 and ≤8.2 up to m/2. The sum of u_j for j>m/8 is ≤0.208(2/3)16^(−3/2)<0.0022. This gives 2+2(1.52/4+8.2·0.0022)<3.

First extend the b bounds by induction for n≥257. The recurrence gives Σ|b_j|≤25/7 by geometric convolution since Σv≤9/16. For the subtracted convolution with j≤n/2, d_{n−j}/d_n≤1+7j/n by the same telescoping bound and convexity. Hence this part costs ≤1.1 d_n(9/16+7·0.72/n). For j>n/2 put i=n−j. When i≤n/4, v_j≤7.2 d_n/n, and otherwise v_j≤24.6 d_n/n. Consequently this part costs at most

    (7.2·25/7 + 24.6·1.1) d_n/n

using |b_i|≤1.1d_i in the second range. Subtracting both bounds leaves b_n>d_n/8. Only indices i=2,4 can increase the upper bound, giving b_n≤d_n[1+(3+7.2/2)/n]≤1.1d_n.

Now Σ b_j=1 by taking s to one, hence Σ|b_j|≤2. Since b₁=1/2+2ε≤1.332, the exponential formula φ=exp(Σ b_j s^j/j) gives Σ|t_n|≤exp(1+1.332/2)<6. For n≥257 the j≤n/2 part of n t_n is bounded above by 2·8.2·32 d_n/n. The remaining part is bounded above by 1.1·4.1·6 d_n. Together these are below 32d_n. The lower bound uses the positive j=n contribution and the only possible losses j=2,4:

    n t_n ≥ d_n [1/8 − (1/2)·32·1.04/(n−4)] >0.

This closes both inductions. In particular at ε_b there are no other missing offspring counts.

## 3. Exactly two laws exclude both four and five children

Allow both parameters of the correction distribution to vary. In the full parameter range of the probability-law theorem there are **exactly two** pairs for which L is the total size of an ordinary Galton–Watson tree whose offspring distribution gives zero mass to both 4 and 5. For each pair all other counts occur. Write r=ε+δ and κ=1/2+r.

| r | δ | ε |
|---|---|---|
| 0.42335257641017294151… | −0.16077870013399929981… | 0.58413127654417224133… |
| 0.43395275935793263799… | 0.19206951882427983988… | 0.24188324053365279810… |

Each row is certified to 28 decimal places in double.log. The missing fourth and fifth counts concern **offspring per individual**, while every positive total size has positive probability.

### Finding both pairs and excluding all others

Use the preceding recurrences for φ with U² replaced by UV. Since κ>1 is impossible by the second derivative argument, it suffices to check 0≤r≤1/2, −1/2<δ<1/2, δ<r. For j=4,5 clear the positive denominator

    Q_j=∏_{i=1}^j (i²−δ²)^floor(j/i).

Then Q_j t_j has degree at most j in r and at most deg Q_j in δ. Indeed U_n,V_n each have one factor from each corresponding denominator up to n, and are bounded at infinity as rational functions of δ for fixed r. In every product contributing to index j the indices sum to j. Thus no factor occurs more often than the stated integer bound. This also proves the degree bounds for interpolation.

* Run python3 -B double.py. Exact rational seeds (0.42,−0.17) and (0.42,0.2) supply numerical Newton candidates. First derivatives are propagated together with the values by product and quotient rules in 220-trit balls. In each square of radius 10^−35, the maximum norm of the preconditioned center residual is below half the radius and the row norm of I−H J below 1/2, with H the inverse center Jacobian and J the interval Jacobian of (t₄,t₅). Thus both zeros exist. The logged list called negatives records **lower endpoints** below zero, including the two roots whose intervals straddle zero.
* Run python3 -B exclude.py. The script interpolates the two numerator polynomials at equally spaced rational nodes through the full degrees in both variables. It converts power coefficients a_i to Bernstein coefficients Σ_{i≤k} a_i binom(k,i)/binom(n,i) on the rescaled unit interval. Exact midpoint subdivision alternates axes. Bernstein coefficients of one strict sign exclude a zero by convexity. At the excluded edges δ=±1/2 the boundary coefficients alone may vanish, since all interior basis weights are positive in the δ coordinate. The first strict-only attempt reached a depth guard at the excluded corner (1/2,−1/2), retained in exclude_first.log. Treating that edge explicitly resolves it.
* In exclude.log the 292 leaves split into 180 excluded by coefficient four, 108 by coefficient five, and two in each of the candidate neighborhoods. Each surviving rectangle lies within 10^−6 per coordinate of an interval upper endpoint of the corresponding narrow root enclosure. On larger squares of radius 10^−5 about those enclosures the Jacobian contraction bounds are below 0.096, so two zeros in any such square are impossible. This is a complete cover and includes internal subdivision boundaries.

### Positive probability for all remaining counts

The same induction as for a single exponent works with adjusted constants. Here are the details needed to reproduce the certificate. Use v_n=[s^n](UV−1), and let u_n denote the coefficients of either U or V. The checks in double.py include both root boxes. Through index 512 they certify t_n>0 outside 4 and 5, b_n>0 for n>8, total negative part of b through 512 below 0.65, b₁<1.5, and for 32≤n≤512 the bounds b_n≤1.1d_n and n t_n≤40d_n. For 128≤n≤512 they give n u_n/d_n<1.2.

For either hypergeometric sequence write its parameters as −a,−b,c with a,b in (0,1), c+a+b=1+κ. The consecutive ratio of n u_n/d_n is

    (n+1)(n−a)(n−b)/[n(n+c)(n−κ)] ≤ 1+5/n²  for n≥512.

The quadratic terms cancel on subtraction, and c<1.5, κ<1 bound the remaining linear and constant terms. Thus n u_n/d_n≤1.2 exp(5/511)<1.25 beyond the seed. Adding 1.25/513 for each remaining coefficient sum proves (U(1)−1)+(V(1)−1)<0.53 and Σ v_j<0.58. Gauss summation gives Σ j v_j=U(1)V(1)[ε/2+(1/2+δ)r]/κ<2. These inequalities are checked in double.py. Hence v_m≤5d_m/m for m≥256 by the same split at m/8 and m/2. The total multiplier is bounded by 2.5+1.25(1.52·0.53+8.2·2/32)<5, using the first moment for the part beyond m/8.

Now Σ|b_j|≤1.58/0.42<3.77. In the b recurrence at n≥513 the part with j≤n/2 costs at most 1.1(0.58+14/n)d_n. The rest costs at most (12·3.77+41·1.1)d_n/n by splitting n−j at n/4 as before. This leaves b_n>d_n/8. For the upper bound only n−j≤8 can cause an increase, giving b_n≤[1+(5+12·0.65)/n]d_n<1.1d_n. Thus Σ|b_j|≤2.3 and Σ|t_n|≤exp((2.3+1.5)/2)<7. The offspring recurrence for n≥513 gives

    1/8−0.65·40·1.04/(n−8) ≤ n t_n/d_n ≤ 2.3·8.2·40/n+1.1·4.1·7.

The left side is positive and the right below 40. This proves the two asserted distributions and completes the exclusion.

## 4. Local tail constants and computing rare sizes

Set a=1+κ and M=a U(1)V(1). For the total-size law, including the limiting corner,

    Pr(L=n) ~ M^(1/a) n^(−1−1/a) / [−Γ(−1/a)].

For the branching cases certified above with offspring count B,

    Pr(B=n) ~ n^(−1−a) / [M Γ(−a)].

Thus B has finite mean one but infinite variance. The amplitudes obey a source-independent product law. The total-size amplitude times the offspring amplitude to power 1/a is 1/[−Γ(−1/a) Γ(−a)^(1/a)].

**Proof.** In a complex sector about s=1 avoiding the cut [1,∞), Gauss continuation gives U(s)=U(1)+O(1−s) and likewise V (the excess is a>1, with a possible logarithm at integer excess only in higher order). Integrating Y'/Y yields

    Y(s)/R = 1−(1−s)^a/M + O(|1−s|^(a+1)).

The local inverse therefore equals 1−M^(1/a)(1−z)^(1/a)+O(|1−z|^(2/a)) for the normalized argument z. For instance take the a-th root of 1−Y/R, obtaining a nonzero linear part and quadratic remainder on a sector. For each small target therein a circle of radius a large constant times the squared distance from the origin around the linear inverse gives uniqueness by Rouché. This covers a slit sector of opening greater than π in z. Elsewhere on the unit circle |f(Rz)|<1 by strict positivity of the distribution on all integers n≥1. The ODE continues the inverse analytically there because its right side is analytic in the value and z≠0. For the listed tree cases U,V have no zeros on the closed disk by the bounds on their positive-index sums. Thus g=Rs/Y is also analytic across the unit circle except at one, where its first nonanalytic term is (1−s)^a/M, with 1<a<2. The coefficient asymptotics follow by the binomial formula and [singularity transfer, Theorem VI.3](https://algo.inria.fr/flajolet/Teach/fascII.pdf#page=138). In the arcsine case U(1)=4/π, so the total-size amplitude is 2√2/π^(3/2). At the limiting corner the offspring amplitude is 1/(2√π).

**Calculating the small coefficients.** Run python3 -B tails.py 0 4096 and python3 -B tails.py 1/2 4096. These use the coefficient identity Pr(L=n)=[s^(n−1)](Rφ(s))^n/n. At the corner, exponentiation by the logarithmic coefficient recurrence works (corner.log). At ε=1/2 direct logarithmic recursion lost strict positivity at n=2048 (tails_first.py and arc_first.log). The signed recurrence pays for cancellations repeatedly. Forming Rφ first and squaring truncated polynomials instead preserves the result through n=4096 at the same 320 trits (tails.py and packed.py, arc.log).

For a length-n interval vector let m be its lower integer endpoints, L their absolute sum, w the largest interval width in grid units. Replace convolution of m with itself by three nonnegative squares via 2(m₊²+m₋²)−|m|², with squares here meaning polynomial squares. Pack each into a single integer with radix the first byte power selected by the bit length of L². Every coefficient is ≤L² so no cross-slot carry occurs. Widen the resulting integer coefficients by 2wL+nw² to cover both cross terms and the error square, then divide outward by 3^k. This is an integer implementation of interval coefficient multiplication with a single rounding per output. Truncating at degree n−1 cannot affect the requested coefficient.

At n=4096 the arcsine n^(3/2) Pr(L=n) is in [0.5077920209920524,0.5077920209920525] against the limiting 0.5079490874739277… . At the corner n^(5/2) Pr(B=n) is in [0.2822928942660119,0.2822928942660120] against 0.2820947917738781… . The additional cubed total-size readout n^5 Pr(L=n)^3 is [0.0349569926411591,0.0349569926411592].

## 5. Which tree statistic is observed?

A useful comparison comes from the full binary trees in *How many compatible records survive a running credit test?* (Run 109 THREE, C3). Equal probabilities of zero and two offspring give mean one and variance one. The number of leaves has generating function A satisfying A=(z+A²)/2, hence A=1−√(1−z). A realization with ℓ leaves has exactly 2ℓ−1 individuals. Its total-size generating function is A(z²)/z and gives no mass to even sizes.

The correction law gives positive mass at every positive size. Even in the two exceptional cases the missing counts concern the children of one individual. Total sizes four and five both occur, for example along chains. The two constructions therefore differ in both the observable and the offspring variance. The classification with δ=0 and the two simultaneous zeros above leave the general region of nonnegative offspring coefficients for δ≠0 to be determined.

## Sources and calculation records

The derivations and calculation records in this draft are adapted from `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/REPORT.md`. The associated entries in `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/RESULTS_INDEX.md` are TH3-12, 26–29, 31–34, 44 and 54–56. Resolve script, data and log names in the text relative to `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/` from the Run 109 THREE directory. The original arithmetic uses samcalc 2.1, with exact rational arithmetic and directed trit intervals. The historical manifest `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/SHA256SUMS` covers the retained calculation files, including unsuccessful attempts. The Run 109 source register reproduces the individual artifact lists.
