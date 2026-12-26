# FOUR | How many measurements locate changed springs?

**Two endpoint impulse records can locate and measure up to k changed springs on a chain of any length.** Take k exponentially weighted integrals of each record. For a schedule chosen before seeing the data, k rates suffice and k−1 can fail. If the first reading guides later choices, k−1 suffice for k≥3. The distinction is operational. The same recordings can be reweighted after measurement.

The chain has positive known masses, known fixed-end wall springs and known baseline internal springs. Each change may stiffen or soften a link while keeping its stiffness positive. Use the linear lossless model starting from rest. Drive one end at a time with a unit impulse and record both endpoint displacements, giving two vector records. A rate s gives the response matrix by integrating against exp(−s t) for time t≥0. With m_min a mass floor and K_max a ceiling on final internal stiffness, take

    s_l = √(2·6^(l−1) K_max/m_min),     l=1,…,k.

These rates are in inverse seconds for SI inputs. F105-76 gives the proof, F105-77 the sharp fixed-schedule lower bound for at least 2k+1 masses, and F105-80 an error bound in transfer coordinates. Identifiability uses exact integrated data. Finite recording time and sampling error are outside the exact integral model. The method can lose resolution for deep interior defects when a high rate suppresses late signals. A common tolerance across all chain lengths would require a separate error analysis.

**A worked adaptive experiment.** Put seven unit masses between unit wall springs. Increase internal compliances at positions 1 and 6 by 0.00001 and 0.00002 respectively, and decrease the one at position 3 by 0.00001. At rate 1 all 20 possible triples explain the full response. One more scalar, the left response to the left impulse at rate √2, separates every candidate. Its exact value is 18193992124564991/67900806622794973. F105-81–83 give the decoder and its generalization without a stiffness ceiling. The general adaptive bound uses algebraic dimension. The three-change experiment is a finite calculation.

## How the question changed

The first search found eight beads whose order cannot be heard from any natural frequency. An initially surprising pair at 24 led to an asymmetric chain with a completely invisible spring under equal endpoint forcing. Changing the input symmetry exposed the spring. A second surprise came when four sample rates were defeated by just four changes per candidate. The placement of the rates, and what was known when choosing them, became the main question.

| Experimental question | Result | Where to start |
|---|---|---|
| Can a single forced reading distinguish identical spectra? | Yes for the constructed 2^k family, with an exact spacing formula. | F105-1–10 |
| When does a spring disappear under common drive? | Exactly when the two disconnected arms have equal free-tip determinants. | F105-22–32 |
| What if the observations are frequency derivatives? | Five coefficients locate two changes of arbitrary strength. For k weak changes on a uniform chain, Taylor order k in squared frequency is sharp. | F105-33–44 |
| Can sinusoidal drives locate changes directly? | Yes in the given weak-change range. A quadrature input removes sensitivity nodes. One change has a global phase decoder. | F105-45–51, F105-56–61 |
| Do arbitrary Laplace rates work? | Any two work for two changes. For every k≥4 and every fixed set of k distinct positive rates one can construct a baseline on which those rates fail. | F105-62–75 |
| How should the experiment use prior information? | Use a stiffness bound to choose the fixed rates or use the measured first matrix to select further rates. | F105-76–83 |

**Most promising open question.** Do *any* three distinct positive Laplace rates suffice for three arbitrary internal changes on any known positive baseline? The high-rate design and the adaptive result answer different versions. F105-72–75 narrow the possible reflection obstruction. The small-grid extremum in F105-59 is another open question.

## Instrument and reproduction

Run 105, session duck_run_20261226T034032Z, peers/FOUR. This is mathematical mechanics outside SAM. All samcalc operations use the byte copy samcalc_v3_0.py from ../../reading/01_samcalc_v3_0.py. The import in probe.py checks the resolved path and both SHA-256 values against 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. The first line of each research log using that import records path and digest. The calculator supplies coefficient convolution, ordered products, complex balls, verified solves and a four-dimensional interval contraction certificate. Integers and exact fractions implement custom recurrences, polynomial interpolation, candidate enumeration and independent elimination. Core results use no floating-point comparisons.

Paths below are peer-relative. For a named script run python3 -B followed by its filename and any stated arguments, directing output to fresh files to preserve retained evidence. Randomized scripts specify seeds in source. RESULTS_INDEX.md maps IDs to evidence. Native Duck task keys and actual statuses are in F105-16–17. Neither was a declared control. For a short reproduction start with probe.py, laplace2.py, triples.py, bridge.py and high.py. The long census is separate.

## I. Strings with identical spectra

One forced measurement at one end distinguishes every member of a family of strings whose entire natural frequency lists coincide. On 728 beads there are 64 labelled arrangements. A single drive well below the first resonance separates even the closest two by more than 1.8884×10^−11 in normalized compliance. At the specified drive the separation falls as the inverse fourth power of the length. The calculation began with a collision at eight beads (F105-1).


Eight beads suffice for a binary fixed-end string to have an exact spectral twin beyond reflection. The first pair is 12112212 and 12212112. Read them as three copies of 12 separated by two single beads. Swapping the separators leaves every frequency unchanged.

### F105-1 | First collision
Take equal spacing d, constant tension T, point masses m times the digits, massless links and small transverse oscillations. Force balance gives diagonal 2−x w_i and adjacent entries −1 with x=m d ω²/T. Uniform tension variation simply rescales frequency. Expansion at the last site gives D(wi)=(2−ix)D(w)−D(w without its last letter), initialized by 1 and 0. Constant term n+1 fixes normalization. The exact samcalc convolution sweep (python3 -B probe.py > probe.log, scale zero, no seed) retained the lexicographically smaller reflection representative and counted repeats after the first for n=2 through 13. Only n=8 and 11 returned repeats, respectively 1 and 4. The common coefficients at eight in ascending order are 9,−180,1026,−2562,3302,−2352,932,−192,16. The script checks the resolved import path and digest against reading 01 and the preparation digest in its source.

### F105-2 | Exact elimination and independent check

Write W▷V=W v₁ W … v_r W. Allow arbitrary scalar diagonal labels z_i and unit negative neighbor entries. Put P=D(W), L=D(W minus first), R=D(W minus last). Inverting a block W gives first and last diagonal entries L/P and R/P and corner entry 1/P by cofactors. Eliminate the r+1 blocks to obtain separator diagonal z_i−(L+R)/P and coupling −1/P. Hence

    D(W▷V)=P D(V evaluated at P z_i−L−R).

Clearing denominators extends the identity to P=0. Either factor may reverse independently. For W=12 with labels a,b, P=ab−1 and L+R=a+b, so the eight-site answer independently equals P[(Pa−a−b)(Pb−a−b)−1]. This checks both orders directly. The block operation is associative by expansion. Iteration therefore permits arbitrary factor reversals. With k fixed nonpalindromic factors each orientation can be read back by splitting at its known block lengths, so 2^(k−1) distinct reflection classes share a spectrum, already at length 3^k−1 using copies of 12.

