## 106-F-O | Convex hull of sparse Fourier reconstructions
**Status** Unconditional · **Priority** highest

Let d=2k and let N>d distinct angles in an interval of width strictly less than 2π be given in order. Form the real d by N matrix of cosines and sines at frequencies 1/2,3/2,…,k−1/2. For any fixed real data y and any d-subset J let x(J) be the unique solution on J, extended by zeros. Then
**conv{x(J) : |J|=d} = conv{x(J) : J is a cyclic interval of d indices}.**
Consequently every convex loss on the reconstructed vector has a maximizer on a cyclic interval, even when it depends on positions. This conclusion uses just the common strict sign of all increasing maximal minors. Here that sign follows by adjoining conjugate exponentials and removing column phases. The determinant is a fixed nonzero factor times ∏_{i<j} 2 sin((θ_j−θ_i)/2), since the centered exponents cancel the Vandermonde phases.

**Proof.** First choose y generic so all d-subset solutions have no zero on their chosen indices, excluding finitely many proper hyperplanes. Maximize any strictly convex function on the finite set of solutions. For each missing index h, the unique dependence v up to scale on J∪{h} has alternating, nonzero coefficients by signed maximal minors. The vectors x(J)−(x_j/v_j)v for j in J are feasible solutions on the exchanged supports. If two ratios had opposite signs, x(J) would lie strictly between two such solutions, contradicting maximality. Hence the signs on J agree up to common reversal with the deletion of h from the alternating pattern. For d≥4 on the cyclic list of d selected signs, exactly one neighboring pair has equal signs, at the gap containing h. This includes deletion at an end because d is even. Thus all missing indices occupy the same gap and J is consecutive. For d=2, deletion between the two selected indices requires equal signs, while deletion outside requires opposite signs. Apply the argument to any linear functional plus ε‖x‖₂², then let ε decrease to zero. Equality of support functions gives the hull identity. Continuity of each finite linear inverse in y removes the generic assumption. Any smaller support can be padded.

## 106-F-P | Sharp weighted ℓ¹ resolution at every grid size
**Status** Unconditional · **Priority** highest

Use the unit-chain derivative of A with N=n+1≥2k+2 and arbitrary complex error radii t_l≥0. Set θ_j=(2j−1)π/N for 1≤j≤k and
a_l = [1/sin(θ_l/2)] ∏_{i≠l} (−1−cos θ_i)/(cos θ_l−cos θ_i).
The maximum of ‖x‖₁ over real vectors on ≤2k internal links with |(DZ(0)x)_l|≤t_l is exactly **Σ_l |a_l| t_l**. In particular a consecutive block maximizes each single-tone inverse column with freely chosen complex phase. This resolves both parts of F105-59. Complex errors use modulus, with reversed conjugate rows determined by the observations.

**Proof.** Enlarge to the full N-grid for an upper bound. For generic data maximize ‖x‖₁. On the exchange line of O, the previously missing coordinate contributes |λ v_h| at x+λv, so opposite exchange directions cannot both be maximizing or lower by convexity and the strict slope jump at zero. Thus the maximizing support is consecutive and the signs alternate when the support starts just after the gap. In passing through a grid wrap, lifting an angle by 2π flips its column, hence its coefficient. The equal signs at the original missing gap and opposite signs at the original wrap become an alternating list along the lifted interval. Center the block by rotations of each data component. Its nodes are now ±θ_j. Its alternating sign functional up to global sign has values ±(−1)^(j−1) on ±θ_j. It equals Σ_l a_l sin((l−1/2)θ) on these nodes. Indeed the sine matrix is symmetric, and for fixed j the function sin((j−1/2)θ)/sin(θ/2) is a polynomial of degree j−1 in cos θ. Interpolating at cos θ=−1 gives the asserted formula since sin((j−1/2)π)=(−1)^(j−1). The functional therefore bounds the norm by Σ_l |a_l| |y_l|, extending to all data by continuity. Conversely on a centered internal interval prescribe y_l=i sign(a_l)t_l. The inverse is real and its alternating functional attains the bound, so its ℓ¹ norm does too. Rotate back to the actual chain. This argument needs no density assumption.

