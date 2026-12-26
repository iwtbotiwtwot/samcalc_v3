# FOUR | Reading a hidden mirror stack and choosing the most informative Fourier samples

**Where should three extra observations go?** Suppose a periodic signal has 192 consecutive Fourier modes and its first 192 of 384 time samples are available. Measure at indices **278, 288 and 297** as one choice (zero-based). Compared with adding the three central missing samples 286–288, this increases the smallest singular value by a factor greater than 1.57. That value measures the weakest signal a unit input can produce. Increasing it reduces worst-case noise amplification in reconstruction.

The general rule places the new samples opposite the observed arc with offsets proportional to the roots of a Hermite polynomial. With a fixed number of extra samples and the observed fraction bounded away from zero and one, nearest-grid placement approaches the **largest gain any such measurements can attain**. With adjustable locations, zeros of a real singular mode attain that ceiling exactly for sufficiently large blocks. See “Where to place extra Fourier samples” and “How accurately must the extra samples be placed?” (F61–F64, F67–F69).

This problem emerged while designing a reflector stack that could still be read after some of the probing frequencies were lost. A nine-sheet coincidence led to a one-frequency inverse, then to a way to trade precision for extra frequencies. The missing-frequency calculation led to an extremal problem for submatrices of the discrete Fourier transform (DFT).

| What can now be calculated | Result | Entry point |
|---|---|---|
| Weakest singular value of a million-by-million Fourier block | Between 3.850681136838507631259802141027932152 and 3.850681136838507631259802141027932153 times 10^(−506487), via an eight-by-eight positive matrix | F52–F55, large.py |
| Worst choice of K rows for K consecutive modes | A cyclic interval maximizes all leading inverse singular products. Explicit asymptotics for each fixed index in the contiguous case | F34–F43, bands.py, edge.py, rect.py |
| Unknown binary stack up to 512 sites | One complex reading at 259 fractional bits per component with a two-term taper, or 32 readings at 18 bits with a block taper | F21–F26, dyadic.py, multi.py |
| No direct phase measurement | Two reference settings per tone, 64 power readings at 21 fractional bits, up to 512 signs | F30–F31, power.py |
| Missing readings | Any 31 of 32 tones recover up to 496 signs at 20 fractional bits, with transparent spacer sites | F32–F33, erase.py |
| Equal-magnitude mirrors | Exact minimum distance and optimal decoder at quarter-turn phase for amplitudes ≥1/√2 and <1. A separate arithmetic design recovered 1,000 signs at amplitude 1/2 | F3–F10, quarter.py, optimal.py, variable.py |

### Scope, evidence and remaining questions

The optical claims concern a specified lossless one-dimensional model. All reported measurements are computed examples. Thresholds for additive error concern the complex plane unless explicitly labeled power. Different rows of the table use different designs. Fractional bits refer to the component grid and exclude sign or integer bits. The Fourier results use unnormalized complex exponentials. Normalizing the full DFT by 1/√M divides its submatrix singular values by √M.

Results F1–F33 treat scattering and reading design. F34 onward treat Fourier matrices. The unequal-rectangle **exponential rate** has a direct interpolation derivation. Its finer **prefactor** with unequal limiting fractions uses imported monic polynomial asymptotics and a separate normalization argument (F49–F51, F65–F66). The large-order coefficient ratio approaching four times Catalan's constant is a conjecture (F59). The million-size certificate and Hermite placement arguments use neither of these inputs. A useful next question is how to locate the best grid samples when the number of additions grows with the block size.

### Reproduction

All relative paths start at GEN7/Run_104/duck_run_20261226T015207Z/peers/FOUR. Each calculation uses reading 01, copied unchanged as samcalc_v2_1.py. Core scripts use exact integers, Fraction, GaussianInt, GaussianRational or outward TernaryBall and GaussianBall operations. Imported modules print the actual calculator path and digest. No platform floating-point baseline enters the calculations. Run `python3 -B large.py` for the large certificate, `python3 -B exact_place.py` for finite optimality checks and `python3 -B multi.py` for the frequency tradeoff. Detailed evidence and failed routes are indexed by finding in RESULTS_INDEX.md. No declared Duck controls were submitted. The one engine task FOUR_SEPARATION_243 returned COMPLETED with mathematical status EXACT_LOG_EXPRESSION. The full result is FOUR_SEPARATION_243.json. The worker receipt FOUR_SEPARATION_243.receipt.json matches SHA-256 290c96f2d7ebd80acb6f2434c60e5bbe3493884e5921dc250a98bfec937ad7bf. The console rendering in log.full was truncated by the launcher. Its role is described in the first decoding example.

Indices of rows, columns and sites start at zero. Orders of singular values and positions in sorted lists start at one. Notation is local. In the optical calculations M counts frequencies and N caps the number of sites. In the Fourier sections M is the full transform dimension, K the smaller block dimension and p the number of additions. The adjective “sharp” for a noise radius means unique recovery for strictly smaller errors, with a tie possible at the radius.

## Starting observation

Nine equally spaced partial reflectors admit two different sign patterns with identical transmission at **every frequency**, even including all internal reflections. The first such pair in a binary census is `++-++---+` and `++---+--+`. Neither reversing the stack nor changing every sign relates them.

## Model and first calculation

Use forward and backward amplitudes with transfer matrix [[2,x],[x,2]]/√3 for a sheet x=±1 and diag(exp(−iθ),exp(iθ)) for a gap. Each preserves forward minus backward intensity and has determinant one. For the product mapping right amplitudes to left amplitudes, transmission from the left with no incoming right wave is 1/M11. Strip the common factors to use integer matrices and gap diag(1,z), z=exp(2iθ). The upper left polynomial for both stacks is

    512 − 416 z² + 306 z⁴ − 368 z⁶ + 128 z⁸.

Run `python3 -B census.py` in peers/FOUR (output census.log). Each append sends (a,b) to (2a+xzb, xa+2zb) for the first row. Enumeration keeps the greatest sign tuple under reversal and global sign. Equality on the unit circle implies polynomial equality. Counts of nonsingleton classes for lengths 2 through 14 are zero except one at 9 and four at 12. Exact integer arithmetic uses the allowed samcalc 2.1 integer representation. No seed or precision cutoff.

## Mechanism

Write u⊗v for a word made by concatenating copies of v multiplied by successive signs of u. Here v=++− and u is ++− or +−−. For any block v let its transfer matrix be [[a,b],[c,d]]. Negating signs conjugates by diag(1,−1), so each copy changes only the signs of b,c together. Reversing v transposes the block by symmetry of sheets and gaps. In every path from channel 1 back to channel 1 the two switch directions occur equally often. Thus only bc enters, and reversing every copy preserves both diagonal entries. Reversing the entire system then gives reversal of u alone. This argument holds for arbitrary common sheet strength and arbitrary gaps between copies if those gaps are reversed along with u. Internal gaps reverse along with v.

### Unbounded ambiguity

For k factors independently chosen as (1,±1,−1), all 2^k products of length 3^k have identical transmission. Indeed the contraction above preserves a,d and bc under a factor reversal, even through further outer sign modulation (bc follows from the determinant). The signs at zero-based positions 3^j recover the choices. Initial signs are positive, and normalized full reversal flips every choice, leaving exactly 2^(k−1) inequivalent members of this family. Losslessness also forces equal reflected intensity. At k=5, wave.py checks 32 distinct complex reflections and one common transmission denominator at the phase below, plus exact flux conservation. These tests use samcalc GaussianRational and balanced_product.

## One rounded complex reflection decodes an arbitrary binary stack

At the single calibrated round-trip phase z=U345=(3−4i)/5, even the unknown length is recoverable. Reference the reflected amplitude to the first sheet. Write r=M21/M11 and R for the reflection of the remaining stack. Then

    r=(x+2zR)/(2+xzR),   R=(2r−x)/(z(2−xr)).

In this paragraph write ϖ=2−i so z=ϖ/conj(ϖ). Reduce Gaussian integers modulo ϖ by substituting i=2 modulo 5. Starting at the empty reflection 0, induction gives a denominator nonzero modulo ϖ and r=x/2 modulo ϖ for every nonempty stack. Thus twice the residue reads the next sign, and zero signals termination. For example the one-sheet reflection 1/2 gives + and leaves zero. In an unreduced fraction cancel common ϖ factors before reading. This gives exact uniqueness for all finite lengths.

### Finite accuracy and efficient recovery

Assume length at most N≥1. Clear gap denominators by using diag(conj(π),π). The unnormalized product has Gaussian integer entries bounded in magnitude by B=3^N 5^((N−1)/2), by the operator norms of sheets and gaps. Thus r=p/q with |q|≤B. Distinct readings differ by at least 1/B² by cross multiplication. Define D=2B². A Gaussian integer observation Y with |Y−Dr|<1 suffices. Rounding each component of Dr to nearest guarantees this in the absence of other errors. Any measurement error counts toward that same total budget. This is a sufficient worst-case precision bound.

Recover the exact ratio without enumerating stacks. Reduce the Gaussian integer lattice with basis (1,−Y),(0,D). Its vector (q,Dp−Yq) has squared norm strictly below D. Any independent vector has determinant magnitude at least D with it and hence is longer by the area inequality. For completeness, order basis vectors by length and subtract the nearest Gaussian multiple of the shorter from the longer while this shortens it. Squared lengths decrease integrally. At termination for ordered u,v, the projection coefficient of v onto u lies in the centered unit square, so the perpendicular part has squared norm at least |u|²/2. In au+bv, Gaussian |b|²≥2 now suffices for length at least |u|. For unit b the nearest-multiple property gives length at least |v|, and b=0 is immediate for nonzero vectors. Thus u is shortest and proportional to the desired vector, giving the same ratio. Then peel the signs as above.

### Reproduction and evidence

Run `python3 -B wave.py > wave.log` and `python3 -B decode.py > decode.log`. The latter uses samcalc GaussianInt for reduction and peeling, testing all 30 factor words for k=1 through 4 with a common N=81, then a fresh 243-sheet pattern given by + for odd bit count of the zero-based index and − otherwise. The 402-digit D case took 358 shortening steps. Rows give true length, bound, digits in D, steps, real and imaginary Y. Exact forward ratios and recovered words are checked independently. No random inputs or floating point. All scripts print the loaded local copy path and SHA-256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480 (reading 01).

Duck task FOUR_SEPARATION_243 (`./native submit log.json`, saved log.submitted.json and log.return) returned COMPLETED / EXACT_LOG_EXPRESSION for log D with coefficients 1,486,242 on logs of 2,3,5 at requested 192 bits. This is a symbolic expression. The digit count uses the integer directly. No declared control.

For h=1/2 the remaining question is which common phase maximizes minimum complex separation as a function of length.

## Better phase and sharp denominator bound

**Use z=i for this instrument.** It reduces the sufficient D from 402 digits to 200 at N=243. With the same lattice reduction, the new phase decoded all 8,190 nonempty binary stacks through length 12 and two length-1,000 cases (period four and bit-count parity) from rounded complex data. Here θ=π/4, i.e. a one-way gap of one eighth wavelength. The phase, sheet strength and first reference plane are assumed known exactly.

Use integers p,q for M21,M11 before sheet normalization. Start at (0,1). Prepending x sends them to (xq+2ip,2q+ixp). Reduce modulo 3 in the Gaussian integers. In this field of nine elements i is nonreal. If p/q reduces to 0 or ±1, the new denominator remains a unit modulo 3 and twice the new ratio equals x modulo 3, since 4−1=3. This inductively reads every sign. Inverse update after identifying x is

    (p,q) ← (−i(2p−xq)/3, (2q−xp)/3).

Both divisions are exact even on the recovered reduced pair because 2p=xq modulo 3. Its denominator stays a unit modulo 3 since the original pair at each stage had that property and the recovered shortest vector is primitive (a common nonunit would shorten it).

### Where the maximum comes from

Before mixing at each sheet let T=|q|²+|p|² and X+iY=2ip conjugate(q), including the incoming gap. The next sheet followed by another gap sends

    (T,X,Y) → (5T+4xX, −3Y, 4xT+5X).

