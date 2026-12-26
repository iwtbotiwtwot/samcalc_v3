## Consolidated manuscript list

Shared sections are indexed in peer_sections.tsv, built by peer_map.py from the peer reports. Repeated references mark distinct uses of one result. In particular FOUR M4.90 supplies the necessary condition in ONE-J and the premise for the phase constructions in FOUR F3.

The 19 original ONE working titles are now sections of ten papers led here and two shared papers led in the other peer reports. Start with **ONE-A** for the controlled tree experiment or **ONE-J** for the processing-order result. Papers A through F concern inverse problems outside SAM. Papers G through J develop SAM arithmetic and the associated analytic methods. P numbers below refer to the preserved ONE working list. The M entries following the crosswalk contain equations, evidence and open questions. Each R number identifies a run. Source IDs without another peer designation belong to ONE.

### ONE-A · Which junction controls distinguish every port on a chain?

**Priority** highest. **Question** Can a sensor be localized when arbitrary groups of junctions share a stiffness?

**Lead results** A fixed periodic labeling admits aliases even at maximum degree three. A single boundary between two nonempty constant blocks suffices. Four intersecting sweeps cost 4(m+n) readings for known block sizes m,n at generic settings. For designs without a single cut, the repeated-class alternative uses four rational sweeps or two sweeps over a fixed algebraic field.

**Outline** 1. Port symmetry and the repeated-word obstruction. 2. Determinant visibility across the cut. 3. Reconstruction and sweep selection. 4. Alternative class assignments and stopping. Appendix on refused pencils and exact Schur reduction.

**Strongest worked example** The same 28-vertex tree gives identical periodic readings at ports 2 and 5. The four-sweep replay uses 32 settings per port and distinguishes exactly 23 symmetry classes among 28 placements. Compare M39, M43 and M48 before using the finite single-load choice in M70.

**Sources** P01, P03 and the periodic question of P05. M29–30, M35–48, M70. R105 ONE-27–32,46,49a,49d,50–51,57–57b. The static control count assumes a boundary can be installed. The M47 replacement rule handles invisible slice poles.

### ONE-B · Recovering a branching tree from repeated path loads

**Priority** highest. **Question** What can one unknown sensor recover when each directed path shares a control?

**Lead results** The directed-path protocol recovers every junction and gap by changes to one path at a time. It uses a reference junction and a different assignment from the terminal-tag theorem. Two rational reference settings suffice even through cancellations. A single exact cubic-field value replaces the reference triple under rational inputs. A common rational subbox preserves a positive fraction of every distinguishable pair's continuous maximum for fixed family bounds.

**Outline** 1. All-but-one terminal tagging and the two-omission obstruction. 2. Directed paths, ancestors and leading coefficients. 3. Calibration by parity, two-child curvature and the one-child gap bound. 4. Algebraic-coordinate and rational load choices. 5. Separation probability and sensitivity. Appendices on cancelled modes and the unrestricted pencil counterexample.

**Strongest worked example** The 36-site replay identifies the internal sensor on AB–ABC. The baseline 684 readings, the 457-reading anchored replay, the 456-reading unanchored replay and 228 cubic readings use different observation models. The last reports three exact field coordinates per reading.

**Sources** P02. M5, M49–52, M61–69, M103. R105 ONE-33–39,46–48,53–57b with ONE-28–32 as chain background. FOUR M4.76–86 in ../FOUR/REPORT.md, including sensitivity, rational avoidance, total-degree bounds and the sparse-family control. M69 gives the individual-degree alternative.

### ONE-C · When identical echoes separate under a change of drive

**Priority** highest. **Question** Which changes to the observation distinguish networks that agree under adjacency evolution?

**Lead results** Combine the one-junction classification with calibrated real and lossy probes, then compare synchronous programmable updates. At two junctions asymmetric control changes the resolution scale from z^(2L) to z^L. The universal repeated-bias question remains open.

**Outline** 1. Echo twins and the deleted-polynomial test. 2. Known topology versus unknown arms. 3. One real or complex reading and its noise budget. 4. Programmable depth and fixed-bias controls. Appendix on loss of numerical separation.

