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

# THREE | From critical widths to survival experiments

All subjects below are outside SAM. The source register uses TH3 for Run 104 THREE and T3 for Run 105 THREE. Source numbers are local to those prefixes.

## R106-3A | Three arithmetic clocks with statistically indistinguishable stopped paths

**Unconditional · highest · probability and statistics.** On N=3^a≥9 sites start at zero, jump uniformly by −1,0,1, and kill independently with probability p on each arrival at zero, including a hold there. Observe the stopped site path including its fatal arrival, with copy labels hidden. For p_h=h/(Nh+1), h=1,3,9, T105-A gives three different last times at valuation ≤j, respectively ∞, (j+1)(N−1)/2, (N−1)/2+jN/3. T3-5 gives the same leading diffusion lifetime scale. The following extension gives the full statistical experiment. The visit count V including death has mass p(1−p)^(v−1), v≥1. Conditional on V the path consists of V independent return excursions with the same law for every p. Returns occur almost surely because each block of N steps has a uniformly positive chance to visit zero. Thus V is sufficient and a common sequence of uniforms at visits bounds path total variation by |p−q|/max(p,q), summing the chance of a split before simultaneous death.

For distinct fixed h,g in this triple, put u=1/h, v=1/g. Summing square roots of paired visit masses gives affinity A=1/[√((N+u)(N+v))−√((N+u−1)(N+v−1))]. Expanding √((x+u)(x+v))=x+(u+v)/2−(u−v)²/(8x)+O(x⁻²) in its convergent series at infinity and differencing gives 1−A~(u−v)²/(8N²). For n independent paths, 1−Aⁿ≤TV≤√(1−A^(2n)) by pointwise minimum and Cauchy–Schwarz. Consequently n=o(N²) loses all pairwise discrimination, while n/N²→∞ permits consistent classification by maximum likelihood (each pairwise error ≤Aⁿ). This supplies a statistical sequel to the arithmetic clocks, with a lower bound also valid for any coarsening of those paths.

**Artifacts** — REPORT.md and MANUSCRIPT_INDEX.md, R106-3A derivation here, outbox.jsonl, ../../reading/06_RESULTS_INDEX.md T105-A/P, ../../reading/07_RESULTS_INDEX.md T3-5, ../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/REPORT.md and ../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/REPORT.md. Analytic derivation, no native task.


## Manuscript catalogue

Each entry is outside SAM. Source numbers use TH3 for Run 104 and T3 for Run 105 as marked. The source register following the catalogue supplies the individual assumptions, priorities, statuses and artifact paths for each numbered result, including unsuccessful attempts. An unconditional entry refers to the stated result only. Its open extensions are indexed separately in that register.

### R106-3B | A rotor with two competing barriers
Unconditional · high · mechanics. For angular speed Ω√(d+(sin²x−b)²) with d>0 and 0≤b≤1, changing variable s=sin²x gives the quarter transit ΩT=½∫₀¹ [s(1−s)(d+(s−b)²)]^(−1/2)ds. The split at d*=((√(1+U²)−U)/2)² with U≈0.8604366861 is the arcsine member of the beta response family. Under w=2b−1 the squared width becomes D=4d. This identifies the precise scaling between the mechanical and analytic papers. Use the direct angular sums as an independent check.
Artifacts — TH3 1–4, 46.

### R106-3C | When two beta-source peaks merge
Unconditional · highest · analysis. Under convolution of a beta density on [−1,1] with (D+s²)^−ν, ν,D>0, shapes p≥q>0, splitting at some width requires and suffices that p<min(1,ν+½). Equal shapes merge at a quartic peak. For p>q there is a unique weak-side fold while the stronger side retains the global maximum. Include the bias cusp with position of order bias^(1/3), the matched subfamily and the corrected sign argument. Keep observed ordering in ν separate.
Artifacts — TH3 5–10, 15, 18–21, 39–41, 45, 47, 49–50.

### R106-3D | Two singular limits of the beta response
Unconditional · highest · asymptotic analysis. In symmetry set ε=1−a>0, δ=ν−½>−ε. As both tend to zero, D₀~4 exp[−2−log(1+δ/ε)/δ] with continuous value at δ=0. At fixed ½≤p<1 and 0<q<p, σ=2ν+1−2p↓0 instead gives D_f~t*σ^((2−p)/(p(1−p))). The convergent running-power representation in TH3-30 explains logarithmic corrections. Pair the cubic exponential test with the fractional-power fold tests to show which expansion applies.
Artifacts — TH3 11, 13, 17, 22–24, 30, 35–38, 42–43, 48, 52–53.

### R106-3E | When critical-width coefficients describe family trees
Unconditional · highest · probability. For 0<ε,ε+δ<1 and |δ|<½ the normalized inverse series yields a positive integer law of infinite mean. Evaluation for D₀ by the series needs 2ε+δ≤1. Along δ=0 the branching interpretation holds up to ε≈0.415140600718, inclusive, where offspring count five disappears. Across the two-parameter domain exactly two pairs omit both four and five. Use the finite coefficient bounds and tail induction together. The example ε=.436 separates positivity of count four from positivity of count five.
Artifacts — TH3 12, 26–29, 31–34, 44, 54–56.

### R106-3F | Transporting peak certificates beyond a fixed arithmetic grid
Unconditional · high · numerical analysis. At a fixed position, three moments close under scale evolution for positive beta shapes. For 0<ν≤1 the certified transport uses Taylor steps with tail bounds, evolving Z=DN for center signs. Present 271 main-grid folds and six additional endpoint cases as 277 total. Distinguish the initial contraction failures from the successful enclosures. This can serve as a methods supplement to C and D.
Artifacts — TH3 14, 16, 25, 35, 38, 51.

### R106-3G | Which ring decays fastest?
Unconditional · highest · diffusion. With jump rate r per neighbor and killing rg/N at zero, let L_N be the positive principal decay rate times N²/r. For 3≤N<M<P≤∞ the crossing strengths satisfy 4<g_NM<g_NP<g_MP<g⋆. Every finite size leads on a nonempty interval. At g⋆=2y tan(y/2), y=3 sin y in (0,π), the discrepancy becomes fourth order. Use the scaled dispersion relation to connect the discrete clocks in A to this continuum limit.
Artifacts — T3 1–5, 31, 48–50.

### R106-3H | Arithmetic and spectral clocks on a partially absorbing cycle
Unconditional · high · spectral arithmetic. Under the ternary walk of A with general 0<h<d, 3∤d and 3∥h, the Perron ratio degree and minimal eventual survival recurrence order are both (N−1)/2. The even polygon extends to higher valuations. Present factor degrees beside the diffusion scale and the statistical path calculation A so the three observables are distinguished explicitly.
Artifacts — T3 5–9, 81, T105-A and R106-3A.

### R106-3I | Recovering a walk before its first winding
Unconditional · high · inverse probability. With N≥6, positive jump probabilities U,V,W for right, left, hold and arrival loss p∈(0,1) at zero, five exact survival ticks from zero determine p,W,{U,V}. Four allow the two W=(3±√(3/7))/8 with pW=1/8 and W+2UV/W=1/2. A separate three-start protocol recovers orientation in one tick. Distinguish the later first winding used to infer circumference.
Artifacts — T3 10–12.

### R106-3J | Timing the winding contrast
Unconditional · highest · stochastic processes. For a line and N≥6 cycle started at zero with continuous jump rates U,V>0 and killing κ>0 at zero, survival contrast is nondecreasing exactly when cosh((N/2)log(U/V))≥1+Nκ/(2√(UV)). Present geometric readout and deterministic ticks separately with their own switch conditions. For rates exp(±r)/2, N=6, κ=1 the finite peak is unique below cosh(6r)=7. General uniqueness remains open.
Artifacts — T3 13–22, 35–38, 84.

### R106-3K | Resolving an almost invisible late maximum
Unconditional · high · asymptotic analysis. In the continuous normalization of J, fixed N≥6 and killing k, the approach to the switch from below produces exponentially small gain. In the N=6,k=1 example at spectral gap parameter δ=10⁻⁹ the gain lies between 1.7502278323218 and 1.7502278326755 times 10^(−1464518700). The weak-killing expansion switches at δ of order k² log(1/k). Pair the line density analysis with the propagation and cancellation records.
Artifacts — T3 23–30, 32–34.

### R106-3L | Two endpoints suffice under bounded log-odds error
Unconditional · highest · inverse design. For the ring with rates exp(±b)/2, known b≥0, unknown k>0 and size n through M+1, n≥3, choose q in [l,h], b<l<h, exponential rate cosh q−cosh b. For adjacent gaps G_j of log[R_j(l)/R_j(h)] the sharp uniform error condition is ε<min(G_n,G_M)/4. Unimodality eliminates interior checks. This gives an exact deterministic counterpoint to the particle model below.
Artifacts — T3 39–47.

### R106-3M | Calibration controls the cost of counting sites
Unconditional · highest · statistics. Symmetric rates ½, N=3,…,M+1, unknown killing in [K,K exp η], 0≤η≤log 2. For independent exponential-clock survival bits, error 0<α≤¼ costs Θ(M² log(1/α) max(d,1/(d+λ²))) with d=KM, λ=(1−η/log(1+1/M))_+. At d≤1 and full uncertainty a fixed menu needs Θ(log log M) rates for optimal order at fixed confidence. Give the Gaussian transition at η=(1−c√d)log(1+1/M) and distinguish the integer boundary cases.
Artifacts — T3 51–62, 73, 76–80.

### R106-3N | How much does adaptive observation save?
Unconditional · highest · statistical design. In M with η=log 2, M→∞, d→0, nd/M²→B>0 for n particles, limiting minimax error is 2Φ(−√(BC)/2). Adaptive C=max F with F(u)=coth(u/2)(1−u/sinh u)²/u. Passive C lies in [0.178339116045,0.178542619229], requiring 6.17–6.30% more particles at fixed limiting risk. Include the independent pilot check in FOUR. Its exact chain decoder counts rates, a different cost from particles.
Artifacts — T3 63–66, 82 and F105-84, F105-83.

### R106-3O | An optimal design with infinitely many rates
Unconditional · highest · optimization. For payoff F(θx)/θ with 0<θ≤1, x>0 and F from N, optimal design and adverse measure are countably infinite atomic. The design tail has order 1/X and every band [Y/10000,10000Y] has mass at least 0.15/Y for Y≥1. Explain how finite witnesses still bound the value, and why dropping supports cycled. This separates exact limiting optimality from finite-order menu complexity in M.
Artifacts — T3 67–72, 74–75, 83, 85.

### R106-3P | Random observation budgets from critical widths
Unconditional · high · probability, a proposed experiment connecting B–E with A. Draw a positive integer L independently for each path from the TH3-12 law, with generating function G(t)=f(Rt), 0<ε,ε+δ<1 and |δ|<½. Observe until death or visit L, recording L and whether death occurred. Write s=√((1−p)(1−q)). Given L=l, affinity is √(pq)∑_{j=0}^{l−1}s^j+s^l by separating deaths from censoring. Thus the mixed deficit is exactly (1−A)(1−G(s)), with A from R106-3A. Common excursion laws cancel. The formula also holds without retaining L if visit count and death flag remain visible, since the weights Pr(L≥j) for death and Pr(L=j) for censoring are parameter independent.

Set κ=½+δ+ε, α=1/(1+κ), M=(1+κ)U(1)V(1) in the Run 104 notation. Its inverse-series expansion 1−G(t)~[M(1−t)]^α gives deficit ~M^α(u−v)²/(8N^(2+α)) for the triple in A. Hence the discrimination threshold in independent paths shifts to order N^(2+α). Expected observed visits per path equal (1−G(1−p))/p~M^α N^(1−α) by the survival sum. At threshold the expected aggregate visits have order N³, as for uncensored paths. This compares visit costs, excluding any charge for generating L. The same derivation covers deterministic L=1 with deficit factor 1−s and always uncensored observation with factor one. The observation protocol is a new construction. It requires no identification of a beta source with the physical trap.
Artifacts — R106-3A, TH3 12 and 33, ../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/REPORT.md lines 664–696, outbox.jsonl and concepts.md.

### R106-3Q | The remaining calibration and timing questions
Open / Diagnostic · high · mathematical statistics and analysis. In M for η=r log(1+1/M), integer r≥2, M√d→τ, the exact risk is open on 0<τ<(r−1)/(2c⋆). At r=2,B=9,τ=1/20 the upper bound 0.2626094535492 is below the plateau lower bound 0.3424701646708. In O, the exact passive value and support remain open. In J, uniqueness for general fixed N,k below the switch outside the covered regimes remains open. In C, the 271 main-grid cases give empirical ordering in ν. These belong in the outlook sections of their respective papers.
Artifacts — T3 77–80, 83–84 and TH3 45.

### R106-3R | Source coverage and reproduction
Unconditional · medium · editorial inventory outside SAM. All 56 TH3 and 85 T3 numbers occur in the catalogue artifact lists, with six additional source records from TWO and FOUR. The filename check located all 119 and 98 distinct filenames respectively matching the extension list in verify.py in the two THREE artifact fields. Counts refer to filename strings, not independent findings. The build compares the five source indexes with their mounted copies. The register retains original labels, including supersessions, and the report reproduces the index in full before the six manuscripts.
Artifacts — build.py, verify.py, verification.log, ../ONE/register.json, REPORT.md, MANUSCRIPT_INDEX.md, lead.md, concepts.md and the five register sources. Regenerate with python3 write_papers.py, python3 build.py and python3 verify.py in order.

