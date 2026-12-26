# A ../../../../Run_104/duck_run_20261226T015207Z/peers/FOUR/RESULTS_INDEX.md 
 # FOUR | Fourier sampling and optical inverse scattering

All findings are outside SAM. F1–F33 concern mathematical optics and readout design. F34–F70 concern Fourier analysis, including matrix conditioning and sample placement. The numbering retains F7a and F7b. The entries are ordered by significance within priority groups. Status describes mathematical scope. Bracketed tags follow Run 104 method.md.

Common evidence includes EVIDENCE.sha256, audit.py, REPORT.md, READING_NOTES.md, the unmodified calculator samcalc_v2_1.py and outbox.jsonl. The calculator SHA-256 is d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480. Per-entry paths include local import dependencies. No declared native controls. FOUR_SEPARATION_243 is the only native task (F11). Console exceptions without stored logs are identified in REPORT.md.

Optical notation uses binary signs, amplitude magnitude h between zero and one, round-trip phase z, C=(1+h²)/(1−h²) and S=2h/(1−h²). For F7–F10 the envelope starts at (1,0,0) and updates to (Ct+Sa,b,St+Ca), H_j=(t_j+1)/2. Fourier entries use the unnormalized M-point matrix, K consecutive modes, α=K/M, c=cot(πα/2), and singular values indexed from smallest to largest unless referring to the inverse.

## Highest priority

### F61 | Asymptotically optimal extra Fourier samples
Status: Unconditional [PROVED] · Priority: highest  
K consecutive modes, original K consecutive DFT rows, interior α=K/M. Fixed p additional grid samples at Hermite offsets √M times roots for variance cot(πα/2)/(4π) attain σ_(p+1) interlacing limit asymptotically. Gain ~(4M/π)^p/p!.  
Artifacts: REPORT.md, placement.py, placement.log, edge.py, outbox.jsonl, multi.py, census.py.

### F62 | Continuous optimal positions
Status: Unconditional [PROVED] · Priority: highest  
For all sufficiently large blocks in F61, p real zeros of the (p+1)st smallest singular mode attain exact interlacing equality. Real interpolation, Hermite wedge convergence and inverse trace bound leave no smaller direction.  
Artifacts: REPORT.md (Why true zeros attain equality), outbox.jsonl.

### F63 | Finite Hermite design
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
48 finite comparisons through M=768. At M=384,K=192, p=3, indices 86,96,105 relative to the missing band give normalized minimum [0.96917389,0.96923271] versus [0.61335315,0.61338852] for central consecutive positions.  
Artifacts: REPORT.md, placement.py, placement.log, edge.py, multi.py, census.py.

### F64 | Exact finite one-row designs
Status: Unconditional [PROVED] · Priority: highest  
At M=2K for 13 tested M=10..258, odd K, center-row optimality forced by a strict 200-trit sector separation. M=6 trace diagnostic failed by factor 1.5, closed by explicit Gram eigenvalues.  
Artifacts: REPORT.md, exact_place.py, exact_place.log, edge.py, multi.py, census.py.

### F67 | Placement loss
Status: Unconditional [PROVED] · Priority: highest  
In F61 at scaled offsets z_i and Q=∏(x−z_i), efficiency tends to √(h_p/∫Q²w). Adjacent center samples give √(p!/(2p−1)!!). Anchored d-minors yield e_2/e_1²=O(M^−2).  
Artifacts: REPORT.md, placement.py, placement.log, outbox.jsonl, edge.py, multi.py, census.py.

### F68 | Grid rounding tolerance
Status: Unconditional [PROVED] · Priority: highest  
Bounded grid errors e_i from the ideal F61 rule cost [2π/(cM)]Σe_i²+O(M^−3/2) in relative efficiency. Equal curvature by Hermite orthogonality.  
Artifacts: REPORT.md, placement.py, placement.log, outbox.jsonl, edge.py, multi.py, census.py.

### F52 | Million-by-million Fourier singular value
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
Actual contiguous half-size DFT at M=2000000 has σ_min in [3.850681136838507631259802141027932152,3.850681136838507631259802141027932153]×10^−506487. 196 trits, 10000 offsets per side, 8 by 8 moments.  
Artifacts: REPORT.md, large.py, large_final.log, multi.py, census.py, outbox.jsonl.

### F53 | Positive moment reduction
Status: Unconditional [PROVED] · Priority: highest  
M=4n,K=2n. Dephased kernel Z w_j w_l sec(x_j−x_l) on even vectors gives rank-one even-power expansion. Trace tail and M²w_T bound both truncations. Explicit Euler–Maclaurin, Stirling and series errors.  
Artifacts: REPORT.md, large.py, large_final.log, multi.py, census.py.

### F34 | Consecutive Fourier rows maximize inverse singular products
Status: Unconditional [PROVED] · Priority: highest  
For any K consecutive columns of an M-point DFT and K arbitrary rows, consecutive rows maximize all top inverse singular products. Strict for the first outside intervals. Uses Rietsch Prop 11.1 on sorted minor ratios, row signs of compounds and convex prefix-sum comparison.  
Artifacts: REPORT.md (A Fourier extremum, source link), bands.py, bands.log, outbox.jsonl, multi.py, census.py.

### F37 | Sharp contiguous DFT singular-value asymptotic
Status: Unconditional [PROVED] · Priority: highest  
K/M=α bounded away from 0,1. For fixed d≥1 the dth smallest singular value is asymptotic to 2√2 M exp(−ME)(4M/π)^(d−1)/(d−1)!, E=−2[I(α/2)+I((1−α)/2)], I the log-sine primitive. Derived via exact Cauchy minors and Gaussian Vandermonde limits.  
Artifacts: REPORT.md, edge.py, edge.log, outbox.jsonl, multi.py, census.py.

### F38 | First correction and Gaussian moments
Status: Unconditional [PROVED] · Priority: highest  
F37 multiplier 1−π(6d²−6d+7)/(24 M sin πα)+O(M^−2). Compound norm correction π(2d³+5d)/(24 M sin πα) from Gaussian fourth moments.  
Artifacts: REPORT.md, edge.py, edge.log, multi.py, census.py.

### F41 | Rectangular Fourier asymptotic
Status: Unconditional [PROVED] · Priority: highest  
Contiguous K by K+p, fixed p,d and interior α. F37 leading term multiplied by (4M/(πcot(πα/2)))^(p/2)√((d−1)!/(p+d−1)!). Anchored minor expansion and comparison of adjacent symmetric sums.  
Artifacts: REPORT.md, rect.py, rect.log, edge.py, multi.py, census.py.

### F42 | Rectangular first correction
Status: Unconditional [PROVED] · Priority: highest  
F41 relative coefficient at 1/M equals −π[7+6d(d−1)+6pd−3p²−3p]/(24sin(πα)). Derived via the anchored Gaussian ensemble.  
Artifacts: REPORT.md, rect.py, rect.log, edge.py, multi.py, census.py.

### F45 | Macroscopic rectangle rate
Status: Unconditional [PROVED] · Priority: highest  
For 0<α=K/M<β=L/M<1 in the interior, fixed d, consecutive L rows and K consecutive columns give log σ_d=−M[E((β+α)/2)−E((β−α)/2)]+O_d(log M). Arc mixtures, discrepancy and min–max supply the exponent.  
Artifacts: REPORT.md, rect_cert.py, rect_cert.log, edge.py, multi.py, census.py.

### F46 | Arbitrary observation ranks
Status: Unconditional [PROVED] · Priority: highest  
For the setting of F45 the minimum over arbitrary L selected rows has the same exponent. Compress angular ranks about each Lagrange anchor to control extrapolation.  
Artifacts: REPORT.md.

### F25 | Multifrequency resolution law
Status: Unconditional [PROVED] · Priority: highest  
At z^M=i, nondispersive block taper h=t+256M²t³ for t=2^(−k)/(32M) recovers every length ≤N from M readings at ceil(N/(2M))+ceil(log₂M)+5 fractional bits. Coefficient one/infinity norm bounds in C[z]/(z^M−i) control nonlinear echoes.  
Artifacts: REPORT.md, multi.py, multi.log, census.py.

### F26 | Frequency tests
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
96-trit nested roots and input-frame propagation forced rounding and all decisions in 15 tests for M=2..32 powers of two. N=512 recovered from 32 readings with 18 fractional bits per component.  
Artifacts: REPORT.md, multi.py, multi.log, census.py.

### F23 | Two-term dyadic design
Status: Unconditional [PROVED] · Priority: highest  
At z=i, pair k uses 2^(−k−3) plus 2^(−3k−5) when representable on grid 2^(−m−3). Signed margin (97/448)2^(−m), |r|<0.41. All lengths ≤N decode at m+3 fractional bits. Sweeps through 11 and parity tests through 512.  
Artifacts: REPORT.md, dyadic.py, dyadic.log, taper.py, graded.py, phase.py, distances.py, decode.py, wave.py, census.py.

### F32 | Erasure-optimal rate
Status: Unconditional [PROVED] · Priority: highest  
At M phases use K active sites per M physical slots, twisted Fourier projection and tapered strengths. Any K tones recover N signs with N/(2K)+O_{M,K}(1) component precision. Intersection and counting give the same leading rate with e erasures and f errors, K=M−e−2f≥1.  
Artifacts: REPORT.md, erase.py, erase.log, multi.py, census.py, outbox.jsonl.

### F33 | One missing frequency
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
Projection has both row sums ≤2 by explicit cancellation. At M=4,8,16,32 every single erasure decoded full and one-short tests at 100 trits. 496 signs from any 31 of 32 tones with 20 fractional bits.  
Artifacts: REPORT.md, erase.py, erase.log, multi.py, census.py.

### F8 | Sharp known-length noise limit
Status: Unconditional [PROVED] · Priority: highest  
For z=i, h≥1/√2 and h<1, n≥1, Δ_n=2S/√((t+C)²+S²b²) with n−1 updates. A repeating ++−− prefix and opposite final sheets attain it. Exact sweep at threshold agrees through length 13.  
Artifacts: REPORT.md, sharp.py, sharp.log, distances.py, critical.py, phase.py, decode.py, wave.py, census.py.

### F9 | Optimal peeling
Status: Unconditional [PROVED] · Priority: highest  
In F8, transformed sign boundaries stay farther than Δ_n/2 through step n−1. O(n) arithmetic steps with original-plane final comparison achieve the minimax radius. All 56 near-limit tests passed through n=1000.  
Artifacts: REPORT.md, optimal.py, optimal.log, phase.py, outbox.jsonl, decode.py, wave.py, census.py.

### F10 | Unknown-length minimax
Status: Unconditional [PROVED] · Priority: highest  
For F8 with lengths 0..N, E_N²=(C−1)/(2H_{N−1}H_N). Truncation of a maximizing stack attains it. Prefix stopping achieves radius E_N/2. Sweeps through N=12 and 48 noisy tests through 1000.  
Artifacts: REPORT.md, variable.py, variable.log, distances.py, optimal.py, phase.py, decode.py, wave.py, census.py.

### F14 | Graded mirrors
Status: Unconditional [PROVED] · Priority: highest  
For z=i, any calibrated strengths 1/√2≤h_j<1, F8–F10 apply with successive C_j,S_j and final C_N,S_N. Exact sweeps for 510 fixed and 254 variable length schedules over {5/7,99/100}.  
Artifacts: REPORT.md, graded.py, graded.log, graded_stop.py, graded_stop.log, distances.py, phase.py, decode.py, wave.py, census.py.

### F15 | Optimal strength allocation
Status: Unconditional [PROVED] · Priority: highest  
For F14 with independent closed strength intervals, maximize both spacings by setting earlier strengths to their minima and final strength to its maximum. Follows by monotonicity in each envelope coordinate and last C.  
Artifacts: REPORT.md, graded.py, graded_stop.py, distances.py, phase.py, decode.py, wave.py, census.py.

### F7 | Sharp geometric threshold
Status: Unconditional [PROVED] · Priority: highest  
At z=i, h≥1/√2 gives signed real reflection at least 1/(2√2). Below threshold elliptic powers yield arbitrarily near-zero responses of both signs.  
Artifacts: REPORT.md, critical.py, critical.log, phase.py, outbox.jsonl, decode.py, wave.py, census.py.

### F16 | Critical angle
Status: Unconditional [PROVED] · Priority: highest  
At uniform phase φ the exact uniform sign threshold is cos(dist(φ,πZ)/2). Necessity by elliptic uniform or alternating powers, sufficiency by signed Stokes sectors.  
Artifacts: REPORT.md, outbox.jsonl.

### F17 | Irregular gaps
Status: Unconditional [PROVED] · Priority: highest  
If all phase distances to πZ are ≥2α>0 and h_j≥cos α, the closest-pair search reduces to final splits or last truncations. Optimal decoding persists. Seed 104, 70 exact finite checks.  
Artifacts: REPORT.md, irregular.py, irregular.log, graded.py, distances.py, phase.py, decode.py, wave.py, census.py.

### F19 | Global optimal ten-sheet phase
Status: Unconditional [PROVED] [CERTIFIED ENCLOSURE] · Priority: highest  
For h=4/5, N=10, unique optimum in |cos φ| at 0.127690372850092035918564930801… from two active polynomials. Squared gain 1.11141176556460807755… relative to quarter turn, 160 trits.  
Artifacts: REPORT.md, plan.py, plan.log, certify.py, certify.log, census.py, design.py, design.log, phase.py, distances.py, decode.py, wave.py.

### F21 | Packing-rate optical encoding
Status: Unconditional [PROVED] · Priority: highest  
At z=i, paired taper h=t/(1−16t²), t=2^(-k)/10 gives signed suffix margin 2^(-m)/5, m=ceil(N/2). Every sign word up to length N decodes within complex error 2^(-m)/16. Cubic guard bounds all multiple reflections.  
Artifacts: REPORT.md, taper.py, taper.log, graded.py, phase.py, distances.py, outbox.jsonl, decode.py, wave.py, census.py.

