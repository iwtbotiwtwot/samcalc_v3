# Reading a Binary Optical Stack from Transmission, Reflection and Coherent Fields

Sean Brady  
December 26, 2026

## Abstract

Transmission through a one-dimensional lossless stack can agree at every frequency for exponentially many distinct sign arrangements. We identify the path invariant responsible for a family of these coincidences and give a second observable whose equality is exactly a signed tridiagonal spectral identity. At a quarter turn and sheet magnitude 1/2, one complex coherent boundary value determines the full sign word, including its length. In a separate strong-reflector regime we derive the exact noise threshold for known and unknown lengths. Designing weak graded reflectors instead yields a precision law of N/(2K)+O(1) fractional bits per real component for N signs and K effective tones. The design corrects missing and corrupted readings. A 32-tone implementation recovers 496 signs after any one erasure with 20 fractional bits per component.

## Three experiments

A stack has two independent travelling amplitudes on each side. We first ask what information survives the choice of boundary conditions. We then fix the quarter-turn phase and optimize the separation of reflected amplitudes. Finally we allow the layer strengths to depend on position and treat precision as the scarce resource. The last experiment changes the device as well as the measurement. Throughout, a sign means the sign of the amplitude reflection coefficient at the specified reference plane.

**Reference planes.** In one-sided scattering the right incident amplitude is zero. In a coherent boundary experiment both components on the right are prescribed. A half-gap phase on each outer side leaves the power unchanged and rotates the measured complex amplitudes by known phases. We explicitly use the symmetric half gaps in the signed-path calculation. The arithmetic decoder for one-sided reflection uses the plane of the first sheet.

**Reading the bounds.** The calibration h=1/2 gives exact arithmetic recovery, with sufficient finite-precision bounds. The sharp geometric spacing formula uses h≥1/√2. In the coding sections the magnitudes vary with the intended symbol positions, so the bit rate includes a design assumption as well as a noise assumption.

## Two indistinguishable nine-sheet stacks

Nine equally spaced partial reflectors admit two different sign patterns with identical transmission at **every frequency**, even including all internal reflections. The first such pair in a binary census is `++-++---+` and `++---+--+`. Neither reversing the stack nor changing every sign relates them.

**Two stacks at equal spacing.** Columns give successive sheets from the input plane. A global sign change and a full reversal have already been factored out.

    Sheet      1  2  3     4  5  6     7  8  9
    Stack A    +  +  −     +  +  −     −  −  +
    Stack B    +  +  −     −  −  +     −  −  +

Only the middle three signs change. The outer two blocks supply the same transmission polynomial in either order of the inner switch paths.

## Model and first calculation

Use forward and backward amplitudes with transfer matrix [[2,x],[x,2]]/√3 for a sheet x=±1 and diag(exp(−iθ),exp(iθ)) for a gap. Each preserves forward minus backward intensity and has determinant one. For the product mapping right amplitudes to left amplitudes, transmission from the left with no incoming right wave is 1/M11. Strip the common factors to use integer matrices and gap diag(1,z), z=exp(2iθ). The upper left polynomial for both stacks is

    512 − 416 z² + 306 z⁴ − 368 z⁶ + 128 z⁸.

Each append sends (a,b) to (2a+xzb, xa+2zb) for the first row. Enumeration keeps the greatest sign tuple under reversal and global sign. Equality on the unit circle implies polynomial equality. An exact integer census for lengths 2 through 14 found one nonsingleton class at length 9 and four at length 12.

## Mechanism

Write u⊗v for a word made by concatenating copies of v multiplied by successive signs of u. Here v=++− and u is ++− or +−−. For any block v let its transfer matrix be [[a,b],[c,d]]. Negating signs conjugates by diag(1,−1), so each copy changes only the signs of b,c together. Reversing v transposes the block by symmetry of sheets and gaps. In every path from channel 1 back to channel 1 the two switch directions occur equally often. Thus only bc enters, and reversing every copy preserves both diagonal entries. Reversing the entire system then gives reversal of u alone. This argument holds for arbitrary common sheet strength and arbitrary gaps between copies if those gaps are reversed along with u. Internal gaps reverse along with v.

### Unbounded ambiguity

For k factors independently chosen as (1,±1,−1), all 2^k products of length 3^k have identical transmission. Indeed the contraction above preserves a,d and bc under a factor reversal, even through further outer sign modulation (bc follows from the determinant). The signs at zero-based positions 3^j recover the choices. Initial signs are positive, and normalized full reversal flips every choice, leaving exactly 2^(k−1) inequivalent members of this family. Losslessness also forces equal reflected intensity. At k=5, exact arithmetic gives 32 distinct complex reflections and one common transmission denominator at the phase below, plus exact flux conservation. The tests used Gaussian rational arithmetic.

## One rounded complex reflection decodes an arbitrary binary stack

At the single calibrated round-trip phase z=U345=(3−4i)/5, even the unknown length is recoverable. Reference the reflected amplitude to the first sheet. Write r=M21/M11 and R for the reflection of the remaining stack. Then

    r=(x+2zR)/(2+xzR),   R=(2r−x)/(z(2−xr)).

In this paragraph write ϖ=2−i so z=ϖ/conj(ϖ). Reduce Gaussian integers modulo ϖ by substituting i=2 modulo 5. Starting at the empty reflection 0, induction gives a denominator nonzero modulo ϖ and r=x/2 modulo ϖ for every nonempty stack. Thus twice the residue reads the next sign, and zero signals termination. For example the one-sheet reflection 1/2 gives + and leaves zero. In an unreduced fraction cancel common ϖ factors before reading. This gives exact uniqueness for all finite lengths.

### Finite accuracy and efficient recovery

Assume length at most N≥1. Clear gap denominators by using diag(conj(π),π). The unnormalized product has Gaussian integer entries bounded in magnitude by B=3^N 5^((N−1)/2), by the operator norms of sheets and gaps. Thus r=p/q with |q|≤B. Distinct readings differ by at least 1/B² by cross multiplication. Define D=2B². A Gaussian integer observation Y with |Y−Dr|<1 suffices. Rounding each component of Dr to nearest guarantees this in the absence of other errors. Any measurement error counts toward that same total budget. This is a sufficient worst-case precision bound.

Recover the exact ratio without enumerating stacks. Reduce the Gaussian integer lattice with basis (1,−Y),(0,D). Its vector (q,Dp−Yq) has squared norm strictly below D. Any independent vector has determinant magnitude at least D with it and hence is longer by the area inequality. For completeness, order basis vectors by length and subtract the nearest Gaussian multiple of the shorter from the longer while this shortens it. Squared lengths decrease integrally. At termination for ordered u,v, the projection coefficient of v onto u lies in the centered unit square, so the perpendicular part has squared norm at least |u|²/2. In au+bv, Gaussian |b|²≥2 now suffices for length at least |u|. For unit b the nearest-multiple property gives length at least |v|, and b=0 is immediate for nonzero vectors. Thus u is shortest and proportional to the desired vector, giving the same ratio. Then peel the signs as above.

### Arithmetic checks

Exact Gaussian integer reduction recovered all 30 factor words for k=1 through 4 with a common N=81, then a 243-sheet pattern given by + for odd bit count of the zero-based index and − otherwise. In the latter case D had 402 digits and reduction took 358 shortening steps. Independent forward evaluation checked both the recovered words and their ratios.

At N=243 the exact logarithmic expression is log D=log 2+486 log 3+242 log 5.

For h=1/2 the remaining question is which common phase maximizes minimum complex separation as a function of length.