**Agreement with F105-49.** For a positive node θ_l the factor in that source's product from the opposite node is cos(θ_l/2)/sin θ_l=1/(2 sin(θ_l/2)). Each other mirrored pair contributes (1+cos θ_i)/|cos θ_i−cos θ_l|. Summing the two nodes ±θ_l gives exactly |a_l|. Thus all t_l=1 give precisely the earlier L(N,2k), now also for N<4(2k)².

## 106-F-Q | Nonlinear stability and sharp detector allocation
**Status** Unconditional · **Priority** high

Let L=Σ|a_l|. For the calibrated quadrature experiment in B with τ≤1/4, two k-sparse changes with component differences bounded by t_l in their nonlinear data satisfy
‖u−v‖₁ ≤ Σ|a_l|t_l/(1−4τL)
whenever 4τL<1. Apply P to the derivative with radii t_l+4τ‖u−v‖₁ using F105-46. This makes the all-grid improvement available directly to the nonlinear experiment. For two fits to one noisy reading take twice the individual error bounds.

For t_l=c_l 2^(−b_l) with positive c_l and nonnegative bits totaling B>0, put w_l=c_l|a_l|. The unique continuous optimum b_l=max(0,log₂(w_l/λ)) uses the λ giving the budget by convex differentiation. With integer bits, at each step halve the largest current weighted residual. Indeed available future decreases on tone l are w_l/2,w_l/4,… and selecting the largest B across sequences respects each prefix up to ties. This solves the integer problem exactly for P's norm and the displayed sufficient bound. It complements the Euclidean allocation in N.

**Artifacts O–Q** — main.md, build.py, MANUSCRIPT_INDEX.md, REPORT.md, outbox.jsonl. The original question and checks are in ../../reading/08_RESULTS_INDEX.md (F105-45/46/49/55/59), ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md lines 350–410 and their source register entries. These deductions use the real Fourier representation, elementary minors and interpolation. No native return is needed for their generality.

## 106-F-R | Only sliding windows are needed for positive spectral dictionaries
**Status** Unconditional · **Priority** highest

Let A be a real strictly totally positive d by N matrix (every increasing square minor positive), d=2k≤N. Let two nonnegative k-sparse amplitude vectors differ by x and suppose |Ax|≤t componentwise, t≥0. For any convex loss F on nonnegative coordinates that is nondecreasing in every coordinate, the exact worst F(|x|) equals
max_{J contiguous, |J|=d} F(embed_J(|A_J⁻¹| t)).
Here the intervals are linear, leaving just N−2k+1 evaluations. There is no bound on total amplitude. The assertion holds for finite continuous F, including weighted ℓ¹, maximum and Euclidean losses. This is a sharp deterministic ambiguity law for fixed candidate grids. For two spectra consistent with the same componentwise error ε use t=2ε, attainable by their midpoint observation.

Indeed take all t_i>0 first. Every d-support inverse has checkerboard signs by cofactors. The same alternating data y_i=(−1)^i t_i reach every absolute bound simultaneously. Each solution has alternating nonzero signs and hence splits into two feasible nonnegative k-sparse spectra. Choose a maximizing support for F(|x|)+δ‖x‖₂² at this fixed y with δ>0. As in O it lies between two exchanges if any internal node is missing, since the alternating dependence skips that node and has equal signs across the internal gap whereas x has opposite signs there. Strict convexity forbids this. Send δ to zero and extend by continuity in t. Padding handles smaller supports. If F is convex and monotone but discontinuous at the boundary, the finite formula still follows directly for nonzero t since all solutions remain strictly alternating whenever any t_i>0. At t=0 only zero is feasible.

The theorem applies both to Run 104 ONE's decay readings A_ij=q_j^s_i (strictly increasing positive factors, increasing real times) and to the finite-grid positive pole readout A_ij=1/(s_i+λ_j) with increasing positive loads and increasing nonnegative poles and known background. In the former case any square determinant is nonvanishing by repeated Rolle differentiation of exponential sums after dividing out the lowest exponential. Its sign is positive by continuity from ordinary integer exponents. In the latter case use the Cauchy determinant, two positive Vandermonde factors over the product of sums. This connects the measurement papers to a common worst-case algorithm. The grid assumption matters because arbitrarily close continuum nodes permit unbounded mass cancellation.

