# Spectral Twins, Invisible Springs and the Information at a String’s Ends

Sean Brady  
December 26, 2026

## Abstract

Two distinct strings of eight binary masses have the same entire fixed-end spectrum. We use continuant elimination to construct families with independent orientation choices and recover those choices from calibrated end amplitudes. A single subresonant measurement gives a sharp separation threshold for a nested family. We then characterize springs that are invisible to common endpoint forcing and exhibit equal spectra restricted to a specific mass contrast. The first such binary examples have length 24. Exact censuses through 32 fixed-end sites and 25 free-tip sites connect the observed exceptions to reversal, translation and joint constructions.

## Experimental distinction

Natural frequencies, relative mode amplitudes, and signed forced compliance are different observations on the same system. We state which ends are labelled whenever the observation is sensitive to orientation. All strings in the binary census have fixed spacing and tension. The free-tip problem enters when a single link is cut, and the two boundary conditions are counted separately.

**Two notions of equality.** A fixed physical mass ratio specifies one line of diagonal labels a=2−x and b=2−t x. Equality along that line gives coincident natural frequencies at that ratio. Equality as a polynomial in independent a and b persists across contrasts. The eight-mass example has the stronger property. The twenty-four-mass construction singles out t=2 apart from the degenerate uniform case t=1.

## Strings with identical spectra

One forced measurement at one end distinguishes every member of a family of strings whose entire natural frequency lists coincide. On 728 beads there are 64 labelled arrangements. A single drive well below the first resonance separates even the closest two by more than 1.8884×10^−11 in normalized compliance. At the specified drive the separation falls as the inverse fourth power of the length. The calculation began with a collision at eight beads (§1).

Eight beads suffice for a binary fixed-end string to have an exact spectral twin beyond reflection. The first pair is 12112212 and 12212112. Read them as three copies of 12 separated by two single beads. Swapping the separators leaves every frequency unchanged.

### 1. First collision

Take equal spacing d, constant tension T, point masses m times the digits, massless links and small transverse oscillations. Force balance gives diagonal 2−x w_i and adjacent entries −1 with x=m d ω²/T. Uniform tension variation simply rescales frequency. Expansion at the last site gives D(wi)=(2−ix)D(w)−D(w without its last letter), initialized by 1 and 0. Constant term n+1 fixes normalization. Exact convolution retained the lexicographically smaller reflection representative. The numbers of repeats after the first for n=2 through 13 were zero except at 8 and 11, where the counts were 1 and 4. The common coefficients at eight in ascending order are 9,−180,1026,−2562,3302,−2352,932,−192,16.

**The two arrangements.** Vertical dividers isolate the two separators from the repeated 12 blocks. Each digit is a mass in units of m.

    Position     1  2   3   4  5   6   7  8
    String A     1  2 | 1 | 1  2 | 2 | 1  2
    String B     1  2 | 2 | 1  2 | 1 | 1  2

The changed sites are 3 and 6. Eliminating the common blocks reduces the swap to a reflection of the two-site problem.

### 2. Exact elimination and independent check

Write W▷V=W v₁ W … v_r W. Allow arbitrary scalar diagonal labels z_i and unit negative neighbor entries. Put P=D(W), L=D(W minus first), R=D(W minus last). Inverting a block W gives first and last diagonal entries L/P and R/P and corner entry 1/P by cofactors. Eliminate the r+1 blocks to obtain separator diagonal z_i−(L+R)/P and coupling −1/P. Hence

    D(W▷V)=P D(V evaluated at P z_i−L−R).

Clearing denominators extends the identity to P=0. Either factor may reverse independently. For W=12 with labels a,b, P=ab−1 and L+R=a+b, so the eight-site answer independently equals P[(Pa−a−b)(Pb−a−b)−1]. This checks both orders directly. The block operation is associative by expansion. Iteration therefore permits arbitrary factor reversals. With k fixed nonpalindromic factors each orientation can be read back by splitting at its known block lengths, so 2^(k−1) distinct reflection classes share a spectrum, already at length 3^k−1 using copies of 12.

