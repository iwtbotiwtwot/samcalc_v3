# Run 103 · Research guide

Headings point to the original peer documents. Line numbers refer to the files in the linked archive.

## ONE · [peers/ONE/RESULTS_INDEX.md](https://raw.githubusercontent.com/iwtbotiwtwot/samcalc_v3/bee36ab99ca19257ab0ee2946375a41b8ab14ca8/examples/runs/103/peers/ONE/RESULTS_INDEX.md)

- L1 · ONE
- L2 · O22. All 2RC−1 accessible trits from three site-total frames at R ceil((C−1)/3) detectors. FULL4 even rectangles, ten fractional bits and ±0.0005. site_lift.py, site_replay.txt, summary_sites.txt, total_lo
- L3 · O21. Three-step total-power switch on all even rectangles. Exact minimum R ceil((C−1)/3) sites, or R floor(C/3) separated faults with all sites. total_code.py, total_code.txt, total_random.txt, proof in RE
- L4 · O20. Launch deviations ≤10^−8 on supported links, or every link with a threshold variant, preserve O17 with ±0.008 clean channel errors. gate_margin.py, gate_floor.py and receipts. Next sharpen amplitude t
- L5 · O19. All even rectangles, two-step FULL4 readout of OFF or nine sums on every M0 edge with arbitrarily small triggers and faulty integer detectors. switch.py, switch.txt. Next test finite gate thresholds.
- L6 · O18. Dormant edge leakage gives a positive jump with probability 5/9 for uniform lifts at port 8. leakage.py, jump.py and receipts. Next bound supported errors.
- L7 · O17. Local correction of one arbitrary power error per sampled site per trial plus ±0.009 on the other two at four fractional bits. samcalc_tomography.py, noise.py, certify_tomography.py, tolerance.py and 
- L8 · O16. Fixed detector minimum R(C−1)−1 on even R≥6,C≥8, and 12 on 4×4. reduced.py, lowercheck.py, gauge.py, erase4.txt. Next add redundant readout.
- L9 · O15. Optically identical 44/131 preparations read nine labels despite active-axis fallback. taxonomy.py, active.py, active_reader.py and outputs. Next compress the paired code.
- L10 · O14. Three quantized intensity snapshots read every hidden lift modulo the invariant. finalpower.py, finalpower.txt, final46.txt, final810.txt, rectangle.py. Next address active-axis fallback.
- L11 · O13. Three fixed FULL4 trials in six steps suffice on all even squares. fixed.py, fixed.txt, joint.py, joint.txt. Next seek a lower bound or a two-trial design.
- L12 · O12. Four FULL4 shots without register offsets resolve all but one trit for all lifts on even squares. full.py, phasebook.py and outputs. Next combine the asymmetric pulse with a matching.
- L13 · O11. Every lift on even L×L (L≥4) recoverable up to one trit in seven controlled CHIRAL5 resets. anchored.py, parallel.py, rootcheck.py and matching outputs. Next remove additive preparation offsets.
- L14 · O10. Unequal-length optimum 25 steps on reference, 48 lower-bound witnesses. varying.py and checkvary.py with text outputs. Six fractional bits still suffice for single-port reference. general.txt shows de
- L15 · O9. Minimum resets at durations 7,8,9,14,37 are 6,4,3,2,1. choose.py, fastchoose.py, verify_design.py, verify_design.txt and verify13.txt. Next vary the initial lift.
- L16 · O7. One directed intensity with delay ≤3 ticks attains maximal reference resolution in 43 steps. delayed.py, delay15.txt, certdelay.py, cert2.txt. Next quantify measurement precision.
- L17 · O8. Full-field pulse selection and reset tradeoff. survey.py, design.py, repeated.py and matching outputs. Fastest equal-amplitude pair in phase census needs 24 steps, pooled singles seven. Next minimize r
- L18 · O6. Eight-port scalar achieves full resolution with optimal instantaneous support and exact separation margin. reachable.py, sparse.py, replay.py and matching outputs. Next allow delayed discrimination.
- L19 · O5. Same resolution with directed intensities only. masks.py, intensity.py, intensity.txt. Next reduce sensors.
- L20 · O4. Exact CHIRAL5 wave inversion reads 31 hidden trits at 43 ticks for standard initialization. wave.py, threshold.py, threshold.txt, unique.smt2. Next test intensity-only readout.
- L21 · O1. Gear 5 checkerboard closure fiber 9^b 3^d and universal three-way ambiguity. REPORT.md derivation, experiment.py, test.txt, census.py, census.txt. Next isolate wave-only equivalence.
- L22 · O2. Two openings of edge 9,10 cut 81 candidates to three. FULL4 reference pulse. pair.return, pair.submitted.json, native_pair.py and census.txt. Next compare other launches.
- L23 · O3. CHIRAL5 first wave difference at 2 or 20 depending on lift, same 4×4 pulse. census.txt. Next separate phase and intensity detection.

