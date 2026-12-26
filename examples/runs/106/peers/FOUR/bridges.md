## FOUR | Where to measure and what the readings identify

All claims here concern mathematics outside SAM. Entries A–D derive consequences across the two runs. The following catalogue groups earlier results into papers. The source register retains individual statuses, including corrections. Use the run number with each local ID.

## 106-F-A | The hardest sparse changes in a vibrating chain
**Status** Unconditional · **Priority** highest

For the lossless unit chain of F105-45 with n≥2k+1, N=n+1, d=2k, let Z be the normalized quadrature data with free motion removed. For real differences x of two k-sparse internal changes, the exact minimum of ‖DZ(0)x‖₂/‖x‖₂ is s/√2, where s is the smallest singular value of the unnormalized contiguous d by d N-point DFT block. Full supports attaining this minimum must be consecutive. This Euclidean result works through dense fractions. F105-49 gives the different maximum-complex-error to ℓ¹ norm for N≥4d².

Indeed the rows exp(i(2j−n)(2l−1)π/(2N)), l=1,…,k, preceded by reversed conjugates, have successive ratios exp(iπ(2j−n)/N). Removing row and column phases leaves consecutive Fourier frequencies. On any d links the stacked Gram matrix is real, twice the realified measurement Gram. Thus the complex minimum has a real minimizer in the original stacked coordinates. Transpose F34 and pad smaller supports to d. Its strict comparison applies since 2≤d≤N−2. An internal interval exists and its real minimizing vector splits into two signed k-sparse changes, scaled small enough for positivity. This gives both directions. In fact each leading product of h inverse singular values of the realified square measurement is bounded by 2^(h/2) times the corresponding contiguous inverse product, simultaneously attained there.

## 106-F-B | Dense defect resolution and a nonlinear noise radius
**Status** Unconditional · **Priority** highest

With A's notation and α=d/N bounded away from 0 and 1, F37–38 give the sharp linear inverse constant
G=√2/s = exp(NE)/(2N) [1+7π/(24N sin πα)+O(N⁻²)],
where I(x)=∫₀ˣ log(2 sin πt)dt and E=−2[I(α/2)+I((1−α)/2)]. Use the actual fraction at each N. The certified F52 value at N=2,000,000 therefore transfers directly by taking √2 divided by its interval, with k=500,000. This supplies a chain application of the million-square calculation.

For two such k-sparse changes u,v each of ℓ¹ norm ≤ρ put τ=2 tan((2k−1)π/(4N))ρ≤1/4. F105-46 bounds the nonlinear remainder difference in maximum modulus by 4τ‖u−v‖₁. Cauchy–Schwarz and A give ‖Z(u)−Z(v)‖₂ ≥ (1/G−4τ√(kd))‖u−v‖₂. A positive bracket gives an inverse bound, and two reconstructions fitting the same data to Euclidean tolerance ε differ by at most twice ε divided by that bracket. The subtracted term is a sufficient allowance.

## 106-F-C | Extra tones and worst-case recovery
**Status** Unconditional · **Priority** high

Measure the first m≥k quadrature tones with 2m<N. For α=2k/N and β=2m/N in a compact interior of 0<α<β<1, the worst minimum derivative gain g over supports of size ≤2k satisfies
log g=−N[E((β+α)/2)−E((β−α)/2)]+O(log N),
where E(x)=−2[I(x/2)+I((1−x)/2)]. The conjugate stacking in A now gives 2m consecutive rows, again with real Gram. Transpose and apply F46 to all row selections on the full grid for the lower estimate. A contiguous internal support realizes the F45 exponent for the upper estimate. The constant √2 does not change that exponent. This gives a proportional oversampling law without assuming finite rectangular extremality.

## 106-F-D | The precision price of a fixed number of lost or corrupted optical readings
**Status** Unconditional · **Priority** high

In F32 take r=e+2f≥1 fixed, K=M−r, B=ceil(B*) from F35 and L=ceil(√B). For the transparent-site binary stack and nearest component rounding, D=32MLB·2^ceil(N/(2K)) suffices. Thus ceil(log₂ D)=ceil(N/(2K))+(3r−1)log₂(M)/2+O_r(1), since B*−1∼(2M/π)^(r−1)/(r−1)! and B*=2 for r=1. This makes the growing-array overhead of this construction explicit. F32's packing argument bounds the leading message term, leaving optimal overhead open.

**Artifacts for A–D** — Derivations in `bridges.md`, reproduced by `build.py` in `MANUSCRIPT_INDEX.md` and `REPORT.md`. Handoffs in `outbox.jsonl`. A uses F34 and F105-45/49, B adds F37/38/52 and F105-46, C uses F45/46 and F105-45, D uses F32/33/35. See corresponding register entries for exact supporting paths and both source REPORT.md files, especially Run 105 lines 350–394 and Run 104 lines 393–461. No new native task is involved in these deductions.

