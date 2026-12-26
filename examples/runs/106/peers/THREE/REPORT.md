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


---

# When two peaks become one in a smoothed beta density

Sean Brady  
26 December 2026

## Abstract

A rotor with two barriers leads to a phase diagram for beta densities smoothed by inverse powers of quadratic kernels. For ordered shapes p≥q>0 and exponent ν>0, two peaks occur at some width precisely when p<min(1,ν+½). Symmetric peaks meet at a quartic maximum. With unequal shapes the weaker peak ends at a unique fold. We locate the critical crossover, derive a convergent endpoint expansion with running powers and enclose 277 folds by transporting three moments in the squared width.

## From transit time to resolution

Fix a speed floor and move the barriers of a rotor symmetrically. At which setting does the rotor spend the longest time in transit? The change of variable X=sin²x gives the arcsine law for X under uniform angle. It turns the travel-time integral into a response averaged over a beta density. Moving the control parameter b samples this response across its support. The mechanical optimum is therefore a mode, and two competing optima correspond to two modes.

The first part solves the rotor problem in the variables b,d on [0,1]. The second separates the two shape parameters from the smoothing exponent and uses w=2b−1, D=4d on [−1,1]. Throughout the latter part D denotes a **squared** width. The last part resolves two scales that are difficult to distinguish by a direct sweep. The central transition near uniform density has an exponentially small width. At a fixed asymmetric endpoint the escaping peak instead follows powers whose exponents vary with the distance to the boundary.

## Starting point. A rotor at fixed minimum speed

A rotor with two adjustable barriers takes longest to turn at a symmetric setting when it runs fast. At low speed the longest delay occurs at either of two asymmetric settings. **The switch is exact and the settings have a closed formula** involving one universal number. The same number gives a sharp upper bound on delay.

## Model and result

Let angular speed be Ω√(d+(sin²x−b)²), Ω>0 in radians per second, d>0, 0≤b≤1. This is conservative rotation with inertia J, potential −JΩ²(sin²x−b)²/2 and energy JΩ²d/2. Adjust b while keeping Ω and the minimum speed Ω√d fixed. The observable is the duration of a full turn, T=4I/Ω seconds, where I integrates the reciprocal dimensionless speed from 0 to π/2.

Write U=0.860436686125678269583292322410… and d⋆=((√(1+U²)−U)/2)²=0.052621391474496774434119259905… . Then

* d≥d⋆ gives a unique maximum at b=1/2.
* d<d⋆ gives exactly two maxima b=1/2 ± √(1/4−d−U√d).
* In all cases I ≤ G(U)d^(−1/4), G(U)=2.020808761430784554387598782485… . Equality holds precisely at the maximizing settings for d≤d⋆.

For example d=1/100 gives b(1−b)=0.01+U/10 at either optimum. The two choices exchange the roles of the two endpoints under a quarter turn. This predicts timing for the specified ideal speed law.

## Reduction and uniqueness

Put e=d+b², a=−2b, f=e+1+a, h=e+a/2. The tangent substitution gives I=∫₀^∞ dt/√(e+2ht²+ft⁴). Rescale t=(e/f)^(1/4)y, then y=tan θ. The residual denominator becomes √(1−m sin²(2θ)), m=(1−h/√(ef))/2. Thus I=(ef)^(−1/4)K(m), with K the complete first elliptic integral in **parameter** convention. Since ef=h²+d, set

    u=(b(1−b)−d)/√d, z=1+u², m=(1+u/√z)/2,
    I=d^(−1/4)G(u), G=z^(−1/4)K(m).