**Strongest worked example** The first equal-order pair among rooted trees occurs at nine vertices. Two updates at bias five yield 4/17 and 3/13. The exact disjoint-interval threshold is ε<1/442. Use the L=1024 contrast in M33 for the precision discussion.

**Sources** P04–05. M31–35. R105 ONE-01–27,39–45,49b–d,52. The periodic-label subproblem moves to ONE-A.

### ONE-D · How many readings can witness a failed decay fit?

**Priority** highest. **Question** How does restricting a continuous family of positive decay factors to a dictionary change the smallest witness of infeasibility?

**Lead results** Closed finite interval data have a sharp 2k+1 local-to-global test under the compact continuous model. On a dictionary of G factors the necessary number has linear, quadratic and cubic orders at k=2,3,4. The sign-count argument limits the current cubic encoding at higher k.

**Outline** 1. Ordered minors and positive exchange. 2. Irregular samples, exposure gates and small witnesses. 3. Erasures and branching. 4. Grid slicing and balanced shifts. Appendix on large compressed constructions and the open k≥5 exponent.

**Strongest worked example** Seven readings preserve the 108-sample three-source distance within 10^−79. Contrast the 127-factor dictionary requiring 1,024 upper readings. The latter witness would be impossible in the continuous model.

**Sources** P06–07. M3, M21–22. R104 ONE-03–06,20–32,48. Keep the 10³⁹ inequality construction separate from enumerated comparisons.

### ONE-E · Allocating precision across a positive trace

**Priority** highest. **Question** When can a whole-reading design attain the divisible precision optimum, and how does the best block move with budget?

**Lead results** A positive log-concave budget gives contiguous integer optima. Positive quadrature nodes give the six-start restriction, and a narrow factor band forces nesting. In the geometric relative-width family only four binary protection densities attain the limiting divisible optimum.

**Outline** 1. The weighted Hankel corner. 2. Continuous and whole-reading protection. 3. Interlacing across budgets. 4. Gaussian parity and asymptotic densities. Appendix on inconclusive pivots and the nesting search.

**Strongest worked example** Unit sources at 1/8 and 3/4 attain 13/80 by splitting one unit of protection. The best unsplit threshold is about 0.161650805. Pair this with the 14,000-schedule nesting search and preserve the broad-band question.

**Sources** P08–09. M23–25, M27–28. R104 ONE-01–02,06–19,49. The relative-error counterexample marks the scope of the contiguous-block theorem.

### ONE-F · Recovering a mixture from threshold curves and landmarks

**Priority** high. **Question** What is recoverable when the instrument saves thresholds and only selected raw readings?

**Lead results** Separate the finite-delay identification theorem under affine independence from the full-rank finite-window landmark theorem. An adjacent raw pair plus every sliding triple threshold suffices universally in the latter model. Certain separated masks have exponentially many completions.

**Outline** 1. Threshold quotients and projection. 2. Peeling factors and tied bases. 3. Reciprocal duality and blind gain. 4. Adjacent landmarks, folds and ambiguity. Appendix on denominator limits.

**Strongest worked example** Recover five sources using the two proposal delays and 198 additional checks. Compare the 46-reading construction with 32,768 physical completions. The masks and hypotheses differ.

**Sources** P10. M4, M26. R104 ONE-33–47, retaining ONE-36,40,47 as method controls.

### ONE-G · Marked arithmetic measurements from a single coefficient to an extreme value

**Priority** highest. **Question** How do the inverse and marked coefficient records report poles, and what does a threshold exceedance mean at a random height?

**Lead results** The sparse Taylor and reverse Hankel laws identify spectral scales. The logarithmic derivative changes the role of multiplicity. For the marked record the corrected variance asymptotic is 1/(4√(πn)), with separate fixed-frequency and moving-height conclusions.

**Outline** 1. Jump and inverse-jet formulas. 2. Confluent spectra. 3. Marking and proportional differences. 4. Local Gaussian limit and large deviations. 5. Continuum maxima. Appendix on coefficient precision and the corrected variance.