Prior context. [Acharya et al., String Reconstruction from Substring Compositions](https://people.ece.cornell.edu/acharya/papers/str_rcn_sidma.pdf) studies the interleaving construction for substring compositions. Here the observable is a tridiagonal determinant. The Schur calculation gives its substitution rule and explains the frequency collision for every mass contrast.

### 3. Every mode reads exactly one bit

Choose k ordered factors 12 or 21. Let U_j be the first j interleaved factors, N_j=3^j−1, P_j=D(U_j), P_0=1. At step j write A,B for the transformed labels of masses 1,2 in §2 (identity at step one). Then A−B=xP_{j−1}, P_j=P_{j−1}(AB−1). These polynomials are orientation independent by the independent reversal property applied also with an arbitrary final singleton.

Each finite positive mass chain has simple positive roots by symmetric mass normalization, positive spring energy and the recurrence fixing a mode by its first displacement. Thus a root first entering at j has AB=1 and P_{j−1} nonzero. At that frequency the two separator displacements are proportional to (1,A) or (1,B) by elimination. The outermost displacements are each the adjacent separator displacement divided by P_{j−1}, by the corner inverse. Hence the last/first ratio r is A or B, reciprocal and distinct in magnitude since A−B≠0 and AB=1.

In U_k the same mode repeats across 3^(k−j) copies of U_j with zeros on the intervening separators. Each next copy scales by −r to balance the zero site. Thus the measured end magnitude ratio is

    |u_last/u_first| = |r|^(3^(k−j)).

The frequency fixes j and the two candidates, independently of all other bits. This partitions the full spectrum into disjoint readouts. Exactly k distinct modal ratios are necessary and sufficient for all k oriented bits with labelled ends and known family, one per level. For a simple rule use the lowest frequency of each U_j. Strict interlacing against the leading shorter chain (successive minors have no common root) places it below all earlier roots. P_{j−1}>0 and the ground state is positive, so ratio above one reads 12, below one reads 21. This uses simultaneous displacement magnitudes in a single free normal mode, with calibrated relative sensor gains.

### 4. Worked check

For j=1…4 every orientation has identical coefficients within its length by convolution. Independently bisect the first loss of positive definiteness via exact leading minors on [0,4] for 320 steps, round endpoints out at 220 trits, then propagate the original site recurrence from (0,1) through all 80 beads in all 16 orientations. All 64 terminal intervals contain zero and all 64 ratios read the intended bit. At x in [0.633974596215,0.633974596216] the all-12 ratio lies in [4543.462524414064,4543.462524414065]. At the lowest full-chain x in [0.001002545244,0.001002545245] flipping just the last factor changes [1.011258459551,1.011258459552] to [0.988866882205,0.988866882206]. Widths cover arithmetic and root location only.

### 5. Highest mode and frequency crowding

Write x_j for the largest root of P_j. Eliminate pairs successively from the smallest scale upward. With u=−A,v=−B, start at (x−2,2x−2) and iterate

    u_next=(u²−1)v−2u,  v_next=(v²−1)u−2v.

This follows by §2 and associativity. For x>x_j, negative definiteness is equivalent to u_i>0 and u_i v_i>1 at every i≤j by Schur complements (the scaling factor uv−1 is positive). At x_j strict interlacing makes all earlier tests strict, and u_j v_j=1 with both positive. Since v_next−u_next=(uv−1)(v−u), v_i>u_i throughout. Positivity of the next u forces u_i>1 for i<j.

For j≥2 and x≥x_j, v₁>4 and for i<j,

    v_{i+1}>v_i²−2v_i−1>v_i²/3,   v_i≥3(4/3)^(2^(i−1)).

Thus the larger last/first magnitude at the top frequency grows at least doubly exponentially in depth. Meanwhile on [x_j,x_{j+1}], differentiating the recursion gives positive derivatives through level j, since each earlier u_i>1, v_i>4. In particular du_{i+1}/dx ≥ v_i du_i/dx. At the right endpoint u_j<3 since u_{j+1}<1 and (u_j²−1)v_j−2u_j would exceed one for u_j≥3. Integration yields

    0<x_{j+1}−x_j < 3 / [3^(j−1)(4/3)^(2^(j−1)−1)].

Both frequencies occur together in every deeper string. Contrast comes with a spectral resolution cost.

### 6. Cancellation and its repair

Ninety bisections on [0,4] with 180 ternary places use the strict sign tests above. Each required comparison must have definite sign. A preliminary calculation put a radius of floor(3^180/2^89) grid units around the last trial. That trial is an endpoint of the final bracket, whose length is 4/2^90=2^−88. Thus the first intervals do not guarantee root containment. Retain them only as diagnostics.

### 7. Corrected bracket for §6

The correction directly rounds the two final rational endpoints outward and checks containment of the full bracket. At depths 6 and 7 the direct A interval straddles zero. At depth 7, B is entirely below −3×10^40. Since AB=1 at the enclosed root, reciprocation gives −1/(3×10^40)<A<0 directly. This repairs the sign without increasing scale. This reciprocal bound uses the eigenmode identity at the enclosed root.

### 8. A single end carries an additive binary code

Drive the rightmost bead with sinusoidal transverse force F and measure signed particular displacement y at the same bead. Assume the lossless linear model of §1, known parameters and orientation of the laboratory ends, no free component in this response. The dimensionless compliance G=T y/(d F) is the last diagonal inverse entry. At level j set p_j=A_j B_j−1, with A₁=2−x,B₁=2−2x and A_{j+1}=p_j A_j−A_j−B_j, similarly for B. Let b_j=1 for 12 and 0 for 21. Then

    G(b)−G(0)=x Σ b_j/p_j.

Indeed eliminating all innermost pairs contributes A₁/p₁ or B₁/p₁ to the right diagonal inverse, plus the right diagonal inverse of the reduced chain divided by p₁ (two corner inverse factors and the Schur scaling). Iterate and use A_j−B_j=x∏_{i<j}p_i. This also computes the baseline as Σ B_j/∏_{i≤j}p_i. Left-end response complements every bit. These rational identities hold by continuation at removable singularities.

At x=0 both labels stay 2. The derivative of their sum multiplies by 9 at each iteration, starting at −3, hence p_j(0)=3 and p'_j(0)=−6·9^(j−1). The first coefficient of the baseline-subtracted response counts ones divided by three. The second is (2/3)Σ b_j 9^(j−1), uniquely readable in base nine. This is the coefficient of ω⁴ after accounting for x=m d ω²/T.

### 9. One drive, sharp tolerance

For k≥2 set N=3^k (N−1 beads). Any 0<x≤N^−2 works. The minimum spacing of all right compliances is exactly

    Δ=x(1/p₂−1/p₁) ~ (16/3)x²  as x→0.

Thus absolute total measurement and calculation error strictly below Δ/2 permits unique decoding, and at equality a midpoint is ambiguous. Taking x=N^−2 means ω=√(T/(m d))/N radians per second. The law assumes exact drive and model parameters or their response effects included in the error budget.

To see this, p_j=P_j/P_{j−1} has only positive roots λ by §3. Their reciprocal sum is 2·9^(j−1) from §8. Put q_j=x9^(j−1)≤1/9. Every x/λ≤2q_j<1, placing the drive below resonance. The product ∏(1−x/λ)=p_j/3 lies between 1−2q_j and 1/(1+2q_j), by expanding the reciprocal for the latter bound. Thus

    2q_j/3 ≤ e_j=1/p_j−1/3 ≤ 6q_j/7.

All excesses sum to less than 3/28. In units of x, distinct bit counts therefore differ by at least 1/3−3/28, larger than e₂−e₁≤2/21. For equal counts, the largest differing index j controls the sign since all lower excesses sum to less than (3/28)q_j. If j≥3 the separation exceeds (2/3−3/28)81x in those units, larger than e₂−e₁≤54x/7. At j=2 the only equal-count swap is 10 versus 01 and realizes the stated gap. Taylor expansion gives the asymptotic. In particular binary search by count then descending bit significance finds the closest codeword without listing all strings (use binomial counts to unrank each trial).

### 10. Reproducing the spacing

At 120 trits direct interval propagation succeeded through k=4 then division failed at k=5 in G when the divisor interval contained zero. The positive product bound excludes a true pole. The recurrence subtracts correlated successive displacements. Instead propagate displacement b and difference d, initialized at 1,1. Update d←d−vx b for digit v, then b←b+d. This exact change of variables retains the small difference directly.

No random inputs.

## A census and the first new mechanisms

### 11. Exhaustive spectral census

Enumerate binary words up to reflection, first grouping by exact integer D(−1),D(−2) using the two recurrences in generate. Equal polynomials necessarily survive. Compare all candidates coefficientwise by probe.det. For each nontrivial class test connectivity under W▷V → W▷reverse(V), reducing by reflection after each move. The multiplicities below count classes with two reflection representatives. No larger class and no disconnected class occurs through 22, and no filter collision failed coefficient comparison.

    beads    8  9 10 11 12 13 14 15 16 17 18 19 20 21 22
    pairs    1  0  0  4  0  0 12  4  0 22  0 24 56  0  0

Does the interleaving construction account for every collision? The extended census below supplies a negative answer for the physical labels 2−x,2−2x.

### 12. Mirror sums and a second-order obstruction

Here distinguish **universal** twins, whose determinants agree for all mass contrasts in an open interval. This gives a polynomial identity with independent diagonal labels z+t w_i for w_i in {1,2}, by varying x and the contrast (an open two-dimensional image). Write N=n+1 and set z=2 cos θ. The unperturbed determinant of length m is sin((m+1)θ)/sin θ by recurrence. Selecting diagonal perturbations splits the path into independent segments. Hence the linear coefficient times sin² θ is

    Σ w_i sin(iθ)sin((N−i)θ).

Product to sum and independence of cosines determine every mirror sum w_i+w_{N−i}, including the middle by doubling. Conversely equal mirror sums give identical linear coefficients. Quadratic terms times sin³ θ are

    Σ_{i<j} w_i w_j sin(iθ)sin((j−i)θ)sin((N−j)θ).

By reflection the mixed symmetric/antisymmetric term cancels. For words w,v with equal mirror sums let a_i=w_i−w_{N−i}, b_i=v_i−v_{N−i}. It therefore suffices to compare the quadratic forms on a and b. Put f=(a+b)/2, g=(a−b)/2. These antisymmetric signed indicators have disjoint supports and index 0 is set to zero. Define F_i,G_i as their prefix sums through i and C_d=Σ_{i=1}^{N−1−d} f_i g_{i+d}. Then quadratic equality is equivalent to

    C_d−C_{N−d}=2(F_d G_d−F_{d−1} G_{d−1}),   1≤d<N.

Indeed four times the sine product equals the sum of sin((N−2h)θ) over the three gaps h minus sin(Nθ). The latter cancels since a,b have zero sums and identical squares. For a given gap d the middle-gap difference is 4C_d by antisymmetry. The two outside gaps together contribute the difference of 2 a_d Σ_{i>d}a_i and its b counterpart, equal to −4 times the prefix-product increment. Combining d and N−d doubles the increment because F_{N−d}=F_{d−1}, likewise G. The central frequency when 2d=N vanishes and the equation there is automatic. This derivation needs equality only through second order in t.

### 13. Uniqueness by doubling residues

Over the two-element field the previous equation says cyclic cross-correlation vanishes at every shift (including zero by disjointness). Reflection fixes the indicators modulo two, hence

    f(Z)g(Z)=0 modulo Z^N−1,   f(Z)=Σ f_i Z^i,  g(Z)=Σ g_i Z^i.

Suppose N is an odd prime and every nonzero residue is ±2^j modulo N for some j. Evaluate at a primitive Nth root in the algebraic closure of the two-element field. One factor vanishes. Squaring and reflection make that same factor vanish at all nontrivial Nth roots. It vanishes at 1 by pairing. These N roots are distinct, so degree <N forces the factor to be zero. As coefficients were 0 or ±1, either w=v or w is its reflection. Examples N=5,7,11,13,19. This is a sufficient criterion. No assertion about how often it holds among primes is required.

### 14. Independent perturbation check

For each admissible split, take one representative of each nonpalindromic factor modulo reversal. Test the exact signed correlation and prefix formula for the constructed reversal pair. At n=8,11,14,15,17,19,20,26 the numbers of constructions are 1,4,12,4,24,24,56,240. Counts refer to splits, so the 24 at n=17 can include duplicate classes from the 22 in §11. At n=26 the largest sum of absolute left sides is 64, providing a nonzero check on the factor two.

### 15. Spectral equality and a fixed change of basis

Compare the path adjacency plus g times the digit diagonal for the eight-site pair. At spectral argument 2 and g=x the characteristic polynomial gives the physical determinant. Exact polynomial comparison gives equal characteristic polynomials for every g. In contrast the simultaneous intertwining equations for the adjacency and diagonal matrices have only the zero solution. This can be checked by solving the two linear matrix equations on 64 unknown entries. The spectral equality requires no fixed similarity.

### 16. The first escape from interleaving

The extended enumeration groups half-words from each end by mass sum and Σ i(N−i)w_i for N=n+1. These are necessary because the leading coefficient fixes the count of twos and the linear coefficient is minus the weighted sum by deleting each site. Include the central bead once at odd lengths. Within equal joint totals, join half determinants at x=−1 by b f−a e, where b,f are half determinants and a,e their innermost deletions. A central digit c replaces (a,b) by (b,(2+c)b−a). Compare all surviving candidates coefficientwise. Each reflection orbit is counted once by ordering half groups and breaking ties lexically. Total counts checked against (2^n+2^ceil(n/2))/2. The log columns are n, total, peak distinct keys per group, class sizes and counts, surplus polynomial buckets per filter collision summed, disconnected count, examples of disconnections and sample classes.

Length 24 has two disconnected pairs, while lengths 23 and 25 have none. At 26 among 33,558,528 representatives there were 250 pairs and one quadruple. Sixteen pairs are disconnected under the interleaving moves. Thus interleaving completeness fails first at 24. At length 26 all 16 disconnected pairs are universal twins by the next two constructions.

### 17. Translation invisible between blocks

Place any number of §3 blocks of the same depth side by side with arbitrary single separator labels. The blocks can carry different bit vectors. Change each bit vector by the same vector, keeping every new entry binary. The determinant remains unchanged. Indeed all blocks have the same determinant and end-to-end inverse entry. Each separator loses the right compliance of the previous block and left compliance of the next. By §8 the changes cancel exactly, leaving identical Schur complements, hence also identical forced response on the separator set. Reflection is available for comparing spectra. This explains twelve disconnected pairs, including eight where one word is first reflected.

### 18. Three modules in reverse order

Join words with a fixed single separator label c. Represent a word with diagonal labels w by M=∏ T(w_i) in written order, T(u)=[[u,−1],[1,0]]. Define H=T(c/2) M T(c/2) J^−1, J=T(0). Then T(c/2) J^−1 T(c/2)=T(c), so H multiplies under joining.

The lower-left entry is D(w). Reversing a word swaps the two diagonal entries and preserves both off-diagonals, an anti-involution denoted *. This holds for each single letter by multiplication and hence for products.

Take any module W. Form X by joining a list of copies of W in arbitrary orientations. Form Z by reversing the list without flipping any module. Their H matrices have identical diagonals. Indeed the two possible factors share off-diagonals, so transposition followed by a common diagonal similarity fixes both (for off-diagonals b,d use diag(b,d)). Equivalently each closed index path has equal numbers of upward and downward moves, so the reversed path has the same weight. The latter also covers zeros. The new step is a lower-left identity: write X,Z for the matrices with respective diagonal pairs (a,d),(e,h), and g=Z₂₁. Direct multiplication gives

    (X Z* Z − Z Z* X)₂₁ = 2g(de−ah)=0.

The same swap works with middle X* by exchanging X and Z. Thus exchanging the outer lists leaves the path determinant unchanged. The remaining four cases use W=12, three orientations per list, c=1 or 2. For example X=12121121, Z=21121112, middle X reversed, c=1 produces the first pair up to whole reflection.

### 19. Orientation differences

Before the transfer argument, eliminating a list of W and reverse(W) with constant separators suggested a smaller test. Writing orientations s_i=±1, the reduced diagonal is z+t(s_i−s_{i+1})/2 for common z,t by §2 with swapped L,R. For lists of length m=2…15 quotient by reversed negation, filter at (9,2),(10,3) and compare determinants on {0,…,m−1}², sufficient for degree ≤m−1 in either variable. The first coincidences at nine have two classes, followed by four at 12 and 24 at 15. This reduced test concerns arbitrary z,t. It suggested §18.

## A mass ratio that hides a joint

### 20. A twin at a specific nontrivial mass ratio

The full census includes **two pairs at length 24**, before the larger family at length 26. Put X=122211121212, Y=12221221212. For **any** single separator c, X c Y and Y c X have identical spectra at ratio two. For either binary choice of c these are exactly the two outside classes at 24. All classes through 23 were universal. Thus 24 is the first binary length at the physical ratio two with an equality lost by varying contrast.

Write D,L,R as in §2 and h=(L−R)/D for a module. Deleting the separator gives

    D(X c Y)−D(Y c X)=D(X)D(Y)(h_X−h_Y).

At ratio two the reduced common h equals

    (80x²−224x³+160x⁴−32x⁵)/(8−240x+1152x²−1984x³+1504x⁴−512x⁵+64x⁶).

Rational polynomial division gives exact cancellation. Each displayed reduced fraction has the same normalization after scaling the second by −1/2. The degrees removed are six and five. Independent diagonal choices (4,7),(7,4) split the two fractions.

### 21. Exact contrast locus

For labels a=2−x, b=2−t x the coefficient of x² in the determinant difference is −72(t−1)(t−2). All other coefficients share this factor up to constants. Thus equality holds exactly for t=1 or 2. Coefficients are obtained via unchanged convolutions at integer contrasts 0…24, followed by exact forward-difference interpolation (degree ≤24) and rational gcd. A second calculation uses sparse integer exponent pairs for the bivariate polynomial division. The difference factors as

    (b−a)((b−2a)²−4)(a³b⁴−a³b²−4a²b³+2a²b+5ab²−a−2b).

Thus the identity even extends to the reflected affine line b=2a+2. Substitution gives the same quadratic coefficient. No assumption that t can vary is needed for the equality at two.

### 22. Reversing a line of unequal modules

More generally take any finite ordered list of path modules with the same rational h, joined by arbitrary single separator labels. Reverse the module order and the separator order while keeping each module internally unchanged. All spectra coincide and the full separator response is reflected. Indeed elimination leaves off-diagonals −1/D_i across interior modules and subtracts R_i/D_i+L_{i+1}/D_{i+1} at each separator. Since h is common, this sum is unchanged upon exchanging the two neighbors. The determinant prefactor is the product of all D_i. Polynomial continuation covers isolated zeros. Necessity for arbitrary lists follows already from the two-module formula. X,Y provide unequal lengths with this property. Digit contrast distinguishes their relative placement in the two-module experiment for all positive t outside {1,2}.

### 23. Finding the hidden joint

Candidate search for equal h used positive h(−1), comparing each new key match with its first representative, skipping repeated W▷palindrome extensions (outer-end compliance differences pass unchanged by §2). The census records filter failures, including 11222121 versus 1121. It is a discovery filter, since distinct functions sharing the same sample could obscure a later match. Exact reduced fractions singled out the 12/11 pair and two 16/15 pairs. All three split at x=−1 for mass ratio 3.

The matched pairs have the form A 1112 B and A 122 B. With A=1 reverse(s) 222 s and B=(s12)², only 14 of the 63 binary strings s of lengths 0…5 gave equal h, including the empty string but missing s=2. Replacing B by s 121 reverse(s) 2 recovered all 63 by exact fractions. This led to an arbitrary-word law below.

### 24. A spring invisible under common forcing

Consider a line of positive point masses with unit springs to the walls and between neighbors, except one spring of adjustable stiffness κ>0. Write its two disconnected arms from their respective walls toward this spring. Let E_A,E_B be their dynamic determinants when the spring is absent. For a nonempty arm W, E_W=D(W)−D(W without its last digit), because the tip loses a unit diagonal. At zero both equal 1. Under identical in-phase unit forces at the two outside beads, the following are equivalent as rational identities in squared frequency.

* The spring never stretches.
* The complete displacement under this input is independent of κ.
* The sum of the two driven displacements agrees at any two distinct positive spring settings.
* E_A=E_B.

Indeed with K the disconnected dynamic matrix, v the signed tip difference vector, f the sum of the two outside unit vectors, put r=vᵀK^−1v. The inverse update is −κ K^−1vvᵀK^−1/(1+κr). By corner cofactors vᵀK^−1 f=1/E_A−1/E_B. The scalar response change is proportional to its square, giving necessity and sufficiency. At poles use rational continuation, interpreting ordinary driven measurements away from resonance. Unequal arm lengths preclude equality by degree. For matching arms, changing stiffness adds equal diagonal corrections at both ends, so h is unchanged even in the rigid limit. Rigid identification adds the tip masses and keeps their two outside links. This is the hidden operation in §20.

### 25. Arbitrary asymmetric strings with a blind central spring

Take any finite word U of positive masses, any m>0, and W=U (2m) reverse(U), V=reverse(U) (2m) U. Use arms W m and V m. Write a=2−mx and b=2−2mx=2(a−1). Since W is palindromic,

    2E(W m)=b D(W)−L_W−R_W=tr[T(b) M(W)].

The corresponding product for V is a cyclic shift, so these free-tip determinants agree. This gives all-frequency blindness for nonpalindromic U as well. Taking m=1, U=12 recovers X at κ=1 and Y at infinite stiffness. The §23 form has U=1 reverse(s) 2. This construction extends to arbitrary mass units, not just binary words.

### 26. Exactly half the modes stay fixed

For equal E on two arms of length n, disconnected modes occur twice at each of n simple positive roots (positive spring energy and tridiagonal recurrence). Each tip amplitude is nonzero. Exactly one linear combination at each double eigenvalue cancels the tip difference. These n modes remain fixed. In mass-normalized coordinates the remaining sector is a diagonal matrix of the n distinct roots plus κ times a rank-one matrix with every generating component nonzero. Its secular equation 1+κΣ c_i²/(λ_i−x)=0 has one root in each consecutive gap and one above the last. Each increases strictly with κ by differentiation. Thus precisely the odd-numbered modes are fixed in increasing order. The equal-end input excites only fixed modes since its disconnected projection at each root is orthogonal to the update vector by the zero rational cross-response. The stationary spectrum and the moving spectrum coexist in the same connected system.

### 27. Other blind springs

Enumerate binary arms at fixed ratio two, retain matches at −1 and −2 and compare all candidates by full coefficients. Nonempty pair counts at n=6,8,9,10,12,14,15,16 are respectively 1,2,2,6,21,28,24,66. All other lengths through 17 have none. No triples or false filter buckets. The cycle family first appears at six and misses the two nine-site pairs, e.g. 212212121 and 122212211. These yield an asymmetric 18-bead blind joint by §24. No even-length construction can directly give that odd arm.

### 28. Reversed module order for free tips

Join arbitrary orientations of a fixed nonempty U by single masses 2m, then append m. Reverse module order while keeping each orientation. The §18 matrix H at c=2−2mx has H₂₂=(1−mx)D−R, precisely the free-tip determinant after appending m. The two possible module orientations have common off-diagonals, so reversal preserves both diagonals by the closed-path argument. This extends the two-copy cycle law to the nine-site examples: 21,21,12 and 12,21,21 joined by 2 with final 1.

### 29. Where a single reversal stops

Every pair through 17 is related by §28 with m=1. The first duplicate description appears at 12, where module spacings 3 and 6 can give the same mate. At 18 there are 165 pairs and one class of four. Three pairwise comparisons lack a direct move. The quadruple is connected by successive moves but one two-member class is disconnected. Thus the first failure of move connectivity is 18.

### 30. A recursion that produces prime arm lengths

Let A,B be any equal-E arms of length n as in §24. Join their free tips with a unit spring to form X=A reverse(B) and denote the disconnected wall-side compliances by g_A,g_B. Then h_X=g_A−g_B by the equal diagonal correction. For any single positive mass c,

    X c A   and   reverse(X) c B

are equal-E arms of length 3n+1. Indeed the two Schur diagonals at c subtract R_X/D_X+g_A and L_X/D_X+g_B, which agree. The prefactors D_X E_A and D_X E_B agree too. This is a rational identity so extends through canceled poles. The same argument works with a rigid join replacing the two tip masses by their sum, producing length 3n. For binary arms with both tips 1, fusion stays binary. Starting with A=122211,B=212121, the rigid join generates the exceptional 18-site pair, and the ordinary join with c=1,2 gives two 19-site pairs. Distinct equal-E arms can thus occur at prime lengths. Appending these structures can be repeated, since the final tip is inherited.

## Fixed-end and free-tip census totals

### 31. Completion of both censuses

The §16 enumeration finished through 32. The fixed-end pair counts from 23 through 32 are 152,38,0,250,112,0,600,0,216,996. Only n=26 has an additional quadruple. The disconnected counts from 23 through 32 are 0,2,0,16,0,0,0,0,0,4. At 32 the four pairs are predicted by §22 and §25 with U=112 or 122 and separator 1 or 2. These produce four distinct pairs. To verify coverage without repeating the large census, it suffices to check these four belong to distinct disconnected classes (see §33). The largest enumeration counted 2,147,516,416 reflection representatives. At n=32 the first filter produced 243 surplus coefficient buckets, removed by exact checking.

### 32. Extended arm census

For each n=18…25 enumerate halves as for §16 but keep labelled ends. Necessary conditions are the count of twos (leading coefficient) and Σ i w_i from the linear coefficient −Σ i w_i, since the static inverse has diagonal i counted from the wall. At −1 the free end starts its recurrence with 1+w instead of 2+w. Compare all surviving candidates by full coefficients. The log fields are length, size counts, surplus filter buckets, number disconnected under §28, examples and sample classes. Pair counts are 165,2,294,112,496,0,1311,76. Quadruple counts are 1 at 18, 4 at 24, zero otherwise. Disconnected counts are 1,2,0,0,0,0,2,4. The large number of surplus buckets (101147 at 25) made the final coefficient checks more expensive. §30 with opposite 8-site arms from §25 supplies the new 24/25 exceptions.

### 33. Which families overlap?

An initial coverage test assumed every §30 construction with c=1 or 2 lies outside §28. This failed on the rigid 18-site case c=2. Separating coefficient equality from connectivity recovers all 18 equalities for U=12,112,122 with two choices each in three constructions. All six fixed-end pairs and all six ordinary free joins are outside the earlier moves. The three rigid c=1 pairs are outside, the three rigid c=2 pairs are connected. Indeed for the rigid join with c=2, writing P=U and Q=reverse(U), the free arms read P Q Q P P Q and Q P P Q Q P with 2 between modules and 1 appended. These lists reverse one another. Thus the overlap holds in general. Together with §17 and §18 every exceptional class in these finite censuses now has a construction.

## What endpoint information adds

[Gladwell, On isospectral spring-mass systems](https://doi.org/10.1088/0266-5611/11/3/007) treats constructions for isospectral in-line systems. Here the prescribed binary alphabet restricts the coordinates available for such constructions. Retaining a labelled endpoint changes the inverse problem even when the natural frequencies coincide. The blind-spring criterion identifies an additional independent choice, the symmetry of the applied drive.