**Artifacts** — main.md, build.py, outbox.jsonl, ../../reading/01_RESULTS_INDEX.md lines 5–29 and 90–119, ../../reading/05_RESULTS_INDEX.md lines 31–36, ../ONE/REPORT.md (R106-ONE-M onward for load models). The finite-grid reduction follows from the argument here.

## 106-F-S | The worst separated continuum grid
**Status** Unconditional · **Priority** high

In R use the first d moments (times 0,…,d−1) or d distinct positive Cauchy loads. Let the candidate nodes range over [a,b], 0<a<b, with spacing at least Δ>0 across the union of both supports and b−a≥2(d−1)Δ. For the unweighted ℓ¹ loss, or any permutation-invariant coordinatewise nondecreasing loss unchanged by zero padding, the sharp worst case is the packed grid z_j=b−(d−j)Δ. On this grid take alternating data as in R. The spacing assumption is on the union. Constraints internal to each individual source would still permit two nodes of opposite signs to collide.

Pad any smaller support with zero entries until it has size d. At fewer than d sites, open Δ-neighborhoods cannot cover the entire closed interval, since their total length is at most b−a. The same theorem holds with only b−a≥(d−1)Δ when the support already has size d or admits such padding. The inverse moment row j has coefficient magnitudes given by the coefficients of ∏_{h≠j}(X+z_h) divided by ∏_{h≠j}|z_h−z_j|. Replacing the nodes by the top d packed nodes increases the numerator coefficientwise and decreases the denominator. For the Cauchy inverse the (j,i) magnitude is
∏_h(s_i+z_h) ∏_{q≠i}(s_q+z_j) / [∏_{h≠j}|z_h−z_j| ∏_{q≠i}|s_q−s_i|],
with the same ordering. The checkerboard signs realize simultaneous equality for all component bounds on the packed grid, exactly as in R. The unused extra space is only a sufficient padding condition.

**Artifacts** — main.md, build.py and R's sources. The construction gives a continuum counterpart to the grid manuscript. The shorter-interval case without padding is treated separately below.

## 106-F-T | Removing the padding assumption by optimal row selection
**Status** Unconditional · **Priority** highest

For the Cauchy model and ℓ¹ loss in S the sharp conclusion holds already for b−a≥(d−1)Δ, including nonextendible supports of fewer than d sites. Allow p≥d distinct increasing positive loads. For a fixed m≤d and the top m packed nodes let A be their p by m Cauchy matrix. For ℓ¹ loss, the sharp value is exactly min_I 1ᵀ|A_I⁻¹|t_I over m-row choices I. Maximizing over m is unnecessary since the top m are nested in the top d. The d-node packed choice therefore attains the full bound.

Indeed the linear objective with alternating coefficients σ_j=(−1)^j over |Ax|≤t has dual min Σ_i t_i|w_i| subject to Aᵀw=σ. Splitting w into positive and negative parts gives an optimal basic solution using at most m rows, padded to m. By strict total positivity w_I=A_I^−ᵀσ has strictly alternating signs and all entries nonzero. Hence complementary slackness gives A_I x=t_I sign(w_I) and x has the desired alternating signs (or is zero). The absolute inverse upper bound on this same subset holds for every other sign pattern, establishing the formula. Moving any m separated nodes to the top packed m weakly increases each of these bounds by the Cauchy formula in S. The optimizing signed solution is feasible for two nonnegative sources of size ≤k. Padding the packed solution by zero on the remaining bottom nodes leaves every measured value unchanged. This gives the sharp result independently of how much unused space the original nodes have.

**Artifacts** — main.md, build.py and R's sources. The fixed-support dual selection applies to both strictly totally positive designs. Extension to arbitrary moment row subsets requires the comparison discussed next.

## 106-F-U | Moment grids with uniform tolerances
**Status** Unconditional · **Priority** high