## Better phase and sharp denominator bound

**Quarter-turn calibration.** It reduces the sufficient D from 402 digits to 200 at N=243. With the same lattice reduction, the new phase decoded all 8,190 nonempty binary stacks through length 12 and two length-1,000 cases (period four and bit-count parity) from rounded complex data. Here θ=π/4, i.e. a one-way gap of one eighth wavelength. The phase, sheet strength and first reference plane are assumed known exactly.

Use integers p,q for M21,M11 before sheet normalization. Start at (0,1). Prepending x sends them to (xq+2ip,2q+ixp). Reduce modulo 3 in the Gaussian integers. In this field of nine elements i is nonreal. If p/q reduces to 0 or ±1, the new denominator remains a unit modulo 3 and twice the new ratio equals x modulo 3, since 4−1=3. This inductively reads every sign. Inverse update after identifying x is

    (p,q) ← (−i(2p−xq)/3, (2q−xp)/3).

Both divisions are exact even on the recovered reduced pair because 2p=xq modulo 3. Its denominator stays a unit modulo 3 since the original pair at each stage had that property and the recovered shortest vector is primitive (a common nonunit would shorten it).

### Where the maximum comes from

Before mixing at each sheet let T=|q|²+|p|² and X+iY=2ip conjugate(q), including the incoming gap. The next sheet followed by another gap sends

    (T,X,Y) → (5T+4xX, −3Y, 4xT+5X).

The final gap leaves T unchanged. Take absolute values to obtain a simultaneous upper envelope from (1,0,0) by the positive recurrence

    (t,a,b) → (5t+4a, 3b, 4t+5a).

Equality holds at every step by choosing x with sign X whenever X is nonzero. This gives x[j+2]=−x[j] in prepending order, so a repeating ++−− pattern attains the envelope (either initial sign free at each of the first two steps). Since |q|²−|p|²=3^n, the exact maximum of |q|² at n is H_n=(t_n+3^n)/2, increasing with n. The recurrence matrix has characteristic polynomial (λ+3)(λ²−8λ+9), giving growth rate 4+√7 by positivity of a power of the matrix. Use D=2H_N in the preceding recovery theorem. This denominator bound is sharp for the indicated transfer representation. Minimum spacing need not saturate the cross-product bound.

An exact search for closest pairs sorted rational coordinates and discarded pairs only when squared horizontal separation exceeded the incumbent squared distance. At length 4 alternating and uniform signs attain minimum squared separation 64/12769. At 12 the nearest pair shares eight leading signs.

### Prior method