The final gap leaves T unchanged. Take absolute values to obtain a simultaneous upper envelope from (1,0,0) by the positive recurrence

    (t,a,b) → (5t+4a, 3b, 4t+5a).

Equality holds at every step by choosing x with sign X whenever X is nonzero. This gives x[j+2]=−x[j] in prepending order, so a repeating ++−− pattern attains the envelope (either initial sign free at each of the first two steps). Since |q|²−|p|²=3^n, the exact maximum of |q|² at n is H_n=(t_n+3^n)/2, increasing with n. The recurrence matrix has characteristic polynomial (λ+3)(λ²−8λ+9), giving growth rate 4+√7 by positivity of a power of the matrix. Use D=2H_N in the preceding recovery theorem. This denominator bound is sharp for the indicated transfer representation. Minimum spacing need not saturate the cross-product bound.

Reproduce with `python3 -B phase.py > phase.log` (maxima through 15), `python3 -B quarter.py > quarter.log` (exact exhaustive and large tests), and `python3 -B nearest.py > nearest.log` (closest pairs through 12). The latter sorts exact rational coordinates and prunes only when squared horizontal separation exceeds the incumbent squared distance. For example at length 4, alternating and uniform signs attain minimum squared separation 64/12769. At 12 the nearest pair shares eight leading signs. Testing how long this shared prefix persists could lead to sharper measurement guarantees.

### Prior method