**Strongest worked example** The eleven inverse-jet observations reach order 256. At frequencies 0 and 14 the scaled squared ratios floor to 0 and 492488982 respectively. Use the 3127/200 marked control to show how a change of statistic affects the threshold.

**Sources** P11–12. M55–56. R107 O1–20 including lettered variants. R108 O7–13 supply companion thinning arguments in ONE-H. ONE-I uses a different measurement of multiplicity.

### ONE-H · From square contributions to local prime products

**Priority** highest. **Question** Which positive prime measurements retain the zero boundary when the observation band is narrowed or its weights rounded?

**Lead results** The earlier concentration argument has a bounded exponent. Positive annihilation repairs the transfer. The binary product uses primes up to 4n, while the base-54 construction uses primes up to 2916n and gives an all-index digit budget 2862n². Both give criteria for ordinary RH. Independent arithmetic passage remains open.

**Outline** 1. Marked variance and prime-power layers. 2. Transition constants on RH. 3. Tail correction and positive transfer. 4. Binary product, floor loss and sparse blocks. 5. Base-54 dilation. Appendix on prime sweeps and failed controls.

**Strongest worked example** Five late quadratic blocks move from one pass to five under the extended cutoff in R107 O35. Contrast the corrected R108 O17 startup comparison and the unrounded margin minimum at 896635867827 on [4096,2⁴⁰]. These calculations use different comparators.

**Sources** P13–14. M1–2, M6, M57. R107 O21a–35b, R108 O1–24,62,67–68,70–73. Moving-weight resonance is developed separately in TWO P11.

### ONE-I · Recovering the spectral edge from digit histories

**Priority** highest. **Question** How much can be recovered from prime-product digit deviations after sparse sampling and corruption?

**Lead results** Absolute digit moments have growth exponent p(1+Θ). The corrected transform recovers residues and multiplicities. Linear interpolation on cubic sites reaches the line. A stratified fourth-power design does so almost surely. M18 and M20 give distinct adversarial error bounds.

**Outline** 1. Absolute moments and independent clocks. 2. Attainment and the leading almost-periodic signal. 3. Meromorphic continuation, scaled aliases and triangular correction. 4. Sparse grids and imputation. 5. Adversarial corruption. Appendix on growing-prefix Hankel inversion, leading into TWO P17.

**Strongest worked example** The hidden smooth pulse of width X^(5/6)/8 disappears within the allowed replacements at the boundary yet changes the Mellin pole at 1/2. This is a control for the smoothness model. The measured finite spectral examples belong with TWO P17.

**Sources** P15–16. M8–20 with M1 as input. R108 ONE O15,17, THREE T86–87, FOUR F172. TWO P17, “Recovering a zero band from late corrupted cubic samples”, owns the finite-band receiver and uses M12–15. M10 is the bridge to THREE's run-length paper.

### ONE-J · The cost of processing a paired arithmetic history

**Priority** highest. **Question** How much quadratic cost can an insertion schedule save while controlling its largest intermediate energy?

**Lead results** For peak B and total normalized squared jump cost Q, M77 gives liminf log(BQ)/log log X≥2Θ−1 even with new pairings at each cutoff. M78 adds a height-dependent bound, sharpened in M99–100 to a cubic height penalty. M101 gives BQ≥(11.76608382765−o(1))log log X for every matching. Consecutive pairing has BQ≥(23.77672691516−o(1))log log X. Ascending orders with a reserved final interval have BQ=X^(1+o(1)) by TWO M2.98–101. For Θ<2/3 R108 ONE O60–61 give sharp leading costs without a peak constraint. Bounding BQ by a subpower of log X on an unbounded sequence remains open.

**Outline** 1. Ascending energy, its maximum and its dependence on the pairing. 2. Splitting and terminal recovery. 3. Random clocks, sorted distances and reuse of orders. 4. Signed-integral lower bounds and the zero edge. 5. Compact limiting prefixes and phase constraints. Appendices on masks, geometric cost and dense early insertions.