Expanding the integrand and integrating even sine powers gives 2K/π=Σ c_j m^j, c₀=1, c_j/c_{j−1}=((2j−1)/(2j))². Matching coefficients yields (m(1−m)K')'=K/4. Substituting m'=1/(2z^(3/2)) and m(1−m)=1/(4z) gives

    (z G')' = −G/4.

Positivity makes zG' strictly decreasing. The sign bracket below therefore locates the only critical point U and proves global maximality. Accessible u ranges from −√d to (1/4−d)/√d. Inverting this interval proves all three statements. At the switch the peak is quartically flat since u−U=−(b−1/2)²/√d⋆ and G''(U)=−G(U)/(4(1+U²)).

### A cancellation in the normalized period

Set a=ce and t=√e. Removing the leading e^(−1/4) divergence left slopes −0.42360654…, half that, zero and the opposite half for c=0,−1,−2,−3. At c=−2 the quadratic coefficient was 0.4635186693… even at t=10^−100. Indeed h=0 identically, leaving K(1/2)(1−t²)^(−1/4) after normalization. This cancellation suggested tracking h relative to √d and varying the shape at fixed minimum speed.

### Enclosing the optimizer

K uses the arithmetic-geometric mean bracket after 16 iterations with an enclosure of π ([DLMF §19.8](https://dlmf.nist.gov/19.8), modulus √m).

An independent check uses the series above. The sign of G' equals that of K'−u√z K. Truncate at j=1100. For m<9/10 both omitted normalized sums are bounded by 10(N+10)m^N from the differentiated geometric tail since c_j≤1. The upper endpoint 4/3 and the bound m<9/10 enclose the sign change. After 110 bisections both rational endpoints are rechecked for strict opposite signs. The three constants printed above are enclosed between the displayed truncation and that value plus 10^−30. 

## Independent angular integration

At 210 trits the angular integral gives the following bounds. For d=0.01 the predicted smaller b lies in [0.107627305502240417,0.107627305502240418]. Direct integration gives I=6.390358401745102061… there, versus 6.387304144654328826… and 6.387740908957864620… at b shifted by −0.01 and +0.01. For d=0.1 the central setting gives 3.544536957400900867… versus 3.544447753735722453… at both shifts. Each displayed value has error below 10^−18 and all six enclosures overlap the separate elliptic evaluations.

To bound discretization, write I as π/2 times the circular average of [d+((1−cos θ)/2−b)²]^(−1/2). In the annulus 1/ρ≤|exp(iθ)|≤ρ with ρ=1+√d, the change in (1−cos θ)/2 from the corresponding unit-circle point is at most (ρ−1)/2 by the Laurent formula. Each linear factor with imaginary shift ±i√d therefore has modulus ≥√d/2 and stays in one half-plane. Their inverse square roots give an analytic branch bounded in product by 2/√d. Cauchy bounds the Fourier coefficients by (2/√d)ρ^(−|j|). Only nonzero multiples of N alias into the mean, so add ±4/[√d(ρ^N−1)] before multiplying by π/2. The two tests use N=1024 and 256 respectively.

## Beyond the rotor. A monotone phase diagram for smoothed beta laws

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

**Numerical recipe.** Substitute y=tanh(v/2) in A, then integrate even powers, or use H=2√z cosh²(v/2)(1−m sech²(v/2)). Up to a positive α-dependent constant A=z^(−α/2)Σ c_j m^j where c₀=1 and c_{j+1}/c_j=(j+α)²/[(j+1)(j+α+1/2)] by beta integration. For 0<α<1 coefficients decrease, so both value and derivative tails through degree N are bounded by m^N[(N+1)/(1−m)+m/(1−m)²]. Test the derivative of the series minus 2αu√z times its value. The calculation uses 240 trits, N=1024, 54 bisections, strict endpoint checks. The resulting brackets are

| α | Uα | critical d |
|---|---|---|
| 1/4 | [0.38321450309365, 0.38321450309366] | [0.118232097250, 0.118232097251] |
| 1/2 | [0.86043668612567, 0.86043668612568] | [0.052621391474, 0.052621391475] |
| 3/4 | [1.85313261730232, 1.85313261730233] | [0.015951409350, 0.015951409351] |

## Unequal beta shapes. Exact disappearance of a weaker peak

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

**Worked threshold.** For p=3/8, q=1/8 solve D=0 by c²=2λr³/δ−1−r²+2δr, then bracket Q=0. In the earlier series the numerator (j+α)² becomes (j+α)²−δ² by integrating exp(δv) sech^(2j+2α)(v/2) using the beta integral. For sum F, P=−αu+F'/(2√z F). The previous tail majorant applies. The calculation uses 220 trits, initial scan N=400, N=900 for 50 bisections and endpoint signs. The merger occurs at

    0.00341869237580 < d_f < 0.00341869237581,
    0.10959012836842 < b_f < 0.10959012836843.

The scalar bracket along D=0 suffices because only the unique merger can have Q=D=0.
## Independent kernel exponent. Full symmetric phase diagram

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

## General result. Unequal shapes and independent exponent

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

## Which changes preserve two peaks?

At fixed p>q with both modes possible, D_f decreases strictly as p grows at fixed q, and increases strictly as q grows at fixed p (while unequal). Indeed in reflected coordinates the source is multiplied by (1−t)^Δp or (1+t)^Δq. At a derivative zero the integral has sign factor t−w, so a strictly decreasing multiplier gives a strictly negative value and an increasing multiplier a positive one. Thus if the more adverse source is at its merger, the favorable source has a positive weak-side derivative somewhere and must still be split. This also shows the merger moves strictly earlier with increasing skew at fixed average shape.

A stronger comparison for exponent is

    D_f(ν₂)/(1+ν₂) > D_f(ν₁)/(1+ν₁),    ν₂>ν₁,

provided the smaller exponent admits a split. The same holds with D₀ for equal shapes. To compare, keep L=D/(1+ν) fixed. At a weak fold, l>0 in reflected coordinates, so the paired sign is positive out to distance 1−w_f and negative thereafter. The ratio of derivative weights

    (1+s²/[(1+ν₂)L])^(−1−ν₂) / (1+s²/[(1+ν₁)L])^(−1−ν₁)

strictly decreases with s>0 by logarithmic differentiation. At the old fold the new derivative is positive. For the symmetric case take w tending to zero along the critical graph of the old exponent. Strictness survives because the excess obtained by subtracting the weight ratio at 1−w is positive of order at least w on any fixed interior distance interval. The paired difference divided by w converges there to 2f'(s)>0 and the ratio difference stays positive. Dividing by w and passing to the limit gives strictly positive new central curvature at the old normalized scale.

The normalized thresholds remain bounded (K=0 implies L≤8 since |s|≤2) and tend to the critical value for Gaussian broadening with variance L/2. In fact for fixed L the derivative weights above converge uniformly on bounded distances to exp(−s²/L). At any L below the limiting threshold, a finite exponent is still split, hence replacement by the Gaussian ratio gives a positive weak-side derivative somewhere by the same strict comparison. Above the limit none can be positive by convergence, including at equality by continuity in L. These statements use as Gaussian splitting indicator the existence of a positive derivative on the reflected weak half. There cannot be additional strict peaks there or on the dominant side because any finite pattern of strict alternating derivative signs would transfer back to a large finite exponent. Analyticity excludes a flat interval. Thus the limiting threshold counts modes as well.

## Application. Resolving a weak spectral peak under Lorentzian broadening

Suppose resonance frequencies scaled to [−1,1] have beta shapes p=3/4, q=1/4 and every line has the same Lorentzian half-width h in these units. Add intensities incoherently. The observed spectrum is hR/π for the normalized source at ν=1, D=h². In physical frequency units multiply h by half the support width. Two local peaks become one at

    0.104941125878810227794024469040 < h_f < 0.104941125878810227794024469041.

This is a statement about the number of peaks of the continuous profile. Experimental sampling and noise are separate. The normalized position w_f is in [−0.730805658448120624811750525943,−0.730805658448120624811750525942].

### First calculation

For p+q=1 the normalized Stieltjes transform is

    G(z)=E[1/(z−t)]=(z+1)^(−q)(z−1)^(−p),
    −G'(z)=(z+p−q)/[(z+1)^(1+q)(z−1)^(1+p)].

Indeed expand about z+1 using E[((t+1)/2)^j]=(p)_j/j!, sum the binomial series and continue into the upper half-plane. Use principal powers there. At z=w+ih the intensity is −Im G/π. At the fold −G' is real and nonzero, and its logarithmic derivative is real, hence

    1/[(w+p−q)²+D]=(1+q)/[(w+1)²+D]+(1+p)/[(w−1)²+D].

Solving this quadratic for D on the positive branch and then zeroing Im(−G') suffices by the unique-fold proof. The coarse 0.02 grid failed to bracket the sign near the edge of the quadratic chart. A finer search gave [−0.731,−0.730]. The calculation verifies D>0 across this bracket, bisects 128 times and checks opposite signs. Two successive principal square roots give fourth roots. Computing both components independently as √((|z|±Re z)/2) initially gave a negative lower bound inside a square root on the whole bracket. Computing the larger component directly and recovering the smaller from twice their product equal to Im z fixed it. The resulting D_f lies in [0.011012639900712293704729808592,0.011012639900712293704729808593].

### Second calculation, directly from the beta moments

This check works for arbitrary shapes and 0<ν≤1. In reflected coordinates w≥0 put H=1+w, S=(t−w)/H, Y=1−S², r=H²/(D+H²), g=(η−aw)/H and c=2w/H. Use normalized beta expectations A_j=E[Y^j], C_j=E[S Y^j]. Then the sign of R_w is the sign of

    Σ_{j≥0} (ν+1)_j r^j C_j/j!.

All terms after j=N−1 together have absolute value at most (N+1)r^N/[1−r(ν+N+1)/(N+1)] when that denominator is positive, by |C_j|≤1 and the decreasing ratio of the majorant coefficients. Initialize A₀=1 and A_{−1}+C_{−1}=0 as an unused placeholder. Exact updates are

    (a+j) C_j=(g−jc)A_j+jc(A_{j−1}+C_{j−1}),
    (2a+1+2j)(A_j−A_{j+1})=(1−c−2g) A_j+(2g−c+2a+2j−2jc) C_j.

These follow by integrating the derivatives of (1−t²)f times Y^j and S Y^j respectively, using (1−t²)/H²=Y−c(1+S) and eliminating the preceding sum by the first relation. No evaluation of a beta function is needed.

A triangular product checks the serial integer recurrence. It carries the coefficient-weighted A_j and A_{j−1}+C_{j−1} together with the partial sum. Each 64-step block is multiplied in exact integers with a common denominator. Divide once per block, then use balanced multiplication on the resulting ball matrices. The two methods gave identical displayed enclosures at five positions for D=0.011, N=8000, 120 trits. In particular the reflected signs at 0.700, 0.731 and 0.760 were −,+,−, resolving both weak-side turning points.

At reflected w=0.7308056584481206248117505259425 and D=0.0110126399007122937047298085925 ± 10^−30, 27,000 terms at 240 trits gave the signed series multiplied by 10^30 in [393.3273303703,393.3273317685] for the smaller D and [−323.1612372738,−323.1612358756] for the larger. This tests the transform prediction without reusing its algebra.

A separate change-of-exponent test (90,000 terms, 240 trits) held D=0.001 and the same source fixed. At reflected position 0.9 the signed series was in [−2.199663,−2.189856] for ν=1/4, [−2.275433,−2.265526] for ν=1/2, and [81.945215,81.955329] for ν=1. The first exponent is exactly at the analytic exclusion boundary p=ν+1/2. The middle sign alone does not count all modes.

## Going below the arithmetic grid. A three-moment evolution

The direct series can require many terms for narrow lines. The following evolution takes logarithmically many scale steps with a separately bounded remainder on each one. Use unnormalized moments N, J=NX, T=NM as in the independent-exponent proof. A constant common multiplier is harmless. Write U=(ν+1)NC and P=NK. Keeping the J terms in the two integrations gives

    A U−wP=lN+(ν+1−a)J,
    A P+4wD U=βT−DN+2[η+(2ν+1−a)w]J.

The determinant A²+4w²D=[D+(1+w)²][D+(1−w)²] is positive. Differentiating the weights with respect to D gives a closed system

    2D N_D=P−(2ν+1)N,    J_D=−U,    2T_D=−P−N.

For example in the matched case ν=a, integrating the derivative of (1−t²)f(t)[D+(t−w)²]^(−a) also gives

    a A X=(η−aw)D+(η+aw)M.

Thus at w=−η/a, X=−2wD/A is rational for rational w,D regardless of the response value.

**Reproducible step rule.** For 0<ν≤1 start at D=16 with common factor 16^(ν+1) and normalized density. Expand (1+s²/16)^(−ν−1) in raw moments of s=t−w. The beta derivative identity gives

    (2a+i) E s^(i+1)=i(1−w²) E s^(i−1)+2[η−(a+i)w] E s^i

under the original normalized density. Since |s|≤2, the tail from j=n for any of the three initial components is at most 8(n+2)4^(−n). At current D=d, Taylor expand at x=0 with D=d(1−x), taking 0≤x≤1/2. Solve the algebraic pair coefficient by coefficient, then

    2(j+1)N_{j+1}=(2ν+1+2j)N_j−P_j,
    (j+1)J_{j+1}=d U_j,     2(j+1)T_{j+1}=d(P_j+N_j).

Every coefficient has the original integral form times (ν+1)_j/j! [d/(d+s²)]^j, bounded in absolute value by 4(j+1)N₀. Thus add ±8(n+2)2^(−n)N₀ to each result. At reflected shapes 1/4,3/4 and ν=1/2, w=0.9, the sign switches from negative at D=0.001 to positive at 0.0001 (n=144, 180 trits). The latter certifies a second peak by the endpoint signs.

**Center optimization.** At w=η=0, J=U=0. Carry Z=DN in place of N, so P=(βT−Z)/(1+D). During a Taylor step use dN_j, recovering Z at its end by multiplying by 1−x. Both dN and T have nonnegative coefficients, so their respective one-sided tail budgets are 2(n+2)2^(−n) times their own initial value. The starting expansion uses |s|≤1, hence a symmetric 2(n+2)16^(−n) budget. Use 240 trits with n=146. After 1448 steps per endpoint, the calculation checks opposite strict signs of βT−Z at (0.275235236294837255911048 ± 10^−22) times 10^−434 for a=999/1000, ν=1/2. The rounded display reaches zero on one side of each interval. The assertions use the unrounded integer endpoints. This independently checks the exponential expansion using rational scale inputs far smaller than one grid unit.

## A certified fold finder and 271-point test

The following makes the general result usable without matching, explicit transforms or quadrature rules. It encloses the reflected fold coordinates for p>q, p<min(1,ν+1/2), 0<ν≤1.

**Certificate.** At a candidate center evaluate (X,M) by the three-moment evolution. For every point in the square of radius r in both w and D, B=D+(t−w)² changes by relative amount at most e=6r/D_center provided r<1 and positions stay in [0,1]. Require e<1/4. Since the power is at most two, the normalized density ratio differs from one by at most [(1+e)/(1−e)]²−1≤16e. Thus X varies by at most r+16e√M by Cauchy–Schwarz and M by at most 5r+16eM, using the center M. Coarser bounds replace √M and M by 2 and 4. Substitute these boxes into the moment identities to enclose the Jacobian of F=(X,K). In particular with U and P normalized by N in this paragraph, K=P, and T=[K−(2ν+1)]/(2D),

    X_w=K−2UX,   X_D=−U−TX,    M_w=2νX−2U(M+D),    M_D=−(K+1)/2−TM.

The other row differentiates K=(A W−4wD V)/(A²+4w²D), V=l+(ν+1−a)X, W=βM−D+2[η+(2ν+1−a)w]X. Use inverse center Jacobian H. Verify sup norm |H F(center)|<r/2 and maximum absolute row sum of I−H F' below 1/2 throughout. Thus x↦x−HF(x) maps the closed square strictly inside itself and contracts. No accuracy assumption on the preliminary Newton steps enters the conclusion.

The Lorentzian calculation at 240 trits gives a certificate of radius 10^−21 consistent with the fourth-root result. The three grids use the following starting data.

    1/2 1/4 1/2 1/10 1
    5/8 1/2 2/5 1/8 13
    3/4 1/4 73/100 11/1000 26

Each descends in steps of 0.01 from ν=1 and preserves the first inconclusive certificate (ν=0.01, 0.13, 0.28 respectively) after 99, 87 and 72 successes. These initial solves use radius 10^−24 and the coarse derivative bounds. A tighter calculation uses the actual second moment bounds above, 400 trits, radius 10^−40 and stores the initial recurrence as E[(s/4)^j] to bound intermediate growth. Take the last successful w,D as W,D. Refine the grids with the following parameters

    1/2 1/4 W D 2/100 .02 .015 .01 .007 .005 .0035 .0025
    5/8 1/2 W D 14/100 .135 .132 .13
    3/4 1/4 W D 29/100 .28 .27 .265 .26

This resolves all three stalled positions. The first refined point for shapes 1/2,1/4 overlaps the coarse grid. Across 105, 90 and 76 distinct points, D_f and D_f/(ν+1) increased strictly with ν as predicted. In all three grids w_f decreased strictly with ν. The general monotonicity of this position is an open question. At ν=0.5 the three squared critical scales are 0.031905179710701685350…, 0.020456970310388619151…, and 0.000306484706609244332… respectively. Thus the negative signed samples for the third source at D=0.001 indeed lie above its fold.

## Locating the critical floor. Exact polynomial thresholds and an exponentially small splitting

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

### A cancellation spanning over 1,300 decimal places

For a=999/1000 the critical D₀ lies strictly between 0.275235236294837255911048621011 and 0.275235236294837255911048621012 times 10^−434. The normalized remainder (D₀/E−1+0.502E)/E² lies in [0.44031731249999999999,0.44031731250000000001]. Thus the cubic term in D₀, of order 10^−1304, is resolved in a threshold near 10^−435. Separate ε=1/20 and 1/100 checks also enclose the predicted corrections within the logged intervals.

For each input, bracket y/E by A+E(B±100E) and test both signs of S/E including the 40x² bound after division, since x/E≤1. The calculation uses exact Bernoulli numbers, shifts ψ arguments by N, uses interval logarithms with the asymptotic terms through index m−1 and widens each by the first omitted magnitude on the positive axis ([DLMF §5.11(ii)](https://dlmf.nist.gov/5.11.ii)). The tuples (1/ε, trits, m, N) are (20,260,24,48), (100,500,60,120), (1000,3200,260,700). All operations are integer, rational or interval operations.

The first expansion enclosed the first correction but lost the next through independent occurrences of E in D/E. The unnormalized cubic sign check still failed at 3200 trits for ε=1/1000. Keeping t=y/E as the independent variable, canceling E symbolically before sign testing, and evaluating (D/E−1)/E as [exp(−y)−1+x]/[E(1−x)] resolved the third term at the same scale. This separates arithmetic dependency from a missing analytic remainder bound.

## A universal crossover law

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

**Finite tests.** The calculation uses 320 trits, 182 coefficients, d=2^−120. At ε=10^−50 and δ/ε=−1/2,0,1,9 the common offset log D₀+Φ(1/β) lies in [−0.6137056388801093811655357570837,−0.6137056388801093811655357570836] in all four tests. The log records separate 24-place mantissa enclosures and exact integer decimal exponents. For example the first two exponents are −60205999132796239042747778944898605353637976292422 and −43429448190325182765112891891660508229439700580367. Only 124 halvings precede the bounded phase step. A fifth case, ε=1/1000, δ=0, independently returns mantissa [2.752352362948372559110486,2.752352362948372559110487] at exponent −435.

### Independent logarithmic calculation

For ε=10^−50, δ/ε=−1/2, write n=60205999132796239042747778944898605353637976292422. The leading log mantissa is log 4−2−2·10^50 log 2+n log 10. Independent 512-bit and 420-trit enclosures agree to 90 outward decimal places. The phase bound controls the finite parameter error.

## How a tiny imbalance moves the merger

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

**Finite test.** The calculation uses 680 trits, 3700 series terms. The test first certifies symmetric U_a by strict signs around a numerical candidate. For a=1/2, δ=10^−120 the observed scaled fourth term lies in [2.017309878482224744,2.017309878482224745] to the printed resolution of the two bracketing evaluations. For a=1/4, δ=10^−60 it lies in [3.253790499291501410,3.253790499291501411]. The calculation evaluates Q on the exact contact curve with D within τ⁶ of each fourth-order prediction ±100τ⁶. The signs are opposite. Both points have r>0, D>0 and lie on the increasing part of that curve since 6λr²/δ−2r+2δ>0 there. This brackets D_f within 101τ⁶ of the predicted expansion. The initial computation of r³/δ lost the sign. Taking r/δ^(1/3) as the independent variable cured the cancellation at unchanged precision.

## The weak peak escapes to an endpoint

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

The constants were enclosed at 280 trits.

### Why the endpoint estimates converge slowly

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

Direct substitution requires the factor two inside the square defining k⋆ and the square on k⋆ in t⋆. Dropping either factor gives an incorrect limiting constant.

### Fresh endpoint predictions

Three additional cases use the tighter contraction method for p=1/2, q=1/4, ν=10^(−j) with radius 10^(−14j−14), starting from rounded leading-law estimates. Write n=14j+14. The precision is 8n+140 trits and the final series length is 5n+95. Including these radii, the estimates [log((1−w_f)/(k⋆ σ²))]/σ+4 log σ are −11.441573398958…, −11.435574644877…, −11.435441691545… to within 10^−12 of each printed value, approaching −11.435439604306… . The analogous estimates for c are −22.180445470702…, −22.165259288654…, −22.164943242379…, approaching −22.164938375369… . The numbers after subtracting b,c and dividing once more by σ suggest a further logarithmic term. These three folds are additional to the 271.

## All orders near the escaping peak

The higher residuals led to a simpler coordinate system. In the whole endpoint regime 1/2≤p<1, 0<q<p put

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

For G_C the calculation uses 200 forward differences in Euler's alternating sum with remainder ≤2^−200, since 1/(2j+1)² is the integral of x^(2j)(−log x) on [0,1] and each signed difference inserts a factor 1−x². At 280 trits the predicted constants are 37.458328923926969… and 75.745159777990384… . After removing the running powers and linear terms, the measured coefficients at σ=2·10^−8 are in [37.458328092137,37.458328092138] and [75.745161043653,75.745161043654]. This explains the previously observed drift. Expanding log H and log(H² Z) contributes 8σ² log σ and 18σ² log σ respectively.

## A fractional-power prediction away from p=1/2

For p=3/4, q=1/4, σ=2ν−1/2, the two endpoint powers are 4/3 and 20/3. The constants simplify via gamma reflection and the same complete elliptic integral K₀=K(1/2):

    I=π²/(√2 K₀),     B=8 K₀/(3·2^(3/4)),
    k⋆=[2I/(5B)]^(4/3),      t⋆=k⋆²(3π/5)^4.

The analytic coordinates predict a fractional correction between the first and second ordinary powers of σ. With H,Z as above and logs taken of the scaled observables,

    log[(1−w_f)/(H k⋆)] = bσ + (333/70) k⋆ H + o(H),
    log[D_f/(H² Z t⋆)]  = cσ + (72/7) k⋆ H + o(H),
    b = (4/3)[−2 + (π−log 2−2) − (π/2+2/3) − log k⋆],
    c = 2b + 4(4/3 + π−log 2−2−π/2) + 8 log(3π/5).

Indeed the three logarithmic derivatives of a₀,b₀,c₀ in the convergent expansion are π−log 2−2, π/2 and π/2+2/3 from the beta coefficients. The h derivatives divided by the origin values of A,B,G are 9/8, −9/8, 9/14 by the same ratios. Thus the coefficient of H in the normalized fold function F/I and its log k derivative are 54 k⋆/35 and 81 k⋆/80. The leading derivatives in log coordinates are F_t/I=−3/20, F_kk/I=−3/8 and F_kt/I=3/40. Solving gives the displayed coefficients since Z and σ² are o(H).

For j=3,6,9 take σ=10^(−j). Use the same contraction with n=15j+10 digits of box radius, 8n+140 trits and 5n+95 final Taylor terms. At σ=10^−9 the squared scale divided by σ^(20/3) lies in [2.119606654397884929,2.119606654397884930], approaching t⋆=2.11960685344780309119… . Subtract the linear log terms and divide by H. The first test at 10^−3 gave 1.947035… and 4.318292… . At 10^−9 the measured coefficients lie in [1.9492678358649,1.9492678358650] and [4.2146442628972,4.2146442628973], against predictions 1.949268231530737… and 4.214634014120513… . These three points bring the distinct contraction-certified total to 277.

## Scope, context and the next question

The strongest computational shortcut is to follow the moments as the squared width changes. Repeating angular quadrature at every trial scale has a cost that rises sharply for narrow kernels. The three-moment system takes one bounded Taylor step per halving. For the near-uniform symmetric family, the explicit phase remainder replaces the long final sequence of steps. This last shortcut requires the symmetry and center condition used in its derivation.

The field context matters. The [review of mean shift and scale space](https://faculty.ucmerced.edu/mcarreira-perpinan/papers/mean-shift-review.pdf#page=8) discusses the exceptional mode behavior of Gaussian smoothing for general one-dimensional data. Here the monotonicity for a broader class of kernels uses the beta source explicitly.

**Open question.** Does the weaker peak always disappear closer to the center when ν increases at fixed unequal shapes? The 271-point sweep gives strict ordering within each of three families. The proof that D_f/(1+ν) increases compares first derivatives at a fixed position. Ordering the merger positions also needs control of the change of curvature there. The moment equations and the fold Jacobian isolate that derivative for a next calculation.


---

# Which critical-width distributions are family-tree sizes?

Sean Brady  
26 December 2026

## Abstract

A threshold for the merger of two peaks defines a discrete law with infinite mean. Its inverse series gives a precise test for representation as the total progeny of a Galton–Watson process. At kernel exponent one half, the boundary is a zero of the fifth offspring coefficient. In the two-parameter family exactly two laws omit offspring counts four and five together. We determine local tail constants for total size and offspring and evaluate rare coefficients by integer polynomial products.

## Two probability questions

An inverse series with nonnegative coefficients becomes a probability generating function once it is normalized at a finite radius. A second question concerns its origin. If L is the total number of individuals descended from one ancestor, including that ancestor, then its generating function G must satisfy G(t)=t g(G(t)), where g generates the number of children of each individual. Conversely, the unique formal inverse fixes the only possible g. Even when every positive value of L occurs, this candidate can have negative coefficients.

We first establish normalization, then test the offspring coefficients. The one-parameter boundary is determined by the coefficient of degree five. The simultaneous disappearance of degrees four and five isolates two points in the full parameter domain. The last section translates the singularity of the inverse into separate asymptotic laws for family size and number of children.

## The width equation

Write F for the Gauss hypergeometric function. Smooth a symmetric beta law with shape a on [−1,1] by (D+s²)^−ν, D>0. Differentiating twice at the origin and integrating the resulting beta integral gives the curvature sign of −F(ν+1,a−1;a+½;1/(1+D)). With ε=1−a in (0,1), the series after its constant term has strictly negative coefficients. Its endpoint value is negative or diverges negatively in the range ν+½>a, by Gauss summation or the divergent series. Hence a unique positive D₀ gives zero curvature. We ask when its inverse expansion is a probability generating function and when that law can arise from branching.

In the arcsine example a=ν=½, the substitution t=2sin²x−1 makes D₀=4d⋆ for the rotor speed proportional to √(d+(sin²x−b)²). The independent angular bracket gives d⋆=0.05262139147449677443… .

## The correction coefficients form a probability law

The threshold expansion led to a discrete distribution. Its support is all positive integers, its mean is infinite and its parity bias encodes the original rotor. This also gives the exact convergence boundary of the expansion.

Take ε=1−a in (0,1), δ=ν−1/2 in (−1/2,1/2) and 0<ε+δ<1. Put κ=1/2+δ+ε and define

    U(s)=F(−1/2,−ε;1+δ;s),
    V(s)=F(−1/2−δ,−ε−δ;1−δ;s),
    W(s)=U(s)V(s)/(1−s)^κ.

All three have nonnegative coefficients and constant term one, with strictly positive coefficients in W. Define f(y)=y+Σ_{n≥2} c_n y^n by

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

**The rotor is exactly on this boundary.** At ε=1/2, δ=0, R=16 exp(−4) by Gauss summation and the log derivative. Since D₀=4d⋆,

    Pr(L odd)=1/2+2d⋆ ∈ [0.60524278294899354886,0.60524278294899354887].

The first coefficients before multiplying by R^n are 1, 3/2, 195/64, 1363/192. The mass above 48 is in [0.144794071728,0.144794071729]. The identity evaluates parity despite this long tail.

### The limiting law and its coefficients

At the corner ε=δ=0 the generating equation still makes sense, now W=(1−s)^(−1/2) and R=4 exp(−2). With t=2(1−√(1−s)), direct integration gives Y=t exp(−t)/(1−t/4) and s=t−t²/4. Hence

    c_n=[t^(n−1)] (1−t/2)(1−t/4)^n exp(nt) / n,

beginning 1, 1/2, 7/16, 23/48. This explains the first limiting correction coefficients obtained from the singular expansion. The corner law is defined by the limiting ODE, with no claim of a split at a=1.

One obtains 48 exact rational coefficients at four parameter pairs by series division of 1/W and Lagrange inversion

    c_n=[s^(n−1)] exp(−n Σ_{j≥1} [t^j](1/W(t)) s^j/j)/n.

The two explicit radii are evaluated at 480 trits. In particular the truncations include parity partial sums and omitted probability bounds. The full rotor parity uses the independent rotor bracket through the proved identity.

## Can the integer law be the size of a family tree?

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

The first sparse probe suggested a failure around the fourth coefficient. At ε=0.436 coefficient four is positive but five is already negative. The recurrence gives

    t₅=43/2560 + 43ε/6144 −1537ε²/12288 −107ε³/2048
                      +2041ε⁴/12288 +821ε⁵/15360.

Indeed all coefficients at index n have degree at most n by the recurrences. Exact interpolation and 128 rational bisections locate the threshold. This polynomial has two sign changes, is positive at zero, negative at one half and positive eventually. Thus only one root lies in (0,1/2), with t₅ negative strictly beyond that root up to and including one half. For ε>1/2, κ>1 gives Y'(1)=Y''(1)=0 by the differential equation, since U and its first derivative stay finite. Nonnegative offspring coefficients would force g''(1)=0 despite g(0)>0 and g'(1)=1, which is impossible.

### Why no later coefficient intervenes

The rest proves sufficiency including the root. Work on 0≤ε≤52/125=0.416 under the condition t₅≥0. Here d_n>0, Σd_n=1. A 100-trit interval recursion covers this closed interval by 63 subintervals. The only conditional clipping is at index five, replacing the endpoints there by their maxima with zero, which encloses every case satisfying the condition. Through index 256 the program certifies the following bounds.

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

## Exactly two laws exclude both four and five children

Allow both parameters of the correction distribution to vary. In the full parameter range of the probability-law theorem there are **exactly two** pairs for which L is the total size of an ordinary Galton–Watson tree whose offspring distribution gives zero mass to both 4 and 5. For each pair all other counts occur. Write r=ε+δ and κ=1/2+r.

| r | δ | ε |
|---|---|---|
| 0.42335257641017294151… | −0.16077870013399929981… | 0.58413127654417224133… |
| 0.43395275935793263799… | 0.19206951882427983988… | 0.24188324053365279810… |

Each row is certified to 28 decimal places. The missing fourth and fifth counts concern **offspring per individual**, while every positive total size has positive probability.

### Finding both pairs and excluding all others

Use the preceding recurrences for φ with U² replaced by UV. Since κ>1 is impossible by the second derivative argument, it suffices to check 0≤r≤1/2, −1/2<δ<1/2, δ<r. For j=4,5 clear the positive denominator

    Q_j=∏_{i=1}^j (i²−δ²)^floor(j/i).

Then Q_j t_j has degree at most j in r and at most deg Q_j in δ. Indeed U_n,V_n each have one factor from each corresponding denominator up to n, and are bounded at infinity as rational functions of δ for fixed r. In every product contributing to index j the indices sum to j. Thus no factor occurs more often than the stated integer bound. This also proves the degree bounds for interpolation.

* Exact rational seeds (0.42,−0.17) and (0.42,0.2) supply numerical Newton candidates. First derivatives are propagated together with the values by product and quotient rules in 220-trit balls. In each square of radius 10^−35, the maximum norm of the preconditioned center residual is below half the radius and the row norm of I−H J below 1/2, with H the inverse center Jacobian and J the interval Jacobian of (t₄,t₅). Thus both zeros exist.
* The calculation interpolates the two numerator polynomials at equally spaced rational nodes through the full degrees in both variables. It converts power coefficients a_i to Bernstein coefficients Σ_{i≤k} a_i binom(k,i)/binom(n,i) on the rescaled unit interval. Exact midpoint subdivision alternates axes. Bernstein coefficients of one strict sign exclude a zero by convexity. At the excluded edges δ=±1/2 the boundary coefficients alone may vanish, since all interior basis weights are positive in the δ coordinate. The first strict-only attempt reached a depth guard at the excluded corner (1/2,−1/2). Treating that edge explicitly resolves it.
* The 292 leaves split into 180 excluded by coefficient four, 108 by coefficient five, and two in each of the candidate neighborhoods. Each surviving rectangle lies within 10^−6 per coordinate of an interval upper endpoint of the corresponding narrow root enclosure. On larger squares of radius 10^−5 about those enclosures the Jacobian contraction bounds are below 0.096, so two zeros in any such square are impossible. This is a complete cover and includes internal subdivision boundaries.

### Positive probability for all remaining counts

The same induction as for a single exponent works with adjusted constants. Here are the details needed to reproduce the certificate. Use v_n=[s^n](UV−1), and let u_n denote the coefficients of either U or V. The checks include both root boxes. Through index 512 they certify t_n>0 outside 4 and 5, b_n>0 for n>8, total negative part of b through 512 below 0.65, b₁<1.5, and for 32≤n≤512 the bounds b_n≤1.1d_n and n t_n≤40d_n. For 128≤n≤512 they give n u_n/d_n<1.2.

For either hypergeometric sequence write its parameters as −a,−b,c with a,b in (0,1), c+a+b=1+κ. The consecutive ratio of n u_n/d_n is

    (n+1)(n−a)(n−b)/[n(n+c)(n−κ)] ≤ 1+5/n²  for n≥512.

The quadratic terms cancel on subtraction, and c<1.5, κ<1 bound the remaining linear and constant terms. Thus n u_n/d_n≤1.2 exp(5/511)<1.25 beyond the seed. Adding 1.25/513 for each remaining coefficient sum proves (U(1)−1)+(V(1)−1)<0.53 and Σ v_j<0.58. Gauss summation gives Σ j v_j=U(1)V(1)[ε/2+(1/2+δ)r]/κ<2. Hence v_m≤5d_m/m for m≥256 by the same split at m/8 and m/2. The total multiplier is bounded by 2.5+1.25(1.52·0.53+8.2·2/32)<5, using the first moment for the part beyond m/8.

Now Σ|b_j|≤1.58/0.42<3.77. In the b recurrence at n≥513 the part with j≤n/2 costs at most 1.1(0.58+14/n)d_n. The rest costs at most (12·3.77+41·1.1)d_n/n by splitting n−j at n/4 as before. This leaves b_n>d_n/8. For the upper bound only n−j≤8 can cause an increase, giving b_n≤[1+(5+12·0.65)/n]d_n<1.1d_n. Thus Σ|b_j|≤2.3 and Σ|t_n|≤exp((2.3+1.5)/2)<7. The offspring recurrence for n≥513 gives

    1/8−0.65·40·1.04/(n−8) ≤ n t_n/d_n ≤ 2.3·8.2·40/n+1.1·4.1·7.

The left side is positive and the right below 40. This proves the two asserted distributions and completes the exclusion.

## Local tail constants and computing rare sizes

Set a=1+κ and M=a U(1)V(1). For the total-size law, including the limiting corner,

    Pr(L=n) ~ M^(1/a) n^(−1−1/a) / [−Γ(−1/a)].

For the branching cases certified above with offspring count B,

    Pr(B=n) ~ n^(−1−a) / [M Γ(−a)].

Thus B has finite mean one but infinite variance. The amplitudes obey a source-independent product law. The total-size amplitude times the offspring amplitude to power 1/a is 1/[−Γ(−1/a) Γ(−a)^(1/a)].

**Proof.** In a complex sector about s=1 avoiding the cut [1,∞), Gauss continuation gives U(s)=U(1)+O(1−s) and likewise V (the excess is a>1, with a possible logarithm at integer excess only in higher order). Integrating Y'/Y yields

    Y(s)/R = 1−(1−s)^a/M + O(|1−s|^(a+1)).

The local inverse therefore equals 1−M^(1/a)(1−z)^(1/a)+O(|1−z|^(2/a)) for the normalized argument z. For instance take the a-th root of 1−Y/R, obtaining a nonzero linear part and quadratic remainder on a sector. For each small target therein a circle of radius a large constant times the squared distance from the origin around the linear inverse gives uniqueness by Rouché. This covers a slit sector of opening greater than π in z. Elsewhere on the unit circle |f(Rz)|<1 by strict positivity of the distribution on all integers n≥1. The ODE continues the inverse analytically there because its right side is analytic in the value and z≠0. For the listed tree cases U,V have no zeros on the closed disk by the bounds on their positive-index sums. Thus g=Rs/Y is also analytic across the unit circle except at one, where its first nonanalytic term is (1−s)^a/M, with 1<a<2. The coefficient asymptotics follow by the binomial formula and [singularity transfer, Theorem VI.3](https://algo.inria.fr/flajolet/Teach/fascII.pdf#page=138). In the arcsine case U(1)=4/π, so the total-size amplitude is 2√2/π^(3/2). At the limiting corner the offspring amplitude is 1/(2√π).

**Computing rare coefficients.** For ε=0 and ε=½ at δ=0 use the coefficient identity Pr(L=n)=[s^(n−1)](Rφ(s))^n/n. At the corner, exponentiation by the logarithmic coefficient recurrence works. At ε=1/2 direct logarithmic recursion lost strict positivity at n=2048. The signed recurrence pays for cancellations repeatedly. Forming Rφ first and squaring truncated polynomials instead preserves the result through n=4096 at the same 320 trits.

For a length-n interval vector let m be its lower integer endpoints, L their absolute sum, w the largest interval width in grid units. Replace convolution of m with itself by three nonnegative squares via 2(m₊²+m₋²)−|m|², with squares here meaning polynomial squares. Pack each into a single integer with radix the first byte power selected by the bit length of L². Every coefficient is ≤L² so no cross-slot carry occurs. Widen the resulting integer coefficients by 2wL+nw² to cover both cross terms and the error square, then divide outward by 3^k. This is an integer implementation of interval coefficient multiplication with a single rounding per output. Truncating at degree n−1 cannot affect the requested coefficient.

At n=4096 the arcsine n^(3/2) Pr(L=n) is in [0.5077920209920524,0.5077920209920525] against the limiting 0.5079490874739277… . At the corner n^(5/2) Pr(B=n) is in [0.2822928942660119,0.2822928942660120] against 0.2820947917738781… . The additional cubed total-size readout n^5 Pr(L=n)^3 is [0.0349569926411591,0.0349569926411592].

## Context

The [standard generating-function equation for total progeny](https://www.vmsta.org/journal/VMSTA/article/80/read) explains why the inverse series is the candidate for an offspring distribution. The interval and tail arguments decide its nonnegativity in the cases stated here.


---

# What can a stopped path reveal about a trapping clock?

Sean Brady  
26 December 2026

## Abstract

A single imperfect trap gives three distinct scales of observation. The rescaled decay rates of different rings reverse order at a sequence of strictly ordered strengths. In a lazy discrete walk, integer path counts distinguish three divisibility schedules at a common leading decay scale. For these schedules we reduce full path observation to a geometric visit count and locate the discrimination scale at order N² independent paths. Random censoring changes the path count while preserving the order of total observed visits.

## Three observations of the same trap

A trap can be studied through a decay rate, an exact count of surviving histories or a sample of the trajectories themselves. The decay rate measures how the surviving population falls at late times. The count retains the multiplicity of labels that lead to each site. The trajectory observation records visited sites but hides those labels. Even at one fixed ring size, the information available in these observations differs.

We first compare continuous-time decay across sizes using a common diffusive scaling. We then derive a discrete arrival model in which the label count and the decay rate are both explicit. Finally we compare whole stopped trajectories and determine how the sample size must grow to distinguish three choices of the trap. In the continuous model r denotes a jump rate. The count calculation uses its own local notation r=(m−1)/2 for a number of ticks.

## §1. A change of order

Take N≥3 sites, a continuous time walk with jump rate r per neighbor and removal rate rg/N at site zero, g>0. Time has units of seconds if r is in inverse seconds. Measure the late negative log slope of the surviving fraction, divided by r/N². Denote this dimensionless rate by L_N. Use any nonzero nonnegative initial population and a time independent trap. For g=5 the scaled discrepancy N²(L_N−L_∞) fell from 0.36912431 to 0.35951760 over N=4 to 32. At 10 it rose from −0.02963369 to −0.01259491. We determine the number and order of these reversals.

## §2. Exact dispersion

In units of r the positive loss operator is the cycle Laplacian plus (g/N)e₀e₀ᵀ. The vector cos((j−N/2)x/N) for j=0,…,N has matching endpoints. The free recurrence gives eigenvalue 2−2cos(x/N), and the trap row gives

    g = 2N sin(x/N) tan(x/2),    0<x<π.

Both factors increase, covering all positive g. The vector is strictly positive, so irreducibility and symmetry give a simple lowest mode with nonzero weight in survival. This justifies the observable. The continuum on the unit circle has generator away from zero d²/dz² and derivative jump f'(0+)−f'(1−)=g f(0). The same centered cosine gives g=2x tan(x/2), L_∞=x², also obtained by the N→∞ limit.

## §3. Single crossing theorem

Invert the measurement. Put y=√L_N, u=asin(y/(2N)), x=2Nu. Then

    G_N(y)=2y cos(u) tan(Nu),    0<y<Y_N=2N sin(π/(2N)).

At infinity use G_∞=2y tan(y/2), Y_∞=π. Differentiating and eliminating tan(Nu) gives the identity

    y G'_N/G_N = 2 + y²/G_N + (G_N/4−1) sec²u.

For N<M≤∞, G_N−G_M starts negative since G_N=y²+(1/12−1/(12N²))y⁴+O(y⁶). It ends positive since Y_N<Y_M by strict decrease of sinc on (0,π). At any zero of the difference its slope has the sign of g−4. To exclude a tangency at 4, subtract the two differential equations for G. With D=G_N−G_M,

    yD' = [2+((G_N+G_M)/4−1)sec²u_N] D
          + G_M(G_M/4−1)(sec²u_N−sec²u_M).

Starting at small positive y, the integrating factor is positive. The weighted difference strictly decreases until G_M=4 and strictly increases thereafter wherever both exist. Hence there is exactly one zero and it lies above strength 4. Inverting the increasing curves gives the stated ordering.

### Enclosures

Interval arithmetic brackets x using the continuous equation after multiplication by cos(x/2), with opposite signs at 0 and 22/7 and no other root there. It evaluates the rate with a cancellation-free cosine difference at 130 trits. The bracket target is 26 decimal places. Printed bounds include rounding and root uncertainty. The finite lattice is exact for this model.

## §4. A fourth-order trap setting

Return to the size reversal §3. For a unique fixed strength g>0 the scaled lattice rate approaches the continuum at fourth order in 1/N. Let y⋆ be the unique nonzero solution of y=3 sin y in (0,π), and set g⋆=2y⋆ tan(y⋆/2). Then

    L_N(g⋆)−L_∞(g⋆) = y⋆^6 (1+5 cos y⋆)/(1280 N⁴) + O(N^−6).

Indeed with h=N^−2 and y fixed, expanding x=2N asin(y/(2N)) gives x=y+y³h/24+3y⁵h²/640+O(h³). Since the log derivative of tan(x/2) is 1/sin x,

    log(G_N/G_∞) = a(y)h + b(y)h² + O(h³),
    a = y²(y/sin y−3)/24,
    b = −y⁴/64 + 3y⁵/(640 sin y) − y⁶ cos y/(1152 sin² y).

These analytic expansions are uniform on compact subintervals of (0,π). The zero of a is simple by strict decrease of sinc. At it b=−y⋆⁴(1+5 cos y⋆)/640>0 since y⋆>2π/3. Invert the expansion using (log G_∞)'=4/y⋆ at that point and square the resulting frequency. This gives the formula and shows that every other fixed positive strength has a nonzero second-order term. For two large sizes N<M≤∞ their equal-rate strength g_NM satisfies

    g_NM = g⋆ − G_∞'(y⋆) b(y⋆) (N^−2+M^−2)/a'(y⋆) + O(N^−4).

For this formula divide the analytic difference in h by N^−2−M^−2 before expanding. The divided difference extends across coincident mesh sizes so the remainder is uniform even for adjacent integers.

## §5. Every intermediate size has its own winning interval

For 3≤N<M<P≤∞ the crossings obey

    4 < g_NM < g_NP < g_MP < g⋆.

Thus the fastest scaled escape among all integer sizes and the continuum moves through the integers in order as strength rises, reaching the continuum at g⋆. In particular each finite size has a nonempty interval of strict optimality.

For a proof keep y fixed and vary N continuously over the common frequency domain x<π. Use u=asin(y/(2N)) and x=yu/sin u. Then the derivative of log G_N with respect to log u has sign

    B(u)−sinc x,     B(u)=(tan u/u−1)/tan²u.

This follows by differentiating log cos u+log tan(x/2). For 0<u≤π/6 put E=(1−u cot u)/u². The partial fractions of cotangent (or logarithmic differentiation of the sine product) give E=Σ_{j≥1}2/(π²j²−u²), increasing from 1/3 to at most (36/35)/3=12/35. Hence B=E(1−u²E) lies above 0.30. Also B≤1/3 since E−1/3≤u² E/π²≤u² E². Its logarithmic-variable derivative uB'≥−2u² E² follows by differentiation and 2u²E<1.

Whenever x≥2π/3 and sinc x≥0.30,

    u d(sinc x)/du = (cos x−sinc x)u²E ≤ −0.80 u²/3.

This is strictly below the lower bound for uB'. For smaller x the sign of B−sinc x is negative, and for sinc x<0.30 it is positive. Hence G_N(y) as u increases can only decrease then increase, with no flat interval. At y=y⋆ the difference begins at zero and is positive thereafter, so G_N(y⋆)>G_∞(y⋆) for every finite N. At the crossing of any two sizes, every third size strictly outside their interval has larger inverse strength at that frequency (or smaller frequency ceiling). Its actual rate there is smaller. Apply §3 first at the crossing of N,M and then at that of M,P to get the strict ordering. The upper bound follows by comparison to infinity. Convergence of the adjacent crossings to g⋆ follows from §4.

§6. The calculation brackets y⋆ and each finite frequency on [2,3] at 130 trits. It gives g⋆ in [9.902196805140468452,9.902196805140468453] and fourth-order coefficient in [−0.246396579643220171,−0.246396579643220170]. The scaled residual N⁴(L_N−L_∞) moves from [−0.2810319887,−0.2810319886] at 3 sites to [−0.2463968599,−0.2463968598] at 1000. Both limits were predicted before the finite sweep.

## Three clocks for one arrival filter

On m=3^a ≥9 cyclic sites start at zero. Take jumps −1,0,1 with d labelled copies each, 3∤d. On arrival at zero discard h of the d labels per jump (0≤h≤d). Let V(n) be the largest exponent of three dividing every surviving endpoint count, r=(m−1)/2, q=m/3. For n≥1 the answer is

* 3∤h gives V=0.
* 3∣h and 9∤h gives V=floor((n−1)/r).
* 9∣h gives V=max(0,ceil((n−r)/q)).

For example, on nine sites d=10 and h=1,3,0 give V(100)=0,24,32.

### The unrestricted clock

Set y=x−1 and work in the cyclic group algebra over the 3-adic integers. The free count vector corresponds to x^(−n)(y²+3x)^n. Reduction uses y^m=−∑_{j=1}^{m−1} binom(m,j)y^j. Assign a monomial 3^b y^i the weight 2qb+i. Since v₃(binom(m,j))=a−v₃(j) (the coefficients of (1+y)^(m−1) are units by reduction modulo three), every reduction preserves or increases weight. Equality occurs only at j=q. Each nonleading term of (y²+3x)^n has weight strictly greater than 2n. Multiplication by x^(−n) permutes the site counts and can be omitted when computing their common valuation. The y basis through degree m−1 is related to the ordinary basis by a unit triangular change.

If n>r+qk, the initial weight exceeds m−1+2qk, so every reduced coefficient is a multiple of 3^(k+1). At n=r+qk the leading monomial reduces through k successive equality choices to degree m−1 with valuation k. Every other term has higher weight. This establishes the exact last time with valuation ≤k. At k=0 the reduced vector is y^(m−1), all ones modulo three.

### Derivation

Divide out d per step in rationals with denominator prime to three. Write A for the free count matrix and g=h/d. Modulo three, A is multiplication by (x−1)^2/x in the cyclic polynomial ring with (x−1)^m=0. Thus A^r is all ones modulo three and later powers vanish there. For unit g, put F=Σ(A^n)₀₀ z^n modulo three, of degree r. The return series after escape is F/(1+g(F−1)) by expanding each arrival multiplier as 1−g and marking selected positive return times. For g=1 this simplifies to 1, so instead use the pre-filter series (F−1)/(1+g(F−1)) of positive returns before the last filter. This latter fraction for every unit g is reduced with nonconstant denominator. Eventual vanishing is impossible. A zero count vector modulo three at any step would force eventual vanishing.

For nonunit g expand the full endpoint vector with j marked arrivals. Each mark contributes −g and splits the history into free segments, the last possibly empty. A segment of valuation cost b (free vector common valuation) has length ≤r+qb by the unrestricted clock argument. Return entries have at least this valuation. With total cost ≤k, lengths therefore sum to at most (j+1)r+q(k−j v₃(g)). For valuation one the unique maximum is (k+1)r, attained by k marks and all segments of length r. After division by 3^k this term is a unit at each endpoint modulo three. For valuation ≥2 the unique maximum is r+qk since r<2q, attained without marks and sharp by the unrestricted clock argument. Zero escape is free. These last times of cost ≤k determine all steps since integer transitions preserve divisibility.

## §7. From a continuous clock to an arrival trap

Take N=3^a≥9, jumps −1,0,1 equiprobable and independent, retaining fraction 1−p on arrival at zero, p=h/d in (0,1), 3∤d. Put A=I+adjacency, E=e₀e₀ᵀ and D=I−pE. The observable is the limiting one-step survival ratio λ from zero, the Perron root of DA/3 by primitivity. Multiplying the eigen-equation by D⁻¹ gives exactly

    3N²(1−λ)=L_N(3Nλp/(1−p)).

For p~G/N with G>0, λ→1 by the bound L_N<π², and 3N²(1−λ)→L_∞(3G). In steps the e-folding time is asymptotic to 3N²/L_∞(3G). In particular p=h/(Nh+1) with h=1,3,9 gives identical leading physical clocks but all three distinct count schedules in the arrival-filter calculation. Even the finite-time survival probabilities can be brought arbitrarily close. Choose h in each of the three classes arbitrarily large and d=Nh+1. Couple the jumps and uniform retention draws. Up to step t the probability of differing decisions is at most t times the absolute difference of the two p values.

## §8. The intermediate counting clock is an algebraic degree

For the preceding walk, if 3 divides h exactly once, λ has degree **r=(N−1)/2 over the rationals**. This equals the step spacing of the intermediate count clock above. No smaller rational linear recurrence can generate even the scalar survival sequence. This degree result uses the same model and is independent of the counting argument.

Reflection fixes the trap. On even vectors indexed by distances 0,…,r the unfiltered matrix B has diagonal 1 except final 2, upper diagonal 1 except first 2, and lower diagonal 1. Filtering multiplies row zero by 1−p. Free eigenvalues are 1+2cos(2πj/N), j=0,…,r, exactly one zero. The filtered matrix still has a simple zero because it is similar to a symmetric matrix by positive diagonal scaling and has unchanged rank. Write H_p(z) for its monic characteristic polynomial divided by z. Positive Perron symmetry puts 3λ among these r roots.

Let F be the full free characteristic polynomial. In the full determinant, row linearity and equality of all principal cofactors by translation give

    F_p=(1−p)F+p z F'/N.

Indeed the cofactor sum is F', and suppressing arrivals at zero leaves only z in row zero. Odd vectors vanish at the trap and their block is unchanged. Since F has a double zero, division by the odd factor and z gives

    H_p(0)=H_0(0)(1−p+2p/N).

The absolute value of H_0(0) is N. To see this, F=2[T_N((z−1)/2)−1] by the cosine roots with multiplicities and monicity. At z=0 the phase arccos((z−1)/2) has derivative −1/√3, so the leading term is −N²z²/3. The nonzero even spectrum consists of the nonzero odd spectrum plus 3, giving |H_0(0)|²=N². Thus |d H_p(0)|=N(d−h)+2h has valuation exactly one when 3∥h.

Modulo 3, A is nilpotent since the cyclic shift S satisfies (S−I)^N=0 and A=S⁻¹(S−I)². Filtering by p divisible by 3 preserves this reduction. Therefore dH_p is an integer polynomial reducing to d z^r, with 9 not dividing its constant. Eisenstein gives irreducibility. A rational recurrence annihilating survival must vanish at λ by division by the leading exponential and passage to the limit. Conversely the even block after one step has dimension r on its image, giving an eventual recurrence of that order.

## §9. Worked example and independent determinant check

At N=9, p=3/28 the polynomial in z=3λ is

    28z⁴−165z³+243z²+78z−231.

The constant has exactly one factor of three. At p=9/82 the constant is −675 and has three factors of three, an extra cancellation when the two summands have equal valuation. The calculation uses integer convolution at scale zero and the tridiagonal leading minor recurrence independently of the cofactor formula. Columns give N,h,d,degree,constant,its valuation,valuation of the gcd below leading degree, and ascending coefficients for N=9. Cases N=9,27,81,243 each use h=1,3,9,27 and d=Nh+1. No rounding or sampling.

## §10. Hidden hierarchy inside one count schedule

Let b=v₃(h)≥1 under §7. Although all b≥2 share the unrestricted count schedule, their relaxation spectra distinguish levels all the way to a. Plot each nonzero coefficient of H_p at its degree and ternary valuation. The lower convex boundary has vertices

    (0,v₃(N(d−h)+2h)),  ((3^k−1)/2,a−k) for k=max(1,a−b+1),…,a.

For b<a the first height is b. Each edge falls one unit and its horizontal length gives the degree of a single irreducible factor over the 3-adic rationals. In particular **every** root, including the measured 3λ, has rational degree at least (3^(a−b+1)−1)/2. This also excludes rational λ throughout 1≤b<a. For b≥a the first length is one and the first drop can exceed one.

Here is a derivation. The free polynomial has factor z−3, followed by one monic factor for each order 3^k, k=2,…,a. For a primitive root w at that order, the values 1+w+w⁻¹ are paired under inversion, yielding 3^(k−1) distinct roots. Their product polynomial is integral by conjugacy and algebraic integrality. It reduces to a pure power of z by the free nilpotence argument. Its constant has absolute value 3 by the ratio of consecutive free constants in §8 (also valid at N=3). Thus each factor has one edge dropping one. The lower polygons of products concatenate in increasing slope order. Indeed for any weight t the smallest and largest minimizing degrees of v₃(c_j)+tj add in a product, as each extreme minimizing pair is unique and cannot cancel. This yields the stated free vertices beginning at (0,a).

Only one row changes, so H_p agrees coefficientwise with H_0 modulo 3^b over the local integers. All vertices below b remain fixed. For b<a, coefficients strictly before the first retained free vertex had height at least b by integrality and the free polygon. The new constant has height b, so the initial segment connects directly to that vertex. Subsequent slopes increase strictly. For b≥a only the constant vertex can move and it can only rise. This gives the full formula. By the Newton polygon theorem over the 3-adic field each edge groups the roots with valuation equal to its negative slope. Conjugates over this field have equal valuation. A factor with this single slope must have horizontal length divisible by its reduced denominator by integrality of the endpoint heights. Each edge here already has minimal length, including the possible steep unit edge.

§11. Before the new computation, the prediction for N=243,h=27 was lengths 13,27,81. The independent calculation gave (0,3),(13,2),(40,1),(121,0). It checked all 25 cases a=2,…,6, b=1,…,a+1, h=3^b, d=Nh+1 by constructing the independent continuant and taking the lower hull. For b=a the first height here was a+1.

### §12. Independent rationality check from the full determinant

For §7 and 1≤b<a, suppose z=3λ rational. It lies strictly between the largest two free eigenvalues by the strict rank-one secular equation (the free diagonal resolvent has positive spectral weights at both poles). More explicitly DA gives A v=z v+zp E v/(1−p). Between those poles the rank-one equation has a root by opposite divergent signs, and there is no positive root above 3. The upper free eigenvalue itself cannot persist, since at p>0 Perron monotonicity is strict. Hence F(z)≠0 and p=N/(N−zF'/F). The monic local polynomial and its nilpotent reduction force v₃(z)≥1. Besides the double zero and the eigenvalue 3, all free eigenvalues have valuation <1 by the free factors in §10. Thus zF'/F equals 2+z/(z−3) modulo terms of positive valuation. If v₃(z)>1 the first two terms together have valuation zero. If v₃(z)=1 write z=3w. For w≡−1 modulo three they sum to a unit and for w≡1 they have negative valuation. Consequently v₃(p)≥a, a contradiction. §10 strengthens this to a degree bound.

## Three clocks observed through their stopped paths

On N=3^a≥9 sites start at zero, jump uniformly by −1,0,1, and kill independently with probability p on each arrival at zero, including a hold there. Observe the stopped site path including its fatal arrival, with copy labels hidden. For p_h=h/(Nh+1), h=1,3,9, the count theorem gives three different last times at valuation ≤j, respectively ∞, (j+1)(N−1)/2, (N−1)/2+jN/3. The transfer relation gives the same leading diffusion lifetime scale. The following extension gives the full statistical experiment. The visit count V including death has mass p(1−p)^(v−1), v≥1. Conditional on V the path consists of V independent return excursions with the same law for every p. Returns occur almost surely because each block of N steps has a uniformly positive chance to visit zero. Thus V is sufficient and a common sequence of uniforms at visits bounds path total variation by |p−q|/max(p,q), summing the chance of a split before simultaneous death.

For distinct fixed h,g in this triple, put u=1/h, v=1/g. Summing square roots of paired visit masses gives affinity A=1/[√((N+u)(N+v))−√((N+u−1)(N+v−1))]. Expanding √((x+u)(x+v))=x+(u+v)/2−(u−v)²/(8x)+O(x⁻²) in its convergent series at infinity and differencing gives 1−A~(u−v)²/(8N²). For n independent paths, 1−Aⁿ≤TV≤√(1−A^(2n)) by pointwise minimum and Cauchy–Schwarz. Consequently n=o(N²) loses all pairwise discrimination, while n/N²→∞ permits consistent classification by maximum likelihood (each pairwise error ≤Aⁿ). The lower bound extends by data processing to any coarsening of the observed paths.

## Spatially varying survival and the information in a terminal site

Consider a common finite irreducible transition matrix P, hidden copy labels and two arrival survival vectors w,v∈[0,1]^m, each having some killing. Define z_i=√(w_i v_i) and b_i=1−z_i−√((1−w_i)(1−v_i)). The stopped-path affinity deficit from start x with the fatal destination explicitly observed is

    D_x = [(I−P diag(z))⁻¹ P b]_x.

Condition on the first jump. The fatal branch contributes the geometric mean of the two death probabilities to affinity, while the survivor contributes z_i(1−D_i). This gives D=P b+P diag(z)D. Irreducibility and some killing give a positive uniform chance of absorption in a bounded number of steps for z, so the geometric matrix series converges. If the destination on death is hidden but death time remains observed, replace P b by 1−Pz−√[(1−Pw)(1−Pv)] componentwise before solving, since the fatal branches are now pooled. Return to visible destinations for the following bounds. For changes confined to a set S, let H be the chance of reaching S alive just before its arrival decision, common to both laws. Then H min_S b≤D_x≤H max_S b/(1−max_i z_i) when max_i z_i<1. Here the matrix P acts on functions, so its rows sum to one. The first contribution yields the lower bound and summing all subsequent possible visits gives the upper bound. For a change far from the starting site H itself may be small. This is the source of the spatial cost studied in the companion analysis of distant traps and lifetime compression. For a single changed site and no other killing, the series reduces to b/(1−z), as in the single-site calculation.

## Companion note on heavy-tailed censoring

This application uses the law in *Which critical-width distributions are family-tree sizes?* For clarity we give its definition and the endpoint estimate here. The symbols U,V in this note denote hypergeometric functions, F denotes the Gauss function, and ε,δ index the censoring distribution.

Take ε=1−a in (0,1), δ=ν−1/2 in (−1/2,1/2) and 0<ε+δ<1. Put κ=1/2+δ+ε and define

    U(s)=F(−1/2,−ε;1+δ;s),
    V(s)=F(−1/2−δ,−ε−δ;1−δ;s),
    W(s)=U(s)V(s)/(1−s)^κ.

All three have nonnegative coefficients and constant term one, with strictly positive coefficients in W. Define f(y)=y+Σ_{n≥2} c_n y^n by

    y f'(y)=f(y) W(f(y)).

Equating coefficients determines (n−1)c_n from strictly positive lower-order terms. Its radius for δ≠0 is

    R=[U(1)/V(1)]^(1/δ).

For δ≠0 the two local Gauss equation solutions at s=0 are U and s^(−δ)V. Dividing the equation by its leading coefficient and integrating the Wronskian derivative gives the Wronskian −δ s^(−δ−1)(1−s)^κ. Thus

    Y(s)=s[U(s)/V(s)]^(1/δ),     sY'/Y=1/W(s).

Equivalently Y=s exp(∫₀^s (1/W(t)−1)dt/t), which also defines the δ=0 case. Its inverse at zero is f. On [0,1) this inverse continues increasingly to f(R)=1, with R=Y(1) finite and positive by the integral. For a direct convergence proof truncate the positive formal series at degree n to f_n. It satisfies y f_n'≤ f_n W(f_n) while f_n<1, by coefficient comparison through n and positivity beyond. Integrating gives Y(f_n(y))≤y. No partial sum can reach 1 before R. Thus the series converges inside R and equals the inverse, and monotone convergence yields Σ c_n R^n=1. Since W(s) diverges at 1, the derivative there is infinite, proving the exact radius and infinite mean. More precisely

    1−f(Rt) ~ [(κ+1) U(1)V(1)(1−t)]^(1/(κ+1))   as t increases to 1

by integrating the equation for Y. Finiteness at 1 follows from the positive excess 1+κ in each Gauss series.

Draw a positive integer L independently for each path from the critical-width law, with generating function G(t)=f(Rt), 0<ε,ε+δ<1 and |δ|<½. Observe until death or visit L, recording L and whether death occurred. Write s=√((1−p)(1−q)). Given L=l, affinity is √(pq)∑_{j=0}^{l−1}s^j+s^l by separating deaths from censoring. Thus the mixed deficit is exactly (1−A)(1−G(s)), with A for the uncensored paths. Common excursion laws cancel. The formula also holds without retaining L if visit count and death flag remain visible, since the weights Pr(L≥j) for death and Pr(L=j) for censoring are parameter independent.

Set κ=½+δ+ε, α=1/(1+κ), M=(1+κ)U(1)V(1). Its inverse-series expansion 1−G(t)~[M(1−t)]^α gives deficit ~M^α(u−v)²/(8N^(2+α)) for the three clocks. Hence the discrimination threshold in independent paths shifts to order N^(2+α). Expected observed visits per path equal (1−G(1−p))/p~M^α N^(1−α) by the survival sum. At threshold the expected aggregate visits have order N³, as for uncensored paths. This compares visit costs, excluding any charge for generating L. The same derivation covers deterministic L=1 with deficit factor 1−s and always uncensored observation with factor one.


---

# When should survival be measured to detect a ring?

Sean Brady  
26 December 2026

## Abstract

We optimize survival contrast between a ring and a line with one partially absorbing site. A geometric observation clock has an exact switch between a finite optimum and indefinite waiting. A different inequality controls deterministic observation. On six sites with unit killing and rates exp(±r)/2 the finite peak is unique for cosh(6r)<7. Near the switch its time diverges and its advantage over waiting can be smaller than ten to the power −1,464,518,699. We derive the peak location, certify the gain in logarithmic coordinates and resolve the weak-killing transition.

## Why the observation clock matters

The first extra paths on the ring are the two paths winding all the way around it. Their probability can be extremely small. At later times repeated returns amplify the contrast with the line. Drift competes with this effect because a walker on the infinite line may escape the trap altogether.

We start with a randomized tick whose distribution is geometric. Its generating function sums all windings and gives a criterion for the optimum. We then fix the observation tick and pass to continuous time. In this part two questions must be separated. A change of sign in the time derivative locates a finite optimum. Uniqueness requires controlling that sign throughout the time axis, including the late region in which both derivatives are exponentially small.

## Detecting a ring against a line

At 243 sites a symmetric walker that can wait or step either way with equal probabilities gives its first evidence of a ring at step 243. The difference from a straight infinite line is less than 10⁻¹¹⁷ in survival probability for the trap below. A single randomized observation later gives a difference exceeding **0.227**. There is an exact boundary between experiments that benefit from waiting indefinitely and those where waiting too long erases information. This is a choice of observation time within a specified protocol, with no time cost penalty.

## §1. Turning first winding into a measurable contrast

Start at zero with probabilities U,V,W>0 summing to one for jumps +1,−1,0. Kill with probability p∈(0,1) on each arrival at zero, including a hold. The local parameters are known. The two hypotheses are a ring of N≥6 sites or the infinite line, both started at zero, both removing with probability p∈(0,1) on each arrival at zero. For each independent particle draw a readout tick T independently with probability (1−z)z^j at j≥0. Measure the fraction still present. Optimize its expected difference Δ=line minus ring over 0<z<1. Mean time is z/(1−z) ticks, or multiply by the tick period for seconds.

Write β=(N/2)|log(U/V)|, H=Np/((1−p)(1−W)), C=cosh β. Parameterize z by x>β using

    z⁻¹=W+(1−W)cosh(x/N)/cosh(β/N).
    t=(H/N)[(1−W)cosh(x/N)+W cosh(β/N)]/sinh(x/N).

The free return generating function R including tick zero on the line is 1/√((1−Wz)²−4UVz²). Indeed the free resolvent away from zero solves the second order jump recurrence. For positive drift, decay factors to right and left are exp((±β−x)/N), respectively, by substitution. The unit source at zero gives the stated normalization, and t=pR/(1−p). Sum the line solution at all multiples of N to get ring return function R sinh x/(cosh x−C) by geometric summation. The first marked arrival decomposition gives geometric survival 1/(1−p+pR) for either free return function (as a formal series, then by the renewal identity on 0<z<1). Subtraction yields

    1/[(1−p)Δ] = A/B,
    A=(1+1/t)(cosh x−C+t sinh x),    B=C−exp(−x).

## §2. Exact finite-size switch

For β>0 set u=β/N. **Waiting indefinitely** (z↑1) gives the supremum exactly when

    (1+N tanh(u)/H)² ≥ (1+W sinh²u)/(N sinh u cosh u).

Otherwise, including β=0, the unique finite optimum solves A'B−AB'=0. No mesh optimization is needed.

To establish uniqueness, B is positive and strictly concave in the interior. Expand A as cosh x−C+sinh x+t sinh x+(cosh x−C)/t. The third term is convex because sinh x/sinh(x/N) is a sum of exponentials with exponents (N−1−2j)x/N for 0≤j<N, and multiplication by a positive linear combination of cosh(x/N) and 1 preserves this form. For f=1/t proportional to sinh v/(cosh v+a) with v=x/N, a=W cosh(β/N)/(1−W)≥0, f'>0 and

    f''/f' = [a sinh v/(1+a cosh v)−2 sinh v/(cosh v+a)]/N ≥ −2/N.

Thus ((cosh x−C)f)''>0 since sinh x>cosh x−C. So A''>0 and A'B−AB' strictly increases, becoming positive since A/B diverges at infinity. For β=0 it begins negative (A tends to H, B to zero). For β>0 write A/B=1+t+(2+t+1/t)(cosh x−C)/B. The last quotient has derivative one at β, giving the condition (1+1/t)²≥−t'/t there, as displayed.

## §3. Diffusion limit and weak-trap exponent

Hold β,H and 0<W<1 fixed as N grows. Now p→0, t→H/x and mean ticks for fixed interior x are asymptotic to 2N²/[(1−W)(x²−β²)]. The same uniqueness argument holds with sinh x/x=∫₀¹cosh(sx)ds. The switch becomes β(1+β/H)²≥1. Finite optimal x converges in the interior regime by convergence of the derivative sign on either side of the root, and in the boundary regime the sign at every fixed x>β pushes optima to β.

At zero drift the limiting reciprocal contrast simplifies to

    1+H/x+(x+H)²(e^x−1)/(2Hx).

As H↓0 put x=H^(2/3)y. Subtract one and divide by H^(1/3). The result tends to 1/y+y²/2 locally uniformly on y>0 and is bounded below by that expression since e^x−1≥x. Its minimum therefore tends to 3/2 at y→1. Thus x_opt~H^(2/3), the optimal mean in diffusion units grows like H^(−4/3), and the contrast tends to one. As H→∞ dividing by H gives the coercive lower bound (1+e^x)/(2x), also the local uniform limit. Its minimizer satisfies (x−1)e^x=1, x≈1.27846.

## §4. Worked measurement and checks

At W=1/3, H=1, β=0 and N=243, p=2/731. The first signal is 2p/3^243 because the two straight windings are the only additional returns. Set z in [0.99999814325934,0.99999814325935] at the optimum. Mean time is about 538577.18 ticks, contrast in [0.22709947665366,0.22709947665367]. The corresponding limiting optimum has x in [0.57351267336723,0.57351267336724]. At β=1/4 there is still a finite optimum, whereas at β=1/2 or 1 indefinitely late readout is best, for N=9,27,243 and the diffusion limit.

The 100-trit root brackets use 19 decimal digits and strict signs, with uniqueness from §2. At both interior biases and N=9,27 the independent verified linear system calculation of (I−z DA/3)⁻¹e₀, with A/3 here replaced by the biased transition matrix, gave geometric ring survival agreeing within 10⁻¹⁶. Input parameters are exact, and these arithmetic bounds concern expectations. Sampling variability is separate.

§5. The initial boundary scan tested β=0.01,0.04,…,0.81 (squares of tenths), H=β^(3/2)/(1−√β). At all six sampled ratios x/β=1.01,1.10,1.25,1.50,2,3 the limiting reciprocal contrast exceeded its endpoint value. This led to the numerator convexity argument, which also covers finite N.

## §6. Fixed observation times have a different switch

Use §1 but measure all particles at the same integer tick n. Write a=√(UV), α=W+2a, k=αp/[2a(1−p)]. Suppose W≥a. Then the expected survival contrast is nondecreasing in n if

    C=cosh β ≥ 1+Nk.

If C<1+Nk, the contrast eventually decreases strictly, and a finite maximum exists. This second assertion holds for every W>0. For fixed β,H,W in the diffusion scaling, 1+Nk=1+H[(1−W)+W cosh(β/N)] tends to 1+H. In particular, geometric averaging can favor indefinite waiting even where fixed observations attain a larger difference at finite time.

Here is a direct comparison. For site populations P_j(n) after filtering on either space, lift periodically on the ring. Multiply by (V/U)^(j/2), average the transformed sites ±j, and divide by α^n. Call the results b_j on the ring and l_j on the line. Initially the values for j=0,…,N−1 are δ_{j0}. Interior rows 1,…,N−1 update by weights (a,W,a)/α. Row zero updates by (1−p)(W,2a)/α. At the ring boundary b_N=C b₀. The change of contrast at step n≥1 is p α^n(b₀(n)−l₀(n))/(1−p).

Divide l_j by the harmonic sequence h_j=1+kj. The resulting update averages with nonnegative row sums one. It preserves decreasing profiles because adjacent rows are stochastically ordered. For interior pairs this follows from a(h_{j+1}/h_j+h_j/h_{j+1})≤α, since the ratio is between 1 and 2 and W≥a. For rows 0,1 it requires (1−p)W≥a/(1+k), which follows from (1−p)(1+k)=1+pW/(2a). Thus l_N≤h_N l₀ at all times. When C≥h_N, the boundary and induction imply b≥l on the first N sites. This part uses W≥a.

For C<h_N, the finite folded update sends the positive h to at most itself with one strict inequality in the last row. Irreducibility implies spectral radius below one. In contrast the line l₀ decays subexponentially on this normalized scale. For any L, count only paths stepping to 1, staying within 1,…,L, then returning on the final step. Their exponential rate is (W+2a cos(π/(L+1)))/α by the positive sine eigenvector and W>0. Let L grow. Hence b₀<l₀ eventually. This argument asserts existence of a finite optimum, without assuming uniqueness.

## §7. Continuous time counterpart

For positive jump rates U,V in inverse seconds and killing rate κ>0 while at zero, let a=√(UV), β=(N/2)|log(U/V)| and k=κ/(2a). From zero on ring and line the identical fixed-time switch C≥1+Nk holds. Multiply the symmetrized populations above by exp((U+V−2a)t) instead of dividing by α^n. Interior evolution is a times the second difference and row zero evolves by 2a(l₁−l₀)−κl₀. Dividing by h gives a nearest-neighbor continuous-time chain with bounded rates, preserving order by coupling independent paths until they meet, then moving together. The ring comparison follows by the nonnegative semigroup for the folded system forced in its last row by a(C l₀−l_N). Below the switch the same strict supersolution gives negative spectral bound and the confined line exponent 2a(cos(π/(L+1))−1) tends to zero. The derivative of contrast is κ times the original origin population difference. This also explains the continuous-time principal pole criterion anticipated in the peer note.

## Exact tick experiment and diagnostic corrections

Input tuples (N,u,v,w,h,d,T) mean probabilities (u,v,w)/(u+v+w), p=h/d and ticks 1,…,T. Integer propagation uses common denominator ((u+v+w)d)^n, then interval arithmetic at 90 trits for display. At (9,4,4,4,2,29,700) the largest observed gap was at 425, in [0.333191709755,0.333191709756]. All subsequent observed ticks decreased. At (9,10,9,10,1,10,450) the maximum through 450 occurred at 363. Neither scan imposes a bound on later times. The other four positive-hold biased cases showed no decrease through 700. The seven no-hold exploratory cases gave no decrease within their individual horizons. W=0 lies outside the stated discrete theorem.

The initial calculation used the wrong infinite-line comparator (u+v)h/((u−v)(d−h)) in the denominator increment. A second evaluation corrected the return count but retained odds h/(d−h). The correct increment is p(R(1)−1)=(v+v+w)h/((u−v)d) when u>v from §1. For u=v the limit is zero. The finite tick propagation was independent of that column.

## §8. The late optimum becomes almost invisible

The deterministic switch has a singular approach from below. Its timing grows faster than inverse distance to the spectral threshold. Its payoff can be extraordinarily small. Use §7 in units with 2√(UV)=1, so rates are exp(±r)/2, κ=k, and γ=cosh r−1. Choose orientation so r≥0. Hold N and k>0 fixed. Write T_j,U_j for Chebyshev polynomials of first and second kind. Set

    S(z)=U_{N−1}(z),   D(z)=T_N(z)+k S(z),
    C=cosh(Nr)=D(1−δ),    δ↓0,
    A=S(1−δ)/D'(1−δ),    c=1/(√(2π) k²).

This approaches C=1+Nk from below because D'(1)=N²+kN(N²−1)/3>0. Let t₀ be the larger positive solution of

    δt₀=(3/2)log t₀+log(A/c).

For all sufficiently small δ the unique global maximum of fixed-time contrast occurs at

    t⋆ = t₀+O(1/log(1/δ)).
    Δ(t⋆)−Δ(∞) ~ k c exp(−γ t₀) t₀^(−3/2) δ/γ².

In particular δt⋆=(3/2)[log(1/δ)+log log(1/δ)+log(3/2)]+log(A/c)+o(1). Use the actual γ at each δ in the exponential. Substitution of the critical γ there would change even the leading relative answer.

### §9. Competing spectral tails

Let l,b denote line and ring origin probabilities after multiplying by exp(γt). Then Δ'=k exp(−γt)(b−l). For Laplace variable s>0 and z=1+s, put q=arcosh z. The line resolvent away from the source decays as exp(−q|j|) in the drift-removed basis. The origin equation gives free value 1/sinh q. Periodization before removal of drift sums the two geometric series with ratios exp(−Nq±Nr), initially for q>r. Killing replaces a free value G by G/(1+kG) by substitution in the source equation. Consequently

    L(s)=1/(√(s(s+2))+k),    B(s)=S(z)/(D(z)−C).

These formulas extend from sufficiently large s. The ring pole −δ is principal because the folded eigenvector cos(jθ)+k sin(jθ)/sin θ with cos θ=1−δ is strictly positive near δ=0 and satisfies the C boundary condition. Its residue is A. The finite irreducible folded generator has a strict spectral gap at δ=0 by positivity of its exponential. Thus b=e^(−δt)(A+O(e^(−ηt))) uniformly near zero for some η>0, also upon differentiating the remainder. This follows by separating the simple pole on a fixed contour and enclosing the remaining finite spectrum strictly to the left.

For the line, deforming the inverse transform around the cut [−2,0] gives a positive mixture of exp(−xt) with density

    ρ(x)=√(x(2−x))/(π(k²+x(2−x))),    0<x<2,

plus an atom of mass k/√(1+k²) at 1+√(1+k²). Equivalently take minus the upper boundary imaginary part divided by π of the resolvent of the symmetric operator and the residue at its real pole. The square root branch behaves as s+1 at infinity. No endpoint atoms occur since L stays bounded there. Expanding the density at zero and integrating x^(1/2) and x^(3/2) gives

    l=c t^(−3/2)(1−(3/2)(1/4+2/k²)/t+O(t^−2)),
    −l'/l=3/(2t)+O(t^−2).

The expansion error follows by bounding the density remainder by a constant times x^(5/2) near zero and using exponential decay elsewhere. Differentiation inserts one factor x in the integral.

### §10. Location, uniqueness and gain

For any fixed early interval [0,T], l_N/h_N≤l₁/h₁=l+l'/(1+k) by §7 with h_j=1+kj. The hazard −l'/l is positive and nonincreasing since its derivative is minus the variance under the tilted mixture. Thus for δ sufficiently small, C l−l_N>0 through T, giving b>l at every positive time there by propagation from the last folded site. Choose T large. For T≤t≤3/δ the ring term is bounded below by a positive constant while l≤l(T) can be made arbitrarily small. After 3/δ the logarithmic derivative of b/l is −δ+3/(2t)+O(t^−2+e^−ηt)<0 and the ratio tends to zero. This yields exactly one positive crossing.

At the crossing δt⋆−(3/2)log t⋆−log(A/c)=O(1/t⋆). The derivative of the left side is at least δ/2 on this late interval. Substituting y=δt into the leading equation gives y=(3/2)log(1/δ)+(3/2)log y+log(A/c), yielding the displayed expansion by one iteration after y~(3/2)log(1/δ). Thus |t⋆−t₀|=O(1/log(1/δ)).

Finally integrate k exp(−γt)(l−b) from t⋆ to infinity. After removing k exp(−γt⋆), the line integral is l(t⋆)/γ+O(l(t⋆)/t⋆) by the mixture and 1/(γ+x)=1/γ+O(x). The ring integral equals b(t⋆)/(γ+δ) up to exponentially small error. Their common initial amplitude leaves the factor δ/[γ(γ+δ)], which dominates 1/t⋆. This yields the relative asymptotic including its prefactor, since γ has a positive limit and the absolute timing error tends to zero.

## §11. Finite enclosures far below the grid

Use N=6, k=1, δ=10^(−m) for m=9,18,45,90. Here the observable is the optimum excess survival contrast, and both spectral and timing errors are propagated into its mantissa.

| m | best time, approximately | gain mantissa enclosure | decimal exponent |
|---|---:|---|---:|
| 9 | 34,441,030,564.22967 | [1.7502278323218,1.7502278326755] | −1464518700 |
| 18 | 66,513,156,064,640,041,857.902 | [2.7424683221755,2.7424683221756] | −2828305624047555917 |
| 45 | 1.6109474 × 10^47 | [2.3498566759187,2.3498566759188] | −6850151019708232199221271718942276276404556981 |
| 90 | 3.1753714 × 10^92 | [3.9509472633091,3.9509472633092] | −13502472716536001650988320189133373831265190902576645441825869518201266292010150051020329407 |

The measured quantity is a difference of probabilities. The bounds describe expected values with exact model inputs, without measurement noise. These scales explain why the location can change dramatically while the observable has already leveled off.

### §12. Explicit error accounting for the table

Here are bounds sufficient to reproduce the certificates. For δ≤10^−9, direct polynomial bounds give 0<7−C≤107δ, 0.05<A<0.06 and 0.09<γ<0.11. For example T₆=32z⁶−48z⁴+18z²−1, S=32z⁵−32z³+6z, so D'(1)=106, S(1)=6 and the sum of absolute second derivative coefficients of D is below 2500.

For the ring, divide the folded evolution by the positive eigenvector in §9 and multiply by exp(δt). The transformed generator Q has row sums zero. In P=I+Q/4 every stay and every adjacent move on 0,…,5 has probability ≥1/16. Indeed the eigenvector starts at 1,2−δ and its successive increments decrease by 2δ times the current entry, so adjacent ratios are between 1 and 2. Every row of P³ assigns at least 16^−3 to site 2. Subtracting this common mass contracts the range of a function by at least that fraction. Averaging the bound (1−16^−3)^floor(j/3) over Poisson(4t) gives

    |e^(δt)b(t)−A|≤2 exp(−t/3072).

The derivative of the left signed remainder is bounded by 16 exp(−t/3072) by applying Q to the same centered evolution.

For the line, divide the density by √(2x)/π. The ratio R=√(1−x/2)/(1+2x−x²), extended by zero past 2, lies in [0,1] and satisfies

    0≤R−(1−9x/4)≤7x².

On [0,2], multiply the difference by the denominator. The numerator becomes √(1−x/2)−1+x/4+(11/2)x²−(9/4)x³. Rationalizing the first three terms bounds them between −x²/8 and 0, giving both inequalities. Beyond 2 they follow directly. Write w=1/t, J=c t^(−3/2) and M_j for the jth moment of x weighted by exp(−xt) including the atom. For t≥10^5, Gaussian gamma integrals and the exponentially small atom give

    1−27w/8 ≤ l/J ≤ 1−27w/8+28w²,
    |M₁/J−3w/2|≤9w²,    M₂/J≤4w².

Indeed the leading normalized moments are 1,3w/2,15w²/4 and the atom contributes less than w²/100 to each. Thus the hazard at 10^5 exceeds 10^−5. Since 7−C≤107δ, §10 applies up to 10^5. From there to 3/δ, b≥0.049 exp(−3) while l<10^−7. Later −l'/l≤1.6/t and the ring derivative remainder is below δ/10 relative to its main amplitude, so the ratio is strictly decreasing.

For y=δt≥3 define

    F(y)=y−(3/2)log y−log(A/c)+(3/2)log δ+log(1−27δ/(8y)).

Then |log(l/b)−F(y)|≤80w² by the preceding bounds, since the ring relative error is below w² in this range. The calculation uses nine approximate Newton updates only to propose a center. Strict interval signs including ±80w² at both endpoints certify the bracket, independent of how the center was obtained. Working precision is 10m+140 trits. No time discretization is used.

At the crossing divide the gain by exp(−γt)J. Its difference from

    (1−27w/8)δ/[γ(γ+δ)]−3w/(2γ²)

is at most 10000 w². Expand 1/(γ+x)=1/γ−x/γ²+x²/[γ²(γ+x)] in the tilted line integral. The three moment errors cost at most (28/γ+9/γ²+4/γ³)w². Replacing the integrated ring term by l(t)/(γ+δ) costs at most w² after division by J because 4 exp(−t/3072)/(γJ)<w² for t≥3×10^9. The sum fits the allowance. The time bracket enters both the prefactor and scaled_exp, which keeps the ternary exponent separately. No subtraction of two near-equal survival readings is needed.

## §13 to §14. Independent checks away from the asymptotic limit

Use N=6,k=1 as in §11, but move δ to 10^−2, 10^−3, 10^−4. A direct time propagation brackets a local maximum in each case. The correction 27/(8t) in the line tail accurately predicts the shift.

| δ | t₀ | corrected estimate | observed positive-to-negative derivative bracket |
|---|---:|---:|---|
| 0.01 | 804.60988 | 805.12616 | (805.1161,805.1261) |
| 0.001 | 12151.58515 | 12151.90203 | (12151.892,12151.902) |
| 0.0001 | 160235.06707 | 160235.29945 | (160235.2994,160235.2995) |

§13. The first two columns of estimates use bracketed root finding on [2/δ,40/δ] for the leading equation and the corrected equation F=0 of §12. Both functions increase there and the root tolerance is 10^−20. The sign measurements use a separate calculation. For both folded ring and line generators G after drift removal use the Poisson series with mean μ=2t and transition P=I+G/2. This calculation uses no asymptotic tail formula for the dynamics. At the origin the update is half the neighboring value. Interior rows have weights 1/4,1/2,1/4 and the folded boundary uses C times the origin.

§15. At 54 trits the third case gave both signs a unit away but intervals straddling zero at offsets 0,±0.01 about 160235.2994. §16. Recompute with 72 trits and closer offsets. The signs at 160235.2994 and 160235.2995 are respectively positive and negative.

The line uses packed integer slots of width bit_length(3^K)+4 and two shifts to sum the three stencil terms without carry. The mask removes the two bits from the next slot after division by four. Values beyond the highest occupied site are zero. Both recursions round down each step on grid 1/M, M=3^K. For the ring h_j=1+j satisfies Ph≤h since C≤7. The line admits the constant majorant one. Thus both origin values stay in [0,1] and each origin error is ≤j/M after j steps by induction. In n retained terms each relative Poisson weight starts at one at its mode and propagates outward by factors ≤1, so weight errors ≤n/M and their sum ≤n²/M. Renormalizing costs at most twice this sum as the mode supplies at least one. Together 6n²/M is ample for the signed difference including state error. The omitted Poisson tail n≥2μ costs at most exp(−μ/3) since exact signed differences are in [−1,1]. These allowances are included before the signs are read. No time grid interpolation is used.

For twice the folded generator shifted by twice identity, with g=C, the exact characteristic polynomial is

    x⁶+2x⁵−6x⁴−8x³+9x²+6x−2−2g = 2[D(x/2)−g].

The discriminant coefficients in ascending g are 102815744,3860480,−83447808,−4599808,16332800,1492992. This checks the spectral denominator independently at every drift.

## §17. Two limits that do not commute

The fixed-k tail in §8 cannot just be used at a vanishing trap. The near-boundary timing contains another transition, **δ of order k² log(1/k)** for fixed circumference. It separates two different logarithmic laws for the optimal time. This is a continuous-time result in the units of §8. Hold N≥6 fixed, take k↓0, and allow any 1≤C<1+Nk. Define δ by the near-one solution D(1−δ)=C as before. It is positive and O(k), A→1/N. Write

    P(v) = E[2u/(2u+v)],    u distributed as Gamma(shape 1/2,rate 1),
    L = log(A √(2π/δ)),    ρ = k²/δ,    y=δt.

The following **single scalar equation** predicts the absolute peak time uniformly. Let y₀>3 solve

    y₀ = L + (1/2)log y₀ − log P(ρy₀).

Then for all sufficiently small k the fixed-time contrast has just one positive peak and

    |t⋆−y₀/δ| = O(1/y₀).

In particular, remove L+(1/2)log L from δt⋆. If ρL→v<∞, the residual converges to −log P(v). If ρL→∞, instead put J=L+log ρ. Then δt⋆=J+(3/2)log J+o(1). Indeed P(0)=1, vP(v)→1 by dominated convergence, and ρL→v<∞ gives y₀/L→1 by bracketing the equation at (1±ε)L. For ρL→∞ the equation becomes y₀=J+(3/2)log y₀+o(1) with J→∞. On δ=k² log(1/k)/v for fixed v>0 one has ρL→v. At δ=k/12 for N=6 the leading y is (1/2)log(1/k), while δ=k³ gives (5/2)log(1/k). The same six-site instrument can see either behavior.

### §18. Uniform line estimate and peak comparison

The small-energy shape behind P is familiar from the Robin heat kernel (see [The Dirichlet-to-Robin Transform](https://arxiv.org/abs/math-ph/0408054)). Here it follows directly from the discrete line density in §9. Replace that density by √(2x)/[π(k²+2x)] on x>0. Its Laplace integral is l₀(t)=P(k²t)/√(2πt), where the subscript denotes an approximation in this section. On 0<x≤1 the ratio of true to approximate densities lies between √(1−x/2) and its reciprocal, within x of one. The tilted variable u=tx under the approximate integral lies between Gamma(1/2,1) and Gamma(3/2,1) in stochastic order. Relative to the former density its weight is increasing, relative to the latter decreasing. Thus its mean lies in [1/2,3/2] and its second moment is ≤15/4.

Contributions from x>1 are exponentially small uniformly for k≤1. For detail the true measure has mass one and support below 3. The approximate integral has lower bound 10^−2 t^−3/2 for t≥2 by integrating u from 1/2 to 1, and its omitted first two terms (mass and first moment above 1) are bounded by integrating exp(−tx)(1+x)/√(2πx). Consequently for t≥10^5

    |l/l₀−1|≤2/t,     0.4/t≤−l'/l≤1.6/t.

For the hazard use the first moment comparison with normalized error ≤(15/4)/t plus exponentially small tails in the u variable. The estimate also gives the logarithmic derivative of l₀ between −3/(2t) and −1/(2t). Therefore the equation residual y−L−(log y)/2+log P(ρy) has slope at least 1/2 for y≥3 and a unique late zero. The ring gap in §9 stays uniform as k→0 since the limiting folded chain is finite irreducible. Thus substituting the true masses changes the log equation by O(1/t) uniformly there.

For the early comparison in §10 choose a large fixed T. The line hazard at T is bounded below independently of k, whereas (1+Nk−C)/(1+Nk)≤Nk tends to zero. Hence the early sign still holds. From T to 3/δ compare l(T) with the uniform positive ring lower bound as there. After 3/δ the hazard bound gives strictly decreasing b/l. This establishes the peak and the claimed absolute error by dividing the log error by the slope in time.

### §19. Four independent paths to the corner

Take N=6, k=10^−m, m=9,18,36. The four columns below are δt⋆ rounded to six decimals.

| m | δ=k/12 | δ=m²k² | δ=mk² | δ=k³ |
|---|---:|---:|---:|---:|
| 9 | 11.973070 | 19.713370 | 21.823547 | 56.999918 |
| 18 | 22.653045 | 39.941896 | 42.518117 | 109.791381 |
| 36 | 43.704894 | 80.933792 | 83.950621 | 214.411684 |

For these cases T=10^5 suffices. Indeed 6k≤6×10^−9 < 0.4/T and A>0.16 by the explicit polynomials of §12 with S multiplied by k in D. The eigenvector starts at 1,1+k−δ and its entries through site 6 lie between 0.99 and 1.01 by the same increment recursion. The transition lower bound 1/16 and ring error of §12 still apply. Thus l(T)≤(1+2/T)/√(2πT)<0.002 while b≥0.15 exp(−3) on the middle interval. For t≥3/δ the logarithmic error is ≤6/t including both ring and line errors.

For v<12 use

    P(v)=1+Σ_{n≥0} v^(n+1)/(2n+1)!! − √(πv/2) exp(v/2).

To verify this, insert 1/(2u+v)=∫₀^∞exp(−(2u+v)s)ds into 1−P. Integrate in u then set r=√(1+2s). Subtract the Gaussian integral from 0 to 1 from the full half-line integral. Expanding exp(v(1−r²)/2) on [0,1] gives the series by integration by parts. After 155 terms twice the last term bounds the remaining positive sum by the ratio test. For v>10^5 use the finite geometric expansion of 2u/(2u+v) in 2u/v. The 21 terms have magnitudes (2j−1)!!/v^j, j=1,…,21. The negative next term bounds the signed remainder by the exact geometric remainder identity, irrespective of convergence. All evaluations used one of these domains. Precision is 12m+120 trits. Iteration only proposes a center and strict opposing signs with 6/t errors certify the endpoints. The logged shift is the residual relative to L+(log L)/2. The third path approaches the interior v=log 10, while the second approaches zero much more slowly than the first.

## §20. Exactly one peak across the entire six-site transition

For N=6 and k=1 in §8 there is **exactly one positive maximum** for every 1≤C<7. The contrast rises strictly before that time and falls strictly after. At C≥7 it rises to its endpoint by §7 (strict for positive times by the same forcing argument). The three local maxima located in §13/30 are therefore global. This covers the intermediate drift range, including cases with nonreal relaxation modes. It also gives a design procedure without scanning for competing peaks.

### §21. A continuum of drifts from rational comparisons

Let a_m(C),d_m be the origin entries of the mth powers of the folded and half-line matrices P=I+G/2 in §13 respectively. Then

    Δ'(t)=exp(−(γ+2)t) Σ_{m≥0}(a_m(C)−d_m)(2t)^m/m!.

Only m≥6 contribute. Each a_m for m≥6 increases strictly with C≥1 by nonnegative path weights including a full circuit with any additional waits in the interior. For 6≤m≤78 the differences are positive even at 1. For each m=79,…,4096 interval propagation gives an integer j_m with C_m=j_m/3^20 between 1 and 7 such that

    a_m(C_m)>d_m,    a_{m+1}(C_m)<d_{m+1}.

These paired strict signs imply that for **any** C in the range, a nonpositive coefficient at m forces a strictly negative one at m+1. No interpolation or coverage assumption about a parameter grid is involved.

The first search uses 72-trit integer approximations and bisection to propose the j_m. For the line it expands (√(1−z)−z/2)/(1−z−z²/4), the origin series 1/(√(1−z)+z/2) from the free lazy line with its hold at zero removed. Equivalently the free series is 1/√(1−z) by central binomial coefficients. A second calculation independently propagates unrounded integer line counts with multiplier 4. It uses balanced dot products at 80 trits for binary matrix powers, checking both signs and all indices. The first pass alone is unnecessary for the inference once the rational witnesses are supplied.

§22. The first 73 differences from m=6 through 78 have the same positive sign at the left endpoint. The first negative sign occurs at 79. This separates the initial comparisons from those requiring rational separators.

### §23. Infinite tail, including parameters arbitrarily close to 7

For 1≤C≤7 let D(cos θ)=C with 0≤θ<π/6. Such a solution exists since D(1)=7 and D(cos(π/6))=−1. The vector h_j=cos(jθ)+sin(jθ)/sin θ, using continuity at zero, has h₀=1 and h₆=C. Its entries are positive through site 6 because the sampled sinusoid begins positive, ends positive, and spans less than π. The differences decrease by 2(1−cos θ)h_j, giving 1≤h_j≤1+j by concavity and the initial slope. This vector restricted to 0,…,5 gives the Perron eigenvalue λ=(1+cos θ)/2 of P, strictly below one when C<7.

The stochastic transform R_ij=P_ij h_j/(λ h_i) has R^6 entrywise at least P(1)^6/6 since h_i≤6. The column minima of (4P(1))^6 sum to 1440, and the first column is (150,262,269,252,269,262). Thus six steps contract the range by factor at most 1−15/256, and its stationary origin probability π₀≥150/(6·4096)>0.006. In particular

    |a_m/λ^m−π₀| ≤ (1−15/256)^floor(m/6) < 10^−6/m     (m≥4096).

The last bound follows at 4096 using 1−x≤exp(−x) and continues by the exponential bound with floor(m/6)≥m/6−1.

From §9 the line powers are moments of 1−x/2. With v=x/2 the continuous part has measure

    (4/π) √(v(1−v))/(1+4v(1−v)) dv,    0<v<1,

and the atom has modulus of its power base below 1/4. Consequently for m≥4096

    d_m < 2 m^(−3/2),    d_{m+1}/d_m > 1−3.1/m.

For the upper bound integrate v^(1/2) exp(−mv). For the ratio, the mean of v under the continuous weight times (1−v)^m is at most twice the beta mean (3/2)/(m+3) since the denominator lies between one and two. The continuous mass after weighting exceeds 0.01m^(−3/2) by integration up to 1/m, so the atom changes the ratio by less than 0.1/m.

If a_m≤d_m, then λ<1−5/m. Otherwise λ^m>0.006 gives a_m>0.005×0.006, exceeding the upper bound on d_m. The contraction estimate now gives a_{m+1}/a_m<1−4/m, strictly below the line ratio. Thus once nonpositive the coefficients stay negative. For C<7 they eventually are negative by λ<1 and the polynomial lower bound on d_m.

Finally divide the series by t raised to the first index with negative coefficient. The resulting function is strictly decreasing from positive infinity to a negative value or negative infinity, by the signs of all powers. This establishes §20. The same argument shows peak time strictly increases with drift magnitude before the switch since every positive-time derivative after removal of the exponential has strictly increasing series in C.

## Range of the uniqueness theorem

§24. For general N,k below the deterministic timing switch, §7 gives existence of a finite optimum. Uniqueness throughout that range remains open outside the regimes covered by §8, §17 and §20. The geometric protocol has a separate uniqueness argument in §2.


---

# Three survival readings identify a ring with unknown drift

Sean Brady  
26 December 2026

## Abstract

On a cycle of unknown size a particle jumps at rates exp(±b)/2 and dies at rate k while at its initial site. The probability that it survives to an independent exponential time is measured exactly. For any finite size cap H≥4 we identify size, absolute drift and killing from three fixed rates. Two readings can fail even with feedback. We give an explicit rational triple and a four-rate construction within any open positive band. Without a cap, three adaptive readings suffice, with just two possible choices for the last rate. We also determine the tolerance to log-odds error at calibrated drift and the number of samples needed to exclude every positive spectral response at weak drift.

## Which parameters are observable?

A particle starts at the origin of a homogeneous ring. Reversing the direction of drift reflects the ring and leaves survival unchanged, so the identifiable drift parameter is its magnitude. The killing intensity multiplies the odds by a common scale. Two independent ratios of odds can therefore encode size and drift if the response curves admit no second intersection in those coordinates.

The observation rate is expressed in units in which twice the geometric mean of the two jump rates is one. We distinguish three experiments. The first has exact survival probabilities and unknown drift. The second has bounded log-odds errors and calibrated drift. The third asks whether the readings could come from any positive mixture of simple real poles. Its sample count can exceed the number needed to fit a ring because it allows a much larger family of competitors.

## The exponential observation experiment

Consider a ring of unknown size N≥3. A particle starts at zero, jumps at rates exp(±b)/2 and is killed at rate k while at zero. Both b≥0 and k>0 are unknown. Measure death versus survival odds at independent exponential observation rate s>0, exactly. Three adaptive readings suffice, while two cannot guarantee recovery even if the size list contains just two values. With a finite size ceiling the third setting can be selected from a fixed finite rational menu.

**Derivation and scope.** Write c=cosh b, T_N(cosh t)=cosh(Nt). The free generator Q is circulant with eigenvalues −c+cosh(b+2πij/N), j=0,…,N−1. Hence det(sI−Q)=2^(1−N)[T_N(s+c)−T_N(c)] by roots and leading term, extending to c=1 by continuity. Translation symmetry gives diagonal resolvent R_N=∂_s log det(sI−Q)/N. Adding killing changes this diagonal to R_N/(1+kR_N) by the rank-one inverse formula. Integrating the death density against exp(−st) gives death probability kR_N/(1+kR_N), hence ordinary odds

    O(s)=k T_N′(s+c)/(N[T_N(s+c)−T_N(c)]).

For any two distinct fixed positive rates s₁<s₂ the ratio O(s₁)/O(s₂) is rational in c. At c→∞ it tends to s₂/s₁ from the leading terms for each fixed N. At c=1, R_N(s)=N⁻¹∑_j 1/(s+1−cos(2πj/N)), so sR_N(s) increases strictly. The ratio is thus smaller than s₂/s₁ at c=1. Cross multiplication gives a nonzero polynomial of degree at most 2N−2, since both numerator and denominator at one rate have degree N−1 in c. Each real root c≥1 determines k from the first reading. For necessity, fix the first answer at any positive value by adjusting k. Once the second rate is chosen, the two candidate sizes have overlapping ratio intervals by continuity near the common limit. Either ordering of rates works by inversion. Repeating the first rate adds nothing.

Different triples have different curves since O(s)=k/s−kc/s²+O(s⁻³) at infinity and lim_{s↓0}sO(s)=k/N. The leading coefficient recovers k, the next one recovers c and the residue at zero then fixes N. With no ceiling, countably many pairs exclude only countably many third rates, giving an existence statement for exact real choices. For N≤H there are at most L=∑_{j=3}^H(2j−2) candidates. For a pair of sizes i,j the cross numerator has degree at most i+j−1 in s, vanishes at zero and at both measured settings, and is nonzero as a polynomial. Thus any (2H−4)binom(L,2)+1 distinct positive rational settings excluding the first two contain a separator. Select one maximizing the smallest pairwise odds gap among remaining candidates. The finite menu gives an explicit rule, with no assertion of uniform noise tolerance. At zero drift the Fourier sum has exactly floor(N/2)+1 distinct poles with positive weights, which permits the moment tests below.

## Three preset rates suffice for bounded size

For every finite H≥3, three fixed exponential rates ε,10,20 recover N∈{3,…,H}, b≥0 and k>0 exactly in the exponential experiment, for every sufficiently small positive ε depending only on H. Choose ε rational. If H≥4 even adaptive observation cannot use fewer by the two-reading obstruction. We treat arbitrary interval placement separately. No upper bound on drift or killing is required. The argument below first uses a zero-rate limit to remove the nuisance amplitude, then replaces it with a positive rate.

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

To obtain the coefficients, expand x_j=su−s(s−r_j)u²+O(u³). The integral for 1/Y becomes 1−nsu/2+[n/2+n(n−1)/6]s²u²+O(u³). Invert and then divide by the value at ε. Subtracting the common linear term in X−1 cancels the product of the two first-order corrections from this division.

The coefficient B/A²=(n−4)/(3n) strictly increases with size, and the remainder is uniform over bounded small ε and finitely many sizes. Thus graphs are strictly ordered near X=1 for X>1. Away from that endpoint, any sequence of collisions as ε↓0 would have a convergent subsequence in the two u coordinates with fixed sizes, contradicting the limiting comparison. This establishes the positive setting claim. Recover k from either odds once the size and drift are known. The compactness step gives existence. The next section supplies an explicit choice depending on H.

## An explicit sufficient rate

For H≥3 set K=10^30 H^40. Any 0<ε≤K^(−12) works with 10 and 20 in the preceding comparison. This conservative exact-arithmetic choice makes the existence argument executable. It is a sufficient bound, with no optimal precision claim.

**Quantifying separation at zero.** Put L=log Y, so 0≤L≤log(1+z)≤z by 1−t x≥(1−t)^x, and Y≤H. At the fixed-z step from N to N+1 above, let b be the new smallest coordinate and d_j the decreases of the old coordinates. Then b≥z/(2H) since all new denominators have ratio less than two. The drop in sum of squares is at least b²/n≥z²/(4H³), by expanding ∑(2x_new,j d_j+d_j²)−b² and using ∑d_j=b. Each transfer increases the product by t² times half its drop in sum of squares times the untouched product. For t≤1/(2H) that untouched product is at least ½ by the sum bound. Integrating gives an increase in 1/Y of at least z²/(384H⁶), hence a decrease at least that large in Y. At fixed s, dY/dz≤H²/2 by differentiating the integral and using that dx_j/dz are nonnegative and sum to one. Thus at matching L the larger size has z greater by at least z_small²/(192H⁸).

Start any two sizes at common L(10)=p>0, with their respective drifts fixed. For 10≤s≤20 the larger L is at least the smaller by the comparison above. Matching the smaller L is therefore always feasible in the larger family. Since L increases with s by the product formula, their difference D satisfies

    dD/d log s ≥ p²/(192H⁸) − H D.

Here the last term bounds the difference of the Y values by the mean value theorem. Integration gives D(20)≥p²/(384H⁹).

**Quantifying perturbation.** Write L(s,u) with u=1/c as in the preceding comparison. On 0≤s≤20, 0≤u≤1 every partial derivative through total order three is bounded in magnitude by K. For details, 1+(s−r_j)u≥1−cos(π/H)≥2/H². Derivatives of x_j=su/[1+(s−r_j)u] through order three are bounded by 10^9 H^8 by the quotient rule (denominator derivatives ≤21, powers at most four). For derivative order m=1,2,3 of the product integral I, assigning the m differentiations to factors bounds the derivative by (10^9 H^9)^m. Since I≥1/H, differentiating −log I gives at most 6H³(10^9 H^9)^3≤K. Moreover L_u(10,u)≥1/K by integrating only the first differentiated factor on t≤1/(2H), with x_{1,u}≥10/12² and remaining product ≥½.

Let p=L(10,u)−L(ε,u). Its derivative in u is ≥1/(2K), using L_u(0,u)=0. Thus u≤2Kp. Define u₀ by L(10,u₀)=p. Since L(ε,u)≤Kεu, one has 0≤u−u₀≤K²εu. For λ=(20−ε)/(10−ε) put

    J(ε,u)=L(20,u)−L(ε,u)−λ[L(10,u)−L(ε,u)].

Both J and J_u vanish at u=0 by the common linear term of the normalized shape. For 0≤ε≤1 the bounds above give |J_uu|, |J_εuu|≤10K. Taylor bounds yield

    |J(ε,u)−J(0,u₀)| ≤ 5K ε u² + 10K u |u−u₀| ≤ 60K⁵ ε p².

At equal measured p, subtracting λp changes neither ordering nor separation. Twice the error is smaller than p²/(384H⁹) for the stated ε. This completes the explicit construction.

## Two choices for the final setting

Choose the first two distinct positive rates rationally, with observed odds ratio r. Every candidate c is algebraic over ℚ(r), and each ratio k/k′ for a candidate pair is algebraic over the same field by matching the first odds. Consequently **every** forbidden third rate, even across different candidate pairs and all sizes, is algebraic over ℚ(r). Two preset positive rates algebraically independent over ℚ cannot both be forbidden. This reduces the unbounded adaptive choice to a two-element menu and permits two rational entries among four fixed settings. Selection from this menu is an existence rule for exact data. For finitely many candidates one may simply compare the two minimum gaps.

## Four fixed rates without a size ceiling

Choose any four positive rates algebraically independent over the rationals. No two distinct triples can have the same four answers. Indeed after clearing denominators the cross polynomial has coefficients in the field generated by c,c′ and k/k′ over the rationals. By the pole and moment identities this polynomial is nonzero for distinct triples. All four rates would be algebraic over that field, giving transcendence degree ≤3, a contradiction. Such choices have full Lebesgue measure, since each nonzero rational polynomial has null zero set by induction and slicing, and the polynomial list is countable. This is an exact real identification theorem. The finite rational menu in this model retains a separate practical role.

## Four rational rates in an arbitrary band

Assume N≤H. Two arbitrary distinct rational rates followed by two suitably chosen rational rates separate every triple nonadaptively. All four can be chosen in any given open interval of positive rates. The following finite selection argument avoids exact transcendental settings.

For each ordered pair of sizes i,j≤H form the bivariate polynomial P(c,d) by clearing denominators of the equality of the first-two odds ratios. It is nonzero by nonconstancy in the initial construction. On the admissible quadrant c,d≥1 no denominator vanishes. Form B(c,d,t) by comparing R_i(t;c)/R_i(s₁;c) with R_j(t;d)/R_j(s₁;d) and clearing denominators. Its t-degree is at most i+j−1. Remove from P all irreducible factors dividing every t-coefficient of B. Any removed locus in the quadrant has identical normalized curves and therefore identical size and drift by the pole and moment identities. For each remaining factor there are at most i+j−1 constants t at which it divides B(·,·,t), by passage to the fraction field modulo that factor. Avoid their finite union for the third rate. Then the reduced P and specialized B are coprime for each size pair and have only finitely many common points. To see finiteness, the Euclidean algorithm over ℚ(c) with denominators cleared gives a nonzero polynomial in c vanishing at common points. Interchanging c,d gives the other coordinate bound. For each surviving admissible distinct pair avoid the finitely many roots of its nonzero B in selecting the fourth rate. Infinite rational choices remain at each step. This yields an exact finite-cap design alongside the adaptive three-reading theorem.

## The open three-rate question

An attempted collision argument matched the first two rates and compared a third as c varied. Its continuity step fails. For s₂>s₁, x=log[s₂R_N(s₂)/(s₁R_N(s₁))] tends to zero as c→∞ for fixed N. At fixed c and N→∞ the resolvent tends to 1/√((s+c)²−1) by the Chebyshev expression, so the limiting x increases strictly in c, since y/(y²−1) decreases for y>1. These two regimes can occupy different branches of the ratio equation. Matching them without controlling the branch does not establish a collision. Whether three fixed rates suffice without a size ceiling remains open here.

## Worked example

For sizes three and four the first two odds readings leave at most 4+6=10 candidate triples. For rational initial rates the third menu may therefore use 1+4·45=181 distinct positive rationals outside those two settings. A single preset triple also works, for instance ε=(10^30·4^40)^(−12), 10 and 20. This last bound is conservative and requires exact odds. The next calculation makes the cost of bounded measurement error precise when the drift is calibrated.

## Calibrated drift and bounded errors

Here R_N(q) denotes the adjusted response sinh(q) times the free diagonal at physical rate s.

## §1. Two readings recover circumference with an uncalibrated trap

Take continuous rates exp(±b)/2, known b≥0, unknown k>0 at zero. Start there, draw an independent exponential observation time with rate cosh q−cosh b, q>b. Measure survival S. Choose units in which the geometric mean jump rate is ½. The allowed error ε here is absolute in **log odds**, hence multiplicative in death-to-survival odds, independently bounded in each reading. This models bounded calibration error. Sampling design must separately supply the required precision.

From the diagonal resolvent above, the adjusted reading is

    Z(q)=log[(1/S−1)sinh q]=log k+log R_N(q),
    R_N(q)=sinh(Nq)/(cosh(Nq)−cosh(Nb)).

Indeed the Laplace transform of the absorption density is kG/(1+kG), which is the probability of death before the exponential readout. With zero bias, R_N=coth(Nq/2). Thus exp(Z(2q)−Z(q))=cosh(Nq)/(1+cosh(Nq)). This gives an explicit inverse for N, then k. The symmetry b↔−b cannot be resolved from survival alone.

## §2. Sharp adaptive impossibility boundary

Allow any number of probes in the band l≤q≤h with b<l<h, including adaptive choices. Candidate sizes are integers n,…,M+1 with n≥3. Write

    F_j=log R_j(l)−log R_j(h),     G_j=F_j−F_{j+1}.

Every size is identifiable uniformly over k>0 **if and only if** ε<min_{n≤j≤M} G_j/4. Two endpoint readings attain the optimum. One reading cannot identify size, because for any candidate k can be chosen to match it.

For i<j the function log(R_i/R_j) decreases strictly in q. To see this write cosh(Nq)−cosh(Nb)=2 sinh(N(q−b)/2)sinh(N(q+b)/2). The negative derivative is

    H(q)−[H((q−b)/2)+H((q+b)/2)]/2,    H(x)=j coth(jx)−i coth(ix).

It is positive since H increases, by decrease of x/sinh x. Endpoint differencing removes log k with error ≤2ε. Hence G_j>0 and adjacent pairs set the minimum separation. For necessity take a minimizing pair. Shift the two log trap strengths relative to one another so the maximum and minimum of their reading differences are opposite. Now their curves differ everywhere by ≤G_j/2. The pointwise midpoint can answer **every** query for either source at error G_j/4, even along an adaptive transcript. In the unlimited-band limit l↓b,h→∞ the supremal radius is log(1+1/M)/4, from the limiting ratio (j+1)/j at the low end.

## §3. A pair constrained to q and 2q

For b=0 let f(x)=log(cosh x/(1+cosh x)). The gap is G_j=f((j+1)q)−f(jq). Since f'=tanh(x/2)/cosh x has strictly concave log, the integrals over sliding intervals of fixed width first rise then fall. Explicitly the derivative with respect to the left endpoint has sign f'(x+q)/f'(x)−1, which decreases through zero in sign. Thus only j=n and M can limit tolerance. In q each gap has a unique maximum since x f''/f'=x/sinh x−x tanh x decreases strictly, so f'((j+1)q)/f'(jq) decreases from (j+1)/j to zero. At an intersection where G_n increases and G_M decreases, the lower envelope has its unique global maximum.

For fixed n and large M this happens with

    Mq ~ W₀(8M/(2n+1)),     ε_opt ~ (2n+1)q²/16,

where W₀ solves W exp W equal to its argument. In the range (log M)/2≤Mq≤2 log M, the short gap is (2n+1)q²/4 times 1+o(1), the long gap 2q exp(−Mq) times 1+o(1), uniformly by the derivative formula. The short gap increases there while the long decreases by the elasticity bound above. Opposite order at the endpoints gives the intersection and the stated balance. This quantifies the loss from constraining the two settings.

§4. Interval bisection brackets equality of exponentiated gaps with 160 trits and 32 decimal root digits and checks both derivative signs. For sizes 6,…,243 the optimal q is in [0.01509799809270827974,0.01509799809270827975], allowing log-odds error strictly below 0.0001841668513750566729. The slower mean is about 8773.705 time units. The unrestricted supremum is about 0.0010309293. The other evaluated maxima cover size caps 27,2187,100001,10000000001.

## §5. Which end of the size range limits precision?

Take l=b+a/M and h²=l²+c/M with fixed a,c>0. Suppose b→0 and Mb→B∈[0,∞]. Then the optimal tolerance radius times 4M tends to

    min{ (2n+1)c/12,  φ(a)+φ(a+2B)−φ(2a+2B) },   φ(s)=s/(exp s−1), φ(∞)=0.

For fixed b>0 instead, put d=a+c/(2b). The two entries in the minimum become

    (d−a)[(n+1)coth((n+1)b)−n coth(nb)]/2,    φ(a)−φ(d).

Thus measuring for times of order M² and M suffices for order 1/M resolution at zero drift. At fixed nonzero drift both means are of order M. These statements refer to log-odds errors and exponential observation times.

**Derivation.** For fixed j and vanishing drift expand log(sinh x/x)=x²/6+O(x⁴) in the factorization of §2. After removing terms independent of j and q-only differences, the first mixed term is j²(q²−b²)/12. The derivative of the remainder is O_j(q³) uniformly for b≤q, so M G_j→(2j+1)c/12. At fixed positive drift the continuous limit H(0)=0 in §2 gives the first displayed fixed-b entry with j in place of n. Both limits increase with j by strict convexity of x coth x.

For j/M→θ∈(0,1], integrate −∂_j log R_j across the unit interval. Its exact expression is

    (q−b)/expm1(j(q−b))+(q+b)/expm1(j(q+b))−2q/expm1(2jq).

For b→0 the h terms vanish after multiplication by M since M(h−b)→∞. At l this gives the second entry with φ(s) replaced by s/expm1(θs). For fixed b only the first term survives at either endpoint. These functions decrease strictly in θ because the absolute θ derivative [s/(2 sinh(θs/2))]² decreases in s. Thus the limiting large-size minimum occurs at θ=1.

For j→∞ with j/M→0, use §2 with i=j and upper index j+1. Here H(x)=∫_j^(j+1) F'(tx)dt with F(x)=x coth x. For fixed b, H(q),H((q+b)/2) tend uniformly to one, H((q−b)/2) to zero, giving (d−a)/2 after integration and scaling. This exceeds the fixed-n limit. For vanishing b and j(q−b)≤1 the integrand in §2 is at least a positive constant times min(jq,1). Indeed discard half the positive difference involving (q+b)/2, and in the other half use F'(tx) increasing from zero to one with positive slope on bounded intervals, comparing arguments tq and t(q−b)/2≤min(tq/2,1). If h≤b+1/j integrate this bound over the band, using min(jq,1)≥q min(j,1/h). Multiplication by M then gives divergence. Otherwise use b+1/(2j)≤q≤b+1/j, eventually inside the band, to get order at least M/j. The three subsequence cases exhaust possible minimizing indices.

## §6 and §7. Stable finite checks

§6. Direct exponentiation for b=1/10 and M=10^10 produces enormous intermediates. The following expression has bounded factors.

§7. At 130 trits the identity

    R_N(q)=(1−exp(−2Nq))/[(1−exp(−N(q−b)))(1−exp(−N(q+b)))]

uses only negative exponents. Beyond argument 200 the bound [0,3^−130] includes the exponential. Scans use n=6,a=1 and c=1/2 or 1, b=0,1/M,1/10. At M=100,1000 all adjacent gaps were checked. For larger M=10^4,10^6,10^10 only the two ends were computed. At M=10^10 and c=1/2 the two scaled gaps are about (0.541667,0.850918) for zero drift, (0.541667,0.664534) for b=1/M, and (0.512748,0.472995) for b=1/10. The limiting sensor constraint changes ends. This is the finite check of the preceding asymptotic prediction.

## §8. Two settings and two pairs suffice at every size

The asymptotic end competition in §5 has an exact counterpart. **For every b≥0, every b<l<h and every size range in §2, the sharp radius is min(G_n,G_M)/4.** Thus even a range of billions of unknown sizes needs just four evaluations of the endpoint statistic F_j. §7's large-range endpoint checks now give the global tolerance without an interior scan.

Extend F_j to F(x) on positive real sizes. Put K(t)=(t/(2 sinh(t/2)))² and define

    w(s)=1_[l−b,h−b](s)+1_[l+b,h+b](s)−1_[2l,2h](s).

Twice differentiating log R_x in x by its hyperbolic factorization gives

    x² (−F''(x)) = x ∫ w(s) K'(xs) ds.

Both positive intervals begin at or before 2l and end before 2h. Thus w is nonnegative before 2l and nonincreasing thereafter until 2h. It has one change from positive to negative ignoring zeros. By §9, for x₂>x₁ the ratio (−K'(x₂s))/(−K'(x₁s)) strictly decreases in s. So once the integral against −K' is nonnegative it stays strictly positive, by comparing this ratio with its value at the sign change. Near x=0, −F''(x)→(h²−l²)/6>0. For large x the smallest argument (l−b)x dominates the exponential tails and −F'' is negative. Hence −F' first increases then decreases, strictly. Its integral over [j,j+1] is G_j and is likewise unimodal. The sliding integral derivative compares the values at its right and left ends and decreases through zero while the ends straddle the peak. This gives the claimed minimum, with ties permitted at the ends.

### §9. A self-contained kernel argument

For positive f write E_f(u)=u f'(u)/f(u). Put g(u)=u coth u−1. Then E_g has strictly negative derivative on (0,∞). Indeed g=u²/3−u⁴/45+O(u⁶), so this holds near zero. Suppose a first zero of that derivative occurs at a>0. Since g''=2g/sinh²u, E_{g''}=E_g−2u coth u is strictly decreasing through a. Integration from zero preserves a strictly negative elasticity derivative in this case. To see this for H(u)=∫₀ᵘf, integration by parts with lim_{v↓0} v f(v)=0 gives E_H=1+∫₀ᵘ E_f f/H(u) (the integral is divided by H(u)). Equivalently E_H'(u) = [f(u)/H(u)] [E_f(u) − (E_H(u)−1)]. This is strictly negative for decreasing E_f. Apply successively to g'' and g', using g(0)=g'(0)=0 and positivity on the open interval. This contradicts the putative zero at a.

Finally E_K(t)=−2g(t/2), and −K'=2K g(t/2)/t. Its elasticity is strictly decreasing as the sum E_K+E_g(t/2)−1. Differentiating the log ratio in §8 with respect to log s now gives its strict sign.

## A broader alternative class

Consider responses a+∑ w_j/(y+λ_j) with a≥0, w_j>0 and λ_j≥0. For distinct y_i>0, i=1,…,m, write D(z)=∏(z+y_i) and

    W_P(v)=Σ_i P(−y_i)v_i/D′(−y_i),   deg P≤m−1.

Partial fractions of P/D express W_P on a response as ∑ w_j P(λ_j)/D(λ_j) plus a times the coefficient of z^(m−1) in P. For errors e_i in absolute value, E(P)=Σ_i |P(−y_i)|e_i/|D′(−y_i)| bounds the propagated error. A polynomial nonnegative on the positive half-line with nonnegative leading term therefore gives a direct one-sided test.

### Drift as the negative index of a measured Hankel matrix

For the N-site ring, N≥3, jumps exp(±b)/2, b≥0, trap k>0 and start at zero, take ordinary death odds at 2H−1 distinct positive exponential rates y_i, H≥N. Form the real symmetric H-square matrix A_ij=W_(z^(i+j))(odds), i,j=0,…,H−1. At b=0 it is positive semidefinite of rank floor(N/2)+1. At every b>0 its inertia (positive, negative, zero) is

    (N−floor((N−1)/2), floor((N−1)/2), H−N).

Thus a single fixed design detects drift and reads off N at nonzero drift without fitting b or k. This uses more settings than the adaptive three-readout protocol and yields a direct signature against the entire positive response class.

Indeed diagonalizing the circulant free generator and using rank-one killing gives odds (k/N)Σ_j 1/(y+λ_j), λ_j=cosh b−cosh(b+2πij/N). The partial fraction identity holds algebraically at these complex nodes too. Real poles at λ=0 and, for even N, 2cosh b contribute positive squares. Each nonreal conjugate pair contributes 2 Re(α p(λ)²) with α=k/(ND(λ)) nonzero, a real plane of signature (+,−) since its determinant is −4|α|². For b>0 all nodes are distinct and real polynomial interpolation realizes arbitrary conjugate-compatible values, giving the inertia. At b=0 equal cosines merge and all weights are positive. For uncertain data r, a real p with W_(p²)(r)+E(p²)<0 excludes every positive response even allowing an added nonnegative background, by the partial fraction identity.

### Five odds readings expose a three-site drift

For N=H=3, k=1, rates 1 through 5, the ordinary odds are (4u²−1)/(4u³−3u−4c³+3c), u=y+c, c=cosh b. The native characteristic polynomials of the measured matrix at c=1 and 5/4 have ascending coefficients respectively (0,1/103950,−1037/154440,1) and (672/449767964945,138293105/11334152716614,−449930771/57930757560,1). Symmetry and the signs give two positive roots in both cases, with the third moving from zero to negative. For p=z(z−3/2), W_(p²) at c=5/4 is −321156/1126431397, with uniform error amplification 536/3. Consequently any positive response differs from the exact drift readings in sup norm by at least (321156/1126431397)·3/536. This gives an explicit observable gap.

### The weak-drift noise scale

At fixed N,H≥N (N≥3), k>0 and fixed distinct positive rates as above, the sup distance of the odds vector to nonnegative-background positive rational responses with poles λ≥0 is Θ(b²) as b→0. Thus a precision budget can be related directly to drift even if no particular reversible competitor is specified. The zero-drift response gives the upper bound by analyticity and symmetry under reversing b.

For the lower bound set p(z)=∏_a(z−a) over the distinct zero-drift nodes a=1−cos(2πj/N). Its degree floor(N/2)+1 is at most N−1. Each λ_j(b)=a−i b sin(2πj/N)+O(b²), so

    W_(p²) = −(k/N)b² Σ_j sin²(2πj/N) p′(a_j)²/D(a_j) + O(b⁴).

Odd powers vanish by conjugate pairing and the sum is strictly positive. Every positive response gives nonnegative W_(p²). Dividing the negative magnitude by Σ p(−y_i)²/|D′(−y_i)| gives the desired separation. This argument actually needs only 2 floor(N/2)+3 readings, since the test uses that many coefficients. It supplies a one-sided witness for small drift at known N.

### Sharp sample count and leading constant for small drift

Take known N with r=floor(N/2)+1. For any fixed 2r distinct positive rates the distance from the ring odds to positive responses (λ≥0, optional nonnegative background) in sup norm is −W_P(odds)/C + O(b⁴) as b→0, where

    P(z)=z∏_(a>0)(z−a)²,   C=Σ_i |P(−y_i)/D′(−y_i)|.

Here a ranges over distinct nonzero zero-drift nodes. This quantity has leading term (k/N)b² Σ_(j:a_j>0) a_j sin²(2πj/N) ∏_(a>0,a≠a_j)(a_j−a)² / (D(a_j) C).  With ≤2r−1 fixed rates the weakly drifting odds themselves have a positive finite realization for sufficiently small b. This is a detection boundary against unrestricted positive responses, a different question from fitting the ring parameters.

The sign test follows as before since the zero node stays fixed. To analyze sharpness, use the zero-drift r-pole model with pole zero fixed, r positive residues, r−1 movable positive nodes, and background zero. The 2r−1 derivative columns on any 2r−1 loads are independent by clearing z∏_(a>0)(z+a)² in the load variable z and counting roots. Thus on fewer readings interpolate exactly by padding to 2r−1. On 2r readings the image is locally a smooth hypersurface, with normal vector w_i=P(−y_i)/D′(−y_i) because P annihilates the residues and has double zeros at the movable nodes. Adding the direction sign w gives an invertible full derivative. By the implicit function theorem one can fit the drifting vector plus τ sign w, where τ=O(b²) by symmetry. Applying W_P, the fitted side is O(b⁴) since each movable node displaced by O(b²) enters quadratically. Hence τ=−W_P(odds)/C+O(b⁴), matching the lower bound to leading order.

### Exact distance from a shifted pencil

The fixed polynomial above gives the leading term. For the exact small-b distance use f of degree ≤r−1 and the smallest generalized eigenvalue

    μ = min W_(zf²)(odds) / Σ_i y_i f(−y_i)²/|D′(−y_i)|,

over nonzero f. Then distance equals −μ. For the fitted parameters above take f as the monic product over their r−1 movable poles. Its squared test with factor z vanishes on the fit and has the same alternating coefficient signs as w. Hence its quotient on the data equals −τ. Every other quotient is ≥−τ by positivity of the fit. The denominator is positive definite by the node count. This also certifies exact optimality among all positive responses. Any equally good fit must saturate every coordinate and be supported on the same zeros, with zero background by the leading coefficient. This resolves the distinction between optimizing with the original nodes and optimizing after their displacement.

## A discrete-time companion

## §10. Five ticks identify a hidden biased walk, four can fail

Now allow unknown positive jump probabilities U,V,W summing to one for +1,−1,0. Start at zero on an unknown ring N≥6. On each arrival at zero, including a hold, kill with unknown probability p in (0,1). Observe exact survival fractions S_n beginning with S_0=1. **Five ticks suffice to recover p,W and the unordered pair {U,V}.** This is sharp even with a known large ring. Only reflection remains in the local parameters.

Let R_j be the free probability of return at tick j and f_j=pR_j for j≥1. With a common modulation factor c_i at tick i (0≤c_i p≤1), expand the survival product over visited trap times. Independence of increments gives

    S_n = 1 + Σ_{0<i₁<…<i_k≤n, k≥1} (−1)^k ∏_{j=1}^k c_{i_j} f_{i_j−i_{j−1}},    i₀=0.

Consequently no such modulation, even chosen adaptively from preceding exact survival readings, distinguishes systems with identical f through n. Conversely with c_i=1 the only new term is −f_n, so ordinary readings recover f recursively.

Before wrapping, R_j is the constant coefficient of (W+Uz+V/z)^j. Set A=f₁=pW, B=f₂/A=W+2UV/W, x=W/B. Then 0<x<1 and UV=W(B−W)/2. Expanding the next three coefficients gives

    f₃/(AB²) = 3x−2x²,
    f₄/(AB³) = (−7x³+6x²+3x)/2,
    f₅/(AB⁴) = (−3x⁴−10x³+15x²)/2.

Distinct candidates x,y agreeing through tick three must sum to 3/2. Dividing the fourth difference by x−y gives 7xy/2−15/8. Thus the only possible four-tick alias is xy=15/28 or x,y=(3±√(3/7))/4. The fifth divided difference there equals 3/112. Hence select the unique feasible x, recover W=Bx, p=A/W and solve for U,V from their product and sum 1−W. Reflection gives identical data forever. If starts at 0,+1,−1 are available, three first-tick losses instead give pW,pV,pU. Their sum gives p and fixes both directions.

## §11. A realizable ambiguity

Take B=1/2, A=1/8 with both exceptional roots. In both cases 1/4<W<1/2, so p is admissible and 4UV=2W(1/2−W)≤1/8<(1−W)². Both roots for the jump probabilities are positive. On nine sites the two survival fractions agree exactly through four. At five the smaller-W survival exceeds the other by

    (3/112) A B⁴ √(3/7)/2 ∈ [0.0000684975241393670281,0.0000684975241393670282].

This number was predicted from coefficients before running the direct transition check. With each reading uncertain by an absolute radius less than half this gap the fifth intervals are disjoint for this pair. For statistical sampling the required sample size depends on the sampling law.

## §12. When the circumference becomes visible

After local recovery, predict the infinite line survival sequence. All rings agree with it through tick N−1 and at tick N survival falls below it by exactly p(U^N+V^N). Only the two straight windings can add new returns and only the singleton term uses f_N. Thus the first departure identifies N, while any shorter prefix is shared with every larger ring. In the example the two 27-site minus nine-site survival gaps at tick nine start 0.00082006666 and 0.01026550548, a substantial difference despite the identical early observations.

This independent check propagates populations directly at 180 trits using balanced summation, for both signs with U≥V and N=9,27. It prints input and survival bounds and signed differences. All inputs are exact algebraic values enclosed outward. Exact coincidence follows from the coefficient argument.


---

# The particle cost of learning ring size

Sean Brady  
26 December 2026

## Abstract

Each particle gives one survival bit. We establish the minimax particle cost for an uncertain trap, a sharp jump in observation scale as calibration improves and the limiting risk for adaptive and preselected observation times. With a factor-two uncertainty and weak trapping, preselection costs 6.17–6.30 percent more particles. The optimal limiting preselected distribution has infinitely many isolated rates and a tail of order 1/X. Explicit finite weights give both sides of the numerical bound.

## Size and killing in one binary experiment

**Choosing the observation time after a pilot measurement saves particles.** In the weak-trap regime below, even the best schedule fixed in advance requires **6.17% to 6.30% more particles** for the same limiting chance of identifying the circumference. The calculation also gives a practical rule for the main observation time and a way to tell when feedback stops helping.

Start each particle at the only trap on a ring. It jumps left and right at rate 1/2 in each direction and can disappear at rate k while at the trap. The size is any integer from 3 through M+1. The trap strength is constant across trials and known only within [K,2K]. For each fresh particle choose a rate, draw an independent exponential observation time, and keep just one bit indicating whether it survived. Only the rate and bit enter the decoder. Take M large with d=KM tending to zero. Costs count particles. The time unit is the reciprocal of the total jump rate.

The main setting after a pilot is q≈3.7579518667 divided by the estimated circumference. The exponential rate is cosh q−1. For a large ring of size N this means an average wait of about 0.142 N² time units. The pilot measures an approximate size and a combination of size and trap strength. The main reading distinguishes neighboring sizes. §15 gives the complete procedure, including how to handle sizes much smaller than the upper bound.

### Worked decision

For n independent particles with nd/M² tending to B, the best worst-case error tends to 2Φ(−√(BC)/2), where Φ is the standard normal distribution function. The constants below come from a direct rate optimization and a separate pair of finite lists enclosing the best passive design over every positive rate. Passive here includes randomized schedules independent of the observed bits.

| Schedule | C | limiting error at B=64 |
|---|---:|---:|
| Pilot followed by a tuned rate | 0.189561061597… | 0.08158819… |
| Best preselected rates | [0.17833911,0.17854262] | [0.09099502,0.09117946] |

For bounded deterministic error in log odds the two band endpoints are optimal, as derived in *Three survival readings identify a ring with unknown drift*. If a sensor supplies individual survival bits, precise odds near zero or one cost particles. With a factor-two trap uncertainty the adaptive advantage above follows. With much tighter calibration a second transition appears, and preselected rates attain the adaptive limit (§5 to §11).

The 120-trit normal integral uses the series in §12. Evaluating separately at the two endpoints by monotonicity sharpens direct interval propagation. At B=9 the corresponding errors are 0.51370525 and between 0.52620185 and 0.52643771. All these are enclosures of limiting predictions. Finite binomial checks on two specified sources appear in §12.

[Controlled Sensing for Multihypothesis Testing](https://arxiv.org/abs/1205.0858) studies controlled tests at fixed sample sizes and sequentially, including optimal binary error exponents. §9 and §13 address a growing set of ring sizes with a common unknown nuisance parameter and a nonvanishing limiting error. Their constants come from the specific survival law derived below.

## Observation law

Put s=cosh q−1. On the free infinite line the Laplace transform of the probability of being at site j is exp(−q|j|)/sinh q, by solving the second-order recurrence with a unit source at zero. Summing over multiples of N yields the ring diagonal G=coth(Nq/2)/sinh q. A rank-one killing term changes the diagonal to G/(1+kG). Multiplying by k gives the probability of death by the exponential observation time. Thus the odds are kG. We use one bit per independent particle.

## §1. Counting individual particles changes the optimal trap

Under a concrete sampling model the best trap is neither very strong nor very weak. For an unknown ring size between 3 and M+1 with M≥6, jump rates 1/2 in each direction, trap at the start and unknown killing rate k∈[K,2K], the minimax particle budget for exact size recovery with error probability ≤α, 0<α≤1/4, is

    Θ((K M³ + M/K) log(1/α)).

Each fresh particle yields just one bit, alive at an independent exponential readout of chosen rate cosh q−1 or dead by then. The observer records only the rate and the binary outcome. The budget counts independent particles, with no charge for elapsed time. Even adaptive rate selection cannot improve the order. In particular a trap calibrated to within a factor two should be made of order 1/M in these time units, giving order M² particles at fixed confidence. For a fully calibrated weak trap the cost remains of order M² even below that scale.

More precisely, allow k∈[K,K exp η], 0≤η≤log 2, and define

    d=KM,   λ=max(0,1−η/log(1+1/M)).

Then the budget up to universal constants is

    M² log(1/α) × { d                    for d≥1,
                    1/(d+λ²)            for d≤1. }

The formulas agree up to a factor two at one. A calibration error of order one part in M can therefore change the weak-trap cost by an arbitrarily large factor. The threshold width in λ is of order √d. These estimates give the order of the finite-sample cost.

### §2. Adaptive lower bounds

The death log odds for query q>0 are

    z_j=log k+log coth(jq/2)−log sinh q.

An independent Bernoulli readout with log odds z has variance V=exp z/(1+exp z)². Changing z by |Δz|≤2 costs at most exp(2)V(Δz)²/2 in relative entropy by Taylor expansion of log(1+exp z), since |d log V/dz|≤1. Throughout this section constants in inequalities marked ≲ or ≳ are universal.

Compare j=M with j=M+1 and put x=Mq. At common k=K the absolute log-odds change is ∫_M^(M+1) q/sinh(tq) dt ≤ x/(M sinh x). For d≥1, V≤sinh q/K≤sinh x/d by convexity. Thus any reading costs at most a constant times 1/(dM²) in relative entropy, since x²/sinh x is bounded.

For d≤1 choose the larger ring's k to be K exp(min(η,log(1+1/M))). Now the change has magnitude at most a constant times

    [λ+min(x²,1)]/M,

by subtracting the integral from ∫ dt/t and using 1−v/sinh v ≤ min(v²,1). Also V≤min(1,K coth(x/2)/sinh q)≲min(1,d(1+1/x)/x). Thus every query costs at most a constant times (λ²+d)/M². In particular the uncalibrated case cancels the leading low-frequency distinction by choosing k proportional to size.

For completeness, sum the conditional entropy costs over readouts by factoring the likelihood ratio along the transcript. Conditioning on the same recorded past selects the same query rule in both experiments, including randomized choices. A decision with error ≤α in each must have transcript divergence at least (1−2α)log((1−α)/α) by grouping outcomes by the decision on the smaller size and applying the log-sum inequality. This is bounded below by a universal multiple of log(1/α). The lower bounds follow.

### §3. Achievable sampling schedules

Use the angle θ=arcsin √p for death probability p. Its derivative in log odds is √V/2. A log-odds difference of magnitude at least a≤1 therefore separates angles by at least exp(−1/2) a√V/2, by integrating only the first a units from the true value. An empirical angle from R independent bits has probability ≤2 exp(−R u²) of error ≥u. Indeed the two binomial Chernoff bounds follow by minimizing the exponential moment (1−p+p exp t)^R at the corresponding empirical fractions. The Bernoulli relative entropy is ≥−2 log cos(angle difference) by Jensen applied to the square-root likelihood ratio, hence at least the squared angle difference.

Take dyadic size scales s=2,4,8,… up through the largest power of two at most M+1. For true size j∈[s,2s] query q=1/s,2/s. The log-odds difference between settings, adjusted by known log sinh terms, is f(j/s), f(x)=log(cosh x/(1+cosh x)). Every different integer size changes this by at least c/s for an absolute c>0. Use monotonicity and the positive minimum of f' on [1/2,5/2] for the nearest neighbors. Thus at least one log odds differs by c/(2s) regardless of the other trap strength. At the true size both variances are bounded below by a constant times min(Ks,1/(Ks)), since coth is bounded on these arguments and sinh q is comparable with q. Consequently

    R_s = ceil(C₀(s/K+Ks³) log(C₁ M/(αs)))

particles per setting suffice for large universal constants. Specifically assign each setting a confidence radius in angle from the preceding bound with failure allocation proportional to αs/M. Accept a size if some admissible k matches every angle within its respective radius. With probability ≥1−α the true pair is feasible, and at the true dyadic scale the angle separation excludes every wrong size by the triangle inequality. Summing the geometric budgets including the logarithms yields §1 when d≥1 or λ²≤d.

For λ²>d with d<1 a single setting q=√d/(4M) suffices. Neighboring sizes j,j+1 have possible log-odds intervals separated by at least

    [1−(M+1)²q²] log(1+1/j)−η ≥ (λ/2)log(1+1/j),

since (M+1)²q²≤d/8 and d<λ². The possible intervals thus remain ordered. At size j, death odds are comparable to M/j and V≳j/M. Nearest-interval decoding in angle has margin ≳λ/√(Mj)≳λ/M. The angle bound gives the remaining upper estimate.

### §4. How many distinct rates are necessary?

In the weak uncalibrated case d≤1, η=log 2, at fixed confidence, **Θ(log log M) different settings** are necessary and sufficient to achieve order M/K particles with a fixed menu of rates. With externally supplied precision, two extreme settings suffice in the bounded-error model. Here the same error in log odds has a cost determined by the probability being measured.

For necessity repeat the lower-bound comparison at neighboring j,j+1 with k=K,K(1+1/j). The argument with x=jq bounds each divergence by

    constant × (K/j) min(x²,1/x).

If at most C₀ M/K particles are used, some permitted setting must give divergence at least c K/M, with c depending only on the budget constant and confidence. Thus writing u=log(M/j), v=log(Mq), the menu must hit [u/2−O(1),2u+O(1)]. Choose u values from a sufficiently large fixed constant up to (log M)/2 in geometric progression of ratio five, rounding j to the nearest integer. These intervals are disjoint and their count has order log log M. This applies even to adaptive selection from a fixed menu.

For sufficiency use a baseline q₀=1/M. Add q_v=exp(v)/M for v=1,(3/2),(3/2)²,… capped at log M with the final cap included. The first setting covers −log(1+1/M)≤u≤1.2. Each further setting covers 0.8v≤u≤1.2v, with no gaps. Compare adjusted log odds at q₀ and q_v. The derivative magnitude of the difference at real size t is

    [J(t/M)−J(tq_v)]/t,      J(x)=x/sinh x.

For t within one step of j≥3, this is ≳min((jq_v)²,1)/j. Indeed tq_v≥e t/M, t/M≤2, and J strictly decreases, with 1−J(x)~x²/6. If tq_v≥1 use J(2)>0 for large arguments and compactness on the intermediate region. Thus the same lower bound holds on the separation from any other integer size by monotonicity.

At q≤1 the death odds at size j are comparable to K(1+1/(jq))/q. The inverse variances at the two settings are therefore ≲1+d exp u+exp(v)/d, using the largest odds at q₀ and smallest at q_v. As in §3 the required sample count for this pair, before the log confidence factor, is bounded by a constant times

    j² max(1,exp(4(u−v))) [1+d exp u+exp(v)/d].

Divide by M/K=M²/d. The result is ≲exp(−0.4v) in the specified interval. When u≤v the largest exponent is v−2u or −u, and when u≥v it is 3u−4v or 2u−3v. The first setting costs only a constant multiple. Allocate failure probabilities proportional to α exp(−0.2v) and use independent baseline samples for each pair. The sum including the confidence factors is O((M/K)log(1/α)), as required.

## §5. A jump between two optimal observation scales

Use the particle model of §1. In the joint limit M→∞, d=KM→0 set η=(1−c√d)log(1+1/M) with fixed c≥0. A nonadaptive design allocates fractions of its particles to query values q. For two candidate sources define the squared chord

    H² = (√p−√p')²+(√(1−p)−√(1−p'))²

of their death probabilities at a setting. This is twice the squared Hellinger distance in the convention Hellinger squared = one minus affinity. Average the chord squared over settings, then minimize over **all different sizes and all allowed k,k'**. The supremum of this minimum over designs, multiplied by 4M²/d, tends to

    max{ c²/4, F(x⋆) },     F(x)=coth(x/2)(1−x/sinh x)²/x.

The unique maximizer x⋆>0 solves x²(2 cosh x+1)−2x sinh x−sinh²x=0. The switching value is c⋆=2√F(x⋆)≈0.8707722127. For c≥c⋆ use q=√(2d)/M alone. For c<c⋆ use q=x⋆/M with fraction 1−√d, and the slow q=√(2d)/M for the remaining √d fraction. The corresponding mean times are asymptotic to M²/d and 2M²/x⋆². This optimizes a specified separation criterion. For independent readings affinities multiply, so the mean squared chord gives the leading per-particle negative log affinity up to a factor two for close alternatives. The finite-confidence error estimates are §1.

### §6. Why no observation rate can beat the limit

Use the pair (M,K),(M+1,K exp η). The log-odds change is exactly

    log(1+1/M) [1−c√d−R],    R=average of J(tq) on M≤t≤M+1 under normalized dt/t,

where J(x)=x/sinh x. Uniformly, the chord is the angle difference times 1+O(M^−2), and the angle difference in magnitude is √V times the absolute log-odds change divided by two, up to relative O(1/M), by the bounded log derivative of variance. Thus the scaled squared chord is (1+o(1))V(1−c√d−R)²/d. Consider any sequence of settings, x=Mq.

* At a positive finite limit of x, V/d→coth(x/2)/x and the limiting score is F(x).
* For x→∞, V/d≤coth(x/2)/x→0.
* For x→0, 1−R=O(x²), and √(V/d)(1−R)=O(x) by the same odds bound. The residual c√V is at most c/2, reached at x=√(2d) as the death odds tend to one.

These subsequence bounds limit every design average. The derivative of F has the sign of the displayed root equation by logarithmic differentiation. The coefficient of x^(2j) in that equation is [8j(j−1)−2^(2j−1)]/(2j)! for j≥2. It is positive for 2,3 and negative thereafter, with earlier coefficients zero. Dividing by x⁶ therefore gives a strictly decreasing function from positive infinity to negative infinity. This establishes uniqueness.

### §7. Why a vanishing allocation protects the full size range

At the slow setting, with i<j two sizes, both death odds at size i are comparable to M/i uniformly in allowed k. The absolute log-odds difference is at least

    (1−O(d)) log(j/i)−η,

since J(tq)=1−O(d) throughout the range. The chord is bounded below by a constant times √(i/M) times the lesser of one and the positive part of this expression, by the angle argument in §3.

Consider any pairs with bounded scaled design score. Both proposed designs allocate at least √d to the slow setting, so their slow chord must be O(d^(1/4)/M)=o(1/M). If i=o(M), the lower bound above is ≳1/√(iM), impossible. With i/M bounded away from zero the actual log-odds difference must be o(1/M), forcing j−i=1, i/M→1 and M log(k'/k)→1. Indeed the distance in log size times M is at least (j−i)M/j, while Mη→1. At these sizes V→1/4 for the slow setting. The residual difference is at least (c√d−O(d))log(1+1/M), giving the lower limit c²/4 for the slow-only design. For the mixed design, the faster setting now has V/d→coth(x⋆/2)/x⋆ and M times its signed log-odds change tends to 1−J(x⋆). Its allocation tends to one, giving F(x⋆). This establishes the full maximin value.

§8. Arithmetic with 270 trits brackets x⋆ in [3.757951866703446136,3.757951866703446137], F(x⋆) in [0.189561061597093837,0.189561061597093838], and c⋆ in [0.870772212687322348,0.870772212687322349]. For the §6 pair with d=1/M, M=10^m, m=3,6,12,18, the calculation computes both finite scores directly from square roots. At m=18 the slow and fast scores respectively start 0.047390 and 0.189561 at c⋆/2, then 0.758244 and 0.189561 at 2c⋆. At c⋆ the slow score still exceeds the fast score by about 2.55×10^−10 at m=18. The limiting tie does not impose an exact finite tie.

## §9. Exact limiting error, even with adaptive rates

The switch in §5 also governs minimax probability of naming the wrong size. With its assumptions, let the fixed sample budget satisfy n d/M²→B∈(0,∞) and put S=max(c²/4,F(x⋆)). With Φ the standard normal distribution function,

    inf over protocols sup over N,k Pr(wrong size) → Φ(−√(B S)/2).

The infimum allows randomized settings chosen after seeing previous binary outcomes. A predetermined schedule attains the limit. Equivalently for a fixed target error α∈(0,1/2), the least particle count is asymptotic to 4[Φ⁻¹(1−α)]² M²/(d S), by monotonicity and continuity. This sharp prediction and the finite bounds §1 concern independent walkers. Each yields one bit at the programmed random horizon. No times of death, individual clock values or extra trajectories enter the inference.

### §10. Adaptive lower bound by matching information

Take the adjacent endpoint hypotheses in §6, and write p for the first death probability, D for the second minus first log odds at a chosen setting. Put I=p(1−p)D² and let I_max be its supremum over positive q. By §6 and the uniform angle comparison, I_max=(S+o(1))d/M². Uniformly |D|≤2/M for large M.

Under the first source, a bit Y contributes to the log likelihood ratio of the second against the first

    D(Y−p)−I/2+O(I/M).

This is Taylor's formula for the log normalizer from §2, including probabilities close to zero and one. For this binary comparison alone, enlarge the experiment at each step with an extra independent normal reading of variance one. Its conditional means are zero and √(I_max−I) under the two respective hypotheses. The original protocol ignores these extras in choosing rates. An optimal decision in the enlarged experiment can always ignore them too, giving a lower bound on the original error.

Under the first hypothesis the centered increments D(Y−p)+√(I_max−I)Z, Z standard normal, have conditional variance exactly I_max. The sum of conditional absolute third moments is at most a constant times n(I_max/M+I_max^(3/2)), tending to zero. This gives a Gaussian limit directly. For any fixed real u the conditional characteristic function is 1−u² I_max/2 plus an error bounded by |u|³/6 times the third moment. Iterate conditional expectations, using that the leading term is deterministic and the cumulated errors vanish. Query randomization is common to the hypotheses and adds no likelihood term. The full log ratio therefore tends in distribution to Normal(−BS/2,BS), uniformly in the sense that the argument works for any sequence of policies.

The best average error under equal prior weights is half the expectation under the first source of min(1,exp(log ratio)). This bounded continuous function passes to the limit, giving Φ(−√(BS)/2) by splitting the Gaussian integral at zero. Worst-case error is at least this average even before the extra readings are removed.

### §11. A decoder attaining the bound

Use ceil(n√d) independent preliminary particles at q_s=√(2d)/M. Keep every size for which some allowed trap has predicted angle within d^(1/8)/M of the empirical angle. The probability of discarding the true size tends uniformly to zero by §3, since the concentration exponent is of order d^(−1/4). With no retained size choose arbitrarily. With one, use it.

For any two retained parameter choices of different sizes, the slow chord is o(1/M). The argument in §7 forces a single adjacent pair i,i+1 with i/M→1. Three retained sizes are impossible for all sufficiently large M, by applying the same reasoning to the outer pair. Moreover the lower-size log trap is log K+o(1/M) and the upper is log K+η+o(1/M), since their difference is (1+o(1))/M and the entire allowable interval has that length. All these conclusions are uniform by contradiction along subsequences.

Use the remaining particles independently. When c≥c⋆ take q_s. At this setting all possible lower-size log odds exceed the upper-size values for these pairs, because the gap at the closest endpoints is ≥(c√d−O(d))log(1+1/M). Test using the midpoint of the two endpoint death probabilities, at k=K for i and k=K exp η for i+1. Threshold errors are largest at these closest endpoint probabilities by stochastic ordering of the binomial. Both approach 1/2 and their distance divided by a single-particle standard deviation is ≥(c/2−o(1))√d/M.

For c<c⋆ take q_f=x⋆/M. Again use the midpoint of the same two endpoint predictions, now with the upper size giving higher death probability. All retained parameters within each size alter those probabilities by o(d/M), by the preceding trap localization and the O(d) logit derivative. The endpoint probabilities have common leading value d coth(x⋆/2)/x⋆. Their difference in single-particle standard deviations is (√F(x⋆)+o(1))√d/M by §7.

In either case the remaining sample variance of the count diverges, including on the fast branch where it is of order M². Standardizing the binomial gives a normal limit (the bounded centered summands divided by the count standard deviation vanish uniformly). Conditional on the preliminary readings and retaining the truth, the two tails at the midpoint are bounded asymptotically by Φ(−√(BS)/2). This yields the matching upper bound. In this regime the preliminary reading only resolves which neighboring comparison must be made. The second setting is determined before observing any data.

### §12. Direct binomial check

At 120 trits compare just (M,K) and (M+1,K exp η), d=1/M, n=9M³. Use every particle at the branch's main setting and take the exact likelihood threshold. The experiment here is the simple binary comparison, so no localization sample is needed. For death odds o<r the smaller-odds decision includes counts up to

    floor[n log((1+r)/(1+o))/log(r/o)].

The interval endpoints agreed on every threshold. At each odds value the calculation starts an unnormalized binomial mass at one near its mode and propagates both ways with exact successive ratios rounded outward on a 3^120 denominator grid. When the next upper ratio U/V<1 and current upper integer weight h is small, the whole remaining tail is bounded by ceil(hU/(V−U)) grid units since successive ratios decrease. Normalization outward gives the two error enclosures. Normal probabilities use the first 80 integrated exponential series terms and a first-omitted-term allowance bounded by the magnitude of the final retained numerator term for arguments <2.

| M | particles | equal-prior error c=0 | equal-prior error c=2c⋆ |
|---|---:|---:|---:|
| 10 | 9000 | 0.265393 | 0.122222 |
| 30 | 243000 | 0.259123 | 0.107705 |
| 100 | 9000000 | 0.257468 | 0.101225 |
| 300 | 243000000 | 0.257051 | 0.098605 |
| limit | | 0.256853 | 0.095749 |

The table rounds to six decimal places.

## §13. With a factor-two trap uncertainty, feedback has a sharp advantage

Stay with independent particle bits from §1 and k∈[K,2K]. Let M→∞, d=KM→0, and n d/M²→B∈(0,∞). Write F(x) as in §5 and define

    V(μ,θ)=∫ F(θx)/θ dμ(x),    C_pass=sup_μ inf_{0<θ≤1} V(μ,θ),

where μ ranges over probability distributions on positive x. Now the minimax error probabilities tend to

    adaptive rates        2Φ(−√(B F(x⋆))/2),
    preselected rates     2Φ(−√(B C_pass)/2).

Preselected includes random schedules independent of outcomes. There is a strict gap. The factor of two outside Φ compared with §9 comes from competing neighbors on both sides. Here θ is the unknown size fraction N/M, and x=Mq describes a chosen setting. The adaptive design estimates θ cheaply then places almost all observations at x=x⋆/θ. In the passive design a single distribution must serve all fractions simultaneously.

### §14. Lower bounds for multiple competing sizes

Fix θ∈(0,1] and any fixed positive integer r. Choose r consecutive sizes j,…,j+r−1 inside the range with j/M→θ and rates k_i=K(j+i)/j. Compare to i=0. The log-odds shift at size j+i is

    ∫_j^(j+i) [1−J(tq)] dt/t = i h(q)(1+O_r(1/j)),
    h(q)=[1−J(jq)]/j,    J(x)=x/sinh x.

The relative estimate is uniform because the logarithmic derivative of 1−J lies between zero and two (see §19). For V₀ the bit variance at the base source, the one-step information I=V₀ h² satisfies

    (M²/d) I = F(θ Mq)/θ + o(1)

uniformly over q. On compact positive Mq this follows by substitution into §1's odds. At either extreme the bound from §4 is a constant depending on θ times min((jq)²,1/(jq)), which vanishes. The same conclusion holds with θ=j/M, using continuity including both ends of the compactified positive axis.

The normal comparison of §10 extends to all r hypotheses at once. In the adaptive case supplement with conditional normal shifts i√(I_max−I), where I_max=sup_q I. For the preselected deterministic case leave the experiment alone. In either case let T be the total information (nI_max or the deterministic sum). Under the base source the log ratios are

    i Z − i²T/2 + o_P(1),    Z tending to Normal(0,T_limit)

along any subsequence where T has a limit. Indeed replacing each true shift by i h in the centered sum costs variance O_r(T/j²) by conditional centering. The quadratic and cubic errors sum to O_r(T/j). The third moment argument of §10 applies to the common score. At zero limiting information take the degenerate limit. The equal-prior error therefore tends to that for r unit-variance normals with means i√T_limit, namely 2(r−1)Φ(−√T_limit/2)/r by midpoint thresholds. To justify convergence of the optimal correct-decision probability, integrate the maximum likelihood ratio divided by r under the base law. Each ratio is nonnegative with expectation one and converges to a variable of expectation one. Truncating at a large constant and subtracting the truncated expectation from one gives uniform integrability. The finite maximum inherits it.

Take θ=1 in the adaptive bound, then r arbitrarily large. For passive schedules let μ_M be the expected empirical distribution of Mq. Conditional on the preselected schedule the preceding error approximation with its realized T holds uniformly, since otherwise a violating sequence would have a subsequence with convergent bounded T. Jensen's inequality for the convex decreasing function Φ(−√T/2) bounds the randomized error below by the expression at expected T. Pass to a weakly converging subsequence of μ_M on [0,∞] using compactification by x/(1+x). For every fixed θ, the expected information tends to B V(μ,θ), where endpoint atoms contribute zero. Moving such atoms to positive settings cannot reduce the information. Taking the worst θ, then arbitrarily large r, gives the passive lower bound.

### The pilot separates the nuisance parameter

Assume θ=N/M≥ε>0, d=KM→0, ξ=k/K in [1,2] and nd/M²→B>0. Slow odds at √(2d)/M approach ξ/θ while fast odds at 1/M are asymptotic to ξ d coth(θ/2). Thus their ratio divided by d tends to θ coth(θ/2), whose derivative (sinh θ−θ)/(2 sinh²(θ/2)) is positive and bounded away from zero on the compact size range. The extra n/M fast observations yield order M expected deaths. The slow logit error with n√d pilots is O_P(d^(1/4)/M). This follows from the Bernoulli variance bounded away from zero on the compact range and (n√d)^(−1/2) asymptotic to d^(1/4)/(M√B).

### §15. Attaining schedules

First fix a small constant ε>0. Use §3's dyadic angle tests only for scales containing sizes below εM, with total failure probability ε. The sum of costs is O((ε M/K+K(εM)³) log(1/ε)) by the same geometric series. On success the true parameter is feasible. If a small candidate is feasible, it must be the truth, since its own pair of settings separates it from every different size by the stated confidence radii. Otherwise restrict to θ≥ε. The initial fraction of the budget tends to zero as ε↓0.

For the remaining sizes take ceil(n√d) pilot particles at q_s=√(2d)/M and ceil(n√d)+ceil(n/M) at 1/M. Write ξ=k/K∈[1,2]. On this compact size range the slow empirical logit error is O_P(1/√(n√d))=o_P(1/M) by the angle bound, since death odds are comparable to ξ/θ. Assign a fallback value on all-identical samples, whose probability vanishes. At 1/M the death probability is comparable to d. The additional ceil(n/M) particles guarantee at least order M expected deaths even for arbitrarily small d, so relative error vanishes. The raw fast-to-slow odds ratio divided by d tends uniformly to θ coth(θ/2). The derivative (sinh θ−θ)/(2 sinh²(θ/2)) is positive and bounded away from zero on the compact range. Thus clipping to the range and inverting gives consistent estimates of θ and then ξ using the slow odds.

Use remaining particles at scaled setting x=x⋆/estimated θ for the adaptive design. For passive operation fix a finite positive mixture with weights w_a and settings x_a such that inf over ε≤θ≤1 of V is within ε from below of C_pass or better. Such finite mixtures follow by uniform continuity on this compact θ range and compactified x, approximating any nearly optimal distribution with finitely many positive representatives. The possible extra size M+1 changes limits only by continuity. Passive settings and sample counts are fixed in advance, regardless of the pilots.

For clarity, a decoder for either case follows. Subtract the observed slow log odds from each observed main log odds. The theoretical vector m(t) of such differences depends on real size t but not on k. Its derivative at true size j is componentwise

    m'_a(j)=[J(jq_s)−J(jx_a/M)]/j
            = [1−J(θx_a)+o(1)]/(Mθ).

The main empirical logits have independent asymptotically normal errors conditional on the pilots, of variance asymptotic to 1/[n_main w_a d ξ coth(θx_a/2)/x_a]. This follows by standardizing binomial counts and Taylor expanding the logit, since n_main d diverges and each positive fixed weight receives a diverging expected death count. In the adaptive case the single setting stays in a compact positive interval. The slow pilot error is negligible on this scale.

Project the observed vector onto the increasing curve m(t) with diagonal weights w_a times the pilot estimates of ξ coth(θx_a/2)/x_a, for t between εM and M+1 (use 1 for the sole allocation fraction). More explicitly, solve the scalar equation setting the weighted inner product of m'(estimated θ·M) with observed minus m(t) to zero, clipping at the endpoints. Round to the nearest admissible integer. All derivative components are positive for large M. The score for a half-step displacement is asymptotically normal after standardization, with absolute mean

    √[(n_main d/M²) ξ Σ_a w_a F(θ x_a)/θ] / 2.

This uses the derivative formula uniformly on each half-step, with pilot weights converging to the true values. Equivalently test the two half-step thresholds, omitting a nonexistent neighbor at a boundary. Uniformity follows by taking any sequence of true parameters and a subsequence with convergent θ and ξ. The adaptive sum is F(x⋆)/θ≥F(x⋆), and the passive sum is at least C_pass−ε+o(1). Add the small-screen error and let ε↓0. This gives both upper bounds. In the adaptive implementation the leading query choice depends only on the pilot estimate of size.

## §16. The particle price of preselecting the rates

A pair of short lists encloses the passive design constant over **all** positive settings and **all** real size fractions:

    0.178339116045 ≤ C_pass ≤ 0.178542619229.

The adaptive constant is F(x⋆)∈[0.189561061597093837,0.189561061597093838]. For the same fixed error probability α∈(0,1) the passive-to-adaptive particle ratio tends to F(x⋆)/C_pass by §13 and inversion of the strictly decreasing limiting error curves. Thus preselection costs between **6.17% and 6.30% more particles** in the weak factor-two regime. This compares independent binary readouts at equal particle budget. The leading wall-clock time and any operational costs of changing settings are separate objectives.

### §17. Two finite certificates and the tails

The finite witnesses are tabulated at the end of this paper. Use L=128, N₀=1536, J₀=3584 and grid ratio q=129/128. The two integer weight lists refer to 22 design atoms x_j=q^j and 22 adverse fractions θ_i=q^(−i). Normalize each list by its own sum. The weights need no optimality assumption.

The design's minimum V over all grid fractions 0≤i≤N₀ exceeds 0.178434663580. Conversely the average F(θ_i x_j)/θ_i under the adverse weights is below 0.178451562493 for every grid setting 0≤j≤J₀. Any passive design is bounded above by its average over these adverse fractions, which is at most the maximum of this last function over all x. This is direct averaging, requiring no interchange of infinities.

For the lower bound interpolate as in §19 then cover 0<θ≤t=q^(−N₀) by adding atoms x=4·2^j/t of unnormalized mass 2t/2^j for all integers j≥0. At θ∈[t/2^(j+1),t/2^j] that atom alone contributes at least 2 min_{2≤x≤4} F(x)>0.24 before normalization, by §6 and endpoint checks. Divide the whole augmented design by 1+4t. Only finitely many rates are needed for the compact interval in §15.

For the upper bound, settings x<1 give F(θx)/θ≤1/12 by 1−J(z)≤z²/6 and coth(z/2)≤3/z for 0<z≤1. The former follows by comparing the series of sinh z/z with 1/(1−z²/6). At x>q^J₀ all adverse fractions give ≤2q^(2N₀−J₀)<1/20, by coth(θx/2)≤2 there. Neither outside range affects the upper bound.

### §18. Numerical evaluation

All kernel values on the grid are built by interval arithmetic at 124 trits. For z≤150 use

    F(z)=(1+e^−z)/(1−e^−z) · (1−2z e^−z/(1−e^−(2z)))²/z.

For z>150 the same formula gives |zF(z)−1|≤10 z exp(−z)<3^−124, since z exp(−z) decreases there. The resulting integer endpoints for F(q^(j−i)) and q^i are multiplied with the witness weights using exact integers. All normalization and interpolation adjustments use rational arithmetic. The minimizing and maximizing grid indices are 668 and 178 respectively.

### §19. Between grid points

Let E denote logarithmic differentiation z d/dz. Write J=z/sinh z, g=z coth z−1, r=1−J and a=Jg/r. Then

    E log F = −J−1+2a,    EJ=−Jg,    Eg=g+1−J²,
    E² log F = Jg−2Jg²/r²+2J(g+1−J²)/r.

Here 0<a≤2 since z² cosh z+z sinh z≤2 sinh²z by the series coefficients (2j)²≤2^(2j) for j≥1. Hence |E log F|≤3. Also Jg²/r²≤16 for z≤3 since J>1/4. For z≥3 use J≤1/3, g≤z and z³/sinh z≤6, giving ≤13.5. The positive terms in E² log F total at most 10, so |E² log F|≤32. These bounds also justify the derivative estimate for 1−J in §14 because E log(1−J)=a.

For each positive weighted sum Y evaluated against log x or log(1/θ), the corresponding individual terms have absolute log slope ≤4 and absolute second log derivative ≤32, including the factor 1/θ. Thus |Y'|≤4Y and |Y''|≤48Y, where primes are now ordinary derivatives in the log variable. In an interval of width h=log q≤1/128 the linear interpolation error at any point is ≤48 exp(4h)h²Y(point)/8 by the second derivative bound and slope inequality. This is below 0.00051 Y(point). The minimum grid bound divided by 1.00051 and then by 1+4t is a global design guarantee. The maximum grid bound divided by 0.99949 gives the global adverse guarantee.

### §20 through §21. How the lists were found

§20. Dropping all unused actions after each restricted matrix game led to a cycle between one-point supports at the two size extremes through 300 iterations.

§22. Keeping all previous actions reduced the gap, but led to costly rational tableau operations.

§21. Integer approximations of the game proposed weights. A pivot with old common denominator d and pivot numerator u replaces nonpivot entries by (u X_ij−X_ib X_aj)/d and takes u as the new denominator. The certificate uses the weights from iteration 57 and checks them independently against the continuous game.

## §23. Intermediate calibration gives a finite normal decision problem

For fixed **noninteger** A>1 let η=A log(1+1/M) in §1 and keep the §13 weak limit and budget. Set r=1+floor A. Adaptive minimax error tends to the minimax error for one unit-variance normal observation with r possible means

    0, h, …, (r−1)h,     h=√(B F(x⋆)).

To see the lower bound put r sources at the top of the size range, first size j=M+2−r, with k_i=K(j+i)/j. The calibration interval contains them eventually because r−1<A. The padded normal comparison in §14 holds for any fixed prior, replacing the equal-weight maximum likelihood ratios by prior-weighted ones. Taking the supremum over priors gives the finite normal minimax value. This use of minimax follows also by separating the convex closure of achievable risk vectors from the open box of vectors strictly below a proposed worst-risk level. A separating functional has nonnegative coordinates by unboundedness of that box below, and normalization gives a prior.

For the converse use the slow preliminary confidence set from §11. Distinct retained sizes cannot be o(M) by the same chord bound with η=O(1/M). At size fraction θ>0 their maximum separation in sites is at most Aθ+o(1), since their log trap difference must equal their log size difference up to o(1/M). They lie in an integer block of length at most r. For each retained size its possible log trap values have diameter o(1/M), since the slow odds are bounded away from zero and infinity in this case. Use the smallest retained size i and place the main probe at q=x⋆/i. Select any feasible rate at each retained size. Main count distributions, centered at the prediction for i and divided by its predicted standard deviation, have unit limiting variance and mean shifts

    (j−i)√(B F(x⋆)/θ)+o(1)

at retained size j, by the log-odds difference of §14 and the o(1/M) precision of the slow anchor. Conditioning on preliminary observations makes the choices fixed. Since θ≤1 in the limit, multiply the standardized count by min(1,√(i/M)) and add an independent centered normal with the remaining variance to obtain the displayed target experiment. Use any nearly minimax decision rule for that experiment, mapping unused labels arbitrarily. Rules can be taken with finitely many interval boundaries to arbitrary accuracy, by truncating the tails and approximating the finitely many normal densities by constants on a common finite partition. Thus convergence in distribution suffices. Single retained sizes are decided immediately. This gives the adaptive upper bound. §26 to §29 treat the additional small separations at integer A≥2.

## §24. Every optimal passive distribution has infinitely many isolated settings

In the limiting problem §13 at least one optimal distribution exists. Every optimizer consists entirely of atoms. Its support has no finite accumulation point, is bounded away from zero and extends to arbitrarily large x. Here x=Mq. Finite rings use finite menus as in §4. The corresponding adverse distribution on size fraction θ is also purely atomic with only possible accumulation at zero.

Write K(θ,x)=F(θx)/θ in this section. Extend x to [0,∞] with both endpoint payoffs zero for each θ>0. The space of probability measures there is weakly compact. The infimum over θ of continuous expected payoffs is upper semicontinuous, hence attains its maximum C_pass>0. Endpoint atoms cannot occur in a maximizer because deleting and renormalizing them would improve it.

A matching adverse probability ν exists with ∫K(θ,x)dν(θ)≤C_pass at every fixed finite x. Here is a way to avoid joint continuity at the corner (0,∞). Enforce the primal constraints first only on the first n members of a dense sequence of positive fractions in (0,1]. For these finite lists, separating the compact convex set of achievable payoff vectors from the open orthant strictly above the optimal minimum gives nonnegative separating weights summing to one after normalization. Their average at every x is at most the finite optimum. The finite optima decrease to C_pass. Take a weakly convergent subsequence of primal optimizers, retain each imposed inequality by continuity, and extend by density using continuity in θ on compact positive intervals, uniform in x. For the adverse measures take a weak limit on [0,1], defining K(0,x)=0 only for fixed finite x. All fixed-x bounds persist. A separate estimate excludes loss of probability at zero.

In each finite game the optimum is bounded uniformly once the first fixed θ is imposed. Call that bound D. For 0<t≤1 take x=4/t. On t/2≤θ≤t this gives K≥0.12/t by §17. The finite adverse masses there are at most Dt/0.12, hence the mass in (0,t] is at most 2Dt/0.12 by dyadic summation. A continuous cutoff equal to one near zero then shows the weak limit has zero mass at zero. Thus both optimal measures are genuine probabilities on the required domains.

By nonnegative integration, for any optimal pair both averages equal C_pass on the opposite support. Indeed the integrated value is bounded above and below by this number, and the separate averages are continuous on their open parameter ranges. The adverse average is real analytic in positive x. The function F extends holomorphically near zero with a double zero, so dividing by θ is harmless there. The primal average is real analytic for θ>0. On compact subsets of the complex right half-plane, the integrand is bounded uniformly in x, by the same expansion at zero and exponential decay of the hyperbolic corrections for large x. These assertions follow by integrating the local complex power series or Cauchy formula. Neither average is identically C_pass. The adverse one tends to zero at x↓0, the primal one at θ→∞. Equality points are therefore isolated, including at θ=1 by extension. Bounded primal support is impossible since then the average tends to zero as θ↓0. Finite adverse support is impossible since its average would tend to zero along the unbounded primal support.

## §25. The necessary high-rate allocation is of order 1/X

For every optimal μ, μ([X,∞))=Θ(1/X). First take X≥4. On θ≥4/X and x≥2X we have F(θx)≤(3/4) F(θX). Indeed zF(z)≥(1−J(4))²>0.72 for z≥4 and zF(z)≤coth(4)<1.01 for z≥8. Replace all mass P above or at 2X by mass 3P/4 at X. Outside the protected band add §17's dyadic tail with t=4/X, total mass 16/X and payoff ≥0.24 for θ≤4/X. If P>64/X the resulting measure has total mass below one and still attains the old minimum. Normalization contradicts optimality. Hence μ([Y,∞))≤128/Y for every Y>0, using the trivial bound for small Y.

Conversely set θ=1/Y with Y≥1 and R=10000. Using F(z)≤z² for z≤1 and F(z)≤2/z for z≥R, the contributions from x≤Y/R and x≥RY are at most 256/R and 256/R², respectively. For the first inequality use ∫_{x≤Z}x²dμ≤∫₀^Z 2x μ([x,∞)) dx≤256Z. The remaining payoff is at least 0.15 by §16. Since F<1, the mass on [Y/R,RY] is at least 0.15/Y. This yields a lower tail bound by choosing Y=RX. The numerical constants here are loose analytic bounds. In particular, every optimal limiting scaled design has infinite mean x, finite moments of orders between zero and one, and at least one atom in each of these multiplicative bands.

## §26. Integer calibration endpoints split again

Continue §23 with A an integer r≥2. For M√d→0 the answer is the r-mean normal experiment, whereas for M√d→∞ it is the (r+1)-mean experiment, with the same spacing as §23. For the lower bound r means always fit. The top r+1 would need log range

    log((M+1)/(M+1−r)) = r log(1+1/M)+r(r−1)/(2M²)+O(M^−3).

When M√d diverges, clipping those proposed log rates into the allowed interval changes each by O(M^−2). Even adaptive transcript divergences from the unclipped laws are O(n/M⁴)=o(1) by §2's logit calculation, so the same lower bound for r+1 means follows by total variation. The §23 screen allows at most r+1 means.

When M√d→0 instead, allocate the fraction M√d of the budget to the preliminary screen. Its angle error is o_P(1/M²), since its sample size divided by M⁴ diverges. For example use confidence radius M^−2(M√d)^(1/4). The earlier argument first confines ambiguous pairs to size fractions away from zero, where the same error bound holds for log odds. Two sizes separated by r steps require at least the displayed log range up to O(d/M)=o(M^−2) from the slow-setting correction. They cannot both survive. The normal upper argument for r now applies unchanged. The initial comparison left the finite positive transition open. §27 to §29 below narrow this range.

## §27. Part of the integer transition closes

To describe the remaining transition, use the following notation. Write E_j(h) for the minimax error with j consecutive normal means spaced h>0 and unit variance. In §26 let M√d→τ∈(0,∞), put c₀=(r−1)/(2τ) and h=√(B F(x⋆)). Then the adaptive error limit is exactly E_{r+1}(h) whenever c₀≤c⋆. For the remaining τ there are the bounds below.

For the lower estimate use the r+1 top sizes j+i, j=M+1−r and 0≤i≤r. Write e=log((j+r)/j)−η. Choose log trap rates

    log K + log((j+i)/j) − i e/r.

They increase from log K to log K+η for large M. In the common-score argument of §14 the shift becomes i(h(q)−e/r)+O_r(h(q)/j), where h(q) there is the single-step score coefficient [1−J(jq)]/j. The accumulated centered error still vanishes because n times the supremum of V₀ h(q)² is bounded by §14. The quadratic cross error vanishes by Cauchy–Schwarz. Since j e/(r√d)→c₀ and j/M→1, §6's three regimes give supremal scaled information max(F(x⋆),c₀²/4). Gaussian supplementation and the prior argument in §23 give the lower bound

    liminf risk ≥ max{E_r(h), E_{r+1}(√(B max(F(x⋆),c₀²/4)))}.

The E_r part comes from the shorter admissible block. The upper bound E_{r+1}(h) from §23's decoder continues to hold for all τ, since at most r+1 candidates survive. This gives equality in the asserted region.

## §28. Endpoint test in the remaining interval

For every fixed 0<a<1 there is another upper bound

    limsup risk ≤ E_r(h√(1−a)) + Φ(−r c₀√(Ba)/4).

Use the o(n) preliminary localization in §11. When the retained integer span is r steps its lower size i satisfies i/M→1. The extreme candidates at the slow setting have log odds separated by at least e−O(d/M), since the smallest required log range is at the top block. Use an independent fraction a of the particles at the slow setting with a midpoint threshold between the closest endpoint probabilities to discard one extreme. If the truth is interior, neither elimination loses it. If it is extreme, variance tends to 1/4 and the standardized half-gap is at least r c₀√(Ba)/4+o(1). The remaining block, also when no elimination was needed, fits r means. Use the remaining independent particles in §23's normal decision rule. The sum bound follows.

§29. At r=2, B=9 and τ=1/20 the lower bound from the two means is at least 0.2568526235031. Taking a=1/20 gives an upper bound below 0.2626094535492. The three-mean value prevailing for τ≥1/(2c⋆) instead is at least 0.3424701646708 by the equal-prior normal error. Thus the change already occurs at finite τ. It uses the §12 integrated series at 120 trits, with arguments below four so terms decrease by the truncation point. The exact risk for 0<τ<(r−1)/(2c⋆) remains unresolved by these bounds.

## What remains open

§27 through §29 narrow the transition. The next useful question is how to divide the particle budget between slow and fast settings in the unresolved integer calibration window. The extreme candidates there can still be separated by the slow setting, while intermediate candidates require the fast one. A policy that changes rates as those candidates drop out could improve the explicit bound in §28.

§30. The passive design constant is enclosed by §16. Its exact value and the locations and weights of an optimal infinite distribution remain open. §24 and §25 restrict the search to isolated settings with a specific tail order.

## Integer witness table

The columns specify separate distributions. Normalize the two weight columns separately.

| j | Design weight | i | Adverse weight |
|---:|---:|---:|---:|
| 177 | 935294269181531494802 | 0 | 890554973009556960812 |
| 445 | 28482081534305794094 | 257 | 53953127802045818799 |
| 448 | 20047508853250771309 | 259 | 29766029458385523698 |
| 603 | 4617527301252240867 | 420 | 17019491921281978776 |
| 609 | 6099212634474585720 | 547 | 2468500690557771995 |
| 732 | 1095013704179703750 | 552 | 2796441195046257084 |
| 740 | 2235095968155439163 | 661 | 1565868661380236670 |
| 844 | 380615538253043392 | 675 | 399643061201303538 |
| 857 | 839681474577081678 | 767 | 697778439958197355 |
| 957 | 479948231460035965 | 781 | 104531273206410798 |
| 1030 | 68155092433603978 | 855 | 50509304263800480 |
| 1063 | 165542272345189933 | 870 | 308471501401796283 |
| 1133 | 24288743521096390 | 935 | 9459574557887270 |
| 1158 | 78428229491981502 | 967 | 158487439872312867 |
| 1232 | 11965899651458903 | 1041 | 179207976449213 |
| 1251 | 35695566256051881 | 1062 | 76592017728971191 |
| 1321 | 7493472838732401 | 1128 | 4531223133915321 |
| 1346 | 16193005349637081 | 1162 | 33883711445166731 |
| 1429 | 10903327384371368 | 1241 | 4801786452256319 |
| 1515 | 2517675292687990 | 1270 | 14090621527254091 |
| 1526 | 3733220915623795 | 1382 | 8615736849366395 |
| 1654 | 4129073079374024 | 1536 | 3992362170364306 |