For moments 0 through d−1 with b≤1 and nondecreasing tolerances, S also holds for b−a≥(d−1)Δ alone. For m actual distinct nodes, use the first m readings and S's coefficient comparison to dominate the absolute masses by those from the alternating first m data on the top m packed nodes. Add one lower packed node at a time. The absolute inverse row polynomial for an existing site z_j gets multiplied by (X+z_new)/(z_j−z_new). Its coefficient pairing with the tolerance vector cannot decrease since t_{i+1}≥t_i and z_j−z_new≤1. The added component is nonnegative. Continuing to d gives the sharp bound, saturated by alternating all d errors. This includes common absolute measurement tolerance on a separated decay spectrum.

**Artifacts** — main.md, build.py and R's moment sources.

## 106-F-V | Limits of the row comparison
**Status** Open / Diagnostic · **Priority** medium

For arbitrary tolerances and short intervals without padding, the moment extension was initially unresolved here (resolved by Y). Copying T verbatim fails already for the one-row time-one inverse 1/z, which decreases as the node moves upward. Adding a node can also decrease an old constant coefficient since the multiplier at zero is z_new/(z_j−z_new), below one when z_j>2z_new. These are failures of two comparison steps. They do not decide the global optimum. T's finite row-minimum formula still applies on each fixed moment support by strict total positivity.

**Artifacts** — main.md, build.py and S–U above.

## 106-F-W | Independent interval check of both sharp error laws
**Status** Unconditional · **Priority** high

Using Run 105's unchanged 108-trit routines, all 441 pairs 4≤N≤44, 2≤d≤N−2 even gave overlapping enclosures in three comparisons. The sine extrapolation sum in P matched the original product L. The direct inverse on the centered interval with t_l=1+((7(l−1)+3) mod 5) had alternating signs and its ℓ¹ norm matched P. Its squared Euclidean norm matched M, with the same extremizer for both. E.g. at N=44,d=42 the logged respective intervals are [496.458554856169,496.458554856170], [1492.727425546815,1492.727425546816] and [63022.253309881701,63022.253309881702]. This check tests the explicit extremizer and normalization. The general comparison across supports is O–P.

**Artifacts** — compare4.py, compare4.log, compare4.err (empty), main.md, build.py. Run python3 -B compare4.py from this folder. Under ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/ it imports sharp_lib.py, column.py, probe.py and samcalc_v3_0.py (verified against ../../reading/01_samcalc_v3_0.py relative to that source folder). No native operation accepts the continuum sine-product formula with paired-column interval reconstruction as one comparison. This is an independent check using the original instrument.

## 106-F-X | Three superseded comparison implementations
**Status** Open / Diagnostic · **Priority** low

The first implementation reversed the sign convention for centered output and stopped at N=4,d=2. The next used sin(2πj/N) where M requires sin(πj/N), giving 16 versus 54.62741699… for the squared norm at that same pair. After repair, the first three pairs succeeded before a negative exponent of integer −1 introduced a floating point sign at N=6,d=4. Using k+j in place of k−j for parity kept all signs integral. W is the completed retest. No task was declared as a Duck control.

**Artifacts** — compare.py, compare.log, compare.err, compare2.py, compare2.log, compare2.err, compare3.py, compare3.log, compare3.err and W's successful files and imports.

## 106-F-Y | The missing moment and its sharp offset threshold
**Status** Unconditional · **Priority** highest

This resolves the general extension left in V in the negative. The construction is shared with ONE (handoffs near 1073 and 1100 seconds). Put m=d−1 odd ≥3, with spacing units Δ, interval [ε,m+ε] in those units and m sites t+j, 0≤j<m, ε<t<1. Signed interpolation weights at 0 are x_j=(−1)^j P(t)/[(t+j)j!(m−1−j)!], P(t)=∏_{j=0}^{m−1}(t+j). Their positive and negative parts have sizes k and k−1. Moments 0 through m are (1,0,…,0,P(t)), the last by the interpolation remainder at 0. Multiply moment l by Δ^l to restore any physical scale. The proposed d-node packed grid with tolerances given by these absolute moments has envelope H(ε)+2^m P(t)/m!, where H(ε)=Σ_j ∏_{i≠j}(ε+i)/[j!(m−j)!] on indices 0 through m, H(0)=1. This follows by summing absolute constant and leading Lagrange coefficients. Its actual supremum cannot exceed that envelope.

