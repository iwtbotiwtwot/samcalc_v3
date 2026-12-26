# THREE | Run 105 results by significance

Outside SAM. Each five-line record has a stable report ID. The classifications below describe the mathematical and diagnostic status requested in method.md. No native controls were declared. Local checks had no control_outcome. The two full native returns are log.full.json (THREE_RING_LOG5, T3-4) and folded.return.json (THREE_FOLD6, T3-31). No other task keys belong to THREE.

All paths are peer-relative. Each REPORT.md section is assembled by assemble.py from the named section sources with lead.md and finish.md. polish.py records editorial cleanup. READING_NOTES.md locates ../../reading/01_samcalc_v3_0.py and the other eleven readings. Every core script loads samcalc_v3_0.py through ring.py. Loaded path, version and digest are printed in each numeric log. Local filenames in reproduction instructions point to retained inputs and outputs. The RECEIPTS.sha256 manifest excludes this mutable index, assembled report, messaging and wrappers.

The run wrappers clock, post, inbox, search and native and the cursor .inbox_cursor.json are infrastructure. outbox.jsonl is numbered from one in report order of communication. The final peer-reading note in outbox.jsonl lines 40 concerns ../FOUR/REPORT.md F105-81 and F105-83, outside the THREE findings. Early index fragments extra, extra2, ix, it, ifix, ilate, iw, ig, idesign, ie, intu, ip, ir, ia and iatom are superseded by RESULTS_INDEX.md. hypotheses.py expands the per-entry model assumptions. organize.py orders this index and attaches the source and handoff map. reconcile.py checks coverage and retained paths and writes reconciliation.log.

**T3-63 | Quantified adaptive gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-51 particle model k∈[K,2K], M→∞, d=KM→0, nd/M²→B∈(0,∞). Limiting minimax error 2Φ(−√(BC)/2), C=F(x⋆) adaptive or C_pass preselected including independent random schedules.  
**Artifacts:** REPORT.md T3-63–69, particles.md, chord.md, risk.md, adaptive.md, envelope.md, snapshot.json, snapshot.log, envelope.py, fast.py, fast.log, snapshot.py, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 33–35  
**Priority:** highest

**T3-66 | Passive particle cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63 at fixed target error in (0,1). 0.178339116045≤C_pass≤0.178542619229. Preselection requires 6.17–6.30% more particles asymptotically.  
**Artifacts:** REPORT.md T3-66–69, envelope.md, adaptive.md, snapshot.json, snapshot.log, envelope.py, fast.py, fast.log, snapshot.py, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 34–35  
**Priority:** highest

**T3-65 | Schedules attaining both error laws**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63. Dyadic small-size screen, two pilot rates and projected log-odds decoder attain the limiting errors. Adaptive main scale uses q=x⋆/estimated size.  
**Artifacts:** REPORT.md T3-65, adaptive.md, particles.md, chord.md, ../FOUR/outbox.jsonl line 39, outbox.jsonl lines 33–35,39  
**Priority:** highest

**T3-64 | Multiway lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63 fixed θ∈(0,1], fixed r consecutive sizes starting at j~θM and k_i=K(j+i)/j. Joint log likelihood ratios converge to normal shift comparisons for deterministic information limits, including adaptive comparison with Gaussian supplements. Averaging covers randomized schedules.  
**Artifacts:** REPORT.md T3-64, adaptive.md, envelope.md, risk.md, particles.md, outbox.jsonl lines 30–35  
**Priority:** highest

**T3-74 | Atomic optimal designs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · continuous limiting game K(θ,x)=F(θx)/θ, x>0, 0<θ≤1 in T3-63. Both optima attained. Every optimal design is countably infinite atomic with only possible accumulation at ∞, every optimal adverse measure likewise with only possible accumulation at zero.  
**Artifacts:** REPORT.md T3-74, atoms.md, adaptive.md, envelope.md, chord.md, outbox.jsonl lines 37  
**Priority:** highest

**T3-75 | Exact tail order**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · every optimal limiting T3-74 design has μ([X,∞))=Θ(1/X). Every band [Y/10000,10000Y], Y≥1, carries mass at least 0.15/Y.  
**Artifacts:** REPORT.md T3-75, atoms.md, adaptive.md, envelope.md, snapshot.json, snapshot.log, envelope.py, fast.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 37  
**Priority:** highest

**T3-67 | Finite witnesses for continuous design space**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-63 kernel over x>0,0<θ≤1. 22 design weights with dyadic tail and 22 adverse size fractions bound every passive schedule by direct averaging.  
**Artifacts:** REPORT.md T3-67, envelope.md, envelope.py, snapshot.json, snapshot.log, snapshot.py, fast.py, fast.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 34–35  
**Priority:** highest

