# THREE | Six proposed manuscripts from Runs 104–105

The six papers below address external mathematics. The identifiers 3-P1 through 3-P6 count papers. Letters A–Z identify the retained Run 106 results and working sections R106-3A through R106-3Z. TH3 numbers refer to Run 104 THREE and T3 numbers to Run 105 THREE. The evidence register preserves all 141 entries from these two indexes, plus the six supporting records T2-C, T105-A/P and F105-81/83/84. Relative paths in that register resolve from the directory printed above each source group.

**Reading order.** P1 supplies the critical width that generates the distribution in P2. P3 follows three ways to measure trapping, through its physical decay, arithmetic clock and observed paths. P4 selects an observation time when two survival curves are known. P5 and P6 invert survival data under different error models. P5 is the lead new synthesis for exact inverse measurements. P6 is the corresponding experiment with finite particle budgets.

## Drafts included in the report

[Open the six reading editions](manuscripts/index.html) or [browse the full collection](../ONE/COLLECTION.html). Each HTML manuscript also opens independently offline.

| Paper | Standalone manuscript | Main subject |
|---|---|---|
| 3-P1 | [When two peaks become one](manuscripts/3-P1.html) · [Source](manuscripts/3-P1.md) | Beta smoothing, folds and the rotor |
| 3-P2 | [Family-tree sizes](manuscripts/3-P2.html) · [Source](manuscripts/3-P2.md) | Critical-width probabilities and offspring |
| 3-P3 | [What a stopped path reveals](manuscripts/3-P3.html) · [Source](manuscripts/3-P3.md) | Decay rates, arithmetic and observed paths |
| 3-P4 | [When to measure survival](manuscripts/3-P4.html) · [Source](manuscripts/3-P4.md) | Timing a contrast against a line |
| 3-P5 | [Three survival readings](manuscripts/3-P5.html) · [Source](manuscripts/3-P5.md) | Inverse measurements and drift |
| 3-P6 | [The particle cost of learning ring size](manuscripts/3-P6.html) · [Source](manuscripts/3-P6.md) | Binary observation and statistical design |

The manuscript assembly script is write_papers.py. Each manuscript gives its own assumptions and derivations. The source register below retains the original computational evidence separately. The correction AA belongs in 3-P5 and the free-clock derivation AB in 3-P3. The later observation protocols in TWO-P5 address the distant-site problem.

## 3-P1 | When two peaks become one in a smoothed beta density

**Unconditional · highest · analysis and mechanics.** Which sources can produce two peaks, where do the peaks merge, and how does the weaker peak disappear near the endpoint? For beta shapes p≥q>0 on [−1,1] and kernel (D+s²)^−ν, ν,D>0, a split exists at some width exactly when p<min(1,ν+½). Equal shapes meet at a quartic maximum. Unequal shapes lose the weaker peak in a single fold. In the latter case at fixed ½≤p<1, q<p, σ=2ν+1−2p↓0, the squared fold width scales as σ^((2−p)/(p(1−p))). The two singular limits in D require distinct expansions.

**Section outline**

1. Derive the arcsine density directly from the rotor transit and identify D=4d.
2. Establish the symmetric and asymmetric phase diagrams. Treat matched exponents as solvable examples.
3. Derive the bias cusp, the symmetric critical crossover and the asymmetric escape expansion.
4. Compare the certified folds. Put moment transport, tail control, lost precision and corrected signs in the methods appendix.

**Worked example.** The rotor transition is d*=0.05262139147449677443… with U=0.86043668612567826958… . Direct angular sums supply a check independent of the response reduction. Contrast this symmetric value with the Lorentzian fold for shapes ¾,¼, where h_f lies between 0.104941125878810227794024469040 and 0.104941125878810227794024469041. The 271 main-grid and six endpoint certificates support the methods appendix. Ordering of fold positions over all ν remains open.

**Sources and homes.** B opens the paper, C is its main theorem section, D is the asymptotic section, F is the methods appendix, Q contributes the ordering question. TH3 1–11, 13–25, 30, 35–43, 45–53. Reuse TH3 26 only as a pointer to P2. Artifacts expand under B–D and F.

## 3-P2 | Which critical-width distributions are family-tree sizes?

**Unconditional · highest · probability and generating functions.** When does the inverse series from P1 give a probability law, and which laws admit an ordinary Galton–Watson representation? For 0<ε,ε+δ<1 and |δ|<½ the normalized coefficients give a positive integer law of infinite mean. Evaluation of the critical width by this series requires 2ε+δ≤1. At δ=0 the family-tree interpretation has the sharp boundary ε=0.415140600718043087888640805133… . Across the two-dimensional domain exactly two parameter pairs omit both offspring counts four and five.

**Section outline**

1. Construct the law from the width equation and locate the branch singularity.
2. Invert the total-progeny equation and isolate the first coefficient that can fail.
3. Combine finite coefficient checks with induction, then exclude the rest of the two-parameter domain.
4. Derive the local tails. Put interval packing, signed recurrence widening and preliminary scans in the appendix.