### F22 | Information limit and tests
Status: Unconditional [PROVED] · Priority: highest  
Unit disk packing forces d≤2/(2^(N/2)−1). Taper attains optimal exponent and m+4 fractional bits per component. Even-length sweeps through 12 and 16 tests through N=512 including shorter and empty words.  
Artifacts: REPORT.md, taper.py, taper.log, graded.py, phase.py, distances.py, outbox.jsonl, decode.py, wave.py, census.py.

### F27 | Arbitrary q-state arrays
Status: Unconditional [PROVED] · Priority: highest  
For calibrated positions and q equally spaced amplitudes per site, the q-adic taper attains N log₂ q/(2M)+O_{M,q}(1) fractional bits. Transparent interior sites allowed for odd q. Trailing empty slots define only a padded array.  
Artifacts: REPORT.md, alphabet_run.py, alphabet_run.log, multi.py, census.py.

### F29 | Combined tolerance
Status: Unconditional [PROVED] · Priority: highest  
For F25 and F27, (4/3)Σ(ε_j+h_j η_j)+ν≤1/(5D) suffices in addition to rounding. Binary N=512, M=32, ε=2^−31, gap error 2^−26 radians use 38073051475/51539607552 of budget.  
Artifacts: REPORT.md, tolerance.py, tolerance.log, alphabet_run.py, multi.py, census.py.

### F30 | Power-only recovery with two reference settings
Status: Unconditional [PROVED] · Priority: highest  
For F25 and F27 two calibrated front settings a=1/2,i/2 give exact Stokes inversion from powers. Injective on the disk of radius ρ iff ρ≤(5−√17)/(2√2). Three extra fractional bits suffice in the weak design.  
Artifacts: REPORT.md, power.py, power.log, alphabet_run.py, multi.py, census.py, outbox.jsonl.

### F31 | Detector rounding experiments
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
Seed 519, 112 trits, nine tests through 512 slots. At 32 frequencies, 64 powers at 21 fractional bits for binary and 28 for ternary recovered the arrays.  
Artifacts: REPORT.md, power.py, power.log, alphabet_run.py, multi.py, census.py, outbox.jsonl.

### F35 | Exact sharp erasure norm
Status: Unconditional [PROVED] · Priority: highest  
For r=M−K erasures the exact joint B* for P and PF row sums is a center-row sine product sum. For fixed positive r, B*−1 ~ (2M/π)^(r−1)/(r−1)!. All induced p-to-q norms of A maximized by consecutive rows.  
Artifacts: REPORT.md, bands.py, bands.log, multi.py, census.py.

### F39 | Finite singular-value enclosures
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: highest  
Via e_d(G²)/e_d(G) and √e_d(G²), 36 ratios at 176 trits. M=192,K=96 smallest ratio to leading asymptotic [0.995213685,0.995222152].  
Artifacts: REPORT.md, edge.py, edge.log, multi.py, census.py.

### F49 | Unequal-rectangle prefactor
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: highest  
For odd L and interior aspect fractions, the derivation with Geronimo–Liechty (2.26),(2.34) gives σ_d ~ 2√(r/s)(2sin A/cos B)^(1/4) M^(3/4)e^(−MJ)[(4r/s)√(2κM)]^(d−1)/√((d−1)!). Includes an independent norm argument. Imported asymptotic normalization discrepancy remains to reconcile.  
Artifacts: REPORT.md (A prefactor for unequal rectangles, source link), prefactor.py, prefactor.log, higher.py, higher.log, rect_cert.py, edge.py, multi.py, census.py.

### F50 | Off-arc kernel reduction
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: highest  
Under the same monic inputs the dephased edge kernel has analytic limit H f(x)f(y)/(1−τ(x)τ(y)), H=s/(4r)=τ'(0). Determinant over squared Vandermonde tends to H^(d²). F65 treats even L with the same imported inputs. Growing sublinear excess remains open.  
Artifacts: REPORT.md, prefactor.py, higher.py, rect_cert.py, edge.py, multi.py, census.py.

### F56 | All orders at half size
Status: Unconditional [PROVED] · Priority: highest  
Normalized half-size smallest singular value has an all-order expansion in t=π/M via formal Gaussian transfer. First terms 1−7t/24−59t²/1152−20111t³/414720. Twelve-term evaluation agrees with the million-size display.  
Artifacts: REPORT.md, series.py, series.log, large_final.log, multi.py, census.py.

## High priority

### F69 | Optimal-root displacement
Status: Unconditional [PROVED] · Priority: high  
For the continuous optimizers of F62 the next scaled term is v ξ_i[(2p+1)π²/3−π³(1+c^−2)(ξ_i²+(2p+1)v)/(3c)]/M. Derived by the order-two variational expansion of the anchored inverse trace.  
Artifacts: REPORT.md (First displacement of the optimal continuous samples).

### F7a | Stokes growth and separation rate
Status: Unconditional [PROVED] · Priority: high  
In F8 the period-four envelope achieves H_n. Δ_n=Θ(Λ^−n), Λ+1/Λ=C+1, Λ>1. At threshold 1/(4√2)≤H_{n−1}Δ_n≤2√2. Scaled square tends to S²/(1+S²β²), β=S/(Λ−C/Λ).  
Artifacts: REPORT.md, critical.py, critical.log, phase.py, decode.py, wave.py, census.py.

### F7b | Critical finite enclosures
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Exhaustive cone, flux and maximum checks through n=12. At n=1000 the extremizing squared separation times H_999² lies in [0.9451682368383048,0.9451682368383049], 96 trits.  
Artifacts: REPORT.md, critical.py, critical.log, phase.py, decode.py, wave.py, census.py.

### F5 | Quarter-turn arithmetic decoder
Status: Unconditional [PROVED] · Priority: high  
At h=1/2, z=i, reduction in F9 gives x=2r. Sharp maximum unnormalized denominator norm grows as (4+√7)^n. Recovered 8190 stacks through n=12 and two each at 243 and 1000. D has 200 digits at 243, 823 at 1000.  
Artifacts: REPORT.md, phase.py, phase.log, quarter.py, quarter.log, decode.py, outbox.jsonl, wave.py, census.py.

### F3 | Gaussian residue and noisy recovery
Status: Unconditional [PROVED] · Priority: high  
At h=1/2 and z=(3−4i)/5, reduction modulo 2−i gives x=2r. Length ≤N decodes for complex error <1/D, D=2·9^N·5^(N−1), by Gaussian lattice reduction. 30 product stacks and 243-sheet bit parity decoded (402-digit D, 358 reductions).  
Artifacts: REPORT.md, decode.py, decode.log, wave.py, outbox.jsonl, census.py.

### F4 | Growing transmission ambiguity
Status: Unconditional [PROVED] · Priority: high  
Sign Kronecker products of k triples (1,±1,−1) give at least 2^(k−1) inequivalent stacks with identical transmission and reflected intensity. Exact flux and distinct complex reflections through k=5 at U345 and h=1/2.  
Artifacts: REPORT.md, wave.py, wave.log, census.py.

### F1 | Repeated-block transposition
Status: Unconditional [PROVED] · Priority: high  
In sign-modulated copies of one block, paths returning to their initial channel use off-diagonal entries equally often. Reversing every copy preserves transmission at every phase.  
Artifacts: REPORT.md, census.py, wave.py, outbox.jsonl.

### F2 | First nontrivial binary collision
Status: Unconditional [PROVED] · Priority: high  
At h=1/2 equal gaps, first pair modulo global sign and reversal occurs at n=9. One nonsingleton at 9 and four at 12, zero others through 14.  
Artifacts: REPORT.md, census.py, census.log, outbox.jsonl.

### F24 | Unguarded decoder counterexample
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
With paired magnitudes 2^(−k)/10, a positive first sheet at length 16 gives real reflection in [−0.000039206521,−0.000039206520]. 256 patterns tested at four lengths. No native control.  
Artifacts: REPORT.md, bare.py, bare.log, taper.py, graded.py, phase.py, distances.py, decode.py, wave.py, census.py.

### F28 | Multilevel rounding checks
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Seed 116, 15 tests, q=3,4,5,9,16. At N=512, M=32, the required fractional bits were 25,28,31,38,45. All decisions and grid points forced at 100 trits.  
Artifacts: REPORT.md, alphabet_run.py, alphabet_run.log, multi.py, census.py.

### F36 | Parity correction
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Initial r=2 cosecant expression failed for M=8. Correct B*−1 is cotangent for even M, cosecant for odd M at angle π/(2M). 144-trit checks across 24 parameter pairs.  
Artifacts: REPORT.md, bands.py, bands.log, multi.py, census.py.

### F43 | Rectangular checks
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
BallMatrix.solve and positive eigenvalue moments at 256 trits give 48 enclosures across 24 rectangles, p=1,2 and α=1/3,1/2,2/3.  
Artifacts: REPORT.md, rect.py, rect.log, edge.py, multi.py, census.py.

### F44 | Unequal limiting fractions
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: high  
F45–46 close the exponential rate for p proportional to M. F49–51 and F65–66 give a prefactor with imported monic inputs. Growing sublinear p remains open.  
Artifacts: REPORT.md.

### F47 | Residual-certified rectangle calculations
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Grid midpoint triangular proposal and original interval Gram residual <10^−12 at 12 rectangles through M=384. At α=1/4, β=1/2 and M=384, σ_1 exp(MJ)/M^(3/4) is in [2.214605758,2.215365001].  
Artifacts: REPORT.md, rect_cert.py, rect_cert.log, edge.py, multi.py, census.py.

### F51 | Independent odd-L enclosures
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
12 first-value checks through M=384 and 27 ratios through M=240 via exact Gram contractions with residual control. At M=240,K=60,L=121 d=1 ratio [0.99276524,0.99333239].  
Artifacts: REPORT.md, prefactor.py, prefactor.log, higher.py, higher.log, rect_cert.py, edge.py, multi.py, census.py.

### F54 | Rescaling and direct controls
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Large iteration scaling change restored digits; pointwise tail improved direct checks at M=48,80,128. At M=128 direct/reduced ratio lies in [0.99999999999799,1.00000000000201]. Earlier wider runs retained.  
Artifacts: REPORT.md, large_first.py, large_first.log, large_uniform.py, large.log, large.py, large_final.log, large_check.py, large_check_wide.log, large_check.log, rect_cert.py, edge.py, multi.py, census.py.

### F55 | Second-order residual
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
M=2000000 half block: M²(σ_min/leading−1+7π/(24M)) lies in [−0.505475282753498518692989,−0.505475282753498518692988].  
Artifacts: REPORT.md, large.py, large_final.log, multi.py, census.py.

### F57 | Factorial upper bound
Status: Unconditional [PROVED] · Priority: high  
Gaussian norm bounds and resolvent expansion give |a_j|≤C^j j!, hence positive convergence radius after factorial division.  
Artifacts: REPORT.md (A factorial bound), series.py, multi.py, census.py.

### F58 | Exact 144-term experiment
Status: Unconditional [PROVED] · Priority: high  
All 144 nonconstant computed coefficients are negative. Bivariate and rescaled integer moment recurrences agree through 28. Sign for every j is open.  
Artifacts: REPORT.md, series.py, series.log, growth.log, fastseries.py, fast.log, fast144.log, multi.py, census.py.

### F59 | Large-order candidate and diagnostics
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: high  
Candidate j a_j/a_(j+1)→4G. Actual j=143 gives 3.63333 approximately. Extrapolations near 3.6639 motivate testing this limit. Unscaled factorial quotient reached grid floor, corrected by moving 4^j into rational numerator.  
Artifacts: REPORT.md, ratio.py, ratio.log, ratio80.py, ratio80.log, ratio144.py, ratio144.log, growth.log, fast.log, fast144.log, borel_raw.py, borel_raw.log, borel.py, borel.log, large.py, multi.py, census.py.

### F60 | Truncation residuals
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Even M=12..120, direct Perron vs near-minimum-term truncation. At 120 scaled residual in [−4.2964320048,−4.2964320047]. Unscaled power for omitted term widened to include zero at larger M; compensated computation resolves it. Limiting contribution remains open.  
Artifacts: REPORT.md, residual.py, residual.log, residual_raw.py, residual_raw.log, residual80.log, fast144.log, fast.log, large.py, edge.py, multi.py, census.py.

### F65 | Even L continuation
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: high  
F49 monic-input prediction extends to even L via subtraction of exponentially small principal parts at saturated nodes and one added kernel row. Multiplier exp(−∂J/∂β). This updates the even-L question in F50.  
Artifacts: REPORT.md (Unequal rectangles with even row count), higher_even.py, higher_even.log, prefactor.py, rect_cert.py, edge.py, multi.py, census.py.

### F66 | Even L numerical checks
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
27 independent ratio enclosures. First ratio at M=240,K=60,L=120 is [0.99278552,0.99333879].  
Artifacts: REPORT.md, higher_even.py, higher_even.log, prefactor.py, rect_cert.py, edge.py, multi.py, census.py.

### F70 | Arc-norm convention check
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: high  
Eight odd-L Gram checks of h_K/[s exp(2MU₀)] move toward one across the tested sizes. At M=480,K=120,L=241 ratio [0.9977220558,0.9977220559], whereas exp(ℓ) is [0.4753832851,0.4753832852]. External convention remains open in F49.  
Artifacts: REPORT.md, norm_diag.py, norm_diag.log, rect_cert.py, edge.py, multi.py, census.py.

## Medium priority

### F6 | Subcritical distances
Status: Unconditional [PROVED] · Priority: medium  
Exact closest-pair squared distances for h=1/2 and z=i through 12 by sorted rational sweep. At 4 the minimum is 64/12769.  
Artifacts: REPORT.md, nearest.py, nearest.log, phase.py, phase.log, decode.py, wave.py, census.py.

### F13 | Subcritical sharpness
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: medium  
At h=1/2 and z=i exact large-n minimum separation remains open, including persistence of the long common prefix. Phase optimizing full separation unresolved.  
Artifacts: REPORT.md, nearest.py, nearest.log, phase.py, decode.py, wave.py, census.py.