At ε=0 the m-site advantage over the envelope divided by 2P(t)/(m−1)! is exactly
D(t)=Σ_{j odd} binom(m−1,j)/(t+j) − 2^(m−1)/m.
Indeed total variation equals one plus twice the negative mass. D decreases strictly. At t=1/2 Jensen's inequality on the odd binomial distribution gives D≥0, strictly for m>3. Its mean is (m−1)/2 by symmetry. At t=1 the binomial sum is (2^(m−1)−1)/m. Thus a unique threshold t* lies in [1/2,1), with equality at the left only for d=4. Every fixed 0<t<t* retains a strict gain for small positive ε and small positive perturbations of the zero tolerances. The scale can put the entire example in (0,1]. This contrasts with uniform tolerance U. For m=3 the choice t=1/4 yields 17/8 against 31/16 at ε=0.

Moreover 1−t* ∼ m/2^m. By the mean value theorem the gap is 1/(m |D′(ξ)|) with ξ between t* and 1. Under the odd binomial distribution J, E[(ξ+J)^−2]∼4/m² uniformly in this interval. Indeed outside a fixed relative neighborhood of m/2 the binomial tail is exponentially small by the exponential moment bound (conditioning costs a factor two), while the integrand is bounded and the relative neighborhood can shrink after the limit. Hence |D′(ξ)|∼2^m/m². The threshold concerns this explicit witness family.

**Artifacts** — main.md, build.py, outbox.jsonl, ../ONE/outbox.jsonl, ../ONE/REPORT.md, and the finite check below. V is the earlier diagnostic, superseded as to the open question.

## 106-F-Z | Exact finite comparison across moment sign regions
**Status** Unconditional · **Priority** high

An independent integer enumeration for d=4,6,8,10 compared the d-node packed ℓ¹ bound against signed atomic data on integer sites at separation at least 2. Endpoints were [a,a+2(d−1)], a=0 or 1. Candidate sites were strictly positive, including when the reference grid started at zero. For every support of size m, annihilate each choice of m−1 distinct moment rows among 0,…,d−1 by fraction-free elimination. Every such null vector has alternating signs by positivity of generalized Vandermonde minors, hence permits the required split. The ratio tested is the packed absolute inverse bound using the observed absolute moments as tolerances divided by total variation. For a fixed support this tests the minimum: partition its vector space by the signs of all moments. Each cone is pointed by full rank. On the cone the numerator is linear and the denominator subadditive, so a minimum is attained on a ray. Active moment constraints there have rank m−1. The script counts opposite rays once.

Across 20,719 supports and 3,424,732 support and row choices the minimum ratios for a=0 in ascending d were 1, 71/83, 445/523, 12283/14051. Each minimum occurs on the odd sites 1 through 2d−3 with moments 1 through d−2 zero. These are precisely Y's half-step cases. At a=1 all four minima were 1. The full per-size minima and witnesses are in moments.log. Rescaling all sites into [0,1] scales matching moment rows on both sides and preserves each ratio.

**Artifacts** — moments.py, moments.log, moments.err (empty), summarize_checks.py, moments_summary.txt, main.md, build.py. Reproduce with python3 moments.py 4 6 8 10 then summarize_checks.py on the saved stdout moments.log. This independent calculation uses integer determinants. No native menu operation enumerates separated support and moment sign cones.

## 106-F-AA | Superseded integer backend
**Status** Open / Diagnostic · **Priority** low

The C++ enumeration did not compile because boost/multiprecision/cpp_int.hpp was unavailable to the compiler. No mathematical output came from that attempt. Z used built-in arbitrary-size integers instead.

**Artifacts** — moment_check.cpp, moment_check.sh, moment_check.log, moment_check.err and Z's replacements.

## 106-F-AB | Three arbitrary positive rates suffice on five consecutive possible links
**Status** Unconditional · **Priority** highest

A partial answer to F105-73 for paper 12. Consider two chains with identical known positive masses and wall links, positive internal compliances and exact full endpoint Laplace readings. If the differences are confined to a block of at most five consecutive internal links, equality at any three distinct positive rates forces equality everywhere. The block need not be specified in the data. For example this covers every chain of at most six masses without a sparsity condition. For the general question of two three-change candidates the support union can extend further. No conclusion for that entire range is assumed.