**Worked example.** At ε=½, δ=0 the rotor gives Pr(L odd)=½+2d*≈0.60524278294899355 and Pr(L>48)>0.14479. This is a probability law beyond the branching boundary. Compare ε=.436, δ=0 where t₄>0 but t₅<0, then the two exceptional roots beginning 0.423352576410 and 0.433952759357 in the separate r coordinate. This sequence distinguishes normalization, branching and missing counts.

**Sources and homes.** E becomes P2. TH3 12, 26–29, 31–34, 44, 54–56 with TH3 2 for the rotor constant. The visit-budget application P is filed once under 3-P3. Artifacts expand under E and P.

## 3-P3 | What can a stopped path reveal about a trapping clock?

**Unconditional · highest · diffusion, spectral arithmetic and probability.** How can rings with different exact arithmetic clocks look alike to a physical observer? Begin with scaled decay L_N=2N²(1−cos(x/N)), g=2N sin(x/N)tan(x/2), 0<x<π, for killing rg/N and jump rate r per neighbor. The crossings are strictly ordered. The discrete transfer identity in T3-5 links these rates to arithmetic and observation. For the one-trap family below the complete stopped site path, including the fatal arrival, reduces to a geometric visit count. This yields an exact statistical comparison at common diffusion scale.

**Section outline**

1. Establish the finite-size ordering and fourth-order tuning at g⋆≈9.90219680514.
2. Pass to the lazy cycle, compute the deflated polygon and compare recurrence order with the three arithmetic clocks.
3. Factor stopped paths into excursions and derive the affinity and sample scale in A.
4. Use S as an appendix on visible and hidden terminal sites. Keep P as a companion note on censoring by an independently sampled budget from P2.

**Worked example.** Take N=3^a≥9, uniform moves −1,0,1 and discard h copies on arrival at zero out of d=Nh+1, h=1,3,9. The last times with common valuation ≤j are ∞, (j+1)(N−1)/2 and (N−1)/2+jN/3. For distinct h,g the path affinity deficit is asymptotic to (1/h−1/g)²/(8N²). Thus the lifetime scale agrees to leading order while order N² independent paths are needed for fixed discrimination. Contrast the remote-site mechanism in TWO-P5, where reaching a changed site can itself be rare.

**Sources and homes.** G and H are the spectral and arithmetic sections. A is the statistical theorem, S the observation appendix and P the companion note. T3 1–9, 48–50, 81, T2-C, T105-A/P and TH3 12, 33. The folded determinant T3-31 is filed under P4, with a cross-reference in G. Artifacts expand under A, G, H, P and S.

## 3-P4 | When should survival be measured to detect a ring?

**Unconditional · highest · stochastic processes.** When does waiting longer improve the line-minus-ring survival contrast, and when is the best observation at a finite time? For continuous rates U,V>0, killing κ>0 at the starting site and N≥6, the contrast is nondecreasing precisely for cosh((N/2)log(U/V))≥1+Nκ/(2√(UV)). Treat deterministic ticks, geometric observation and continuous time separately. The switch, uniqueness and practical size of the gain are three distinct results.

**Section outline**

1. Derive the line return and winding correction, then optimize geometric observation.
2. Establish the switch criteria for fixed ticks and continuous time under their respective assumptions.
3. Use the folded determinant and sign comparisons to establish the six-site uniqueness result.
4. Resolve the late maximum and the weak-trap transition. Retain the normalization and precision corrections in a computational appendix.

**Worked example.** For N=6, k=1 and jump rates exp(±r)/2, a unique finite peak occurs below cosh(6r)=7. In the T3-23 parametrization cosh(6r)=(T₆+U₅)(1−δ), the gain at δ=10⁻⁹ lies between 1.7502278323218 and 1.7502278326755 times 10^(−1464518700). This connects the exact switch to a calculation where subtracting survival probabilities directly would obscure the maximum. General fixed-size uniqueness outside the covered regimes remains open.

**Sources and homes.** J is the main timing argument, K the late-maximum section, Q the scope of the uniqueness result. T3 13–38 and 84. Artifacts expand under J, K and G for T3-31.

## 3-P5 | Three survival readings identify a ring with unknown drift

**Unconditional · highest · inverse probability and experimental design.** How many survival readings determine ring size, drift magnitude and trap strength? For rates exp(±b)/2 with b≥0, killing k>0 at zero and start there, death-to-survival odds at exponential rate s equal kT_N′(s+c)/(N[T_N(s+c)−T_N(c)]), c=cosh b. For 3≤N≤H, H≥4, three preset positive rational rates suffice and two adaptive readings can fail. Without a size cap three adaptive readings still suffice in the exact real model. These counts concern exact recovery within the stated family. The positive-response diagnostic in ONE asks whether a broader alternative class can explain the same data.

**Section outline**