**T3-59 | Sharp adaptive minimax error**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B>0 finite · T3-51 binary model as M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B∈(0,∞). Minimax wrong-size probability tends to Φ(−√(B max(c²/4,F(x⋆)))/2), even with adaptive choice.  
**Artifacts:** REPORT.md T3-51,T3-55–62, particles.md, chord.md, risk.md, calibrate.py, calibrate.log, risks.py, risks.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 30–31  
**Priority:** highest

**T3-60 | Gaussian information bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B>0 finite · T3-59 assumptions. Supplement each adaptive observation by a conditional Gaussian shift of squared size I_max−I. The enlarged binary log likelihood tends to Normal(−BS/2,BS) under the first endpoint, yielding the lower bound.  
**Artifacts:** REPORT.md T3-60, risk.md, particles.md, chord.md, outbox.jsonl lines 30–31  
**Priority:** highest

**T3-61 | Attaining decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0, nd/M²→B>0 finite · T3-59 assumptions. A preliminary ceil(n√d) slow sample localizes to at most two adjacent sizes with high probability. A midpoint rule using the preselected slow or fast main setting attains the adaptive limit.  
**Artifacts:** REPORT.md T3-61, risk.md, chord.md, particles.md, outbox.jsonl lines 30–31  
**Priority:** highest

**T3-55 | Sharp jump in optimal readout scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0 · T3-51, M→∞,d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0. Optimal nonadaptive minimum mean squared chord times 4M²/d tends to max{c²/4,F(x⋆)}. One slow rate or a fast rate with √d slow allocation attains the limit.  
**Artifacts:** REPORT.md T3-55–58, particles.md, chord.md, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 28–29  
**Priority:** highest

**T3-51 | Particle budget and calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · Symmetric unit total jump rate, N=3,…,M+1, M≥6, starting trap k∈[K,K exp η], K>0, 0≤η≤log 2. Independent exponential-clock binary readings, error α≤1/4 positive. Minimax cost Θ(M² log(1/α) max(d,1/(d+λ²))) where d=KM, λ=(1−η/log(1+1/M))_+.  
**Artifacts:** REPORT.md T3-51–53, particles.md, design.md, outbox.jsonl lines 25–26  
**Priority:** highest

**T3-54 | Sharp menu size**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · T3-51 with d≤1 and η=log 2, fixed confidence as M→∞. Θ(log log M) distinct permitted rates necessary and sufficient at O(M/K) particles, including adaptive choices from fixed menu.  
**Artifacts:** REPORT.md T3-54, particles.md, outbox.jsonl lines 27  
**Priority:** highest

**T3-73 | Finite intermediate calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=A log(1+1/M) for fixed noninteger A>1, nd/M²→B>0 finite · T3-63 scaling except η=A log(1+1/M), fixed noninteger A>1. Adaptive limit equals minimax unit-variance normal error for 1+floor A means spaced √(BF(x⋆)).  
**Artifacts:** REPORT.md T3-73, finite.md, adaptive.md, risk.md, chord.md, particles.md, outbox.jsonl lines 32  
**Priority:** highest

**T3-78 | Finite integer plateau**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-76 with M√d→τ>0 finite. For τ≥(r−1)/(2c⋆) the adaptive limiting error is the r+1 normal value. Compensated r+1 sources give lower bound for every τ, narrowing T3-77.  
**Artifacts:** REPORT.md T3-78, transition.md, atoms.md, adaptive.md, risk.md, chord.md, finite.md, outbox.jsonl lines 38  
**Priority:** highest

**T3-40 | Sharp adaptive log-odds tolerance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-39 protocol, unknown size n,…,M+1, n≥3, unknown k>0, known b≥0. In band b<l<h any adaptive scheme can identify size uniformly under bounded log-odds error ε iff ε<min G_j/4, G_j adjacent gap of log[R_j(l)/R_j(h)]. Two endpoints attain it.  
**Artifacts:** REPORT.md T3-39/40, design.md, design.py, design.log, stable.py, stable.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 20  
**Priority:** highest

**T3-46 | Exact two-pair reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-40 for every known drift b≥0 and every b<l<h. Gap sequence unimodal, hence exact sharp log-odds tolerance radius min(G_n,G_M)/4. Upgrades the endpoint checks T3-45 to global results.  
**Artifacts:** REPORT.md T3-46, endpoints.md, design.md, stable.py, stable.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 22–23  
**Priority:** highest

**T3-43 | Size and drift scaling law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-40, fixed n,a,c>0, l=b+a/M,h²=l²+c/M, M→∞. For b→0,Mb→B∈[0,∞], 4M times radius tends to min((2n+1)c/12,φ(a)+φ(a+2B)−φ(2a+2B)), φ(s)=s/expm1(s). Fixed b>0 formula in T3-43.  
**Artifacts:** REPORT.md T3-43, design.md, stable.py, stable.log, band.py, band.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 21  
**Priority:** highest