Use F105-62 to strip common exterior factors and put t=s². A block shorter than five or with fewer than five actual differences already follows from F105-62. Label five positions 1 through 5. In the dual path put g_j equal to the reciprocal of the intervening mass in gap j for j=1,…,4. Let D be the three by three tridiagonal Dirichlet stiffness on positions 2,3,4 with diagonal g_{i−1}+g_i and adjacent entries −g_i. Write R=diag(r₂,r₃,r₄), H=D+tR. The two-port stiffness of this block has entries
L=g₁+t r₁−g₁²(H⁻¹)₁₁, U=g₄+t r₅−g₄²(H⁻¹)₃₃, C=−g₁g₂g₃g₄/det H.
These are direct Schur complements, equivalent to the transfer since C≠0. They agree at each measured t, and at zero by the common gaps. Hence the cubic det H agrees identically. Its three roots are simple and strictly negative since R⁻¹ᐟ² D R⁻¹ᐟ² is positive definite and irreducible tridiagonal (the eigenvector is determined by its first entry).

Write primes for the second chain, f=(H⁻¹)₁₁ and h=(H⁻¹)₃₃. Multiplying L−L′ and U−U′ by the common determinant gives degree-four polynomials with the same four distinct roots and nonzero leading coefficients since both outer links differ. Thus they are proportional. At each pole the residue differences of f and h satisfy Δf_res=λ Δh_res with the same nonzero λ. Neither difference vanishes there by the degree-four factorization. In each chain the residue matrix of H⁻¹ has rank one and positive endpoint diagonal entries. The cross entry is g₂g₃/det H in both, so at every pole the positive diagonal residues A,B and A′,B′ obey AB=A′B′. Consequently λ=(A−A′)/(B−B′)=−A/B′. All poles therefore give f=−λ h′, since both functions vanish at infinity.

After normalizing by the leading behavior at infinity, this identifies the left diagonal resolvent of R⁻¹ᐟ² D R⁻¹ᐟ² with the right diagonal resolvent for the second normalized matrix. These Jacobi matrices must be reversals. Indeed for an end resolvent m(t), 1/m=t+a−b²m_tail, so the constant and 1/t coefficient at infinity recover a and −b², the off-diagonal sign is fixed negative, and recursion gives the remaining matrix. The center diagonals therefore agree, (g₂+g₃)/r₃=(g₂+g₃)/r′₃, contradicting five actual differences. This establishes the assertion, including asymmetric common masses.

**Artifacts** — main.md, build.py, outbox.jsonl, ../../reading/08_RESULTS_INDEX.md F105-62/73, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md lines 451–470 and 526–564. The argument is a direct Schur and pole calculation.

## 106-F-AC | One more identifiable link at the same probe budget
**Status** Unconditional · **Priority** highest

Improve Run 105 F105-76 under exactly its assumptions. Known positive masses ≥m₀ and wall links, arbitrary final internal compliances ≥r₀>0. Full endpoint matrices at q≥1 positive Laplace rates with s_l²=2·6^(l−1)/(m₀r₀) distinguish every pair of chains differing at most at **2q+1** internal links. This is sharp for predetermined rates over sufficiently long chains. In F105-77 take k=q+1 and n≥2k+1. Arbitrarily small reflected changes on disjoint opposite supports give a pair differing at most at 2q+2 sites with equal data at any q fixed rates. Use a floor strictly below the unit baseline. The usual fixed count for k unknown changes remains k because their union can have 2k sites.

**Derivation.** At any measured t=s² propagate two force and slope solutions in the two candidate chains. The determinant of these columns increases at site j by t times the compliance difference times the product of the two forces. Common gaps preserve determinant. Equal complete transfers imply equal initial and final determinants for **any** pair of starting columns, since the same determinant-one map acts on both. Thus any pair gives a homogeneous equation in the differences, including one solution started at each end. The earlier right-start rows in decreasing rate order and left-start rows in increasing order each use the product of both candidates' forces. Insert between them at the lowest rate a row using a left-start force from the first chain and a right-start force from the second. Starts are unit force and zero slope, with slope sign reversed for backward propagation.