**Strongest worked example** At X=4194304, ascending and three-quarter split orders give BQ about 14559.465 and 581.887 with the same terminal energy 17.5322087. The reduction does not change the full exponent of this class of schedules. Include R107 THREE T12's independent peak position X/y≈14.385544199422802.

**Companion example for section 2** Compare the split order with a schedule that inserts (5,7) after an even number X^(2/5+o(1)) of internally paired primes near X^(2/5). With no earlier core, feasible band degrees 0, 1 and 2 have energy exponents 0, 2/5 and 4/5. The delayed pair forces BQ≥X^(4/5−o(1)). This follows from 109-THREE-63 in ../THREE/REPORT.md. The predecessor has the same exponent at X and X/5, and the two dilations in the jump have relative norm at most √(5/7). The relative cost therefore has exponent zero. Follow with 109-THREE-64 for delayed large pairs and M81 for the full intervals of boundary exponents. Use THREE 65 for the narrow-band integral and M82–83 for fixed width. Opposite quantiles minimize cost at fixed marginal flow. With two clusters the same limiting energy path permits a 6/5 ratio of costs. THREE 67 gives the sharp fixed-flow factor, M84–90 give the three-block optimum and its jump to 44.25% like pairs at T≈2.848161785, and THREE 66 treats two scales with cancellation. M95–98 and THREE 73–74 give sharp peak and cost comparisons including equal window exponents. M91–93 give the prime replay and the fixed rival that wins below the limiting threshold at finite scale.

For the general band comparison cite M2.113–121 in ../TWO/REPORT.md. For core exponent e, band scales aᵢ and counts X^(bᵢ+o(1)), use D=max[2Σhᵢbᵢ−A+(1−A)e] over nonnegative integer tuples with A=Σhᵢaᵢ<1. Retain the exclusion of A=1, the separate core pairing and the unit weights of the schedule application. M2.118 extends the unique maximum argument when maximizing tuples at each common scale have the same degree parity. For core exponent zero, M2.125–128 replace unsigned counts by the largest signed staircase energy across product scales, including cutoff products. Rank matching opposite signs computes that energy by interval overlaps. This matching measures an existing signed record. M82 instead chooses prime partners before computing the record. Opposite signs at different scales are allowed. M2.121 illustrates this with singletons, so use it to explain the exponent theorem separately from the paired example. M2.122–124 resolve M2.117 by same-scale cancellation even away from the cutoff. Singleton weights give energy exponents (2−4δ−η)/(5/2) for sufficiently small δ>0 and 0≤η≤δ at unchanged band masses and terminal value. Compare M81, where internal pairing and the cutoff alone produce an interval without opposite signs at one scale.

**Sources** P19, M7, M60, M71–102, M104, R108 ONE O47–61,63–66,69,74. TWO P18 M2.98–106 is incorporated here. Cite TWO P11 M2.107–110 and M2.113–127,129–131 for active and complementary energies and signed packets, with processing corollaries M2.111,128 in ../TWO/REPORT.md. THREE R107 T1–13 and R108 T14–41 and T73–74 contribute prefix, omission and terminal measurements, with 109-THREE-56–60 in ../THREE/REPORT.md for variable pairings and radial tests. FOUR M4.55–56 supply geometric comparisons and M4.90 the phase condition in ../FOUR/REPORT.md. The remaining phase optimization stays in FOUR F3. The active-mass measurement in TWO M2.111 connects to the order obstruction. TWO P11 supplies the general weighted argument and the correction to R107 TWO T24.

### Shared sections led by other peers

**THREE C2 · How far apart are two sign records of the same zero edge?** receives P17's M53–54 as the scoring correction and M58's square-clock readout as a separate comparison section. The central question is which compatible record is closest to the rotation measurement. Include the 1101101 tie before the weighted distances. Keep the marked square-clock step word and THREE's divisibility word distinct. Sources include R108 ONE O25–34, THREE 36–43 and FOUR M4.65–68,74. The transfer to pairings in O35–41 connects to FOUR F3.