### F18 | Phase optimization grid
Status: Unconditional [CERTIFIED ENCLOSURE] · Priority: medium  
For h=3/4, 31 phases, n=2..10 the best k were 5,3,24,30,25,30,26,30,26. At n=10 the squared distance gain exceeds 1.137110 and is below 1.137111.  
Artifacts: REPORT.md, angle.py, angle.log, distances.py, phase.py, decode.py, wave.py, census.py.

### F40 | Underflow diagnostic
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: medium  
Direct reciprocal squared evaluation reached grid floor at 192, fixed via inverse ratio at same precision. No declared control.  
Artifacts: REPORT.md, edge_raw.py, edge_raw.log, edge.py, edge.log, multi.py, census.py.

### F48 | Recurrence diagnostics
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: medium  
Initial descending-index mismatch invalidated output. Corrected interval recursion reached M=96 across all families but stalled at M=384 (1536 trits). Residual reformulation F47 resolved those with 464 trits.  
Artifacts: REPORT.md, indexing_fault.py, indexing_fault.log, rect_rate.py, rect_rate.log, rect_cert.py, rect_cert.log, edge.py, multi.py, census.py.

## Low priority

### F11 | Native expression
Status: Unconditional [PROVED] · Priority: low  
Duck FOUR_SEPARATION_243 returned COMPLETED / EXACT_LOG_EXPRESSION, log D=log 2+486 log 3+242 log 5. No control_outcome applies.  
Artifacts: REPORT.md, log.json, log.submitted.json, log.return, log.full, FOUR_SEPARATION_243.json, FOUR_SEPARATION_243.receipt.json, decode.log.

### F12 | Implementation correction
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: low  
First sharp.py test lacked engine import, then failed at n=1 with squared numerator 8 instead of 32. Corrected via normalized determinant. Initial console failures have no separate log.  
Artifacts: REPORT.md, sharp.py, sharp.log, distances.py, critical.py, phase.py, decode.py, wave.py, census.py.

### F20 | Phase certificate diagnostics
Status: Open / Diagnostic [EMPIRICAL / CONJECTURAL] · Priority: low  
2^30 display rounded squared distances to zero. Coarse global dominance and strict shared-endpoint checks failed during development. Narrow crossing comparison and tighter ceiling resolved both.  
Artifacts: REPORT.md, design.py, design.log, certify.py, certify.log, distances.py, phase.py, plan.py, decode.py, census.py, wave.py.

# B ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/RESULTS_INDEX.md 
 # FOUR | Run 105 findings by significance

All entries concern mathematics outside SAM, in particular path spectra, vibrations, inverse problems and numerical analysis. Paths are relative to peers/FOUR in duck_run_20261226T034032Z. Common evidence is REPORT.md, READING_NOTES.md and unchanged samcalc_v3_0.py from ../../reading/01_samcalc_v3_0.py. Probe imports record path and SHA-256 in the first line of their logs. See REPORT.md, Instrument and reproduction. Native returns native8.json and native8B.txt include a trailing wrapper locator. No Duck task was declared a control. Local diagnostics have no engine control_outcome. The outbox.jsonl notes are numbered from one in file order. Shared report source overview.md replaces the earlier lead.md opening. The path audit uses reconcile.py and reconcile.log. The clock, native, inbox, post and search wrappers and .inbox_cursor.json are run infrastructure.

**F105-76 | Globally separating k-rate schedule**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known positive masses ≥m₀ and wall links, final internal compliances ≥r₀>0. Full exact endpoint Laplace matrices at s_l²=2·6^(l−1)/(m₀r₀), l=1…k, separate any two chains differing at ≤2k links by diagonally scaling force-product rows. No length or upper compliance bound.
**Artifacts:** REPORT.md F105-76, positive.py, high.py, high.log, high.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 33–35, 38, positive.log, probe.log.
**Priority:** highest

**F105-77 | Fixed-rate lower bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Unit chain n≥2k+1, known baseline, k≥1, any k−1 fixed positive rates. Arbitrarily small ≤k-link changes and their reflections can have equal full matrices. Hyperbolic sine minor gives local solutions. Thus F105-76 is sharp for nonadaptive lists.
**Artifacts:** REPORT.md F105-77, outbox.jsonl note 35.
**Priority:** highest

**F105-83 | Adaptive advantage**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Finite known positive chain with ≤k positive-final internal changes, k≥3, exact data. One full endpoint Laplace matrix then ≤k−2 adaptive left scalars suffice by dimension reduction. Strict improvement on fixed schedule count when n≥2k+1.
**Artifacts:** REPORT.md F105-83 and F105-81, outbox.jsonl notes 37–38.
**Priority:** highest

**F105-81 | Adaptive triple decoder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known positive masses, baseline, walls, ≤3 positive-final internal changes. Any full first Laplace rate gives at most one candidate per trial triple by upper-right transfer linearity in the middle compliance. One adaptive left scalar separates by rational layer stripping.
**Artifacts:** REPORT.md F105-81, triples.py, triples.log, triples.err, laplace2.py, probe.py, samcalc_v3_0.py, outbox.jsonl notes 37–38, laplace2.err, laplace2.log, probe.log.
**Priority:** highest

**F105-62 | Global two-rate uniqueness**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive known masses and wall links, arbitrary positive internal compliances. Any two different positive Laplace rates applied to exact full endpoint impulse responses distinguish chains differing on ≤4 internal links. Middle elimination gives δr₁=c₁²δr₃/D with strictly decreasing factor.
**Artifacts:** REPORT.md F105-62, laplace2.py, laplace2.log, laplace2.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 26–27 (sign corrected), probe.log.
**Priority:** highest

**F105-63 | Finite decoder with scalar second probe**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-62 with ≤2 altered internal links relative to known baseline. First transfer fixes changes on each trial pair via its diagonal entries. A single adaptive quadratic form at the second rate separates finite candidates by avoiding at most two roots per pair.
**Artifacts:** REPORT.md F105-63, laplace2.py candidates, laplace2.log, laplace2.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-65 | Sharpness and corrected checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-62, five unit masses and baseline. For t=s²>0 sufficiently small u>0 gives mirror aliases by increments (−u/[(2+t(1+u))(2+t)−1],u) on links 1,2. At t=u=1 two candidates reduce to one at t=4. Unequal seven-mass test recovered signed changes −5/7,23/4.
**Artifacts:** REPORT.md F105-65, laplace2.py, laplace2.log, laplace2.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 27, probe.log.
**Priority:** highest

**F105-69 | Four-rate global obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For any four prescribed distinct positive Laplace rates, some positive symmetric 11-mass baseline admits distinct reflected four-link changes with identical full endpoint matrices at every prescribed rate. Fractional changes may be arbitrarily small with baseline chosen accordingly.
**Artifacts:** REPORT.md F105-69 and F105-68, jac.py, jac.log, small.py, sym.py, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 29, positive.log, probe.log, small.log, sym.log.
**Priority:** highest

**F105-70 | Certified four-rate example**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-68 baseline with unit walls and outer masses, squared rates (1,2,3,4)×10^−6, changes 10^−3(z₁,z₂,z₃,1). 360-trit solve_system returns local unique=True with X beginning 14.0295546470163754819 and all residuals enclosing zero.
**Artifacts:** REPORT.md F105-70, bridge.py, bridge.log return and solution, bridge.err, jac.py, small.py, sym.py, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 30, jac.log, positive.log, probe.log, small.log, sym.log.
**Priority:** highest

**F105-71 | Obstruction at every k≥4**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For each k≥4 and any k prescribed different positive rates, a sufficiently long chosen positive symmetric baseline admits indistinguishable reflected changes of ≤k links. Appending k large shunts with unit gaps preserves the simple crossing in the k to k+1 step.
**Artifacts:** REPORT.md F105-71, F105-68 determinant in jac.py, jac.log, small.py, sym.py, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 30, positive.log, probe.log, small.log, sym.log.
**Priority:** highest

**F105-72 | Local three-pair rigidity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed positive symmetric odd chain, three distinct positive Laplace rates. Sufficiently small changes on ≤3 reflected position pairs are distinguishable from their reflection unless symmetric. Spatial Wronskian and strict convexity of ab versus a+b force positive ordered minors.
**Artifacts:** REPORT.md F105-72, sym.py, sym.log, sub.py, sub.log, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 31, positive.log, probe.log.
**Priority:** highest

**F105-75 | Global mirror exclusion at center**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive odd path with symmetric masses and walls and three unequal reflected compliance pairs, innermost touching center. Any three distinct positive rates exclude equality with its reflection. Two pairs anywhere require only two. Nested determinants yield strict convexity.
**Artifacts:** REPORT.md F105-75, outbox.jsonl note 32.
**Priority:** highest

**F105-73 | General three-rate question**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Is global identification possible on any known positive baseline with ≤3 internal compliance changes from the exact full two-port at any three distinct positive Laplace rates? Local and special reflection results in F105-72 and F105-75.
**Artifacts:** REPORT.md F105-72 final paragraph and F105-75, mix.py, mix.log, sym.py, positive.py, probe.py, samcalc_v3_0.py, positive.log, probe.log, sym.log.
**Priority:** highest

**F105-78 | Narrow relative bands**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under F105-76, t_l=T c^(l−1) for any c>1 and sufficiently large T depending only on k,c,m₀,r₀. Uniform normalized determinant limit is a product of two generalized Vandermonde ratios.
**Artifacts:** REPORT.md F105-78, outbox.jsonl notes 33–35.
**Priority:** highest

**F105-79 | Repair of four-rate ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-70 parameter enclosure, squared rates 3,18,108,648. Every endpoint diagonal difference interval excludes zero at 160 trits. Also 200 seed-105 positive integer tests of F105-76 across k=1…8 satisfy all adjacent bounds and determinant positivity.
**Artifacts:** REPORT.md F105-79, high.py, high.log, high.err, positive.py, probe.py, samcalc_v3_0.py, bridge.py, bridge.log solution, bridge.err, jac.py, small.py, sym.py, outbox.jsonl note 35, jac.log, positive.log, probe.log, small.log, sym.log.
**Priority:** highest

**F105-35 | Any two defects on a known chain**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-34 data distinguish any positive chains on a common known mass grid differing on ≤4 links. Thus any ≤2 changed interior springs of either sign relative to a known baseline are recovered by support enumeration. Strict sign of H−2zK rules out four-point collisions.
**Artifacts:** REPORT.md F105-35, outbox.jsonl note 19.
**Priority:** highest

**F105-34 | Low-frequency data as moments**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Arbitrary positive internal links and masses, unit wall compliances. Exact coefficients A₀,B₁,C₂,A₁,B₂ yield R,P₁,P₂,D,J, the first three compliance moments and two ordered pair sums on the cumulative mass grid.
**Artifacts:** REPORT.md F105-34, inverse2.py, inverse2.log, probe.py, samcalc_v3_0.py, outbox.jsonl note 17, inverse2.err, probe.log.
**Priority:** highest

**F105-36 | Uniform direct inverse**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-35 with unit baseline and unit masses. With changes a,b,c to R,P₁,P₂, corrected pair sum d gives spacing (ac−b²)/d for two nonzero changes. Corrected J gives site sum, with adjacent-site fallback when the coefficient vanishes.
**Artifacts:** REPORT.md F105-36, inverse2.py decode, inverse2.log, probe.py, samcalc_v3_0.py, outbox.jsonl note 17, inverse2.err, probe.log.
**Priority:** highest

**F105-37 | First-order ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Six unit masses on unit baseline. Compliance increments (1,2) at (1,4) vs (2,1) at (2,5). Complete two-port series agree through x=ω², and A₂,C₂ agree, yet B₂=±7/5. No control_outcome returned, local exact comparison.
**Artifacts:** REPORT.md F105-37, inverse2.py, inverse2.log examples, probe.py, samcalc_v3_0.py, outbox.jsonl note 18, inverse2.err, probe.log.
**Priority:** highest

**F105-45 | Quadrature drive**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Lossless unit chain n≥2k+1, N=n+1. Endpoint drives q+iσp at θ_l=(2l−1)π/(2N), x=2−2cos θ_l, yield normalized complex response derivative exp(i(2j−n)θ_l) for interior compliance j, equal magnitude at every site.
**Artifacts:** REPORT.md F105-45, tones.py, tones.log, tones.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 21–22, probe.log.
**Priority:** highest

**F105-46 | Nonlinear k-tone stability**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45, ≤k changes with ℓ¹ norm ≤ρ, positive links, τ=2tan(θ_k/2)ρ≤1/4, H=2k/sin(π/N)^(2k−1), 4τH<1. Normalized maximum-modulus error to ℓ¹ inverse constant H/(1−4τH).
**Artifacts:** REPORT.md F105-46, tones.py, tones.log, tones.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 21–22, probe.log.
**Priority:** highest

**F105-47 | Sharp number of tones**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For F105-45 any k−1 distinct fixed angles in (0,π/2) avoiding baseline poles admit arbitrarily small nonzero mirrored changes on ≤k links with equal full endpoint matrices. The k-tone schedule is locally sufficient.
**Artifacts:** REPORT.md F105-47 and F105-46.
**Priority:** highest

**F105-48 | Three-tone noise certificate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45 at n=8,k=3 with changes (1,−2,3)×10^−5 on (1,4,6), radius 6×10^−5. All 34 wrong triples excluded under maximum complex error ≤10^−8 after normalization. Minimum wrong residual ≥23335570×10^−12 vs doubled-noise threshold ≤188802×10^−12.
**Artifacts:** REPORT.md F105-48, tones.py, tones.log, tones.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 22, probe.log.
**Priority:** highest

**F105-60 | Two tones lose global uniqueness**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45, k=2, N=12, equal positive changes cot(π/24)/tan(π/48) on links 1,2 and their reflection give identical full endpoint matrices at both design tones. Nonpole verified by determinant.
**Artifacts:** REPORT.md F105-60, mirror.py, mirror.log, mirror.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 25, probe.log.
**Priority:** highest

**F105-56 | One tone globally**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, unit lossless chain n=N−1, one internal compliance change d>−1 nonzero. Travelling drive (1,exp(iNθ)) at θ=π/(2N) gives Z=e^(2ijθ)d/(1+P_jj d). All sites and strengths identifiable with no pole.
**Artifacts:** REPORT.md F105-56, traveling.py, traveling.log, traveling.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 24, probe.log.
**Priority:** highest

