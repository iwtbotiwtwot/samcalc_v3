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