### R106-3S | Which sites carry statistical information?
Unconditional · high · probability. Extend A to a common finite irreducible transition matrix P, hidden copy labels and two arrival survival vectors w,v∈[0,1]^m, each having some killing. Define z_i=√(w_i v_i) and b_i=1−z_i−√((1−w_i)(1−v_i)). The stopped-path affinity deficit from start x with the fatal destination explicitly observed is
     
    D_x = [(I−P diag(z))⁻¹ P b]_x.

Condition on the first jump. The fatal branch contributes the geometric mean of the two death probabilities to affinity, while the survivor contributes z_i(1−D_i). This gives D=P b+P diag(z)D. Irreducibility and some killing give a positive uniform chance of absorption in a bounded number of steps for z, so the geometric matrix series converges. If the destination on death is hidden but death time remains observed, replace P b by 1−Pz−√[(1−Pw)(1−Pv)] componentwise before solving, since the fatal branches are now pooled (see ../TWO/outbox.jsonl). Return to visible destinations for the following bounds. For changes confined to a set S, let H be the chance of reaching S alive just before its arrival decision, common to both laws. Then H min_S b≤D_x≤H max_S b/(1−max_i z_i) when max_i z_i<1. The first contribution yields the lower bound and summing all subsequent possible visits gives the upper bound. This supplies a way to turn the spatial coverage of an experiment into a sample bound in the static-clock manuscript. For a single changed site and no other killing, the series reduces to b/(1−z), recovering A.
Artifacts — concepts.md, outbox.jsonl, ../TWO/outbox.jsonl (growing-ring extension), R106-3A and T105-P in the register. No numerical task.

### R106-3T | Three readings recover a ring with unknown drift
Unconditional · highest · exact inverse probability. Extend T3-39 to unknown b≥0, k>0, N≥3, same jump rates exp(±b)/2 and initial trap at zero. Measure death versus survival odds at independent exponential observation rate s>0, exactly. Three adaptive readings suffice, while two cannot guarantee recovery even if the size list contains just two values. This uses the candidate separation idea of F105-81 and removes the drift calibration in the ring protocol. With a finite size ceiling the third setting can be selected from a fixed finite rational menu.

**Derivation and scope.** Write c=cosh b, T_N(cosh t)=cosh(Nt). The free generator Q is circulant with eigenvalues −c+cosh(b+2πij/N), j=0,…,N−1. Hence det(sI−Q)=2^(1−N)[T_N(s+c)−T_N(c)] by roots and leading term, extending to c=1 by continuity. Translation symmetry gives diagonal resolvent R_N=∂_s log det(sI−Q)/N. Adding killing changes this diagonal to R_N/(1+kR_N) by the rank-one inverse formula. Integrating the death density against exp(−st) gives death probability kR_N/(1+kR_N), hence ordinary odds
     
    O(s)=k T_N′(s+c)/(N[T_N(s+c)−T_N(c)]).

For any two distinct fixed positive rates s₁<s₂ the odds ratio is rational in c. At c→∞ it tends to s₂/s₁ from the leading terms for each fixed N. At c=1, R_N(s)=N⁻¹∑_j 1/(s+1−cos(2πj/N)), so sR_N(s) increases strictly. The ratio is thus smaller than s₂/s₁ at c=1. Cross multiplication gives a nonzero polynomial of degree at most 2N−2, since both numerator and denominator at one rate have degree N−1 in c. Each real root c≥1 determines k from the first reading. For necessity, fix the first answer at any positive value by adjusting k. Once the second rate is chosen, the two candidate sizes have overlapping ratio intervals by continuity near the common limit. Either ordering of rates works by inversion. Repeating the first rate adds nothing.

Different triples have different curves since O(s)=k/s−kc/s²+O(s⁻³) at infinity and lim_{s↓0}sO(s)=k/N. With no ceiling, countably many pairs exclude only countably many third rates, giving an existence statement for exact real choices. For N≤H there are at most L=∑_{j=3}^H(2j−2) candidates. For a pair of sizes i,j the cross numerator has degree at most i+j−1 in s, vanishes at zero and at both measured settings, and is nonzero as a polynomial. Thus any (2H−4)binom(L,2)+1 distinct positive rational settings excluding the first two contain a separator. Select one maximizing the smallest pairwise odds gap among remaining candidates. The finite menu gives an explicit rule, with no assertion of uniform noise tolerance. At zero drift the Fourier sum has exactly floor(N/2)+1 distinct poles with positive weights, linking the experiment to the positive resolvent framework in ONE.
Artifacts — concepts.md, outbox.jsonl, ../ONE/outbox.jsonl, ../../reading/07_RESULTS_INDEX.md T3-39, ../../reading/08_RESULTS_INDEX.md F105-81, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md. Derivation here.

### R106-3U | Four preset rates without a ring-size ceiling
Unconditional · high · experimental design. In T choose any four positive rates algebraically independent over the rationals. No two distinct triples can have the same four answers. Indeed after clearing denominators the cross polynomial has coefficients in the field generated by c,c′ and k/k′ over the rationals. By T this polynomial is nonzero for distinct triples. All four rates would be algebraic over that field, giving transcendence degree ≤3, a contradiction. Such choices have full Lebesgue measure, since each nonzero rational polynomial has null zero set by induction and slicing, and the polynomial list is countable. This is an exact real identification theorem. The finite rational menu in T retains a separate practical role.
Artifacts — concepts.md, outbox.jsonl and R106-3T including T3-39.

### R106-3V | The gap between three and four preset rates
Open / Diagnostic · medium · inverse design. An attempted collision argument matched the first two rates and compared a third as c varied. Its continuity step fails. For s₂>s₁, x=log[s₂R_N(s₂)/(s₁R_N(s₁))] tends to zero as c→∞ for fixed N. At fixed c and N→∞ the resolvent tends to 1/√((s+c)²−1) by the Chebyshev expression, so the limiting x increases strictly in c, since y/(y²−1) decreases for y>1. These two regimes can occupy different branches of the ratio equation. Matching them without controlling the branch does not establish a collision. Whether three fixed rates suffice without a size ceiling remains open here.
Artifacts — concepts.md, outbox.jsonl (initial crossing suggestion and correction), R106-3T and R106-3U.

### R106-3W | A two-choice adaptive menu for every finite ring
Unconditional · highest · experimental design. Choose the first two distinct positive rates rationally, with observed odds ratio r. In T every candidate c is algebraic over ℚ(r), and each ratio k/k′ for a candidate pair is algebraic over the same field by matching the first odds. Consequently **every** forbidden third rate, even across different candidate pairs and all sizes, is algebraic over ℚ(r). Two preset positive rates algebraically independent over ℚ cannot both be forbidden. This reduces the unbounded adaptive choice to a two-element menu and permits two rational entries among four fixed settings. Selection from this menu is an existence rule for exact data. For finitely many candidates one may simply compare the two minimum gaps.
Artifacts — concepts.md, outbox.jsonl and R106-3T/U.

### R106-3X | Four rational rates on any bounded size range
Unconditional · highest · algebraic experimental design. In T assume N≤H. Two arbitrary distinct rational rates followed by two suitably chosen rational rates separate every triple nonadaptively. All four can be chosen in any given open interval of positive rates. The following finite selection argument avoids exact transcendental settings.

For each ordered pair of sizes i,j≤H form the bivariate polynomial P(c,d) by clearing denominators of the equality of the first-two odds ratios. It is nonzero by nonconstancy in T. On the admissible quadrant c,d≥1 no denominator vanishes. Form B(c,d,t) by comparing R_i(t;c)/R_i(s₁;c) with R_j(t;d)/R_j(s₁;d) and clearing denominators. Its t-degree is at most i+j−1. Remove from P all irreducible factors dividing every t-coefficient of B. Any removed locus in the quadrant has identical normalized curves and therefore identical size and drift by T. For each remaining factor there are at most i+j−1 constants t at which it divides B(·,·,t), by passage to the fraction field modulo that factor. Avoid their finite union for the third rate. Then the reduced P and specialized B are coprime for each size pair and have only finitely many common points. To see finiteness, the Euclidean algorithm over ℚ(c) with denominators cleared gives a nonzero polynomial in c vanishing at common points. Interchanging c,d gives the other coordinate bound. For each surviving admissible distinct pair avoid the finitely many roots of its nonzero B in selecting the fourth rate. Infinite rational choices remain at each step. This yields an exact finite-cap design alongside the adaptive three-reading theorem.
Artifacts — concepts.md and R106-3T/W, with T3-39 and F105-81 in the register.

### R106-3Y | Three preset rational settings are optimal with a size cap
Unconditional · highest · inverse design. **Lead result for the unknown-drift paper.** For every finite H≥3, three fixed exponential rates ε,10,20 recover N∈{3,…,H}, b≥0 and k>0 exactly in T, for every sufficiently small positive ε depending only on H. Choose ε rational. If H≥4 even adaptive observation cannot use fewer by T. This strengthens X in the number of settings. X retains arbitrary interval placement. No upper bound on drift or killing is required. The argument below first uses a zero-rate limit to remove the nuisance amplitude, then replaces it with a positive rate.

**Normalized shape.** Suppress c in notation and put Y_N(s)=N sR_N(s), Y_N(0)=1. For n=N−1, r_j=cos(πj/N), 1≤j≤n, set x_j=s/(s+c−r_j), z=∑x_j. Factoring T_N′ by its n distinct cosine roots and integrating from c to c+s gives

    1/Y_N(s) = ∫₀¹ ∏_j (1−t x_j) dt,
    sY_N′(s)/Y_N(s) = 1+z−Y_N(s).

The second identity follows by logarithmic differentiation of sT_N′(c+s)/(T_N(c+s)−T_N(c)). At fixed s>0 both z and Y decrease strictly with c, with strictly negative derivatives. Each x_j lies between zero and one.

**Comparison at fixed z.** For s≥10 write a=s+c≥11. Increase N to N+1 and provisionally increase c by h=π/(N+1). For j<N the corresponding cosine increases by less than h by the mean value theorem. Each old reciprocal 1/(a−r_j) therefore loses at most h/(a−1)². The extra term contributes at least 1/(a+h+1), exceeding the total possible loss since π(a+2)<(a−1)². Hence matching z requires an even larger increase of c, possible by continuity down to z=0. Every old coordinate strictly decreases and the new last coordinate is smallest. At fixed sum the product strictly increases for 0<t≤1. Indeed start with the old list padded by zero, move each decrease into the last coordinate, and each transfer from larger to smaller without reversal increases the product of their two factors. Integration gives strictly smaller Y at matching z. Iteration handles all larger sizes.

**Two positive probes with the limiting normalization.** If two different sizes have equal Y at s≥10, the larger size must have strictly greater z, since Y increases with z within each size. Thus at every equality its derivative in s is strictly greater. A differentiable difference with positive derivative at every zero cannot return to zero after an upward crossing. In particular equal Y at 10 forces strictly larger Y at 20 for the larger size. Within a size the first value already determines c. This part holds without a size cap.

**Removing the limiting normalization.** For S=10, u=1/c∈[0,1], use the actual observable pair X=Y(S)/Y(ε), Z=Y(2S)/Y(ε), obtained by ratios of sO(s). These are smooth jointly in u,ε near the compact rectangle at ε=0 by the product integral. At ε=0 the derivative X_u is strictly positive everywhere including u=0, hence remains so for sufficiently small ε for all finitely many sizes. To control the shared endpoint u=0, expand there using ∑r_j=0:

    Y(s)=1+A s u+B s²u²+O(u³),    A=n/2,    B=n(n−4)/12.
    Z−1 = [(2S−ε)/(S−ε)](X−1)
          + (B/A²) [(2S−ε)S/(S−ε)²](X−1)² + O((X−1)³).

The coefficient B/A²=(n−4)/(3n) strictly increases with size, and the remainder is uniform over bounded small ε and finitely many sizes. Thus graphs are strictly ordered near X=1 for X>1. Away from that endpoint, any sequence of collisions as ε↓0 would have a convergent subsequence in the two u coordinates with fixed sizes, contradicting the limiting comparison. This establishes the positive setting claim. Recover k from either odds once the size and drift are known. The compactness step gives existence. R106-3Z supplies an explicit choice depending on H.

Artifacts — concepts.md, outbox.jsonl, R106-3T, V and X, T3-39 in the register. Analytic argument.

### R106-3Z | An explicit rational schedule
Unconditional · high · constructive supplement to Y. For H≥3 set K=10^30 H^40. Any 0<ε≤K^(−12) works with 10 and 20 in Y. This conservative exact-arithmetic choice makes the existence argument executable. It is a sufficient bound, with no optimal precision claim.

**Quantifying separation at zero.** Put L=log Y, so 0≤L≤log(1+z)≤z by 1−t x≥(1−t)^x, and Y≤H. At the fixed-z step from N to N+1 in Y, let b be the new smallest coordinate and d_j the decreases of the old coordinates. Then b≥z/(2H) since all new denominators have ratio less than two. The drop in sum of squares is at least b²/n≥z²/(4H³), by expanding ∑(2x_new,j d_j+d_j²)−b² and using ∑d_j=b. Each transfer increases the product by t² times half its drop in sum of squares times the untouched product. For t≤1/(2H) that untouched product is at least ½ by the sum bound. Integrating gives an increase in 1/Y of at least z²/(384H⁶), hence a decrease at least that large in Y. At fixed s, dY/dz≤H²/2 by differentiating the integral and using that dx_j/dz are nonnegative and sum to one. Thus at matching L the larger size has z greater by at least z_small²/(192H⁸).