**F105-49 | Exact clustered inverse norm**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45 linearization over differences of real k-sparse signals, d=2k and N≥4d². Exact maximum-modulus to ℓ¹ inverse norm L of F105-49 attained on consecutive links with alternating signs, asymptotic (2N/π)^(d−1)/(d−1)! for fixed d.
**Artifacts:** REPORT.md F105-49, sharp2.py, sharp2.log, sharp2.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 23, probe.log.
**Priority:** highest

**F105-42 | Stable k-defect Taylor inverse**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under F105-41, ≤k changes each, H=(2N)^(2k−1), 64ηH<1. Inverse Lipschitz constant H/(1−64ηH) on transformed coefficients. Radius ρ<1 and 128η(2N)^(k−1)<1 suffice for clipped fixed-support iteration.
**Artifacts:** REPORT.md F105-42, jets.py, jets.log, jets.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 20, probe.log.
**Priority:** highest

**F105-43 | Optimal Taylor order**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-40 model with n≥2k+1, k≥1. Arbitrarily small mirrored k-link changes have equal full two-port data through order k−1 in squared frequency. Order k suffices locally by F105-42.
**Artifacts:** REPORT.md F105-43, outbox.jsonl note 20.
**Priority:** highest

**F105-40 | Transform to position moments**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Unit chain with n masses and N=n+1 links, only internal compliances change. F105-40 analytic transformation of endpoint A,B at x=2−2cosh(z/N) gives derivative exp((2j−n)z/N) at the baseline for each site j.
**Artifacts:** REPORT.md F105-40, jets.py, jets.log, jets.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 20, probe.log.
**Priority:** highest

**F105-8 | Sharp single-drive decoding**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-3 strings k≥2, known labelled ends and model, signed normalized lossless right-end forced compliance, free motion removed. For 0<x≤9^−k minimum spacing Δ=x(1/p₂−1/p₁)~16x²/3, p_j=P_j/P_{j−1}. Worst absolute error strictly below Δ/2 allows unique decoding and equality allows ambiguity.
**Artifacts:** REPORT.md F105-8, lead.md, fixed.py, fixed.log rows 3–7, outbox.jsonl note 6, stable.py, modes_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-7 | End compliance digits**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-3 labelled oriented strings and lossless normalized right-end response away from poles. Relative to all 21, G−G₀=xΣ b_j/p_j for b_j=1 on 12. Linear coefficient counts ones divided by 3, quadratic coefficient (2/3)Σ b_j 9^(j−1) identifies orientation.
**Artifacts:** REPORT.md F105-7, outbox.jsonl fifth note, fixed.py, fixed.log rows 2–7, stable.py, modes_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-3 | One bit per mode**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed-end uniform string of k interleaved 12/21 factors under F105-1. Every mode first present at level j has end magnitude ratio |r|^(3^(k−j)), r one of two reciprocal transformed labels. Exactly k single-mode ratios with calibrated labelled ends recover all orientations, one per level.
**Artifacts:** REPORT.md F105-3, outbox.jsonl second note, modes.py, modes.log rows 2–65, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-2 | Interleaving substitution**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, path determinants with scalar labels and adjacent entries −1. D(W▷V)=P D(Pz−L−R) for nonempty W,V and endpoint minors L,R of W with determinant P. Independent reversal of k known nonpalindromic factors yields 2^(k−1) reflection classes, including length 3^k−1 for repeated 12.
**Artifacts:** REPORT.md F105-2, outbox.jsonl first note, probe.log row 8, probe.py, samcalc_v3_0.py.
**Priority:** highest

**F105-26 | Exact blind spring criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive point masses, fixed ends, unit links except one variable positive spring. Equal in-phase endpoint driving gives stiffness-independent full response iff disconnected free-tip determinants agree. The sum at two distinct settings suffices as rational functions. Equal corrections preserve h in the rigid fusion limit.
**Artifacts:** REPORT.md F105-26, outbox.jsonl notes 12–13.
**Priority:** highest

**F105-27 | Opposite cycle cuts**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under F105-26. For any positive mass list U and m>0 the arms U (2m) reverse(U) m and reverse(U) (2m) U m have identical free-tip determinants by cyclic trace. U=12,m=1 produces F105-22.
**Artifacts:** REPORT.md F105-27, outbox.jsonl note 13, ansatz2.py, ansatz2.log, family.py, slope.py, swap.py, probe.py, samcalc_v3_0.py, family.log, probe.log, slope.log, swap.log.
**Priority:** highest

**F105-28 | Alternating stationary modes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Equal disconnected free-tip polynomials, two positive-mass arms of n sites in F105-26. For κ>0 the n odd modes in ascending order stay fixed and n even modes strictly increase in squared frequency. Equal-end drive excites only stationary modes.
**Artifacts:** REPORT.md F105-28.
**Priority:** highest

**F105-22 | First contrast-specific twins**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed ends and uniform tension as F105-1, X=122211121212, Y=12221221212. X c Y and Y c X coincide at mass ratio 2 for arbitrary single c by equal endpoint compliance differences. Binary c gives both exceptional pairs at 24, first nonuniversal length. Corrects preliminary 26 claim.
**Artifacts:** REPORT.md F105-22, swap.py, swap.log, extend.py, extend.log row 24, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl notes 10–11, census.log, extend.err, probe.log.
**Priority:** highest

**F105-23 | Contrast locus and factorization**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-22 family with diagonal labels 2−x and 2−tx. Difference has x² coefficient −72(t−1)(t−2) with monic coefficient gcd (t−1)(t−2). In independent labels a,b the factor (b−a)((b−2a)²−4) divides the difference.
**Artifacts:** REPORT.md F105-23, slope.py, slope.log, split.py, split.log, swap.py, probe.py, samcalc_v3_0.py, outbox.jsonl eleventh note, probe.log, swap.log.
**Priority:** highest

**F105-24 | Unequal-module reversal criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Path modules with adjacent entries −1 and arbitrary single separators. Equality of rational h=(L−R)/D across modules is necessary and sufficient for all lists to preserve determinant under external reversal with unchanged internal orientations. Separator response reflects.
**Artifacts:** REPORT.md F105-24 and F105-22, swap.py, swap.log, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-32 | Reproducing arm twins**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Equal-E positive arms A,B of n beads. X=A reverse(B), with unit join or rigid tip fusion. Then X c A and reverse(X) c B have equal E at length 3n+1 or 3n respectively for any positive c. Produces the missed pair at 18 and both pairs at 19.
**Artifacts:** REPORT.md F105-32, arm_ext.py, arm_ext.log rows 18–19, arm_moves.py, arms.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 15, arm_ext.err, arm_moves.log, arms.log, probe.log.
**Priority:** highest

**F105-52 | Fixed-end census through 32**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary F105-1 fixed ends modulo reflection. Lengths 23–32 have 152,38,0,250,112,0,600,0,216,996 pairs, one additional quadruple at 26. Four disconnected pairs at 32 from F105-27. Local filter had 243 surplus buckets at 32, no control_outcome returned.
**Artifacts:** REPORT.md F105-52, extend.py, extend.log, extend.err, census.py, probe.py, samcalc_v3_0.py, F105-54 coverage2.py and coverage2.log, arm_ext.py, arm_moves.py, arms.py, census.log, coverage2.err, probe.log, arm_ext.err, arm_ext.log, arm_moves.log, arms.log.
**Priority:** highest

**F105-19 | Constant translation of module bits**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Arbitrary same-depth F105-3 modules joined by single separator labels. Common addition preserving binary bit vectors leaves determinant and separator inverse unchanged wherever defined. Explains 12 of 16 disconnected classes at 26.
**Artifacts:** REPORT.md F105-19, classify.py, classify.log IDs 3–14, modes_lib.py, exceptions.py, exceptions.log, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl ninth note, census.log, probe.log.
**Priority:** highest

**F105-20 | Three-list exchange**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Lists X and Z of identical path modules in arbitrary orientations with common single separator c, Z reversing list order only. Interchange X,Z around reverse(X) or reverse(Z), joining by c. Equal determinant by 2g(de−ah)=0. Explains four disconnected 26-site classes. Extends Run 104 FOUR F1.
**Artifacts:** REPORT.md F105-20, classify.py, classify.log IDs 1,2,15,16, modes_lib.py, exceptions.py, exceptions.log, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl ninth note, census.log, probe.log.
**Priority:** highest

**F105-14 | Prime-length criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-1 with mass contrast variable in an open interval. For N=beads+1 an odd prime with every unit ±2^j, universal spectra determine binary order up to reflection. F105-13 implies f g=0 modulo (2,Z^N−1).
**Artifacts:** REPORT.md F105-14, outbox.jsonl seventh note.
**Priority:** highest

**F105-13 | Contrast derivatives**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary path diagonals z+t w_i, equal polynomial first derivatives at t=0 iff mirror sums match. Given these, quadratic equality iff signed cyclic difference C_d−C_{N−d}=2Δ(F_d G_d) for common/flipped mismatch indicators defined in report.
**Artifacts:** REPORT.md F105-13, perturb.py, perturb.log, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl seventh note, census.log, probe.log.
**Priority:** highest

**F105-1 | Minimal binary spectral twins**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, linear vibrations. Fixed ends, equal spacing, uniform tension and masses in {1,2}. First repeat beyond reflection at eight, 12112212 vs 12212112. Repeat counts 1 and 4 at 8 and 11, zero elsewhere in 2–13. Uniform tension scales ω² proportionally.
**Artifacts:** REPORT.md F105-1, probe.py, probe.log rows 2–13 and header, samcalc_v3_0.py, outbox.jsonl first note.
**Priority:** highest

**F105-5 | Top contrast and spectral crowding**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-3 chain, j≥2. At largest level-j root x_j larger end ratio on U_j exceeds 3(4/3)^(2^(j−1)). Next largest-level root satisfies 0<x_{j+1}−x_j<3/[3^(j−1)(4/3)^(2^(j−1)−1)].
**Artifacts:** REPORT.md F105-5, contrast_fixed.py, contrast_fixed.log rows 2–8, contrast_fixed.err, probe.py, samcalc_v3_0.py, outbox.jsonl fourth note, probe.log.
**Priority:** highest

**F105-29 | Nine-site exception**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Unit springs, binary masses in {1,2}, fixed-free arms through 17. First distinct pair at six, first pair outside F105-27 at nine. Pair counts at 6,8,9,10,12,14,15,16 are 1,2,2,6,21,28,24,66. No control_outcome returned. Local two-point filter had no false matches.
**Artifacts:** REPORT.md F105-29, arms.py, arms.log rows 2–18, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** highest

**F105-68 | Simple positive root certificate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Half gaps (1,X,1,1,1), shunts (X,X,1,X,1), X>0, positions 2–5. Coefficient determinant has one simple positive root between 1 and 15, endpoint values 93093 and −79028898428025. Leading three-column minors positive. Seed 119 and finite binary-gap sweep located the family.
**Artifacts:** REPORT.md F105-68, small.py, small.log, reduce.py, reduce.log, jac.py, jac.log, sym.py, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl notes 28–29, positive.log, probe.log, sym.log.
**Priority:** highest

**F105-18 | Split census and escape from interleaving**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-1 binary model. Half-word grouping by count and weighted index sum with exact coefficient comparisons. Earliest disconnected length 24 (F105-22 corrects preliminary 26 focus), 16 disconnected pairs at 26 among 250 pairs and one quadruple. Resolves F105-12.
**Artifacts:** REPORT.md F105-18, extend.py, extend.log rows by length, extend.err, exceptions.py, exceptions.log row 26, census.py, probe.py, samcalc_v3_0.py, outbox.jsonl notes 8–10, census.log, probe.log.
**Priority:** highest

**F105-82 | Twenty survivors**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Seven unit masses and unit baseline, compliance increments (1,−1,2)×10^−5 on links (1,3,6). All 20 triples feasible at t=s²=1. At t=2 minimum left scalar separation >8×10^−10.
**Artifacts:** REPORT.md F105-82, triples.py, triples.log, triples.err, laplace2.py, probe.py, samcalc_v3_0.py, laplace2.err, laplace2.log, probe.log.
**Priority:** high

**F105-80 | Transfer tolerance to link error**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-76 with d≤2k nonzero differences, transfer entries bounded by H≥1, maximum discrepancy E. Maximum link error ≤2·3^(d−1) H^(2d−1) E/t_min. Sum of internal compliances ≤T₂₁/t permits compact trial search.
**Artifacts:** REPORT.md F105-80, outbox.jsonl note 36.
**Priority:** high

**F105-57 | Projective spacing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-56 model with L=N−2≥3 and θ=π/(2L), off resonance. Angular gap π/L maximizes minimum spacing of L lines. Relative complex errors below sin(π/(2L)) guarantee location, sharp for small signed changes.
**Artifacts:** REPORT.md F105-57, traveling.py, traveling.log, traveling.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 24, probe.log.
**Priority:** high

**F105-30 | Free-tip block reversals**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Join arbitrary orientations of the same positive mass word U by masses 2m, m>0, append m. Reversing copy order preserves E by H₂₂ in F105-20. Includes both nine-site exceptions.
**Artifacts:** REPORT.md F105-30, arm_moves.py, arm_moves.log, arms.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 14, arms.log, probe.log.
**Priority:** high

**F105-53 | Fixed-free census through 25**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary F105-29 arms lengths 18–25 have 165,2,294,112,496,0,1311,76 pairs and 1,0,0,0,0,0,4,0 quadruples. Local filter had 101147 surplus buckets at 25, no control_outcome returned.
**Artifacts:** REPORT.md F105-53, arm_ext.py, arm_ext.log, arm_ext.err, arm_moves.py, arms.py, probe.py, samcalc_v3_0.py, arm_moves.log, arms.log, probe.log.
**Priority:** high