## TWO · [peers/TWO/RESULTS_INDEX.md](https://raw.githubusercontent.com/iwtbotiwtwot/samcalc_v3/bee36ab99ca19257ab0ee2946375a41b8ab14ca8/examples/runs/103/peers/TWO/RESULTS_INDEX.md)

- L1 · TWO · Results by significance
- L5 · T2.23** Quaternion layouts identical through triple order disagree with exact density 4/9. REPORT.md opening, repeat.py, rawquat.py, motif.py, repeat_forecast.md and matching records. Next vary controlled 
- L6 · T2.25** Distinct-scalar equidistribution law, 2048 layouts matched through third order and cubic direction test. REPORT.md many phases, joint.py, crtwords.cpp, crtwords.in, joint.txt, crt2048.txt and crtch
- L7 · T2.26** Decision signal exponents 3 and 5, point-interaction crossover and localized regime. REPORT.md size of signal, margin.py, crossover.py, forecast records and matching outputs. Zero-density detection
- L8 · T2.27** Global crossing theorem at v≥2/3, alternating defect thresholds and three decisions at v=1/2. REPORT.md third decision, alternating.py, third_forecast.md, three.py and matching logs. Next optimize 
- L9 · T2.15** Unique balanced integer minimizer for the largest cycle eigenvalue with arbitrary positive potential scale. REPORT.md latest onset, balance.py and balance0/1/5.txt. Next classify intermediate bound
- L10 · T2.21** Rational jumps exhaust total optimal spectral rise. REPORT.md sum rule, total.py and weak.py. Next sharpen the exponential denominator bound.
- L11 · T2.16** One-unit spectral jump with universal right convergence ratio. REPORT.md one additional write, forecast.md, forecast.py, jumps.py and forecast.txt. Next estimate finite-size rates for the optimized
- L12 · T2.17** Logarithmic compressed Schur evaluator. REPORT.md huge rings, compressed.py, benchfold.py, compressed.txt and timings.txt. Next measure precision versus continued fraction coefficients.
- L13 · T2.22** Half-turn phase reverses the balanced optimum below a sharp weight at budget n−1. REPORT.md phase, twist*.py, flux_predict.md, flux.py and flux.txt. Next settle intermediate twists.
- L14 · T2.12** Exactly one negative mode per directed binary boundary and a collective threshold of arbitrary size. REPORT.md counting negative modes, collective.py and domains.py with matching txt logs. Next ext
- L15 · T2.13** Two short words determine the sharp coupling range for all lengths. REPORT.md sharp interval, strength.py and strength.txt. Next vary the port map.
- L16 · T2.14** Active gap reduction, spectral flow, unique earliest single write and fixed-weight clustering theorem. REPORT.md exact reduction, flow.py, onset.py, jump.py and matching txt logs. Next allow nonuni
- L17 · T2.18** Isospectral port words and optimal modular reader. REPORT.md hidden words and exact recovery, spectraudit.py, reader.py, ternary.py, radix.py, txt records and four native full returns. Next study n
- L18 · T2.19** One real port launch reads all words at capacity. REPORT.md full port, port_prediction.md, portread.py and portread.txt. Next examine recovery with missing readings.
- L19 · T2.24** Noncommuting blind angle and fourth/sixth-order phase response. REPORT.md axes, traces.py, angle.py, angle_prediction.md and txt logs. Next generalize the correlation-order bound.
- L20 · T2.20** Localized defect and pair splitting. REPORT.md missing write, defect_forecast.md, defect.py and defect.txt. Next follow multiple separated defects.
- L21 · T2.1** Sign classification for finite connected simple graphs with unit triangular mediators, diagonal 2 and independent trits. Exactly four branched exceptions, eight maximizing writes each. REPORT.md ext
- L22 · T2.2** Exact optimum selectors on trees and continuous degree law on graphs. REPORT.md topology, forest.py and forest.txt. Next resolve cycle magnitudes away from threshold.
- L23 · T2.5** Critical adjacency determines the grid-loss exponent at degree four. REPORT.md precision section, gap.py and gap.txt. Next classify critical graphs with repeated leading eigenvalues.
- L24 · T2.6** One fractional trit makes all subcubic graphs positive for some settings. REPORT.md fractional trit section. Next check cubic sign counts.
- L25 · T2.7** Induced critical graph determines the linear coefficient. C₅ separates shorter loops favoring an upper write from longer loops requiring all lower. REPORT.md loops, critical.py, critical.txt, cycle4
- L26 · T2.8** Pentagonal tie splitting at h² and h³. REPORT.md pentagon, first_pentagon.py, pentagon.py and pentagon.txt. Next classify multiple interacting pentagons.
- L27 · T2.10** Two coupled writes overcome a strict local optimum. REPORT.md resistance and two-write sections, coalition.py, allcoal.py, coalition_grid.py and matching txt files. Next find an example requiring t
- L28 · T2.3** Two Schur sweeps bracket both extrema over independent writable forest couplings. REPORT.md family, forest.py, forest.txt, spectrum.py. Next support general interiors.
- L29 · T2.4** Scale 5 upper cut failure, original.txt, spectrum.py, witness.submitted.json and pivot.return. Tested repair.py and repair.txt preserve unknown pivots and give exact upper witnesses. Next reuse fact
- L30 · T2.9** Full five-terminal census. REPORT.md census, census.py, psd.py, audit0.txt through audit2.txt and summary.py. 509036 negatives unresolved after scale escalation. Next extend the paired test census t
- L31 · T2.11** Paired Schur witness clears every strict case at ≤12 trits in the five-terminal census. REPORT.md off-diagonal section, paired.py and paired0/1.txt, nulls.py and nulls.txt. Next measure precision n