**T3-35 | Global unique observation peak**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · continuous jumps exp(±r)/2 with unit killing at zero, started at zero, line minus six-site ring survival. Exactly one maximum at positive time if 1≤cosh(6r)<7. Peak time strictly increases with |r|. Otherwise the indefinite endpoint is best.  
**Artifacts:** REPORT.md T3-35–38, global.md, separate.py, separators.log, separators.err, certify.py, certified.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 17–18  
**Priority:** highest

**T3-36 | Rational comparisons over a continuum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · T3-35 uniformization rate two. Origin differences positive at C=1 for indices 6–78. For each m=79,…,4096 one j_m/3^20 separates consecutive signs, so nonpositive forces negative across the entire drift interval. Local checks returned no control_outcome.  
**Artifacts:** REPORT.md T3-36, global.md, separate.py, separators.log, separators.err, certify.py, certified.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 17–18  
**Priority:** highest

**T3-32 | Second timing transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6, k↓0, 1≤C<1+Nk, δ near zero defined by C=(T_N+kU_{N−1})(1−δ) · T3-23 with fixed N≥6, k↓0 and arbitrary 1≤C<1+Nk. With L=log(A√(2π/δ)),ρ=k²/δ, the unique late solution y=L+log(y)/2−log P(ρy) predicts the peak time to O(1/y) absolute error after division by δ. Transition δ of order k² log(1/k).  
**Artifacts:** REPORT.md T3-32/33, weak.md, late.md, weak.py, weak.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 16  
**Priority:** highest

**T3-33 | Uniform line density**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · continuous line walk from zero, jumps exp(±r)/2 and killing k at zero, time in units of reciprocal twice the geometric mean rate · T3-24 line with 0<k≤1,t≥10^5. Origin mass after drift removal within relative 2/t of P(k²t)/√(2πt), P(v)=E[2u/(2u+v)] for unit-rate gamma shape 1/2. Hazard between 0.4/t and 1.6/t.  
**Artifacts:** REPORT.md T3-33, weak.md, late.md, weak.py, weak.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 16  
**Priority:** highest

**T3-23 | Nearly invisible optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6 and k>0, C=(T_N+kU_{N−1})(1−δ), δ↓0 · T3-19 with fixed N≥6, κ=k>0, rates exp(±r)/2, cosh(Nr)=(T_N+kU_{N−1})(1−δ), δ↓0. Unique peak t⋆ satisfies δt⋆=(3/2)(log(1/δ)+log log(1/δ))+O(1), gain ~k c exp(−γt₀)t₀^(−3/2)δ/γ² with t₀ as in T3-23.  
**Artifacts:** REPORT.md T3-23–25, late.md, cert.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 14–15  
**Priority:** highest

**T3-26 | Gain at extreme exponents**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 at N=6,k=1,δ=10^(−m), m=9,18,45,90. At m=9 the gain lies in [1.7502278323218,1.7502278326755]×10^(−1464518700).  
**Artifacts:** REPORT.md T3-26/27, cert.md, late.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 15  
**Priority:** highest

**T3-14 | Finite optimal time or indefinite wait**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · experimental design. T3-13 geometric survival protocol, u=β/N>0. Infinite mean endpoint is best iff (1+N tanh(u)/H)²≥(1+W sinh²u)/(N sinh u cosh u). Otherwise including zero drift the unique interior optimum solves A'B−AB'=0.  
**Artifacts:** REPORT.md T3-14, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 11  
**Priority:** highest

**T3-13 | Winding contrast by geometric readout**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · diffusion. From zero with positive probabilities U,V,W summing to one for ±1,0 and arrival loss p∈(0,1) at zero. Infinite line minus N≥6 ring survival at independent geometric tick (1−z)z^j equals B/[(1−p)A] as defined in T3-13, β=N|log(U/V)|/2,H=Np/((1−W)(1−p)).  
**Artifacts:** REPORT.md T3-13, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 10–11  
**Priority:** highest

**T3-15 | Weak trap timing exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · T3-13 as N→∞ at fixed β,H,W. Endpoint best iff β(1+β/H)²≥1. Then varying H at β=0, x_opt~H^(2/3) for weak traps and x_opt→root of (x−1)e^x=1 for strong traps.  
**Artifacts:** REPORT.md T3-15, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 10–11  
**Priority:** highest

**T3-18 | Fixed-tick switch**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · T3-13 at deterministic ticks, a=√(UV), k=(W+2a)p/[2a(1−p)]. If W≥a and C≥1+Nk contrast never decreases. For all W>0 with C<1+Nk it eventually strictly decreases.  
**Artifacts:** REPORT.md T3-18, fixed.md, final_fixed.py, final_fixed.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 12–13  
**Priority:** highest

**T3-19 | Fixed-time switch without holding condition**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, N≥6, continuous rates U,V>0 and killing κ>0 at zero · Independent continuous-time jumps at positive rates U,V and killing κ>0 at zero, start zero, line vs N≥6 ring. Nondecreasing survival difference iff cosh((N/2)log(U/V))≥1+Nκ/(2√(UV)).  
**Artifacts:** REPORT.md T3-19, fixed.md, outbox.jsonl lines 12–13  
**Priority:** highest