**F105-31 | First disconnected arm class**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary fixed-free arms with unit links. F105-30 connects all pairs through 17. At 18 one of 165 pairs is disconnected. One quadruple is connected. First duplicate move at 12.
**Artifacts:** REPORT.md F105-31, arm_moves.py, arm_moves.log, arm_ext.py, arm_ext.log row 18, arms.py, probe.py, samcalc_v3_0.py, arm_ext.err, arms.log, probe.log.
**Priority:** high

**F105-67 | Symmetric sensitivity sign change**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive symmetric half-path construction in F105-67. Diagonal difference derivative 2t u_i v_i. Seed 91 found negative consecutive minors for k=5,6,7, none for k=2…4 in 4000 trials each. Seed 107 found negative selected minors at 4,5 and none at 3 in 10000 trials.
**Artifacts:** REPORT.md F105-67, sym.py, sym.log, sub.py, sub.log, positive.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 28, positive.log, probe.log.
**Priority:** high

**F105-41 | Certified nonlinear remainder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-40 model, positive links and ℓ¹ change ≤ρ, η=3ρ/N≤1/4. Nonlinear remainder on first 2k transformed coefficients is ℓ¹ to ℓ∞ Lipschitz with constant 64η by edge current and Cauchy estimates.
**Artifacts:** REPORT.md F105-41, jets.py, jets.log, jets.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-33 | Single defect inversion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Positive known masses, unit wall compliances, known positive baseline with ≤1 altered positive internal compliance. Static anti response A₀=2−4/R gives change and mixed slope B₁=2P₁/R−M locates it. Static alone depends only on R.
**Artifacts:** REPORT.md F105-33, outbox.jsonl note 16, inverse2.py, inverse2.log, probe.py, samcalc_v3_0.py, inverse2.err, probe.log.
**Priority:** high

**F105-4 | Direct 80-site readout**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, F105-3 at k=4. All 64 ground-frequency level/orientation combinations give correct inequality and terminal zero containment. Last-level ratios bracketed near 1.01125846 and 0.98886688.
**Artifacts:** REPORT.md F105-4, modes.py, modes.log rows 2–65, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-6 | Initial high-mode bracket superseded**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local observation for F105-5 after 90 bisections at 180 trits. Radius 2^−89 around the last trial can miss part of the 2^−88 bracket. F105-85 corrects the endpoint construction.
**Artifacts:** REPORT.md F105-6, contrast.py, contrast.log rows 7–8, probe.py, samcalc_v3_0.py, outbox.jsonl fourth note, probe.log.
**Priority:** high

**F105-10 | Difference propagation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For F105-7 at x=9^−k, k=1…6, d←d−vxb then b←b+d resolved all 126 responses at 120 trits. At k=6 Δ in [1.88843066075,1.88843066076]×10^−11. Repairs F105-9.
**Artifacts:** REPORT.md F105-9 and F105-10, fixed.py, fixed.log rows 2–7, stable.py, modes_lib.py, probe.py, samcalc_v3_0.py, lead.md, probe.log.
**Priority:** high

**F105-11 | Binary census through 22**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-1 model lengths 8–22, modulo reflection. Counts of two-member spectral classes 1,0,0,4,0,0,12,4,0,22,0,24,56,0,0. No larger class. Every pair connected by interleaving reversals. No control_outcome returned, local two-point filter had zero false positives.
**Artifacts:** REPORT.md F105-11, census.py, census.log rows 2–16, extend.py, extend.log rows 23–26, extend.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-12 | Completeness**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. For arbitrary lengths under F105-1, the initial question of connectivity under interleaving reversals was resolved negatively by F105-18.
**Artifacts:** REPORT.md F105-11 final paragraph, census.py, census.log rows 2–16, extend.py, extend.log rows 23–26, extend.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-17 | Spectral equality without constant intertwiner**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Path adjacency plus g times digit diagonal for 12112212 vs 12212112. FOUR_BEADS_8B COMPLETED with spectral_equality_locus ALL_PARAMETERS and constant_intertwiner_space.dimension 0, invertible_exists false. Ordinary task, no control_outcome returned.
**Artifacts:** REPORT.md F105-17, native_fixed.py, beadsB.json, beadsB.submitted.json, FOUR_BEADS_8B.json, native8B.txt FOUR_BEADS_8B result, outbox.jsonl ninth note.
**Priority:** high

**F105-21 | Orientation derivative census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Lists of m=2…15 signs modulo reversed negation. Reduced path labels z+t(s_i−s_{i+1})/2, independent z,t. Coincidence classes only at 9,12,15 with 2,4,24 respectively by interpolation.
**Artifacts:** REPORT.md F105-21, lifted.py, lifted.log rows 2–31, probe.py, samcalc_v3_0.py, outbox.jsonl eighth note, probe.log.
**Priority:** high

**F105-25 | From repeated ratios to a joint**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Positive h(−1) filter through binary length 16 found three exact reduced h matches after excluding palindromic separator extensions. No control_outcome returned. Local trial A=1 reverse(s)222 s, B=(s12)² matched A1112B vs A122B for 14/63 binary s of length ≤5. B=s121 reverse(s)2 recovered 63/63, generalized in F105-27.
**Artifacts:** REPORT.md F105-25, family.py, family.log, ansatz.py, ansatz.log, ansatz2.py, ansatz2.log, slope.py, swap.py, probe.py, samcalc_v3_0.py, outbox.jsonl note 12, probe.log, slope.log, swap.log.
**Priority:** high

**F105-39 | Corrected inversion checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Unit masses n=3…10 and unit baseline, all ≤2 internal changes from {−3/4,−2/3,−7/12,−1/2,1/2,1,2}. Corrected e coefficient n. Exact inverse matches all inputs, four six-site examples checked by 120-trit repeated certified solves.
**Artifacts:** REPORT.md F105-39, inverse2.py, inverse2.log, inverse2.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 18, probe.log.
**Priority:** high

**F105-44 | Three changes from exact series**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Eight unit masses, changes (1,−2,3)×10^−10 on (1,4,6) with radius 6×10^−10. One support among 35 survived. One nonlinear correction reduced ℓ¹ error from <4.877×10^−20 to <6.577×10^−30.
**Artifacts:** REPORT.md F105-44, jets.py, jets.log, jets.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-51 | Small grids and asymptotic check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-45 linearization, d=2,4,6. Exhaustive N=d+2,d+3,d+4 norm/L within 10^−12 of one. Additional N=4d²,40d²,400d² use F105-49. Norm at d=6,N=9 in [30.4688447668,30.4688447669].
**Artifacts:** REPORT.md F105-51, sharp2.py, sharp2.log, sharp2.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-54 | Construction overlap**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-32 with F105-27 arms and m=1, rigid join and c=2 is always a list reversal. No control_outcome returned. Local assertion of universal disconnection failed at n=18, c=2. Corrected connectivity check for U=12,112,122 accounts for remaining fixed and free exceptions.
**Artifacts:** REPORT.md F105-54, coverage.py, coverage.log, coverage.err, coverage2.py, coverage2.log, coverage2.err, arm_ext.py, arm_moves.py, arms.py, census.py, probe.py, samcalc_v3_0.py, arm_ext.err, arm_ext.log, arm_moves.log, arms.log, census.log, probe.log.
**Priority:** high

**F105-55 | Columnwise extremum test**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-49 linear inverse on full cyclic grid N=4…17, even d=2…N−2. 4649 support representatives in 56 size pairs. Nonconsecutive column-sum upper norm ≤0.667675 L. Consecutive upper within 10^−6 relative to L.
**Artifacts:** REPORT.md F105-55, column.py, column.log, columnB.log, columnB.err, sharp_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-58 | One-tone finite check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-56 and F105-57 at N=5,7,9,12 with d=−7/8,1/5,1,100 at every internal site. All 200 demodulations isolated the true line and enclosed d at 100 trits.
**Artifacts:** REPORT.md F105-58, traveling.py, traveling.log, traveling.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-59 | Small-grid conjecture**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. For even d≥2 and d+2≤N<4d² question whether the F105-49 inverse norm always equals L, and whether consecutive supports maximize each column separately.
**Artifacts:** REPORT.md F105-51 and F105-55, sharp2.py, sharp2.log, sharp2.err, column.py, column.log, columnB.log, columnB.err, sharp_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** high

**F105-61 | Two-tone candidate filter**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, F105-60 reciprocal-change search for 6≤N≤35 with j<l, j+l<N−1, 2l≠N−1. First retained pair at N=12, both changes in [115.88881310,115.88881311]. No control_outcome returned, local checks skip unresolved divisions.
**Artifacts:** REPORT.md F105-61, mirror.py, mirror.log, mirror.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 25, probe.log.
**Priority:** high

**F105-74 | Mixed product probe**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Positive half arrays, common gaps and three selected radial pairs. Mirror diagonal difference equals tΣδ_i p_i by flanking transfer factors. No control_outcome returned. No nonpositive selected determinant for the retained opposite-sign cases in seed 505 trials at half-lengths 3,4,6,10.
**Artifacts:** REPORT.md F105-74, mix.py, mix.log, sym.py, positive.py, probe.py, samcalc_v3_0.py, positive.log, probe.log, sym.log.
**Priority:** high

**F105-85 | Full bracket and reciprocal repair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. F105-5 roots at levels 1…7, 90 bisections and 180 trits. Replacing F105-6 by outward rounding of both exact bracket endpoints leaves A crossing zero at levels 6,7. At 7 B<−3×10^40 gives −1/(3×10^40)<A<0 at the root by AB=1.
**Artifacts:** REPORT.md F105-6 and F105-85, contrast.py, contrast.log, contrast_fixed.py, contrast_fixed.log rows 2–8, contrast_fixed.err, probe.py, samcalc_v3_0.py, outbox.jsonl note 4, probe.log.
**Priority:** high

**F105-9 | Interval dependency failure**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local direct displacement propagation at 120 trits, x=9^−k, k=5 all 21, crossed zero in the denominator despite positive determinant. Repaired by F105-10.
**Artifacts:** REPORT.md F105-9 and F105-10 (console exception), readout.py line 8, readout.log rows 2–5, modes_lib.py, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** medium

**F105-15 | Direct prefix checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary interleaving reversals with two nonpalindromic factors taken up to reflection separately, lengths 8–20 and 26. Signed equation holds for all generated splits, maximum left absolute sum 64 at 26.
**Artifacts:** REPORT.md F105-15, perturb.py, perturb.log rows 2–9, census.py, probe.py, samcalc_v3_0.py, census.log, probe.log.
**Priority:** medium

**F105-38 | Incorrect cross-term coefficient**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local first decoder used n+1 instead of n in e and failed site assertion. F105-39 restores the missing square term.
**Artifacts:** REPORT.md F105-38, inverse.py, inverse.log, inverse.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** medium

**F105-64 | Schur sign error**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, five unit masses with unit links except increments (+1/11,1) at links (1,2). No control_outcome returned. Local one-rate candidate count 1 failed expected 2 due to wrong sign in preliminary relation, corrected in F105-62 and F105-65.
**Artifacts:** REPORT.md F105-64, laplace.py, laplace.log, laplace.err, probe.py, samcalc_v3_0.py, outbox.jsonl notes 26–27, probe.log.
**Priority:** medium

**F105-66 | Selected positive determinants fail**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Products of two unit-value zero-slope starts in each direction at 2k sites, k=2…6. Seed 105, 1000 positive determinants per profile type and k at t=1…k, but negative witnesses throughout after rate-square scaling by 10^−10. No control_outcome returned. Failure of this matrix test leaves full data available.
**Artifacts:** REPORT.md F105-66, positive.py, positive.log, slow.py, slow.log, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** medium

**F105-84 | THREE pilot inversion check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, unbiased ring under THREE T3-65 with θ=N/M bounded away from zero and above by 1+1/M, d=KM→0, k/K in [1,2], nd/M²→B>0. Fast-to-slow odds ratio divided by d tends to θ coth(θ/2), strictly increasing. Slow logit error O_P(d^(1/4)/M).
**Artifacts:** REPORT.md F105-84, ../THREE/REPORT.md T3-65, outbox.jsonl note 39.
**Priority:** medium

**F105-16 | Native payload refusal**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, ordinary native task FOUR_BEADS_8 REFUSED, CONTRACT_REFUSAL, "Supply exactly the declared mathematical fields". No control_outcome returned. Replaced precision_bits with name in F105-17.
**Artifacts:** REPORT.md F105-16, native_input.py, beads.json, beads.submitted.json, FOUR_BEADS_8.json, native8.json (FOUR_BEADS_8 status, refusal, wrapper footer).
**Priority:** low

**F105-50 | Negative lower bound on a squared norm**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. No control_outcome returned. At d=4,N=6 the local interval square-root check failed after a dependent product crossed zero. F105-51 intersects with nonnegative reals before rooting.
**Artifacts:** REPORT.md F105-50, sharp.py, sharp.log, sharp.err, probe.py, samcalc_v3_0.py, probe.log.
**Priority:** low

# C ../../../../Run_107/duck_run_20261226T063656Z/peers/FOUR/RESULTS_INDEX.md 
 # FOUR | Run 107

Shared guide and index sources throughout: overview.md, gap.md, analytic_basis.md, READING_NOTES.md, index.py, SHA256SUMS. All section IDs refer to REPORT.md. outbox.jsonl preserves the same-run handoffs. F40–41 and F47–48 classify the dichotomies and equivalences. The F47–48 analytic basis is in analytic_basis.md and REPORT.md. All native tasks were ordinary submissions. The initial paired disk search stopped at a local assertion and is retained under F13.

**F1 | Interior branch obstruction**  
Status: Unconditional  
SAM arithmetic. Fixed 0<t<1 has limsup energy exponent 1 by nonanalyticity at s=1.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: high