At an adjacent site step let f_A,f_B denote forward multipliers and b_A,b_B backward multipliers. All are ≥3 at the lowest rate since each is at least 1+tm₀r₀. Across the three central rows the rightward ratios are 1/(b_A b_B), f_A/b_B, f_A f_B. Their successive quotients are ≥9. Same-direction comparisons follow from the F105-76 bound mt r_j ≤ multiplier ≤ mt r_j(1+2/(tm₀r₀)) for a gap of mass m, giving at least threefold growth per factor between rates. Multiplying over skipped sites preserves the bound. For h≤2q+1 discrepant links take any h consecutive rows. Scale each next column relative to its predecessor by the reciprocal geometric mean of their ratios on the two adjacent diagonal rows. Off-diagonal entries at distance j are then at most 3^(−j) times their row diagonal. Finite geometric tails give strict diagonal dominance. Hence no nonzero discrepancy survives.

## 106-F-AD | A shorter adaptive schedule and a list-size bound
**Status** Unconditional · **Priority** highest

For k≥2 known-baseline changes with the floor in AC, use q=floor(k/2) full rates as above. Each trial support of size ≤k now admits at most one positive candidate; this follows from k≤2q+1 for comparisons on the same support. Enumerating supports gives a finite list. A final adaptive left scalar separates the list because distinct chains have different rational left-end resolvent functions by F105-81. Thus **floor(k/2)+1** rates suffice, improving k−1 for k≥5 under the stated floor. For k=1 one full rate suffices. ONE's finite-menu construction (R106-ONE-L) applies to any such list. In particular testing 1+(2n−2) binom(L,2) distinct positive squared rates for L candidates suffices since each nonzero cross-multiplied scalar difference has degree at most 2n−1 and already vanishes at one initial rate. The menu is searched on predictions. Only the selected scalar is measured.

More generally if q<k and k≤2q+1, any two distinct survivors with change sets S,T must satisfy |S∪T|≥2q+2. If n−1≥k, pad each support to size k. Then any subset of size j=2k−2q−1 occurs in at most one padded support. Thus L≤binom(n−1,j)/binom(k,j). For q=k−1 distinct survivors must have full disjoint k-supports and L≤floor((n−1)/k). This connects fixed schedules to the scalar selection cost. The optimal adaptive count for general k remains open.

**Artifacts AC–AD** — main.md, build.py, outbox.jsonl, ../ONE/REPORT.md lines 82–89, ../../reading/08_RESULTS_INDEX.md F105-62/76/77/81/83, ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md lines 451–470, 568–592, 615–634. The new step is the mixed force row. No additional engine task was needed.

## 106-F-AE | Isolated defects with no final stiffness ceiling
**Status** Unconditional · **Priority** highest

Suppose the known finite baseline has minimum internal compliance r_b>0, and each candidate's actual change set contains no neighboring links. Final compliances need only be positive. Then the adaptive bound floor(k/2)+1 in AD holds using r_b in place of the unknown final floor. Within a fixed trial support any two distinct discrepant positions have a strictly intervening unaltered link. In both directions the multiplier comparison at this intervening site supplies the same factors as AC. All other multipliers are ≥1 and nondecreasing in t, since the incoming slope ratio evolves by z↦(z+t r)/(1+m(z+t r)), starting at zero. Thus the proof of AC over the selected positions and AD's finite-list argument apply. For k=1 one full rate suffices by F105-62's stripping argument on a pair of possible positions.

In fact **k fixed rates** t_l=s_l²=4·18^(l−1)/(m₀r_b) distinguish the whole isolated class. Use just the original 2k pure rows of F105-76. At an unaltered link in one chain the multiplier across a same-direction rate step grows by at least 18/(1+2/4)=12. From one discrepancy to the next in either direction, at least one multiplier traverses a baseline site. Indeed if the starting discrepancy is changed in both chains the next physical site is unchanged in both, and cannot be a discrepancy. Otherwise the starting site itself is unchanged in at least one. The central row comparison uses a forward and backward factor each ≥5, one per direction. Thus adjacent cross ratios improve on the required factor nine. The same fixed design rules out any pair with disjoint change sets even if neighboring sites can change. For n≥4k+1 the fixed count is sharp on unit chains by F105-77 using every other position to the left of center and its reflection. For any increasing positive distances and positive rates the sinh kernel is strictly totally positive by its positive odd-power series and Cauchy–Binet. Thus k−1 fixed rates admit an arbitrarily small nonzero mirrored alias by the implicit function theorem. There are enough strictly left positions since floor((n−1)/2)≥2k.