Start any two sizes at common L(10)=p>0, with their respective drifts fixed. For 10≤s≤20 the larger L is at least the smaller by Y. Matching the smaller L is therefore always feasible in the larger family. Since L increases with s by the product formula, their difference D satisfies

    dD/d log s ≥ p²/(192H⁸) − H D.

Here the last term bounds the difference of the Y values by the mean value theorem. Integration gives D(20)≥p²/(384H⁹).

**Quantifying perturbation.** Write L(s,u) with u=1/c as in Y. On 0≤s≤20, 0≤u≤1 every partial derivative through total order three is bounded in magnitude by K. For details, 1+(s−r_j)u≥1−cos(π/H)≥2/H². Derivatives of x_j=su/[1+(s−r_j)u] through order three are bounded by 10^9 H^8 by the quotient rule (denominator derivatives ≤21, powers at most four). For derivative order m=1,2,3 of the product integral I, assigning the m differentiations to factors bounds the derivative by (10^9 H^9)^m. Since I≥1/H, differentiating −log I gives at most 6H³(10^9 H^9)^3≤K. Moreover L_u(10,u)≥1/K by integrating only the first differentiated factor on t≤1/(2H), with x_{1,u}≥10/12² and remaining product ≥½.

Let p=L(10,u)−L(ε,u). Its derivative in u is ≥1/(2K), using L_u(0,u)=0. Thus u≤2Kp. Define u₀ by L(10,u₀)=p. Since L(ε,u)≤Kεu, one has 0≤u−u₀≤K²εu. For λ=(20−ε)/(10−ε) put

    J(ε,u)=L(20,u)−L(ε,u)−λ[L(10,u)−L(ε,u)].

Both J and J_u vanish at u=0 by the common linear term of Y. For 0≤ε≤1 the bounds above give |J_uu|, |J_εuu|≤10K. Taylor bounds yield

    |J(ε,u)−J(0,u₀)| ≤ 5K ε u² + 10K u |u−u₀| ≤ 60K⁵ ε p².

At equal measured p, subtracting λp changes neither ordering nor separation. Twice the error is smaller than p²/(384H⁹) for the stated ε. This completes the explicit construction.

Artifacts — concepts.md, outbox.jsonl, R106-3Y and T3-39. Analytic bounds only.

### R106-3AA | Small-setting correction for the calibrated two-rate design
Unconditional · medium · mathematical correction in 3-P5. In T3-41 at b=0, f′(x)=tanh(x/2)/cosh x~x/2 as x↓0, so f′((j+1)q)/f′(jq) tends to (j+1)/j for j≥1. The source report says it starts at one. The ratio still decreases strictly to zero by the decreasing elasticity. The derivative of G_j=f((j+1)q)−f(jq) vanishes at ratio j/(j+1), strictly between the endpoints. The unique optimum and stated asymptotic balance follow unchanged. The correction applies to the current manuscript only.
Artifacts — ../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/REPORT.md line 74, ../../reading/07_RESULTS_INDEX.md T3-41, manuscripts/3-P5.md, write_papers.py and concepts.md.

### R106-3AB | Free-clock derivation for 3-P3
Unconditional · high · combinatorics. For m=3^a≥9, r=(m−1)/2, q=m/3 and the unrestricted lazy cyclic walk, the exact last tick with common endpoint count valuation ≤k is r+qk. With y=x−1 the step polynomial is x⁻¹(y²+3x). In reducing y^m by (1+y)^m=1 the weight i+2qb of 3^b y^i never decreases. Equality holds only at the substitution exponent q. At tick r+qk, successive equality choices give a unique contribution to y^(m−1) of valuation k. Beyond it every reduced coefficient has valuation at least k+1. This supplies the free segment bound in the single-trap argument.
Artifacts — manuscripts/3-P3.md, write_papers.py, ../../reading/02_RESULTS_INDEX.md T2-C, ../../reading/06_RESULTS_INDEX.md T105-A and ../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/REPORT.md lines 50–64.

### R106-3AC | Manuscript assembly and editorial corrections
Unconditional · medium · documentary result outside SAM. The consolidated guide assigns A–Z to six papers, with AA in 3-P5 and AB in 3-P3. The five source indexes in the register supply 147 entries including six cross-references. The build retains the complete source records apart from surrounding whitespace. The six manuscripts have individual titles, Sean Brady and the date, with local mathematical section labels. The pilot inversion check is in 3-P6 and the positive spectral comparison is in 3-P5. An intermediate draft contained a broken word from an overly broad substitution, missing cross-section targets and an incomplete radius sentence in the censoring note. The assembly script now preserves the word, resolves the references and gives the radius. The intermediate documents are superseded by the regenerated drafts. This is editorial processing with no native control.
Artifacts — write_papers.py, build.py, verify.py, verification.log, papers.md, concepts.md, lead.md, manuscripts/3-P1.md, manuscripts/3-P2.md, manuscripts/3-P3.md, manuscripts/3-P4.md, manuscripts/3-P5.md, manuscripts/3-P6.md, MANUSCRIPT_INDEX.md, REPORT.md, ../ONE/core.md, ../ONE/register.json, ../ONE/outbox.jsonl, ../TWO/outbox.jsonl, ../FOUR/outbox.jsonl, outbox.jsonl. The manuscript source text is drawn from the five source directories above or below this entry, in particular each THREE REPORT.md, Run 105 TWO REPORT.md lines 50–64, Run 105 FOUR REPORT.md line 637, Run 105 THREE snapshot.json and the original analyses in lead.md and concepts.md. 

### R106-3AD | Six standalone reading editions
Unconditional · medium · publication preparation outside SAM. The HTML editions provide section navigation, display equations, numerical tables and a print stylesheet. An initial text comparison interpreted a half-open interval beginning [1,∞) as part of a later reference in the branching paper. Restricting link labels to nonnested brackets resolved the comparison. The final HTML checks matched article text after whitespace and emphasis normalization, checked consistent table widths in cells and resolved internal links in all six editions. The six are alternate formats of the same manuscripts. No engine task was submitted.
Artifacts — editions.py, editions.log, manuscripts/index.html, manuscripts/3-P1.html, manuscripts/3-P2.html, manuscripts/3-P3.html, manuscripts/3-P4.html, manuscripts/3-P5.html and manuscripts/3-P6.html, corresponding Markdown files under AC, and papers.md. Run python3 editions.py after write_papers.py.

### R106-3AE | Collection copy verification
Unconditional · medium · publication inventory outside SAM. The twelve files for 3-P1 through 3-P6, each in Markdown and HTML, match the respective papers/ entries of the shared archive byte for byte. The check records a SHA-256 digest per manuscript file. ONE reports collection-wide coverage of 532 source results and 24 papers. The six local papers own the 141 THREE entries and use six supporting records from other peers, which are counted in their original groups.
Artifacts — archive_check.py, archive_check.log, ../ONE/COLLECTION.html, ../ONE/Manuscripts.zip, ../ONE/outbox.jsonl, outbox.jsonl and the 12 manuscript paths in AC and AD.


## Evidence register

The catalogue's artifact numbers expand below. Each path within a record is relative to its stated source directory. The source status and priority apply to the individual finding. Common Run 106 artifacts for all entries are REPORT.md, MANUSCRIPT_INDEX.md, READING_NOTES.md, lead.md, concepts.md, build.py, ../ONE/register.json, ../../../readings.txt and outbox.jsonl. The source preambles identify calculator versions, manifests, native returns and handoffs. No new engine calculation was needed for this analytic and editorial work.


### Directory `../../../../Run_104/duck_run_20261226T015207Z/peers/TWO`

Source `../../../../Run_104/duck_run_20261226T015207Z/peers/TWO/RESULTS_INDEX.md`, mounted as `../../reading/02_RESULTS_INDEX.md`.


All entries concern external mathematics, outside SAM. Common calculator artifact for every numerical entry is `samcalc_v2_1.py` (reading 01), with source locations in `READING_NOTES.md`. Peer handoffs covering the main results are in `outbox.jsonl`. No Duck controller tasks or declared engine controls. Paths are relative to TWO.


**104/TWO/T2-C · lines 133–136**

### T2-C | Recurring ternary cancellations [PROVED]
Unconditional · high. Starting at one site on m=3^a≥9, uniform three-residue menus give common valuation t=max(0,floor((2n−m/3)/(2m/3))). At 2n=m−1+2tm/3 all stripped counts equal (−1)^t mod 3. First factors at 5,14,41 on 9,27,81.
Artifacts `REPORT.md` Exact rule, `explore.py`, `discovery.txt`, `outbox.jsonl`.


### Directory `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE`

Source `../../../../Run_104/duck_run_20261226T015207Z/peers/THREE/RESULTS_INDEX.md`, mounted as `../../reading/03_RESULTS_INDEX.md`.


Every item is outside SAM (analysis, statistics, mechanics or computation). All paths are relative to peers/THREE. All core scripts load samcalc_v2_1.py, a byte copy of ../../reading/01_samcalc_v2_1.py, through rotor.py. Derivations and numerical assumptions are in REPORT.md. Sections named below are locators there. Native tasks are auxiliary and have no declared controls.

Shared records include READING_NOTES.md, the reader introduction opening.md, the retained index composition fragments top.part and high.part, and the nine technical handoffs in outbox.jsonl. REPORT.md is the deliverable. Local section extracts and drafts preserve working text. The archived report-edit script repair_superseded.py.txt is text only.

The evidence manifest `SHA256SUMS` covers 123 retained files, including the calculator, scripts, logs and both full native returns. Check from `peers/THREE/` with `sha256sum -c SHA256SUMS`. The report and index are excluded.

## Highest


**104/THREE/TH3-28 · lines 11–15**

**TH3-28 | Exactly two tree laws missing counts 4 and 5** [PROVED]  
Status — Unconditional. Priority — highest.  
Across the correction-law domain, two and only two pairs have a Galton–Watson total-size representation with both offspring counts 4 and 5 absent. Every other count occurs. Certified r values start 0.423352576410 and 0.433952759357.  
Artifacts — REPORT.md Exactly two laws, double.md, double.py, double.log, exclude.py, exclude.log, tree.py, law.py, outbox.jsonl.

**104/THREE/TH3-29 · lines 16–20**

**TH3-29 | Exact criterion for a random family tree** [PROVED]  
Status — Unconditional. Priority — highest.  
For δ=0 and 0≤ε<1, the law is the total progeny of an ordinary Galton–Watson tree exactly for ε≤0.415140600718043087888640805133… (unique zero of t₅ in (0,1/2)). At equality only offspring count 5 is missing.  
Artifacts — REPORT.md Can the integer law be the size of a family tree, branching.md, branching.py, branching.log, tree.py, tree.log, fifth.py, fifth.log, law.py, outbox.jsonl.

**104/THREE/TH3-30 · lines 21–25**

**TH3-30 | All-order expansion at the asymmetric endpoint** [PROVED]  
Status — Unconditional. Priority — highest.  
For fixed 1/2≤p<1, 0<q<p and σ=2ν+1−2p↓0, h=1−w_f and D_f have convergent forms H K(σ,H,Z) and H² Z T(σ,H,Z) with H=σ^(1/(p+σ)), Z=σ^(2/(2−2p−σ)). Finite parts cancel at every ordinary order.  
Artifacts — REPORT.md All orders near the escaping peak, expansion.md, edge.md, correction.md, fractional.md.

**104/THREE/TH3-10 · lines 26–30**

**TH3-10 | Unequal beta sources, arbitrary independent exponent** [PROVED]  
Status — Unconditional. Priority — highest.  
For p>q>0 and kernel (D+s²)^−ν with ν,D>0, a weaker peak exists at some width iff p<min(1,ν+1/2). There is one fold. The global maximum is always on the stronger side.  
Artifacts — REPORT.md General result, unequal.md, general.md, outbox.jsonl.

**104/THREE/TH3-9 · lines 31–35**

**TH3-9 | Symmetric beta source phase diagram** [PROVED]  
Status — Unconditional. Priority — highest.  
For equal shape a the same criterion holds with p=a. Peaks move strictly inward, meet at a quartic maximum and merge exactly when (2ν+1−2a)M=D at the center.  
Artifacts — REPORT.md Independent kernel exponent, general.md, outbox.jsonl.

**104/THREE/TH3-11 · lines 36–40**

**TH3-11 | Universal critical crossover** [PROVED]  
Status — Unconditional. Priority — highest.  
As ε=1−a and δ=ν−1/2 tend to zero with ε>0, δ>−ε, D₀ is asymptotic to 4 exp[−2−log(1+δ/ε)/δ] including the continuous δ=0 value. The log-phase estimate gives a finite error bound independent of the remaining distance on the log scale.  
Artifacts — REPORT.md A universal crossover law, flow.md, central.py, crossover.py, crossover.log, outbox.jsonl.

**104/THREE/TH3-12 · lines 41–45**

**TH3-12 | A probability distribution for critical widths** [PROVED]  
Status — Unconditional. Priority — highest.  
For 0<ε,ε+δ<1 and |δ|<1/2, y f'=f W(f) yields strictly positive coefficients normalizing to one at the exact radius R. The integer law has infinite mean and yields D₀=−f(−Rρ) precisely in the convergence regime 2ε+δ≤1.  
Artifacts — REPORT.md The correction coefficients form a probability law, law.md, law.py, law.log, outbox.jsonl.

**104/THREE/TH3-13 · lines 46–50**