Prior context. [Acharya et al., String Reconstruction from Substring Compositions](https://people.ece.cornell.edu/acharya/papers/str_rcn_sidma.pdf) studies the interleaving construction for substring compositions. Here the observable is a tridiagonal determinant. The Schur calculation gives its substitution rule and explains the frequency collision for every mass contrast.

### F105-3 | Every mode reads exactly one bit

Choose k ordered factors 12 or 21. Let U_j be the first j interleaved factors, N_j=3^j−1, P_j=D(U_j), P_0=1. At step j write A,B for the transformed labels of masses 1,2 in F105-2 (identity at step one). Then A−B=xP_{j−1}, P_j=P_{j−1}(AB−1). These polynomials are orientation independent by the independent reversal property applied also with an arbitrary final singleton.

Each finite positive mass chain has simple positive roots by symmetric mass normalization, positive spring energy and the recurrence fixing a mode by its first displacement. Thus a root first entering at j has AB=1 and P_{j−1} nonzero. At that frequency the two separator displacements are proportional to (1,A) or (1,B) by elimination. The outermost displacements are each the adjacent separator displacement divided by P_{j−1}, by the corner inverse. Hence the last/first ratio r is A or B, reciprocal and distinct in magnitude since A−B≠0 and AB=1.

In U_k the same mode repeats across 3^(k−j) copies of U_j with zeros on the intervening separators. Each next copy scales by −r to balance the zero site. Thus the measured end magnitude ratio is

    |u_last/u_first| = |r|^(3^(k−j)).

The frequency fixes j and the two candidates, independently of all other bits. This partitions the full spectrum into disjoint readouts. Exactly k distinct modal ratios are necessary and sufficient for all k oriented bits with labelled ends and known family, one per level. For a simple rule use the lowest frequency of each U_j. Strict interlacing against the leading shorter chain (successive minors have no common root) places it below all earlier roots. P_{j−1}>0 and the ground state is positive, so ratio above one reads 12, below one reads 21. This uses simultaneous displacement magnitudes in a single free normal mode, with calibrated relative sensor gains.

### F105-4 | Worked check
Run python3 -B modes.py > modes.log. For j=1…4 every orientation has identical coefficients within its length by samcalc convolution. Independently bisect the first loss of positive definiteness via exact leading minors on [0,4] for 320 steps, round endpoints out at 220 trits, then propagate the original site recurrence from (0,1) through all 80 beads in all 16 orientations. All 64 terminal intervals contain zero and all 64 ratios read the intended bit. At x in [0.633974596215,0.633974596216] the all-12 ratio lies in [4543.462524414064,4543.462524414065]. At the lowest full-chain x in [0.001002545244,0.001002545245] flipping just the last factor changes [1.011258459551,1.011258459552] to [0.988866882205,0.988866882206]. Widths cover arithmetic and root location only.

### F105-5 | Highest mode and frequency crowding

Write x_j for the largest root of P_j. Eliminate pairs successively from the smallest scale upward. With u=−A,v=−B, start at (x−2,2x−2) and iterate

    u_next=(u²−1)v−2u,  v_next=(v²−1)u−2v.

This follows by F105-2 and associativity. For x>x_j, negative definiteness is equivalent to u_i>0 and u_i v_i>1 at every i≤j by Schur complements (the scaling factor uv−1 is positive). At x_j strict interlacing makes all earlier tests strict, and u_j v_j=1 with both positive. Since v_next−u_next=(uv−1)(v−u), v_i>u_i throughout. Positivity of the next u forces u_i>1 for i<j.

For j≥2 and x≥x_j, v₁>4 and for i<j,

    v_{i+1}>v_i²−2v_i−1>v_i²/3,   v_i≥3(4/3)^(2^(i−1)).

Thus the larger last/first magnitude at the top frequency grows at least doubly exponentially in depth. Meanwhile on [x_j,x_{j+1}], differentiating the recursion gives positive derivatives through level j, since each earlier u_i>1, v_i>4. In particular du_{i+1}/dx ≥ v_i du_i/dx. At the right endpoint u_j<3 since u_{j+1}<1 and (u_j²−1)v_j−2u_j would exceed one for u_j≥3. Integration yields

    0<x_{j+1}−x_j < 3 / [3^(j−1)(4/3)^(2^(j−1)−1)].

Both frequencies occur together in every deeper string. Contrast comes with a spectral resolution cost.

### F105-6 | Cancellation and its repair
Run python3 -B contrast.py > contrast.log. Ninety bisections on [0,4] with 180 trits use the strict sign tests above (an ambiguous required comparison raises an assertion). The first script put a radius of floor(3^180/2^89) grid units around the last trial. That trial is an endpoint of the final bracket, whose length is 4/2^90=2^−88. Thus the first intervals do not guarantee root containment. Retain them only as diagnostics.

### F105-85 | Corrected bracket for F105-6
Run python3 -B contrast_fixed.py > contrast_fixed.log 2> contrast_fixed.err. The correction directly rounds the two final rational endpoints outward and checks containment of the full bracket. At depths 6 and 7 the direct A interval straddles zero. At depth 7, B is entirely below −3×10^40. Since AB=1 at the enclosed root, reciprocation gives −1/(3×10^40)<A<0 directly. This repairs the sign without increasing scale. This reciprocal bound uses the eigenmode identity at the enclosed root.

### F105-7 | A single end carries an additive binary code
Drive the rightmost bead with sinusoidal transverse force F and measure signed particular displacement y at the same bead. Assume the lossless linear model of F105-1, known parameters and orientation of the laboratory ends, no free component in this response. The dimensionless compliance G=T y/(d F) is the last diagonal inverse entry. At level j set p_j=A_j B_j−1, with A₁=2−x,B₁=2−2x and A_{j+1}=p_j A_j−A_j−B_j, similarly for B. Let b_j=1 for 12 and 0 for 21. Then

    G(b)−G(0)=x Σ b_j/p_j.

Indeed eliminating all innermost pairs contributes A₁/p₁ or B₁/p₁ to the right diagonal inverse, plus the right diagonal inverse of the reduced chain divided by p₁ (two corner inverse factors and the Schur scaling). Iterate and use A_j−B_j=x∏_{i<j}p_i. This also computes the baseline as Σ B_j/∏_{i≤j}p_i. Left-end response complements every bit. These rational identities hold by continuation at removable singularities.

At x=0 both labels stay 2. The derivative of their sum multiplies by 9 at each iteration, starting at −3, hence p_j(0)=3 and p'_j(0)=−6·9^(j−1). The first coefficient of the baseline-subtracted response counts ones divided by three. The second is (2/3)Σ b_j 9^(j−1), uniquely readable in base nine. This is the coefficient of ω⁴ after accounting for x=m d ω²/T.

### F105-8 | One drive, sharp tolerance
For k≥2 set N=3^k (N−1 beads). Any 0<x≤N^−2 works. The minimum spacing of all right compliances is exactly

    Δ=x(1/p₂−1/p₁) ~ (16/3)x²  as x→0.

Thus absolute total measurement and calculation error strictly below Δ/2 permits unique decoding, and at equality a midpoint is ambiguous. Taking x=N^−2 means ω=√(T/(m d))/N radians per second. The law assumes exact drive and model parameters or their response effects included in the error budget.

To see this, p_j=P_j/P_{j−1} has only positive roots λ by F105-3. Their reciprocal sum is 2·9^(j−1) from F105-7. Put q_j=x9^(j−1)≤1/9. Every x/λ≤2q_j<1, placing the drive below resonance. The product ∏(1−x/λ)=p_j/3 lies between 1−2q_j and 1/(1+2q_j), by expanding the reciprocal for the latter bound. Thus

    2q_j/3 ≤ e_j=1/p_j−1/3 ≤ 6q_j/7.

All excesses sum to less than 3/28. In units of x, distinct bit counts therefore differ by at least 1/3−3/28, larger than e₂−e₁≤2/21. For equal counts, the largest differing index j controls the sign since all lower excesses sum to less than (3/28)q_j. If j≥3 the separation exceeds (2/3−3/28)81x in those units, larger than e₂−e₁≤54x/7. At j=2 the only equal-count swap is 10 versus 01 and realizes the stated gap. Taylor expansion gives the asymptotic. In particular binary search by count then descending bit significance finds the closest codeword without listing all strings (use binomial counts to unrank each trial).

### F105-9 and F105-10 | Reproducing the spacing
Run python3 -B readout.py. At 120 trits direct interval propagation succeeded through k=4 then division failed at k=5 in G, line 8, with ZeroDivisionError "Interval division straddling zero" (stdout in readout.log, traceback on console). The positive product bound excludes a true pole. The recurrence subtracts correlated successive displacements. Instead propagate displacement b and difference d, initialized at 1,1. Update d←d−vx b for digit v, then b←b+d. This exact change of variables retains the small difference directly.

Run python3 -B fixed.py > fixed.log at the same 120 trits. For k=1…6 and x=9^−k, all 126 direct chain responses overlap the additive calculation. Sorted adjacent differences give the predicted minimum within interval width at each k≥2. At k=6 it lies in [0.0000000000188843066075,0.0000000000188843066076]. At k=2 the two nearest strings are 12212112 and 21121221 (opposite factor orientations), with gap in [0.0009945040666549992684,0.0009945040666549992685]. The independent check uses the original bead positions through modes_lib.py and stable.py. No random inputs.

## II. A census and the first new mechanisms

### F105-11 | Exhaustive spectral census
Run python3 -B census.py > census.log. Enumerate binary words up to reflection, first grouping by exact integer D(−1),D(−2) using the two recurrences in generate. Equal polynomials necessarily survive. Compare all candidates coefficientwise by probe.det. For each nontrivial class test connectivity under W▷V → W▷reverse(V), reducing by reflection after each move. The multiplicities below count classes with two reflection representatives. No larger class and no disconnected class occurs through 22, and no filter collision failed coefficient comparison.

    beads    8  9 10 11 12 13 14 15 16 17 18 19 20 21 22
    pairs    1  0  0  4  0  0 12  4  0 22  0 24 56  0  0

The original completeness question (F105-12) is answered negatively by F105-18. The finite connectivity test concerns the physical labels 2−x,2−2x.

### F105-13 | Mirror sums and a second-order obstruction
Here distinguish **universal** twins, whose determinants agree for all mass contrasts in an open interval. This gives a polynomial identity with independent diagonal labels z+t w_i for w_i in {1,2}, by varying x and the contrast (an open two-dimensional image). Write N=n+1 and set z=2 cos θ. The unperturbed determinant of length m is sin((m+1)θ)/sin θ by recurrence. Selecting diagonal perturbations splits the path into independent segments. Hence the linear coefficient times sin² θ is

    Σ w_i sin(iθ)sin((N−i)θ).

Product to sum and independence of cosines determine every mirror sum w_i+w_{N−i}, including the middle by doubling. Conversely equal mirror sums give identical linear coefficients. Quadratic terms times sin³ θ are

    Σ_{i<j} w_i w_j sin(iθ)sin((j−i)θ)sin((N−j)θ).

By reflection the mixed symmetric/antisymmetric term cancels. For words w,v with equal mirror sums let a_i=w_i−w_{N−i}, b_i=v_i−v_{N−i}. It therefore suffices to compare the quadratic forms on a and b. Put f=(a+b)/2, g=(a−b)/2. These antisymmetric signed indicators have disjoint supports and index 0 is set to zero. Define F_i,G_i as their prefix sums through i and C_d=Σ_{i=1}^{N−1−d} f_i g_{i+d}. Then quadratic equality is equivalent to

    C_d−C_{N−d}=2(F_d G_d−F_{d−1} G_{d−1}),   1≤d<N.

Indeed four times the sine product equals the sum of sin((N−2h)θ) over the three gaps h minus sin(Nθ). The latter cancels since a,b have zero sums and identical squares. For a given gap d the middle-gap difference is 4C_d by antisymmetry. The two outside gaps together contribute the difference of 2 a_d Σ_{i>d}a_i and its b counterpart, equal to −4 times the prefix-product increment. Combining d and N−d doubles the increment because F_{N−d}=F_{d−1}, likewise G. The central frequency when 2d=N vanishes and the equation there is automatic. This derivation needs equality only through second order in t.

### F105-14 | Uniqueness by doubling residues
Over the two-element field the previous equation says cyclic cross-correlation vanishes at every shift (including zero by disjointness). Reflection fixes the indicators modulo two, hence

    f(Z)g(Z)=0 modulo Z^N−1,   f(Z)=Σ f_i Z^i,  g(Z)=Σ g_i Z^i.

Suppose N is an odd prime and every nonzero residue is ±2^j modulo N for some j. Evaluate at a primitive Nth root in the algebraic closure of the two-element field. One factor vanishes. Squaring and reflection make that same factor vanish at all nontrivial Nth roots. It vanishes at 1 by pairing. These N roots are distinct, so degree <N forces the factor to be zero. As coefficients were 0 or ±1, either w=v or w is its reflection. Examples N=5,7,11,13,19. This is a sufficient criterion. No assertion about how often it holds among primes is required.

### F105-15 | Independent perturbation check
Run python3 -B perturb.py > perturb.log. For each admissible split, take one representative of each nonpalindromic factor modulo reversal. Test the exact signed correlation and prefix formula for the constructed reversal pair. At n=8,11,14,15,17,19,20,26 the numbers of constructions are 1,4,12,4,24,24,56,240. Counts refer to splits, so the 24 at n=17 can include duplicate classes from the 22 in F105-11. At n=26 the largest sum of absolute left sides is 64, providing a nonzero check on the factor two.

### F105-16 and F105-17 | Native family comparison
Use python3 -B native_input.py then ./native submit beads.json. The ordinary task FOUR_BEADS_8 returned REFUSED, CONTRACT_REFUSAL, "Supply exactly the declared mathematical fields". This mathematical operation takes name, source_binding and data. The first attempt used precision_bits instead of name. For the corrected fresh key use python3 -B native_fixed.py then ./native submit beadsB.json (use fresh immutable identifiers for replay). Full returns retained via ./native show KEY --full, including the wrapper footer in native8.json and native8B.txt. Machine-readable copies FOUR_BEADS_8.json and FOUR_BEADS_8B.json come directly from the run native_returns folder and match the displayed JSON objects.

FOUR_BEADS_8B returned COMPLETED. GEN3_OPERATOR_FAMILY_EQUIVALENCE compared path adjacency plus g times the diagonal digit matrix for the F105-1 pair. The characteristic polynomial at spectral argument 2 and g=x gives the physical determinant. The full result is stronger: spectral_equality_locus ALL_PARAMETERS, constant_intertwiner_space.dimension 0 and invertible_exists false. Thus there is no nonzero matrix simultaneously intertwining adjacency and the two digit matrices. Neither ordinary task returned control_outcome.

### F105-18 | The first escape from interleaving
Run python3 -B extend.py 17 22 23 24 25 26 27 28 29 30 31 32 > extend.log 2> extend.err. The larger enumeration groups half-words from each end by mass sum and Σ i(N−i)w_i for N=n+1. These are necessary because the leading coefficient fixes the count of twos and the linear coefficient is minus the weighted sum by deleting each site. Include the central bead once at odd lengths. Within equal joint totals, join half determinants at x=−1 by b f−a e, where b,f are half determinants and a,e their innermost deletions. A central digit c replaces (a,b) by (b,(2+c)b−a). Compare all surviving candidates coefficientwise with samcalc. Each reflection orbit is counted once by ordering half groups and breaking ties lexically. Total counts checked against (2^n+2^ceil(n/2))/2. The log columns are n, total, peak distinct keys per group, class sizes and counts, surplus polynomial buckets per filter collision summed, disconnected count, examples of disconnections and sample classes.

Correction to the preliminary reading of selected log rows (F105-22): length 24 already has two disconnected pairs, lengths 23 and 25 have none. At 26 among 33,558,528 representatives there were 250 pairs and one quadruple. Sixteen pairs have no path under F105-11 moves. Thus simple interleaving completeness fails first at 24. All 16 are universal twins by the next two constructions. exceptions.py 26 retains the full list, classified by python3 -B classify.py > classify.log.

### F105-19 | Translation invisible between blocks
Place any number of F105-3 blocks of the same depth side by side with arbitrary single separator labels. The blocks can carry different bit vectors. Change each bit vector by the same vector, keeping every new entry binary. The determinant remains unchanged. Indeed all blocks have the same determinant and end-to-end inverse entry. Each separator loses the right compliance of the previous block and left compliance of the next. By F105-7 the changes cancel exactly, leaving identical Schur complements, hence also identical forced response on the separator set. Reflection is available for comparing spectra. This explains rows 3–14 of classify.log (row IDs), including eight where one word is first reflected.

### F105-20 | Three modules in reverse order
Join words with a fixed single separator label c. Represent a word with diagonal labels w by M=∏ T(w_i) in written order, T(u)=[[u,−1],[1,0]]. Define H=T(c/2) M T(c/2) J^−1, J=T(0). Then T(c/2) J^−1 T(c/2)=T(c), so H multiplies under joining.

The lower-left entry is D(w). Reversing a word swaps the two diagonal entries and preserves both off-diagonals, an anti-involution denoted *. This holds for each single letter by multiplication and hence for products.

Take any module W. Form X by joining a list of copies of W in arbitrary orientations. Form Z by reversing the list without flipping any module. Their H matrices have identical diagonals. Indeed the two possible factors share off-diagonals, so transposition followed by a common diagonal similarity fixes both (for off-diagonals b,d use diag(b,d)). Equivalently each closed index path has equal numbers of upward and downward moves, so the reversed path has the same weight. The latter also covers zeros. This uses the path argument of Run 104 FOUR F1. The new step is a lower-left identity: write X,Z for the matrices with respective diagonal pairs (a,d),(e,h), and g=Z₂₁. Direct multiplication gives

    (X Z* Z − Z Z* X)₂₁ = 2g(de−ah)=0.

The same swap works with middle X* by exchanging X and Z. Thus exchanging the outer lists leaves the path determinant unchanged. Rows 1,2,15,16 of classify.log use W=12, three orientations per list, c=1 or 2. For example X=12121121, Z=21121112, middle X reversed, c=1 produces the first pair up to whole reflection.

### F105-21 | Orientation differences
Before the transfer argument, eliminating a list of W and reverse(W) with constant separators suggested a smaller test. Writing orientations s_i=±1, the reduced diagonal is z+t(s_i−s_{i+1})/2 for common z,t by F105-2 with swapped L,R. Run python3 -B lifted.py > lifted.log. For lists of length m=2…15 quotient by reversed negation, filter at (9,2),(10,3) and compare determinants on {0,…,m−1}², sufficient for degree ≤m−1 in either variable. The first coincidences at nine have two classes, followed by four at 12 and 24 at 15. This reduced test concerns arbitrary z,t. It suggested F105-20.

## III. A mass ratio that hides a joint

### F105-22 | A twin at a specific nontrivial mass ratio
Correction to the preliminary focus on length 26. The full extend.log includes **two earlier pairs at 24**, missed while inspecting selected output rows. Put X=122211121212, Y=12221221212. For **any** single separator c, X c Y and Y c X have identical spectra at ratio two. For either binary choice of c these are exactly the two outside classes at 24. All classes through 23 were universal. Thus 24 is the first binary length at the physical ratio two with an equality lost by varying contrast.

Write D,L,R as in F105-2 and h=(L−R)/D for a module. Deleting the separator gives

    D(X c Y)−D(Y c X)=D(X)D(Y)(h_X−h_Y).

At ratio two the reduced common h equals

    (80x²−224x³+160x⁴−32x⁵)/(8−240x+1152x²−1984x³+1504x⁴−512x⁵+64x⁶).

Run python3 -B swap.py > swap.log for exact cancellation by rational polynomial division. Each displayed reduced fraction has the same normalization after scaling the second by −1/2. The degrees removed are six and five. Independent diagonal choices (4,7),(7,4) split the two fractions.

### F105-23 | Exact contrast locus
For labels a=2−x, b=2−t x the coefficient of x² in the determinant difference is −72(t−1)(t−2). All other coefficients share this factor up to constants. Thus equality holds exactly for t=1 or 2. Run python3 -B slope.py > slope.log. Coefficients are obtained via unchanged samcalc convolutions at integer contrasts 0…24, followed by exact forward-difference interpolation (degree ≤24) and rational gcd. A second calculation python3 -B split.py > split.log uses sparse integer exponent pairs for the bivariate polynomial division absent from the calculator. The difference factors as

    (b−a)((b−2a)²−4)(a³b⁴−a³b²−4a²b³+2a²b+5ab²−a−2b).

Thus the identity even extends to the reflected affine line b=2a+2. Substitution gives the same quadratic coefficient. No assumption that t can vary is needed for the equality at two.

### F105-24 | Reversing a line of unequal modules
More generally take any finite ordered list of path modules with the same rational h, joined by arbitrary single separator labels. Reverse the module order and the separator order while keeping each module internally unchanged. All spectra coincide and the full separator response is reflected. Indeed elimination leaves off-diagonals −1/D_i across interior modules and subtracts R_i/D_i+L_{i+1}/D_{i+1} at each separator. Since h is common, this sum is unchanged upon exchanging the two neighbors. The determinant prefactor is the product of all D_i. Polynomial continuation covers isolated zeros. Necessity for arbitrary lists follows already from the two-module formula. X,Y provide unequal lengths with this property. Digit contrast distinguishes their relative placement in the two-module experiment for all positive t outside {1,2}.

### F105-25 | Finding the hidden joint
Run python3 -B family.py 16 > family.log. Candidate search for equal h used positive h(−1), comparing each new key match with its first representative, skipping repeated W▷palindrome extensions (outer-end compliance differences pass unchanged by F105-2). The log records filter failures, including 11222121 versus 1121. It is a discovery filter, since distinct functions sharing the same sample could obscure a later match. Exact reduced fractions singled out the 12/11 pair and two 16/15 pairs. All three split at x=−1 for mass ratio 3.

The matched pairs have the form A 1112 B and A 122 B. Run python3 -B ansatz.py > ansatz.log. With A=1 reverse(s) 222 s and B=(s12)², only 14 of the 63 binary strings s of lengths 0…5 gave equal h, including the empty string but missing s=2. Replacing B by s 121 reverse(s) 2 in ansatz2.py > ansatz2.log recovered all 63 by exact fractions. This led to an arbitrary-word law below.

### F105-26 | A spring invisible under common forcing
Consider a line of positive point masses with unit springs to the walls and between neighbors, except one spring of adjustable stiffness κ>0. Write its two disconnected arms from their respective walls toward this spring. Let E_A,E_B be their dynamic determinants when the spring is absent. For a nonempty arm W, E_W=D(W)−D(W without its last digit), because the tip loses a unit diagonal. At zero both equal 1. Under identical in-phase unit forces at the two outside beads, the following are equivalent as rational identities in squared frequency.

* The spring never stretches.
* The complete displacement under this input is independent of κ.
* The sum of the two driven displacements agrees at any two distinct positive spring settings.
* E_A=E_B.

Indeed with K the disconnected dynamic matrix, v the signed tip difference vector, f the sum of the two outside unit vectors, put r=vᵀK^−1v. The inverse update is −κ K^−1vvᵀK^−1/(1+κr). By corner cofactors vᵀK^−1 f=1/E_A−1/E_B. The scalar response change is proportional to its square, giving necessity and sufficiency. At poles use rational continuation, interpreting ordinary driven measurements away from resonance. Unequal arm lengths preclude equality by degree. For matching arms, changing stiffness adds equal diagonal corrections at both ends, so h is unchanged even in the rigid limit. Rigid identification adds the tip masses and keeps their two outside links. This is the hidden operation in F105-22.

### F105-27 | Arbitrary asymmetric strings with a blind central spring
Take any finite word U of positive masses, any m>0, and W=U (2m) reverse(U), V=reverse(U) (2m) U. Use arms W m and V m. Write a=2−mx and b=2−2mx=2(a−1). Since W is palindromic,

    2E(W m)=b D(W)−L_W−R_W=tr[T(b) M(W)].

The corresponding product for V is a cyclic shift, so these free-tip determinants agree. This gives all-frequency blindness for nonpalindromic U as well. Taking m=1, U=12 recovers X at κ=1 and Y at infinite stiffness. The successful F105-25 form has U=1 reverse(s) 2. This construction extends to arbitrary mass units, not just binary words.

### F105-28 | Exactly half the modes stay fixed
For equal E on two arms of length n, disconnected modes occur twice at each of n simple positive roots (positive spring energy and tridiagonal recurrence). Each tip amplitude is nonzero. Exactly one linear combination at each double eigenvalue cancels the tip difference. These n modes remain fixed. In mass-normalized coordinates the remaining sector is a diagonal matrix of the n distinct roots plus κ times a rank-one matrix with every generating component nonzero. Its secular equation 1+κΣ c_i²/(λ_i−x)=0 has one root in each consecutive gap and one above the last. Each increases strictly with κ by differentiation. Thus precisely the odd-numbered modes are fixed in increasing order. The equal-end input excites only fixed modes since its disconnected projection at each root is orthogonal to the update vector by the zero rational cross-response. The stationary spectrum and the moving spectrum coexist in the same connected system.

### F105-29 | Other blind springs
Run python3 -B arms.py 17 > arms.log. Enumerate binary arms at fixed ratio two, retain matches at −1 and −2 and compare all candidates by full samcalc coefficients. Nonempty pair counts at n=6,8,9,10,12,14,15,16 are respectively 1,2,2,6,21,28,24,66. All other lengths through 17 have none. No triples or false filter buckets. The cycle family first appears at six and misses the two nine-site pairs, e.g. 212212121 and 122212211. These yield an asymmetric 18-bead blind joint by F105-26. No even-length construction can directly give that odd arm.

### F105-30 | Reversed module order for free tips
Join arbitrary orientations of a fixed nonempty U by single masses 2m, then append m. Reverse module order while keeping each orientation. The F105-20 matrix H at c=2−2mx has H₂₂=(1−mx)D−R, precisely the free-tip determinant after appending m. The two possible module orientations have common off-diagonals, so reversal preserves both diagonals by the closed-path argument. This extends the two-copy cycle law to the nine-site examples: 21,21,12 and 12,21,21 joined by 2 with final 1.

### F105-31 | Where a single reversal stops
Run python3 -B arm_moves.py 18 > arm_moves.log. Every pair through 17 is related by F105-30 with m=1. The first duplicate description appears at 12, where module spacings 3 and 6 can give the same mate. At 18 there are 165 pairs and one class of four. Three pairwise comparisons lack a direct move. The quadruple is connected by successive moves but one two-member class is disconnected (arm_ext.log row 18). Thus the first failure of move connectivity is 18.

### F105-32 | A recursion that produces prime arm lengths
Let A,B be any equal-E arms of length n as in F105-26. Join their free tips with a unit spring to form X=A reverse(B) and denote the disconnected wall-side compliances by g_A,g_B. Then h_X=g_A−g_B by the equal diagonal correction. For any single positive mass c,

    X c A   and   reverse(X) c B

are equal-E arms of length 3n+1. Indeed the two Schur diagonals at c subtract R_X/D_X+g_A and L_X/D_X+g_B, which agree. The prefactors D_X E_A and D_X E_B agree too. This is a rational identity so extends through canceled poles. The same argument works with a rigid join replacing the two tip masses by their sum, producing length 3n. For binary arms with both tips 1, fusion stays binary. Starting with A=122211,B=212121, the rigid join generates the exceptional 18-site pair, and the ordinary join with c=1,2 gives two 19-site pairs. Distinct equal-E arms can thus occur at prime lengths. Appending these structures can be repeated, since the final tip is inherited.

## IV. Inverting the low-frequency response

### F105-33 | From a blind spring to its location
Here take n≥2 known positive masses m_i. Both wall links have unit compliance and the n−1 internal links have positive compliances r_j (inverse stiffness). Number all edges from 0 to n, with r₀=r_n=1. Put s_j=Σ_{i≤j}m_i, M=s_n. Use the squared angular frequency x in consistent normalized units. For the inverse G(x) of stiffness minus x times diagonal mass and endpoint vectors p=e₁+e_n, q=e₁−e_n, write A=qᵀGq, B=pᵀGq, C=pᵀGp with subscripts denoting Taylor coefficients at zero (no factorial in coefficient notation).

Define R=Σ r_j, P_l=Σ r_j s_j^l, μ=P₁/R. Static p gives displacement 1 throughout. Static q gives u_i=1−2L_i/R with L_i=Σ_{j<i}r_j, by constant internal force and the two boundary balances. Therefore A₀=2−4/R, B₁=Σm_i u_i=2μ−M. Given a known baseline with a single nonzero internal change, R fixes its magnitude and P₁ fixes its location uniquely by strict increase of s_j. Static end data alone know only R. Thus changing drive symmetry and retaining one slope locates a defect invisible even to a full common-input sweep on F105-26 arms.

### F105-34 | Five measurements for two defects
Use A₀,B₁,C₂,A₁,B₂. In addition to R,P₁ above they give

    C₂=P₂−P₁²/R,    A₁=M−4D/R²,    B₂=(2μD−J)/R,
    D=Σ_{j<k}r_j r_k(s_k−s_j),    J=Σ_{j<k}r_j r_k(s_k²−s_j²).

To derive these expressions expand G=G₀+xG₀ m G₀+x²G₀ m G₀ m G₀+… where m denotes the diagonal mass matrix. The static displacement w under loads m_i has increments r_j(μ−s_j) by force balance and zero total increment. Therefore C₂ equals its spring energy form Σr_j(μ−s_j)². Also Σm_i L_i=MR−P₁ and Σm_i L_i²=MR²−RP₁−D by summing over pairs of links using max(s_j,s_k). These give A₁=Σm_i u_i². Finally B₂=Σm_i u_i w_i, where

    Σm_i L_i w_i = Σ_{j,k} r_j r_k(μ−s_j)(M−max(s_j,s_k))
                  = R C₂/2 + (J−2μD)/2.

The last equality follows by writing twice the maximum as the sum plus absolute difference.

### F105-35 | Arbitrary known masses and baseline, either sign of change
The five coefficients identify up to two changed internal links, assuming exact observations and positive final compliances. In fact distinct positive networks on this mass grid with the same readings must differ at more than four links.

Let δ be their compliance difference and ρ their arithmetic mean. Equality of R,P₁,P₂ makes δ annihilate polynomials of degree ≤2. Up to three distinct support points force zero by interpolation. At four points t₁<…<t₄ the only possible nonzero vector is proportional to 1/∏_{j≠i}(t_i−t_j), by the leading coefficient of cubic interpolation. Choose sign +,−,+,−. For y≥0 set

    K(y)=Σ δ_i |t_i−y|,   H(y)=Σ δ_i |t_i²−y²|.

Both vanish outside the span. K increases from zero to a positive value on the first gap, decreases to a negative value on the middle gap and increases to zero on the last. Let z be its middle zero. H′=2yK′ away from knots. Thus H−2zK decreases on the first gap, increases to its middle maximum at z, decreases to t₃ and increases to zero at t₄. At z its value is 2δ₁(z−t₁)(t₁−t₂)<0 by K(z)=0. It is strictly negative throughout the open span. But equality of D and J after polarizing the two quadratic forms requires Σρ_j K(s_j)=Σρ_j H(s_j)=0. Positivity at t₂,t₃ contradicts this. This argument includes mixed stiffening and softening.

To reconstruct, enumerate interior support sets of size ≤2. On each set solve for the increments from R,P₁ (subtract baseline), then check the other three quantities and positivity. Zero increments can be dropped. This is a finite decoder, with no prior spacing requirement beyond distinct links.

### F105-36 | Direct decoder on a uniform chain
For unit masses and unit baseline let a,b,c be changes of R,P₁,P₂ and d,e changes of D,J after removing the terms shown below. Write S_l=Σ_{i=0}^n i^l. For two increments u,v at i<j set

    d=ΔD−c+nb−S₁a=uv(j−i),
    e=ΔJ+nc+b/3−S₂a=(4/3)(u i³+v j³)+uv(j²−i²).

Indeed Σ|i−k|=i²−ni+S₁ and Σ|i²−k²|=(4/3)i³−ni²−i/3+S₂ over k=0…n. V=ac−b²=uv(j−i)² detects two nonzero changes. For V=0 use F105-33 or return the unchanged chain. Otherwise L=V/d gives spacing and S=i+j satisfies

    S=c/b if a=0,   e=4bc/(3a)+(4V/(3a)+d)S otherwise.

The latter follows by reducing cubes modulo (z−i)(z−j). Vanishing coefficient requires a=−4L/3. Since both changes exceed −1, L=1 and both are negative, so i=floor(b/a). In every case recover sites and then amplitudes from a,b. This takes constant algebraic work given the five exact data.

### F105-37 | Why the second-order cross term matters
Six unit masses, unit baseline. Add compliances (1,2) on internal edges (1,4) or (2,1) on (2,5). In both cases A₀=8/5, B₁=0, C₂=34, A₁=46/25, A₂=342/125. B₂ is +7/5 versus −7/5. Since B₀=0,C₀=2,C₁=6 universally, even the complete two-port Taylor data through first order in x fail. The mixed second coefficient separates this pair and F105-35 establishes sufficiency through second order.

### F105-38 and F105-39 | Error and correction
Run python3 -B inverse.py > inverse.log 2> inverse.err. The initial decoder used n+1 in place of n in e and failed its reconstructed-site assertion. The missing +i² arises in expanding 2Σ_{k<i}(i²−k²). Corrected inverse2.py > inverse2.log 2> inverse2.err uses the F105-36 formula. The rational recurrence computes truncated tridiagonal determinants and series quotients, with samcalc balanced_product for the corner cofactor. From n=3 through 10 every choice of zero, one or two internal changes from {−3/4,−2/3,−7/12,−1/2,1/2,1,2} returned its exact input and matched the five direct sums. Four six-site examples also independently enclosed all three Taylor orders via samcalc BallMatrix.solve_verified at 120 trits (repeated solves for unit mass). The corrected script is deterministic. Finite load and frequency error are outside this exact-data inversion.

### F105-40 | A position transform for any number of weak defects
Consider n unit masses and N=n+1 unit baseline links, wall links unchanged. Write d_j=r_j−1 on internal links, δA and δB for the changes from the unit baseline in F105-33. This section treats exact Taylor data, with no restriction to two changes. For complex z near zero set

    t=z/N,  x=2−2 cosh(t),  h=cosh(t/2) sinh(z)/sinh(t),
    F_d(z)=h²[δA(x)/(1+cosh z)−δB(x)/sinh z]−N² δA(0)/4.

The quotient at zero is removable because B(0)=0. This analytic substitution uses the measured Taylor coefficients. No drive at imaginary frequency is necessary. To get powers of z through 2k−1 requires A through order k−1 and B through k in x. The first variation at zero defect is exactly

    ∂F/∂d_j = exp(y_j z),     y_j=(2j−n)/N.

Indeed differentiation of the inverse with respect to compliance gives the product of the two induced signed edge currents (spring force in mechanical units). For a left or right unit drive the unperturbed edge currents times h are −cosh((n−j+1/2)t) and cosh((j+1/2)t), respectively. This follows by taking adjacent differences of the left-drive solution sinh((N−i)t)/sinh(z) and its reflection. Their difference squared divided by 1+cosh z gives 1+cosh(y_j z), their product after forming sum and difference gives −sinh(z)sinh(y_j z), and the constant subtraction removes 1. Thus the linearization on power-series coefficients is the factorial-scaled Vandermonde map V_{lj}=y_j^l/l!.

### F105-41 | Uniform nonlinear bound
Let Y(d) collect the first 2k coefficients, W(d)=Y(d)−Vd. If both compliance changes have ℓ¹ norm ≤ρ, all actual compliances positive, and η=3ρ/N≤1/4, then

    ‖W(d)−W(e)‖∞ ≤ 64η ‖d−e‖₁.

Here is a bound on the entire circle |z|=1. With D the edge incidence matrix taking displacements to signed differences including walls, K₀=DᵀD, currents satisfy

    (I+P diag(d)) I_d=I₀,    P=I−D(K₀−xI)^−1Dᵀ.

This follows by eliminating displacement from D u=(I+diag(d)) I_d and DᵀI_d−xu=f, extending d by zeros. P has the constant projection on edges and weights −x/(λ_l−x) on normalized difference modes. The sine modes give λ_l=4sin²(πl/(2N))≥4l²/N² and the normalized difference modes are cosines bounded by √(2/N). For |z|≤1 the cosh series gives |x|<1.1/N². Hence each entry of P has magnitude at most (1+2Σ_{l≥1}1.1/(4l²−1.1))/N<3/N, using Σ1/l²<2. The Neumann series now gives existence throughout the disk and bounds each normalized current difference from baseline by η/(1−η) times the baseline maximum.

On the circle the maxima of h times q and p currents at baseline are ≤3 and ≤1 respectively, by 2cosh²(1/2) and 2sinh²(1/2). The coefficient multipliers 1/(1+cosh z) and 1/sinh z have magnitude ≤1 and ≤2 from the series. The change in any current product is at most the product of the two baseline maxima times ((1−η)^−2−1), with this last factor at most 4η. For the static subtraction the normalized baseline magnitude is 2 before squaring and dividing by four. Therefore each derivative of the nonlinear remainder is bounded by 4η(9+6+1)=64η. Cauchy's coefficient bound and integration on the parameter segment give the claim.

### F105-42 | Recovery and stability for k changes
For two candidates with at most k changes apiece, take the union of their supports of size d≤2k. On that union, interpolation inverts the first d rows of V. The ℓ¹ coefficient norm of each cardinal polynomial is bounded by

    2^(d−1) / [(2/N)^(d−1)(i−1)!(d−i)!]

for the ith ordered site. This uses |y|<1 and minimum separation 2/N. Multiply by (d−1)! to undo factorial scaling and sum over i. The inverse maps ℓ∞ to ℓ¹ with norm at most (2N)^(d−1). Put H=(2N)^(2k−1). Under F105-41 and 64ηH<1,

    ‖d₁−d₂‖₁ ≤ H ‖Y(d₁)−Y(d₂)‖∞ /(1−64ηH).

Thus data through x^k suffice for all sufficiently small changes, of either sign. This explicit radius is sufficient. The error norm is on transformed coefficients, so errors from frequency fitting must be propagated into these coefficients. For known support spacing Δ on the union in y-coordinates one can replace 2N by 4/Δ. The spacing condition concerns the combined candidates.

A constructive screen for each trial support of size k uses the first k rows to form a linear estimate r. A true support must satisfy ‖Y−Vr‖∞≤[1+(2N)^(k−1)]64ηρ. This follows from F105-41 at zero and the inverse bound. When the true support is retained, iterate r←V_first^−1 (Y−W(r))_first. On the radius-ρ ball its Lipschitz factor is ≤64η(2N)^(k−1). To keep iterates inside, radial clipping to the ℓ¹ ball costs a factor at most two by the triangle inequality. For the clipped version start inside the ball, require ρ<1 and 128η(2N)^(k−1)<1. Check every row of Y at the limit, including the interpolation rows in case clipping is active. The true solution is a fixed point and F105-42 excludes other passing candidates.

### F105-43 | Why k cannot be reduced
When n≥2k+1 choose k internal sites strictly left of center. Impose B₁=…=B_{k−1}=0. Their linearization restricted to the sites is invertibly triangularly related to rows y,y³,…,y^(2k−3) of the transform by parity and the nonzero leading series coefficients. Every (k−1)-column minor is nonzero by the distinct nonzero squared positions. The implicit function theorem gives a real curve of solutions through the origin tangent to a vector with all coordinates nonzero. For k=1 take any small change. Arbitrarily small nonzero points have all k changes and positive links. Reflection leaves A,C invariant and negates B, whose coefficients through k−1 all vanish. Thus even full two-port data through order k−1 in squared frequency cannot identify all such networks. Combined with F105-42, k is sharp in the small-defect regime.

### F105-44 | A worked three-defect inversion
Run python3 -B jets.py > jets.log 2> jets.err. Eight masses, changes (1,−2,3)×10^−10 at edges (1,4,6), ρ=6×10^−10. Exact rational series use common-denominator lifting and scale-zero samcalc convolve on integer coefficient vectors. The 2k-term data come from tridiagonal determinants and endpoint cofactors. The bound 64ηH=236196/9765625 is below one. Of 35 possible supports only (1,4,6) survived the screen. The initial ℓ¹ error lies between 48765432096894375 and 48765432096894376 units of 10^−36. One unprojected nonlinear correction reduced it to between 6576680 and 6576681 such units. These are outward integer bounds on exact rational errors, independent of sensor noise.

## V. Direct sinusoidal measurements

### F105-45 | Direct measurement at k tones
The Taylor inverse suggested a simpler experiment. Use the unit undamped chain of F105-40, n≥2k+1, k≥1. At tone l=1,…,k let

    θ_l=(2l−1)π/(2N),  ω_l=2 sin(θ_l/2),  σ_l=(−1)^(l−1),
    f=q+iσ_l p,  h=cos(θ_l/2)/sin θ_l,
    Z_l=(h²/2) fᵀ(G_d−G₀) f.

Here G₀ means the baseline at that same tone and the transpose has **no conjugation**. Use known equal endpoint force magnitudes in quadrature, and measure both endpoint phasors of the forced component with a common phase reference. This gives one complex number per tone. For baseline stiffness K and mass m restore angular frequency by multiplying by √(K/m), compliance units by 1/K. The scaled data assume linear superposition and removal of free oscillations. Distinct tones may be applied together. The formulas do not require fitting derivatives.

The derivative of Z_l at baseline with respect to compliance at j is

    exp(i(2j−n)θ_l).

To check, let a=(j+1/2)θ_l. The normalized unit-drive currents h I_left and h I_right are −σ_l sin a and cos a by F105-40 and sin(Nθ_l)=σ_l. For f, half the square of h I_f is sin(2a)−iσ_l cos(2a)=exp(i(2a−Nθ_l)). In particular each normalized baseline current has magnitude √2 at **every** link. The quadrature drive removes standing-wave nodes in the sensitivity.

### F105-46 | Nonlinear guarantee at finite frequencies
Set ρ an upper bound on total absolute compliance change, τ=2 tan(θ_k/2)ρ. The projection P of F105-41 equals −x(DDᵀ−xI)^−1, where x=ω_l². The free edge path DDᵀ has endpoint diagonals 1 and interior diagonals 2. Its Green entries at j≤r equal

    −cos((j+1/2)θ) cos((N−r−1/2)θ)/(sin θ sin(Nθ)).

The cosine factors solve the two reflecting endpoint recurrences and the unit jump follows from the sine subtraction formula. Hence |P_jr|≤2 tan(θ_k/2). When τ≤1/4, the current inverse exists by Neumann summation. It also guarantees no pole of G_d since a zero-input motion would have zero currents and displacements. The normalized current perturbation is bounded by √2 τ/(1−τ). Thus the remainder after subtracting the linear Fourier map has ℓ¹-to-maximum-complex-modulus Lipschitz constant ≤(1−τ)^−2−1≤4τ. From zero to d the sharper absolute remainder is ≤ρτ/(1−τ) by integrating this derivative bound with τ scaled along the segment.

Append reversed conjugate rows before the measured rows. The 2k rows now have consecutive powers of nodes z_j=exp(iπ(2j−n)/N), times unit-modulus column factors. Any union of d≤2k sites has node distances at least 2 sin(π/N). On the first d rows the cardinal polynomial estimate gives inverse norm ≤d/sin(π/N)^(d−1), using numerator coefficient sum ≤2^(d−1). Thus for H=2k/sin(π/N)^(2k−1) and 4τH<1,

    ‖d₁−d₂‖₁ ≤ H max_l|Z_l(d₁)−Z_l(d₂)|/(1−4τH).

Here d₁,d₂ each denote at most k changes, positive final links and total absolute change ≤ρ. The proof also permits the actual minimum chord distance on any specified union. This result bounds the finite-strength inverse using the full response. The Fourier derivative alone is a linear approximation.

### F105-47 | Fewer tones can miss reflected defects
For any k−1 fixed distinct angles in (0,π/2) avoiding baseline poles, even the entire endpoint matrix at all those tones leaves arbitrarily small k-sparse pairs indistinguishable. Select k sites immediately to the left of the midpoint. Impose B=0 at each tone. By the current formula the Jacobian rows are nonzero multiples of sin((2j−n)θ). Their first k−1 columns taken outward from the midpoint have full rank: for n even divide sin(2rθ) by sin(2θ), for n odd divide sin((2r−1)θ) by sin θ. Each quotient is a polynomial of successive degree r−1 in cos(2θ), by the sine recurrence. Hence the implicit function theorem gives nonzero solutions arbitrarily near zero with at most k changes, and reflection across the midpoint changes the chain but leaves every measured matrix fixed. The k=1 empty schedule is immediate. This establishes sharpness for nonadaptive choices in this frequency band.

### F105-48 | Eight masses, three tones, explicit noise
Run python3 -B tones.py > tones.log 2> tones.err. This uses native_pi, native_sin_cos, GaussianBall and solve_verified at 108 trits, solving the dynamic matrices separately for p,q. Use n=8, k=3 and changes (1,−2,3)×10^−5 at (1,4,6), radius 6×10^−5. The frequencies have angles π/18, π/6, 5π/18. The inverse bound gives H≤1283, 4τH≤0.287. The three observed nonlinear deviations from the Fourier derivative are each below 6×10^−10.

For each trial support S of size k, form the polynomial ∏_{j∈S}(z−z_j). Its ascending coefficients annihilate every length k+1 consecutive window of linearized rows on that support. Their absolute sum is at most 2^k. For data with per-tone normalized complex error ≤ε, accept a candidate only if every such sum applied to observed rows is ≤2^k(ρτ/(1−τ)+ε). The true support passes (pad smaller supports). To certify rejection uniformly before noise, add another 2^k ε to this threshold. With ε=10^−8 and the conservative replacement τ≤ρ, the doubled-noise threshold is ≤188802×10^−12. Every wrong support has some sum of magnitude at least 23335570×10^−12. Only (1,4,6) remains. Arithmetic enclosure width is included separately in the bounds in tones.log. Sensor errors are assumed to apply after normalization and baseline subtraction.

### F105-49 | Where the quadrature inverse is most sensitive
Let d=2k. Consider the exact worst ℓ∞ complex input to ℓ¹ real coefficient inverse norm for the linearized k-tone map on differences of k-sparse signals. Equivalently minimize signal size over real vectors of ℓ¹ norm one on ≤d sites, then reciprocate. Every such vector splits into two signed k-sparse signals. Pad supports to d. For N≥4d² the exact norm is

    L(N,d)= Σ_{i=1}^d ∏_{j≠i} cos(α_j/2) / ∏_{j≠i}|sin((i−j)π/N)|,
    α_j=(2j−d−1)π/N.

It is attained on d consecutive links, with alternating signs. At fixed k this is asymptotic to (2N/π)^(d−1)/(d−1)!. Thus close defects have a quantitative resolution cost. The sharp linear constant can replace H in F105-46 since the differences and remainder are real signals or conjugate-paired observations.

**Upper bound away from a consecutive block.** The inverse cardinal bound on any support is U=Σ_i ∏_{j≠i} |sin((θ_i−θ_j)/2)|^−1 for node arguments θ_j. This is convex in cyclic grid gaps. For each pair use the forward distance, a linear form in the gaps in units of 2π/N. Negative log sine is convex on (0,π), and exponentiating each summed log preserves convexity. All integer gap vectors have sum N and coordinates ≥1. Their continuous simplex has vertices with only one gap above one, hence U≤U_block, the displayed L formula with cosines replaced by ones. For nonconsecutive supports impose in addition each gap ≤N−d. Every vertex then has one gap N−d, one gap 2 and the rest ones, since at most one coordinate can be strictly between bounds. This creates a single internal hole in a linear block of span d. For each site at least one distance increases from l to l+1, others do not decrease, with l≤d−1. The sine ratio is at most q=sin((d−1)π/N)/sin(dπ/N) by monotonicity. Thus U≤q U_block. But 1−q≥cos(dπ/N)/d>1/(2d) by the mean value theorem and L/U_block≥cos((d−1)π/(2N))^(d−1)≥1−π²(d−1)³/(8N²)>1−1/(2d). Hence no such support is extremal.

**Exact value on the block.** Center the node angles at α_j by rotating the measured phases. Let z_j=exp(iα_j) and r=(d−1)/2. The augmented data are moments of powers m−r, m=0,…,d−1, with half powers defined by these angles. The inverse row i consists of the coefficients of

    z_i^r ∏_{j≠i}(z−z_j)/(z_i−z_j).

The ℓ¹ norm of a real output is the maximum over real row signs. For fixed signs the maximum over unit conjugate-paired data is the coefficient absolute sum of the signed row combination, since its coefficients are conjugate paired. In any column m, after applying alternating row signs and removing the common column phase, every summand in each coefficient has positive magnitude and argument α_i/2+Σ_{j∈S}α_j, where S omits i. This follows by factoring each denominator as 2i sin((α_i−α_j)/2) times exp(i(α_i+α_j)/2), and using Σα_j=0. The angle is half a signed sum of the remaining angles, bounded in magnitude by (d−1)²π/(2N)≤π/8. All pairwise real scalar products are positive. Consequently alternating signs simultaneously maximize every column magnitude. Reflection pairs the angles, making each centered sum positive real. The removed column phase is a fixed factor times (−1)^m from the numerator expansion. Evaluating at z=−1 therefore attains the absolute sum. Equivalently take the conjugate-paired data exp(i(m−r)π). The output row magnitudes are the terms in L by the chord formula, with alternating signs. Expanding sine and cosine at zero and summing reciprocal factorials yields the asymptotic.

### F105-50 and F105-51 | Small-grid check and square-root repair
Run python3 -B sharp.py > sharp.log 2> sharp.err. A Gaussian norm square near cancellation had a negative lower endpoint from enclosing a product of dependent intervals. The square-root guard correctly raised ValueError at d=4,N=6. In sharp2.py intersect the known nonnegative norm square with [0,∞) before the root. Run python3 -B sharp2.py > sharp2.log 2> sharp2.err. For d=2,4,6 and N=d+2,d+3,d+4, exhaustive support and row-sign maxima at 108 trits give ratios to L in [0.999999999999,1.000000000001]. In particular d=6,N=9 gives norm [30.4688447668,30.4688447669] versus the simple upper bound 1283. For each d the three larger rows N=4d²,40d²,400d² use the theorem and check the nonconsecutive bound. At d=6,N=14400 the ratio to the asymptotic lies in [0.999999811597,0.999999811598]. The exact finite threshold in the theorem is sufficient, and its extension to every smaller grid is open here.

## VI. Census completion and design checks

### F105-52 | Completion of both censuses
The F105-18 enumeration finished through 32. The fixed-end pair counts from 23 through 32 are 152,38,0,250,112,0,600,0,216,996. Only n=26 has an additional quadruple. The disconnected counts from 23 through 32 are 0,2,0,16,0,0,0,0,0,4. At 32 the four pairs are predicted by F105-24 and F105-27 with U=112 or 122 and separator 1 or 2. These produce four distinct pairs. To verify coverage without repeating the large census, it suffices to check these four belong to distinct disconnected classes (see F105-54). The largest run counted 2,147,516,416 reflection representatives. At n=32 the first filter produced 243 surplus coefficient buckets, removed by exact checking.

### F105-53 | Extended arm census
Run python3 -B arm_ext.py 25 > arm_ext.log 2> arm_ext.err. For each n=18…25 enumerate halves as for F105-18 but keep labelled ends. Necessary conditions are the count of twos (leading coefficient) and Σ i w_i from the linear coefficient −Σ i w_i, since the static inverse has diagonal i counted from the wall. At −1 the free end starts its recurrence with 1+w instead of 2+w. Compare all surviving candidates by full coefficients. The log fields are length, size counts, surplus filter buckets, number disconnected under F105-30, examples and sample classes. Pair counts are 165,2,294,112,496,0,1311,76. Quadruple counts are 1 at 18, 4 at 24, zero otherwise. Disconnected counts are 1,2,0,0,0,0,2,4. The large number of surplus buckets (101147 at 25) made the final coefficient checks more expensive. F105-32 with opposite 8-site arms from F105-27 supplies the new 24/25 exceptions.

### F105-54 | Which families overlap?
The first comparison python3 -B coverage.py > coverage.log 2> coverage.err assumed every F105-32 construction with c=1 or 2 lies outside F105-30. This failed on the rigid 18-site case c=2. Run python3 -B coverage2.py > coverage2.log 2> coverage2.err. Separating coefficient equality from connectivity recovers all 18 equalities for U=12,112,122 with two choices each in three constructions. All six fixed-end pairs and all six ordinary free joins are outside the earlier moves. The three rigid c=1 pairs are outside, the three rigid c=2 pairs are connected. Indeed for the rigid join with c=2, writing P=U and Q=reverse(U), the free arms read P Q Q P P Q and Q P P Q Q P with 2 between modules and 1 appended. These lists reverse one another. Thus the overlap holds in general. Together with F105-19 and F105-20 every exceptional class in these finite censuses now has a construction.

### F105-55 | Column bounds below the asymptotic regime
Run python3 -B column.py 4 12 > column.log and python3 -B column.py 13 17 > columnB.log 2> columnB.err. Here 4≤N≤17 and all even 2≤d≤N−2. Enlarge to the whole cyclic grid. Rotation only rephases data and may flip individual real signs at the branch cut. Reflection conjugates phases. Enumerating cyclic gap lists up to rotation and reflection therefore suffices. A consecutive support fits the actual internal grid. For each positive-frequency inverse column independently maximize the modulus of its signed sum. Adding twice these maxima bounds the full norm. The convex hull of signed sums is a sum of planar segments. Its extreme vertices occur next to normals perpendicular to a segment, where all other signs are determined by oriented area and the pivot has two choices. When interval signs are ambiguous the script enumerates all signs instead. Counts are 56 size pairs and 4649 support representatives. Log fields are N,d,number of supports, number of nonconsecutive column upper estimates exceeding their consecutive counterpart by disjoint intervals, then ratios to L for the consecutive upper estimate and greatest nonconsecutive one. All fourth fields are zero. The maximum nonconsecutive ratio is bounded by 0.667675. Consecutive upper estimates agree within 0.000001 relative to the alternating lower bound across these grids. This tests a stronger column-by-column comparison than F105-49 needs. The all-grid conjecture remains open (F105-59).

### F105-56 | A single arbitrarily large defect
The frequency method has a global one-defect version. With n=N−1 unit masses drive the ends by f=(1,exp(iNθ)), suppressing the interior zeros. At x=2−2cos θ, 0<θ<π and sin(Nθ)≠0, the unit-chain forced displacement at site j is exp(ijθ) by direct substitution. Let a single internal compliance r_j become 1+d>0, d≠0. The exact observation is

    Z = − fᵀ(G_d−G₀) f / (x exp(iθ))
      = exp(2ijθ) d/(1+P_jj d).

Indeed the baseline edge current is exp(ijθ)(exp(iθ)−1). The changed edge current divides by 1+P_jj d by F105-46. The bilinear resolvent change is d times the product of old and new currents by subtracting the equilibrium equations. The same formula follows from the rank-one inverse update. Assume the changed chain is off resonance. The direction of Z modulo π identifies j if the candidate lines are distinct, even if the compliance change is of unknown sign. Demodulate to a real t and recover d=t/(1−P_jj t).

For θ=π/(2N) all internal lines are distinct and P_jj=tan(θ/2) sin((2j+1)θ) lies strictly between zero and one. There is no changed-chain pole for any d>−1. This gives one fixed frequency for the entire positive range.

### F105-57 | A sharp angular design
For L=N−2≥3 candidate internal edges, θ=π/(2L) instead gives projective spacing π/L, the maximum minimum gap for L lines by summing the gaps around a circle of length π. Here sin(Nθ)=cos(π/L)≠0. Exclude any changed-chain pole for this choice. If normalized complex error is strictly below |Z| sin(π/(2L)), nearest-line decoding is correct. This is the distance to the nearest angular bisector. In the small-signal regime opposite descriptions at two adjacent directions can have identical arbitrarily small nonzero magnitude, since each response is locally invertible in real d and both signs are allowed. Closed disks at equality touch. Thus this relative-error radius is sharp in that regime. The spacing optimum concerns angular coding, not raw force noise at arbitrary gain.

### F105-58 | Finite amplitude checks
Run python3 -B traveling.py > traveling.log 2> traveling.err. At 100 trits use two real solve_verified calls for the endpoint columns, then form the complex readout. For N=5,7,9,12, both schedules and all internal placements, d in {−7/8,1/5,1,100}, all 200 checks left exactly the correct line with zero in its demodulated imaginary interval and enclosed the known d on inversion. The last field gives a lower bound on the minimum wrong-line distance for those inputs. At N=12 the two schedules yield lower bounds 0.051099689560 and 0.061116917472.

### Context in prior work
[Gladwell, On isospectral spring-mass systems](https://doi.org/10.1088/0266-5611/11/3/007) treats constructions for isospectral in-line systems. [Batenkov et al., Conditioning of Partial Nonuniform Fourier Matrices with Clustered Nodes](https://doi.org/10.1137/18M1212197) studies singular-value and superresolution bounds for clustered Fourier samples. The run starts with fixed unit links and discrete mass order, then varies a joint and finally solves for sparse link changes. The inverse norm in F105-49 uses real signed coefficients and complex maximum-modulus errors on half-integer moments. Run 104 FOUR F61–F64 optimized extra rows for a smallest singular value. Here frequency and phase determine how a mechanical experiment produces the Fourier rows in the first place.

## VII. Where two tones fail and two rates work

### F105-60 | A strong-defect alias at both tones
The finite-tone smallness assumption in F105-46 matters. Take two changed compliances d,e at j<l in a unit chain. At either F105-45 tone θ for k=2 put a=(j+1/2)θ, b=(l+1/2)θ and T=tan(θ/2). The two-site restriction of P is

    P_jj=T sin(2a), P_ll=T sin(2b), P_jl=2T cos(a) sin(b).

Write c for the normalized baseline complex current vector for f. The response is cᵀ(diag(1/d,1/e)+P)⁻¹c/2 by the edge equations. Here c_i²/2=−iσ exp(2ia_i) and c_j c_l/2=−iσ exp(i(a+b)). Off poles and for nonzero changes the imaginary part vanishes exactly when

    cos(2a)/e+cos(2b)/d=T(sin(2b)−sin(2a)).

Indeed expand the two-by-two adjugate and use the double-angle identities. This is B=0, so reflection preserves the entire endpoint matrix. For d=e this reduces to

    cos((j+l+1)θ) [cos((l−j)θ)−d T sin((l−j)θ)]=0.

Set N=12, j=1,l=2, d=e=cot(π/24)/tan(π/48). The second factor vanishes at the first tone and the first factor vanishes at the second. Both responses are defined. To see it directly the determinant of I+dP is 1+dT(sin(2a)+sin(2b))−4d²T² cos(a)sin(b)sin(b−a). At the first tone substitute dT=cot θ and b−a=θ to obtain 1−2cos²θ (using 2cos a sin b=sin(a+b)+sin θ), strictly negative. At the second tone, a=3π/16,b=5π/16 and dT>10. The negative quadratic term exceeds 4(dT)²(1/2)(1/3), larger than 1+2dT. Thus exact two-tone ambiguity occurs despite local identifiability.

### F105-61 | Finding the alias
Run python3 -B mirror.py > mirror.log 2> mirror.err. For N=6…35, 1≤j<l≤N−2, j+l<N−1 and 2l≠N−1, solve the two linear conditions in reciprocal increments. At θ=π/(2N), set A=(2j+1)θ, B=(2l+1)θ, a=sin A,b=sin B and C=tan(3θ/2)(3−4(a²+ab+b²)). Triple angles give 1/e=[C−tan(θ/2)(1−4b²)]/[4cos A(a+b)] and 1/d by exchanging A,B and negating. Skip divisions unresolved at 140 trits. Require positive final compliance, zero containment of each residual and nonzero determinant intervals. The first returned case N=12 encloses both increments in [115.88881310,115.88881311]. The log gives N, the number retained, and the example minimizing the larger of the two absolute increment upper bounds. Missing rows are searches with no retained example, not claims of impossibility.

### F105-62 | Two arbitrary Laplace rates work globally
A different observation avoids the aliases. Apply independent endpoint impulses to a chain initially at rest and record both endpoint displacements. For each positive rate s form the integral of each impulse response times exp(−s t) over t≥0. In a finite lossless chain with positive masses, internal stiffnesses and wall links these integrals are exactly the two-port entries of (K+s²M)⁻¹ by the equations of motion. Here K is static stiffness and M diagonal mass. Rates have units of inverse time. Both rates use the same two histories. The theorem assumes exact integrated data and known masses and wall links.

**Theorem.** If two chains differ on at most four internal links, identical two-port matrices at any two distinct positive rates imply equal compliances. Hence a known baseline with at most two altered internal springs admits global recovery, with no restriction on defect strength beyond positivity.

**Transfer formulation.** Write t=s² in the algebra below. Let F_j=(u_{j+1}−u_j)/r_j be the oriented force. Start at the left endpoint with (F₁,t u₁)=((tm₁+1/r₀)u₁−f₁,t u₁). Across link j, t u increases by t r_j F_j; across an unloaded interior mass i, F increases by m_i(t u_i). The right terminal state is (f_n−(tm_n+1/r_n)u_n,t u_n). Thus a compliance contributes a lower shear J(t r_j)=[[1,0],[t r_j,1]], and a mass an upper shear. Two endpoint load columns determine the full transfer: the starting matrix has determinant −t times the positive cross compliance by the path cofactor formula. For implementation let the measured matrix have rows (a,b),(b,c), put p=tm₁+1/r₀ and q=tm_n+1/r_n, and form

    T = [[−qb, 1−qc],[tb,tc]] · [[pa−1,pb],[ta,tb]]⁻¹.

All known exterior factors are invertible and can be stripped.

**Four positions.** Pad the difference set to four in order. Regard the force as the new potential. The upper shear is a series resistance m_i and the lower shear is a shunt t r_j to ground. This follows directly from the two increments above. Between successive retained positions eliminate all common interior sites by Schur complement. Each gap is a two-terminal stiffness with diagonal terms nondecreasing in t and off-diagonal −c(t), where c>0 is nonincreasing. Indeed for fixed terminal values the minimized quadratic energy is nondecreasing when shunts increase. And c is the product of intervening series conductances divided by the interior determinant by the corner cofactor formula. The interior matrix is positive definite and increases with t. Empty interiors use determinant one. The endpoint stiffness and gap transfer determine one another because the off-diagonal is nonzero.

Denote the three couplings by c₁,c₂,c₃. The middle two positions have diagonal entries h₂,h₃ including their own shunts. Both are positive and strictly increasing, so D=h₂h₃−c₂²>0 strictly increases. Eliminating them gives outer coupling c₁c₂c₃/D. Equality of two-port data forces the same D in both candidates at each sampled rate. The outer diagonal at position 1 contains t r₁−c₁² h₃/D plus the common gap diagonal, using local numbering. Accordingly

    δr₁ = (c₁²/D) δr₃,       δr₄ = (c₃²/D) δr₂.

The plus sign follows by moving the Schur term across the equality. Both factors strictly decrease. Comparing the two rates forces every difference to vanish. If only three positions are available the middle diagonal is fixed by the outer coupling, then both outer diagonals determine the remaining changes. One and two positions are immediate from the stripped shears.

### F105-63 | Finite inversion and an adaptive scalar
For any proposed two locations i<j strip all exterior factors. The remaining transfer is J(t r_j) H J(t r_i) with known H between them and H₁₂>0. From the top-left and bottom-right entries subtract H₁₁,H₂₂ respectively and divide by t H₁₂ to get r_i,r_j. Check positivity and full equality and remove duplicates. This covers smaller supports by padding, or direct stripping when there is only one link. The second matrix selects the unique candidate by F105-62. Even one scalar at the second rate suffices adaptively: for any pair of remaining candidates their distinct symmetric two-port matrices differ in the quadratic form on (1,z) except at at most two real z. Avoid the finite union of those roots. If only one rate is available, the next example gives ambiguity.

### F105-64 and F105-65 | Correcting the sign and checking sharpness
The first message used a negative sign on the right of the Schur identity. The corresponding trial python3 -B laplace.py > laplace.log 2> laplace.err returned just one candidate and failed the two-candidate assertion. F105-62 gives the corrected sign. Run python3 -B laplace2.py > laplace2.log 2> laplace2.err. With five unit masses, unit baseline and changes (−1/11,+1) at links (1,2), the reflection is the only other candidate at s=1. Both have matrix [[844,11],[11,844]]/2205. At s=2 the diagonal entries 1883/11076 and 20905/121836 differ. More generally for any t=s²>0, change link 2 by u>0 and link 1 by −u/[(2+t(1+u))(2+t)−1]. This is admissible for sufficiently small u and gives the same mirror alias by F105-62. Thus one fixed rate cannot guarantee recovery, even near zero changes.

The seven-mass example in laplace2.py uses unequal known masses and baseline links, with changes −5/7 and 23/4 on links 2 and 6. It had one candidate already at rate 1 and retained it at 2. All four rate/model matrices were obtained by exact rational continuants and checked against independent 128-trit solve_verified columns. The script compared recovered transfers with direct samcalc balanced_product of shears. This checks the port conversion independently of the decoding step.

## VIII. Constructing exact failures at four or more rates

### F105-66 | A failed extension by positive determinants
Can k arbitrary positive Laplace rates locate k altered links for any positive baseline? First try a matrix with 2k columns at the differing positions. For each of two arrays propagate force and slope from (1,0) through shunts t r then gaps m by the two shears of F105-62. Multiply corresponding forces. Take rows propagated from the right for rates t=k,…,1 then from the left for t=1,…,k. This is a possible testing matrix since the boundary Wronskian of two solutions changes at site i by t times the compliance difference times the force product. Equal transfers give zero total Wronskian difference. Nonsingular testing matrices would suffice.

Run python3 -B positive.py > positive.log. With seed 105 and independent powers of ten from 1…10^6 as gaps and shunts, the integer determinant is positive in 1000 trials per k=2…6 for both identical and independent profiles. Run python3 -B slow.py > slow.log. Scaling t down by 10^10 (clearing denominators with positive row factors) gave negative determinants in all ten categories before their 200-trial limits. The sign test used fraction-free elimination. By continuity this particular test matrix can be singular. It samples only selected columns of the available solution space. The failure at k=2 is consistent with F105-62 using more information.

### F105-67 | A change of sign with physical meaning
Turn to a symmetric baseline and ask when a change on the left has the same response as the reflected change. Order half-path factors outward from the center. Start with identity. Each step advances by an upper shear U(m)=[[1,m],[0,1]] and then a lower shear J(t r). The first m is half the center mass, subsequent gaps are masses. On an odd chain of 2h+1 beads this gives h internal links per half; the two outside masses and wall links are common and symmetric. Write (u_i,v_i) for the top row just before shunt i. The sensitivity of the diagonal difference of the full transfer to a change on the left at i is

    2t u_i(t)v_i(t).

Indeed * exchanges diagonals, fixes the off-diagonals, and reverses matrix order. With half transfers H_R,H_L the full transfer is H_R H_L*. If H=P J Q around the chosen shunt, differentiating gives P J Q Q* J' P*. Taking the diagonal difference cancels P and P* because det P=1. The upper-right entry of Q Q* is 2u_i v_i. Since reflection swaps the transfer diagonals, their equality is exactly equality of the full two-port with its reflection at positive t.

Run python3 -B sym.py > sym.log. Seed 91, gaps and compliances drawn from powers 10^0…10^6, t=l/10^9 for l=1…k. The sensitivity determinant for k consecutive positions starting at the first was positive through 4000 trials each for k=2,3,4 but negative examples appeared for 5,6,7. Run python3 -B sub.py > sub.log. Seed 107, k selected positions among 2k, powers through 10^9, t=l/10^15. There were 10000 positive k=3 trials. Negative examples appeared for k=4,5. Positive column scalings clear denominators in these tests.

### F105-68 | Reducing the sign change
For small rates the sign is governed by the first four coefficient columns of u_i v_i. Run python3 -B small.py > small.log. With seed 119 and alphabet {1,2,5,10,50,200}, 20000 four-site profiles gave no negative determinant. Five and six sites yielded negative minors. Run python3 -B reduce.py > reduce.log for each listed X and all nine binary choices from {1,X} of five gaps and first four shunts (last shunt does not affect its own sensitivity). The first tested X yielding negativity was 15. Use

    m=(1,X,1,1,1),     r=(X,X,1,X,1),     selected shunts 2,3,4,5.

Run python3 -B jac.py > jac.log. The matrix with these four rows and coefficient columns 0,1,2,3 has determinant

    X²(96+1804X+9654X²+21591X³+26497X⁴+20127X⁵+9833X⁶
        +3011X⁷+482X⁸+2X⁹−4X¹⁰).

For reproduction, truncate each shear product at t³, multiply the two top-row series and take the alternating determinant with samcalc balanced_product. Forward interpolation at X=0…20 is exact: each term of degree q in t uses q shunt weights and at most one X gap per top-row factor, so product coefficients have X degree ≤q+2 and the determinant has degree ≤14. The values at 1 and 15 are 93093 and −79028898428025. Dividing the bracket by X¹⁰ gives a strictly decreasing function on positive X with nonzero derivative, so the positive crossing is unique and simple. The four minors formed by deleting one row and the last column have nonnegative coefficients and are strictly positive there (jac.log last four records).

### F105-69 | Four arbitrary rates can fail
For any four distinct positive rates there is a positive symmetric baseline on 11 masses and a nontrivial change at four links on one side whose reflection has exactly the same entire two-port matrix at every prescribed rate. The fractional changes can be arbitrarily small, with the baseline chosen as part of the construction.

Write the squared rates as t_l and multiply all baseline interior compliances by a common ε>0, making the shear parameter λ_l=ε t_l. In unscaled units change the four selected left shunts by h(z₁,z₂,z₃,1). Divide the diagonal difference in F105-67 by 2λh. This is polynomial after removing factors, since at zero perturbation or zero parameter the difference vanishes. At h=0 it equals the sum of the four sensitivity products weighted by (z₁,z₂,z₃,1).

Use successive Newton divided differences of orders 0…3 at λ₁,…,λ₄. For ε>0 this invertible linear operation preserves simultaneous vanishing. The divided differences extend polynomially to ε=0: on each power λ^j they are zero below the difference order, one at that order, and homogeneous of positive degree above it, by the recursive subtraction formula. At ε=h=0 the equations are exactly the transposed coefficient matrix times (z₁,z₂,z₃,1). At the simple root in F105-68 the first three equations uniquely solve for the first three weights. None is zero by the other minors. Substitution into the fourth gives the determinant divided by a nonvanishing minor. Thus the four-equation Jacobian in z₁,z₂,z₃,X is invertible. The implicit function theorem continues this solution to all sufficiently small ε>0 and h≠0. Positivity persists and the two arrays are distinct because their changes are on opposite halves. This quantifier allows the baseline to depend on the chosen rates. It does not exclude tuning rates for an already specified chain.

### F105-70 | A verified 11-mass example
Run python3 -B bridge.py > bridge.log 2> bridge.err. Take the shape of F105-68 with outside masses and wall compliances one. Use unscaled shunts and squared rates (1,2,3,4)×10^−6. The left changes are 10^−3(z₁,z₂,z₃,1). The direct transfer diagonal differences are polynomials, and bridge.py propagates their four first derivatives by the product rule. Initialize by 70 exact bisections of the coefficient determinant and signed minor ratios. Nine Newton proposals with solve_verified at 360 trits give a box center. Use a radius floor(3^360/10^55) in endpoint units and solve_system on the four raw polynomial equations. The return has unique=True, steps=2, exact rational contraction in bridge.log and all four residuals enclosing zero. The local solution begins

    X   = 14.0295546470163754819…
    z₁  = −6.9932076223631586690…
    z₂  = 14.8734231189552049932…
    z₃  = −8.8868505571155407265…

The 32-decimal outward bounds are on the solution line of bridge.log. The uniqueness assertion refers to that local solution box. The two reflected mass-spring systems it specifies are indistinguishable at all four rates.

### F105-71 | Extending the obstruction
The existence statement of F105-69 extends to every k≥4 with a sufficiently long positive symmetric chain. Inductively retain a k-row subsystem with a simple determinant zero in X. Append k further outward unit gaps and shunts of common magnitude R to each half, enlarging the previous last shunt to R too. Its own earlier top row is unchanged. Select the newly reached outermost position as one additional row. Its coefficient of order j≤k in u v grows at most as R^j. After division by R^k the limiting row in columns 0…k has only its last entry nonzero, strictly positive: passing through k large shunts followed by unit gaps admits the product of all k shunt factors times a positive constant top entry and the other top entry at zero. All shear coefficients are nonnegative. Thus the enlarged determinant divided by R^k tends polynomially in 1/R to a positive multiple of the old determinant. Its simple root persists at large finite R. At a simple determinant zero the matrix has rank one below full and some component of its null vector is nonzero. Normalize that component to one, and apply the divided-difference argument of F105-69 with any k prescribed distinct positive rates. This yields a reflection ambiguity with at most k changes per candidate. The number of sites used in this construction is a sufficient size.

### F105-72 | Why the mirror construction changes at four
For any fixed symmetric positive baseline of F105-67 and any three distinct positive rates, the first variation of the diagonal difference has independent columns at **any three distinct radial positions**. Thus sufficiently small changes on up to three positions cannot mimic their own reflection unless already symmetric. The neighborhood may depend on the baseline and rates. Here positions are the pairs of internal links related by reflection.

Use distance x along the dual path measured in units of the gaps m. Write u,v for the two solutions from the midpoint with data (1,0),(0,1) in value and slope. They are linear in the gaps and their slopes jump by t r_i times the value at a shunt. The sampled product is p=uv. Write a=u_x/u, b=v_x/v for x>0. The spatial Wronskian gives g=b−a=1/(uv)>0. In each gap

    p_x/p=a+b,     p_xx/p=2ab.

Fix x beyond the first shunt. Primes now denote derivatives in the squared rate t. Differentiating the Wronskian of u and its parameter derivative across each jump gives

    a′=Σ r_i (u(x_i)/u(x))²,    b′=Σ r_i (v(x_i)/v(x))²

over preceding sites, including a jump at x only for right limits. Both are positive. The ratios in the sums decrease weakly with t because ∂_t log u and ∂_t log v increase weakly in x by the same identities at all earlier points. Thus a″,b″≤0. More precisely, a″≥−2a′∂_t log u(x). Integrating a′ over space and using (v/u)_x=1/u² gives

    ∂_t log u(x) ≤ (Σ r_i u(x_i)²) v(x)/u(x) = a′/g.

Consequently ab is strictly convex as a function of a+b. Indeed the t derivative of its slope is

    2a′b′/(a′+b′) + g(a″b′−a′b″)/(a′+b′)² ≥ 2a′(b′)²/(a′+b′)² >0.

Take t₁<t₂<t₃. For the vector P=(p(x,t_i)) with i indexing columns, the determinant with rows P,P_x,P_xx is positive in every gap past the first shunt by this convexity. At a shunt after the first, P_x jumps by 2r_i(t_j p_j)_j. The determinant with rows P,P_x(left),P_x(right) is nonnegative because a+b is increasing concave in t, so its inverse is convex. Equivalently the plane curve (p₂/p₁,p₃/p₁) moves strictly to the right past the first site and has strictly increasing slope in each gap, with no downward slope jumps. Here p_i=p(x,t_i). Three ordered sites therefore give a positive determinant. Two sites follow from strict increase and one from positivity.

In a fixed set of up to three reflected position pairs, absorb the symmetric part of any changes into the baseline. The diagonal-difference map vanishes identically at zero antisymmetric part. Its derivative in antisymmetric coordinates has full column rank by the preceding result and F105-67. Local uniqueness with the symmetric coordinates as parameters follows by the implicit function theorem, and there are only finitely many support choices. Thus the sensitivity sign change used in F105-69 first becomes possible at four within this symmetric construction. General global identification of three unknown changed links by three arbitrary rates remains open here (F105-73).

### F105-74 | Finite asymmetry probe
For unequal halves with common gaps, let p_i be the upper-right entry of the transfer strictly inside the ith pair, including the central gap. It is u_L v_R+u_R v_L from the two partial products. Appending a gap on both sides preserves the diagonal difference. Flanking a transfer by two lower shears adds t(r_left−r_right)p_i to that difference. Thus at three unequal pairs, mirror ambiguity would require a singular three-by-three matrix of p_i at three rates. Run python3 -B mix.py > mix.log. At half lengths 3,4,6,10 with seed 505, the script draws 20000 profiles per length (powers of ten 0…7), selects three outward positions, and retains opposite-sign first two differences. Rates squared are (1,2,3) divided by a sampled power 10^1…10^16. No nonpositive determinant was found among evaluated profiles. This motivated a result without a smallness assumption.

### F105-75 | Three unequal pairs reaching the center
In F105-74 suppose the first unequal pair touches the central gap, so p₁ is constant. Number the three unequal pairs from within outward, allowing symmetric pairs between them. For all positive gaps and shunts, three distinct positive rates distinguish the network from its reflection.

To see this, p_i is the product of the enclosed gaps times the Dirichlet determinant on the strictly enclosed sites: the unit initial slope solution propagated from zero satisfies the tridiagonal determinant recurrence. Hence after positive constant scalings p₁=1, p₂=F=det H, p₃=F T, where H is the middle Dirichlet matrix and T=det L for the Schur complement of H in the largest matrix. The middle matrix has dimension ≥2 and H′ is a positive diagonal. All derivatives here are in t=s². The largest matrix has the block form [[H,B],[Bᵀ,C]] with B constant and C′ positive diagonal. Then

    L′=C′+BᵀH⁻¹H′H⁻¹B>0,
    L″=−2 BᵀH⁻¹H′H⁻¹H′H⁻¹B ≥ −2a L′,

where a is the largest eigenvalue of Q=H^(−1/2)H′H^(−1/2). Differentiating det L twice gives T″≥−2aT′, since the squared trace minus trace of square of the positive normalized first derivative is nonnegative. Write u=tr Q. Then F′/F=u and F″/F′=u−tr(Q²)/u. Consequently

    2F′/F + T″/T′ − F″/F′ ≥ u−2a+tr(Q²)/u > 0,

the last numerator after multiplication by u being (u−a)² plus the other squared eigenvalues. This is precisely strict convexity of F T as a function of F, by differentiating T+F T′/F′. Three rows at ordered t values are independent. For two unequal pairs anywhere the same nested determinant argument gives a strictly increasing ratio by T′>0. These claims concern comparison with reflection and leave the general F105-73 question open.

## IX. Choosing rates that distinguish all candidates

### F105-76 | A universally separating schedule from a stiffness ceiling
**The main design result.** An upper bound on link stiffness changes the rate-selection problem. Suppose the positive masses and the two wall links are known. Let m₀>0 be a lower bound on bead masses and r₀>0 a lower bound on final internal compliance (in this section the subscript 0 denotes a bound). A defect may stiffen or soften a link. Choose k positive Laplace rates by

    s_l² = 2·6^(l−1)/(m₀ r₀),   1≤l≤k.

Full two-port measurements as in F105-62 distinguish any two allowed chains differing at most at 2k links. Consequently the data uniquely identify any k or fewer changes relative to the known baseline. The result is independent of chain length and requires no upper bound on compliance. This explains how to avoid the F105-69 obstruction. With masses in kg and compliance in m/N, s_l is in inverse seconds. These are k weightings of the same two impulse-response records. Rate count and impulse count are different.

**Proof by force products.** Use the dual transfer of F105-62. For a fixed t=s² propagate (F,b) with b=t u from (1,0) on the left. In a second candidate propagate with the same starting state. At a shunt the oriented area of the two column states increases by t times the compliance difference times the force product. A common mass preserves area by determinant one. If the endpoint matrices coincide so do the transfers. Initial and final areas are zero. Dividing by t gives a homogeneous equation for compliance differences with strictly positive force products as coefficients. Reverse the two paths to obtain another equation at the same rate.

For one propagation the multiplier from site i to i+1 with mass gap m and compliance r_i is

    F_{i+1}/F_i = 1 + m(t r_i + b_i/F_i),

where b_i is the incoming slope. It is nonnegative, and b_i/F_i≤1/m₀ by the preceding gap, starting from zero. Thus the multiplier lies between mt r_i and mt r_i(1+2/(t m₀r₀)). At the next higher squared rate the multiplier increases by a factor at least 6/2=3. A single forward step at even the lowest rate has multiplier at least 3. Both facts hold in either direction and for both profiles.

List the right-start rows in order of decreasing rate and then the left-start rows in order of increasing rate. Keep columns of nonzero differences in physical order. For any two adjacent rows and columns, the positive matrix W satisfies

    W_{i,j+1} W_{i+1,j} / (W_{i,j} W_{i+1,j+1}) ≤ 1/9.

Indeed on a common side each step contributes two factors ≤1/3. Across the center of the row order the right-start row decreases and the left-start row increases, each by at least nine in its direction. Larger column gaps only strengthen these inequalities.

With d≤2k differences choose d consecutive rows. Scale columns successively by positive factors so the ratio of columns i+1 to i is at most 1/3 in row i and at least 3 in row i+1. To do this, multiply the next column relative to the current one by the reciprocal geometric mean of those two unscaled ratios. The displayed cross ratio then gives both bounds. All rows farther above or below satisfy the same respective bounds. Hence every row entry at distance h from its diagonal is at most 3^−h times its diagonal. The finite off-diagonal sum is strictly below the diagonal since 2Σ_{h≥1}3^−h=1. The square matrix is invertible by strict diagonal dominance, so no nonzero difference vector can remain. This resolves the failure of the unscaled test in F105-66 by changing the rates. The preliminary handoff suggested consecutive integer multiples of the first squared rate. The geometric choice gives the simple adjacent ratio estimate directly.

### F105-77 | The number of rate samples is sharp
For n≥2k+1 no fixed list of k−1 positive Laplace rates suffices uniformly, even with full endpoint matrices. Take a unit chain and use k links just left of center as in F105-47. At squared rate t>0 use x=−t and t=2cosh u−2. The baseline derivative of B at link j is a nonzero row factor times sinh((2j−n)u) by the current computation in F105-40. For distinct rates the first k−1 columns outward from the center have full rank by the hyperbolic sine recurrence, dividing by sinh u or sinh(2u) according to parity. Solve B=0 at these rates by the implicit function theorem. The resulting small nonzero changes have identical endpoint data to their reflections, and satisfy for example the common lower compliance bound 1/2. Repeated rates give less information. Thus k is necessary already on a bounded positive class, and sufficient by F105-76. This concerns nonadaptive rate lists.

### F105-78 | Arbitrarily narrow relative rate bands
Even t_l=T c^(l−1) for **any** fixed c>1 suffices once T is sufficiently large depending only on c,k,m₀,r₀. Here are details for a uniform bound, including very long paths. Write Q=T m₀ r₀. Use square consecutive rows as above and denote their adjacent cross ratios by z_ij. With a gap of g≥1 physical links between two columns, same-direction ratios lie in

    [c^(−2g)(1+2/Q)^(−2g), c^(−2g)(1+2/Q)^(2g)].

Cross-center ratios are at most (1+Q)^(−4g). This converges uniformly in g to the model ratios c^(−2g) within each side and zero across sides. To see uniformity, for Q large the two same-side geometric bases are ≤1/c, so their gth powers vary by at most (1−1/c)^−2 times their base difference, using the geometric series derivative.

The determinant divided by the main diagonal product is a polynomial in z_ij. In a permutation term the exponent on z_ij is min(i,j) minus the number of selected cells in the first i rows and j columns, nonnegative by counting. This follows by telescoping adjacent log differences, with indices starting at one. In the model with zero cross-center ratios all permutations crossing that row split disappear (the split ratio at i=j has positive exponent). Each remaining diagonal block is a normalized Vandermonde determinant: after column scaling the rows are consecutive powers of c^(2j_site) on the left-start side, or of c^(−2j_site) in reverse row order on the right-start side. The normalized product is ∏_{a<b}(1−c^(−2g_ab)) within each block, g_ab the site distances. Therefore the model determinant is ≥(1−c^−2)^(d(d−1)/2)>0. For d≤2k the polynomial is uniformly continuous on the closed unit cube. This gives the claimed uniform threshold. One explicit implementation can bound the polynomial change by d! d³ times maximum ratio error, by telescoping monomials. This construction permits an arbitrarily small relative bandwidth at the cost of increasing the starting rate.

### F105-79 | A direct test on the previously hidden pair
Run python3 -B high.py > high.log 2> high.err. Seed 105, 25 positive integer trials at each k=1…8, with 2k through 2k+4 available internal sites and 2k selected columns. The cross-ratio inequalities and positive integer determinants held in all 200 trials. The independent 160-trit dynamic solve uses boxes containing the F105-70 solution. Here m₀=1 and r₀=2/3 suffice, giving squared rates 3,18,108,648. Every rate now separates the pair. Left minus right endpoint compliance lies in [0.00002504741142505345,0.00002504741142505346] at 3 and [0.00000000235723738657,0.00000000235723738658] at 648. These are inverse stiffness in normalized units. The shrinkage matters in practice. Neither high-rate theorem supplies a chain-length-independent sensor tolerance.

### F105-80 | A finite stopping bound for the high-rate inverse
Work with the transfer matrices for F105-76. Let H≥1 bound every entry at each rate for two candidates, and let E bound their maximum absolute entrywise discrepancy. Reflection swaps diagonals, so the bounds work both ways. For d nonzero differences,

    ‖δr‖∞ ≤ 2·3^(d−1) H^(2d−1) E / t_min,    t_min=min s_l².

Indeed each Wronskian residual is bounded by 2HE/t_min by taking the determinant of the two first transfer columns and subtracting one from the other. Each force product is between 1 and H² by monotone propagation. Thus successive column scaling factors in F105-76 have ratios between H^−2 and H². Normalize by the resulting diagonal. The diagonal dominance margin is ≥3^(1−d) because even two full geometric tails through distance d−1 sum to 1−3^(1−d). The maximum-component inequality for a diagonally dominant solve gives the bound after restoring scales.

For exact known data the (2,1) entry of any one transfer is at least t Σ r_i over internal links, since the first column starts at (1,0) and all forces stay ≥1. Thus every trial support has a compact search box with explicit upper and lower compliance bounds. A dense refinement grid or interval subdivision on the finitely many supports with positive links can attain any positive transfer tolerance by continuity. Accept once the displayed bound meets the desired link error, using the actual trial and measured transfers for H. For noisy data one must include the error of the port-to-transfer inversion, especially division by a small cross response. This is a finite accuracy guarantee and can be conservative.

### F105-81 | Three changes from two adaptively chosen rates
At any first positive rate, pick three proposed locations i<j<l. Strip known factors to obtain J(t r_l) R J(t r_j) L J(t r_i) with R,L known. Its upper-right entry is

    (RL)₁₂ + t R₁₂ L₁₂ r_j.

Both off-diagonals are positive. Solve for the middle change then use F105-63 for the two outside ones. Pad smaller supports or use the smaller decoder. Thus at most one candidate per triple survives. To choose the second rate, use the left endpoint alone. Its rational response g₁(t) distinguishes all distinct chains as functions. For known masses and left wall stiffness, letting κ_i=1/r_i gives

    1/g_i=t m_i + κ_{i−1}+κ_i − κ_i² g_{i+1},    g_{n+1}=0,

where g_i is the first diagonal inverse of the trailing principal block. The large-t constant after removing t m_i recovers κ_i since g_{i+1} tends to zero. Recover g_{i+1} and iterate. Hence any two distinct candidate responses coincide at only finitely many t. Test positive integers until all first-rate candidates separate. This gives an adaptive scalar second probe without a compliance floor. The rate depends on the observed first matrix. F105-77 concerns fixed schedules.

### F105-82 | Twenty exact survivors
Run python3 -B triples.py > triples.log 2> triples.err. Seven unit masses, unit baseline, changes (1,−1,2)×10^−5 at links (1,3,6). At t=1 every one of the 20 possible triples gave a distinct admissible candidate. The first trial t=2 separated all left scalars, minimum difference greater than 8×10^−10. The observed left response was 18193992124564991/67900806622794973. Exact fractions in the log use the continued fraction and independent endpoint determinants with 128-trit verified matrix checks on the planted chain.

### F105-83 | Strict advantage of adaptive rate choice
For k≥3, one exact full two-port measurement followed by at most k−2 adaptively selected left scalars identifies ≤k defects on any finite known positive chain. In particular k−1 rates suffice without specifying a stiffness ceiling. With n≥2k+1 this is strictly fewer than the nonadaptive lower bound of F105-77.

For each proposed support fix all but three of its variable compliances as free parameters. F105-81 expresses the last three rationally in those parameters and the first measurement. All denominators are nonzero on the positive admissible domain. The first candidate set thus has algebraic dimension ≤k−3, including closure. Equivalently each rational graph lies on a variety with function field contained in a rational function field of at most k−3 variables. Supports with at most three entries contribute finitely many points.

After every observation take the complex Zariski closure of the remaining real admissible candidates. It has finitely many irreducible components. On every positive-dimensional component choose two distinct admissible points away from the other components, possible by density. By F105-81 select one common new positive t avoiding equality on all these finitely many pairs. For any returned scalar the cleared response equation then cuts each positive-dimensional component by a proper closed subset. Thus maximum positive dimension drops by at least one, while old isolated points either remain or disappear. After at most k−3 such probes there are finitely many candidates. A final scalar separates them as in F105-81. The dimension argument uses standard facts on [dimension of finite-type algebras](https://stacks.math.columbia.edu/tag/00OO) and [chains of irreducible closed subsets](https://stacks.math.columbia.edu/tag/04MS). For general k this is an exact-data existence bound with algebraic candidate selection. The k=3 implementation uses only finite support enumeration.

### F105-84 | Peer connection on adaptive rate selection
A check of THREE T3-65 concerns a different observation, Bernoulli survival on an unbiased ring. Under its assumptions θ=N/M≥ε>0, d=KM→0, ξ=k/K in [1,2] and nd/M²→B>0, slow odds at √(2d)/M approach ξ/θ while fast odds at 1/M are asymptotic to ξ d coth(θ/2). Thus their ratio divided by d tends to θ coth(θ/2), whose derivative (sinh θ−θ)/(2 sinh²(θ/2)) is positive and bounded away from zero on the compact size range. The n/M fast supplement gives order M expected deaths. The slow logit error with n√d pilots is O_P(d^(1/4)/M). This confirms the pilot inversion in THREE T3-65. That experiment counts particles, whereas F105-83 counts chosen Laplace weights.