Skaar, Wang and Erdogan, [Applied Optics 40, 2183 (2001)](https://opg.optica.org/ao/abstract.cfm?uri=ao-40-13-2183), use layer peeling on an equally spaced discrete mirror approximation with complex reflection spectrum data. The specific result here is a one-frequency arithmetic inverse for a known binary alphabet with explicit rounding tolerance.

## Coherent transfer and a signed path spectrum

### Interleaving in the bonds of an optical stack

For a sign word s define y_j=s_j s_{j+1}. These adjacent products recover s up to a common sign by successive multiplication, and reversal commutes with the map. For sign modulation u⊗v the bond word is a list of y(v) blocks separated by v_first v_last y(u), one separator per boundary. This gives simultaneous coincidences in a second experiment. Put one of two fixed scalar labels at each bond according to its sign and take the tridiagonal determinant with adjacent entries −1. Reversing v preserves this determinant. Indeed eliminate every copy of the same block in the tridiagonal matrix. Reversal swaps the two terminal diagonal entries of the inverse of each block. Each separator loses their sum, while the off-diagonal correction between successive separators is unchanged by symmetry. The eliminated determinant factors are unchanged as well. Polynomial continuation covers singular blocks.

Consequently k factors (1,±1,−1) give 2^(k−1) inequivalent arrangements with the same optical transmission and the same labelled path polynomial on 3^k−1 bonds. At each level the two possible bond blocks are reversals, with a fixed product of end signs. The reduced separator problem again has two scalar labels, so induction applies.

The two readouts have different formulas. For common sheet magnitude 0<h<1, divide out the known sheet and gap factors to leave sheets [[1,sh],[sh,1]] and gaps diag(1,z). The upper-left polynomial is Σ_S h^(2r(S)) z^|S| ∏_{j∈S} y_j over gap subsets S with r(S) nonempty runs. Each run switches channel at both ends and acquires the intervening phase, giving the stated product by telescoping. This connects paper 01 to 08 while preserving the distinct measurement conventions.

### An exact optical transfer entry for a path with signed diagonal

Use symmetrically split gaps and unit determinant. A sheet with sign s has matrix [[exp(−iθ),sh],[sh,exp(iθ)]]/√(1−h²) for 0<h<1. In the orthonormal sum and difference basis this becomes H_s=[[a+sb,c],[c,a−sb]], with (a,b,c)=(cos θ,h,−i sin θ)/√(1−h²). For a word of m sheets, the lower-left entry of H₁⋯H_m equals c times the path determinant with m−1 diagonal terms 2a+b(s_{j+1}−s_j) and adjacent entries −1. Indeed if the running bottom row is (u_j,v_j), then u_{j+1}=(a+s_{j+1}b)u_j+c v_j and c v_j=(a−s_j b)u_j−u_{j−1} by determinant one. Start u₀=0,u₁=c. This identifies a coherent transfer combination calculable from a full transfer matrix.

The correspondence works both ways for polynomial identities. For sin θ≠0 the pair (2a,2b) ranges over an open set as h,θ vary. Equality of this entry for all settings at fixed length therefore equals spectral coincidence for all g of the path adjacency plus g diag((s_j−s_{j+1})/2), evaluating its characteristic polynomial at x=2a,g=2b. This tests a coherent linear combination of transfer entries.

### Nine sheets with equal transformed entry but unequal transmission

Consider the two words `++-+---++` and `-+++--++-`. Both give the same characteristic polynomial for the eight-dimensional path at every g. This can be verified by starting with P₀=1, P₁=x−g(s₁−s₂)/2 and iterating P_j=(x−g(s_j−s_{j+1})/2)P_{j−1}−P_{j−2} through j=8. A constant intertwiner would commute with the path adjacency and intertwine the two signed diagonals. The resulting homogeneous system on 64 entries has rank 64. The transformed entry therefore coincides universally even though a fixed similarity is unavailable.

The ordinary upper-left polynomial differs already at z². The bond sequences `+---++-+` and `-++-+-+-` each sum to zero. Their adjacent-product sums are −1 and −5. The formula over gap subsets gives a difference 4h²(1−h²) in the z² coefficient. The words are obtained by concatenating X, the reversed negation of X, and Z, then exchanging the outer blocks, where X=`++-` and Z is its reversal.

### Flipping the last sheet

Replace the second word by `-+++--+++`. The trace of the signed path diagonal is now −1 instead of zero, by telescoping. Equal spectra require g=0, where both paths reduce to the same adjacency matrix. Thus the internal sign identity above is sensitive even to a change of the last sheet alone.

### One phase suffices with the two complementary readouts

At h=1/2, θ=π/4, write the split-gap transfer as [[A,B],[conj B,conj A]]. Observe A (reciprocal complex transmission at these planes) and the real scalar C=Im A+Im B from the transformed lower-left entry iC. These determine the sign word exactly modulo reversed negation, even with length unknown. In fact Im B=C−Im A and (Re B)²=|A|²−1−(Im B)² by flux conservation. The two choices B and −conj B are realized by the original and reversed-negated stack, since reversal transposes and sign negation conjugates by diag(1,−1). Each full matrix gives at most one word by the quarter-turn residue decoder applied to exp(−iθ)conj(B)/A after removing the exterior half gaps. Thus one additional sign of Re B distinguishes the two whenever distinct. A fixed point necessarily has even length, so odd lengths always have two orientations. Neither observable alone gives this general conclusion, as the two nine-sheet comparisons show.

For known length m a componentwise error strictly below 1/(4√2·3^(m/2)) in Re A, Im A and C still permits this recovery. Each product path has denominator 3^(m/2) and a phase exp(iqπ/4) with integer q of parity m for A and m−1 for B, since a switch has no phase. Each real component lies on a grid with step 3^(−m/2) for even parity or 3^(−m/2)/√2 for odd parity. Round A and C−Im A to their respective grids before the square root. The error on the latter is at most twice the input tolerance. This is a sufficient bound in transfer coordinates.

### Exact finite census of complementary optical data

To enumerate the readings, let p,q be the Gaussian integers in the quarter-turn recursion for a word of length m. The split-gap entries are A=q exp(−imθ)/3^(m/2) and B=conj(p) exp(i(m−1)θ)/3^(m/2). Powers of i and at most one factor (1±i)/√2 suffice. Independent integer enumeration at these settings covered lengths 1–21. At each m the joint key count equals (2^m+f_m)/2 where f_m=0 for odd m and 2^(m/2) for even m, exactly the fixed words of reversed negation. No extra collision occurred. At m=21 the counts for A, C and joint data were 524466, 1046296 and 1048576. C alone first lost a class at m=6 (35 versus 36), earlier than the all-parameter comparison at nine sheets. Because the A and B grids differ by √2, the C key is the ordered pair of their imaginary numerators for fixed length.

### One coherent complex datum recovers every orientation

With the split reference planes and quarter-turn setting, impose the right transfer vector (1,1) and read the first component W=A+B at the left. This is a coherent boundary experiment requiring both travelling amplitudes. It identifies the full sign word including length. For fixed m, each component decomposes uniquely into its two rational grid numerators since their scale ratio is √2. For unknown m, even m gives coordinates in Q(√2) and odd m in √3 Q(√2), whose intersection is zero by independence of 1,√2,√3,√6. Flux gives |A|>|B|. Within either parity the respective coordinate subspaces for A and B are unchanged by length increments of two. Recover A,B separately and use the residue decoder. This eliminates the residual reversed-negation ambiguity by changing the boundary setting.

For known parity and length at most M of that parity, distinct readings have maximum component distance at least 3^(−3M/2)/4. Indeed a nonzero real or imaginary difference δ lies in (Z+Z/√2)·3^(−M/2). Conjugate just the √2 in that numerator to obtain δ'. Then |δδ'|≥3^(−M)/2. The conjugate either flips B or A, so |δ'|≤2·3^(M/2) by the maximum row sum √3 per sheet. For unknown parity, put L=ceil(M/2). Then 2·3^L δ is an algebraic integer in the biquadratic field. The three other embeddings have component differences bounded by the same 2·3^(M/2) before scaling. Thus |δ|≥(2·3^L)^−4 (2·3^(M/2))^−3 by the integer norm. Half either separation gives a strict sufficient noise radius. Neither estimate requires an analysis of shortest vectors.

## A sharp threshold for reading the first sheet, and the resolution cost of reading them all

Allow sheet reflection magnitude h in (0,1), replacing each normalized sheet by [[1,hx],[hx,1]]/√(1−h²), still z=i. Let Δ_n be the minimum Euclidean separation between complex reflections of different length-n sign words. At h=1/√2,

    1/(4√2 H_{n−1}) ≤ Δ_n ≤ 2√2/H_{n−1},
    lim Δ_n^(1/n) = 2−√3.

Here H is the maximum **normalized** squared transmission denominator in this section. Thus one additional sheet costs asymptotically log₂(2+√3) bits per sheet in worst-case resolution, averaged over many sheets. Half the minimum distance is the supremal worst-case additive noise radius for unique decoding with known length. This describes additive complex amplitude noise only.

### Sign threshold

Put C=(1+h²)/(1−h²), S=2h/(1−h²). With normalized matrices the Stokes update above becomes

    (T,X,Y) → (CT+xSX, −Y, xST+CX).

Here Y/T=2 Re(r)/(1+|r|²) after mixing and T²−X²−Y²=1. For h≥1/√2, C≥3 and S/C≥2√2/3. Given |X|/T≤1/√2, the new xY/T is at least (S−C/√2)/(C−S/√2)≥1/√2 by monotonicity. This restores the X bound by the invariant, starting at (1,0,0). Therefore x Re(r)≥1/(2√2) uniformly. To peel exactly, use the sign and then R=(r−xh)/(i(1−xhr)).

For h<1/√2, repeat just the positive sheet and gap. The determinant-one cell has trace √2/√(1−h²) strictly between 0 and 2, hence distinct conjugate eigenvalues exp(±iφ). Some positive powers approach identity arbitrarily closely by the pigeonhole principle on multiples of φ modulo 2π (or hit identity periodically). The terminal gap does not affect reflection. Thus uniform positive and negative stacks of the same lengths approach reflection zero together. This rules out any uniform separation of first signs below the stated threshold, compatible with exact arithmetic decoding at h=1/2.

### Full-stack separation

The same absolute envelope (t,a,b) → (Ct+Sa,b,St+Ca) is attained by period four. Thus H_m=(t_m+1)/2. Its matrix has characteristic polynomial (λ+1)(λ²−(C+1)λ+1). The positive dominant root Λ governs H_m by positivity of a matrix power. At C=3 this is 2+√3.

For a shared prefix of m sheets including its last gap, write the normalized matrix first row as (A,B). Its disk transformation divides the distance between suffix reflections u,v by |A+Bu| |A+Bv|, by determinant one. This product is at most 4H_m≤4H_{n−1}. Suffixes beginning with opposite signs have distance at least 1/√2. Conversely take a maximizing prefix of length n−1 and append opposite single sheets. The denominator product is |A²−h²B²|≥(1−h²)H_{n−1}, since |B|²=|A|²−1. This yields the displayed bounds and more generally Δ_n=Θ_h(Λ^(−n)) for every fixed h≥1/√2.

Gaussian integers represent r=p/(√2 q). All words through length 12 satisfy the signed cone, flux identity and sharp maximum check. At n=4,10,50,100,1000 the explicit opposing-last-sheet pair was checked by exact cross multiplication. At n=1000 its squared distance times H_{999}² lies between 0.9451682368383048 and 0.9451682368383049 (96-trit outward bounds). This example raises a sharper question about the limiting constant and extremizers.

## Exact minimum spacing for every length and every h≥1/√2

The preceding constant question resolves algebraically. In the normalized envelope notation above, start (t,a,b)=(1,0,0), iterate n−1 times, then

    Δ_n = 2S / √((t+C)² + S² b²).

An extremizing pair consists of a common repeating ++−− prefix of length n−1 followed by opposite signs. This gives the exact guaranteed additive error radius Δ_n/2 (strict inequality for guaranteed unique decoding). At n=4 and h=1/√2 the squared minimum is 8/2665.

**Last-sheet pairs.** Reverse the whole transfer product by transposition to evaluate its top left entry. Now the two choices for the original last sheet act on the same reversed prefix Stokes vector T,X,Y. Their normalized squared denominators are (CT±SX+1)/2. The product is

    ((CT+1)²−S²X²)/4 = ((T+C)²+S²Y²)/4

by the flux invariant. The determinant magnitude between the two first columns is S, since it is already S for the two opposite single sheets and the common prefix has unit determinant. Dividing by the product of denominator magnitudes gives the distance. The positive envelope maximizes T and |Y| simultaneously, yielding the claimed formula among such pairs.

**Earlier disagreement cannot win.** Write m≤n−2 for the shared prefix length and u,v for the suffix reflections. Set U=2(Re u,Im u)/(1+|u|²), and likewise V. Both vectors have length at most one, and their first coordinates differ by at least √2. Hence |U+V|≤√2 by the parallelogram identity. Also

    |u−v| ≥ (2+|u|²+|v|²)/(2√2)
           ≥ √((1+|u|²)(1+|v|²))/√2.

For prefix first row A,B, the quantity |A+Bu|²/(1+|u|²) equals (T + L·U + (1−|u|²)/(1+|u|²))/2 where T=|A|²+|B|²≤t_m and |L|=2|AB|. The final term must be retained. By arithmetic-geometric mean, the geometric mean of this quantity and its v counterpart is at most (t_m+√(t_m²−1)/√2+1)/2. Thus the output distance is at least √2/(t_m+√(t_m²−1)/√2+1).

For t_m≥3 the denominator here is at most (1+1/√2+1/3)t_m. Meanwhile t_{n−1}≥Ct_m and b_{n−1}≥St_m, so the exhibited pair has distance at most 2S/(√(C²+S⁴)t_m). Since C²/S²+S²≥9 for C≥3 and √2(1+1/√2+1/3)<3, this is strictly smaller. For m=0 the lower bound is 1/√2 while the exhibited distance is at most 2/3. This covers all earlier disagreements.

The limiting scaled squared distance is S²/(1+S²β²), where β=lim b_m/t_m=S/(Λ−C/Λ) follows from the envelope eigenvector. At the threshold the result agrees with the 96-trit calculation above.

Exhaustive closest-pair checks through 13 sheets agree. Both suffix denominators enter the normalization. At threshold the determinant numerator is 4S²=32.

### Attaining the optimal noise radius in linear many steps

A decoder need only peel the first n−1 signs from the noisy reading by the exact sign rule above, then choose the nearer of the two remaining complete predictions **in the original measurement plane**. This takes O(n) arithmetic operations with growing operand sizes. It succeeds for every complex perturbation of magnitude less than Δ_n/2.

To see why, consider the decision boundary at any correct prefix m≤n−2. Before the prefix transformation it is the imaginary axis including infinity. For true suffix u and a boundary point v, use unit sphere coordinates

    W(u)=(2 Re u, 2 Im u, 1−|u|²)/(1+|u|²).

Their angle is at least π/4 by the first coordinate. Thus |u−v|/√((1+|u|²)(1+|v|²))≥sin(π/8) by the chord identity, and |W(u)+W(v)|≤2cos(π/8). These formulas extend by limits. In the preceding denominator argument the full three-dimensional coefficient vector (L,1) has norm T. Consequently distance to the transformed boundary is at least

    2 sin(π/8) / (t_m (1+cos(π/8))) = 2 tan(π/16)/t_m > 1/(3t_m).

The last inequality also follows from tan x>x and π>3. The exhibited last-sheet pair has half-distance at most 1/(3t_m). Hence the noisy observation cannot cross any early decision boundary, including an inverse pole. Induction gives the correct prefix. The last two predictions are separated by at least Δ_n. At equality of noise radius the closest-pair midpoint is ambiguous for every algorithm.

At threshold, use scaled coordinate √2r to eliminate irrational arithmetic. Each inverse acts on the observed numerator and denominator. A simultaneous prefix matrix tracks the final projective denominator to compare original-plane distances exactly. The test takes both members of an extremizing pair at lengths 1,2,3,4,10,100,1000 and four directions of noise with magnitude 999/1000 times the optimal radius. All 56 decodes returned the original signs.

## Unknown length changes the closest pair

For lengths 0 through N, including empty, the exact minimum distance is

    E_N = √((C−1)/(2 H_{N−1} H_N)),  N≥1,

with the same normalized H and h≥1/√2. A length-N repeating ++−− stack and its truncation to N−1 attain it. The two prefixes maximize H simultaneously because all sign sequences with x[j+2]=−x[j] remain of this form on reversal.

For the derivation, the determinant of two normalized amplitude columns is unchanged on removing their common prefix. The absolute value of their reflection difference is the remaining absolute determinant divided by the original product of first-component magnitudes. To see that every nonempty suffix has T≥C, start with T=C after one sheet and note that CT−S√(T²−1)/√2 is increasing for T≥C and ≥C there (use C≥3). Hence if one suffix is empty, the determinant is at least √((C−1)/2), exactly so for one sheet against empty. If both begin with opposite signs, then their reflection separation is ≥1/√2, and their column denominators each have magnitude ≥√((C+1)/2). Thus their determinant is at least (C+1)/(2√2)≥√((C−1)/2). For unequal lengths the original denominator product cannot exceed √(H_{N−1} H_N), giving the bound.

For equal lengths n the exact Δ_n formula is decreasing with n by the nonnegative envelope recurrence. Moreover, with t,a,b after N−1 steps, t²−a²−b²=1 gives (t+C)²+S² b²≤(Ct+1)². Consequently

    E_N²/Δ_N² ≤ (Ct+1)²/[2(C+1)(t+1)(Ct+Sa+1)] < 1/2.

So the closest pair has unequal lengths. To decode inside E_N/2, before each step test whether the current prefix alone predicts the measurement to within that radius. If so, stop. Otherwise continue using the sign test through prefix length N−2. Its decision boundary argument works for all nonempty suffixes with this shorter noise budget. With one slot left after the stopping test, compare both possible continuations in the measurement plane.

At threshold E_N²=1/(H_{N−1}H_N). Exact exhaustive comparisons for N=1 through 12 include all shorter lengths. For example N=4 gives 1/1170. Both members of closest pairs at N=1,2,3,10,100,1000 decoded correctly with four directions of perturbation at 99.9% of the sharp radius.

## Graded mirrors and optimal design

The formulas extend to an arbitrary known sequence of strengths 1/√2≤h_j<1 in physical order from the input. A shorter stack uses the indicated initial segment. Set C_j,S_j by h_j. Run the same envelope from the input in index order using C_j,S_j at update j. This is the Stokes computation for the reversed stack, whose transmission denominator is unchanged. Write t,a,b for the envelope after N−1 updates, H_j=(t_j+1)/2 and C,S for the **last** sheet. Then

    Δ_N² = 4 / [b²+(t+C)²/(C²−1)],
    E_N² = 2(C−1) / [(t+1)(Ct+Sa+1)].

The same closest pairs and decoders work, with each step using its own calibrated h. This covers known and unknown length. In particular the optimum for independent strength intervals above threshold is achieved by **weakest permitted earlier mirrors and strongest permitted last mirror**. Indeed the envelope is coordinatewise nondecreasing in every earlier strength. For the last strength, (t+C)/√(C²−1) is strictly decreasing, and (Ct+Sa+1)/(C−1)=t+(t+1)/(C−1)+a√((C+1)/(C−1)) is also strictly decreasing. This concerns discrimination under amplitude error at the chosen phase.

### Why the extremizers persist

All sign cone and envelope arguments are stepwise, including the last-sheet determinant and its comparison E_N²/Δ_N²<1/2. For any shared prefix m≤N−2, the final pair has half-distance at most 1/b≤1/(√8 t_m) because the penultimate update alone gives b≥√8 t_m. This is smaller than 2 tan(π/16)/t_m (use 2 tan(π/16)>π/8). Each suffix with opposite first sign lies on the other side of the transformed decision circle, so the chord between the two measurements crosses it. Each endpoint has at least the stated boundary margin. Thus no earlier sign split is closer, even for unequal nonempty suffix lengths.

To check early termination against a continuation, every nonempty suffix has T≥3. The induction uses the fact that for T≥3, CT−S√(T²−1)/√2≥C since T−√(T²−1)/√2≥1. Hence its reflection u has |u|≥1/√2. Its distance from empty after the prefix map is

    |u|/(|A| |A+Bu|) ≥ (√2−1)/H_m.

Meanwhile E_N²≤2/[(t+1)t], with t≥3 t_m, so E_N H_m≤1/√6<√2−1. The bound follows from (t_m+1)²≤t_m(3t_m+1) for t_m≥1. At m=N−1 only one extra sheet is possible, and maximizing the denominator product still gives E_N. Thus the stopping rule also remains optimal.

Every schedule with strengths chosen independently from {5/7,99/100} was checked by exact Gaussian integer enumeration through N=8 for known length (510 schedules), and N=7 for all lengths together (254 schedules). All predicted squared distances matched the closest-pair sweep.

## Arbitrary phases and irregular gaps

Let δ be the distance of the round-trip phase angle φ to π times the integers, 0≤δ≤π/2. For uniform h and gap, **uniform first-sign separation holds exactly when h≥cos(δ/2)**. Thus a quarter turn modulo π uniquely minimizes the critical strength. This optimizes the onset of the sign rule. Optimal finite-length resolution is a different objective.

For necessity, a uniform repeated cell with determinant one has absolute trace 2|cos(φ/2)|/√(1−h²). Replacing z by −z gives the corresponding sine, and is equivalent to alternating signs since negating an entire suffix negates its reflection. Below threshold one trace is strictly less than 2. Its powers return arbitrarily close to identity as before. Opposite first signs therefore have no positive uniform separation.

For sufficiency take α=δ/2>0, and allow calibrated phases φ_j with distance at least 2α from π times the integers and strengths h_j≥cos α. The transverse Stokes vector is 2r/(1+|r|²) as a complex number. After each sheet its real part in the signed direction is at least c=cos α. Indeed, before mixing the gap rotates the next suffix vector, whose angle is within α of the real axis modulo π and length ≤1. Consequently its real component has absolute value ≤c. For an empty suffix it is zero. Mixing yields signed real component at least (S−Cc)/(C−Sc)≥c because S/C≥2c/(1+c²). This gives the induction and the same sign-decoding margin. Also T≥C_min=(1+c²)/(1−c²) on all nonempty suffixes since CT−Sc√(T²−1)≥C for T≥C_min. The first sheet alone has T=C.

### Closest-pair reduction without periodicity

For N fixed, only compare the two final signs behind each prefix. For lengths 0..N compare each length-(N−1) prefix to its two one-sheet extensions. These reductions remain exact under the preceding irregular-gap assumptions. The maximizing prefix need no longer be period four. The following argument gives the reduction without requiring an envelope optimizer.

For any prefix in physical order compute the reversed stack by successive prepending, with the appropriate gap rotation before each appended sheet in physical order. Its T equals that of the original by transposition. Before the final sheet denote its rotated coordinates by T,X,Y where X is the real component in unnormalized Stokes units. The last-pair distance remains 2S/√((T+C)²+S²Y²). The nearer truncation distance squared for this prefix is 2(C−1)/[(T+1)(CT+S|X|+1)], less than half the squared pair distance by the same comparison as above.

Fix an arbitrary common prefix m≤N−2 with value T_m. Continue to N−2 choosing each sign to make T grow by at least C_j. Choose the penultimate sign to maximize |Y| after the last gap. The difference between the two possible Y values has magnitude 2 S_{N−1} T_{N−2} |sin φ_{N−1}|, since before the rotation only the real coordinate changes with sign. Thus

    |Y| ≥ T_m · 2c sin(2α)/(1−c²) ≥ √8 T_m.

This constructs a last-sheet pair of half-distance ≤1/(√8 T_m), smaller than the transformed boundary margin 2 tan(π/16)/T_m, which used only the cone. No earlier disagreement with both suffixes nonempty can attain the minimum. For an earlier stop choose instead the growth-maximizing penultimate sign, obtaining T≥3T_m. Its available truncation distance is ≤√(2/[(T+1)T]), and multiplying by (T_m+1)/2 gives ≤1/√6. The early-stop lower bound √2−1 in those units still applies. Thus all earlier stops are excluded as well. The sign decoder and stopping test remain optimal given the radius. Finding that radius by the stated prefix search can take exponentially many cases.

Seed 104 selects 70 schedules through length eight. Strengths are 9/10,11/12,99/100 and z=g/conj(g) with g from 1+i,2+i,1+2i,3−2i. Each schedule satisfies the common bound since c≤2/√5. Independent all-pair sweeps verified both reductions.

### Phase scan

For h=3/4 and z=(30+ki)/(30−ki), 0≤k≤30, the maximizing grid indices for lengths 2..10 were 5,3,24,30,25,30,26,30,26 (largest index on ties). At length ten k=26 raises squared minimum distance by a factor between 1.137110 and 1.137111 relative to z=i. This grid includes phases outside the cone regime. The parity pattern at lengths 4..10 motivates studying the optimum over continuous phase.

## Continuous phase design solved for ten mirrors

For ten equal sheets with amplitude h=4/5 and known length, the optimal common round-trip phase maximizes the minimum distance over all 1,024 sign words. Up to conjugation and alternating-sign symmetry its unique optimum is

    0.127690372850092035918564930801 < |cos φ| < 0.127690372850092035918564930802.

There the squared minimum distance lies in [0.0000000000005876421337837104565784023161, 0.0000000000005876421337837104565784023162]. Relative to z=i the squared gain lies in [1.11141176556460807755,1.11141176556460807756]. Thus the phase minimizing the sign threshold need not maximize noise tolerance.

### Global certificate

Let x=cos φ in [0,1], using the symmetries above. For a nine-sign prefix w let P_w(x) be the product of squared magnitudes of the two upper-left transfer entries obtained by appending + or −. Use integer sheets [[5,4s],[4s,5]] and gap diag(1,z). For polynomials A,B of the current top row, each append updates them to (5A+4szB,4sA+5zB). To evaluate |A|² as a polynomial, multiply the lag-j autocorrelation by 2 cos(jφ) for j>0 and add the zero-lag term. The last-split squared distance is 40²·9^18/P_w from the column determinant. At any phase the minimum over all pairs is bounded above by this constant divided by max P_w. Equality holds in the sign regime x≤7/25 by the irregular-gap theorem.

The two active prefixes are A=`+--++--++` and B=`++---++--`. Their polynomials cross once on [127,128]/1000. There P_A strictly decreases and P_B strictly increases. At the crossing the other 254 polynomials are strictly smaller. On the complement it suffices to exhibit one polynomial above the crossing value per interval. The witnesses are A on [0,127]/1000, `++--+++--` on [128,346]/1000 and `+++++++++` on [346,1000]/1000. This certifies global optimality even outside the sign regime.

All sign assertions use positive coefficients after substituting x=(l+rt)/(d(1+t)) and clearing denominators for t≥0. This includes endpoints via constant and leading coefficients. The first check failed when it asked for A to dominate every inactive prefix on the entire coarse bracket. It suffices at the crossing, isolated to a width of 10^(−11). An initial exterior test also failed at a shared endpoint by using a strict comparison against that endpoint itself. The corrected bound uses the left edge of the narrow bracket. Finally 160 bisections and 160-trit interval evaluation give the displayed bounds.

## Packing-rate recovery with a rational taper

**A single complex reading at m+4 fractional bits per component recovers every sign word of every length from zero through N, where m=ceil(N/2).** One fixed sequence of sheet magnitudes works for every N. This design attains the disk-packing exponent for the full nonlinear transfer law. It changes the earlier design constraints by allowing the mirrors to become progressively weaker. Magnitudes, reference plane and gap phases are calibrated. The required dynamic range in sheet magnitudes grows as 2^m. These are mathematical design predictions, with explicitly bounded complex measurement error.

Use z=i. At positions 2k and 2k+1, starting from zero, choose

    t_k = 2^(−k)/10,     h_k = t_k/(1−16 t_k²).

Thus the first two pairs have strengths 5/42 and 5/96. In the single-scattering approximation the two signs of each pair encode binary digits on orthogonal axes. The cubic excess h_k−t_k reserves space for internal reflections. The encoder remains the actual lossless sheet model, with suffixes related by

    r_j = (x_j h + i r_{j+1})/(1+i x_j h r_{j+1}),    r_length=0.

**Uniform margin lemma.** Every nonempty suffix satisfies x_j Re r_j ≥ g=2^(−m)/5. To see this let h=h_k at its first sheet. Each later pair's strength is at most half that of the previous pair. For any suffix, |r| is at most the sum of its strengths by disk addition (the maximum for a fixed next modulus s is (h+s)/(1+hs)). Hence every |r|≤4h_0=10/21.

Compare r_{j+1} to the sum of its single reflections with successive powers of i. At a sheet of strength f the exact defect from the linear recurrence is −i x f r_next r_current. In a complete pair the two defects are bounded respectively by 12f³ and 6f³ using tail sums 4f,3f,2f. For the suffix starting just after j, even if a second sheet at strength h remains, total defect is at most

    6h³ + 18h³ Σ_{l≥1} 8^(−l) = (60/7)h³.

Only every other term of that linear sum contributes to the imaginary component, so |Im r_{j+1}|≤Σ_{l=k+1}^{m−1}h_l+(60/7)h³. The geometric t terms leave margin t_{m−1}=g, while e_k=h_k−t_k=16 t_k³/(1−16t_k²) decreases by at least a factor of eight per pair. Therefore

    h−|Im r_{j+1}| ≥ g+(6/7)e_k−(60/7)h³ ≥ g,

since 96(1−16 t_k²)²≥60. Finally Re[(h+v)/(1+hv)]≥(h+Re v)/(1+h Re v) for |v|<1 (subtract to obtain a nonnegative multiple of (Im v)²). Apply at v=i x_j r_{j+1}. Monotonicity in Re v gives the asserted margin.

**Separation and decoding.** A shared prefix is a disk automorphism F. For any u,v in the disk,

    |F(u)−F(v)|/|u−v| = √[(1−|F(u)|²)(1−|F(v)|²)/((1−|u|²)(1−|v|²))].

This follows by cancellation in the determinant-one formula. Distinct equal-length readings are separated by at least 2g(1−(10/21)²), and arbitrary lengths by at least g(1−(10/21)²). At a first disagreement compare opposite signed real parts or a nonempty suffix with zero.

Given total complex error ≤2^(−m)/16, invert each identified prefix on the noisy reading. The true and noisy full readings have modulus ≤10/21+1/32<3/5. By the identity the current suffix error is at most (25/16)·2^(−m)/16 < g/2. Stop at modulus below g/2, otherwise read the real sign and apply the inverse. Rounding components to nearest multiples of 2^(−m−4) has complex error at most √2·2^(−m−5). Other sources of error must fit in the stated total. There are at most N inverse steps.

**Optimal exponent.** Any 2^N complex readings in the unit disk with minimum separation d admit disjoint open radius d/2 disks inside radius 1+d/2, forcing d≤2/(2^(N/2)−1). Also a grid with b fractional bits in the containing square has at most (2^(b+1)+1)² points, so exact discrimination takes b≥log₂(2^(N/2)−1)−1. The construction attains the optimum scaling within a constant number of bits, even allowing unknown length.

Exhaustive even lengths 2–12 gave 2^n times minimum squared separation from 0.220287… down to 0.132739… . The exact forward experiment then rounded both components and decoded lengths N,N−1,N/2,0 for N=20,100,256,512. For example with N=20 the two integers (2086,−2029) divided by 16384 recover the 20 signs x_j=(−1)^popcount(j). Changing the second integer to −2032 recovers its 19-sheet prefix. The 512 case used 260 fractional bits per component. The calculation uses Gaussian integers for forward and inverse maps, exact Fraction rounding and 96-trit displays.

## Two binary terms suffice per strength

A second design uses a known length cap N, m=ceil(N/2), D=2^(m+3). Both **programmed magnitudes and measured components** use only m+3 fractional bits. At pair k use

    h_k = 2^(−k−3) + 2^(−3k−5) · 1{3k+5≤m+3}.

Keep z=i and allow any length through N. Round each measured component to nearest 1/D. Before peeling, test whether the original measurement is within √2/(2D) of the current prefix-only prediction. If so stop. Otherwise peel by real sign. Thus at N=512 259 fractional bits per measured component suffice.

### Guard and rounding proof

Write t=2^(−k−3). Where retained, the correction is 16t³. The excess over all later corrections is at least (96/7)t³. The remaining same-pair sheet has strength at most 5t/4, and the sum beyond it is at most 17t/8 since the next strength is at most 17t/32. Thus its defect contributes at most (5/4)(17/8)(27/8)t³. All later pairs contribute at most (18/7)(17/16)³t³ by the preceding tail calculation. The excess after paying both is at least (23871/14336)t³. If the correction is omitted then all subsequent corrections vanish and t³≤2^(−m)/256. The earlier defect bound costs at most (60/7)t³. In either case the signed real margin is at least

    g = (1/4−60/(7·256)) 2^(−m) = (97/448) 2^(−m).

All full readings have modulus <0.41. For a short exact check, bound the tail starting at k=4 by R=2(2^(−6)+1/(28·8⁴)) from summing the untruncated strengths. Its normalized Stokes coordinates are bounded by ((1+R²)/(1−R²),2R/(1−R²),2R/(1−R²)). Apply the positive envelope twice per pair for k=3,2,1,0 in that order with both terms retained. Missing terminal sheets can be included for this bound by starting their suffix at zero reflection (the identity gaps preserve zero). The resulting (t_envelope−1)/(t_envelope+1) is below 0.41² by exact integer comparison. For a missing sheet, the zero state is componentwise dominated by the envelope at that step.

Now (1−0.41²)g>√2/D. Thus prefix-only and any continuation have disjoint measurement neighborhoods. The noisy full reading has modulus <0.46, and inverse-prefix error is at most √2/[2D(1−0.46²)]<g. All nonterminal signs are therefore correct.

At each N=1..11 the decoder covered all 2^(N+1)−1 words including empty. Bit-count parity tests also passed at 64,128,256,512. At N=64 the integer pair (5823135865,−5549346057) on grid 2^(−35) recovers the entire word.

### Why a correction matters

With paired strengths 2^(−k)/10 alone, take x_0=+1, x_{2k}=(−1)^(k+1) for k≥1, x_{2k+1}=(−1)^k u_{k mod 8}, u=(−,+,+,+,+,+,+,+). At length 16 the true real reflection lies in [−0.000039206521,−0.000039206520]. The real-sign decoder would take the wrong first sign. This is a sign error. The calculation does not identify a second stack with the same reading. The 256-pattern search also recorded lengths 24,32,40.

## Trading precision for frequencies

**512 signs from 32 complex readings at 18 fractional bits per component.** Assume a nondispersive model with equal gaps and calibrated frequency-independent sheet magnitudes. Use all M round-trip phases z satisfying z^M=i. Let m=ceil(N/(2M)). For block k of 2M consecutive sheets, starting at zero, use

    t=2^(−k)/(32M),     h=t+256 M²t³.

Read each complex reflection on a component grid of spacing 1/D, D=32M·2^m, with nearest rounding. The decoder recovers every word of length ≤N. Equivalently b=m+ceil(log₂ M)+5 fractional bits suffice on a binary grid. For fixed M the leading bit cost N/(2M) is necessary by counting at most (2^(b+1)+1)^(2M) possible grid outputs.

### Why the echoes do not spoil the frequency average

Use polynomials with complex coefficients reduced modulo z^M−i. Evaluation at the M chosen phases identifies this ring with vectors of readings. Multiplication by z rotates the coefficients with a factor i at wraparound, so the coefficient one-norm is submultiplicative and the infinity norm of a product is at most either factor's one-norm times the other's infinity norm. The mean of the M evaluations gives the constant coefficient.

The suffix recursion r_j=(x_j h+z r_next)/(1+x_j h z r_next) is now a ring identity. For a suffix beginning in block k the sum S of remaining strengths is at most 5Mt≤5/32. Its coefficient one-norm is at most (9/8)S. Indeed for f followed by remaining sum s the inductive bound is (f+cs)/(1−cfs)≤c(f+s), c=9/8, since c²s(f+s)≤c−1. This also justifies inversion by geometric series in the ring.

Let U be the maximum coefficient infinity norm over this suffix and all later suffixes. For any such suffix its linear single-reflection sum has coefficient infinity norm ≤4h≤5t because each block places at most two terms at each coefficient. The exact defect at each step is −x_j f z r_next r_j. After summing rotated defects, the infinity error is ≤cS²U. Thus U≤5t/(1−cS²) and the error is at most

    [5·(9/8)·25/(1−(9/8)·25/1024)] M² t³ < (6/7)·256 M² t³.

In the real part of the constant coefficient only offsets divisible by 2M contribute to the linear term. The signed leading term minus all later possible contributions is at least 2^(−m)/(16M)+(6/7)·256 M²t³ by geometric summation. The full signed real mean is therefore at least 2/D. For empty suffix it is zero.

Each true reading has modulus ≤5/32. Rounding gives error ≤√2/(2D). The noisy readings stay inside radius 1/4, so the inverse-prefix disk identity gives suffix error ≤(16/15)√2/(2D)<1/D at each frequency. Stop when the absolute real mean is below 1/D, otherwise take its sign and peel at every frequency. This argument permits any M≥1. For odd N or incomplete blocks the unused terms only decrease the adverse tail bound.

### Explicit example and arithmetic

For M=2, N=32 choose the phases exp(iπ/4) and exp(5iπ/4). The readings (−141−341i)/16384 and (823−340i)/16384 yield the bit-count parity signs x_j=(−1)^popcount(j), j=0..31. The first sign is positive because their mean has real numerator 341, above 1. The 31-sheet truncation gives (−140−343i,821−339i)/16384.

For powers of two the calculation obtains phases by nested half-angle roots in 96-trit real and complex interval arithmetic. To avoid repeatedly rotating intervals, propagate y_j=z^j r_j in the input frame. With u=x_j h z^j the forward map is (y_next+u)/(1+conj(u)y_next), and the inverse replaces u by −u. Each grid rounding is checked at both enclosure endpoints and every sign or stop is forced by an interval inequality. All 15 tests passed at M=2,4,8,16,32 with N=16M and actual lengths N,N−1,N/2. The model uses calibrated readings. Finite bandwidth, dispersion and fabrication variation would require their own error budgets.

## More than two states, including transparent sites

Allow a known grid of N positions and q≥2 signed amplitudes per site. Let L=ceil(√(q−1)), m=ceil(N/(2M)). In block k set

    t=q^(−k)/(32ML),    h=t+256(q−1)M²t³,
    sheet reflection = d h/(q−1),    d∈{1−q,3−q,…,q−1},
    D=64ML(q−1)q^(m−1).

Use the same M phases. Round to component spacing ≤1/D. At each step choose the nearest candidate amplitude to the real frequency mean and peel it. For odd q this recovers empty sites (d=0) inside the stack. A trailing empty site cannot be distinguished from an absent terminal slot, so the target is the padded array.

Here h≤5t/4. All coefficient norm and defect estimates above still apply because successive blocks decay at least by halves. The linear contribution of all later blocks to the real mean is at most Σ_{l>k} h_l. Its distance from the nearest decision boundary is at least

    h/(q−1) − Σ_{l>k} h_l ≥ 2/D + [1−(q−1)/(q³−1)]·256 M² t³.

The bracket is ≥6/7. Hence after multiple reflections the margin is still ≥2/D. The same inverse error argument gives correct decoding. Grid counting requires at least N log₂(q)/(2M)−O(1) fractional bits for fixed M,q, so the leading precision rate is attained.

Seed 116, 100 trits, q=3,4,5,9,16, M=2,8,32, N=16M. All 15 cases had forced rounding and unambiguous decisions. At N=512 the respective bit counts per component were 25,28,31,38,45.

## Joint fabrication and measurement tolerance

For the preceding multifrequency designs include independent deterministic errors. At each frequency let ε_j bound the absolute error in the signed sheet amplitude at zero-based position j, and η_j the absolute accumulated round-trip phase error there in radians. Let W=Σ(ε_j+h_j η_j) using the block maximum h_j. Let ν bound additive complex measurement noise before nearest rounding. A sufficient condition is

    (4/3) W + ν ≤ 1/(5D).

Indeed in the input frame each parameter u_j changes by at most ε_j+h_j η_j using unit-circle chord length. The sum of magnitudes in any hybrid of actual and ideal parameters is at most 5/32+W<1/5. All partial reflections then lie within radius 1/5. For F_u(y)=(u+y)/(1+conj(u)y), subtracting the two fractions gives

    |F_u(y)−F_v(y)| ≤ (1+3/25)/(1−1/25)² · |u−v|.

Any earlier prefix magnifies this by at most 25/24 from the disk identity. The product is below 4/3. Telescope one sheet at a time. Including rounding and inverse-prefix propagation gives suffix error at most (16/15)(1/5+√2/2)/D<1/D, sufficient even for termination. This models lossless amplitude and phase errors. Absorption and unmodeled modes are outside the calculation.

At N=512, M=32 binary, D=262144, the joint choice ε_j=2^(−31), per-gap round-trip phase error ≤2^(−26) radians (η_j=j·2^(−26)), ν=0 uses 38073051475/51539607552 of the pre-rounding error budget. The bounds are sufficient, with no statistical independence assumption.

## Recovering the stack with power detectors

Raw intensity loses global sign. With two calibrated reference settings, **64 scalar power readings rounded to 21 fractional bits recover every binary stack up to length 512** using the preceding 32-frequency taper. The ternary 512-slot design uses 28 bits per power. This assumes ideal lossless reference settings and the preceding weak-stack model. It is a measurement design with simulated readings.

At each frequency measure I_a=|(r+a)/(1+conj(a)r)|² for a=1/2 and i/2. A known half-amplitude reflector plus a switchable phase before the unknown stack realizes these power laws (a global output phase has no effect). Known reference layers also appear in [Retrieval of phase information in neutron reflectometry](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.52.10831). Here the small-reflection bound selects a quadratic branch directly.

Define V=2(Re r, Im r)/(1−|r|²), T=√(1+|V|²), and w_j=(3/4)(1+I_j)/(1−I_j). Direct substitution gives w=V+kT(1,1), k=5/4. Set b=k(w_1+w_2), c=1+|w|², A=2k²−1. Recover

    T=(b−√(b²−Ac))/A,   V=w−kT(1,1),   r=(V_1+iV_2)/(1+T).

### Exact branch limit

On the disk |r|≤ρ the two powers are jointly injective exactly for ρ≤(5−√17)/(2√2). In V coordinates the component perpendicular to (1,1) is unchanged. At fixed perpendicular component v, the parallel component maps by u↦u+√2 k √(1+u²+v²). Its derivative is nonnegative until the disk includes a point with −u/T>1/(√2 k). The most negative normalized projection is −2ρ/(1+ρ²). At equality the derivative vanishes only at a boundary point and injectivity persists. Beyond equality the diameter v=0 straddles a strict minimum, producing equal powers on opposite sides. The increasing branch has A T−b=−T−k(V_1+V_2)<0 in the interior and hence uses the smaller root.

### Three extra fractional bits suffice

Use B=ceil(log₂ D)+3 fractional bits for each power. Component error is at most 1/(16D), D≥64. For |r|≤5/32, true and rounded powers are below 0.4 by disk addition. Thus each transform I↦(3/4)(1+I)/(1−I) has derivative below 9/2. The Euclidean w error is <0.4/D. Since |V|<0.321, the radius 1.1/D ball around V lies inside |V|<0.35. There the fixed-point map V↦w_measured−k√(1+|V|²)(1,1) has Lipschitz constant below 0.62 and maps the ball into itself by 0.4+0.62·1.1<1.1. Its fixed point uses the same smaller root. The radial map V↦V/(1+√(1+|V|²)) has operator derivative norm ≤1/2, giving complex error ≤0.55/D. This fits the peeling budget.

Seed 519, 112 trits, M=2,8,32 with N=16M. Full binary, one-short binary and full ternary arrays all decoded. Every detector rounding, inverse square root and decision used outward intervals. This test includes rounding at the detector and no additional fabrication error.

## Missing and corrupted frequencies

**Any 31 of 32 frequencies can recover 496 signs at 20 fractional bits per component.** The construction reserves transparent sites or equivalently increases selected gap lengths. More generally choose 1≤K≤M. Place symbol j (zero-based) at physical position

    p_j=M floor(j/K)+(j mod K).

Each group of M sites has K active places and M−K transparent places. Work in the input frame so the linear suffix occupies only coefficient indices 0..K−1 modulo z^M−i, regardless of the amount already peeled. Nonlinear echoes can occupy all indices.

Let F be the unnormalized M by M matrix F_{lj}=z_l^j over the chosen M roots of i. For each K-row subset J, let P_J be the inverse of its first K columns restricted to J. This inverse exists by Vandermonde. Choose an integer B≥1 bounding both maximum absolute row sums of P_J and P_J F[J,:] for every J. This is finite and depends only on M,K. The first norm controls measurement error, the second controls nonlinear coefficient leakage. For a simple universal bound when M≥2 take B=ceil(MK (M/2)^(K−1)) because each Lagrange basis numerator has coefficient sum ≤2^(K−1), with denominator magnitude ≥(4/M)^(K−1) by the minimum root separation. For full observations B=1.

Use m=ceil(N/(2K)), L=ceil(√B), and in logical block k of 2K symbols set

    t=2^(−k)/(32ML),   h=t+256 B M² t³,   D=32MLB·2^m.

Round components to nearest 1/D or finer. Apply P_J to surviving input-frame suffix readings, choose coefficient j mod K, rotate back by i^(−floor(j/K)), and inspect the real part. Stop below B/D in absolute value, otherwise use the sign and peel.

The multifrequency defect estimate carries over because rotations by powers of z are isometries of the coefficient norms, every block has at most two first-order contributions per residue, and 2K≤2M. Thus the earlier defect bound multiplied by B fits inside (6/7)·256B M²t³. The projected linear term has signed real margin at least 2B/D plus this guard. The surviving suffix measurement errors contribute less than B/D after projection, so any K readings suffice.

With e arbitrary missing readings and at most f arbitrary incorrect complex readings among the rest, choose K=M−e−2f≥1. Decode each K-subset (discard invalid branches), then retain a candidate whose forward predictions agree with all but f available readings within the component error limits. The true word occurs because at least K readings are clean. Any two accepted words agree with the observations on at least K common tones and hence coincide by the preceding decoder. Conversely arbitrary correction needs distinct words to differ on at least e+2f+1 tones, since otherwise erasing e disagreements and splitting the remainder can create an ambiguous received array. Therefore every K-coordinate projection must distinguish all words, forcing at least N/(2K)−O(1) fractional bits. For fixed M,e,f this leading coefficient is attained. Subset enumeration can be expensive for large error budgets.

### One missing tone has a simple decoder

Take K=M−1, B=2. If tone l is absent, the recovered coefficient j is the complete inverse Fourier coefficient j minus z_l^(M−1−j) times coefficient M−1. The absent sample has zero combined weight. Thus both required row sums are at most 2. The same formulas apply to the actual nonlinear readings with the leakage bound above.

At 100 trits all single erasures were tested for M=4,8,16,32 with N=16(M−1) and length N or N−1. The calculation shares the correctly decoded prefix across all erasure cases after checking every branch forces the same decision. Although it computes two full sums for efficiency, cancellation makes the erased input algebraically irrelevant. At M=32 this yielded 496 or 495 signs from any 31 tones on a 20-fractional-bit grid. The general arbitrary-corruption statement follows by the intersection argument.

### The precision price of a fixed number of lost or corrupted optical readings

Take r=e+2f≥1 fixed and K=M−r. The sharp row-sum formula in *Extremal Fourier Sampling and the Placement of Additional Measurements* gives the following joint bound for the two projection norms. With j=floor((K−1)/2), use

    B⋆ = 1 + Σ_{b=0}^{r−1} ∏_{0≤a<r, a≠b} sin((K+a−j)π/M)/sin(|a−b|π/M).

Put B=ceil(B⋆) and L=ceil(√B). The decoder above uses D=32MLB·2^ceil(N/(2K)). As M grows, B⋆−1∼(2M/π)^(r−1)/(r−1)! by replacing each denominator sine with its argument and summing the reciprocal factorials. Thus ceil(log₂ D)=ceil(N/(2K))+(3r−1)log₂(M)/2+O_r(1), with B⋆=2 at r=1. This is the explicit overhead of the construction. The counting argument fixes the leading message term. The smallest possible overhead for growing arrays remains open.

## Choosing a readout

Transmission coincidences persist under changes of frequency because the polynomials themselves agree. The signed-path identity explains a second family of coincidences for a different measurement. The coherent setting uses the right-boundary amplitude pair (1,1) and recovers both transfer entries arithmetically. One-sided recovery instead uses the reflected ratio. For strong sheets its limiting error is half the minimum reflection separation. For calibrated weak layers, the cubic guard and the number of available tones determine the precision requirement. These distinctions specify which conclusions remain valid when only powers, one incident wave or a subset of frequencies is accessible.