## THREE · [peers/THREE/RESULTS_INDEX.md](https://raw.githubusercontent.com/iwtbotiwtwot/samcalc_v3/bee36ab99ca19257ab0ee2946375a41b8ab14ca8/examples/runs/103/peers/THREE/RESULTS_INDEX.md)

- L1 · T28 Exact transport costs up to six adaptive versus sixteen fixed Fourier products, 1,458 slots. See report end, higher.cpp, higher.py, higher.json. Find level-seven tests.
- L2 · T27 Transport-only costs exactly three adaptive or four fixed Fourier product readings at 54 slots and spacing 192+554t. See transportwin.md, shelltransport.py, transportwin.json, checkwin.txt. Seek larger
- L3 · T26 Exact adaptive and fixed Fourier product costs on antipodal length 2p^e. See shell.md, powershell.py and powershell.txt. Determine the transport-only cost.
- L4 · T25 Single fourth-order Fourier scalar reconstructs antipodal binary layouts on 2p slots for every odd prime p. Optimal unit projection at p=13. See single.md, projection.json and projectedcheck.txt. Exten
- L5 · T24 Sharp supremum of the cubic reader gap over all repetitions, eleven active constraints in 316 layouts. See sup.md, sup.py, repaired.txt, powercheck.json, extendcube.txt. Seek short near-optimal circuit
- L6 · T23 One optimal projected quaternion cube resolves all 316 antipodal layouts. Degree 2 cannot orient reversals. See quat.md, optimal.py, optimal.json, ic.txt and cross.json. Extend beyond 26.
- L7 · T22 Sharp order four on the full 26-position grid. Three fixed or one adaptive fourth-order sums resolve the transport class after lower orders. See order.md, decks.json, cover.txt, adaptive.txt and tree0.
- L8 · T21 R104 equal-through-third-order exchange histories with bounded versus ballistic transport. One fourth-order motif separates aggregate hops at 44 ticks. See report lead, direct104_*.txt, confirm104.txt,
- L9 · T20 Exposure threshold predicts error tolerance at all 112 bonds for minimum distances 2–5. One-error recovery at 437 rounds, two at 590. See sparse.json, fastcoverage.txt, repair.py, missed.txt. Explain c
- L10 · T19 One bond, exactly 222 fixed hop bits recover either R56 layout and arbitrary nonuniform inventory modulo complement. Current variance law and one-particle threshold. See meter.md, meter.json, actual.tx
- L11 · T18 Equal two-time correlations and opposite winding on R56; third-order extension on R5832; full two-marker census. See report lead, checkhomo.txt, correlate.txt, third.txt, scattering.py, paircount.txt. 
- L12 · T17 Single register B=70 yields a 277-round scattering cycle and exact winding classification by R mod 554. See lead, impurity.py, longverify.txt, delay.txt. Test two-defect interference.
- L13 · T16 Default checkerboard, stationary wave intensity and transient diffusive tracer motion. 96-state model predicts PROJ3/FULL4 split on new 50×22 case. See diff.md, transport.py, summary.txt. Find crossove
- L14 · T15 Reset-free programmable inventory at identical complex wave. Even masks, ballistic streams and LCM returns. See report lead, routing.py, period.txt. Investigate default B.
- L15 · T14 Arbitrary vertical inventory swaps and two-tick public readout using 73/193, independent of hidden B. All equal-size inventories reachable with prepared resets. See robust.py, allregister.txt, router.t
- L16 · T13 Optimal blind decoder, 11 counters across three modes and 123 read times, 4×4 canonical dense code. See decode.py, lower.py, lower.json, universal.txt, frontier.txt. Extend to alternate initial registe
- L17 · T12 Full RC/2 gate word in one layer. 4×4 public counts recover, lose, and recover the payload. See dense.py, public.json, readers.txt and report matching capacity section. Extend readout distance analysis
- L18 · T11 One simultaneous snapshot decodes arbitrary R-bit cyclic words via R register residues. Two byte images suffice for PROJ3 C=20. See twin.py, bytes.txt, tworead.txt, wrap38.txt and report snapshot secti
- L19 · T10 Four equal-intensity phases are necessary and sufficient for arbitrary cyclic front bits under a common pair comparator. See report lead, alphabet.py, alphabet.txt, code.txt, writing.txt. Check storage
- L20 · T9 Stock torus two-transcript law and recurring moving threshold at c=4+6k. See report lead, stockcert.json, stock.py, band.py, small.txt, region.json, front.txt. Next quantify finite absolute floors.
- L21 · T8 Finite jump of 0.29570753 in normalized intensity TV at tick 43 from a single decision. T6 setup phase 0. See certificate.py, cert.json, cut.py and cuts.json. Extend to stock torus.
- L22 · T7 81-tick exact gate-sequence margin for T6. Quarter turns x≈3.50607, continuous phase x≈2.22740. See margin.py, margin.json, replay.py, replay.txt. Follow altered branches.
- L23 · T6 Four equally spaced signals on one arc at tick 4, phase-independent receiver total and stored byte/B/H through tick 79. See travel.py, phase.txt, equal.txt, checkequal.txt and report receiver section. D
- L24 · T5 Finite-range comparator yields schedule-reversible neighbor AND and independent-set trapping on a band. See local.py, allbits.txt, diode.txt, table.txt and report finite-speed section. Study propagation
- L25 · T4 Exact density switch at N=16K for isolated outward-port hexagons, H=1 and uniform active registers, N≥12K. See report lead, hex.py, prediction14.txt, density.txt, instant.txt and leak.txt. Investigate c
- L26 · T3 Winding channel with 162 writes per site per 243 ticks and identical intensity to a freezing preparation. See REPORT.md active channel section, seam.py, orbit.txt, active.txt, synced.txt. Test explicit 
- L27 · T1 Equal directed intensities select trapping or release on two clean hexagons. REPORT.md, trap.py, trap.txt, early.txt. Characterize post-opening confinement.
- L28 · T2 Two alternating faces span each zero-sum component on this support. prepare.py, faces.submitted.json, rank.txt. Extend to larger patches.