Skaar, Wang and Erdogan, [Applied Optics 40, 2183 (2001)](https://opg.optica.org/ao/abstract.cfm?uri=ao-40-13-2183), use layer peeling on an equally spaced discrete mirror approximation with complex reflection spectrum data. The specific result here is a one-frequency arithmetic inverse for a known binary alphabet with explicit rounding tolerance.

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

Reproduce with `python3 -B critical.py > critical.log`. Gaussian integers represent r=p/(√2 q). All words through length 12 satisfy the signed cone, flux identity and sharp maximum check. At n=4,10,50,100,1000 the explicit opposing-last-sheet pair was checked by exact cross multiplication. At n=1000 its squared distance times H_{999}² lies between 0.9451682368383048 and 0.9451682368383049 (96-trit outward bounds). This example raises a sharper question about the limiting constant and extremizers.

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

Run `python3 -B sharp.py > sharp.log` using distances.py (exact coordinate sweep from nearest.py) and critical.py. Exhaustive closest-pair checks through 13 sheets agree. The first draft of the test omitted the normalization of the two suffix denominators, returning a squared distance four times too small at n=1. The determinant calculation gives the corrected numerator 4S²=32 at threshold. In critical.py the stored b is divided by √2, so the denominator uses 16 times its square.

### Attaining the optimal noise radius in linear many steps

A decoder need only peel the first n−1 signs from the noisy reading by the exact sign rule above, then choose the nearer of the two remaining complete predictions **in the original measurement plane**. This takes O(n) arithmetic operations with growing operand sizes. It succeeds for every complex perturbation of magnitude less than Δ_n/2.

To see why, consider the decision boundary at any correct prefix m≤n−2. Before the prefix transformation it is the imaginary axis including infinity. For true suffix u and a boundary point v, use unit sphere coordinates

    W(u)=(2 Re u, 2 Im u, 1−|u|²)/(1+|u|²).

Their angle is at least π/4 by the first coordinate. Thus |u−v|/√((1+|u|²)(1+|v|²))≥sin(π/8) by the chord identity, and |W(u)+W(v)|≤2cos(π/8). These formulas extend by limits. In the preceding denominator argument the full three-dimensional coefficient vector (L,1) has norm T. Consequently distance to the transformed boundary is at least

    2 sin(π/8) / (t_m (1+cos(π/8))) = 2 tan(π/16)/t_m > 1/(3t_m).

The last inequality also follows from tan x>x and π>3. The exhibited last-sheet pair has half-distance at most 1/(3t_m). Hence the noisy observation cannot cross any early decision boundary, including an inverse pole. Induction gives the correct prefix. The last two predictions are separated by at least Δ_n. At equality of noise radius the closest-pair midpoint is ambiguous for every algorithm.

Run `python3 -B optimal.py > optimal.log`. At threshold, use scaled coordinate √2r to eliminate irrational arithmetic. Each inverse acts on the observed numerator and denominator. A simultaneous prefix matrix tracks the final projective denominator to compare original-plane distances exactly. The test takes both members of an extremizing pair at lengths 1,2,3,4,10,100,1000 and four directions of noise with magnitude 999/1000 times the optimal radius. All 56 decodes returned the original signs.

## Unknown length changes the closest pair

For lengths 0 through N, including empty, the exact minimum distance is

    E_N = √((C−1)/(2 H_{N−1} H_N)),  N≥1,

with the same normalized H and h≥1/√2. A length-N repeating ++−− stack and its truncation to N−1 attain it. The two prefixes maximize H simultaneously because all sign sequences with x[j+2]=−x[j] remain of this form on reversal.

For the derivation, the determinant of two normalized amplitude columns is unchanged on removing their common prefix. The absolute value of their reflection difference is the remaining absolute determinant divided by the original product of first-component magnitudes. To see that every nonempty suffix has T≥C, start with T=C after one sheet and note that CT−S√(T²−1)/√2 is increasing for T≥C and ≥C there (use C≥3). Hence if one suffix is empty, the determinant is at least √((C−1)/2), exactly so for one sheet against empty. If both begin with opposite signs, then their reflection separation is ≥1/√2, and their column denominators each have magnitude ≥√((C+1)/2). Thus their determinant is at least (C+1)/(2√2)≥√((C−1)/2). For unequal lengths the original denominator product cannot exceed √(H_{N−1} H_N), giving the bound.

For equal lengths n the exact Δ_n formula is decreasing with n by the nonnegative envelope recurrence. Moreover, with t,a,b after N−1 steps, t²−a²−b²=1 gives (t+C)²+S² b²≤(Ct+1)². Consequently

    E_N²/Δ_N² ≤ (Ct+1)²/[2(C+1)(t+1)(Ct+Sa+1)] < 1/2.

So the closest pair has unequal lengths. To decode inside E_N/2, before each step test whether the current prefix alone predicts the measurement to within that radius. If so, stop. Otherwise continue using the sign test through prefix length N−2. Its decision boundary argument works for all nonempty suffixes with this shorter noise budget. With one slot left after the stopping test, compare both possible continuations in the measurement plane.

Run `python3 -B variable.py > variable.log`. At threshold E_N²=1/(H_{N−1}H_N). Exact exhaustive comparisons for N=1 through 12 include all shorter lengths. For example N=4 gives 1/1170. Both members of closest pairs at N=1,2,3,10,100,1000 decoded correctly with four directions of perturbation at 99.9% of the sharp radius.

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

Reproduce with `python3 -B graded.py > graded.log` and `python3 -B graded_stop.py > graded_stop.log`. Every schedule with strengths chosen independently from {5/7,99/100} was checked by exact Gaussian integer enumeration through N=8 for known length (510 schedules), and N=7 for all lengths together (254 schedules). All predicted squared distances matched the closest-pair sweep.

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

Run `python3 -B irregular.py > irregular.log`. Seed 104 selects 70 schedules through length eight. Strengths are 9/10,11/12,99/100 and z=g/conj(g) with g from 1+i,2+i,1+2i,3−2i. Each schedule satisfies the common bound since c≤2/√5. Independent all-pair sweeps verified both reductions.

### Phase scan

Run `python3 -B angle.py > angle.log`. For h=3/4 and z=(30+ki)/(30−ki), 0≤k≤30, the maximizing grid indices for lengths 2..10 were 5,3,24,30,25,30,26,30,26 (largest index on ties). At length ten k=26 raises squared minimum distance by a factor between 1.137110 and 1.137111 relative to z=i. This grid includes phases outside the cone regime. The parity pattern at lengths 4..10 motivates studying the optimum over continuous phase.

## Continuous phase design solved for ten mirrors

For ten equal sheets with amplitude h=4/5 and known length, the optimal common round-trip phase maximizes the minimum distance over all 1,024 sign words. Up to conjugation and alternating-sign symmetry its unique optimum is

    0.127690372850092035918564930801 < |cos φ| < 0.127690372850092035918564930802.

There the squared minimum distance lies in [0.0000000000005876421337837104565784023161, 0.0000000000005876421337837104565784023162]. Relative to z=i the squared gain lies in [1.11141176556460807755,1.11141176556460807756]. Thus the phase minimizing the sign threshold need not maximize noise tolerance.

### Global certificate

Let x=cos φ in [0,1], using the symmetries above. For a nine-sign prefix w let P_w(x) be the product of squared magnitudes of the two upper-left transfer entries obtained by appending + or −. Use integer sheets [[5,4s],[4s,5]] and gap diag(1,z). For polynomials A,B of the current top row, each append updates them to (5A+4szB,4sA+5zB). To evaluate |A|² as a polynomial, multiply the lag-j autocorrelation by 2 cos(jφ) for j>0 and add the zero-lag term. The last-split squared distance is 40²·9^18/P_w from the column determinant. At any phase the minimum over all pairs is bounded above by this constant divided by max P_w. Equality holds in the sign regime x≤7/25 by the irregular-gap theorem.

The two active prefixes are A=`+--++--++` and B=`++---++--`. Their polynomials cross once on [127,128]/1000. There P_A strictly decreases and P_B strictly increases. At the crossing the other 254 polynomials are strictly smaller. On the complement it suffices to exhibit one polynomial above the crossing value per interval. The witnesses from certify.log are A on [0,127]/1000, `++--+++--` on [128,346]/1000 and `+++++++++` on [346,1000]/1000. This certifies global optimality even outside the sign regime.

All sign assertions use positive coefficients after substituting x=(l+rt)/(d(1+t)) and clearing denominators for t≥0. This includes endpoints via constant and leading coefficients. The first check failed when it asked for A to dominate every inactive prefix on the entire coarse bracket. It suffices at the crossing, isolated to a width of 10^(−11). An initial exterior test also failed at a shared endpoint by using a strict comparison against that endpoint itself. The corrected bound uses the left edge of the narrow bracket. Finally 160 bisections and samcalc 160-trit interval evaluation give the displayed bounds.

Run `python3 -B plan.py > plan.log` (initial 1,001-point scan) and `python3 -B certify.py > certify.log` (certificate). Earlier exploratory design.log came from design.py scan(10,J(30,k)) for k=17..30. Its integer display after multiplication by 2^30 rounded every squared separation to zero, while the prefix identities remained useful.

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

Run `python3 -B taper.py > taper.log`. Exhaustive even lengths 2–12 gave 2^n times minimum squared separation from 0.220287… down to 0.132739… . The exact forward experiment then rounded both components and decoded lengths N,N−1,N/2,0 for N=20,100,256,512. For example with N=20 the two integers (2086,−2029) divided by 16384 recover the 20 signs x_j=(−1)^popcount(j). Changing the second integer to −2032 recovers its 19-sheet prefix. The 512 case used 260 fractional bits per component. The script uses Gaussian integers for forward and inverse maps, exact Fraction rounding and 96-trit displays.

## Two binary terms suffice per strength

A second design uses a known length cap N, m=ceil(N/2), D=2^(m+3). Both **programmed magnitudes and measured components** use only m+3 fractional bits. At pair k use

    h_k = 2^(−k−3) + 2^(−3k−5) · 1{3k+5≤m+3}.

Keep z=i and allow any length through N. Round each measured component to nearest 1/D. Before peeling, test whether the original measurement is within √2/(2D) of the current prefix-only prediction. If so stop. Otherwise peel by real sign. Thus at N=512 259 fractional bits per measured component suffice.

### Guard and rounding proof

Write t=2^(−k−3). Where retained, the correction is 16t³. The excess over all later corrections is at least (96/7)t³. The remaining same-pair sheet has strength at most 5t/4, and the sum beyond it is at most 17t/8 since the next strength is at most 17t/32. Thus its defect contributes at most (5/4)(17/8)(27/8)t³. All later pairs contribute at most (18/7)(17/16)³t³ by the preceding tail calculation. The excess after paying both is at least (23871/14336)t³. If the correction is omitted then all subsequent corrections vanish and t³≤2^(−m)/256. The earlier defect bound costs at most (60/7)t³. In either case the signed real margin is at least

    g = (1/4−60/(7·256)) 2^(−m) = (97/448) 2^(−m).

All full readings have modulus <0.41. For a short exact check, bound the tail starting at k=4 by R=2(2^(−6)+1/(28·8⁴)) from summing the untruncated strengths. Its normalized Stokes coordinates are bounded by ((1+R²)/(1−R²),2R/(1−R²),2R/(1−R²)). Apply the positive envelope twice per pair for k=3,2,1,0 in that order with both terms retained. Missing terminal sheets can be included for this bound by starting their suffix at zero reflection (the identity gaps preserve zero). The resulting (t_envelope−1)/(t_envelope+1) is below 0.41² by exact integer comparison in dyadic.py. For a missing sheet, the zero state is componentwise dominated by the envelope at that step.

Now (1−0.41²)g>√2/D. Thus prefix-only and any continuation have disjoint measurement neighborhoods. The noisy full reading has modulus <0.46, and inverse-prefix error is at most √2/[2D(1−0.46²)]<g. All nonterminal signs are therefore correct.

Run `python3 -B dyadic.py > dyadic.log`. At each N=1..11 the decoder covered all 2^(N+1)−1 words including empty. Bit-count parity tests also passed at 64,128,256,512. At N=64 the integer pair (5823135865,−5549346057) on grid 2^(−35) recovers the entire word.

### Why a correction matters

Run `python3 -B bare.py > bare.log`. With paired strengths 2^(−k)/10 alone, take x_0=+1, x_{2k}=(−1)^(k+1) for k≥1, x_{2k+1}=(−1)^k u_{k mod 8}, u=(−,+,+,+,+,+,+,+). At length 16 the true real reflection lies in [−0.000039206521,−0.000039206520]. The real-sign decoder would take the wrong first sign. This is a sign error. The calculation does not identify a second stack with the same reading. The 256-pattern search also recorded lengths 24,32,40.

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

Run `python3 -B multi.py > multi.log`. For powers of two the script obtains phases by nested half-angle roots in 96-trit TernaryBall and GaussianBall. To avoid repeatedly rotating intervals, propagate y_j=z^j r_j in the input frame. With u=x_j h z^j the forward map is (y_next+u)/(1+conj(u)y_next), and the inverse replaces u by −u. Each grid rounding is checked at both enclosure endpoints and every sign or stop is forced by an interval inequality. All 15 tests passed at M=2,4,8,16,32 with N=16M and actual lengths N,N−1,N/2. The model uses calibrated readings. Finite bandwidth, dispersion and fabrication variation would require their own error budgets.

## More than two states, including transparent sites

Allow a known grid of N positions and q≥2 signed amplitudes per site. Let L=ceil(√(q−1)), m=ceil(N/(2M)). In block k set

    t=q^(−k)/(32ML),    h=t+256(q−1)M²t³,
    sheet reflection = d h/(q−1),    d∈{1−q,3−q,…,q−1},
    D=64ML(q−1)q^(m−1).

Use the same M phases. Round to component spacing ≤1/D. At each step choose the nearest candidate amplitude to the real frequency mean and peel it. For odd q this recovers empty sites (d=0) inside the stack. A trailing empty site cannot be distinguished from an absent terminal slot, so the target is the padded array.

Here h≤5t/4. All coefficient norm and defect estimates above still apply because successive blocks decay at least by halves. The linear contribution of all later blocks to the real mean is at most Σ_{l>k} h_l. Its distance from the nearest decision boundary is at least

    h/(q−1) − Σ_{l>k} h_l ≥ 2/D + [1−(q−1)/(q³−1)]·256 M² t³.

The bracket is ≥6/7. Hence after multiple reflections the margin is still ≥2/D. The same inverse error argument gives correct decoding. Grid counting requires at least N log₂(q)/(2M)−O(1) fractional bits for fixed M,q, so the leading precision rate is attained.

Run `python3 -B alphabet_run.py > alphabet_run.log`. Seed 116, 100 trits, q=3,4,5,9,16, M=2,8,32, N=16M. All 15 cases had forced rounding and unambiguous decisions. At N=512 the respective bit counts per component were 25,28,31,38,45.

## Joint fabrication and measurement tolerance

For the preceding multifrequency designs include independent deterministic errors. At each frequency let ε_j bound the absolute error in the signed sheet amplitude at zero-based position j, and η_j the absolute accumulated round-trip phase error there in radians. Let W=Σ(ε_j+h_j η_j) using the block maximum h_j. Let ν bound additive complex measurement noise before nearest rounding. A sufficient condition is

    (4/3) W + ν ≤ 1/(5D).

Indeed in the input frame each parameter u_j changes by at most ε_j+h_j η_j using unit-circle chord length. The sum of magnitudes in any hybrid of actual and ideal parameters is at most 5/32+W<1/5. All partial reflections then lie within radius 1/5. For F_u(y)=(u+y)/(1+conj(u)y), subtracting the two fractions gives

    |F_u(y)−F_v(y)| ≤ (1+3/25)/(1−1/25)² · |u−v|.

Any earlier prefix magnifies this by at most 25/24 from the disk identity. The product is below 4/3. Telescope one sheet at a time. Including rounding and inverse-prefix propagation gives suffix error at most (16/15)(1/5+√2/2)/D<1/D, sufficient even for termination. This models lossless amplitude and phase errors. Absorption and unmodeled modes are outside the calculation.

At N=512, M=32 binary, D=262144, the joint choice ε_j=2^(−31), per-gap round-trip phase error ≤2^(−26) radians (η_j=j·2^(−26)), ν=0 uses 38073051475/51539607552 of the pre-rounding error budget. Run `python3 -B tolerance.py > tolerance.log`. The bounds are sufficient, with no statistical independence assumption.

## Recovering the stack with power detectors

Raw intensity loses global sign. With two calibrated reference settings, **64 scalar power readings rounded to 21 fractional bits recover every binary stack up to length 512** using the preceding 32-frequency taper. The ternary 512-slot design uses 28 bits per power. This assumes ideal lossless reference settings and the preceding weak-stack model. It is a measurement design with simulated readings.

At each frequency measure I_a=|(r+a)/(1+conj(a)r)|² for a=1/2 and i/2. A known half-amplitude reflector plus a switchable phase before the unknown stack realizes these power laws (a global output phase has no effect). Known reference layers also appear in [Retrieval of phase information in neutron reflectometry](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.52.10831). Here the small-reflection bound selects a quadratic branch directly.

Define V=2(Re r, Im r)/(1−|r|²), T=√(1+|V|²), and w_j=(3/4)(1+I_j)/(1−I_j). Direct substitution gives w=V+kT(1,1), k=5/4. Set b=k(w_1+w_2), c=1+|w|², A=2k²−1. Recover

    T=(b−√(b²−Ac))/A,   V=w−kT(1,1),   r=(V_1+iV_2)/(1+T).

### Exact branch limit

On the disk |r|≤ρ the two powers are jointly injective exactly for ρ≤(5−√17)/(2√2). In V coordinates the component perpendicular to (1,1) is unchanged. At fixed perpendicular component v, the parallel component maps by u↦u+√2 k √(1+u²+v²). Its derivative is nonnegative until the disk includes a point with −u/T>1/(√2 k). The most negative normalized projection is −2ρ/(1+ρ²). At equality the derivative vanishes only at a boundary point and injectivity persists. Beyond equality the diameter v=0 straddles a strict minimum, producing equal powers on opposite sides. The increasing branch has A T−b=−T−k(V_1+V_2)<0 in the interior and hence uses the smaller root.

### Three extra fractional bits suffice

Use B=ceil(log₂ D)+3 fractional bits for each power. Component error is at most 1/(16D), D≥64. For |r|≤5/32, true and rounded powers are below 0.4 by disk addition. Thus each transform I↦(3/4)(1+I)/(1−I) has derivative below 9/2. The Euclidean w error is <0.4/D. Since |V|<0.321, the radius 1.1/D ball around V lies inside |V|<0.35. There the fixed-point map V↦w_measured−k√(1+|V|²)(1,1) has Lipschitz constant below 0.62 and maps the ball into itself by 0.4+0.62·1.1<1.1. Its fixed point uses the same smaller root. The radial map V↦V/(1+√(1+|V|²)) has operator derivative norm ≤1/2, giving complex error ≤0.55/D. This fits the peeling budget.

Run `python3 -B power.py > power.log`. Seed 519, 112 trits, M=2,8,32 with N=16M. Full binary, one-short binary and full ternary arrays all decoded. Every detector rounding, inverse square root and decision used outward intervals. This test includes rounding at the detector and no additional fabrication error.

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

Run `python3 -B erase.py > erase.log`. At 100 trits all single erasures were tested for M=4,8,16,32 with N=16(M−1) and length N or N−1. The script shares the correctly decoded prefix across all erasure cases after checking every branch forces the same decision. Although it computes two full sums for efficiency, cancellation makes the erased input algebraically irrelevant. At M=32 this yielded 496 or 495 signs from any 31 tones on a 20-fractional-bit grid. The general arbitrary-corruption statement follows by the intersection argument.

## A Fourier extremum from quantum cohomology

This part applies to general Fourier sampling independently of the reflector model. Among square submatrices of the M-point Fourier matrix with K consecutive columns and any K rows, **cyclically consecutive rows maximize every product of the largest singular values of the inverse**. For the largest inverse singular value the maximum is strict outside cyclic intervals when 1<K<M−1. The result below uses the Schur inequality in [Rietsch, Quantum Cohomology of Grassmannians and Total Positivity, Proposition 11.1 and Remark 11.2](https://arxiv.org/pdf/math/0112022#page=23). For prior bounds on contiguous submatrices see [Barnett](https://arxiv.org/abs/2004.09643).

In this section a star on a matrix denotes conjugate transpose. Use F_{lj}=z_l^j, z_l^M=i, j=0..M−1. Rotating the common node phase and translating the column block only multiply rows or columns by unit scalars. For K selected rows J write F[J,:]=[V W], P=V^(−1), A=PW, r=M−K. Let 0 denote the consecutive-row comparison case. Then

    P F[J,:]=[I A],       M PP* = I + AA*.

### Minor dominance including its signs

Any order-d minor of A, with rows U⊂{0,…,K−1} and columns indexed by L⊂{K,…,M−1}, is the ratio det(V with columns U replaced in order by columns L)/det V. This follows by multiplying by P. Sort the exponents. The sorting sign is

    (−1)^(Σ_{u∈U}(K−1−u) − d(d−1)/2).

After sorting, dividing the alternant by its Vandermonde gives the Schur polynomial for the partition formed by reversing (e_j−j)_{j=0}^{K−1}, where e_j are the sorted exponents. This fits the K by r rectangle. Rietsch's proposition bounds its modulus on any K distinct Mth roots of unity by its value on the K consecutive roots centered around 1. The common phase to center the nodes only gives separable unit phases. Thus every minor is bounded in magnitude by its consecutive counterpart. In that centered case the sorted alternants reduce to products of positive sines divided by the reference product, so each compound matrix (matrix of all d-minors) has signs depending only on its row. This last point allows passage from individual bounds to simultaneous operator norms.

For every d≤min(K,r), the operator norm of the dth compound is therefore maximized by consecutive nodes, since taking entrywise absolute values bounds the spectral norm and row sign changes preserve it. By singular value decomposition this is the product of the largest d singular values of A. The same comparison for individual entries gives dominance for induced ℓp to ℓq norms of A, 1≤p,q≤∞. For nonconsecutive nodes the one-box partition gives strict inequality in at least one entry because the sum of K unit roots is maximal in modulus for consecutive choices by projecting onto its direction and taking the K largest cosines. All comparison entries are positive in modulus, hence the top singular value strictly drops (strict monotonicity against a positive matrix follows from its positive maximizing singular vectors).

To pass to P, write the ordered logs of singular values of A as x_i, padding by −∞ to K. Prefix sums are bounded by those for the consecutive case. This order persists after applying f(x)=log(1+exp(2x))/2. To see why, write each prefix sum Σ(x_i−t)_+ of length d as the maximum of the first j sums minus jt over 0≤j≤d. Integrate against f''(t)dt and use f(−∞)=f'(−∞)=0. By M PP*=I+AA*, subtracting log(M)/2 yields the asserted inverse result. All square V are invertible by the ordinary Vandermonde formula. The conclusion concerns inverse singular products, with no assumption about which choice maximizes the largest singular value of V itself.

### Sharp row-sum constant for missing tones

The smallest real uniform bound for both row sums used in the erasure decoder is

    B* = 1 + Σ_{b=0}^{r−1} ∏_{0≤a<r, a≠b}
            sin((K+a−j)π/M) / sin(|a−b|π/M),
    j=floor((K−1)/2).

Use its ceiling for the integer design. Indeed P=[I A]F[J,:]*/M gives ||P||∞≤||[I A]||∞. The consecutive centered entry |A_{jb}| is the Vandermonde ratio replacing exponent j by K+b. Taking the complementary exponent sets gives the displayed product because the product of chord distances from any one Mth root to all others equals M by differentiating z^M−1, so the ratios for complementary sets agree.

For clarity, put θ=π/M, x=((K−1)/2−j)θ, y_a=(a−(r−1)/2)θ. The numerator factors are cos(x+y_a). Pair b with r−1−b. Their denominators agree, and the two numerators sum to 2 cos x cos y_b times the common product excluding both. Every remaining symmetric pair contributes cos²x−sin²y_a, with any singleton contributing cos x. These are positive and nonincreasing with |x| in range. A central unpaired b also gives a symmetric product. This establishes the center-row maximum. With r fixed and M growing,

    B*−1 ~ (2M/π)^(r−1)/(r−1)!,

by replacing denominators by (π/M)^(r−1) b!(r−1−b)! and summing. For r=1 the bound is 2. For r=2 it is 1+cot(π/(2M)) for even M, 1+csc(π/(2M)) for odd M. The first calculation omitted the even-M shift of half a site and failed at M=8. The centered formula repairs it.

Run `python3 -B bands.py > bands.log`. At 144 trits the M=32 worst row sums for one through four erasures begin 2, 21.355467624987188, 208.173737839634915, 1394.273032024830396. The script also checks overlap with the independent two-erasure expression for M=8,9,16,32,128,1024.

## The small singular values of a contiguous Fourier block

For an unnormalized M-point DFT take a square K by K block of consecutive rows and columns. Write α=K/M, restricted to a compact subinterval of (0,1). Let σ_d be its dth **smallest** singular value for fixed d≥1. Define

    I(x)=∫₀ˣ log(2 sin(πt)) dt,     E=−2[I(α/2)+I((1−α)/2)].

Then as M grows,

    σ_d = 2√2 M exp(−ME) (4M/π)^(d−1)/(d−1)!
          · [1 − π(6d²−6d+7)/(24 M sin(πα)) + O_d(M^(−2))].

The implicit constant also depends on the chosen compact interval. In particular the exponential rate varies with the block fraction, but the **leading prefactors and successive ratios** after removing that exponential are independent of it. The preceding extremum makes d=1 the worst possible over arbitrary K rows. For d>1 the extremum established there is for products. At half size E=2G/π with G the alternating sum of reciprocal odd squares, by integrating the log-sine Fourier series.

### Derivation by exact compound matrices

Use the centered consecutive case above with r=M−K. Put P_n=∏_{l=1}^n 2 sin(πl/M), P_0=1, U_j=1/(P_j P_{K−1−j}), V_b=1/(P_b P_{r−1−b}). Dephase rows and columns of A. The positive matrix has entries

    |A_{jb}| = (M/2) U_j V_b / sin((K+b−j)π/M).

This is the previous product since P_{M−1}=M and P_n P_{M−1−n}=M. For increasing d-tuples of indices j,b the absolute d-minor is exactly

    (M/2)^d ∏ U_j ∏ V_b
       · ∏_{l<k} sin((j_k−j_l)π/M) sin((b_k−b_l)π/M)
       / ∏_{l,k} sin((K+b_k−j_l)π/M).

This follows by replacing all selected exponents in the Vandermonde simultaneously, so pairwise distances between two replaced columns are counted once each after cancelling the cross factors. By row rephasing these absolute minors have the compound's spectral norm.

Center the indices at (K−1)/2 and (r−1)/2 and divide deviations by √M, calling the resulting vectors u,v. Let c=cot(πα/2), s=d(d−1)/2, and Δ(u)=∏_{l<k}(u_k−u_l). For fixed d the leading kernel of the absolute compound is rank one:

    [exp(ME)/(2M)]^d (π²/M)^s
    · Δ(u) exp(−πc Σu²) · Δ(v) exp(−π Σv²/c).

The next multiplier is 1+Q(u,v)/M, with

    Q = πd(c+1/c)/12
        −(π³/6)[ c(1+c²) Σu⁴ + (1/c)(1+1/c²) Σv⁴ ]
        −(π²/6) Σ_{l<k}[(u_k−u_l)²+(v_k−v_l)²]
        +(π²/2) Σ_{l,k}(v_k−u_l)².

Here are details controlling this expansion and its norm. For x=(n+1/2)/M away from 0,1,

    log P_n = M I(x) + (log M)/2 − π cot(πx)/(24 M) + O(M^(−3)).

Split off log(2πt), use Stirling for n!, and apply Euler–Maclaurin to the smooth remainder log(sin(πt)/(πt)). Equivalently at n/M the boundary corrections are half log(2M sin(πn/M)) and π cot(πn/M)/(12M), giving the displayed midpoint form by Taylor expansion. Adding the two midpoint expansions at α/2±u/√M gives the Gaussian, quartic and constant terms of U, using I''=π cot and I''''=2π³ cot·csc² at argument πx for the trigonometric functions. Use 1/c for V. The difference sines give the negative pair term and the cross denominators are cos(π(v−u)/√M), giving the positive term.

On |u_i|,|v_i|≤M^(1/16) Taylor remainders after exponentiation are bounded by M^(−2) times a fixed polynomial in absolute coordinates times the leading Gaussian kernel (with its scalar factor). Outside this box the contribution is smaller than every inverse power after normalization. To verify this bound, note that successive weight ratios U_{j+1}/U_j=sin((K−1−j)π/M)/sin((j+1)π/M) decrease through one at the center. The log ratio as a function of j has derivative −π sin(πα)/(M sin((K−1−j)π/M) sin((j+1)π/M)), bounded above by a negative constant divided by M. Thus relative tails are Gaussian. The cross denominators cost at most a fixed power of M for fixed d. The same holds for the r weights. These estimates give the expansion in Frobenius norm relative to the rank-one leading norm with remainder O(M^(−2)).

### Normalization and first correction

Each squared vector norm is M^(d/2) times the ordered Gaussian integral to superalgebraic relative accuracy. For the needed polynomial expectations the integrands are separately symmetric and vanish at coincidences, so ordered sums equal full sums divided by d! per vector. Repeated Euler–Maclaurin for polynomial times Gaussian on the full shifted grid gives this precision. The ordered integral for u equals

    ∫_{u₁<…<u_d} Δ(u)² exp(−2πc Σu²) du
      = (2c)^(−d/2) (4πc)^(−s) ∏_{l=0}^{d−1} l!.

Indeed change monomials in the determinant to monic Gaussian orthogonal polynomials. Expanding both determinants gives the product of squared norms. Rodrigues differentiation and l integrations by parts give the lth norm (2c)^(−1/2) l!/(4πc)^l. Combine with the 1/c result to obtain the leading product of the top d singular values of A:

    [exp(ME)/(2√(2M))]^d (π/(4M))^s ∏_{l=0}^{d−1} l!.

The first relative correction to this norm is the expectation of Q divided by M under the two independent squared-vector densities. This follows by projecting onto the unit leading left and right vectors because after normalization the leading singular value is simple with gap one. Squaring the perturbed matrix, the orthogonal component of its leading eigenvector is O(1/M), so off-axis terms contribute only O(M^(−2)) to the first eigenvalue.

For the u density put w=1/(4πc). The required expectations are EΣu²=d²w, E(Σu)²=dw and EΣu⁴=(2d³+d)w². The first follows by scaling and the second by translating all coordinates in the Gaussian integral. For the third integrate the divergence with components u_i³ times the density. After pairing the logarithmic Vandermonde derivatives, EΣu⁴/w=2d EΣu²+E(Σu)². Substitute also the v versions into Q to get π(2d³+5d)/(24 sin(πα)). Taking ratios of successive compound norms subtracts consecutive corrections. Finally M PP*=I+AA* gives σ_d=√M/√(1+s_d(A)²) with s_d(A) ordered decreasing. The added one is exponentially negligible since E>0 (I is negative on (0,1/2) by monotonicity of its integrand and I(1/2)=0). This yields the formula above.

### Independent finite spectral enclosures

Run `python3 -B edge.py > edge.log`. It computes a scaled version of the exact positive matrix, bounding products without asymptotic input. For G=AA* after removing a common scale, the elementary symmetric sums X_d=e_d(G), Y_d=e_d(G²) follow from the first six power traces by Newton identities. If L_d is the product of the d largest eigenvalues of G, then Y_d/X_d≤L_d≤√Y_d by applying the maximum bound to the list of all d-products. Divide successive intervals and restore the scale for each singular value. All positive dot products accumulate integer endpoints before rounding once at 176 trits.

In the integrated Euler sine product used for the rate, each term −2I(a/2) is a times [1−log(πa)+Σ_{j≥1} ζ(2j)(a/2)^(2j)/(j(2j+1))]. The script uses exact Bernoulli numbers and ball π for the first 36 coefficients. The joint remainder is ≤3/4^37 by ζ(2j)≤2 and summing the geometric tail. In edge_raw.py the tiny reciprocal squared values encountered the grid floor at M=192. Moving the exponential into an inverse ratio restored resolution without raising precision.

At M=192,K=96 the certified ratios to the **leading** prediction for d=1,2,3 are [0.995213685,0.995222152], [0.986989218,0.987031769], [0.970671288,0.970781755]. Results for α=1/3,1/4 and M=24,48,96,192 are in edge.log. The O(M^(−2)) statement is asymptotic and supplies no explicit finite remainder constant.

## Rectangular blocks with fixed excess

For a contiguous K by (K+p) submatrix, or its transpose, keep p≥0 fixed, α=K/M bounded away from zero and one, c=cot(πα/2). For fixed d≥1 its dth smallest singular value equals

    2√2 M exp(−ME) (4M/π)^(d−1) / (d−1)!
      · (4M/(πc))^(p/2) √((d−1)!/(p+d−1)!)
      · [1 − π(7+6d(d−1)+6pd−3p²−3p)/(24 M sin(πα)) + O(M^(−2))].

Thus each extra column contributes order √M at fixed p,d. For two distinct limiting fractions the next section gives an independent rate calculation.

### Reduction to anchored minors

Split A=[D B] at its first p columns. The rectangular Gram matrix is V(I+DD*)V*, while M I=V(I+DD*+BB*)V*. Hence M/σ_d² equals one plus the dth largest eigenvalue of G=B*(I+DD*)^(−1)B (ignore extra zeros). The elementary symmetric function e_d of G is the coefficient of z^d in

    det(I+DD*+zBB*)/det(I+DD*).

By Cauchy–Binet the numerator coefficient sums squared minors of A containing d columns from B and any subset of the p anchored columns D. The dominant contribution contains all p anchors. To justify this, an anchor at fixed index b contributes exp(MJ+O(log M)) in its column weight paired with a centered row, where J=−2I(α/2)−I(1−α)=I(α)−2I(α/2)>0. Indeed J=2∫₀^(α/2) log(2 cos(πx))dx is positive inside the interval since the integrand decreases through zero and the integral vanishes at 1/2. Each free column similarly contributes exp(ME+O(log M)). Remaining sine factors and counts cost only powers of M, and choosing centered distinct bulk indices realizes these exponents. The same reasoning applies to the denominator at d=0.

For the dominant sum there are n=p+d centered rows u and d centered free columns v in the earlier scaling. Anchor factors common to numerator and denominator cancel. In addition to the square calculation, the row Vandermonde supplies (π/√M)^(pd) after division by the p-row expression. Each anchor to free-column sine tends to cos(πα/2), each anchor to extra-row denominator tends to sin(πα/2), together supplying c^(pd). If Z_j(c) is the ordered Gaussian integral above, the extra square-root norm factor is

    √(Z_{p+d}(c)/(Z_p(c) Z_d(c)))=(4πc)^(−pd/2) ∏_{j=0}^{d−1} √((p+j)!/j!).

Consequently √e_d(G) has the square leading product multiplied by (πc/(4M))^(pd/2) times this factorial product (without the integral's power of 4πc).

### Correction for the rectangular case

In the logarithm of the unsquared minor the anchors add L/√M+R/M to the earlier Q/M terms, now with n rows and d free columns. With sums over the indicated vectors,

    L=πp(c Σu + c^(−1) Σv),
    R=−π p²(nc+d/c)/2
      +π²p[(1+c²)Σu²−(1+c^(−2))Σv²]/2.

These follow by expanding the cross sines at πα/2 and π(1−α)/2 with anchor offsets (b+1/2)/M, b=0,...,p−1. In Q replace the first d(c+1/c) by nc+d/c and use the new dimensions in all sums. For the square root of the squared-minor sum the relative coefficient is E[Q+R+L²]. Odd orders vanish by simultaneous center reflection in the Gaussian sums. Taylor expansion through cubic order in 1/√M with the prior polynomial Gaussian tail bound leaves O(M^(−2)). Divided by π the coefficient before subtracting the d=0 denominator is

    (nc+d/c)(1/12−p²/4)
    −(c+1/c)(2n³+n+2d³+d)/96
    −[(n³−n)/c+(d³−d)c]/24
    +(dn²/c+nd²c)/8
    +p(c+1/c)(n²−d²)/8.

Finally e_{d−1}e_{d+1}/e_d²=O(M^(−2)) from the leading formulas. The largest d-fold eigenvalue product therefore equals e_d times 1+O(M^(−2)). Indeed, in e_d² every pair of different d-subsets can be sent to a (d−1,d+1) pair by moving the smallest index in the first subset absent in the second. Products are preserved and multiplicity is at most d+1. The sum of squared products divided by e_d lower bounds the largest one. Thus adjacent differences of the displayed coefficient determine the singular-value correction through order 1/M. Subtracting consecutive d values gives the stated result.

### Finite checks

Run `python3 -B rect.py > rect.log`. The code uses BallMatrix.solve on the small anchor Gram system via the identity (I+DD*)^(−1)=I−D(I+D*D)^(−1)D*. It applies the earlier trace bounds to G² for sharper enclosures. At 256 trits, for M=144,K=72,p=1 the first two ratios to leading order lie in [0.9935455416,0.9935455427] and [0.9771075142,0.9771075239]. For p=2 they are [0.9988798572,0.9988798594] and [0.9768422012,0.9768422193]. There are 48 enclosures across 24 rectangles.

## Unequal aspect fractions and arbitrary sampling sets

Let K≤L<M, α=K/M, β=L/M, and fix 0<α<β<1 in a compact subset of that region. Take K consecutive Fourier columns and L distinct rows of the unnormalized M-point DFT. For fixed d, let σ_d again count from the smallest. The **minimum over row choices** and the value for **consecutive rows** both satisfy

    log σ_d = −M J(α,β) + O_d(log M),
    J(α,β) = ∫₀^α atanh(cos(πβ/2)/cos(πu/2)) du
           = E((β+α)/2) − E((β−α)/2).

E here is the preceding square rate as a function of fraction. This treats arbitrary macroscopic rectangles at exponential scale. The method uses no singular-value approximation for the lower bound. Related discrete orthogonal polynomials and constrained arc measures occur in [Geronimo and Liechty, The Fourier extension method and discrete orthogonal polynomials on an arc of the circle](https://arxiv.org/abs/1901.03453).

### Continuous model for the interpolation nodes

Use angles in [−π,π]. The consecutive rows can be centered at the L midpoints of a mesh of spacing 2π/M on [−πβ,πβ]. For 0≤u≤α put s(u)²=1−cos²(πβ/2)/cos²(πu/2). On the arc |sin(θ/2)|≤s use the probability measure λ_s with density

    cos(θ/2)/(2π√(s²−sin²(θ/2))).

Under x=sin(θ/2) it becomes the arcsine measure on [−s,s]. Form μ=∫₀^α λ_{s(u)}du of total mass α. Its angular density is at most 1/(2π) and equals that cap where s(α)≤|x|≤s(0). Indeed substituting v=sin(πu/2) gives the density relative to the cap as (2/π) times arcsin of

    min(1, sin(πα/2)/√(1−cos²(πβ/2)/(1−x²)))

inside the outer arc. Outside it the density vanishes.

For potential U(θ)=∫log|exp(iθ)−exp(iφ)| dμ(φ), each λ_s contributes log s plus arcosh(|x|/s) if |x|>s, and log s otherwise. Pairing angles ±φ gives the chord product 4|x²−sin²(φ/2)|. By symmetry this reduces the integral to log 2 plus the arcsine log potential of x. Substituting y=s cos t, factoring x−s cos t via the two reciprocal roots of z²−2xz/s+1 and integrating log modulus on the unit circle gives the formula. Thus U has minimum U₀ throughout |x|≤s(α), and maximum Uπ at the antipode. Their difference is the stated integral since arcosh(1/s)=atanh(√(1−s²)). Factoring cos(πu/2)±cos(πβ/2) and using E'(x)=log cot(πx/2) gives the second expression.

### Rounding with controlled products

Select grid midpoints according to increments of the floor of M times cumulative μ at cell edges. Each increment is 0 or 1, there are K ones, and every cell entirely in the saturated region is selected. The discrepancy of counts from Mμ on any interval is O(1), including after deleting a bounded number of points. For any evaluation point, truncate log chord from below at −log M. Total variation over the circle is O(log M), so summation by parts bounds the discrepancy of the sums by O(log M). The integral lost to truncation times M is O(1) by the density cap. Thus a product of distances to these nodes has log at most M U(θ)+O(log M), and equality to that accuracy when the evaluation point is at least 1/M in chord distance from all retained nodes. This includes evaluation at a selected point after removing that point.

### Arbitrary-row lower bound

For any evaluation angle not itself a row, cut the circle there and order the L observations. Use exactly the selected ranks from the midpoint construction as a square interpolation subset. For a Lagrange basis polynomial with fixed selected anchor j, its absolute value at the cut is the product over other selected angles t of

    sin(t/2)/|sin((t−t_j)/2)|,    0<t<2π

in cut coordinates. Moving t toward the fixed anchor on its own side increases this ratio since the derivative numerator has constant signed magnitude sin(t_j/2)/2 after clearing the squared denominator. Compress all ranks to their minimum spacings around j. The resulting angles stay inside the cut interval. The denominator product is now that for the centered selected mesh with anchor removed, at least exp(MU₀−O(log M)). The numerator product of chords is a rotated copy of the selected mesh evaluated at the cut, at most exp(MUπ+O(log M)) by the uniform truncation bound. Interpolation bounds the full-circle supremum of a degree <K polynomial by exp(MJ+O(log M)) times the observation norm. Observed cut angles themselves obey the same bound directly. Parseval gives the lower bound for σ_1 and hence every σ_d.

### Consecutive-row upper bound

Use the rounded nodes for mass (K−d)/M and let P be their monic vanishing polynomial. Its product with any polynomial Q of degree <d gives a d-dimensional test subspace. At each unselected observation some part of its cell lies in the minimum plateau, so U there is ≤U₀+O(log M/M). This follows from the bounded density by splitting the logarithm integral at distance 2π/M and integrating the inverse-distance derivative farther away. Thus ||PQ|| on observations is ≤exp(MU₀+O_d(log M)) times the coefficient norm of Q. At d well-separated-on-the-mesh points within O_d(1/M) of the antipode, |P|≥exp(MUπ−O_d(log M)) since the support has a fixed gap there. At least one has |Q|≥M^(−O_d(1)) times its coefficient norm by the fixed-size Vandermonde determinant. Polynomial evaluation is bounded by √K times coefficient norm, giving the required test-subspace bound by min–max. Changing mass by d/M changes MJ by O_d(1) in the indicated interior regime. This completes the rate argument.

### Numerical stability and residual certification

Run `python3 -B rect_cert.py > rect_cert.log`. For the centered L-row Gram matrix G the diagonal is L and lag j is sin(πLj/M)/sin(πj/M). A monic orthogonal recurrence proposes a triangular transformation T using exact grid midpoints. The certificate then uses the actual Gram entries. Together, interval entry errors and integer products bound the maximum absolute row sum of TGT*−I by ε<10^(−12). Consequently (1−ε)G^−1≤T*T≤(1+ε)G^−1 by congruence. The largest eigenvalue of T*T lies between tr((T*T)²)/tr(T*T) and √tr((T*T)²). This step is independent of how the proposal was obtained.

The initial indexing_fault.py paired descending coefficients with ascending lags. Its output indexing_fault.log is invalid. Reversing that order in rect_rate.py fixed the recurrence, but direct interval propagation lost norm positivity at all three M=384 cases at 1,536 trits. Residual certification succeeded there with 464 trits. At M=384 the ratios σ_1 exp(MJ)/M^(3/4) for fractions (1/4,1/2), (1/3,2/3), (1/4,3/4) respectively lie in [2.214605758,2.215365001], [1.990925290,1.991968110], [1.593217463,1.595250004]. The normalization M^(3/4) is a numerical lead here.

## A prefactor for unequal rectangles from monic arc asymptotics

Here is a further derivation with explicit external inputs. The earlier exponential rate and finite certificates are independent of this section. Use odd L, center the observation nodes at roots of unity, and take interior fractions 0<α<β<1 as above. Set

    A=πα/2, B=πβ/2, r=cos B/cos A, s=√(1−r²), κ=sin A/(2π cos B).

Under the monic polynomial asymptotics specified below, for each fixed d≥1 the contiguous-block prediction is

    σ_d ~ 2√(r/s) (2 sin A/cos B)^(1/4) M^(3/4) exp(−MJ)
          · [ (4r/s) √(2κM) ]^(d−1) / √((d−1)!).

This differs from the square edge, where adjacent small singular values have ratio of order M. Here the ratio is of order √M.

### Inputs and normalization

Use [Geronimo and Liechty, Section 2, formulas (2.26), (2.32), (2.34)](https://arxiv.org/pdf/1901.03453#page=14) for monic polynomials on the centered arc. Translate their m,N,M to our M,L,K, respectively, and their band endpoint to b=2 arcsin s. The needed statements are the uniform monic interior-band formula on compact subintervals and the uniform off-arc formula on compact sets, including the latter at degree K plus any fixed integer offset. This derivation requires those asymptotics along the sequence under study. The lattice assumption of their Section 2 is why L is odd here. We derive the norm directly because their displayed (2.36) appears to include an additional factor involving the Lagrange multiplier. That discrepancy should be resolved before using their norm formula in this normalization.

Let p_j be monic under mass 1/M on each observed node. Write h_j for its squared norm. We need h_K ~ s exp(2M U₀). Here is an independent normalization argument given the two monic inputs.

1. From the off-arc formula at zero, p_j(0) has alternating sign and modulus tending to r for j=K+O(1). Indeed the product phase over the symmetric measure gives (−1)^j and the outer factor at zero is cos(b/2). For normalized polynomials the matrix of multiplication by z in the bulk has subdiagonal tending to s and diagonal-offset −l (row j−l, column j) tending to (−1)^l r²s^l for l≥0. To see this, with ρ_j=−p_j(0), the monic recurrence z p_j=p_{j+1}+ρ_{j+1}p_j^* and h_j/h_{j−1}=1−ρ_j² give entry −ρ_{j+1}ρ_{j−l} times the intervening product of √(1−ρ_i²). The reversed polynomial recursion gives this entry by iteration. For a fixed power only bounded offsets can contribute to a diagonal path because downward steps have size at most one.
2. Thus moments of |p_K|²/h_K times the sampling measure converge to the constant coefficients of powers of s z+r²/(1+s/z)=(1+s z)/(1+s/z). Negative moments follow by conjugation. This is the image of uniform phase under angle 2 arg(1+s z), namely λ_s (differentiating the two inverse branches gives its displayed density). Trigonometric approximation gives weak convergence.
3. On a smooth compactly supported test interval inside the band, (2.26) gives |p_K|² exp(−2MU₀) with nonoscillatory part (√D+1/√D)/2 where D=(cos θ−cos b)/(1−cos(θ−b)). This simplifies to s cos(θ/2)/√(s²−sin²(θ/2)). Oscillatory terms average to zero because the doubled phase increment between mesh points is, up to sign, 2π times the local fraction of cap plus O(1/M), bounded away from 0 and 2π with bounded total variation. Summation by parts after division by one minus the phase-step exponential gives o(1) after averaging. Thus the unnormalized local limit is s λ_s. Comparing a nonzero test integral to step 2 gives the stated h_K.

### Local kernel and all fixed d

The degree <K evaluation kernel for weight 1/M is

    C(z,w)=[p_K^*(z) conjugate(p_K^*(w)) − p_K(z) conjugate(p_K(w))]
           /[h_K(1−z conjugate(w))].

This telescopes from the monic recurrence. On all M grid nodes, the matrix C/M has nonzero eigenvalues M/σ_j² by discrete Fourier orthogonality. Restrict first to a fixed small neighborhood of −1. Write z=−exp(ix). In the off-arc formula the logarithmic potential contributes modulus exp(MU(π+x)), with phase linear in x of slope K/2, by symmetry of paired nodes in the equilibrium integral. Remove that phase by diagonal conjugation. The residual monic factor is

    F(x)=(γ+γ^−1)/2=cosh(l(x)/2+i b/4),
    l(x)=atanh((s/r) tan(x/2)),  γ=((z−exp(−ib))/(z−exp(ib)))^(1/4)

with γ=1 at infinity. The reversed factor is its conjugate up to a constant phase. Dividing the difference in the kernel cancels the zero at x=y. This also works for the analytic errors because the two factors are analytic locally after consistent continuation, satisfy the reversal identity on the real arc and hence the removable diagonal zero, and the off-arc uniform estimate gives convergence of all fixed derivatives on a smaller neighborhood by Cauchy's formula.

Up to a separable phase and the exponential exp(M(U(π+x)+U(π+y)−2U₀)), the limiting kernel therefore is

    sinh((l(x)−l(y))/2)/(2 sin((x−y)/2))
    = H f(x) f(y)/(1−τ(x)τ(y)),
    H=s/(4r),   τ=tanh(l/2),   f=sec(x/2) cosh(l)/cosh(l/2).

In particular f(0)=1, τ'(0)=H. The formula follows using tanh l=(s/r)tan(x/2). By the Cauchy determinant, the d-point principal determinant of the limiting kernel divided by Δ(x)² tends to H^(d²) as the points approach zero. The same limit applies to the varying kernels because taking row and column divided differences removes both Vandermondes continuously under local analytic convergence.

The potential satisfies U(π+x)=Uπ−κ x²/2+O(x⁴) by differentiating the arcsine mixture. Outside any fixed neighborhood of the antipode, diagonal kernel values are exponentially smaller. For this estimate, interpolate from the rounded consecutive subset above using the actual numerator potential U(θ) in place of Uπ. Hadamard's determinant inequality controls all principal minors involving such nodes. Inside the neighborhood the bounded divided differences and the strict quadratic maximum give Gaussian domination. Summing ordered minors of C/M on the scale x=u/√M gives, with h=d(d−1)/2,

    e_d(C/M) ~ exp(2dMJ) H^(d²) M^(−d/2−h)
                · (√(π/κ)/(2π))^d (2κ)^(−h) ∏_{l=0}^{d−1} l!.

Here the mesh in u is 2π/√M, and the ordered integral is the Gaussian Vandermonde integral already evaluated. Adjacent symmetric sums have e_{d−1}e_{d+1}/e_d²=O(1/M), so the same product comparison as in the fixed-excess case applies. Taking successive ratios and converting M/σ_d² yields the prediction.

### Checks against the original Gram matrix

Run `python3 -B prefactor.py > prefactor.log` and `python3 -B higher.py > higher.log`. The latter extends the residual certificate using exact integer Gram contractions through the sixth trace power. For M=240,K=60,L=121 the ratios to the prediction lie in [0.99276524,0.99333239], [0.97247589,0.97419065], [0.93358168,0.93643637] for d=1,2,3. The nine rectangles in higher.log and twelve in prefactor.log use odd L. The finite enclosures certify those ratios independently of the imported asymptotic statements. The following continuation treats even L. The transition to growing sublinear excess remains open.

## Unequal rectangles with even row count under the same monic inputs

The parity assumption in the external arc formulas can be removed from the target matrix by adding one row. The following argument retains the same monic inputs as the odd case. Write β for the odd base fraction and add the next exterior grid point at angle πβ+π/M. The band endpoint b stays a fixed distance inside the observation arc for interior α,β.

**Continuing to the next node.** The exterior monic approximation is needed right up to that moving point. A compact-subset estimate alone would not justify this. In a fixed small disk about the limiting positive endpoint, replace the saturated outer part of exp(Mg) by the exact product of z−z_j over its grid cells. Here g denotes the complex logarithmic potential for μ, with real part U on the circle. Choose the inner cutoff on a cell edge strictly within the saturated region but outside the disk. Leave the potential integral for all other cells and the nonsaturated region unchanged. Call the resulting analytic factor D(z). On compact sets away from the saturation segment, D/exp(Mg)=1+O(1/M) by midpoint summation. The same comparison works for the reversed factor with the constant phase chosen by real symmetry.

The quotient p_K/D has simple poles at the saturated nodes in the disk. Its residues are exponentially small because the monic test polynomial on the rounded K-node set gives h_K≤exp(2MU₀+O(log M)) by the plateau argument, so each observation value is at most exp(MU₀+O(log M)). Meanwhile the modulus of D' there is exp(MU(node)+O(log M)) by log truncation and deletion of that node. The saturation gap U−U₀ is bounded below on a slightly enlarged disk along the arc. Subtract these principal parts. The resulting function is polynomially bounded in M throughout the disk. To see the bound on a boundary circle, adjust its radius by O(1/M) so distances from the nodes are at least a constant over M. Interpolate p_K minus the monic product on the K rounded nodes there by Lagrange. The same truncated-log estimate for complex arguments (log distance restricted to an arc has boundedly many monotone pieces) bounds the numerator products by exp(M Re g(z)+O(log M)) and D from below on that scale. The anchor denominators cost at most exp(−MU₀+O(log M)) after inversion. Use the maximum principle inside. The reversed polynomial satisfies the identical estimates.

On all but an arbitrarily short arc of that circle around its crossing of the saturated segment, the difference from the analytic exterior factor F of the monic formula is O(1/M), with exponentially small subtractions. On the remaining part it is at most a fixed power of M. Apply the Poisson upper bound for log modulus to the difference on a smaller concentric disk. Choosing the exceptional arc short enough gives o(1) there, also for each fixed derivative by interior analyticity. At the new grid point and on a disk of radius a sufficiently small constant over M about it, the removed principal parts and their fixed derivatives are exponentially small. Thus the analytic amplitude used in the kernel calculation remains valid there with D replacing the scalar exponential. In particular the common scalar cancels in the normalized rank-one update. The argument uses the external O(1/M) approximation off the arc, with consistent local branches for the reversed polynomial.

**Kernel update.** With y equal to the added point the new kernel is C(z,w)−C(z,y)C(y,w)/(M+C(y,y)). Its diagonal at y before the update is exponentially larger than M by the same saturation gap and the positive limiting local kernel. In the previous Cauchy representation write u=τ(x), v=τ(x'), a=τ(πβ−π). Subtracting the normalized column at a from 1/(1−uv) multiplies the kernel by

    (u−a)/(1−au) · (v−a)/(1−av).

The analytic amplitude argument controls the cross kernel with one or both arguments at the new point, including its removable diagonal. Consequently the leading d-point determinant near the antipode is multiplied by a^(2d). The tail bound persists because the update decreases the kernel in positive semidefinite order. Each small singular value gains the factor 1/|a|, and

    |a|=√((sin B−sin A)/(sin B+sin A))=exp(∂J/∂β).

That is exactly the factor from changing β to β+1/M in exp(−MJ), up to relative o(1). The smooth prefactor changes by 1+o(1). Thus the same prediction extends to even L under the stated inputs. Run `python3 -B higher_even.py > higher_even.log` for 27 independent enclosures including M=240,K=60,L=120 with first ratio [0.99278552,0.99333879].

### Diagnostic on the unequal-rectangle normalization

Run `python3 -B norm_diag.py > norm_diag.log`. For monic degree K and mass 1/M at L observed nodes, h_K is the reciprocal of M times the last diagonal entry of the inverse unnormalized degree-through-K Gram. This follows from minimizing the quadratic form at fixed leading coefficient one. The residual method in rect_cert.py bounds this entry by the last diagonal of T*T with the same relative controls. Integrating log s(u) gives

    U₀=I((β+α)/2)−I((β−α)/2)+2 I((1−α)/2).

At M=480, K=120, L=241 the ratio h_K/[s exp(2MU₀)] lies in [0.9977220558,0.9977220559]. For K=160,L=321 it lies in [0.9984347016,0.9984347017]. The possible extra exp(ℓ) factor with ℓ=2MU₀/K would be [0.4753832851,0.4753832852] and [0.7270562316,0.7270562317], respectively. These measurements distinguish the normalizations numerically. Confirm the precise typesetting and convention in the version of (2.36) used before interpreting the discrepancy. The prefactor calculation uses its own norm derivation.

## A million-by-million Fourier certificate

For the upper left 1,000,000 by 1,000,000 block of the unnormalized 2,000,000-point Fourier matrix the smallest singular value lies in

    [3.850681136838507631259802141027932152,
     3.850681136838507631259802141027932153] × 10^(−506487).

The result applies to any cyclic translate. Combined with the Schur comparison it is also the worst minimum for any million rows with the columns fixed consecutive. The finite calculation does not substitute an asymptotic prediction for the matrix. It reduces a trillion entries to moments for an **8 by 8 positive matrix** and explicitly pays both truncation errors.

### Positive kernel

Write M=4n,K=2n. In the exact A formula the two weights coincide and peak at j=n−1,n. Divide each by its maximum. At half-integer offsets ±(i+1/2), i=0,...,n−1, the normalized weight is w_i with

    w_0=1,   w_{i+1}/w_i=(1−tan((i+1)π/M))/(1+tan((i+1)π/M)).

With signed angles x_j=π(j−n+1/2)/M, the positive matrix after dephasing equals Z times the kernel w_j w_l sec(x_j−x_l), using the symmetric weight convention. Here Z=M/P_n^4 by the consecutive-entry formula. The kernel is symmetric and strictly positive entrywise, so its spectral norm λ is the positive Perron eigenvalue. Thus σ_min=√M/√(1+Z²λ²).

Keep i<T=10000 on each side. Each removed entry is bounded by M w_T (the smallest cosine is sin(π/M)≥2/M), hence spectral cost at most M² w_T. Reflection symmetry makes the leading vector even. On that subspace the kernel has the same action as

    w_j sec x_j · w_l sec x_l · Σ_{a≥0} (tan x_j tan x_l)^(2a),

by averaging opposite signs. This sum consists of positive semidefinite rank-one terms. Keep a=0..p−1 for p=8. With t_i=tan(π(i+1/2)/M), the nonzero eigenvalues of the truncation are those of the p by p Gram matrix

    H_ab=2 Σ_{i<T} w_i²(1+t_i²)t_i^(2a+2b).

The missing norm is at most its omitted trace 2Σ w_i²(1+t_i²)t_i^(4p)/(1−t_i⁴). Ratios (Hy)_j/y_j of any positive vector bracket the top eigenvalue by positive iteration bounds. Twelve iterations with normalization by floor(√(M/2)) suffice here. Every positive iterate gives a valid bracket. samcalc propagates both tangent progressions by angle addition and all finite bounds with outward rounding at 196 trits.

### Scalar normalization with explicit remainder

For f(x)=log(2sin πx), at n=M/4 use

    log P_n = M I(1/4) + log(2M sin(π/4))/2
            + Σ_{j=1}^5 B_{2j} f^(2j−1)(1/4) / ((2j)! M^(2j−1)) + R.

Split off log(2πx) as before. Stirling through order nine bounds its error by 691/(2730·12·11·n^11). For the smooth remainder g the Euler sine product gives |g^(10)|≤4·9!·(4/3)^10 on [0,1/4] by summing inverse tenth powers of distances to nonzero integers. The periodic Bernoulli factor divided by 10! is ≤4/6^10 by its absolutely convergent Fourier series. Multiply by length 1/4 and M^(−9) for the remaining error. Both errors are included in large.py. The integrated sine-product series at a=1/2 uses 64 terms with remainder ≤3/16^65. The final conversion computes log σ_min. For H=log(Zλ) the omitted half log(1+exp(−2H)) is bounded by one ternary grid unit after checking 2H>2·196.

Run `python3 -B large.py > large_final.log`. A first pass (large_first.py) normalized by M and lost relative resolution in the tiny projective iterates. Changing only the iteration scaling and truncation parameters gave the narrow bracket in large_uniform.py. Replacing the common geometric tail bound by the pointwise trace made the smaller direct checks tighter, preserving the displayed million-size digits. Run `python3 -B large_check.py > large_check.log` for independent Gram residual comparisons at M=48,80,128. For M=128 the direct-to-reduced ratio lies in [0.99999999999799,1.00000000000201].

The million-size ratio to the leading asymptotic lies in [0.999999541850944982667797682901500024,0.999999541850944982667797682901500025]. Subtracting 1−7π/(24M) and multiplying by M² gives [−0.505475282753498518692989,−0.505475282753498518692988]. This last interval is a finite residual and suggests a next coefficient.

## All orders for the smallest singular value at half size

For M even put t=π/M and divide σ_min by 2√2 M exp(−ME), E=2G/π. The resulting R has a rational Poincaré expansion

    R ~ 1 − 7t/24 − 59t²/1152 − 20111t³/414720 − 3066067t⁴/39813120 + … .

In particular the second coefficient in powers of 1/M is −59π²/1152 ≈−0.50547453095857. The twelve-term evaluation and the independent million-size enclosure agree through the 36 reported fractional digits.

### Recursion

In the square Gaussian calculation at half size set X=2√π u and Y=2√π v. After factoring out the leading Gaussian and conjugating by its unit vector, the normalized top eigenvalue is given to all algebraic orders by the integral kernel against standard Gaussian measure

    W(X) W(Y) sec(√t (X−Y)/2),       log W(X)=Σ_{j≥1} t^j L_j(X).

Here the secant is used as a **formal power series**. Its distant poles are never integrated. For l=0..floor((j+1)/2) put m=j+1−2l. Then

    L_j(X) = −2 Σ_l B_{2l}(1/2) tan^(2(l+m−1))(π/4) X^(2m)
                      / [(2l)! (2m)! 4^m].

The superscript on tan denotes differentiation. This is the midpoint Euler–Maclaurin series for the two sine products, with l=0 for the integral. In particular B_0=1 and B_{2l}(1/2)=(2^(1−2l)−1)B_{2l}. The log-secant term at order j is tan^(2j−1)(0) (X−Y)^(2j)/[4^j(2j)!].

Exponentiate to obtain kernel coefficients A_j, starting with A_0=1. Normalize the eigenfunction coefficients f_0=1, E f_j=0 for j>0. At order j form

    g_j(X)=Σ_{l=1}^j E_Y[A_l(X,Y) f_{j−l}(Y)],
    λ_j=E_X g_j,      f_j=g_j−Σ_{l=1}^j λ_l f_{j−l}.

The desired coefficients are those of the reciprocal of 1+Σλ_j t^j. The exponentially small distinction between √(1+Z²λ²) and Zλ has no algebraic coefficients. To justify any fixed truncation, use the same center box and tail bounds as in the square derivation, expanding Euler–Maclaurin and the analytic factors through that order. The Gaussian-weighted remainder is bounded by a fixed polynomial times the next power of t in norm. Shifted Gaussian sums for each polynomial coefficient agree with the integrals up to arbitrary inverse powers. Sampling the truncated eigenfunction times the leading Gaussian on the original grid therefore gives a vector of norm tending to one in the normalized grid metric and a residual of the next order. The leading rank-one limit separates this eigenvalue from all others.

### A factorial bound

The formal coefficients satisfy |[t^j]R|≤C^j j! for some constant C. Indeed a log-kernel monomial of degree 2m at order j has absolute coefficient ≤C₀^j q! for q=max(0,2l−2), by the Bernoulli generating function and Cauchy bounds on tan derivatives in fixed disks. Use q=0 for log secant. In each case m+q≤j+1. A product of h such monomials of total order n has Gaussian L² norm at most C₁^n (Σm)! ∏q!, by even Gaussian moments. Division by h! on exponentiation leaves at most C₂^n n!, since (n+h)!/h!≤4^n n! for h≤n. The number of compositions and monomial choices is at most exponential. Hence the kernel coefficients satisfy the factorial estimate in operator norm. For the normalized simple eigenvalue expand the resolvent on the circle of radius 1/2 around 1. The unperturbed norm bound is 2 and each order is a sum over compositions with factorial products ≤n!. Integrating gives the same bound for the spectral projection and its first spectral moment. Taking the ratio of their constant-vector matrix elements, then inverting the eigenvalue, preserves that bound by the same composition argument. This establishes positive convergence radius after division by j!, without specifying its exact value.

### Exact calculations and open large-order behavior

Run `python3 -B series.py > series.log`. The direct bivariate recurrence supplied the first 12 terms. The 28-term run in growth.log used compute(28) followed by rounded successive ratios. An independent arrangement in `python3 -B fastseries.py 144 > fast144.log` divides the eigenfunction by W, placing W² into the integration measure. It sets the value of the new eigenfunction at zero to one, uses only even powers, and stores coefficients at order j as integers after multiplying by 8^j(4j)!. Exact divisibility is checked in the weight recurrence. The resulting eigenvalue and inverse coefficients match the direct expansion through 28. All 144 nonconstant inverse coefficients are negative. The sign at arbitrary order remains open.

Let a_j be the coefficient in R. A candidate for the limiting j a_j/a_{j+1} is 4G=2πE≈3.66386238. At j=143 the ratio is about 3.63333. Successive extrapolations in ratio144.log approach 3.6639 as numerical diagnostics. Run `python3 -B borel.py fast144.log > borel.log`. At j=144, −a_j(4G)^j/j! is about 3.82744. Forming the factorial quotient first in borel_raw.py reached the grid floor. Moving 4^j into the rational numerator resolves the quotient at the same 160 trits.

Run `python3 -B residual.py fast144.log > residual.log` to inspect truncation near the smallest term for even M=12..120. The script chooses n minimizing the magnitude of term n among available orders ≥2 with the lower π endpoint for ranking, then compares the sum through n−1 to an independent direct Perron enclosure. At M=120,n=139 the residual (R−partial) exp(2ME)/M lies in [−4.2964320048,−4.2964320047], with first omitted term in the same units [−0.9394866850,−0.9394866849]. Near −4 is natural from expanding the exact factor (1+1/(Zλ)²)^(−1/2), since (Zλ)^(−2)~8M exp(−2ME). Determining the truncation contribution on that scale remains open.

## Where to place extra Fourier samples

Start with K consecutive samples of a signal on K consecutive Fourier modes of an M-point grid, 0<α=K/M<1 bounded away from the endpoints. Add p fixed extra sample rows, keeping the original unit-magnitude entries. Write V for the original square sampling matrix in this section, and σ_1≤σ_2≤… for its singular values.

**Placement rule.** Center the new rows opposite the middle of the observed band, at grid offsets √M times the p roots of the monic Hermite polynomial for Gaussian variance c/(4π), c=cot(πα/2). Round each to a nearest grid index. This gives

    σ_min(augmented)/σ_{p+1}(V) → 1.

No rank-p addition to the Gram matrix can exceed that ceiling, by intersecting its nullspace with the first p+1 singular directions. Thus the rule attains a gain asymptotic to (4M/π)^p/p! over the original minimum. Continuing the observed band at its endpoint instead gains only order M^(p/2). For p=2 the optimal offsets are ±√(Mc/(4π)). For p=3 use zero and ±√(3Mc/(4π)).

**Continuous placements.** For all sufficiently large blocks in the indicated regime, placing the p samples at suitable true zeros of the (p+1)st smallest Fourier singular mode attains the **exact** interlacing ceiling. The zeros have the same limiting scaled offsets. This assertion is asymptotic in its existence threshold. It does not specify a minimum finite M.

### Inverse trace and the design polynomial

Use the transpose convention from the compound calculation, so V^T is its square block, and A^T maps values on the K original rows to all r=M−K missing rows. Write D^T for the corresponding map to the p additional positions. Take the new positions at bounded scaled offsets z_i from the center (r−1)/2 of the missing band, with scale √M. They are distinct and initially may be taken separated on this scale. Put Q(v)=∏(v−z_i). If S is the new sampling matrix,

    M tr((S*S)^(−1)) = tr((I+DD*)^(−1)(I+AA*)).

This follows by factoring out V in both full and augmented Gram matrices, taking transposes and using cyclicity. The identity part contributes at most K. The other term is the coefficient of t in det(I+DD*+tAA*) divided by det(I+DD*).

As in the fixed-excess calculation, the dominant denominator terms are squared minors on all p anchors D, since now every anchor has bulk exponential weight. The dominant numerator uses all anchors plus one free missing-band column. Write h_j(c)=j!/(4πc)^j /√(2c) for the monic squared norm under exp(−2πc u²)du. In the ratio of the two sums:

* the additional column and row give (exp(ME)/(2M))² and one √M mesh factor for each.
* the p new row differences and p new column differences give (π²/M)^(2p) after squaring.
* the ordered row integrals give Z_{p+1}(c)/Z_p(c)=h_p(c).
* all anchor weights and anchor differences cancel, and the free-column integral is ∫Q(v)² exp(−2πv²/c)dv.

Hence

    tr((S*S)^(−1)) ~ exp(2ME)/(4M²) (π²/M)^(2p)
                         · h_p(c) ∫Q(v)² exp(−2πv²/c)dv.

The Gaussian tail argument for the square minors applies unchanged. The formula also holds when rounded offsets merge on the scaled axis with separation at least a fixed inverse power of M. For these offsets, factor out the exact anchor differences before passing to the limit. Anchors lost from a minor cost an exponential versus at most polynomial gains. The continuous version follows directly by trigonometric Lagrange interpolation. In centered frequencies the value at any missing coordinate y (in grid units measured from the first original sample) uses weights

    ∏_{l≠j, 0≤l<K} sin(π(y−l)/M)/sin(π(j−l)/M).

These are real by the sine product and give the exact trigonometric interpolant after removing the common carrier. In the missing band their signs depend only on j. Up to the column factor ∏_{l=0}^{K−1} sin(π(y−l)/M) and the original node weights the matrix is cosecant, so the identical sine-minor formula applies by the Cauchy determinant. At the antipodal center those column factors are within bounded ratios of the nearest discrete factors because the derivative of their log vanishes at the center by symmetry and the second derivative is O(1/M) throughout bounded scaled offsets. They cancel from the anchored ratio.

Among monic Q the unique minimizer of the integral is the monic Hermite polynomial by orthogonality. Its norm is h_p(1/c), and h_p(c)h_p(1/c)=(p!)²/[2(4π)^(2p)]. Thus the trace is asymptotic to 1/σ_{p+1}² by the square result. As it bounds the largest inverse eigenvalue from above, interlacing proves the grid placement claim.

### Why true zeros attain equality

The square compound convergence gives more than singular values. On the missing band the normalized exterior product of the first d left singular vectors of the interpolation map A^T (ordered by decreasing amplification) converges up to sign in Euclidean norm to the normalized sampled vector

    Δ(v) exp(−π Σv²/c).

Indeed the normalized compound is a rank-one matrix plus a perturbation tending to zero in operator norm, and the signs in its missing-band coordinate are constant after the centered real interpolation convention. In wedge notation the displayed vector spans the exterior power of the first d sampled Gaussian-weighted monomials. Inner product of two unit decomposable wedges is a determinant of overlaps. If its absolute value tends to one, every overlap singular value tends to one, so the orthogonal projectors converge. Subtracting the d−1 projector from the d projector gives convergence, up to sign, of direction d to the sampled monic degree d−1 Hermite polynomial times exp(−πv²/c), normalized. The sampled Gram moments converge to the continuous moments by Gaussian summation.

If V f=σ_d u for a unit right singular mode f, then u is the corresponding eigenvector of (A^T)* A^T by full-grid orthogonality. Hence its missing values σ_d A^T u point in the direction just described. The interpolation weights and the observed-space Gram are real in the centered convention, and the eigenvalue is simple for large M by the distinct asymptotic scales. We can choose the entire interpolant real on the arc. Take d=p+1. On fixed intervals immediately to either side of each simple Hermite root the limiting vector has strictly positive squared mass and opposite signs. Norm convergence forces at least one sampled value of the correct sign in each interval. By continuity there is a real zero between them, and shrinking the intervals along a diagonal sequence gives p zeros with offsets converging to the respective roots. The argument is uniform along compact aspect ranges by subsequences.

At these points the augmented Gram preserves the eigenvalue σ_{p+1}² exactly. The inverse trace asymptotic just derived leaves o(1/σ_{p+1}²) for all other inverse eigenvalues combined. For sufficiently large M none can be as large as the preserved inverse eigenvalue. This establishes exact optimality for freely placed samples.

### Finite design comparison

Run `python3 -B placement.py > placement.log`. For M=384,K=192,p=3 the three nearest grid positions have missing-band indices 86,96,105. The minimum divided by the leading expression for σ_4 is in [0.96917389,0.96923271], versus [0.61335315,0.61338852] for adjacent center samples 94,95,96. These are ratios to a common leading formula. The script uses the full finite rank-update spectrum via trace bounds and interval solves, and compares to center placements independently of the placement asymptotic.

The complete sweep in placement.log uses M=96,192,384,768 with K=M/2 or 2M/3 and p=1,2,3. For M=768,K=384 and p=3 the rounded design attained [0.98455325,0.98456791] of the leading ceiling versus [0.62284042,0.62284947] for three adjacent center samples.

### Exact finite placement check

For M twice an odd K, a single extra grid sample at the center of the missing band leaves the entire odd sector unchanged. This supplies a direct way to certify that the finite interlacing ceiling is reached. Use the positive symmetric A=Z a from the half-size calculation. Let v be the middle column of a and u the difference of its two neighbors. The largest squared inverse singular value times M/Z² after adding the center row is the largest generalized eigenvalue of

    (aa*+I/Z², I+Z²vv*).

On the even sector its upper bound is the generalized trace, computed with the rank-one inverse. On the odd sector a lower bound is the ordinary Rayleigh quotient at u. If the even upper bound is smaller, the updated maximum is the original odd maximum. The original top direction was even and simple by positivity. Interlacing then establishes equality with the second original inverse value.

Run `python3 -B exact_place.py > exact_place.log`. At 200 trits this certifies **exact optimality** at M=10,14,18,22,26,30,34,50,66,98,130,194,258. At M=6 the trace bound is too large by a factor 1.5. In that case the original centered Gram has diagonal 3, first off-diagonals 2, corners 0, giving eigenvalues 3−2√2,3,3+2√2. Adding the antipode vector (−1,1,−1) yields diagonal 4 and every off-diagonal 1, with eigenvalues 3,3,6. The new minimum is again the original second value.

## How accurately must the extra samples be placed?

For the square starting problem define v=c/(4π), w(x)=exp(−x²/(2v)), and let P be the monic degree-p Hermite polynomial for w with roots ξ_i. Write h_p=∫P²w, Q(x)=∏(x−z_i) for the proposed scaled locations. For bounded positions separated by at least an inverse power of M,

    σ_min(augmented)/σ_{p+1}(V) = √(h_p/∫Q²w) + O(1/M).

In particular p adjacent center samples have limit √(p!/(2p−1)!!). The local efficiency loss for z_i=ξ_i+δ_i is

    1 − √(h_p/∫Q²w) = Σ δ_i²/(2v) + O(||δ||³).

Each sample has the same second-order weight. For bounded physical errors e_i in grid steps from the ideal Hermite rule, including rounding, the sharper finite expansion is

    1 − σ_min(augmented)/σ_{p+1}(V)
         = [2π/(cM)] Σ e_i² + O(M^(−3/2)).

Here is the additional control needed beyond the inverse trace. In the generalized eigenvalue representation, with R=I+DD*, the identity part R^(−1) has bounded norm. For the large part R^(−1/2) AA* R^(−1/2), e_d is again the ratio of the d-free-column coefficient to the all-anchor denominator. In the bulk placement setting its leading form is

    [exp(ME)/(2M)]^(2d) M^d (π²/M)^(2pd+d(d−1))
       · Z_{p+d}(c)/Z_p(c)
       · ∫_{ordered} Δ(y)² ∏_{i=1}^d [ Q(y_i)² w(y_i) ] dy.

This uses exactly the same sine products as the inverse trace, now with d extra rows and d free columns. At d=2 the ratio e_2/e_1² is O(M^(−2)). The largest eigenvalue lies between e_1−2e_2/e_1 and e_1. The bounded part affects relative errors exponentially little. Hence the trace estimate gives the actual minimum through first relative order.

For z near the distinct Hermite roots the ratio has the form F(z)+C(z)/M+O(M^(−2)) with F=√(h_p/∫Q²w) and C smooth. Indeed, divide out all anchor-only weights and pair differences before expanding. The remaining sine differences divided by their arguments, cross cosines and centered free weights all have expansions in integer powers of 1/M with polynomial coefficients in the scaled coordinates. The same Gaussian tail and summation estimates apply uniformly in bounded z, with anchor rows bounded away from collision here. Thus the first correction is smooth, with bounded derivatives on these neighborhoods. At each fixed limiting aspect ratio, interlacing implies C(ξ)≤0. Exact continuous optimizers approach ξ, so 1=F(z_M)+C(z_M)/M+O(M^(−2)) with F≤1 implies C(ξ)≥0 by continuity. It follows that C(ξ)=0 throughout the interior.

Finally ∫Q²w=h_p+∫(Q−P)²w. The first variation of Q is −Σδ_i P(x)/(x−ξ_i). These basis polynomials are mutually orthogonal because a mixed product contains P times a polynomial of degree p−2. Put D_i=P(x)/(x−ξ_i). The difference P'−D_i vanishes at ξ_i, so D_i(P'−D_i) is P times a polynomial of degree below p. Thus the squared norm of D_i equals its pairing with P'. The pairing equals p h_{p−1} by P'=pP_{p−1} and monicity. This yields the two loss formulas on setting δ_i=e_i/√M. Nearest-grid rounding is therefore optimal to the displayed order among bounded placement errors.

### First displacement of the optimal continuous samples

The same calculation gives the next term in the scaled locations of the continuous optimizers constructed above. Put b₄=−π³(1+c^(−2))/(3c). Then

    z_i = ξ_i + v ξ_i [(2p+1)π²/3 + b₄(ξ_i²+(2p+1)v)]/M + o(1/M).

To derive it, write the inverse trace as its z-dependent leading term times 1+R(z)/M+O(M^(−2)). The z-dependent part of R, up to a constant, is

    (2π²/3) Σ z_i² +
    E_Q[ b₄ y⁴ + π²(1+2p/3)y² + (2π²/3)y Σ z_i ],

where E_Q uses density proportional to Q²w. Indeed the free-column weight squared supplies the quartic. Cross denominators contribute π² times the sum of squared row-column differences, subtracting the p anchored denominator rows in the trace ratio. Symmetry kills linear row means. The p free-to-anchor column differences contribute −(π²/3)Σ(y−z_i)². Anchor-only factors cancel. At ξ the derivative of E_Q on a fixed test polynomial f is −2 E_P[(f(y)−f(ξ_i))/(y−ξ_i)], since P is orthogonal to P/(y−ξ_i). Use E_P y²=(2p+1)v by the monic Gaussian recurrence and E_P y=Σξ_i=0. Thus

    ∂_i R(ξ)=−2ξ_i[(2p+1)π²/3+b₄(ξ_i²+(2p+1)v)].

For rigor, extend the smooth expansion of the ratio one order further. If T=e_1 and λ is the largest eigenvalue of the large part, T−λ=O(T/M²), so e_2=λ(T−λ)+O(T²/M⁴), giving λ=T−e_2/T+O(T/M⁴). Thus the second-order coefficient exists and is continuous by the same minor expansions. The square comparison value likewise has a second-order coefficient obtained by projecting the leading rank-one compound onto its simple singular direction and expanding the isolated spectral projector by the resolvent series through order two. All required polynomial Gaussian sums have errors smaller than any fixed inverse power. In the ratio F+C/M+O(M^(−2)), the Hessian of F at ξ is −I/v and the gradient of C is −∇R(ξ)/2. Exact equality for the chosen continuous optimizer and C(ξ)=0 first force z−ξ=O(1/M) by the quadratic loss. Comparing all trial positions ξ+h/M through second order then forces M(z−ξ) to approach the unique maximizer of −|h|²/(2v)+h·∇C(ξ). This yields the stated displacement without differentiating any remainder estimate.


## Replay and evidence register

All paths refer to this peer directory for run 20261226T015207Z. Run `python3 -B audit.py` to check file coverage, the receipt, the engine digest, and the saved evidence manifest without repeating numerical experiments. The calculation scripts print to standard output. To preserve the logs, redirect any replay to fresh filenames. In particular, the two long-series experiments used `python3 -B fastseries.py 80` and `python3 -B fastseries.py 144`. The latter is the input of borel.py and residual.py. The exploration reported in design.log iterates k=17..30 using `d,p=scan(10,J(30,k))` from design.py and prints k, p and floor(2^30 d). In growth.log the direct coefficient list returned by series.compute(28) was followed by nearest integer values of 10^6 j a_j/a_(j+1) for 1≤j≤27. The shorter forecasts in ratio.log, ratio80.log and ratio144.log apply the corresponding ratio scripts. The corrected residual.log and borel.log supersede the raw displays at the grid floor. The index preserves implementation faults and diagnostics alongside the successful routes.

The evidence register distinguishes derivations, finite numerical enclosures and open diagnostics. The strongest direct applications are the additional-sample placement rule, the million-dimensional certificate, and the frequency/precision tradeoff. In the placement problem, what remains especially useful is an explicit finite criterion for optimal rounded sites when p grows with K.