**F2 | Full gamma moment law**  
Status: Unconditional  
SAM arithmetic. Fixed interior weights and each positive fixed derivative at 1 have energy exponent 1 uniformly over pairings.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F3 | Projection invariance**  
Status: Unconditional  
SAM arithmetic. Subtracting any fixed finite endpoint derivative jet with arbitrary fitted coefficients preserves exponent 2Θ−1.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F4 | Moving weight**  
Status: Unconditional  
SAM arithmetic. For 1/2≤t≤1 energy is X^o(1)[X^(2Θ−1)+X(1−t)^2] uniformly.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F5 | Terminal recovery**  
Status: Unconditional  
SAM arithmetic. Overlap integral on [1−X^−α,1] divided by log X tends to (1−Θ−α)_+ for α>0.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F6 | Pointwise recovery**  
Status: Unconditional  
SAM arithmetic. For δ=X^−α the scaled overlap δJ(1−δ) tends to one below the positive-exponent transition 1−Θ and zero above it.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F7 | Energy polynomial roots**  
Status: Unconditional  
SAM arithmetic. Nearest root distance from 1 is X^(Θ−1+o(1)). For Θ<1 precisely one conjugate pair shrinks at power rate.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F8 | Counting measure diagnostic**  
Status: Unconditional  
SAM arithmetic. Exact V,V′ and Gram data at t=1/2,1 and n=256,4096,65536,262144. All eight determinants positive. At 256 V′(1/2)=15/4 and det(1)=140407222. Native symbolic log COMPLETED.  
Artifacts: REPORT.md, samcalc_v3_0.py, path_check.py, path.log, gram.json, gram.submitted.json, gram.return.json (FOUR_GRAM256)  
Priority: medium

**F9 | Independent closure**  
Status: Open / Diagnostic  
SAM arithmetic. Missing the F6 positive limsup near exponent 1/2, equivalently the F41 or F48 arithmetic upper bound at unbounded parameters.  
Artifacts: REPORT.md, READING_NOTES.md, outbox.jsonl  
Priority: highest

**F10 | Slit expansion**  
Status: Unconditional  
SAM arithmetic. Uniformly in a complex tube, V_t=x(log x)^(−1−t)[H_t(1)/Γ(−t)+O(1/log x)]. At 1 the bank integral vanishes.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F11 | Both root pairs**  
Status: Unconditional  
SAM arithmetic. Precisely one simple conjugate pair approaches each endpoint, no others in the tube. Radii asymptotic to √2 L/√X and L²√E_X(1)/(H_1(1)√X), L=log X.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F12 | Ordinary root disks**  
Status: Unconditional  
SAM arithmetic. Five X from 256 to 1048576. Each endpoint bracket width 10^−10, counts 0 and 2. Last terminal lower endpoint 0.1422330694.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, samcalc_v3_0.py  
Priority: high

**F13 | Initial bracket failure**  
Status: Open / Diagnostic  
SAM arithmetic. First paired X=256 terminal unit disk empty. Initial fixed upper bracket caused an assertion and was replaced by expanding search.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14 | Paired root disks**  
Status: Unconditional  
SAM arithmetic. Consecutive pairs, five cutoffs. Each bracket width 10^−10 and counts 0,2. Terminal lower endpoints 1.0356821934 to 0.0998475136. Unit counts and degrees in paired.log.  
Artifacts: REPORT.md, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: high

**F15 | Real selector**  
Status: Unconditional  
SAM arithmetic. Unique local minimum near 1 with displacement asymptotic to −F L⁴/(X H_1(1)²) in multiplicative form. Derivative weighting inverted at log⁵ cost.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F16 | Shell displacement**  
Status: Unconditional  
SAM arithmetic. For 0<λ<1, max n|b_n−1| over X^λ≤n≤X equals X^(Θ+o(1)). Paired boundary case completed in F17–19.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F17 | Euler scaling**  
Status: Unconditional  
SAM arithmetic. At any critical zero, arbitrary varying pairing ratios on the 1/log X scale admit subsequential log kernels |k|≤1/2.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F18 | Convolution cone**  
Status: Unconditional  
SAM arithmetic. Inverse Laplace of z^−m K(z), m≥1, cannot vanish on an interval. Cutoff primitives satisfy |F|≥Q/√2 including tangency.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F19 | Boundary transfer**  
Status: Unconditional  
SAM arithmetic. In the Θ=1/2 case normalized Gaussian tests force paired G oscillation X^(1/2+o(1)) on every logarithmic shell, completing F16.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F20 | Both signs at the critical boundary**  
Status: Unconditional  
SAM arithmetic. In the Θ=1/2 branch, uniform paired M,G,F and n(b_n−1) attain both signs at shell exponent 1/2. Uses Gevrey tests and smooth slit weight.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F21 | Both signs in middle case**  
Status: Unconditional  
SAM arithmetic. For 1/2<Θ<1 gamma detection through a smoothed slit incurs k^−2. Both stationary signs reach exponent Θ.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F22 | Density near 1**  
Status: Unconditional  
SAM arithmetic. Outside SAM, N(1−d,T)≪T^(6d)log^C T for 0≤d≤1/16 from a T² by T product.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F23 | Coarse increment theorem**  
Status: Unconditional  
SAM arithmetic. D increments for h≥Y^(1−δ) equal smooth slit increments to h/log^K Y, any fixed K. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F24 | One-sided stationary law**  
Status: Unconditional  
SAM arithmetic. Both signs of n(b_n−1) have shell exponent Θ even in case Θ=1 via coarse interpolation and phased integration by parts. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F25 | Coarse absorption**  
Status: Unconditional  
SAM arithmetic. E(e^u)≪u^−K|f(u)|+∫v^−K|f(v)|dv+exp((1−c)u) for endpoint F in log variables. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F26 | Actual midpoint**  
Status: Unconditional  
SAM arithmetic. Both signs of n Re(z_n−1) have shell exponent Θ for terminal energy roots. Integrated F25 absorbs midpoint error at Θ=1. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F27 | Arithmetic counts**  
Status: Unconditional  
SAM arithmetic. Fixed ordinary t≥0 integer attracts four roots at primes and two otherwise. Paired extras at reduced pq/(p+q) identify each pair.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F28 | Satellite pair**  
Status: Unconditional  
SAM arithmetic. Extra pair has t=r+a/L+(b+a±i|a|+o(1))/L². At a prime r, a=−r(r+1)log r.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F29 | Integer copies**  
Status: Unconditional  
SAM arithmetic. At every fixed ordinary integer m≥1 two roots have radius X^(Θ−1+o(1)); a local zero can remove at most one pole order.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F30 | Moving Euler saddle**  
Status: Unconditional  
SAM arithmetic. For m=L^(a+o(1)), 1/2<a<1, scaled compensated log tends to −C_a exp((iπ−w)/a) locally in the specified strip.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F31 | Saddle measurement**  
Status: Unconditional  
SAM arithmetic. Gaussian inversion with sinc power gives shifted lower exponent 2(a−β) if β<a. Connects to ../TWO/REPORT.md T23.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F32 | Growing weight rigidity**  
Status: Unconditional  
SAM arithmetic. Shifted subpower energy forces β≥max(a,Θ) and mζ′/ζ=o(L) on moving compact translates. Local principal parts cancel by Cauchy averaging. See ../TWO/REPORT.md T17, T19.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F33 | Envelope characterization**  
Status: Unconditional  
SAM arithmetic. B(a) is exactly the shifted threshold and unshifted envelope exponent is 2B(a)−1. max(a,Θ)≤B(a)≤Θ+a(1−Θ).  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F34 | Individual lower exponent**  
Status: Unconditional  
SAM arithmetic. Every m=L^(a+o(1)), 0≤a<1 has liminf exponent ≥2max(a,Θ)−1. At a=0 the full limit is 2Θ−1.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F35 | Every-sequence limsup**  
Status: Unconditional  
SAM arithmetic. For m=L^(a+o(1)) chosen at all large X, limsup exponent equals 2B(a)−1. Two-bound prefix interpolation and L¹ propagation with local zeros adapt ../TWO/REPORT.md T25–26.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F36 | Growing prime distinction**  
Status: Unconditional  
SAM arithmetic. Uniform ordinary count 4 at primes, 2 otherwise in |t−m|<1/4 for m≤L^(1/2−ε), satellite shift −m(m+1)log m/L, integer pair at most exp(−c√(L log L)). Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F37 | Smooth moving exponent**  
Status: Unconditional  
SAM arithmetic. For m=L^(a+o(1)), 0≤a<1, exponential smoothing yields exact exponent 2max(Θ,a)−1. Raw vs smooth limsup difference 2(B(a)−max(Θ,a)) for a>0.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F38 | Prime satellite transfer**  
Status: Unconditional  
SAM arithmetic. Smoothed count in |t−m|<1/4 is 4 if m+d prime, 2 otherwise when m² log m/L→d positive integer. Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F39 | Tuned double scale**  
Status: Unconditional  
SAM arithmetic. At a tuned bank zero with m+d prime, second pair m+(−d±id+o(1))/L and nearest pair X^(Θ−1+o(1)) with upper exp(−c L loglog L/log L). Uses ../TWO/REPORT.md T21.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F40 | Critical crossover**  
Status: Unconditional  
SAM arithmetic. Dichotomy for m² log m/log X fixed in the limit: normalized smooth log energy diverges off line and otherwise has the F40 profile. F40a maximizer and plateau Ci(π/2), F40b phase estimate and F40c localization.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F41 | Exact integer threshold**  
Status: Unconditional  
SAM arithmetic. N=Z+Σ A_j² against 2^(m²)Z, k=m³. Same fine profile as F40 by Riesz multiplier and integer grid. Any unbounded sequence with the inequality at a fixed positive limiting λ suffices.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F42 | Seven direct grids and sign control**  
Status: Unconditional  
SAM arithmetic. Seven signed ratios below threshold, three unsigned above. Unsigned ratio ≫X/k². Native m=2 X=65536 exact differences from 16 negative and positive respectively, both COMPLETED.  
Artifacts: REPORT.md, samcalc_v3_0.py, integers.py, integers.jsonl, integers.err, N.json, N.submitted.json, Nplus.json, Nplus.submitted.json, FOUR_MARGIN_N.json (FOUR_MARGIN_N), FOUR_MARGIN_NPLUS.json (FOUR_MARGIN_NPLUS), outbox.jsonl  
Priority: high

**F43 | Powerful support and quotient inversion**  
Status: Unconditional  
SAM arithmetic. Exact recurrence using poly(m,log X) X^(2/3) integer operations, no prime source past √X.  
Artifacts: REPORT.md, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err, integers.jsonl, outbox.jsonl  
Priority: high

**F44 | Larger quotient grids**  
Status: Unconditional  
SAM arithmetic. Five direct overlaps match N,Z exactly. Five additional signed grids below threshold, largest X=1073741824 with 65535 quotients.  
Artifacts: REPORT.md, samcalc_v3_0.py, integers.py, integers.jsonl, integers.err, quotient.py, quotient.jsonl, quotient.err, large.py, large2.json, large2.err, large3.json, large3.err, large4.json, large4.err  
Priority: high

**F45 | Positive localization**  
Status: Unconditional  
SAM arithmetic. In off-line branch both signs detected at any selected real part θ>1/2 via shifts of width O(m) and Gaussian tails. See ../THREE/REPORT.md T8a.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F46 | Sparse integer nodes**  
Status: Unconditional  
SAM arithmetic. O(m³ log² m) rational readings rounded from Legendre sites suffice for a one-sided fixed threshold 2^(m²)x on squared positive-direction values.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F47 | Arbitrarily slow site growth**  
Status: Unconditional  
SAM arithmetic. Even l, X=2^l, any w→∞ with w≤log l. One sign on w³+1 rational grid points with exact integer R-th root rounding suffices, even on an unbounded subsequence.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F48 | One cutoff, two integer sums**  
Status: Unconditional  
SAM arithmetic. A²+B²<X D^(2l) for arbitrarily large w and arbitrarily large R at each such w iff RH. Floor √R resolves rate ties and the derivative separates conjugates. Iterated clipped exponent Θ.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: highest

**F49 | Sharp unsigned transition**  
Status: Unconditional  
SAM arithmetic. Sign-free F48 eventually passes for fixed w=2,…,9 and fails for fixed w≥10 by exact binomial comparison.  
Artifacts: REPORT.md, outbox.jsonl  
Priority: high

**F50 | Ten exact one-cutoff evaluations**  
Status: Unconditional  
SAM arithmetic. Ten signed rows below threshold; four unsigned above including (8,2),(9,2) where eventual unsigned behavior reverses. Largest X=2097152.  
Artifacts: REPORT.md, samcalc_v3_0.py, twin.py, twin.jsonl, twin.err  
Priority: high

**F51 | Short prime mesh**  
Status: Unconditional  
Outside SAM. F23 applied to −ζ′/ζ gives prime gaps O(Y^(1−δ)) for some δ>0. Exploratory .99 exponent superseded by existential δ.  
Artifacts: REPORT.md, outbox.jsonl lines 16, 37, ../TWO/REPORT.md T21  
Priority: high

**F52 | Earlier two-sided compression**  
Status: Unconditional  
SAM arithmetic. Absolute signed-sum test via O(log³ X) original grid sites, Markov norm mesh and harmonic summation. F46 gives a one-sided alternative.  
Artifacts: REPORT.md, outbox.jsonl lines 52–54  
Priority: medium

**F52a | Discarded prefix shortcut**  
Status: Open / Diagnostic  
SAM arithmetic. Raw X^d energy at moving m does not give the required control at shorter prefixes by monotonicity alone. F30–31 replace the real-zero counting attempt. F35 corrects the left boundary in the high-frequency transfer.  
Artifacts: REPORT.md, outbox.jsonl lines 27–40, ../TWO/REPORT.md T25–26  
Priority: high

**F52b | Alternate stretched powers**  
Status: Open / Diagnostic  
SAM arithmetic. The exploratory R≈L/log²L and k≈L² design was superseded by F47 with k=l and R=ceil(l/w). No separate computation for the earlier scale.  
Artifacts: REPORT.md, outbox.jsonl lines 55–57  
Priority: low

**F40a | Maximizing phase**  
Status: Unconditional  
SAM arithmetic. For u=4α the first v>0 with v+arg(u+iv)=π maximizes the compensated Euler profile. −D′ decreases from 4/π to zero.  
Artifacts: REPORT.md, outbox.jsonl lines 46–48  
Priority: high