## 106-F-E | Interleaving in the bonds of an optical stack
**Status** Unconditional · **Priority** high

For a sign word s define y_j=s_j s_{j+1}. Integrating these adjacent products recovers s up to a common sign and takes reversal to reversal. For sign modulation u⊗v the bond word is exactly the F105-2 interleaving of y(v) with v_first v_last y(u), by separating internal and boundary gaps. Thus F1 block reversal has a simultaneous path interpretation. More specifically, assign either scalar label to each bond type. Reversing v reverses each interior word without changing the separators, preserving the path determinant by F105-2 and the optical transmission by F1. For k factors (1,±1,−1), the F4 family gives 2^(k−1) classes of simultaneous coincidences on 3^k sheets and 3^k−1 bonds. An interior word of two opposite signs reverses when its middle sheet flips, and every factor has fixed end signs. Induction through the separator labels therefore applies to every factor independently.

The two readouts have different formulas. For common sheet magnitude h, strip phase and normalization as in F1. The upper-left polynomial is Σ_S h^(2r(S)) z^|S| ∏_{j∈S} y_j over gap subsets S with r(S) nonempty runs. Each run switches channel at both ends and acquires the intervening phase, giving the stated product by telescoping. This connects paper 01 to 08 while preserving the distinct measurement conventions.

**Artifacts** — bridges.md, build.py, outbox.jsonl, volume 04 F1/2/4 and volume 08 F105-2 in the registers, including their original reports.

## 106-F-F | An exact optical transfer entry for a path with signed diagonal
**Status** Unconditional · **Priority** highest

Use symmetrically split gaps and unit determinant. A sheet with sign s has matrix [[exp(−iθ),sh],[sh,exp(iθ)]]/√(1−h²) for 0<h<1. In the orthonormal sum and difference basis this becomes H_s=[[a+sb,c],[c,a−sb]], with (a,b,c)=(cos θ,h,−i sin θ)/√(1−h²). For a word of m sheets, the lower-left entry of H₁⋯H_m equals c times the path determinant with m−1 diagonal terms 2a+b(s_{j+1}−s_j) and adjacent entries −1. Indeed if the running bottom row is (u_j,v_j), then u_{j+1}=(a+s_{j+1}b)u_j+c v_j and c v_j=(a−s_j b)u_j−u_{j−1} by determinant one. Start u₀=0,u₁=c. This identifies a coherent transfer combination calculable from a full transfer matrix.

The correspondence works both ways for polynomial identities. For sin θ≠0 the pair (2a,2b) ranges over an open set as h,θ vary. Equality of this entry for all settings at fixed length therefore equals spectral coincidence for all g of the path adjacency plus g diag((s_j−s_{j+1})/2), evaluating its characteristic polynomial at x=2a,g=2b. This supplies a second application of the F105-21 reduced test, distinct from ordinary one-sided transmission.

**Artifacts** — bridges.md, build.py, inputs.py, source registers F1, F105-20/21, and the two checks below.

## 106-F-G | Nine sheets with equal transformed entry but unequal transmission
**Status** Unconditional · **Priority** highest

For ++-+---++ and -+++--++- the eight-dimensional path comparison FOUR106_CROSS returned COMPLETED, spectral_equality_locus ALL_PARAMETERS, constant intertwiner dimension 0 and invertible_exists false. Hence the F entry coincides universally. The ordinary upper-left polynomial differs already at z². The bond sequences +---++-+ and -++-+-+- each have sum 0. Their adjacent-product sums are −1 and −5, so E gives first minus second coefficient 4h²(1−h²). Thus the two observables separate different data. The words are the orientation lists X, reverse-negate(X), Z and Z, reverse-negate(X), X for X=++− and Z its reversal, as in F105-20.

**Artifacts** — inputs.py, CROSS.json, CROSS.submitted.json, CROSS.return (full FOUR106_CROSS), bridges.md, build.py, outbox.jsonl. Ordinary native comparison, no control_outcome.

## 106-F-H | Flipping the last sheet
**Status** Control / Failed-as-declared · **Priority** medium

Local negative comparison against -+++--+++. FOUR106_FLIP returned COMPLETED, spectral_equality_locus ROOTS_OF_POLYNOMIAL with ascending [0,1], constant intertwiner dimension 0 and invertible_exists false. Only g=0 survives, also seen from the trace by telescoping. This checks sensitivity to the end sign. Both native calls were ordinary tasks with no control_outcome. The heading uses the local control category.

**Artifacts** — inputs.py, FLIP.json, FLIP.submitted.json, FLIP.return (full FOUR106_FLIP), bridges.md, build.py, outbox.jsonl and G's comparison files.