**FOUR F3 · Selecting frequencies with permanent prime pairings** receives P18 M59 and the paired part of M58. The central question is which phase and energy changes a completed matching can achieve. Use the two-frequency mask table at X=2²⁶ with the contraction hypothesis stated. Sources include R108 ONE O35–46 and FOUR M4.90–96. ONE-J uses the necessary phase condition, and FOUR retains its optimization.

### Which statement goes into the manuscript?

Use the following guide when moving from a source entry to a manuscript. Each run number applies to the IDs immediately following it. M numbers without a peer prefix refer to the register below. The historical status stays attached to the original attempt.

|Paper|Statement to carry forward|Where the earlier attempt belongs|
|---|---|---|
|ONE-A|Specify the arrangement of the controlled junctions. M37 resolves the periodic question in R105 ONE-51 by an exact alias. The two contiguous blocks use a different arrangement.|R105 ONE-32 changes the common load to degree minus two and separates the tested pairs. M38 records the refused full matrices. Use M39–40 for the reduced calculations.|
|ONE-B|Apply the spectral condition of R105 ONE-46 before using positivity. M62–64 give the reconstruction and calibration setting.|R105 ONE-47 has a negative diagonal on 39 sites at x=5/2, u=0. Keep it beside the corresponding positive cases to show why the domain matters.|
|ONE-C|Keep a tick-dependent drive distinct from repeating the first bias. The latter remains open for arbitrary depth in R105 ONE-12 and M35.|R105 ONE-06 records missed variable-degree aliases. ONE-15,24 record the factor search and early brackets. ONE-39,43,44 explain cancellation and normalization in gap measurements.|
|ONE-D|Distinguish continuous support from a prescribed grid. The exponent interval for k≥5 in M21–22 remains open.|R104 ONE-27,28 concern the grid gap and numerical resolution. ONE-32 records the Newton seed that left the physical domain after four deletions and the independent integer check.|
|ONE-E|Separate contiguity at one budget from nesting across budgets. Use M25,27–28 for the evidence and the restricted result.|R104 ONE-11 gives the enumerations. ONE-18,19 preserve earlier execution faults. For ONE-49 an inconclusive LDL step leaves the sign unresolved. A pivot with strictly negative upper endpoint certifies a negative direction.|
|ONE-F|State affine independence and finite-window rank in their respective theorems. The numerical proposal method leaves tied residual bases and a general precision guarantee open.|R104 ONE-36 missed a coefficient at denominator cap 10¹⁰ and recovered it at 10²⁵ with exact checks. ONE-40 records the empty product fixed in ONE-39.|
|ONE-G|Use the integrated coefficient 1/(4√(πn)) throughout R107 O14–20.|R107 O14p keeps the earlier double value. O3b,d preserve display limits. O12–13 give finite inverse jets and differences.|
|ONE-H|Use R108 O1–6 for the repaired concentration argument and O16 for the two-unit log enclosure through 65,536. The first shell allowance covered only one of flooring and tail.|R107 O21a,b, O28b,d, O31a,b, O34a–c and O35a keep binning, precision, phase, prime versus integer, acceleration and cutoff records. In R108 reading 03 line 1520, use the 96-bit accumulation for close sites and retain the 80-bit attempt.|
|ONE-I|Keep the digit growth equivalence separate from the independent bound requested in R107 O4 and M2.|Read the finite receiver examples with their sampling and pole hypotheses. A finite reconstruction supplies no bound uniform over future cutoffs.|
|ONE-J|Use M73 for consecutive pairings and M77–78 for varying pairings. M80 locates the independent estimate still needed.|M74 replaces the preliminary 0.65 by 0.389182528… through 55. Divergence of BQ/log log X for the proposed infinite-prefix argument remains open.|
|THREE C2|Under the off-line zero hypothesis, use 1/4 for unit Hamming costs. Use 0.183700… only with free even insertions.|M53–54 retain the omitted insertion charge and the width-128 recheck.|
|FOUR F3|Separate the necessary condition used by ONE-J from the constructive permanent matching under the stated contraction assumption.|M58–59 locate the transfer and the finite two-frequency example.|