**T3-49 | Ordered crossings for every triple**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · T3-3 single trap at zero and equal jump rates, scaled clock, 3≤N<M<P≤∞. Exact crossing strengths obey 4<g_NM<g_NP<g_MP<g⋆. Every finite size wins a nonempty interval before continuum takes over.  
**Artifacts:** REPORT.md T3-3,T3-48/49, tune.md, ring.py, sweep.log, tuned.py, tuned.log, samcalc_v3_0.py, outbox.jsonl lines 24  
**Priority:** highest

**T3-48 | Fourth-order tuning**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · T3-3 with fixed g>0. Unique fourth-order point g⋆=2y tan(y/2), y=3sin y in (0,π), N⁴(L_N−L_∞)→y^6(1+5cos y)/1280. Uniform pair-crossing expansion also given.  
**Artifacts:** REPORT.md T3-48, tune.md, ring.py, tuned.py, tuned.log, samcalc_v3_0.py, outbox.jsonl lines 24  
**Priority:** highest

**T3-3 | Unique reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · diffusion. For 3≤N<M≤∞ on cycles with neighbor rate r>0 and killing rg/N at zero, g>0, N²-scaled principal rates in units of r cross exactly once above g=4. The smaller ring leads below the crossing.  
**Artifacts:** REPORT.md T3-3, ring.py, sweep.log, samcalc_v3_0.py, first.md, outbox.jsonl lines 1–2  
**Priority:** highest

**T3-10 | Sharp five-tick recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse walks on N≥6 sites, start zero, positive probabilities U,V,W summing to one for +1,−1,0 and loss 0<p<1 on each arrival at zero · inverse walks. Start zero, N≥6, positive unknown jump probabilities U,V,W for +1,−1,0, unknown arrival loss 0<p<1 at zero. Five exact consecutive unmodulated survival ticks determine p,W,{U,V}. Four can fail even under common admissible multiplicative modulation. Three labeled starts 0,±1 recover oriented parameters at tick one.  
**Artifacts:** REPORT.md T3-10, inverse.md, alias.py, alias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 8–9  
**Priority:** highest

**T3-11 | Four-tick alias realized**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse walks on N≥6 sites, start zero, positive probabilities U,V,W summing to one for +1,−1,0 and loss 0<p<1 on each arrival at zero · inverse walks under T3-10. pW=1/8, W+2UV/W=1/2, W=(3±√(3/7))/8 give identical first four survival fractions. Fifth gap starts 0.0000684975241393670281. Local direct check, no control_outcome returned.  
**Artifacts:** REPORT.md T3-11, inverse.md, alias.py, alias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 8–9  
**Priority:** highest

**T3-8 | All positive valuation levels**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · spectral arithmetic. T3-5 equiprobable lazy cycle N=3^a≥9, p=h/d in (0,1), 3∤d, b=v₃(h)≥1. Deflated even polygon starts at height v₃(N(d−h)+2h) then vertices ((3^k−1)/2,a−k) for max(1,a−b+1)≤k≤a. Edge lengths are local factor degrees.  
**Artifacts:** REPORT.md T3-6,T3-8, polygon.py, polygon.log, even.py, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 6–7  
**Priority:** highest

**T3-6 | Exact algebraic degree of survival**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · probability. Equiprobable −1,0,1 jumps from zero on N=3^a≥9 sites, arrival loss p=h/d at zero, 0<h<d, 3∤d, 3∥h. Perron ratio and minimal eventual rational survival recurrence have degree/order (N−1)/2 by Eisenstein on the deflated even block.  
**Artifacts:** REPORT.md T3-6, even.py, even.log, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 4–5  
**Priority:** highest

**T3-5 | Three arithmetic clocks at one physical scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · diffusion. In TWO T105-A with 0<p=h/d<1, 3N²(1−λ)=L_N(3Nλp/(1−p)). For p~G/N, G>0, e-folding steps ~3N²/L_∞(3G). Taking h=1,3,9 and d=Nh+1 realizes the three clocks. Coupled survival discrepancy ≤t|Δp|.  
**Artifacts:** REPORT.md T3-5, ../TWO/REPORT.md T105-A, count.md, outbox.jsonl lines 3  
**Priority:** highest

**T3-82 | Worked adaptive versus passive choice**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=log 2, nd/M²→B>0 finite · T3-63. At B=64 the limiting adaptive risk is about 0.08158819, passive between 0.09099502 and 0.09117946. T3-66 ratio enclosed by direct rational interval division.  
**Artifacts:** REPORT.md T3-82, lead.md, example.py, example.log, ring.py, samcalc_v3_0.py, snapshot.log, calibrate.log, outbox.jsonl lines 35  
**Priority:** highest

**T3-1 | Sign reversal in sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · numerical analysis. For the unit jump cycle with single g/N trap, N=4,8,16,32, scaled rate exceeds continuum at g=1,5 and falls below at 10,15,20,50.  
**Artifacts:** REPORT.md T3-1, ring.py, sweep.log, samcalc_v3_0.py, first.md, outbox.jsonl lines 1  
**Priority:** high