**Artifacts** — main.md, build.py, outbox.jsonl, source entries F105-62/76/77/81/83 and AC–AD above. The fixed design requires no change-magnitude bound.

## 106-F-AF | A general bound on the number of common rates
**Status** Unconditional · **Priority** high

For two distinct positive chains let ℓ be the inclusive span from the first to the last unequal internal link, retaining equal links inside. There are at most max(0,ℓ−3) common positive Laplace rates for the full two-port matrix. For ℓ≤2 strip all outside factors and use the single-link shear or F105-63. For ℓ≥3 suppose p=ℓ−2 positive rates coincide. Repeat the Schur description of AB with p interior sites. The cross entry forces det H to agree at these p points and at zero, hence identically. Multiplying the difference of left entries by the common determinant gives t(r₁−r′₁)det H plus a polynomial of degree ≤p−1. Its two highest coefficients have the same strict sign since det H has positive coefficients. But this degree p+1 polynomial vanishes at zero and the p distinct positive points, which requires opposite signs. This shortens the five-position argument and improves the finite rate menu of ONE-Z. The pole calculation in AB remains useful for AG.

In particular for L candidates already matching q≥1 full rates, any 1+Σ_pairs(ℓ−3−q) distinct fresh positive squared rate choices contain a rate at which every predicted full pair differs. At that rate testing the scalar on vectors (1,h) excludes at most two values of h per pair by a nonzero real quadratic. Choose the separating rate and h before the single final measurement. This variant needs coherent endpoint access.

**Artifacts** — main.md, build.py, outbox.jsonl, ../ONE/REPORT.md R106-ONE-Z, ../ONE/outbox.jsonl and AB's sources.

## 106-F-AG | Six consecutive positions with an equal interior product
**Status** Unconditional · **Priority** high

Continue AB with six positions and any three distinct positive squared rates t_i. If the four strictly interior final compliances have the same product in both candidates, identical readings imply equality. In particular this eliminates every six-position reflection with common symmetric exterior, and applies also to asymmetric gaps. Shorter spans are covered by AF. Write D for the interior stiffness, R for its compliance diagonal, H=D+tR and P=det H. The common leading coefficient and equality at zero and the three points imply identical P. Normalize by the fixed diagonal of D so the interior has diagonal h_j=1+t y_j, y_j=r_{j+1}/D_{jj}, j=1,…,4, and neighboring entries −a,−b,−c. Let F denote the normalized determinant.

The differences of trailing and leading size-three minors are nonzero constant multiples of t I(t), where I is the quadratic interpolant to F at the three t_i. Indeed the differences vanish at zero and equal a constant times t_i F(t_i) by the two measured diagonal entries and the differing outer compliances. If F has leading coefficient A and roots −λ_j, then
F−I=A(t+Σ λ_j+Σ t_i)∏(t−t_i).
Thus I never vanishes at a root of F. As in AB the equal cross residues and fixed proportionality of diagonal residue differences imply the two normalized Jacobi matrices are reversals. Consequently the y lists are reversals and a=c, by matching their normalized negative off-diagonals.

In one chain the trailing minus leading minor now equals
t[(y₄−y₁)G−a²(y₂−y₃)], where G=h₂h₃−b².
Hence at all three points F is affine in G. This is impossible by the nested determinant convexity in F105-75: G is the central positive two-site determinant and F/G the determinant of the positive Schur complement. For completeness put u=G′/G and let λ be the larger eigenvalue of the central block's normalized derivative. Then (F/G)″≥−2λ(F/G)′ by the Schur derivative bound, and 2u−G″/G′−2λ>0 since the second eigenvalue is positive. Therefore the derivative of F′/G′ is positive. No line in G can meet F at all three points. The remaining six-position possibility has unequal interior products. Longer spans remain in F105-73.

**Artifacts** — main.md, build.py, outbox.jsonl, AB and AF, volume 08 F105-75 including ../../../../Run_105/duck_run_20261226T034032Z/peers/FOUR/REPORT.md lines 553–564.