**F40b | Vertical estimate**  
Status: Unconditional  
SAM arithmetic. In the critical branch log|H_m|≤−m² Re E₁(4α+4it log m)/2+o(m²), |t|≤m⁴, with matching asymptotic near the first maximizing phase.  
Artifacts: REPORT.md, outbox.jsonl lines 46–48  
Priority: high

**F40c | Tilt localization**  
Status: Unconditional  
SAM arithmetic. The transform at the maximizing phase concentrates on log x near −D′(α)m² log m. Together with F40b this gives the sharp plateau Ci(π/2) for λ≥4/π in the critical branch.  
Artifacts: REPORT.md, outbox.jsonl lines 46–48  
Priority: high

## Retained individual measurements and local controls

**F8.1 | Gram n=256, t=1/2**  
Status: Unconditional  
SAM arithmetic. V=-161/16, derivative 15/4. Counting-measure Gram upper triangle (2938923/256, -36093/64, 4073/2), determinant 94459162383/4096.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.2 | Gram n=4096, t=1/2**  
Status: Unconditional  
SAM arithmetic. V=-1319/16, derivative 90. Counting-measure Gram upper triangle (81979609/8, -3099142379/256, 474684327/32), determinant 357412009313584967/65536.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.3 | Gram n=65536, t=1/2**  
Status: Unconditional  
SAM arithmetic. V=-46337/64, derivative 22559/16. Counting-measure Gram upper triangle (54225308148275/4096, -6190913696447/256, 11343799991373/256), determinant 1882451754919295438050631/1048576.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.4 | Gram n=262144, t=1/2**  
Status: Unconditional  
SAM arithmetic. V=-149505/64, derivative 4987. Counting-measure Gram upper triangle (1096101149223401/2048, -1128890225676533/1024, 145478814138019/64), determinant 1282821286707857691081760863/1048576.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.5 | Gram n=256, t=1**  
Status: Unconditional  
SAM arithmetic. V=-1, derivative 27. Counting-measure Gram upper triangle (1958, -4148, 80497), determinant 140407222.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py, gram.json, gram.submitted.json, gram.return.json (FOUR_GRAM256)  
Priority: medium

**F8.6 | Gram n=4096, t=1**  
Status: Unconditional  
SAM arithmetic. V=-19, derivative 83. Counting-measure Gram upper triangle (316386, 95238, 32694177), determinant 10334909607678.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.7 | Gram n=65536, t=1**  
Status: Unconditional  
SAM arithmetic. V=14, derivative 861. Counting-measure Gram upper triangle (78774217, -81622234, 17964261636), determinant 1408458455275888256.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F8.8 | Gram n=262144, t=1**  
Status: Unconditional  
SAM arithmetic. V=24, derivative 2458. Counting-measure Gram upper triangle (696770451, -1549205548, 581754300777), determinant 402949168693625960123.  
Artifacts: REPORT.md, path_check.py, path.log, samcalc_v3_0.py  
Priority: medium

**F14.1 | Root brackets X=256**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (3301972583,6310907865), paired (3898502417,10356821934). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14.2 | Root brackets X=4096**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (1324842658,3880052943), paired (1379170255,5312245679). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14.3 | Root brackets X=65536**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (483572334,2459616655), paired (486889158,1974255518). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14.4 | Root brackets X=262144**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (281088447,1900548914), paired (281791302,1376294037). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F14.5 | Root brackets X=1048576**  
Status: Unconditional  
SAM arithmetic. Lower numerators on scale 10¹⁰ at 0 and 1, ordinary (160178899,1422330694), paired (160316908,998475136). Upper numerators one larger. Counts 0 then 2.  
Artifacts: REPORT.md, disks.py, disks.log, disks.err, paired.py, paired.log, paired.err, samcalc_v3_0.py  
Priority: medium

**F42.1 | Colored m=2, X=16**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (1017895,1246910). Unscaled threshold 16. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err  
Priority: medium

**F42.2 | Colored m=2, X=256**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (1149905,17759010). Unscaled threshold 16. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err  
Priority: medium

**F42.3 | Colored m=2, X=65536**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (1901602,14937146756). Unscaled threshold 16. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err, N.json, N.submitted.json, Nplus.json, Nplus.submitted.json, FOUR_MARGIN_N.json (FOUR_MARGIN_N), FOUR_MARGIN_NPLUS.json (FOUR_MARGIN_NPLUS)  
Priority: medium

**F42.4 | Colored m=3, X=19683**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (4579784,2315425439). Unscaled threshold 512. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err  
Priority: medium

**F42.5 | Colored m=4, X=65536**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (12306044,8353723326). Unscaled threshold 65536. Direct and quotient integers agree.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py, quotient.py, quotient.jsonl, quotient.err  
Priority: medium

**F42.6 | Colored m=5, X=390625**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (168432556,94000723785). Unscaled threshold 33554432.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py  
Priority: medium

**F42.7 | Colored m=6, X=46656**  
Status: Unconditional  
SAM arithmetic. Floors of 10⁶ times signed and unsigned energy ratios (35321966,2205969269). Unscaled threshold 68719476736.  
Artifacts: REPORT.md, integers.py, integers.jsonl, integers.err, samcalc_v3_0.py  
Priority: medium

**F44.1 | Quotient m=2, X=16777216**  
Status: Unconditional  
SAM arithmetic. B=65536, powerful sites 8523, distinct quotients 8191, floor(10⁶ N/Z)=2647359.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, quotient.jsonl, quotient.err  
Priority: medium

**F44.2 | Quotient m=3, X=4782969**  
Status: Unconditional  
SAM arithmetic. B=28387, powerful sites 4502, distinct quotients 4373, floor(10⁶ N/Z)=53041748.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, quotient.jsonl, quotient.err  
Priority: medium

**F44.3 | Quotient m=2, X=1073741824**  
Status: Unconditional  
SAM arithmetic. B=1048576, powerful sites 69694, distinct quotients 65535, floor(10⁶ N/Z)=3309471.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, large.py, large2.json, large2.err  
Priority: medium

**F44.4 | Quotient m=3, X=387420489**  
Status: Unconditional  
SAM arithmetic. B=531441, powerful sites 41694, distinct quotients 39365, floor(10⁶ N/Z)=278718555.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, large.py, large3.json, large3.err  
Priority: medium

**F44.5 | Quotient m=4, X=16777216**  
Status: Unconditional  
SAM arithmetic. B=65536, powerful sites 8523, distinct quotients 8191, floor(10⁶ N/Z)=402001366.  
Artifacts: REPORT.md, quotient.py, samcalc_v3_0.py, large.py, large4.json, large4.err  
Priority: medium

**F50.1 | Twin w=2, R=2**  
Status: Unconditional  
SAM arithmetic. X=32. Floors of 10¹² times the signed and unsigned ratios to threshold are 5260726753 and 134970005456.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.2 | Twin w=2, R=4**  
Status: Unconditional  
SAM arithmetic. X=1024. Floors of 10¹² times the signed and unsigned ratios to threshold are 30961956 and 3421149593.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.3 | Twin w=2, R=8**  
Status: Unconditional  
SAM arithmetic. X=262144. Floors of 10¹² times the signed and unsigned ratios to threshold are 936 and 370107.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.4 | Twin w=3, R=3**  
Status: Unconditional  
SAM arithmetic. X=1024. Floors of 10¹² times the signed and unsigned ratios to threshold are 152235374 and 17327574402.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.5 | Twin w=3, R=6**  
Status: Unconditional  
SAM arithmetic. X=1048576. Floors of 10¹² times the signed and unsigned ratios to threshold are 23975 and 43734441.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.6 | Twin w=6, R=3**  
Status: Unconditional  
SAM arithmetic. X=524288. Floors of 10¹² times the signed and unsigned ratios to threshold are 3436864 and 219776301701.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.7 | Twin w=8, R=2**  
Status: Unconditional  
SAM arithmetic. X=131072. Floors of 10¹² times the signed and unsigned ratios to threshold are 24733615 and 4146187706921.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.8 | Twin w=9, R=2**  
Status: Unconditional  
SAM arithmetic. X=524288. Floors of 10¹² times the signed and unsigned ratios to threshold are 6774970 and 10741048694569.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.9 | Twin w=16, R=1**  
Status: Unconditional  
SAM arithmetic. X=131072. Floors of 10¹² times the signed and unsigned ratios to threshold are 30473616 and 335302895441992.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

**F50.10 | Twin w=10, R=2**  
Status: Unconditional  
SAM arithmetic. X=2097152. Floors of 10¹² times the signed and unsigned ratios to threshold are 1785212 and 29054693444550.  
Artifacts: REPORT.md, twin.py, twin.jsonl, twin.err, samcalc_v3_0.py  
Priority: medium

# E ../../../../Run_108/duck_run_20261226T080141Z/peers/THREE/RESULTS_INDEX.md 
 # THREE | Run 108 result register

Ordinary RH via base-54 digits and paired histories. Read T87 first for the two-integer receiver. Equivalences and implications include the conditions stated in their sections. The estimate in T87b remains open. Section numbers refer to REPORT.md. The retained source for previous T numbers is ../../../../Run_107/duck_run_20261226T063656Z/peers/THREE/REPORT.md. Reading and operation sources are mapped in READING_NOTES.md. The ten native tasks completed without control_outcome. Full returns are in native_evidence/. Local finite checks are distinguished from engine returns in the report.

### T1 | Uniform geometric quadrature
Status: Unconditional  
Quadrature bounds hold uniformly for all prefixes of a geometric grid.  
Artifacts: REPORT.md §T1  
Priority: high

### T2 | Arbitrarily small fixed sampling exponent
Status: Unconditional  
The lcm discrepancy exponent is accessible on grids with any fixed positive sampling exponent.  
Artifacts: REPORT.md §T2  
Priority: highest

### T3 | Integer grid and retained sample check
Status: Unconditional  
Retained digit rows check integer grid rounding.  
Artifacts: REPORT.md §T3, grid.json, grid.py, grid.return, grid.submitted.json, grid.tsv, native_evidence/  
Priority: high

### T4 | Fixed finite hitting sets when the edge is attained
Status: Unconditional  
An attained off-line edge gives bounded hitting grids by a uniform trigonometric approximation.  
Artifacts: REPORT.md §T4  
Priority: high

### T5 | Two integer sums detect an unattained edge as well
Status: Unconditional  
Two power-weighted moments yield a criterion covering an unattained edge.  
Artifacts: REPORT.md §T5, moments.py, moments.tsv  
Priority: highest

### T6 | Separating the signs
Status: Unconditional  
The weighted absolute first and second moments have explicit logarithmic rates.  
Artifacts: REPORT.md §T6  
Priority: high

### T7 | A single integer inequality with an exact critical limit
Status: Unconditional  
A central binomial normalization gives a critical limit for an integer digit-energy test.  
Artifacts: REPORT.md §T7  
Priority: highest

### T8 | Energy location and one half comparison
Status: Unconditional  
The energy location concentrates at 2Θ/(1+2Θ), with Gaussian fluctuations on RH.  
Artifacts: REPORT.md §T8  
Priority: high

### T9 | Consecutive quotient law and dilation law
Status: Unconditional  
The consecutive normalized quotient tends to exp(p(2Θ))/4.  
Artifacts: REPORT.md §T9  
Priority: highest

### T10 | Pascal averaging of a binary walk
Status: Unconditional  
Pascal averaging acts directly on the Run 107 bit walk.  
Artifacts: REPORT.md §T10  
Priority: high

### T11 | Unsigned binary carries on every short window
Status: Unconditional  
Unsigned comparisons support a short-window carry test.  
Artifacts: REPORT.md §T11  
Priority: high

### T12 | A local test with unknown starting height
Status: Unconditional  
Local recentering removes the unknown initial height.  
Artifacts: REPORT.md §T12  
Priority: high

### T13 | Exact retained checks and synthetic changes
Status: Unconditional  
Exact digit checks include synthetic changes of the input.  
Artifacts: REPORT.md §T13, local.log, local.py  
Priority: high

### T14 | A positive filter for all critical ordinates up to T
Status: Unconditional  
A positive convolution filter suppresses low critical frequencies.  
Artifacts: REPORT.md §T14  
Priority: high

### T15 | Critical oscillation in a log interval of length O(log log log X)
Status: Unconditional  
Short logarithmic intervals support a critical oscillation estimate.  
Artifacts: REPORT.md §T15  
Priority: high

### T16 | Two raw prefix energies at one cutoff
Status: Unconditional  
Two raw prefix energies suffice for the indicated comparison.  
Artifacts: REPORT.md §T16  
Priority: highest

### T17 | The fixed pair and the fixed peak threshold
Status: Unconditional  
The fixed-pair overlap distinguishes the peak threshold.  
Artifacts: REPORT.md §T17  
Priority: high

### T18 | The critical edge with complete paired tails
Status: Unconditional  
The critical-edge argument extends to complete tails.  
Artifacts: REPORT.md §T18  
Priority: high

### T19 | Plateau control on actual paired histories
Status: Unconditional  
Actual paired histories have a quantified plateau estimate.  
Artifacts: REPORT.md §T19, rectangle.json, rectangle.log, rectangle.py, rectangle.return, rectangle.submitted.json, native_evidence/  
Priority: high

### T20 | Random processing near completion
Status: Unconditional  
The last random omissions admit a separate analysis.  
Artifacts: REPORT.md §T20  
Priority: high

### T21 | Uniform terminal paths and deterministic ranks
Status: Unconditional  
Terminal paths are controlled uniformly across deterministic ranks.  
Artifacts: REPORT.md §T21  
Priority: high

### T22 | Typical higher-order coefficients of random omission
Status: Unconditional  
Higher-order random omission coefficients have typical scales.  
Artifacts: REPORT.md §T22  
Priority: high

### T23 | Sign reversals at every degree
Status: Unconditional  
The sign reversal construction extends across degrees.  
Artifacts: REPORT.md §T23, bracket0.json, bracket0.return, bracket1.json, bracket1.return, native_evidence/  
Priority: high