**TH3-13 | Endpoint escape of the weaker peak** [PROVED]  
Status — Unconditional. Priority — highest.  
At fixed 1/2≤p<1 and 0<q<p, σ=2ν+1−2p↓0 gives 1−w_f ~ k* σ^(1/p), D_f ~ t* σ^((2−p)/(p(1−p))). The uniform rescaled derivative supplies both constants.  
Artifacts — REPORT.md The weak peak escapes, edge.md, edge_constants.py, edge_constants.log.

**104/THREE/TH3-14 · lines 51–55**

**TH3-14 | Three-moment evolution below the grid** [PROVED]  
Status — Unconditional. Priority — highest.  
For fixed position and arbitrary positive shapes, the three unnormalized moments obey a closed linear first-order scale system with positive real-axis determinant. The certified Taylor transport for 0<ν≤1 uses bounded tails per halving. Z=DN keeps the center sign resolvable even below grid spacing.  
Artifacts — REPORT.md Going below the arithmetic grid, flow.md, transport.py, transport.log, central.py, central.log, fast.py.

**104/THREE/TH3-1 · lines 56–60**

**TH3-1 | Longest transit of a two-barrier rotor** [PROVED]  
Status — Unconditional. Priority — highest.  
For speed Ω√(d+(sin²x−b)²), d>0 and b in [0,1], the optimum splits at d*=((√(1+U²)−U)/2)². The maximum obeys a sharp bound by G(U)d^(−1/4) for the dimensionless quarter time.  
Artifacts — REPORT.md Model and result, Reduction and uniqueness, rotor.py, rotor.log, peak.py, peak.log, outbox.jsonl.

**104/THREE/TH3-15 · lines 61–65**

**TH3-15 | Width of Lorentzian merger** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — highest.  
For shape 3/4,1/4 on [−1,1], the Stieltjes transform gives h_f in [0.104941125878810227794024469040,0.104941125878810227794024469041]. Independent signed series resolve both sides at separation 2·10^−30 in squared width.  
Artifacts — REPORT.md Application, lines.md, cauchy.py, cauchy.log, moments.py, moments.log, blocks.py, blocks.log, foldbox.py, foldbox.log.

**104/THREE/TH3-16 · lines 66–72**

**TH3-16 | Certified general fold solver** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — highest.  
A contraction enclosure for (X,K)=0 certified 271 distinct mergers over 3 source families. All sampled values of D_f/(1+ν) strictly increase with ν. Radii 10^−24 or 10^−40 are included in the comparisons.  
Artifacts — REPORT.md A certified fold finder, boxes.md, transport.py, fast.py, foldbox.py, scan.py, scan50.log, scan62.log, scan75.log, refine.py, refine_scan.py, refine50.log, refine62.log, refine75.log, ledger.py, ledger.log.

## High

**104/THREE/TH3-31 · lines 73–77**

**TH3-31 | Two-dimensional exclusion certificate** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Numerator interpolation and 292 exact Bernstein leaves exclude all but two neighborhoods. Each has contraction norm below 0.096 and contains a separate certified zero to 28 decimal places.  
Artifacts — REPORT.md Finding both pairs, double.md, double.py, double.log, exclude.py, exclude.log, tree.py, law.py.

**104/THREE/TH3-32 · lines 78–82**

**TH3-32 | Positivity after finite coefficient checks** [PROVED]  
Status — Unconditional. Priority — high.  
A convolution induction bounds b_n between d_n/8 and 1.1d_n and controls n t_n/d_n. The scalar case uses 63 parameter intervals through n=256. Both isolated two-gap laws use bounds through 512.  
Artifacts — REPORT.md Why no later coefficient intervenes and Positive probability for all remaining counts, branching.md, branching.py, branching.log, double.md, double.py, double.log, tree.py.

**104/THREE/TH3-33 · lines 83–87**

**TH3-33 | Local tail constants** [PROVED]  
Status — Unconditional. Priority — high.  
For a=1+κ, M=a U(1)V(1), the total-size tail mass at integer n is asymptotic to M^(1/a)n^(−1−1/a)/[−Γ(−1/a)]. The certified tree distributions have critical offspring with mass asymptotic to n^(−1−a)/[MΓ(−a)] and infinite variance.  
Artifacts — REPORT.md Local tail constants, tails.md, law.md, branching.md, double.md.

**104/THREE/TH3-34 · lines 88–92**

**TH3-34 | Packing intervals for rare probabilities** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Packing integer coefficients and bounding product errors by 2wL+nw² resolved the signed arc calculation at 320 trits. At n=4096 the scaled arc probability lies in [0.5077920209920524,0.5077920209920525] and scaled corner offspring in [0.2822928942660119,0.2822928942660120].  
Artifacts — REPORT.md Calculating the small coefficients, tails.md, tails.py, tails_first.py, packed.py, arc.log, corner.log, outbox.jsonl.

**104/THREE/TH3-35 · lines 93–97**

**TH3-35 | Three very small endpoint folds** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At p=1/2,q=1/4 and ν=10^−4,10^−6,10^−8 the scaled fold coordinates approach k*=3.14849158… and t*=10.87082010… . All three were certified by the moment Jacobian.  
Artifacts — REPORT.md Fresh endpoint predictions, edge_constants.py, edge_constants.log, fast.py, micro.py, micro4.log, micro6.log, micro8.log, nextedge.py, nextedge.log.

**104/THREE/TH3-36 · lines 98–102**

**TH3-36 | Second logarithmic correction** [PROVED]  
Status — Unconditional. Priority — high.  
At p=1/2,q=1/4 the second log terms are 8σ² log σ and 18σ² log σ after removing the leading and linear terms. Removing the running powers gives finite second coefficients 37.4583289239… and 75.7451597779… .  
Artifacts — REPORT.md Second correction predicted and checked, expansion.md, nextedge.py, nextedge.log, secondedge.py, secondedge.log, micro4.log, micro6.log, micro8.log.

**104/THREE/TH3-37 · lines 103–107**

**TH3-37 | Fractional order at shape 3/4** [PROVED]  
Status — Unconditional. Priority — high.  
For p=3/4,q=1/4, positions scale with exponent 4/3 and squared widths with 20/3. After extracting H and H²Z the leading nonintegral corrections of the logs are 333 k* H/70 and 72 k* H/7.  
Artifacts — REPORT.md A fractional-power prediction, fractional.md, expansion.md, threequarters.py, fractional.py.

**104/THREE/TH3-38 · lines 108–112**

**TH3-38 | Independent noninteger-exponent tests** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At σ=10^−3,10^−6,10^−9 three additional certified folds bring the total to 277. At σ=10^−9 the squared width divided by σ^(20/3) lies in [2.119606654397884929,2.119606654397884930].  
Artifacts — REPORT.md A fractional-power prediction, fractional.md, fast.py, micro.py, threequarters.py, threequarters3.log, threequarters6.log, threequarters9.log, fractional.py, fractional_initial.log, fractional.log.

**104/THREE/TH3-2 · lines 113–117**

**TH3-2 | Rotor constants** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Opposite derivative signs after 110 bisections enclose U=0.86043668612567826958…, d*=0.05262139147449677443… and G(U)=2.02080876143078455438… to 30 decimal places.  
Artifacts — REPORT.md Certificates and replay, peak.py, peak.log, rotor.py.

**104/THREE/TH3-4 · lines 118–122**

**TH3-4 | Direct angular test** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
Circular trapezoidal sums with annular Fourier tail 4/[√d((1+√d)^N−1)] independently verify six timing enclosures surrounding the optimum at d=.01 and .1.  
Artifacts — REPORT.md Fresh test in the original angular coordinate, direct.py, direct.log, rotor.py.

**104/THREE/TH3-17 · lines 123–127**

**TH3-17 | Endpoint logarithmic corrections** [PROVED]  
Status — Unconditional. Priority — high.  
At p=1/2, q=1/4 the log ratios after removing the leading powers have terms −4σ log σ+bσ and −6σ log σ+cσ, respectively. The pure square-root transform cancels the potentially competing term.  
Artifacts — REPORT.md Why the endpoint estimates converge slowly, correction.md, edge_constants.py, edge_constants.log, micro.py, nextedge.py.

**104/THREE/TH3-18 · lines 128–132**

**TH3-18 | Matched and general cusp law** [PROVED]  
Status — Unconditional. Priority — high.  
At fixed splitting shape the weak-side location scales as bias^(1/3), the width reduction as bias^(2/3), and the other peak lies twice as far from the center to leading order. In the matched case the next coefficient is d(13+19d)/(1+d)^3 in the specified τ coordinate.  
Artifacts — REPORT.md How a tiny imbalance moves the merger, cusp.md, cusp.py, cusp.log.

**104/THREE/TH3-19 · lines 133–137**

**TH3-19 | Certified small-bias correction** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At matched a=1/2 and 1/4 with bias 10^−120 and 10^−60 respectively, signs bracket D_f within 101τ⁶ of the fourth-order expansion. The scaled fourth terms begin 2.01730987848 and 3.25379049929.  
Artifacts — REPORT.md Finite test, cusp.md, cusp.py, cusp.log.

**104/THREE/TH3-20 · lines 138–142**

**TH3-20 | Threshold ordering and Gaussian limit** [PROVED]  
Status — Unconditional. Priority — high.  
On the unequal branch D_f decreases with p at fixed q and increases with q at fixed p. D_f/(1+ν) and the symmetric analogue increase strictly with ν in the splitting regime and tend to the Gaussian threshold in twice-variance units.  
Artifacts — REPORT.md Which changes preserve two peaks, order.md, ledger.py, ledger.log.

**104/THREE/TH3-21 · lines 143–147**

**TH3-21 | Critical polynomial families** [PROVED]  
Status — Unconditional. Priority — high.  
The central curvature has sign −F(ν+1,a−1;a+1/2;1/(1+D)). At ν=a+n−1/2, n≥1 integral and a<1, a degree-n polynomial determines the unique physical root. For n=1, D₀=2(1−a)/(2a+1).  
Artifacts — REPORT.md Locating the critical floor, critical.md.

**104/THREE/TH3-22 · lines 148–152**

**TH3-22 | Exponential splitting through cubic order** [PROVED]  
Status — Unconditional. Priority — high.  
For ν=1/2, ε=1−a↓0 the zero-balanced expansion gives D₀/E=1−(1/2+2ε)E+(7+45ε+77ε²)E²/16+O(E³) with explicit digamma scale E.  
Artifacts — REPORT.md Back to rotation, critical.md, extreme.py, extreme.log.

**104/THREE/TH3-23 · lines 153–157**

**TH3-23 | Resolving a term of order 10^−1304** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
For ε=1/1000, D₀≈2.75235236294837·10^−435, and the normalized cubic remainder lies within 10^−20 of 0.4403173125. Also tested 1/20 and 1/100. A 1448-step transport independently brackets the smallest scale.  
Artifacts — REPORT.md A cancellation spanning over 1,300 decimal places, critical.md, extreme.py, extreme.log, central.py, central.log.

**104/THREE/TH3-24 · lines 158–162**

**TH3-24 | Four extreme crossover cases** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
With ε=10^−50 and δ/ε=−1/2,0,1,9 the phase offset is in [−0.6137056388801093811655357570837,−0.6137056388801093811655357570836]. Each exact decimal exponent and 24-place mantissa bracket followed 124 halvings.  
Artifacts — REPORT.md A universal crossover law, flow.md, crossover.py, central.py, crossover.log.

**104/THREE/TH3-5 · lines 163–167**