## 106-F-I | One phase suffices with the two complementary readouts
**Status** Unconditional · **Priority** highest

At h=1/2, θ=π/4 write the split-gap transfer as [[A,B],[conj B,conj A]]. Observe A (reciprocal complex transmission at these planes) and the real scalar C=Im A+Im B from F's lower-left entry iC. These determine the sign word exactly modulo reversed negation, even with length unknown. In fact Im B=C−Im A and (Re B)²=|A|²−1−(Im B)² by flux conservation. The two choices B and −conj B are realized by the original and reversed-negated stack, since reversal transposes and sign negation conjugates by diag(1,−1). Each full matrix gives at most one word by F5 applied to exp(−iθ)conj(B)/A after removing the exterior half gaps. Thus one additional sign of Re B distinguishes the two whenever distinct. A fixed point necessarily has even length, so odd lengths always have two orientations. Neither observable alone gives this general conclusion, by F2 and G.

For known length m a componentwise error strictly below 1/(4√2·3^(m/2)) in Re A, Im A and C still permits this recovery. Each product path has denominator 3^(m/2) and a phase exp(iqπ/4) with integer q of parity m for A and m−1 for B, since a switch has no phase. Each real component lies on a grid with step 3^(−m/2) for even parity or 3^(−m/2)/√2 for odd parity. Round A and C−Im A to their respective grids before the square root. The error on the latter is at most twice the input tolerance. This is a sufficient bound in transfer coordinates.

**Artifacts** — bridges.md, build.py, outbox.jsonl, G comparison files and registered F2/F5, especially Run 104 FOUR REPORT.md lines 71–82.

## 106-F-J | Exact finite census of complementary optical data
**Status** Unconditional · **Priority** high

Independent integer enumeration at I's settings covered lengths 1–21. At each m the joint key count equals (2^m+f_m)/2 where f_m=0 for odd m and 2^(m/2) for even m, exactly the fixed words of reversed negation. No extra collision occurred. At m=21 the counts for A, C and joint data were 524466, 1046296 and 1048576. C alone first lost a class at m=6 (35 versus 36), earlier than the all-parameter comparison in G. The CSV gives every length. Because the A and B grids differ by √2, the C key is the ordered pair of their imaginary numerators for fixed length.

**Artifacts** — verify.cpp, verify.csv, bridges.md, build.py, and F5. Reproduce with g++ -O2 -std=c++17 verify.cpp -o /tmp/four106verify then /tmp/four106verify > verify.csv. This independent check uses signed Gaussian integer pairs for the F5 recursion. The mounted 00b menu has no exhaustive signed optical word operation. The repository capabilities wrapper could not find CURRENT_REVISION/capability_menu.py at the repository root. The mounted full menu and installed MATHEMATICAL.md contract supplied the operation scope for G and H.

## 106-F-K | One coherent complex datum recovers every orientation
**Status** Unconditional · **Priority** highest

With the split reference planes and settings of I, impose the right transfer vector (1,1) and read the first component W=A+B at the left. This is a coherent boundary experiment requiring both travelling amplitudes. It identifies the full sign word including length. For fixed m, each component decomposes uniquely into its two rational grid numerators since their scale ratio is √2. For unknown m, even m gives coordinates in Q(√2) and odd m in √3 Q(√2), whose intersection is zero by independence of 1,√2,√3,√6. Flux gives |A|>|B|. Within either parity the respective coordinate subspaces for A and B are unchanged by length increments of two. Recover A,B separately and use I's F5 inversion. This eliminates the residual reversed-negation ambiguity by changing the boundary setting.

For known parity and length at most M of that parity, distinct readings have maximum component distance at least 3^(−3M/2)/4. Indeed a nonzero real or imaginary difference δ lies in (Z+Z/√2)·3^(−M/2). Conjugate just the √2 in that numerator to obtain δ'. Then |δδ'|≥3^(−M)/2. The conjugate either flips B or A, so |δ'|≤2·3^(M/2) by the maximum row sum √3 per sheet. For unknown parity, put L=ceil(M/2). Then 2·3^L δ is an algebraic integer in the biquadratic field. The three other embeddings have component differences bounded by the same 2·3^(M/2) before scaling. Thus |δ|≥(2·3^L)^−4 (2·3^(M/2))^−3 by the integer norm. Half either separation gives a strict sufficient noise radius. Neither estimate requires an analysis of shortest vectors.

**Artifacts** — bridges.md, build.py, outbox.jsonl and source F5. J tests the underlying grids. K follows by exact arithmetic.

## 106-F-L | Source concordance and path correction
**Status** Unconditional · **Priority** medium