### T24 | Recovering the completed exponent by partial reinsertion
Status: Unconditional  
Partial reinsertion recovers the exponent of the completed history.  
Artifacts: REPORT.md §T24  
Priority: high

### T25 | Fluctuations in the sign transition and the effect of pairing
Status: Unconditional  
Pairing changes the fluctuations near transition.  
Artifacts: REPORT.md §T25  
Priority: high

### T26 | A spacing-independent dilation inequality
Status: Unconditional  
Dilation bounds avoid a spacing assumption.  
Artifacts: REPORT.md §T26  
Priority: high

### T27 | Balanced random prefixes at the same rank
Status: Unconditional  
Balanced prefixes can be compared at a common processing rank.  
Artifacts: REPORT.md §T27  
Priority: high

### T28 | Four raw equal-rank energies, without randomization
Status: Unconditional  
Four deterministic equal-rank energies remove the sampling choice.  
Artifacts: REPORT.md §T28  
Priority: highest

### T29 | One ordinary prefix at the square-root boundary
Status: Unconditional  
The ordinary prefix has a separate square-root boundary.  
Artifacts: REPORT.md §T29  
Priority: high

### T30 | A resonance criterion for narrow omissions
Status: Unconditional  
Narrow omissions admit a resonance condition.  
Artifacts: REPORT.md §T30  
Priority: high

### T31 | A bounded collection of omission intervals removes the phase restriction for a finite isolated edge
Status: Unconditional  
Boundedly many intervals can remove the phase condition at a finite isolated edge.  
Artifacts: REPORT.md §T31  
Priority: high

### T32 | Power saving by a wider omission band with no isolated-edge assumption
Status: Unconditional  
Wider bands give a power saving without an isolated edge.  
Artifacts: REPORT.md §T32  
Priority: highest

### T33 | Long short intervals for the ordinary Möbius function
Status: Unconditional  
The short interval estimates transfer to ordinary Möbius sums.  
Artifacts: REPORT.md §T33  
Priority: high

### T34 | Realizing a suppressing prefix when Θ=1
Status: Unconditional  
The endpoint Θ=1 admits a suppressing prefix.  
Artifacts: REPORT.md §T34  
Priority: high

### T35 | An arithmetic criterion using only the last overlap block
Status: Unconditional  
The last overlap block yields a criterion by optimization over subsets.  
Artifacts: REPORT.md §T35  
Priority: highest

### T36 | Convex reduction with an absolute rounding error tending to zero
Status: Unconditional  
Fractional optimization has a vanishing absolute rounding error.  
Artifacts: REPORT.md §T36  
Priority: high

### T37 | A single construction without any spectral inputs
Status: Unconditional  
A construction eliminates spectral inputs.  
Artifacts: REPORT.md §T37  
Priority: high

### T38 | Minimum count for a terminal energy reduction
Status: Unconditional  
Off RH the minimum omitted count for halving is X^(aΘ+o(1)).  
Artifacts: REPORT.md §T38  
Priority: highest

### T39 | Initial segments and a two-cutoff test
Status: Unconditional  
Initial segments versus unrestricted subsets at adjacent powers of two give an equivalence.  
Artifacts: REPORT.md §T39  
Priority: highest

### T40 | What a mean-square trigonometric approximation would predict
Status: Open / Diagnostic  
Mean-square trigonometric predictions are separated from unconditional bounds.  
Artifacts: REPORT.md §T40  
Priority: high

### T41 | Finite minimization over the terminal band
Status: Unconditional  
Terminal minimization extends through X=2^37.  
Artifacts: REPORT.md §T41, band_oracle.cpp, certify.log, certify.py, certify_bug.log, certify_bug.py, gainHIGH.json, gainHIGH.return, gainLOW.json, gainLOW.return, largebox.log, largebox.py, next.log, rankcheck.py, scan.cpp, scan.log, scan35.log, scan37.log, scan_bug.cpp, terminal.py, terminal.tsv, native_evidence/  
Priority: highest

### T42 | A subpower batch with a factor-four law per interaction order
Status: Unconditional  
A subpower batch exhibits a factor-four interaction law.  
Artifacts: REPORT.md §T42  
Priority: high

### T43 | Critical integrated estimate with a power saving in the logarithm
Status: Unconditional  
The critical integrated bound saves a power of the logarithm.  
Artifacts: REPORT.md §T43  
Priority: high

### T44 | One deterministic polylogarithmic batch and its exact response curve
Status: Unconditional  
The normalized batch response on RH is R through one and 1+log R above one.  
Artifacts: REPORT.md §T44  
Priority: highest

### T45 | Uniform pole cancellation by a bounded causal operator
Status: Unconditional  
A causal operator cancels the selected poles uniformly.  
Artifacts: REPORT.md §T45  
Priority: high

### T46 | A local estimate for reciprocal zeta at the critical saddle
Status: Unconditional  
A local reciprocal-zeta bound controls the critical saddle.  
Artifacts: REPORT.md §T46  
Priority: high

### T47 | Phase separation for arbitrary dense subsets
Status: Unconditional  
Phase separation applies to dense subsets.  
Artifacts: REPORT.md §T47  
Priority: high

### T48 | Full leading term for the signed energy
Status: Unconditional  
The signed energy admits a leading term.  
Artifacts: REPORT.md §T48  
Priority: high

### T49 | The polynomial exponent on both sides of the transition
Status: Unconditional  
The batch energy exponent is 2 max(Θ,b)−1.  
Artifacts: REPORT.md §T49  
Priority: highest

### T50 | One sign test using integers only
Status: Unconditional  
The integrated batch sign can be tested by integers.  
Artifacts: REPORT.md §T50  
Priority: highest

### T51 | Opposite signs in fixed windows after moving omissions
Status: Unconditional  
Moving omissions preserve opposite signs in fixed windows.  
Artifacts: REPORT.md §T51  
Priority: high

### T52 | Finite integer sign sweep
Status: Unconditional  
Finite integer signs are swept across cutoffs.  
Artifacts: REPORT.md §T52, check_sign.log, check_sign.py, sign.cpp, sign1.tsv, sign2.tsv, sign3.tsv  
Priority: high

### T53 | How the pairing changes the critical singularity
Status: Unconditional  
Consecutive pairing changes the branch at the critical point.  
Artifacts: REPORT.md §T53  
Priority: high

### T54 | A resolved sign transition at the critical batch size
Status: Unconditional  
A scaled profile resolves the critical batch transition.  
Artifacts: REPORT.md §T54  
Priority: highest

### T55 | The two outer signs and the exact crossing count
Status: Unconditional  
Outer signs fix the crossing count.  
Artifacts: REPORT.md §T55  
Priority: high

### T56 | A constant displacement between the two crossings
Status: Unconditional  
The two crossing locations have a constant displacement.  
Artifacts: REPORT.md §T56, crossing.log, crossing.py, shift0.json, shift1.json, native_evidence/  
Priority: highest

### T57 | A sharper integrated bound under RH
Status: Unconditional  
RH implies a strengthened integrated bound.  
Artifacts: REPORT.md §T57  
Priority: high

### T58 | Removing the smoothing in integrated observations
Status: Unconditional  
Integrated observations can dispense with smoothing.  
Artifacts: REPORT.md §T58  
Priority: high

### T59 | A sign criterion with no omissions, using only integer division
Status: Unconditional  
A completed consecutive history with bitlength of bitlength depth gives a terminal sign criterion.  
Artifacts: REPORT.md §T59  
Priority: highest

### T60 | The sharp coefficient of log log X on RH
Status: Unconditional  
The critical log log coefficient is sharp.  
Artifacts: REPORT.md §T60  
Priority: high

### T61 | Why the integer staircase has two early reversals
Status: Unconditional  
Two simple real roots in (1/2,1) control reversals at linear depth.  
Artifacts: REPORT.md §T61, certD.log, certD.py, discrete.log, discrete.py  
Priority: highest

### T62 | A two-term law for the last negative depth at every X
Status: Unconditional  
The last negative depth has a log X term and a multiplicity-dependent log log X term.  
Artifacts: REPORT.md §T62  
Priority: highest

### T63 | Five adjacent sublinear depths at a single cutoff
Status: Unconditional  
Five adjacent registers probe the sublinear depth regime.  
Artifacts: REPORT.md §T63  
Priority: high

### T64 | Reading Θ from the signs at one cutoff
Status: Unconditional  
Sign changes recover Θ by an equation for the dominant pole.  
Artifacts: REPORT.md §T64  
Priority: highest

### T65 | Uniform local rotation without a pole spacing hypothesis
Status: Unconditional  
Local rotation is uniform without prescribed pole separation.  
Artifacts: REPORT.md §T65  
Priority: high

### T66 | An arbitrarily slowly growing number of signs suffices
Status: Unconditional  
Any divergent budget of terminal signs suffices asymptotically.  
Artifacts: REPORT.md §T66  
Priority: highest

### T67 | A direct decoder with two summation rules
Status: Unconditional  
Two summation rules yield a direct angle decoder.  
Artifacts: REPORT.md §T67  
Priority: highest

### T68 | Return to Run 107 T35a using only unsigned two-step defects
Status: Unconditional  
Run 107 T35 comparisons determine the coarse walk exactly.  
Artifacts: REPORT.md §T68  
Priority: highest

### T69 | Removing the log-cubed buffer with the finer bit
Status: Unconditional  
The finer bit gives all-site positivity under RH with one-sided carried division.  
Artifacts: REPORT.md §T69  
Priority: highest

### T70 | A bounded-error law for the last negative depth from unsigned bits
Status: Unconditional  
The last negative depth from the fine stream is 2a* log X+O(1) off RH.  
Artifacts: REPORT.md §T70  
Priority: highest

### T71 | Sparse recovery of Θ from the two-step comparisons
Status: Unconditional  
Sparse sign recovery applies to unsigned comparisons even without an attained edge.  
Artifacts: REPORT.md §T71  
Priority: highest

### T72 | Strong quadratic variation and threshold events
Status: Unconditional  
Strong quadratic variation controls hysteretic events.  
Artifacts: REPORT.md §T72  
Priority: highest

### T73 | A bound on the total weight of every terminal optimizer
Status: Unconditional  
The total weight of an optimizing subset satisfies a bound.  
Artifacts: REPORT.md §T73  
Priority: high

### T74 | Exact terminal energy exponent when high zeros approach the line
Status: Unconditional  
When the high-zero limsup is 1/2 the optimized exponent is a(2Θ−1).  
Artifacts: REPORT.md §T74  
Priority: highest

### T75 | Finite register checks through 2^34
Status: Unconditional  
Finite register checks reach 2^34.  
Artifacts: REPORT.md §T75, harm.cpp, harm.tsv, harm2.tsv, harmcheck.log, harmcheck.py  
Priority: high

### T76 | Base-54 digit acquisition and arithmetic checks
Status: Unconditional  
The exact digit sweep reaches 549755813888 with no ambiguous floors after correction.  
Artifacts: REPORT.md §T76, digit19.log, digit19.tsv, digitband.cpp, digitband_bug.cpp, digitcheck.py, digitlut.py, digits19.log, log2.json, log54.json, lut72.dat, pilotdigit.tsv, testdigit.tsv, native_evidence/  
Priority: highest

### T77 | Finite strong variation and the effect of a phase shift
Status: Unconditional  
The actual and phase-averaged counts differ substantially in the last block.  
Artifacts: REPORT.md §T77, phaseprofile.py, phaseprofile.tsv, variation.py, variation.tsv, variation_first.py, variation_idx.py, variation_idx.tsv, varpath.tsv  
Priority: high

### T78 | Two large opposite excursions at the same dyadic boundary
Status: Unconditional  
Opposite excursions occur near common binary boundaries on RH.  
Artifacts: REPORT.md §T78  
Priority: highest

### T79 | A family of exact variation exponents
Status: Unconditional  
Strong p-variation has the stated exponent over the indicated range of p.  
Artifacts: REPORT.md §T79  
Priority: highest

### T80 | A corrupted two-step comparison reverses a whole stretch
Status: Unconditional  
A comparison error can reverse a full interval of steps.  
Artifacts: REPORT.md §T80  
Priority: high

### T81 | A known-frequency control for the two-angle decoder
Status: Open / Diagnostic  
A known-frequency signal checks the two-angle recovery formula.  
Artifacts: REPORT.md §T81, control_angle.log, control_angle.py, control_stream.log, control_stream.py  
Priority: high

### T82 | An integer area test with one addition per even sample
Status: Unconditional  
Either one-sided area bound suffices and RH gives even-site mean square below 1/128.  
Artifacts: REPORT.md §T82  
Priority: highest

### T83 | One predetermined comparison per site, with only one sign visible
Status: Unconditional  
A single lowbit threshold and cubic hit weight recover exponent 4Θ−1 with a linear floor.  
Artifacts: REPORT.md §T83  
Priority: highest

### T84 | Arbitrarily small positive sampling exponent with a single prescribed sign
Status: Unconditional  
Any fixed positive sampling exponent suffices for deterministic one-sign recovery.  
Artifacts: REPORT.md §T84  
Priority: highest

### T85 | A uniform tail bound for the digit comparisons
Status: Unconditional  
On RH the square root of the height has a bounded exponential moment and the full score has linear order.  
Artifacts: REPORT.md §T85  
Priority: highest

### T86 | Exact structure of the hit runs and a receiver without a site counter
Status: Unconditional  
Forced runs give sharp universal charge bounds verified through length 256.  
Artifacts: REPORT.md §T86, rungaps.log, rungaps.py  
Priority: highest

### T87 | Counting all-one substrings by addition alone
Status: Unconditional  
Counting all-one substrings yields exponent 2Θ and an RH equivalence with a two-integer receiver.  
Artifacts: REPORT.md §T87, digit18.tsv, digit19.tsv, log2.return, log54.return, margins108.log, margins108.py, runwords.log, runwords.py  
Priority: highest

### T87b-open | Independent signed or run-length estimate
Status: Open / Diagnostic  
Derive a subpower excess over linear total squared run length on an unbounded sequence directly from the digit source.  
Artifacts: REPORT.md §T87b
Priority: highest