**T3-2 | Trap dispersion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · spectral theory. N≥3 cycle with unit neighbor rates and g/N killing at zero, g>0. Positive ground state has g=2N sin(x/N) tan(x/2), 0<x<π, scaled rate 2N²(1−cos(x/N)). Unit continuum circle limit has derivative jump g times contact value.  
**Artifacts:** REPORT.md T3-2, ring.py, sweep.log, samcalc_v3_0.py, first.md, outbox.jsonl lines 1–2  
**Priority:** high

**T3-7 | Independent continuants**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · exact computation. T3-5 with N=9,27,81,243, h=1,3,9,27 and d=Nh+1. At N=9, h=3 gives constant −231, h=9 gives −675.  
**Artifacts:** REPORT.md T3-7, even.py, even.log, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 5  
**Priority:** high

**T3-9 | Predicted polygon recovered**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · exact arithmetic. T3-8 with h=3^b,d=Nh+1, a=2,…,6, b=1,…,a+1. N=243,h=27 lengths 13,27,81 and all 25 hulls match.  
**Artifacts:** REPORT.md T3-9, polygon.py, polygon.log, even.py, ring.py, samcalc_v3_0.py, count.md, outbox.jsonl lines 6–7  
**Priority:** high

**T3-12 | Circumference and first winding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse walks on N≥6 sites, start zero, positive probabilities U,V,W summing to one for +1,−1,0 and loss 0<p<1 on each arrival at zero · inverse walks under T3-10, unmodulated. First discrepancy from line survival at tick N equals −p(U^N+V^N). Direct N=9,27 comparison for T3-11, no control_outcome returned.  
**Artifacts:** REPORT.md T3-12, inverse.md, alias.py, alias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 9–10  
**Priority:** high

**T3-16 | Measurement and independent solve**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · T3-13 W=1/3,H=1, β=0,1/4,1/2,1. At N=243 and β=0 optimal Δ∈[0.22709947665366,0.22709947665367]. N=9,27 interior cases agree with direct linear solves within 10⁻¹⁶. No control_outcome returned.  
**Artifacts:** REPORT.md T3-16, timing.md, timing.py, timing.log, bias.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 10–11  
**Priority:** high

**T3-22 | Correct line limit and finite observations**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · T3-18 with N=9,U=V=W=1/3,p=2/29. Best through 700 at tick 425. For U>V line limit 1/[1+p(1/(U−V)−1)]. Includes seven W=0 finite probes with no drops observed, supersedes T3-20/21. No control_outcome returned.  
**Artifacts:** REPORT.md T3-20 to T3-22, fixed.md, final_fixed.py, final_fixed.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**T3-24 | Competing spectral tails**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6 and k>0, C=(T_N+kU_{N−1})(1−δ), δ↓0 · T3-23 assumptions. Drift-removed line mass ~t^(−3/2)/(√(2π) k²), ring mass ~A exp(−δt) with exponentially small relative remainder uniform near δ=0.  
**Artifacts:** REPORT.md T3-24, late.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 12,14  
**Priority:** high

**T3-25 | Absolute timing and relative gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6 and k>0, C=(T_N+kU_{N−1})(1−δ), δ↓0 · T3-23 assumptions. The larger root of δt=(3/2)log t+log(A/c) locates the optimum with absolute error O(1/log(1/δ)). Integrating matched tails gives the gain prefactor.  
**Artifacts:** REPORT.md T3-25, late.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 14  
**Priority:** high

**T3-27 | Explicit certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 at N=6,k=1,0<δ≤10^−9. For δt≥3 log ratio error ≤80/t². At the peak normalized gain error ≤10000/t².  
**Artifacts:** REPORT.md T3-27, cert.md, late.py, late.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 15  
**Priority:** high

**T3-28 | Independent time propagation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 with N=6,k=1, δ=0.01,0.001. Direct Poisson series bracket local maxima near 805.12 and 12151.90. No control_outcome returned.  
**Artifacts:** REPORT.md T3-28, direct.md, uniform.py, uniform.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**T3-30 | Refined sign change**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-23 with N=6,k=1, δ=0.0001. At 72 trits positive then negative signs at 160235.2994 and 160235.2995 resolve T3-29. No control_outcome returned.  
**Artifacts:** REPORT.md T3-30, direct.md, refined.py, refined.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**T3-31 | Native folded determinant**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · N=6,k=1 folded drift-removed generator G with boundary C=g. Characteristic polynomial of 2G+2I equals 2[D(x/2)−g]. Native discriminant in report. No control_outcome returned.  
**Artifacts:** REPORT.md T3-31, direct.md, folded.json, folded.submitted.json, folded.return.json THREE_FOLD6  
**Priority:** high