1. Introduce observation conventions through the five-tick discrete inverse and the four-tick alias. Use it as a companion section because tick parameters and exponential rates differ.
2. Calibrate the known-drift case with the two-endpoint log-odds tolerance min(G_n,G_M)/4.
3. Derive the unknown-drift odds, two-reading obstruction, fixed-z comparison and optimal three-rate schedule.
4. Contrast finite-cap rational settings, arbitrary-band placement and unbounded adaptive choice. Keep the explicit perturbation bound, crossing attempt and four-rate alternatives in appendices.
5. Compare model recovery to Hankel drift detection against the positive-response class. Cross-reference ONE's native three-site calculation.

**Worked example.** For H=4, the candidate sizes are three and four. In T, two settings leave at most (2·3−2)+(2·4−2)=10 algebraic candidates. The adaptive third menu bound is 1+4·45=181. Y–Z instead permit the single fixed schedule ((10^30·4^40)^(−12),10,20). The first rate is a conservative sufficient value. At any two settings, allowing a different killing intensity and drift at each candidate size leaves an overlapping ratio interval. The measured examples in T3-11 and ONE-S show respectively an exact tick alias and the change of Hankel inertia from two positive and one zero to two positive and one negative eigenvalues.

**Sources and homes.** I is the tick companion, L the calibrated inverse section and T, Y the main unknown-drift argument. W handles the two-choice extension. U, X, Z are design appendices and V is the failed crossing argument and remaining unbounded question. T3 10–12, 39–47, F105-81 and R106-ONE-R through V. Artifacts expand under I, L, T–Z and ../ONE/MANUSCRIPT_INDEX.md, including ../ONE/core.md, ../ONE/ring_inputs.py, ../ONE/ring_inputs.log, ../ONE/FREE.json, ../ONE/FREE.submitted.json, ../ONE/FREE.return (ONE_RING_FREE), ../ONE/DRIFT.json, ../ONE/DRIFT.submitted.json and ../ONE/DRIFT.return (ONE_RING_DRIFT). Both returns are ordinary completed tasks.

## 3-P6 | The particle cost of learning ring size

**Unconditional · highest · statistical decision theory.** How many independent survival bits are needed to identify size with uncertain killing, and how much does adaptation save? Take a symmetric ring of size 3 through M+1 with rates ½ and unknown k∈[K,K exp η], 0≤η≤log 2. Let d=KM. M gives the calibration-dependent cost. At η=log 2, d→0, M→∞ and nd/M²→B>0, the limiting error is 2Φ(−√(BC)/2). Adaptive designs maximize F, while the preselected design solves the scale game in O. Its exact optima have countably many atoms with mass of order 1/X above X.

**Section outline**

1. Establish the particle budget, the fixed-menu order and the calibration transition.
2. Derive the Gaussian experiment and its binary and multiway limits. Identify which integer plateaux remain unresolved.
3. Insert FOUR's pilot inversion check here. For θ=N/M bounded away from zero, the rescaled odds ratio tends to the strictly increasing θ coth(θ/2). Use the slow logit error to explain calibration.
4. Compare adaptive and preselected risks. Present the infinite-support game and finite certificates together. Put cycling and interpolation checks in the numerical appendix.

**Worked example.** At B=64 the adaptive limiting error is about 0.08158819. The passive interval is 0.09099502–0.09117946. At fixed limiting error preselection costs 6.17–6.30% more particles. Contrast the integer calibration example r=2, B=9, τ=1/20 in Q, where the upper bound is strictly below the plateau. The exact passive value and atom locations remain open.

**Sources and homes.** M, N and O are the calibration, adaptive and passive sections. Q contributes the integer and passive open questions. T3 51–80, 82–83, 85, F105-84 and 106-F-14 in ../FOUR/MANUSCRIPT_INDEX.md. F105-83 provides a comparison of cost units with F-P5 and stays there. Artifacts expand under M, N, O and Q.

## Crosswalk of all earlier proposals

| Previous R106-3 IDs | New home | Editorial role |
|---|---|---|
| B, C, D, F | 3-P1 | Rotor opening, phase diagram, asymptotics, methods appendix |
| E | 3-P2 | Paper on the coefficient distribution and branching |
| G, H, A, S, P | 3-P3 | Decay and arithmetic sections, stopped-path theorem, observation appendix, censoring companion |
| J, K | 3-P4 | Timing and late-maximum sections |
| I, L, T, Y, W | 3-P5 | Tick companion, calibrated model, exact recovery, preset optimum, unbounded menu |
| U, V, X, Z | 3-P5 | Alternative schedules, failed argument, arbitrary-band and quantitative appendices |
| M, N, O | 3-P6 | Calibration, adaptive minimax and passive design sections |
| Q | 3-P1, 3-P4, 3-P6 | Open questions in their respective domains |
| R | All six | Shared evidence and reproduction appendix |

**Shared files.** papers.md supplies this guide, lead.md and concepts.md preserve the working arguments, build.py joins them with the source records from ../ONE/register.json, and verify.py writes its coverage check to verification.log when redirected. REPORT.md contains this complete index followed by the six manuscripts. This guide determines the manuscript count. The earlier letters below remain stable evidence locators.

---

# Retained working sections and derivations