## FOUR · [peers/FOUR/RESULTS_INDEX.md](https://raw.githubusercontent.com/iwtbotiwtwot/samcalc_v3/bee36ab99ca19257ab0ee2946375a41b8ab14ca8/examples/runs/103/peers/FOUR/RESULTS_INDEX.md)

- L1 · FOUR | Results by significance
- L3 · F22. Perfect restored eight-bit code with a fixed action bit and two selectable phase predicates. One phase test fails at all horizons. perfect_reader.py/log, two_28_468.json, lower.py/log, twophase.py/log
- L4 · F27. One arbitrary wrong bit including corner corrected with the minimum 12 answers, 20 turns achieved. robustfast.json, validate_lie.py/log, reroute.py/log. Next handle physical turn faults.
- L5 · F28. Fixed F22 detector family needs 13 answers when the corner is fallible. fixed.cpp and fixed*.log, protect.py with robust.log, all_thirteen.py/log. Next identify a minimal extra predicate.
- L6 · F29. Keeping robustall.json splits requires exactly 22 detector settings plus corner. Two 22-turn constructions. free_cover.py/log, predicate_cover.py/log and covered_route.py/log. Next vary the tree.
- L7 · F24. At fixed eight-bit output, bounded phase error changes minimum turns from 6 to 8 to impossible, thresholds atan(1/3) and atan(1/2). angular.py/log, angleplan.py/log, angleverify.py/log, jitter.py/log.
- L8 · F25. Nine answers remove phase-angle measurement entirely. Eight turns and twice-action 28 jointly attained with dark flag and programmable action. pruned.py/log, pruned28.json, verify_short.py/log. Next c
- L9 · F26. One adversarial wrong answer corrected with 11 detector bits plus trusted corner, hitting the sphere bound. lies.py, lie0fixed11.json, validate_lie.py/log. Next combine phase jitter with faults.
- L10 · F19. Adaptive restored tile readout jointly minimizes worst turns (6) and twice-action (24), using ternary channels. ternarycost.py/log, coarse1.json, replay.py. Next allow turn faults.
- L11 · F18. XYZXYZYY returns all 256 bytes intact and reads them with one corner bit, two phase trits and eight action trits. tile_reader.py/log, sequence.py/log, phase_lower.py/log, dark.py/log and simple.py/log
- L12 · F20. Fixed binary phase/action partitions reach 6 turns and twice-action 24. Only four action subsets permit six-turn adaptive readout. binary.cpp, bit1.log, bit4.log, tiny.py/log. Next reduce controller s
- L13 · F21. Restoring six-turn adaptive tile tomography requires exactly eight fixed binary phase/action queries beyond one corner bit. Worst twice-action 24 simultaneously. readback.py/log, capbits1.json, bits.p
- L14 · F23. Restoring occupied bytes alone leaves six-turn minimum but lowers optimal twice-action to 20 with adjustable offsets. stable.py/log, stable_verify.py/log, globalcost.py/log. Next test compressed measu
- L15 · F7. Arbitrary complex fields with a common reference yield equally spaced direct intensities for one complete quarter-turn group only. REPORT.md, quartets.py/log, primecheck.py/log. Next quantify the unavo
- L16 · F4. Optimal one-ring readout, 90 classes for adjacent launch at n=4 and Euler construction for 4|n. REPORT.md, single.cpp/log and euler.py/log. Next classify all longer optima.
- L17 · F17. One equality-pattern trit repairs arbitrary tie order in all 94,464 moving-wave records, and one bit cannot. ties_all.cpp/log, colors.py/log, codes.txt and trit_verify.py/log. Next minimize auxiliary 
- L18 · F16. On THREE dense records weak ranks need 12 sensors, strict sorting with arbitrary ties decodes from tick 33. ordinal.py, orders.cpp, rankverify.py/log, untied.cpp/log, erase.cpp/log. Next thin the layo
- L19 · F15. Exact gain-uncertainty plateau from 2% through 2.5%. frontier.py/log and plateau.py/log. Maximal boundaries in plate_edges.py and plate_edges.log. Next test drift across multiple readings.
- L20 · F13. Optimal independent multiplicative tolerance √1022/572 for the uniform adjacent-launch quadrature alphabet. gain_certificate.py/log, gain.py and optimize.py. Next couple gain and additive errors.
- L21 · F14. With unknown common gain, optimal independent relative error is about 0.925874%. projective.py/log, projective_verify.py/log. Next map the remaining calibration frontier.
- L22 · F9. Exact minimum span at unit decision gap for strong common reference and free fields, with unique reverse matching. REPORT.md, matching.py/log, span.py/log, exactspan.py/log. Next locate first matching 
- L23 · F8. Exact strong-reference minimax ladder deviations L(L−1)/m for free fields and 288/m at L=16 for the adjacent launch. REPORT.md, defect.py/log. Next weaken the reference threshold.
- L24 · F10. Max normalized direct gap 1/268 through W=2048 and local congruence criterion. spacing.cpp, spacing2048.log, checkspacing.py/log and congruence.py/log. Extension to W=4096 gives 8/2143, see high.log a
- L25 · F12. Joint raw detector decoding reduces 16n−1 worst-error midpoint ties to the unavoidable one. receiver.py, tie.py/log, joint_test.py/log, reflected_test.py/log. Next study correlated channel errors.
- L26 · F11. Tested table-free inverse and noise ties for the Euler receiver. receiver.py, receiver_test.py/log. Next compress joint inversion.
- L27 · F5. Mixed block construction gives at least 2^k inequivalent optimal rings of length 4k. blocks.py and blocks.log. Next classify compatible block joins.
- L28 · F6. One-ring unit reference plus adjacent unit launch has sharp single-intensity peak 320. cycle.cpp/log and direct.py/log. Next bound the peak for longer rings.
- L29 · F3. Balanced quadrature achieves optimal 16n-level spacing at fixed ring weight norm for separated unit launches, n divisible by four, d odd. REPORT.md and balanced.py/log (n=4). Next classify non-coprime 
- L30 · F1. Minimum peak 250 for 64 distinct Gaussian integer intensities, fixed three-unit launch. REPORT.md, pack.cpp, pack.log, verify.py, verify.log. Next vary launch amplitudes.
- L31 · F2. Reference removal and site alignment each reduce uniform information to 15/4 bits for this receiver. verify.log and *.return. Next distinguish unavoidable from wiring-dependent losses.