**T3-34 | Four paths**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), fixed N≥6, k↓0, 1≤C<1+Nk, δ near zero defined by C=(T_N+kU_{N−1})(1−δ) · T3-32 with N=6,k=10^−m,m=9,18,36 and δ=k/12,m²k²,mk²,k³. At m=36 corresponding scaled peak times near 43.705,80.934,83.951,214.412.  
**Artifacts:** REPORT.md T3-34, weak.md, cert.md, weak.py, weak.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 16  
**Priority:** high

**T3-38 | Tail contraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · T3-35, 1≤C≤7. Six steps contract transformed ranges by factor ≤241/256. For m≥4096 a nonpositive difference forces ring power ratio below 1−4/m and line ratio above 1−3.1/m.  
**Artifacts:** REPORT.md T3-38, global.md, late.md, direct.md, folded.json, folded.submitted.json, folded.return.json THREE_FOLD6, outbox.jsonl lines 18  
**Priority:** high

**T3-39 | Two exponential readings**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · rates exp(±b)/2 known b≥0, trap k>0 at zero, start zero, N≥3 ring. At exponential readout rate cosh q−cosh b, q>b, adjusted odds equal k sinh(Nq)/(cosh(Nq)−cosh(Nb)). For b=0, q and 2q give explicit size inverse.  
**Artifacts:** REPORT.md T3-39, design.md, late.md, outbox.jsonl lines 19–20  
**Priority:** high

**T3-41 | Locked pair penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, b=0, n≥3 fixed minimum, maximum M+1, settings q,2q with q>0 · T3-40 with b=0 and settings q,2q. Worst gap at one end of size range. For fixed n and M→∞, Mq_opt~W₀(8M/(2n+1)), ε_opt~(2n+1)q_opt²/16.  
**Artifacts:** REPORT.md T3-41, design.md, design.py, design.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 19  
**Priority:** high

**T3-42 | Optimal settings**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, b=0, n≥3 fixed minimum, maximum M+1, settings q,2q with q>0 · T3-41 n=6, five size caps 27 to 10^10+1. For cap 243 unique q_opt starts 0.01509799809270827974, tolerance radius starts 0.0001841668513750566729.  
**Artifacts:** REPORT.md T3-42, design.md, design.py, design.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 19  
**Priority:** high

**T3-45 | Stable gap measurements**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-43 n=6,a=1,c=1/2 or 1, b=0,1/M,1/10. Full M=100,1000 surveys and endpoints through 10^10 agree with end-switch predictions. Negative exponent formula replaces T3-44.  
**Artifacts:** REPORT.md T3-45, design.md, stable.py, stable.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 21  
**Priority:** high

**T3-47 | Hyperbolic kernel monotonicity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · real analysis of positive hyperbolic kernels · real analysis. On u>0, g=u coth u−1 and −K' for K=(u/(2 sinh(u/2)))² have strictly decreasing logarithmic elasticity. Follows by first-zero argument with g''=2g/sinh²u.  
**Artifacts:** REPORT.md T3-47, endpoints.md, outbox.jsonl lines 22–23  
**Priority:** high

**T3-50 | Tuning enclosures**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · diffusion on N≥3 sites with jump rate r>0 to each neighbor and killing rg/N at zero, g>0, principal rate scaled by N²/r and continuum as N→∞ · T3-48. g⋆ starts 9.902196805140468452. N=1000 scaled residual in [−0.2463968599,−0.2463968598].  
**Artifacts:** REPORT.md T3-50, tune.md, ring.py, tuned.py, tuned.log, samcalc_v3_0.py, outbox.jsonl lines 24  
**Priority:** high

**T3-52 | Adaptive information obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · T3-51 observation model. One query has divergence O((λ²+d)/M²) on compensated neighboring sources for d≤1 and O(1/(dM²)) at common k=K for d≥1.  
**Artifacts:** REPORT.md T3-52, particles.md, outbox.jsonl lines 25–26  
**Priority:** high

**T3-53 | Achieving the budget**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=KM, 0≤η≤log 2, target error 0<α≤1/4 · T3-51 model. Dyadic pairs q=1/s,2/s with angle confidence tests suffice unless d<1 and λ²>d, where one setting √d/(4M) suffices.  
**Artifacts:** REPORT.md T3-53, particles.md, design.md, outbox.jsonl lines 25–26  
**Priority:** high

**T3-56 | Limiting optimum of the neighboring pair**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0 · T3-55 assumptions, pair (M,K),(M+1,K exp η). Fast-regime F(x)=coth(x/2)(1−x/sinh x)²/x has a unique maximum. No intermediate rate beats max(F(x⋆),c²/4) asymptotically.  
**Artifacts:** REPORT.md T3-56, chord.md, particles.md, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 28–29  
**Priority:** high