The two mounted indexes match their original files byte for byte. The catalogue below assigns each of 72 and 85 local IDs once. Thirteen principal manuscript proposals and a supporting pilot subsection for THREE follow. The supporting subsection previously sat under endpoint decisions. It concerns the unbiased ring instead. F105-85 belongs with the spectral bracket, and F105-25/54 with the joint construction. The path scan recognized 120 and 134 distinct file references, respectively, among the extensions in audit_paths.py. All resolved after mapping method.md to the Run 104 root. The original local path assumption missed that reference. This checks file presence and coverage.

**Artifacts** — build.py, routes.txt, audit_paths.py, paths_initial.json, paths.json, READING_NOTES.md, ../../../readings.txt and both original indexes. Prefix the Run 104 method reference exceptionally as ../../../../Run_104/method.md. Current native source returns are ../../../../../ironclad-235-source-clock-20261105T181633Z/runs/duck/gen7_20261226T051356Z/native_returns/FOUR106_CROSS.json and ../../../../../ironclad-235-source-clock-20261105T181633Z/runs/duck/gen7_20261226T051356Z/native_returns/FOUR106_FLIP.json. Local full copies include a trailing wrapper locator.

## 106-F-M | Exact error law for unequal detector tolerances
**Status** Unconditional · **Priority** highest

In A, suppose each complex tone error is bounded in modulus by t_l≥0. Set w=(t_k,…,t₁,t₁,…,t_k), r=N−d, and define the positive d by r matrix
R_{jb}=∏_{0≤a<r,a≠b} sin((d+a−j)π/N)/sin(|a−b|π/N)
for j=0,…,d−1 and b=0,…,r−1. Then the exact maximum difference norm ‖x‖₂ over all real 2k-sparse inputs satisfying |(DZ(0)x)_l|≤t_l is
Φ(t)=√[(‖w‖₂²+‖Rᵀw‖₂²)/N].
The maximum is attained on an internal interval, allowing some coordinates to vanish. This gives a finite all-size replacement for spectral optimization with unequal noise. It concerns Euclidean output, complementing the ℓ¹ result in F105-49.

To verify, pad a support and center the node angles by a common shift. This rotates each observed coordinate independently and preserves conjugate pairing. Let V_{jl}=z_j^l on the selected nodes, l=0,…,d−1, and P=V⁻¹. After column phases are removed from the stacked map, inverse output has norm ‖Pᵀe‖₂ for stacked data e. Write [I A]=P times the selected full Fourier rows. Then N‖Pᵀe‖₂²=‖e‖₂²+‖Aᵀe‖₂². F34–35 give |A|≤R entrywise and A_{jb}=(−1)^(d−1−j)R_{jb} for a centered consecutive choice. Take e_j=i(−1)^(d−1−j)w_j. Even d ensures e_{d−1−j}=conj(e_j), hence the actual inverse before phase removal is real. All triangle inequalities are equalities. Splitting the support as in A realizes the derivative direction.

**Artifacts** — bridges.md, build.py, outbox.jsonl, F34–35 and F105-45/49 source register entries, especially Run 104 FOUR REPORT.md lines 420–455.

## 106-F-N | Optimal division of fractional bits between chain tones
**Status** Unconditional · **Priority** high

In M write w=St and Q=Sᵀ(I+RRᵀ)S/N. For continuously divisible nonnegative bit allocations b_l totaling B>0 and t_l=c_l 2^(−b_l) with c_l>0, the unique minimizer of Φ² satisfies t_l(Qt)_l=λ on funded tones and t_l(Qt)_l≤λ on unfunded ones. This follows from strict convexity in b (positive diagonal exponential terms, remaining terms convex) and the first-order conditions on a simplex. It connects the divisible precision theme of volume 01 to complex vibrations. At high B first solve u_l(Qu)_l=1 for u>0 by minimizing uᵀQu/2−Σ log u_l, coercive and strictly convex. Scale u to product 2^(−B)∏c_l. Once all scaled entries are below c_l this solves the allocation exactly. For integer B, flooring b and redistributing leftover bits gives Φ at most twice its continuous minimum by coordinatewise monotonicity and homogeneity.

For finite changes as in B, let measured differences be bounded by t componentwise. The derivative then obeys the box constraint t+4τ√d ‖u−v‖₂ 1. Subadditivity of Φ gives ‖u−v‖₂≤Φ(t)/(1−4τ√d Φ(1)) when the denominator is positive. Thus the same allocation minimizes this sufficient bound. The exact minimization above is for the derivative.

**Artifacts** — M and B above, bridges.md, build.py, outbox.jsonl, ../../reading/01_RESULTS_INDEX.md lines 45–64 (ONE-14/06/07 for the design theme), ../../reading/08_RESULTS_INDEX.md lines 119–130.
