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