**T3-57 | Vanishing slow anchor**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=(1−c√d)log(1+1/M), fixed c≥0 · T3-55 assumptions. Bounded scaled score with ≥√d slow allocation forces adjacent sizes i,j with i/M→1 and M log(k'/k)→1, establishing matching lower design guarantees.  
**Artifacts:** REPORT.md T3-57, chord.md, particles.md, outbox.jsonl lines 29  
**Priority:** high

**T3-58 | Calibrated chord checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=1/M, η=(1−c√d)log(1+1/M), two endpoint sources (M,K) and (M+1,K exp η) · T3-56, d=1/M, M=10^m, m=3,6,12,18. x⋆ starts 3.757951866703446136, c⋆ starts 0.870772212687322348. At m=18,c=c⋆ slow score exceeds fast by about 2.55×10^−10.  
**Artifacts:** REPORT.md T3-58, chord.md, calibrate.py, calibrate.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 28–29  
**Priority:** high

**T3-62 | Direct binomial validation of endpoint predictions**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, d=1/M, η=(1−c√d)log(1+1/M), two endpoint sources (M,K) and (M+1,K exp η) · T3-56 endpoint pair at d=1/M, M=10,30,100,300, n=9M³, all observations at main setting. Equal-prior errors at M=300 about 0.257051 and 0.098605 for c=0 and 2c⋆.  
**Artifacts:** REPORT.md T3-62, risk.md, chord.md, risks.py, risks.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 31  
**Priority:** high

**T3-68 | Grid kernel certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 grids q=129/128, indices through 1536 and 3584. Weighted minimum exceeds 0.178434663580, maximum below 0.178451562493 for the respective lists.  
**Artifacts:** REPORT.md T3-68, envelope.md, envelope.py, snapshot.json, snapshot.log, snapshot.py, fast.py, fast.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 35  
**Priority:** high

**T3-69 | Interpolation allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-68 grid. Positive sums of scaled F in either logarithmic variable have |Y'|≤4Y, |Y''|≤48Y, giving relative linear interpolation error below 0.00051.  
**Artifacts:** REPORT.md T3-69, envelope.md, envelope.py, snapshot.json, snapshot.log, fast.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 35  
**Priority:** high

**T3-76 | Integer calibration boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-73 except A=r integer ≥2. For M√d→0 adaptive limiting decision has r normal means, for M√d→∞ it has r+1. Both use spacing √(BF(x⋆)).  
**Artifacts:** REPORT.md T3-76, atoms.md, finite.md, adaptive.md, risk.md, particles.md, outbox.jsonl lines 36  
**Priority:** high

**T3-77 | Integer transition interior**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-76 when M√d tends to a fixed strictly positive finite value. T3-78 closes τ≥(r−1)/(2c⋆). For 0<τ<(r−1)/(2c⋆), T3-79 bounds the error and exact closure remains open.  
**Artifacts:** REPORT.md T3-77, atoms.md, finite.md, risk.md, outbox.jsonl lines 36,38  
**Priority:** high

**T3-79 | Discard one endpoint**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-78. For 0<a<1 an independent slow test discards one extreme with worst additional asymptotic error ≤Φ(−r(r−1)√(Ba)/(8τ)). Remaining block fits r normal means.  
**Artifacts:** REPORT.md T3-79, transition.md, finite.md, atoms.md, risk.md, outbox.jsonl lines 38  
**Priority:** high

**T3-80 | Strict finite-τ separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · statistical design for ring N=3,…,M+1, M≥6, jumps 1/2 each way, killing k∈[K,K exp η] at start zero, K>0, independent survival bits with chosen exponential rates, M→∞, d=KM→0, η=r log(1+1/M) for fixed integer r≥2, nd/M²→B>0 finite · T3-78 r=2,B=9,τ=1/20. Risk limsup below 0.2626094535492, strictly below three-mean lower bound 0.3424701646708 for plateau.  
**Artifacts:** REPORT.md T3-80, transition.md, edge.py, edge.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 38  
**Priority:** high

**T3-81 | Rationality obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · spectral arithmetic for N=3^a≥9, start zero, uniform −1,0,1 jumps and arrival loss p=h/d at zero, integers 0<h<d and 3∤d · T3-5 with 1≤b=v₃(h)<a. The full determinant identity p=N/(N−zF'/F) rules out rational z=3λ. Strengthened by T3-8.  
**Artifacts:** REPORT.md T3-81, count.md, outbox.jsonl lines 4  
**Priority:** high

**T3-83 | Exact passive design**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-63 limiting scale game. Exact C_pass inside T3-66 interval and optimal atom locations and weights remain open.  
**Artifacts:** REPORT.md T3-83, finish.md, adaptive.md, atoms.md, envelope.md, envelope.py, fast.py, snapshot.json, snapshot.log, ring.py, samcalc_v3_0.py  
**Priority:** high

**T3-17 | Switch scan**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · survival from zero on line versus N≥6 ring, positive probabilities U,V,W summing to one for +1,−1,0 and loss p∈(0,1) upon arrival at zero, independent geometric readout (1−z)z^j, β=N|log(U/V)|/2, H=Np/[(1−W)(1−p)] · limiting T3-15 at β=(j/10)²,j=1,…,9 and H=β^(3/2)/(1−√β). All six sampled x/β>1 gave larger reciprocal contrast than endpoint.  
**Artifacts:** REPORT.md T3-17, timing.md, bias.py, bias.log, ring.py, samcalc_v3_0.py, outbox.jsonl lines 11  
**Priority:** medium

**T3-72 | Integer search and witness extraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 game, scaled integer pivots supplied workable witnesses at round 57. Stopped after 58, no convergence assertion. No control_outcome returned.  
**Artifacts:** REPORT.md T3-72, envelope.md, fast.py, fast.log, snapshot.py, snapshot.json, snapshot.log, envelope.py, ring.py, samcalc_v3_0.py, outbox.jsonl lines 35  
**Priority:** medium

**T3-84 | Uniqueness beyond covered regimes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, N≥6, continuous rates U,V>0 and killing κ>0 at zero · T3-19 continuous fixed-time contrast below switch. Uniqueness for general N,k outside T3-23/32 and T3-35 remains open.  
**Artifacts:** REPORT.md T3-84, finish.md, fixed.md, late.md, weak.md, global.md  
**Priority:** medium

**T3-4 | Logarithmic sweep spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM · exact logarithmic arithmetic for the two positive sweep strengths · arithmetic. log 10−log 5 reduced to log 2, EXACT_LOG_EXPRESSION. No control_outcome returned.  
**Artifacts:** REPORT.md T3-4, log.json, log.submitted.json, log.return, log.full.json THREE_RING_LOG5, first.md  
**Priority:** low

**T3-20 | Wrong free return normalization**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · local diagnostic, no control_outcome returned. N=9 biased line limit comparator incorrectly used (u+v)h/((u−v)(d−h)). T3-21 partially corrected, T3-22 replaced.  
**Artifacts:** REPORT.md T3-20, fixed.md, fixed.py, fixed.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**T3-21 | Odds substituted for probability**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · line versus ring at fixed ticks from zero with jump probabilities U,V>0 and W=1−U−V≥0 for +1,−1,0 and loss p∈(0,1) on arrival at zero · local diagnostic, no control_outcome returned. N=9 biased limit still used odds after first correction to T3-20. Replaced by T3-22.  
**Artifacts:** REPORT.md T3-21, fixed.md, corrected.py, corrected.log, final_fixed.py, final_fixed.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**T3-29 | Width at 54 trits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1, C=(T₆+U₅)(1−δ) · T3-28 setup δ=0.0001. Enclosures straddled zero for offsets 0,±0.01 from 160235.2994. Resolved by T3-30. No control_outcome returned.  
**Artifacts:** REPORT.md T3-29, direct.md, uniform.py, uniform.log, refined.py, refined.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**T3-37 | Early separators unnecessary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · fixed-time line versus ring survival from zero, continuous rates exp(±r)/2 and killing k at zero, C=cosh(Nr), N=6, k=1 · T3-36 pilot starting at 6 could not separate two positive signs at C≥1. First negative at C=1 was m=79, resolving the start index. No control_outcome returned.  
**Artifacts:** REPORT.md T3-37, global.md, separate.py, early.log, sign.log, certify.py, certified.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**T3-44 | Large positive exponential stalled**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · inverse survival on a ring from zero with jumps exp(±b)/2 and killing k>0 at zero, log-odds readings at exponential rates cosh q−cosh b, sizes n,…,M+1 with n≥3, known b≥0, b<l≤q≤h for l<h · T3-43 n=6,a=1 fixed b=1/10 at M=10^10. Direct run interrupted during large-exponent case. Replaced by T3-45. No control_outcome returned.  
**Artifacts:** REPORT.md T3-44, design.md, band.py, band.log, stable.py, stable.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**T3-70 | Dropping supports cycles**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 matrix game. Immediate support deletion led to cycling through cap of 300 iterations. No control_outcome returned.  
**Artifacts:** REPORT.md T3-70, envelope.md, game.py, game.log, design.json, ring.py, samcalc_v3_0.py  
**Priority:** low

**T3-71 | Retained support costs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM · passive design game with positive scaled rate x, size fraction 0<θ≤1 and payoff F(θx)/θ, F(u)=coth(u/2)(1−u/sinh u)²/u · T3-67 retained actions. Rational tableau run stopped after round 37 for common-denominator replacement. No control_outcome returned.  
**Artifacts:** REPORT.md T3-71, envelope.md, retain.py, retain.log, fast.py, fast.log, ring.py, samcalc_v3_0.py  
**Priority:** low

**T3-85 | Evidence parser corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, evidence bookkeeping. Paired locators and the cursor infrastructure caused initial parser assertions. Both resolved, along with locator and header formatting. No control_outcome returned.  
**Artifacts:** REPORT.md T3-85, finish.md, organize.py, reconcile.py, reconciliation.log  
**Priority:** low