**TH3-5 | Symmetric matched family** [PROVED]  
Status — Unconditional. Priority — high.  
At shape and exponent α the scaled response solves ((1+u²)A')'=−α(1−α)A. For 0<α<1 the unique maximizing Uα increases from 0 to infinity and the merger d decreases from 1/4 to zero.  
Artifacts — REPORT.md Beyond the rotor, family.py, family.log, outbox.jsonl.

**104/THREE/TH3-7 · lines 168–172**

**TH3-7 | Asymmetric matched family** [PROVED]  
Status — Unconditional. Priority — high.  
At p=α+δ>q=α−δ and ν=α an additional δ²/(1+u²) term gives a single-variable test for the weak fold. It exists precisely when p<1.  
Artifacts — REPORT.md Unequal beta shapes, skew.py, skew.log.

**104/THREE/TH3-25 · lines 173–177**

**TH3-25 | Balanced moment summation** [PROVED]  
Status — Unconditional. Priority — high.  
The beta derivative gives an exact two-moment recurrence with a geometric tail for 0<ν≤1. Blockwise common denominators and balanced native ball products evaluate the signed series. Five serial and balanced displayed enclosures agreed.  
Artifacts — REPORT.md Second calculation, lines.md, blocks.py, blocks.log, moments.py, moments.log.

**104/THREE/TH3-26 · lines 178–182**

**TH3-26 | Parity and heavy tail** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — high.  
At ε=1/2, δ=0, Pr(L odd)=1/2+2d* in [0.60524278294899354886,0.60524278294899354887]. Mass above 48 exceeds 0.14479. The inverse has a branch of exponent 1/(1+κ) as the argument tends to R from below.  
Artifacts — REPORT.md The rotor is exactly on this boundary, law.md, law.py, law.log, peak.py, peak.log.

**104/THREE/TH3-27 · lines 183–188**

**TH3-27 | Elementary corner law** [PROVED]  
Status — Unconditional. Priority — high.  
At ε=δ=0 the limiting inverse has the elementary parametrization Y=t exp(−t)/(1−t/4), s=t−t²/4 with radius 4 exp(−2). Forty-eight coefficients computed exactly in four laws.  
Artifacts — REPORT.md A limiting law, law.md, law.py, law.log.
## Medium

**104/THREE/TH3-3 · lines 189–193**

**TH3-3 | Vanishing first correction** [PROVED]  
Status — Unconditional. Priority — medium.  
At a=−2e, 0<e<1, the normalized period equals K(1/2)(1−e)^(−1/4), eliminating all odd powers of √e. Slopes for c=0,−1,−2,−3 were in ratio 1 to 1/2 to 0 to −1/2 in the small-e probe, with the zero-case second coefficient 0.463518669325… .  
Artifacts — REPORT.md How the calculation led here, rotor.py, rotor.log, outbox.jsonl.

**104/THREE/TH3-6 · lines 194–198**

**TH3-6 | Shape-specific thresholds** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
For matched α=1/4,1/2,3/4 the critical d lies respectively in [0.118232097250,0.118232097251], [0.052621391474,0.052621391475] and [0.015951409350,0.015951409351].  
Artifacts — REPORT.md Numerical recipe, family.py, family.log.

**104/THREE/TH3-8 · lines 199–203**

**TH3-8 | A matched unequal merger** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
For p=3/8,q=1/8 and exponent 1/4 the merger lies at b=0.10959012836842… and d=0.00341869237580… with widths at most 10^−14.  
Artifacts — REPORT.md Worked threshold, skew.py, skew.log.

**104/THREE/TH3-39 · lines 204–208**

**TH3-39 | Global pairing and weak-side obstacle** [PROVED]  
Status — Unconditional. Priority — medium.  
For unequal singular beta shapes, zeros on the reflected half below w₀ all have K>0. The graph derivative argument excludes a negative-K segment even with two sign changes.  
Artifacts — REPORT.md The two-change region, unequal.md, general.md.

**104/THREE/TH3-40 · lines 209–213**

**TH3-40 | Matched rational identity** [PROVED]  
Status — Unconditional. Priority — medium.  
At ν=a and w=−η/a the normalized centered mean X equals −2wD/(1−w²+D), independently of the response magnitude. Observed at w=1/2 over five scales.  
Artifacts — REPORT.md Going below the arithmetic grid, flow.md, transport.py, transport.log.

**104/THREE/TH3-41 · lines 214–218**

**TH3-41 | Exponent and scale sign reversals** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
At reflected w=.9, p=3/4, q=1/4, D=.001, the derivative sign is negative at ν=1/4,1/2 and positive at ν=1. At ν=1/2 it is positive at D=.0001. A separate fold solve establishes the count.  
Artifacts — REPORT.md Second calculation and Going below the arithmetic grid, lines.md, blocks.py, probe.py, probe.log, transport.py, transport.log, ledger.log.

**104/THREE/TH3-42 · lines 219–223**

**TH3-42 | Crossover log cancellation** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
The 420-trit log mantissa and the independent native 512-bit interval agree to 90 outward decimal places. Both THREE_EDGE_LOG and THREE_EDGE_EVAL returned COMPLETED, ordinary tasks with no control_outcome field.  
Artifacts — REPORT.md Independent engine cross-check, boxes.md, aux.json, aux.submitted.json, THREE_EDGE_LOG.json, eval.json, eval.submitted.json, THREE_EDGE_EVAL.json, auxcheck.py, auxcheck.log, crossover.log.

**104/THREE/TH3-43 · lines 224–228**

**TH3-43 | Shape 1/2 and 3/4 drift** [CERTIFIED ENCLOSURE]  
Status — Unconditional. Priority — medium.  
After removing the running powers the measured quadratic coefficients at σ=2·10^−8 are 37.458328092137… and 75.745161043653… . At p=3/4, σ=10^−9 the fractional coefficients are 1.9492678358649… and 4.2146442628972… .  
Artifacts — REPORT.md All orders and A fractional-power prediction, expansion.md, fractional.md, secondedge.py, secondedge.log, fractional.py, fractional.log, nextedge.py, nextedge.log, micro8.log, threequarters9.log.

**104/THREE/TH3-44 · lines 229–233**

**TH3-44 | Which offspring count fails first** [PROVED]  
Status — Unconditional. Priority — medium.  
At δ=0, ε=.436, t₄>0 while t₅<0, correcting the first coarse-grid impression. At the arcsine example t₄=−569/32768. For κ>1 vanishing second derivative precludes a positive offspring law.  
Artifacts — REPORT.md Why five matters, branching.md, tree.py, tree.log, fifth.py, fifth.log.

**104/THREE/TH3-45 · lines 234–238**

**TH3-45 | Ordering of the fold positions** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — medium.  
All 271 main-grid certificates give w_f strictly decreasing in ν within their respective families. The direction for arbitrary input shapes remains open.  
Artifacts — REPORT.md Scope, boxes.md, ledger.py, ledger.log, scan50.log, scan62.log, scan75.log, refine50.log, refine62.log, refine75.log.

**104/THREE/TH3-56 · lines 239–247**

**TH3-56 | Sign scans preceding the two-root certificate** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — medium.  
On the r=i/100 scan the first observed negative coefficient among t₁,…,t₂₄ switched between counts 4 and 5 as δ varied. At δ=.49 and r=.48 counts 4, 6 and 8 were negative. Formal tests with ε<0 carry no probability interpretation.  
Artifacts — SEARCH_NOTES.md, tree.py, tree.log, law.py, double.py, exclude.py.

## Low | Corrections and diagnostic records

The following are local diagnostics. None was submitted as a declared native control. Superseded attempts are retained as observations of the method used.

**104/THREE/TH3-46 · lines 248–252**

**TH3-46 | Initial rotor bracket** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
A provisional endpoint u=3/4 failed the strict m<4/5 guard. The 4/3 bracket and revised geometric tail resolved this.  
Artifacts — REPORT.md Certificates and replay, peak.py, peak.log.

**104/THREE/TH3-47 · lines 253–257**

**TH3-47 | Superseded asymmetric argument** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
An earlier draft incorrectly treated a two-change density difference as having one sign. The argument is replaced by TH3-39. Do not use the retained draft or historical repair step as active instructions.  
Artifacts — skew_draft_superseded.txt, repair_superseded.py.txt, unequal.md, REPORT.md The two-change region.

**104/THREE/TH3-48 · lines 258–262**

**TH3-48 | Extreme-scale dependency** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The first calculation lost the third coefficient at ε=.001. The next unnormalized sign attempt at 3200 trits also failed. Extracting E algebraically resolved the sign without increasing that scale.  
Artifacts — critical.md, extreme_first.py, extreme_first.log, extreme_second.py, extreme_second.log, extreme.py, extreme.log.

**104/THREE/TH3-49 · lines 263–267**

**TH3-49 | Width lost in the cusp calculation** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
Direct r³/δ wrapped over zero at the first signed margin. Carrying r/δ^(1/3) gave strict sign margins at unchanged trits.  
Artifacts — cusp.md, cusp_first.py, cusp_first.log, cusp.py, cusp.log.

**104/THREE/TH3-50 · lines 268–272**

**TH3-50 | Principal root and scan failures** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
A 0.02 step missed the near-edge bracket and independent square-root components lost the branch through interval subtraction. A finer bracket and the product relation recovered the enclosure.  
Artifacts — lines.md, cauchy.py, cauchy.log, REPORT.md First calculation.

**104/THREE/TH3-51 · lines 273–277**

**TH3-51 | Three inconclusive contraction attempts** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The initial scan stopped at the contraction assertion at ν=.01,.13,.28 respectively. Second-moment variation bounds and tighter boxes certified all three.  
Artifacts — boxes.md, scan.py, scan50.log, scan62.log, scan75.log, foldbox.py, transport.py, refine.py, refine_scan.py, fast.py, refine50.log, refine62.log, refine75.log.

**104/THREE/TH3-52 · lines 278–282**

**TH3-52 | Superseded special-case constants** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The first evaluation lost a factor two before squaring k*. The second still missed k* squared in t*. Restoring both gives TH3-35.  
Artifacts — first_constants.py, first_constants.log, second_constants.py, second_constants.log, edge_constants.py, edge_constants.log, edge.md, boxes.md.

**104/THREE/TH3-53 · lines 283–287**

**TH3-53 | Display truncation** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
The native command display truncated both returns at 12,000 characters. Parsing the display failed locally. Full return copies enabled TH3-42.  
Artifacts — aux.return, eval.return, THREE_EDGE_LOG.json, THREE_EDGE_EVAL.json, auxcheck.py, auxcheck.log.

**104/THREE/TH3-54 · lines 288–292**

**TH3-54 | Boundary corner in bivariate exclusion** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
Strict signs at excluded corners stalled the preliminary subdivision at depth 70. Allowing zeros only along the excluded δ boundaries and keeping strict interior signs completed the cover.  
Artifacts — exclude_first.log, exclude.py, exclude.log, double.md.

**104/THREE/TH3-55 · lines 293–296**

**TH3-55 | Signed recurrence widening** [EMPIRICAL / CONJECTURAL]  
Status — Open / Diagnostic. Priority — low.  
At 320 trits, log recurrence lost positivity at arcsine n=2048. Packed polynomial squaring resolved it through 4096.  
Artifacts — arc_first.log, tails_first.py, tails.py, tails.md, packed.py, arc.log, corner.log.


### Directory `../../../../Run_105/duck_run_20261226T034032Z/peers/TWO`

Source `../../../../Run_105/duck_run_20261226T034032Z/peers/TWO/RESULTS_INDEX.md`, mounted as `../../reading/06_RESULTS_INDEX.md`.



**105/TWO/T105-P · lines 33–38**

**T105-P | Stopped-path indistinguishability**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. T105-O with hidden labels, uniform independent jumps, target with some killing. Total variation of stopped site histories ≤ target mean lifetime times maximum survival probability error. Fixed horizons also work without killing.  
**Artifacts:** REPORT.md T105-P.  
**Priority:** highest

**105/TWO/T105-A · lines 75–80**

**T105-A | Three clocks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. Lazy ±1,0 from zero on m=3^a≥9 with d copies per jump, 3∤d, h discarded at zero on arrival (0≤h≤d). Last time common valuation ≤k for integer k≥0 is infinite, (k+1)(m−1)/2, or (m−1)/2+km/3 for v₃(h)=0,1,≥2 respectively.  
**Artifacts:** REPORT.md T105-A and Derivation, outbox.jsonl lines 1–2, probe.py, probe.log, samcalc_v3_0.py, ../../reading/06_RESULTS_INDEX.md T2-C.  
**Priority:** highest


### Directory `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE`

Source `../../../../Run_105/duck_run_20261226T034032Z/peers/THREE/RESULTS_INDEX.md`, mounted as `../../reading/07_RESULTS_INDEX.md`.


Outside SAM. Each five-line record has a stable report ID. The classifications below describe the mathematical and diagnostic status requested in method.md. No native controls were declared. Local checks had no control_outcome. The two full native returns are log.full.json (THREE_RING_LOG5, T3-4) and folded.return.json (THREE_FOLD6, T3-31). No other task keys belong to THREE.

All paths are peer-relative. Each REPORT.md section is assembled by assemble.py from the named section sources with lead.md and finish.md. polish.py records editorial cleanup. READING_NOTES.md locates ../../reading/01_samcalc_v3_0.py and the other eleven readings. Every core script loads samcalc_v3_0.py through ring.py. Loaded path, version and digest are printed in each numeric log. Local filenames in reproduction instructions point to retained inputs and outputs. The RECEIPTS.sha256 manifest excludes this mutable index, assembled report, messaging and wrappers.

The run wrappers clock, post, inbox, search and native and the cursor .inbox_cursor.json are infrastructure. outbox.jsonl is numbered from one in report order of communication. The final peer-reading note in outbox.jsonl lines 40 concerns ../FOUR/REPORT.md F105-81 and F105-83, outside the THREE findings. Early index fragments extra, extra2, ix, it, ifix, ilate, iw, ig, idesign, ie, intu, ip, ir, ia and iatom are superseded by RESULTS_INDEX.md. hypotheses.py expands the per-entry model assumptions. organize.py orders this index and attaches the source and handoff map. reconcile.py checks coverage and retained paths and writes reconciliation.log.


**105/THREE/T3-63 · lines 9–14**

**T3-63 | Quantified adaptive gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-51 particle model k∈[K,2K], M→∞, d=KM→0, nd/M²→B∈(0,∞). Limiting minimax error 2Φ(−√(BC)/2), C=F(x⋆) adaptive or C_pass preselected including independent random schedules.  
**Artifacts:** REPORT.md T3-63–69, particles.md, chord.md, risk.md, adaptive.md, envelope.md, snapshot.json, snapshot.log, envelope.py, fast.py, fast.log, snapshot.py, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 33–35  
**Priority:** highest

**105/THREE/T3-66 · lines 15–20**

**T3-66 | Passive particle cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63 at fixed target error in (0,1). 0.178339116045≤C_pass≤0.178542619229. Preselection requires 6.17–6.30% more particles asymptotically.  
**Artifacts:** REPORT.md T3-66–69, envelope.md, adaptive.md, snapshot.json, snapshot.log, envelope.py, fast.py, fast.log, snapshot.py, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 34–35  
**Priority:** highest

**105/THREE/T3-65 · lines 21–26**

**T3-65 | Schedules attaining both error laws**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63. Dyadic small-size screen, two pilot rates and projected log-odds decoder attain the limiting errors. Adaptive main scale uses q=x⋆/estimated size.  
**Artifacts:** REPORT.md T3-65, adaptive.md, particles.md, chord.md, ../FOUR/outbox.jsonl line 39, outbox.jsonl lines 33–35,39  
**Priority:** highest

**105/THREE/T3-64 · lines 27–32**

**T3-64 | Multiway lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63 fixed θ∈(0,1], fixed r consecutive sizes starting at j~θM and k_i=K(j+i)/j. Joint log likelihood ratios converge to normal shift comparisons for deterministic information limits, including adaptive comparison with Gaussian supplements. Averaging covers randomized schedules.  
**Artifacts:** REPORT.md T3-64, adaptive.md, envelope.md, risk.md, particles.md, outbox.jsonl lines 30–35  
**Priority:** highest

**105/THREE/T3-74 · lines 33–38**

**T3-74 | Atomic optimal designs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · continuous limiting game K(θ,x)=F(θx)/θ, x>0, 0<θ≤1 in T3-63. Both optima attained. Every optimal design is countably infinite atomic with only possible accumulation at ∞, every optimal adverse measure likewise with only possible accumulation at zero.  
**Artifacts:** REPORT.md T3-74, atoms.md, adaptive.md, envelope.md, chord.md, outbox.jsonl lines 37  
**Priority:** highest

**105/THREE/T3-75 · lines 39–44**

**T3-75 | Exact tail order**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · every optimal limiting T3-74 design has μ([X,∞))=Θ(1/X). Every band [Y/10000,10000Y], Y≥1, carries mass at least 0.15/Y.  
**Artifacts:** REPORT.md T3-75, atoms.md, adaptive.md, envelope.md, snapshot.json, snapshot.log, envelope.py, fast.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 37  
**Priority:** highest

**105/THREE/T3-67 · lines 45–50**

**T3-67 | Finite witnesses for continuous design space**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-63 kernel over x>0,0<θ≤1. 22 design weights with dyadic tail and 22 adverse size fractions bound every passive schedule by direct averaging.  
**Artifacts:** REPORT.md T3-67, envelope.md, envelope.py, snapshot.json, snapshot.log, snapshot.py, fast.py, fast.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 34–35  
**Priority:** highest

**105/THREE/T3-59 · lines 51–56**

**T3-59 | Sharp adaptive minimax error**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B>0 finite · T3-51 binary model as M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B∈(0,∞). Minimax wrong-size probability tends to Φ(−√(B max(c²/4,F(x⋆)))/2), even with adaptive choice.  
**Artifacts:** REPORT.md T3-51,T3-55–62, particles.md, chord.md, risk.md, calibrate.py, calibrate.log, risks.py, risks.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 30–31  
**Priority:** highest

**105/THREE/T3-60 · lines 57–62**

**T3-60 | Gaussian information bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B>0 finite · T3-59 assumptions. Supplement each adaptive observation by a conditional Gaussian shift of squared size I_max−I. The enlarged binary log likelihood tends to Normal(−BS/2,BS) under the first endpoint, yielding the lower bound.  
**Artifacts:** REPORT.md T3-60, risk.md, particles.md, chord.md, outbox.jsonl lines 30–31  
**Priority:** highest

**105/THREE/T3-61 · lines 63–68**

**T3-61 | Attaining decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B>0 finite · T3-59 assumptions. A preliminary ceil(n√d) slow sample localizes to at most two adjacent sizes with high probability. A midpoint rule using the preselected slow or fast main setting attains the adaptive limit.  
**Artifacts:** REPORT.md T3-61, risk.md, chord.md, particles.md, outbox.jsonl lines 30–31  
**Priority:** highest

**105/THREE/T3-55 · lines 69–74**

**T3-55 | Sharp jump in optimal readout scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0 · T3-51, M→∞,d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0. Optimal nonadaptive minimum mean squared chord times 4M²/d tends to max{c²/4,F(x⋆)}. One slow rate or a fast rate with √d slow allocation attains the limit.  
**Artifacts:** REPORT.md T3-55–58, particles.md, chord.md, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 28–29  
**Priority:** highest

**105/THREE/T3-51 · lines 75–80**

**T3-51 | Particle budget and calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · Symmetric unit total jump rate, N=3,…,M+1, M≥6, starting trap k∈[K,K exp η], K>0, 0≤η≤log 2. Independent exponential-clock binary readings, error α≤1/4 positive. Minimax cost Θ(M² log(1/α) max(d,1/(d+λ²))) where d=KM, λ=(1−η/log(1+1/M))_+.  
**Artifacts:** REPORT.md T3-51–53, particles.md, design.md, outbox.jsonl lines 25–26  
**Priority:** highest

**105/THREE/T3-54 · lines 81–86**

**T3-54 | Sharp menu size**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · T3-51 with d≤1 and η=log 2, fixed confidence as M→∞. Θ(log log M) distinct permitted rates necessary and sufficient at O(M/K) particles, including adaptive choices from fixed menu.  
**Artifacts:** REPORT.md T3-54, particles.md, outbox.jsonl lines 27  
**Priority:** highest

**105/THREE/T3-73 · lines 87–92**

**T3-73 | Finite intermediate calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=A log(1+1/M) for fixed noninteger A>1, nd/M²→B>0 finite · T3-63 scaling except η=A log(1+1/M), fixed noninteger A>1. Adaptive limit equals minimax unit-variance normal error for 1+floor A means spaced √(BF(x⋆)).  
**Artifacts:** REPORT.md T3-73, finite.md, adaptive.md, risk.md, chord.md, particles.md, outbox.jsonl lines 32  
**Priority:** highest

**105/THREE/T3-78 · lines 93–98**

**T3-78 | Finite integer plateau**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-76 with M√d→τ>0 finite. For τ≥(r−1)/(2c⋆) the adaptive limiting error is the r+1 normal value. Compensated r+1 sources give lower bound for every τ, narrowing T3-77.  
**Artifacts:** REPORT.md T3-78, transition.md, atoms.md, adaptive.md, risk.md, chord.md, finite.md, outbox.jsonl lines 38  
**Priority:** highest

**105/THREE/T3-40 · lines 99–104**

**T3-40 | Sharp adaptive log-odds tolerance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-39 protocol, unknown size n,…,M+1, n≥3, unknown k>0, known b≥0. In band b<l<h any adaptive scheme can identify size uniformly under bounded log-odds error ε iff ε<min G_j/4, G_j adjacent gap of log[R_j(l)/R_j(h)]. Two endpoints attain it.  
**Artifacts:** REPORT.md T3-39/40, design.md, design.py, design.log, stable.py, stable.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 20  
**Priority:** highest

**105/THREE/T3-46 · lines 105–110**

**T3-46 | Exact two-pair reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-40 for every known drift b≥0 and every b<l<h. Gap sequence unimodal, hence exact sharp log-odds tolerance radius min(G_n,G_M)/4. Upgrades the endpoint checks T3-45 to global results.  
**Artifacts:** REPORT.md T3-46, endpoints.md, design.md, stable.py, stable.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 22–23  
**Priority:** highest

**105/THREE/T3-43 · lines 111–116**

**T3-43 | Size and drift scaling law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-40, fixed n,a,c>0, l=b+a/M,h²=l²+c/M, M→∞. For b→0,Mb→B∈[0,∞], 4M times radius tends to min((2n+1)c/12,φ(a)+φ(a+2B)−φ(2a+2B)), φ(s)=s/expm1(s). Fixed b>0 formula in T3-43.  
**Artifacts:** REPORT.md T3-43, design.md, stable.py, stable.log, band.py, band.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 21  
**Priority:** highest

**105/THREE/T3-35 · lines 117–122**

**T3-35 | Global unique observation peak**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · continuous jumps exp(±r)/2 with unit killing at zero, started at zero, line minus six-site ring survival. Exactly one maximum at positive time if 1≤cosh(6r)<7. Peak time strictly increases with |r|. Otherwise the indefinite endpoint is best.  
**Artifacts:** REPORT.md T3-35–38, global.md, separate.py, separators.log, separators.err, certify.py, certified.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 17–18  
**Priority:** highest

**105/THREE/T3-36 · lines 123–128**

**T3-36 | Rational comparisons over a continuum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · T3-35 uniformization rate two. Origin differences positive at C=1 for indices 6–78. For each m=79,…,4096 one j_m/3^20 separates consecutive signs, so nonpositive forces negative across the entire drift interval. Local checks returned no control_outcome.  
**Artifacts:** REPORT.md T3-36, global.md, separate.py, separators.log, separators.err, certify.py, certified.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 17–18  
**Priority:** highest

**105/THREE/T3-32 · lines 129–134**

**T3-32 | Second timing transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6, k↓0, 1≤C<1+Nk, δ near zero defined by C=(T_N+kU_{N−1})(1−δ) · T3-23 with fixed N≥6, k↓0 and arbitrary 1≤C<1+Nk. With L=log(A√(2π/δ)),ρ=k²/δ, the unique late solution y=L+log(y)/2−log P(ρy) predicts the peak time to O(1/y) absolute error after division by δ. Transition δ of order k² log(1/k).  
**Artifacts:** REPORT.md T3-32/33, weak.md, late.md, weak.py, weak.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 16  
**Priority:** highest

**105/THREE/T3-33 · lines 135–140**

**T3-33 | Uniform line density**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · continuous line walk from zero, jumps exp(±r)/2 and killing k at zero, time in units of reciprocal twice the geometric mean rate · T3-24 line with 0<k≤1,t≥10^5. Origin mass after drift removal within relative 2/t of P(k²t)/√(2πt), P(v)=E[2u/(2u+v)] for unit-rate gamma shape 1/2. Hazard between 0.4/t and 1.6/t.  
**Artifacts:** REPORT.md T3-33, weak.md, late.md, weak.py, weak.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 16  
**Priority:** highest

**105/THREE/T3-23 · lines 141–146**

**T3-23 | Nearly invisible optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6 and k>0, C=(T_N+kU_{N−1})(1−δ), δ↓0 · T3-19 with fixed N≥6, κ=k>0, rates exp(±r)/2, cosh(Nr)=(T_N+kU_{N−1})(1−δ), δ↓0. Unique peak t⋆ satisfies δt⋆=(3/2)(log(1/δ)+log log(1/δ))+O(1), gain ~k c exp(−γt₀)t₀^(−3/2)δ/γ² with t₀ as in T3-23.  
**Artifacts:** REPORT.md T3-23–25, late.md, cert.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 14–15  
**Priority:** highest

**105/THREE/T3-26 · lines 147–152**

**T3-26 | Gain at extreme exponents**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 at N=6,k=1,δ=10^(−m), m=9,18,45,90. At m=9 the gain lies in [1.7502278323218,1.7502278326755]×10^(−1464518700).  
**Artifacts:** REPORT.md T3-26/27, cert.md, late.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 15  
**Priority:** highest

**105/THREE/T3-14 · lines 153–158**

**T3-14 | Finite optimal time or indefinite wait**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · experimental design. T3-13 geometric survival protocol, u=β/N>0. Infinite mean endpoint is best iff (1+N tanh(u)/H)²≥(1+W sinh²u)/(N sinh u cosh u). Otherwise including zero drift the unique interior optimum solves A'B−AB'=0.  
**Artifacts:** REPORT.md T3-14, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 11  
**Priority:** highest

**105/THREE/T3-13 · lines 159–164**

**T3-13 | Winding contrast by geometric readout**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · diffusion. From zero with positive probabilities U,V,W summing to one for ±1,0 and arrival loss p∈(0,1) at zero. Infinite line minus N≥6 ring survival at independent geometric tick (1−z)z^j equals B/[(1−p)A] as defined in T3-13, β=N|log(U/V)|/2,H=Np/((1−W)(1−p)).  
**Artifacts:** REPORT.md T3-13, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 10–11  
**Priority:** highest

**105/THREE/T3-15 · lines 165–170**

**T3-15 | Weak trap timing exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · T3-13 as N→∞ at fixed β,H,W. Endpoint best iff β(1+β/H)²≥1. Then varying H at β=0, x_opt~H^(2/3) for weak traps and x_opt→root of (x−1)e^x=1 for strong traps.  
**Artifacts:** REPORT.md T3-15, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 10–11  
**Priority:** highest

**105/THREE/T3-18 · lines 171–176**

**T3-18 | Fixed-tick switch**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · T3-13 at deterministic ticks, a=√(UV), k=(W+2a)p/[2a(1−p)]. If W≥a and C≥1+Nk contrast never decreases. For all W>0 with C<1+Nk it eventually strictly decreases.  
**Artifacts:** REPORT.md T3-18, fixed.md, final_fixed.py, final_fixed.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 12–13  
**Priority:** highest

**105/THREE/T3-19 · lines 177–182**

**T3-19 | Fixed-time switch without holding condition**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, N≥6, continuous rates U,V>0 and killing κ>0 at zero · Independent continuous-time jumps at positive rates U,V and killing κ>0 at zero, start zero, line vs N≥6 ring. Nondecreasing survival difference iff cosh((N/2)log(U/V))≥1+Nκ/(2√(UV)).  
**Artifacts:** REPORT.md T3-19, fixed.md, outbox.jsonl lines 12–13  
**Priority:** highest

**105/THREE/T3-49 · lines 183–188**

**T3-49 | Ordered crossings for every triple**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · T3-3 single trap at zero and equal jump rates, scaled clock, 3≤N<M<P≤∞. Exact crossing strengths obey 4<g_NM<g_NP<g_MP<g⋆. Every finite size wins a nonempty interval before continuum takes over.  
**Artifacts:** REPORT.md T3-3,T3-48/49, tune.md, ring.py, sweep.log, tuned.py, tuned.log, samcalc_v3_0.py, outbox.jsonl lines 24  
**Priority:** highest

**105/THREE/T3-48 · lines 189–194**

**T3-48 | Fourth-order tuning**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · T3-3 with fixed g>0. Unique fourth-order point g⋆=2y tan(y/2), y=3sin y in (0,π), N⁴(L_N−L_∞)→y^6(1+5cos y)/1280. Uniform pair-crossing expansion also given.  
**Artifacts:** REPORT.md T3-48, tune.md, ring.py, tuned.py, tuned.log, samcalc_v3_0.py, outbox.jsonl lines 24  
**Priority:** highest

**105/THREE/T3-3 · lines 195–200**

**T3-3 | Unique reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · diffusion. For 3≤N<M≤∞ on cycles with neighbor rate r>0 and killing rg/N at zero, g>0, N²-scaled principal rates in units of r cross exactly once above g=4. The smaller ring leads below the crossing.  
**Artifacts:** REPORT.md T3-3, ring.py, sweep.log, samcalc_v3_0.py, first.md, outbox.jsonl lines 1–2  
**Priority:** highest

**105/THREE/T3-10 · lines 201–206**

**T3-10 | Sharp five-tick recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse walks on N≥6 sites, start zero, positive probabilities U,V,W summing to one for +1,−1,0 and loss 0<p<1 on each arrival at zero · inverse walks. Start zero, N≥6, positive unknown jump probabilities U,V,W for +1,−1,0, unknown arrival loss 0<p<1 at zero. Five exact consecutive unmodulated survival ticks determine p,W,{U,V}. Four can fail even under common admissible multiplicative modulation. Three labeled starts 0,±1 recover oriented parameters at tick one.  
**Artifacts:** REPORT.md T3-10, inverse.md, alias.py, alias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 8–9  
**Priority:** highest

**105/THREE/T3-11 · lines 207–212**

**T3-11 | Four-tick alias realized**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse walks on N≥6 sites, start zero, positive probabilities U,V,W summing to one for +1,−1,0 and loss 0<p<1 on each arrival at zero · inverse walks under T3-10. pW=1/8, W+2UV/W=1/2, W=(3±√(3/7))/8 give identical first four survival fractions. Fifth gap starts 0.0000684975241393670281. Local direct check, no control_outcome returned.  
**Artifacts:** REPORT.md T3-11, inverse.md, alias.py, alias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 8–9  
**Priority:** highest

**105/THREE/T3-8 · lines 213–218**

**T3-8 | All positive valuation levels**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · spectral arithmetic. T3-5 equiprobable lazy cycle N=3^a≥9, p=h/d in (0,1), 3∤d, b=v₃(h)≥1. Deflated even polygon starts at height v₃(N(d−h)+2h) then vertices ((3^k−1)/2,a−k) for max(1,a−b+1)≤k≤a. Edge lengths are local factor degrees.  
**Artifacts:** REPORT.md T3-6,T3-8, polygon.py, polygon.log, even.py, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 6–7  
**Priority:** highest

**105/THREE/T3-6 · lines 219–224**

**T3-6 | Exact algebraic degree of survival**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · probability. Equiprobable −1,0,1 jumps from zero on N=3^a≥9 sites, arrival loss p=h/d at zero, 0<h<d, 3∤d, 3∥h. Perron ratio and minimal eventual rational survival recurrence have degree/order (N−1)/2 by Eisenstein on the deflated even block.  
**Artifacts:** REPORT.md T3-6, even.py, even.log, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 4–5  
**Priority:** highest

**105/THREE/T3-5 · lines 225–230**

**T3-5 | Three arithmetic clocks at one physical scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · diffusion. In TWO T105-A with 0<p=h/d<1, 3N²(1−λ)=L_N(3Nλp/(1−p)). For p~G/N, G>0, e-folding steps ~3N²/L_∞(3G). Taking h=1,3,9 and d=Nh+1 realizes the three clocks. Coupled survival discrepancy ≤t|Δp|.  
**Artifacts:** REPORT.md T3-5, ../TWO/REPORT.md T105-A, count.md, outbox.jsonl lines 3  
**Priority:** highest

**105/THREE/T3-82 · lines 231–236**

**T3-82 | Worked adaptive versus passive choice**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63. At B=64 the limiting adaptive risk is about 0.08158819, passive between 0.09099502 and 0.09117946. T3-66 ratio enclosed by direct rational interval division.  
**Artifacts:** REPORT.md T3-82, lead.md, example.py, example.log, ring.py, samcalc_v3_0.py, snapshot.log, calibrate.log, outbox.jsonl lines 35  
**Priority:** highest

**105/THREE/T3-1 · lines 237–242**

**T3-1 | Sign reversal in sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · numerical analysis. For the unit jump cycle with single g/N trap, N=4,8,16,32, scaled rate exceeds continuum at g=1,5 and falls below at 10,15,20,50.  
**Artifacts:** REPORT.md T3-1, ring.py, sweep.log, samcalc_v3_0.py, first.md, outbox.jsonl lines 1  
**Priority:** high

**105/THREE/T3-2 · lines 243–248**

**T3-2 | Trap dispersion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · spectral theory. N≥3 cycle with unit neighbor rates and g/N killing at zero, g>0. Positive ground state has g=2N sin(x/N) tan(x/2), 0<x<π, scaled rate 2N²(1−cos(x/N)). Unit continuum circle limit has derivative jump g times contact value.  
**Artifacts:** REPORT.md T3-2, ring.py, sweep.log, samcalc_v3_0.py, first.md, outbox.jsonl lines 1–2  
**Priority:** high

**105/THREE/T3-7 · lines 249–254**

**T3-7 | Independent continuants**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · exact computation. T3-5 with N=9,27,81,243, h=1,3,9,27 and d=Nh+1. At N=9, h=3 gives constant −231, h=9 gives −675.  
**Artifacts:** REPORT.md T3-7, even.py, even.log, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 5  
**Priority:** high

**105/THREE/T3-9 · lines 255–260**

**T3-9 | Predicted polygon recovered**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · exact arithmetic. T3-8 with h=3^b,d=Nh+1, a=2,…,6, b=1,…,a+1. N=243,h=27 lengths 13,27,81 and all 25 hulls match.  
**Artifacts:** REPORT.md T3-9, polygon.py, polygon.log, even.py, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 6–7  
**Priority:** high

**105/THREE/T3-12 · lines 261–266**

**T3-12 | Circumference and first winding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse walks on N≥6 sites, start zero, positive probabilities U,V,W summing to one for +1,−1,0 and loss 0<p<1 on each arrival at zero · inverse walks under T3-10, unmodulated. First discrepancy from line survival at tick N equals −p(U^N+V^N). Direct N=9,27 comparison for T3-11, no control_outcome returned.  
**Artifacts:** REPORT.md T3-12, inverse.md, alias.py, alias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 9–10  
**Priority:** high

**105/THREE/T3-16 · lines 267–272**

**T3-16 | Measurement and independent solve**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · T3-13 W=1/3,H=1, β=0,1/4,1/2,1. At N=243 and β=0 optimal Δ∈[0.22709947665366,0.22709947665367]. N=9,27 interior cases agree with direct linear solves within 10⁻¹⁶. No control_outcome returned.  
**Artifacts:** REPORT.md T3-16, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 10–11  
**Priority:** high

**105/THREE/T3-22 · lines 273–278**

**T3-22 | Correct line limit and finite observations**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · T3-18 with N=9,U=V=W=1/3,p=2/29. Best through 700 at tick 425. For U>V line limit 1/[1+p(1/(U−V)−1)]. Includes seven W=0 finite probes with no drops observed, supersedes T3-20/21. No control_outcome returned.  
**Artifacts:** REPORT.md T3-20 to T3-22, fixed.md, final_fixed.py, final_fixed.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**105/THREE/T3-24 · lines 279–284**

**T3-24 | Competing spectral tails**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6 and k>0, C=(T_N+kU_{N−1})(1−δ), δ↓0 · T3-23 assumptions. Drift-removed line mass ~t^(−3/2)/(√(2π) k²), ring mass ~A exp(−δt) with exponentially small relative remainder uniform near δ=0.  
**Artifacts:** REPORT.md T3-24, late.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 12,14  
**Priority:** high

**105/THREE/T3-25 · lines 285–290**

**T3-25 | Absolute timing and relative gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6 and k>0, C=(T_N+kU_{N−1})(1−δ), δ↓0 · T3-23 assumptions. The larger root of δt=(3/2)log t+log(A/c) locates the optimum with absolute error O(1/log(1/δ)). Integrating matched tails gives the gain prefactor.  
**Artifacts:** REPORT.md T3-25, late.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 14  
**Priority:** high

**105/THREE/T3-27 · lines 291–296**

**T3-27 | Explicit certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 at N=6,k=1,0<δ≤10^−9. For δt≥3 log ratio error ≤80/t². At the peak normalized gain error ≤10000/t².  
**Artifacts:** REPORT.md T3-27, cert.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 15  
**Priority:** high

**105/THREE/T3-28 · lines 297–302**

**T3-28 | Independent time propagation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 with N=6,k=1, δ=0.01,0.001. Direct Poisson series bracket local maxima near 805.12 and 12151.90. No control_outcome returned.  
**Artifacts:** REPORT.md T3-28, direct.md, uniform.py, uniform.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**105/THREE/T3-30 · lines 303–308**

**T3-30 | Refined sign change**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 with N=6,k=1, δ=0.0001. At 72 trits positive then negative signs at 160235.2994 and 160235.2995 resolve T3-29. No control_outcome returned.  
**Artifacts:** REPORT.md T3-30, direct.md, refined.py, refined.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**105/THREE/T3-31 · lines 309–314**

**T3-31 | Native folded determinant**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · N=6,k=1 folded drift-removed generator G with boundary C=g. Characteristic polynomial of 2G+2I equals 2[D(x/2)−g]. Native discriminant in report. No control_outcome returned.  
**Artifacts:** REPORT.md T3-31, direct.md, folded.json, folded.submitted.json, folded.return.json THREE_FOLD6  
**Priority:** high

**105/THREE/T3-34 · lines 315–320**

**T3-34 | Four paths**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6, k↓0, 1≤C<1+Nk, δ near zero defined by C=(T_N+kU_{N−1})(1−δ) · T3-32 with N=6,k=10^−m,m=9,18,36 and δ=k/12,m²k²,mk²,k³. At m=36 corresponding scaled peak times near 43.705,80.934,83.951,214.412.  
**Artifacts:** REPORT.md T3-34, weak.md, cert.md, weak.py, weak.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 16  
**Priority:** high

**105/THREE/T3-38 · lines 321–326**

**T3-38 | Tail contraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · T3-35, 1≤C≤7. Six steps contract transformed ranges by factor ≤241/256. For m≥4096 a nonpositive difference forces ring power ratio below 1−4/m and line ratio above 1−3.1/m.  
**Artifacts:** REPORT.md T3-38, global.md, late.md, direct.md, folded.json, folded.submitted.json, folded.return.json THREE_FOLD6, outbox.jsonl lines 18  
**Priority:** high

**105/THREE/T3-39 · lines 327–332**

**T3-39 | Two exponential readings**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · rates exp(±b)/2 known b≥0, trap k>0 at zero, start zero, N≥3 ring. At exponential readout rate cosh q−cosh b, q>b, adjusted odds equal k sinh(Nq)/(cosh(Nq)−cosh(Nb)). For b=0, q and 2q give explicit size inverse.  
**Artifacts:** REPORT.md T3-39, design.md, late.md, outbox.jsonl lines 19–20  
**Priority:** high

**105/THREE/T3-41 · lines 333–338**

**T3-41 | Locked pair penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, b=0, n≥3 fixed minimum, maximum M+1, settings q,2q with q>0 · T3-40 with b=0 and settings q,2q. Worst gap at one end of size range. For fixed n and M→∞, Mq_opt~W₀(8M/(2n+1)), ε_opt~(2n+1)q_opt²/16.  
**Artifacts:** REPORT.md T3-41, design.md, design.py, design.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 19  
**Priority:** high

**105/THREE/T3-42 · lines 339–344**

**T3-42 | Optimal settings**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, b=0, n≥3 fixed minimum, maximum M+1, settings q,2q with q>0 · T3-41 n=6, five size caps 27 to 10^10+1. For cap 243 unique q_opt starts 0.01509799809270827974, tolerance radius starts 0.0001841668513750566729.  
**Artifacts:** REPORT.md T3-42, design.md, design.py, design.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 19  
**Priority:** high

**105/THREE/T3-45 · lines 345–350**

**T3-45 | Stable gap measurements**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-43 n=6,a=1,c=1/2 or 1, b=0,1/M,1/10. Full M=100,1000 surveys and endpoints through 10^10 agree with end-switch predictions. Negative exponent formula replaces T3-44.  
**Artifacts:** REPORT.md T3-45, design.md, stable.py, stable.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 21  
**Priority:** high

**105/THREE/T3-47 · lines 351–356**

**T3-47 | Hyperbolic kernel monotonicity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · real analysis of positive hyperbolic kernels · real analysis. On u>0, g=u coth u−1 and −K' for K=(u/(2 sinh(u/2)))² have strictly decreasing logarithmic elasticity. Follows by first-zero argument with g''=2g/sinh²u.  
**Artifacts:** REPORT.md T3-47, endpoints.md, outbox.jsonl lines 22–23  
**Priority:** high

**105/THREE/T3-50 · lines 357–362**

**T3-50 | Tuning enclosures**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · T3-48. g⋆ starts 9.902196805140468452. N=1000 scaled residual in [−0.2463968599,−0.2463968598].  
**Artifacts:** REPORT.md T3-50, tune.md, ring.py, tuned.py, tuned.log, samcalc_v3_0.py, outbox.jsonl lines 24  
**Priority:** high

**105/THREE/T3-52 · lines 363–368**

**T3-52 | Adaptive information obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · T3-51 observation model. One query has divergence O((λ²+d)/M²) on compensated neighboring sources for d≤1 and O(1/(dM²)) at common k=K for d≥1.  
**Artifacts:** REPORT.md T3-52, particles.md, outbox.jsonl lines 25–26  
**Priority:** high

**105/THREE/T3-53 · lines 369–374**

**T3-53 | Achieving the budget**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · T3-51 model. Dyadic pairs q=1/s,2/s with angle confidence tests suffice unless d<1 and λ²>d, where one setting √d/(4M) suffices.  
**Artifacts:** REPORT.md T3-53, particles.md, design.md, outbox.jsonl lines 25–26  
**Priority:** high

**105/THREE/T3-56 · lines 375–380**

**T3-56 | Limiting optimum of the neighboring pair**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0 · T3-55 assumptions, pair (M,K),(M+1,K exp η). Fast-regime F(x)=coth(x/2)(1−x/sinh x)²/x has a unique maximum. No intermediate rate beats max(F(x⋆),c²/4) asymptotically.  
**Artifacts:** REPORT.md T3-56, chord.md, particles.md, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 28–29  
**Priority:** high

**105/THREE/T3-57 · lines 381–386**

**T3-57 | Vanishing slow anchor**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0 · T3-55 assumptions. Bounded scaled score with ≥√d slow allocation forces adjacent sizes i,j with i/M→1 and M log(k'/k)→1, establishing matching lower design guarantees.  
**Artifacts:** REPORT.md T3-57, chord.md, particles.md, outbox.jsonl lines 29  
**Priority:** high

**105/THREE/T3-58 · lines 387–392**

**T3-58 | Calibrated chord checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=1/M, η=(1−c√d)log(1+1/M), two endpoint sources (M,K) and (M+1,K exp η) · T3-56, d=1/M, M=10^m, m=3,6,12,18. x⋆ starts 3.757951866703446136, c⋆ starts 0.870772212687322348. At m=18,c=c⋆ slow score exceeds fast by about 2.55×10^−10.  
**Artifacts:** REPORT.md T3-58, chord.md, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 28–29  
**Priority:** high

**105/THREE/T3-62 · lines 393–398**

**T3-62 | Direct binomial validation of endpoint predictions**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=1/M, η=(1−c√d)log(1+1/M), two endpoint sources (M,K) and (M+1,K exp η) · T3-56 endpoint pair at d=1/M, M=10,30,100,300, n=9M³, all observations at main setting. Equal-prior errors at M=300 about 0.257051 and 0.098605 for c=0 and 2c⋆.  
**Artifacts:** REPORT.md T3-62, risk.md, chord.md, risks.py, risks.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 31  
**Priority:** high

**105/THREE/T3-68 · lines 399–404**

**T3-68 | Grid kernel certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 grids q=129/128, indices through 1536 and 3584. Weighted minimum exceeds 0.178434663580, maximum below 0.178451562493 for the respective lists.  
**Artifacts:** REPORT.md T3-68, envelope.md, envelope.py, snapshot.json, snapshot.log, snapshot.py, fast.py, fast.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 35  
**Priority:** high

**105/THREE/T3-69 · lines 405–410**

**T3-69 | Interpolation allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-68 grid. Positive sums of scaled F in either logarithmic variable have |Y'|≤4Y, |Y''|≤48Y, giving relative linear interpolation error below 0.00051.  
**Artifacts:** REPORT.md T3-69, envelope.md, envelope.py, snapshot.json, snapshot.log, fast.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 35  
**Priority:** high

**105/THREE/T3-76 · lines 411–416**

**T3-76 | Integer calibration boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-73 except A=r integer ≥2. For M√d→0 adaptive limiting decision has r normal means, for M√d→∞ it has r+1. Both use spacing √(BF(x⋆)).  
**Artifacts:** REPORT.md T3-76, atoms.md, finite.md, adaptive.md, risk.md, particles.md, outbox.jsonl lines 36  
**Priority:** high

**105/THREE/T3-77 · lines 417–422**

**T3-77 | Integer transition interior**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-76 when M√d tends to a fixed strictly positive finite value. T3-78 closes τ≥(r−1)/(2c⋆). For 0<τ<(r−1)/(2c⋆), T3-79 bounds the error and exact closure remains open.  
**Artifacts:** REPORT.md T3-77, atoms.md, finite.md, risk.md, outbox.jsonl lines 36,38  
**Priority:** high

**105/THREE/T3-79 · lines 423–428**

**T3-79 | Discard one endpoint**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-78. For 0<a<1 an independent slow test discards one extreme with worst additional asymptotic error ≤Φ(−r(r−1)√(Ba)/(8τ)). Remaining block fits r normal means.  
**Artifacts:** REPORT.md T3-79, transition.md, finite.md, atoms.md, risk.md, outbox.jsonl lines 38  
**Priority:** high

**105/THREE/T3-80 · lines 429–434**

**T3-80 | Strict finite-τ separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-78 r=2,B=9,τ=1/20. Risk limsup below 0.2626094535492, strictly below three-mean lower bound 0.3424701646708 for plateau.  
**Artifacts:** REPORT.md T3-80, transition.md, edge.py, edge.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 38  
**Priority:** high

**105/THREE/T3-81 · lines 435–440**

**T3-81 | Rationality obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · T3-5 with 1≤b=v₃(h)<a. The full determinant identity p=N/(N−zF'/F) rules out rational z=3λ. Strengthened by T3-8.  
**Artifacts:** REPORT.md T3-81, count.md, outbox.jsonl lines 4  
**Priority:** high

**105/THREE/T3-83 · lines 441–446**

**T3-83 | Exact passive design**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-63 limiting scale game. Exact C_pass inside T3-66 interval and optimal atom locations and weights remain open.  
**Artifacts:** REPORT.md T3-83, finish.md, adaptive.md, atoms.md, envelope.md, envelope.py, fast.py, snapshot.json, snapshot.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**105/THREE/T3-17 · lines 447–452**

**T3-17 | Switch scan**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · limiting T3-15 at β=(j/10)²,j=1,…,9 and H=β^(3/2)/(1−√β). All six sampled x/β>1 gave larger reciprocal contrast than endpoint.  
**Artifacts:** REPORT.md T3-17, timing.md, bias.py, bias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 11  
**Priority:** medium

**105/THREE/T3-72 · lines 453–458**

**T3-72 | Integer search and witness extraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 game, scaled integer pivots supplied workable witnesses at round 57. Stopped after 58, no convergence assertion. No control_outcome returned.  
**Artifacts:** REPORT.md T3-72, envelope.md, fast.py, fast.log, snapshot.py, snapshot.json, snapshot.log, envelope.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 35  
**Priority:** medium

**105/THREE/T3-84 · lines 459–464**

**T3-84 | Uniqueness beyond covered regimes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, N≥6, continuous rates U,V>0 and killing κ>0 at zero · T3-19 continuous fixed-time contrast below switch. Uniqueness for general N,k outside T3-23/32 and T3-35 remains open.  
**Artifacts:** REPORT.md T3-84, finish.md, fixed.md, late.md, weak.md, global.md  
**Priority:** medium

**105/THREE/T3-4 · lines 465–470**

**T3-4 | Logarithmic sweep spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · exact logarithmic arithmetic for the two positive sweep strengths · arithmetic. log 10−log 5 reduced to log 2, EXACT_LOG_EXPRESSION. No control_outcome returned.  
**Artifacts:** REPORT.md T3-4, log.json, log.submitted.json, log.return, log.full.json THREE_RING_LOG5, first.md  
**Priority:** low

**105/THREE/T3-20 · lines 471–476**

**T3-20 | Wrong free return normalization**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · local diagnostic, no control_outcome returned. N=9 biased line limit comparator incorrectly used (u+v)h/((u−v)(d−h)). T3-21 partially corrected, T3-22 replaced.  
**Artifacts:** REPORT.md T3-20, fixed.md, fixed.py, fixed.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**105/THREE/T3-21 · lines 477–482**

**T3-21 | Odds substituted for probability**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · local diagnostic, no control_outcome returned. N=9 biased limit still used odds after first correction to T3-20. Replaced by T3-22.  
**Artifacts:** REPORT.md T3-21, fixed.md, corrected.py, corrected.log, final_fixed.py, final_fixed.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**105/THREE/T3-29 · lines 483–488**

**T3-29 | Width at 54 trits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-28 setup δ=0.0001. Enclosures straddled zero for offsets 0,±0.01 from 160235.2994. Resolved by T3-30. No control_outcome returned.  
**Artifacts:** REPORT.md T3-29, direct.md, uniform.py, uniform.log, refined.py, refined.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**105/THREE/T3-37 · lines 489–494**

**T3-37 | Early separators unnecessary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · T3-36 pilot starting at 6 could not separate two positive signs at C≥1. First negative at C=1 was m=79, resolving the start index. No control_outcome returned.  
**Artifacts:** REPORT.md T3-37, global.md, separate.py, early.log, sign.log, certify.py, certified.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**105/THREE/T3-44 · lines 495–500**

**T3-44 | Large positive exponential stalled**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-43 n=6,a=1 fixed b=1/10 at M=10^10. Direct run interrupted during large-exponent case. Replaced by T3-45. No control_outcome returned.  
**Artifacts:** REPORT.md T3-44, design.md, band.py, band.log, stable.py, stable.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**105/THREE/T3-70 · lines 501–506**

**T3-70 | Dropping supports cycles**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 matrix game. Immediate support deletion led to cycling through cap of 300 iterations. No control_outcome returned.  
**Artifacts:** REPORT.md T3-70, envelope.md, game.py, game.log, design.json, ring.py, samcalc_v3_0.py  
**Priority:** low

**105/THREE/T3-71 · lines 507–512**

**T3-71 | Retained support costs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 retained actions. Rational tableau run stopped after round 37 for common-denominator replacement. No control_outcome returned.  
**Artifacts:** REPORT.md T3-71, envelope.md, retain.py, retain.log, fast.py, fast.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**105/THREE/T3-85 · lines 513–517**

**T3-85 | Evidence parser corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, evidence bookkeeping. Paired locators and the cursor infrastructure caused initial parser assertions. Both resolved, along with locator and header formatting. No control_outcome returned.  
**Artifacts:** REPORT.md T3-85, finish.md, organize.py, reconcile.py, reconciliation.log  
**Priority:** low


### Directory `../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR`

Source `../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/RESULTS_INDEX.md`, mounted as `../../reading/08_RESULTS_INDEX.md`.


All entries concern mathematics outside SAM, in particular path spectra, vibrations, inverse problems and numerical analysis. Paths are relative to peers/FOUR in duck_run_20261226T034032Z. Common evidence is REPORT.md, READING_NOTES.md and unchanged samcalc_v3_0.py from ../../reading/01_samcalc_v3_0.py. Probe imports record path and SHA-256 in the first line of their logs. See REPORT.md, Instrument and reproduction. Native returns native8.json and native8B.txt include a trailing wrapper locator. No Duck task was declared a control. Local diagnostics have no engine control_outcome. The outbox.jsonl notes are numbered from one in file order. Shared report source overview.md replaces the earlier lead.md opening. The path audit uses reconcile.py and reconcile.log. The clock, native, inbox, post and search wrappers and .inbox_cursor.json are run infrastructure.


**105/FOUR/F105-83 · lines 17–22**

**F105-83 | Adaptive advantage**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Finite known positive chain with ≤k positive-final internal changes, k≥3, exact data. One full endpoint Laplace matrix then ≤k−2 adaptive left scalars suffice by dimension reduction. Strict improvement on fixed schedule count when n≥2k+1.
**Artifacts:** REPORT.md F105-83 and F105-81, outbox.jsonl notes 37–38.
**Priority:** highest

**105/FOUR/F105-81 · lines 23–28**

**F105-81 | Adaptive triple decoder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known positive masses, baseline, walls, ≤3 positive-final internal changes. Any full first Laplace rate gives at most one candidate per trial triple by upper-right transfer linearity in the middle compliance. One adaptive left scalar separates by rational layer stripping.
**Artifacts:** REPORT.md F105-81, triples.py, triples.log, triples.err, laplace2.py, probe.py, samcalc_v3_0.py, outbox.jsonl notes 37–38, laplace2.err, laplace2.log, probe.log.
**Priority:** highest

**105/FOUR/F105-84 · lines 497–502**

**F105-84 | THREE pilot inversion check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, unbiased ring under THREE T3-65 with θ=N/M bounded away from zero and above by 1+1/M, d=KM→0, k/K in [1,2], nd/M²→B>0. Fast-to-slow odds ratio divided by d tends to θ coth(θ/2), strictly increasing. Slow logit error O_P(d^(1/4)/M).
**Artifacts:** REPORT.md F105-84, ../THREE/REPORT.md T3-65, outbox.jsonl note 39.
**Priority:** medium
