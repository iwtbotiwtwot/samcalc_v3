# TWO · Identical three-point statistics, different spectral decisions

**Can two cyclic layouts look identical to every three-point measurement and still favor different placements of the same potential?** Yes. Using the calculator's Pythagorean unitary on two quaternion axes gives a 24-cell pair. Repeating each layout k times, the choices disagree on a set of repetition counts with exact density **4/9**. The first 100000 trials gave 44461 disagreements. A single fourth-order count identifies the missing information on the entire 96-word family at length 24.

The model is a new spectral experiment built from the working quaternion, Pythagorean and spectral routines. The measurement here means translation-averaged products of the binary letter field at arbitrary offsets through order three. The decision compares two specified potential layouts by largest eigenvalue. Other findings below include a complete integer placement theorem with periodic boundary conditions, a mode count from a binary write word, and probes that recover all hidden digits even when every eigenvalue agrees.

For the opening experiment, n=24k. Each bond carries a rotation specified by a bit of the repeated word A or B. Each site carries a potential equal to its integer load times v=1/2. With total load n−1, placement B₀ leaves one site empty and puts one unit everywhere else. Placement C₀ uses three consecutive loads 0,2,0 and one unit elsewhere. The smaller largest eigenvalue wins. Sections on the scalar ring abbreviate these placements to B and C when the underlying bond word has been absorbed into a boundary phase.

A simulated detector reports a winner only when the absolute eigenvalue difference exceeds its threshold. Halving the instrument threshold from 4π²/(3n³) to 2π²/(3n³) changes the observed disagreement count from **4 to 169 in 600**. The higher threshold has a remarkable property. For each input separately the doubled-site choice is visible infinitely often at zero density. The finite-size correction and a rational approximation argument explain why.

## Guide to the results

|Question|Result and route into the evidence|
|---|---|
|What survives equal local statistics?|T2.23–26. Quaternion products give 2048 matched words with independently varying phases. Start with `motif.py`, `repeat.py` and the detector table.|
|Where should an integer potential be placed?|T2.15–17, 21, 22, 27. The periodic optimum is a balanced floor word. Its spectral rise is entirely a sum of jumps. A half-turn can reverse the optimum. See the scalar recurrence, `compressed.py` and the phase section.|
|How many simultaneous writes are needed?|T2.12–14, 20. Arbitrarily many. Directed boundaries count the negative modes. See `domains.py` and `flow.py`.|
|Can one read a spectrally hidden configuration?|T2.18–19. One launch recovers every digit in the port experiment. See `portread.py`.|
|How do precision and connectivity interact?|T2.1–11. A single fractional trit changes the admissible graph family. Two-row tests resolve a precision plateau. See `repair.py` and `paired.py`.|

**Most promising open question.** At v=1/2, intermediate phase and budget n−1, can another integer placement beat both B₀ and C₀ at their crossing? Only two extra units need checking at that crossing. Beyond it an alternating five-site placement wins a third decision region (T2.27). An answer would establish whether the observed tie lies on the global optimum curve.

**Recommendation for samcalc 3.0.** Add composable two-port Schur forms with separate positive, excluded and undecided statuses and access to exact inputs for refinement. The tested prototypes in compressed.py and margin.py reach lengths 10¹⁰⁰+1 and resolve fifth-power splittings in separate experiments. The direct matrix approach needed more precision even for a 384-row comparison. Compression exploits repeated segments and a small boundary. Extension to arbitrary networks with larger boundaries remains a design idea. The distinct two-row pivot improvement for uncompressed matrices is tested in paired.py.

All evidence paths are relative to peers/TWO of duck_run_20261226T001407Z. RESULTS_INDEX.md gives the individual entries. The models introduced here are mathematical constructions. The related-work discussion identifies known ingredients. Priority for the specific theorems and constructions remains unchecked beyond the comparisons given.

## Reproduce the quaternion experiment

Run from peers/TWO. python3 -B ../../reading/05_samcalc_v2_1.py --verify --receipt run103_baseline.json produced ten successful checks including the 64-factor quaternion norm check (verification.txt). This is distinct from reading 81's eight-check 1.0 record. spectrum.py loads the actual 05 file whose path and SHA256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480 are in original.txt.

Keep that check's two unit quaternions Q₀=(1+i+j+k)/2 and Q₁=(1−i+j−k)/2 from lines 3165–3167. Instead of checking only norm, change the word and observe the ordered product. Q₁=−iQ₀ and conjugation by Q₀ cycles i,j,k. For lengths divisible by three, moving Q₀ factors to the right leaves an ordered product of negative coordinate units at the one-bit positions modulo three and a central Q₀ power. The product is central exactly when all three occurrence counts have the same parity. Layouts 000010001011 and 000001010011 have identical cyclic pair counts (4,1,1,1,1,1,2) for lags 0–6. Their one-bit residues 1212 and 2112 contribute jkjk=−1 and kjjk=+1. holo.py found the pair. quaternion_prediction.md retained the parity prediction and repeat.txt verifies the sign using scale 48.

To test higher correlations, complement.py screened complementary halves through length 36 with these units without finding opposite signs. The next experiment uses U345 from 05 line 890 in two planes,

    X=(3−4i)/5,   Y=(3−4j)/5,    bit 0→X, bit 1→Y.
    A = 000001000010111110111101
    B = 000000010100111111101011

tripleholo.py found this pair. Both have complementary halves. Their pair counts agree at every lag. In centered ±1 encoding all odd correlations vanish under the half-period shift, giving equality of all bit triple counts after expansion. motif.py exhausts the ambiguity. Weight 12 and zero pair count at lag 12 force exactly one bit from every antipodal pair. Among those 4096 possibilities, 96 have the declared pair counts. They split into two dihedral classes of 48, all agreeing on every triple. The count of consecutive 1111 is 3 for A and 4 for B. This is sufficient since rotation and reversal preserve scalar product part for two unit quaternion letters (two-matrix trace argument below). Hence fourth order is necessary and sufficient on this family whenever the decisions differ. Repeating preserves the correlation equalities at every offset.

## Why the decision changes

Use the real self-adjoint ring operator with 4×4 left-multiplication matrix of each unit quaternion on its forward bond, transpose on the reverse, and scalar potential vLᵢ on site i. A block-orthogonal basis change following the bond products along an open path removes every bond rotation except the total ordered product at closure. Its complex eigenphases are ±φ with cosine equal to the scalar part of the product. Thus the largest real-matrix eigenvalue equals the largest eigenvalue of the scalar twisted ring analyzed below.

At n=24k and v=1/2, compare layout B₀ with one empty site and every other site at 1 against C₀ with 0,2,0 consecutively and all others at 1. Both total n−1. Select the smaller largest eigenvalue. The phase comparison later in the report reduces to choosing C₀ when

    cos φ < −cos θ √(v²+4sin²θ),
    v = −2 sin θ cot((n−2)θ),     π/[2(n−2)] < θ < π/n.

Indeed for x=2cos θ the determinant comparison has sign controlled by x−2F_{n−2}/F_{n−3}−v, where Fⱼ=sin((j+1)θ)/sin θ. The ratio F_{n−2}/F_{n−3} has derivative at least one in x by the recurrence x−1/(previous ratio), so the expression decreases strictly in x. At the crossing the balanced trace gives cosφ=cos(nθ)+v sin(nθ)/(2sinθ)=−sin(2θ)/sin((n−2)θ). The balanced edge increases with cosφ, since the characteristic trace is increasing beyond its largest root at antiperiodic phase. Relative to the balanced layout with a hole at one of C₀'s holes, only one extra positive site and one extra hole are added, so at most one eigenvalue can exceed the balanced edge. This fixes the determinant sign interpretation.

For v=1/2 this decision threshold is between −1/2−40/n² and −1/2. Square the positive magnitude to get 1/4+(15/4)sin²θ−4sin⁴θ and use θ<π/n. The exact scalar parts for one period are

    a = 58708824551165089 / 59604644775390625
    b = 40275375058685089 / 59604644775390625.

Write α=arccos a, β=arccos b. For k repetitions the two cosines are cos(kα),cos(kβ). The complex phase units belong to distinct imaginary quadratic fields since (1−a²)(1−b²) is not a rational square (integer square-root check in repeat.txt). Neither is a root of unity, since twice its rational real part would have to be an integer. A multiplicative relation between them would put both powers in the intersection of the fields, hence at ±1, impossible for nonzero powers. Every nonconstant integer Fourier mode therefore averages to zero by a geometric series. The two phases are jointly equidistributed. The moving threshold tends to −1/2 and its limiting boundary has zero area. Each choice C₀ has frequency 1/3 and disagreement has frequency 2(1/3)(2/3)=4/9.

repeat_forecast.md records the predicted k=4 split and frequencies. python3 -B repeat.py > repeat.txt uses 05 balanced_product and QuaternionBall at scale 96, then the scalar doubling formulas T₂ⱼ=2Tⱼ²−1 and T₂ⱼ₊₁=2TⱼTⱼ₊₁−T₁ in TernaryBall. The threshold interval settled every k through 100000. The four joint counts were 44433,22230,22231,11106 in order B₀B₀, B₀C₀, C₀B₀, C₀C₀. The common-axis control follows from commutation and equal weight.

OPENBLAS_NUM_THREADS=1 python3 -B rawquat.py > rawquat.txt uses floating scalar eigenvalues only to propose a rational separating cut. The full real 4n-square matrices were checked by BallMatrix with paired.py directly, without gauging out the rotations. At scale 64 the k=4 B input was inconclusive (rawquat64.txt). At scale 192 both strict signs resolved for each word at k=1,…,5, up to dimension 480. At k=4, A favored B₀ at cut 1249542624521/500000000000 and B favored C₀ at 1249461626623/500000000000. Numerical values printed between cuts and signs are proposals. The sign records are the enclosures' decisions.

## Many distinct phases from the same measurements

A stronger result holds for **any finite family at a common length n** with distinct scalar parts under this U345 embedding. Repetition of the layouts by the *same* integer k makes all their angles jointly equidistributed. In particular, the test can select every prescribed pattern of the two placement decisions across the family. The construction below supplies 2048 examples with identical pair and triple counts. This is an asymptotic statement. It gives no small waiting-time guarantee for a selected outcome.

**Arithmetic mechanism.** Write the product as an integer quaternion divided by 5ⁿ, with scalar numerator a. Modulo 4, a≡3ⁿ. Modulo 5 the two numerator letters X=3−4i and Y=3−4j are idempotent and XYX=3X, YXY=3Y. Collapsing cyclic runs inside the scalar part (invariant under rotation) gives 2a≡3ʳ mod 5 where r counts cyclic 01 transitions. For a constant word use 2·3≡1. Thus a is a unit mod 5, and its angle cannot be a rational multiple of π.

Write a²+dR²=5^(2n) with d positive squarefree. If another numerator b gives b²+dS²=5^(2n) with the same d, then 5^(2n) divides (aS−bR)(aS+bR). At most one factor is divisible by 5 since all of a,b,R,S are units there. The divisible factor has magnitude at most 5^(2n)/√d by the area bound for two plane vectors of norm 5ⁿ. Equality when d=1 is excluded by parity since then R and S are even. Hence that factor is zero, implying |a|=|b| and then a=b by the common odd residue modulo 4.

For distinct scalars the phase units lie in distinct imaginary quadratic fields. In the compositum each unit transforms into itself or its inverse according to a distinct sign character of the automorphism group. Applying all automorphisms to any putative multiplicative relation and multiplying with exponents given by one character isolates the corresponding unit raised to its original exponent times the group order. This uses orthogonality of distinct sign characters, even if the square classes themselves satisfy relations. Since the unit has infinite order that exponent must vanish. The Fourier argument for the pair now gives simultaneous equidistribution. At v=1/2 each specified bit pattern with h challenger outcomes among N layouts has limiting frequency 2^(N−h)/3ᴺ.

**From four to 2048.** python3 -B multiholo.py > multiword.txt groups complementary-half words by autocorrelation. At length 40 four equal-through-third-order layouts in joint.txt have distinct scalars. joint_forecast.md predicted all 16 patterns would occur. python3 -B joint.py > joint.txt verifies all triple counts directly, tests each scalar by 96-trit quaternion products, and observes all 16 decisions by repetition 104. All-challenger first occurs at 4, and occurs 1238 times through 100000 against limiting frequency 1/81.

For the larger construction, take one word from each row of crtwords.in and use the XOR of their bits at the common index. The row lengths 40,13,17,21,19 are pairwise coprime. In centered ±1 coding XOR becomes multiplication, and every cyclic correlation factors into the component correlations by independent residues. Within each row the pair counts are fixed. All odd centered correlations vanish from the length-40 factor, which changes sign at shift 20. Thus the 4·4·4·8·4=2048 words of length 3527160 agree through third order. The 512-word prefix at length 185640 was predicted in crt_forecast.md before the computation.

Reproduce with python3 -B crtholo.py > library.txt, python3 -B crtwords.py > crtwords.in, g++ -O3 -std=c++17 crtwords.cpp -o crtwords and ./crtwords < crtwords.in > crt2048.txt. Rows record length, zero-based mixed-radix index (first factor fastest) and exact scalar numerator residue modulo 2⁶¹−1. The custom compiled operation evaluates Hamilton products on periodic XOR inputs at a size absent from the native menu. It retains each component modulo this number. Each update has nonnegative unsigned operands and total below 7·2⁶¹, so one fold and conditional subtraction suffice. Distinct residue counts were 4,16,64,512,2048 at the successive lengths. Unequal residues guarantee unequal exact numerators. Running only the first four input lines gives crt512.txt. python3 -B crtcheck.py > crtcheck.txt checks those records against full integers through length 8840 and against 05 balanced products through 520. All sixteen scalar enclosures at length 520 were disjoint. This step establishes phase distinctions. Enumeration of 2²⁰⁴⁸ joint outcomes is unnecessary.

### A local orientation measurement

For a word and its reversal scalar products agree. A cubic statistic distinguishes their direction on A and B. Let Vⱼ be the imaginary vector of the quaternion product starting at j, components Xⱼ,Yⱼ,Zⱼ. Reversal reflects Z since reflection through the plane of the two generators reverses quaternion multiplication. Set h=Im(X⁻¹Y), h′=Im(YX⁻¹) for the two unit letters. Conjugation by either letter sends h to h′. The cyclic shift conjugates the product by the inverse letter, so h·Vⱼ₊₁=h′·Vⱼ. For these equal-angle generators h,h′ differ by sign of the normal coordinate, with common planar part proportional to (1,−1). Equal first and second moments imply ΣZ=0 and ΣXZ=ΣYZ. Half-period complementation sends (X,Y,Z) to (Y,X,−Z), forcing both mixed sums to vanish. Thus every cyclic component moment through degree two misses reversal. In contrast ΣX²Z has numerator 247145991601554935613126829323878400000000000000 for A over 5⁷² and changes sign upon reversal. joint.txt records both cases. This observation uses vector components, outside the scalar spectral readout.

## Which axes hide the distinction?

Replace j by t i+√(1−t²) j. For the same A and B the scalar-part difference is

    −25952256 (t−1)²(t+1)(3823872t²−7729456t−1136453) / 95367431640625.

Besides parallel axes this has a noncommuting blind angle with cosine (483091−25√482044333)/477984. The zero follows by tracking products in the basis I,X,Y,XY with x=tr X, y=tr Y, z=tr XY. Cayley–Hamilton gives YX=(z−xy)I+yX+xY−XY and XYX=zX+Y−yI. Substitute x=y=6/5 and z=(18−32t)/25. traces.py uses SymPy in the installed engine virtual environment for the symbolic expansion unavailable in the menu's matrix-pencil operation. traces.txt retains the unspecialized factorization.

At equal scalar part 1/2 the trace difference is identically zero from the factor x²−1. At equal scalar part √2/2, the remaining polynomial after x²(x²−1)(z−2)(x²−z−2)² is −z(z−2), adding one near-parallel order since z=1−t. angle_prediction.md and python3 -B angle.py > angle.txt compare these predictions with direct 192-trit quaternion products. Across t=−0.137654609426946 to −0.137654609426944 the difference changes from about −3.52·10⁻¹⁵ to +1.81·10⁻¹⁵. With t=1−3^(−2k), successive difference ratios approach 81 for U345 and 729 for scalar part √2/2. All half-scalar intervals contained zero.

## When the uniform placement theorem changes under a phase

Close the cycle with unit phase e^(iφ) on one bond and its conjugate on the reverse. At φ=π, n≥5 and budget n−1, write d=2cos(π/n). The balanced configuration B has one hole in a uniform array of ones. The challenger C replaces three neighboring sites by 0,2,0 and leaves the rest at one. Then

    0<v<d−2/d        C strictly improves on B.
    v=d−2/d          B and C alone minimize up to rotation.
    v>d−2/d          B alone minimizes up to rotation.

This is a sharp change from the periodic result. B attains v+d since deleting v at one site leaves a free top mode vanishing there. At that energy the free shifted matrix K=dI−J_π is positive semidefinite with a two-dimensional kernel. Retain three consecutive coordinates and eliminate the remaining open path (positive since its top eigenvalue is smaller than d). The Schur remainder has rank one and center row (−1,d,−1), so it is the outer product of this row divided by d. For C add diag(v,−v,v). The odd subspace has eigenvalue v. The even block has determinant v(d−2/d−v) and positive first diagonal. This decides the comparison.

To exclude all other competitors at the boundary v★=d−2/d, let an extra site of multiplicity m carry 1+m units. Holes of value zero number one more than the total extras. Test K+v★diag(1−L) on a free unit-modulus traveling wave, multiplying amplitudes at extra sites by 1+v★m/d. Write the additional amplitudes as corrections tᵢ=v★mᵢ/d times the original. The cost is at most

    v★ − Σᵢ (v★mᵢ)²/d · (1+v★mᵢ/d),

since interactions of adjacent corrections have nonpositive sign. For single extras this conservative choice can be sharpened to tᵢ=v★/(d−v★) and saving v★²/(d−v★) per site. More generally for multiplicity m use t=v★m/(d−v★m) when d>v★m, otherwise the one-coordinate minor already fails with a nonzero incident edge. Each unit extra therefore saves at least v★ cos(2π/n), strictly more per unit for m>1. This rules out two or more extras for n≥6. At n=6 equality in this bound with two separated extras would still require the test vector to be null. At any hole the imaginary part of the residual forces equal corrections on both neighbors. If they are both zero the positive diagonal change at the hole cannot vanish. Three holes cannot all have two extra neighbors with only two extra sites. For n=5 any repeated extra already saves more than v★ by the multiplicity formula. With two distinct extras use a real free cosine wave maximizing their squared amplitudes, whose sum is 1+|cos(jπ/5)| for separation j. The full squared norm is 5/2. The cost divided by v★ is at most 5/2−(2+cos(2π/5))(1+|cos(jπ/5)|)<0. With two adjacent extras take the maximizing wave with like signs on that edge so the cross correction is nonpositive. There cannot be three distinct extras at n=5.

Finally for just one extra, center a real cosine wave there and make the same correction. The two hole squares sum to at most 2cos²(π/n)=1+cos(2π/n), attained only for immediate neighbors. Thus all other comparisons are strict. Increasing v past v★ preserves exclusion by linearity of each test form from the nonnegative K at zero. The rank-one test handles C. These arguments use v★ as a scalar symbol throughout.

twist.py first found the n=5, v=1/4 reversal. twistbinary.py also found a binary-only numerical reversal on nine sites at weight four. twistcritical.py exhaustively screened cyclic lists through n=13 at the transition using floating eigenvalues. These are discovery screens. The preceding derivation gives the all-size result.

For general φ let x=λ_B−v and Fⱼ=Uⱼ(x/2) with U the second-kind Chebyshev polynomial. Replacing the balanced triple by C changes the determinant at λ_B by

    v² [(x−v)F_{n−3}−2F_{n−2}].

Expand the three consecutive transfer factors as T±v diag(1,0) around the uniform T. Linear terms cancel by position independence and the displayed terms are the second and third orders. Only one new negative rank-one perturbation is made relative to B, so positive determinant implies strict improvement when the other eigenvalues are positive in the shifted test. flux_predict.md set the prediction for n=12,v=3/5. OPENBLAS_NUM_THREADS=1 python3 -B flux.py > flux.txt gives cosine near −0.7495116704. At cosφ=−0.749513 the challenger wins and at −0.749511 the balanced layout wins. For each comparison a common rational cut between the two spectra was checked by samcalc at scale 96 on the open prefix, followed by an exact rational determinant for each cyclic closure. fluxall.py screened the proposed boundary through n=12 and 20 strengths per size, with no better competitor seen. Global optimality at arbitrary twist remains open.

## The size of the decision signal

A positive frequency of differing decisions coexists with a shrinking observable. For the two potential placements define Δ=λ_C−λ_B and c=cos φ. For fixed 0<v<1,

    n³ Δ → 4π² v(c+v)/(1−v²).

At the cancellation c=−v the power changes. For v=1/2, **n⁵ Δ → 10π⁴**. Thus choosing by sign alone and designing an instrument to resolve the choice are different questions. In the repetition experiment the required absolute resolution is typically of order n⁻³, with a smaller signal near the cancellation.

Here are details. Put x=λ−v and write Fⱼ=sin((j+1)θ)/sin θ when x=2cos θ. The secular equations set each trace to 2c. The balanced trace is 2cos(nθ)+vF_{n−1}. The other adds v²[(x−v)F_{n−3}−2F_{n−2}] as derived in the phase section. For v≤1, x≤2 for both. For C this follows by completing squares on the two bonds from the raised center to its neighbors with the holes. Each costs at least v/(1+v) times the center norm squared, paying the full center term v. Restriction to the n−3 unmodified sites gives x≥2cos(π/(n−2)). In this range the coefficient of sin(nθ)/sinθ in the second trace tends to v(1−v²)>0 for v<1. Consequently nθ=π+O(1/n). Set nθ=π−aθ. The two trace equations give respectively

    a_B → 2(1+c)/v,    a_C → [2(1+c)−2v²(1−v)]/[v(1−v²)].

Expanding x gives the stated difference. The expansions and their first c derivatives are uniform for c in [−1,1], since the limiting equations are linear in a with nonzero slope and the remainders are smooth in a and 1/n. The exact crossing in c is −cos θ √(v²+4sin²θ)=−v−(2/v−v/2)π²/n²+O(n⁻³). At c=−v the derivative formula then gives the fifth-power result.

At v=1 the second trace simplifies to 2cos(nθ)+(x−2)(F_{n−2}+F_{n−3}). For φ in [0,π) it gives nθ→φ and n²Δ→π²−φ². For φ=π the first crossing instead has nθ=π−aθ with a→3, giving n³Δ→6π². Indeed the order θ² coefficient of trace plus two is a²−2a−3 with roots 3 and −1. The first root in increasing θ is 3. No earlier root outside this scale occurs since the correction is O(θ|sin(nθ)|+θ²). For v>1 a localized level persists above 2 in x. Substituting x=r+1/r, r>1, gives r³−(v²+1)r+v=0 in the infinite-ring limit by matching the two decaying tails to the center, (x−v)(r+v)=2. The root above 1 is unique, since the cubic is negative at 1 and strictly convex thereafter. Truncation of the decaying mode supplies the limiting lower bound. Conversely along any subsequence with x bounded above 2 by a positive margin, eliminating the long path gives the same matching equation with an exponentially vanishing wrap correction.

### The detector can show zero frequency and still see infinitely many events

Set v=1/2. Let a detector report the winning placement only when |n³Δ| exceeds τ. The two cutoffs below were specified in resolution_forecast.md before computing the table. A disagreement requires two resolved, different answers.

| τ | limiting fraction of disagreements among all trials | observed in first 600 | unresolved on at least one side |
|---|---:|---:|---:|
| 4π²/3 | 0 | 4 | 449 |
| 2π²/3 | 2 arccos(−1/4) arccos(3/4)/π² ≈ 0.26706 | 169 | 206 |

Indeed n³Δ tends uniformly to (8π²/3)(c+1/2). At the higher cutoff only c>0 gives a strict limiting detection, favoring B₀. At half that cutoff the two detection sets are c>−1/4 and c<−3/4. Joint equidistribution gives the table. For each p=0,1,2 run `python3 -B finite.py p > finitep.txt` replacing p by the digit in argument and filename, then `python3 -B finitetable.py`. The three files retain the two rational contrast intervals per k computed by separately bracketing both eigenvalues at the endpoints of each scale-96 phase cosine enclosure. These eigenvalues increase with cosine by the negative cross coefficient in the open Schur form. The π cutoffs use native_pi at scale 96. All labels resolved arithmetically. A dash means the signal falls inside the detector threshold.

**Why any C₀ readings at the high cutoff?** At c=−1 the limiting a values above are 0 and −2/3. In the trace equations after nθ=π−aθ the dependence at fixed a is even in θ, so a differs from its limit by O(n⁻²). Using θ=π/(n+a) in the edge expansion gives

    n³Δ = −4π²/3 − 4π²/(3n) + O(n⁻²)    at c=−1.

By the uniform derivative expansion, C₀ remains detectable up to 1+c=1/(2n)+O(n⁻²). For either irrational rotation this shrinking region is hit infinitely often, with zero density. Indeed take convergents p/q to α/π or β/π with odd numerator, infinitely many because consecutive numerators are coprime. For k=q the cosine differs from −1 by at most π²/(2q²), eventually well inside the region for n=24q.

There is even a subsequence of observation lengths Q with at least (1/(π√24)−o(1))√Q detections **per individual rotation**, taking denominators of convergents to its angle divided by 2π. The first Q fractions of turns are within 1/Q of a permuted Q-grid. Count grid points in an arc centered at half a turn of angular radius (1−ε)/√(24Q), allowing 2π/Q for that error. Except for finitely many initial k (depending on ε), the arc suffices at every k≤Q. Let ε decrease to zero. This reasoning does not settle the simultaneous disagreement count on that scale.

The leading test 48k(1+c)<1 predicts exactly the eight high-cutoff C₀ readings through 600, at k=18,199,380,561 for A and 19,72,307,542 for B. Run boundary.py then rarecheck.py with argument 0 and 1 (rare0.txt and rare1.txt), then rare_refine.py. Through 100000 each rotation gave 42 predicted detections. Direct contrast brackets confirmed all 84 and excluded 35 nearby candidates in the surrounding band 1≤48k(1+c)<2. The initial cut was uncertain at 83882 for A and adding 36 bisection bits settled it inside the dead band (rare_refine.txt). Outside the searched band only the first 600 were checked directly.

### Critical tuning produces a continuous point interaction

Set v=1+τ/n. Substituting x=2cos(y/n) in the same exact trace gives the limiting equation

    cos φ = cos y − τ sin(y)/y.

This is the familiar [Kronig–Penney point-interaction dispersion relation](https://www.phys.nthu.edu.tw/~edyen/100-general-physics/notes/modern/Week11_1.pdf#page=29) in a one-period phase convention. Here it emerges from the three modified lattice sites with no continuum term inserted. At c=0 and τ>0 solve τ=y cot y for the first root 0≤y<π/2, continuing to τ=u coth u at y=iu above τ=1. The crossing is simple as a function of y². To control the hyperbolic side, only the central positive update can take x above 2. The trace at x=2 is 2−v(v−1)[(v+1)n−2v], which decides that crossing. At τ=1 it is −1/n+O(n⁻²) with x derivative asymptotic to 2n²/3, so n³(2−x)→−3/2.

margin_forecast.md precedes the six runs. python3 -B margin.py i > margini.txt for i=0,1,2 evaluates the two placements by compressed ordered Schur products with terminal closure u+2cw+r. first_margin.py stopped before any computation because the power routine initially passes an empty operand. margin.py implements that identity case. At n=10¹⁰, v=1/2 and c=0,−1/2,−1 the scaled gaps (powers 3,5,3) were 13.15947251768, 974.0909093659 and −13.15947253610. At v=1 and c=0,−1 the scaled gaps (powers 2,3) were 7.402203297363 and 59.21762637989. At v=2,c=0 the unscaled gap was 0.5 at the displayed precision. Exact shift brackets are in margin0.txt through margin2.txt.

crossover_forecast.md and python3 -B crossover.py > crossover.txt test τ=π/(3√3), 1 and (5/3)log 2 using the exact rational midpoints of 160-trit samcalc enclosures. At n=10²⁰ the values of n²(2−x) were 1.096622711232, −1.500000000000·10⁻²⁰ and −0.4804530139182, matching π²/9, the cubic edge correction and −log²2. Duck TWO_CROSS_LOG and TWO_CROSS_EVAL both returned COMPLETED (log2.submitted.json, logeval.submitted.json, log2.return, logeval.return). The 256-bit native logarithm interval was inside the 160-trit samcalc interval, and the 192-trit interval inside the native one. logcheck.txt records the initially tested opposite containment and logcheck.py with logboth.txt records both directions.

### Which competitors can intervene?

Here is a partial global result for n≥5. **At v≥2/3, whenever B is at least as good as C, it is globally optimal. At their crossing they alone minimize up to rotation.**

First take a single extra with two holes at distances a and b to its left and right and remaining arc length h=n−a−b. Write x=λ_B−v=2cos θ, 0<θ≤π/n, and Sⱼ=sin(jθ)/sin θ. The range follows by deleting B's empty site for the lower bound and the constant-potential comparison for the upper bound. Expanding the three altered transfer factors at their actual spacings, the determinant difference from B divided by v² is

    S_{a+b} S_h − S_a S_{b+h} − S_b S_{a+h} − v S_a S_b S_h
      = S_a S_b S_h [−2 sin θ cot(hθ) − v].

The bracket increases strictly with h, largest uniquely for a=b=1. Its sign there is nonpositive whenever B wins or ties, by the comparison already derived. Thus every other one-extra placement has strictly negative determinant at the cut.

For at least two extra units use the unit-modulus free traveling wave at phase φ with principal angle in [0,π]. Its cost at the same cut is v−nδ, where δ=2cos(φ/n)−x>0 (strict since a free top traveling wave is not an eigenvector after making the hole, and equality of edges would require a free top vector vanishing there, possible only at π). At π use δ=0. Add corrections in phase at each extra as before. Each extra site of multiplicity m saves at least (mv+δ)²/(x−mv) if the denominator is positive, and otherwise a principal block already fails. Adjacent corrections help since cos(φ/n)>0. For v≥2/3, two extras therefore save strictly more than v since x<2 and 2v²/(2−v)≥v when v<2. For v≥2 even a single extra fails the diagonal test. At v=1/2 the same reasoning excludes three or more extras at the crossing, leaving only the two-extra case to settle.

### A third decision and a sequence of localized-mode thresholds

At v=1/2 a different regime appears **past** the first crossing. Let Dⱼ be (0,2) repeated j times followed by 0, the other sites carrying ones. Thus D₀=B, D₁=C. Even D₂ can strictly beat both. For the quaternion experiment with the choice enlarged to these three, the limiting winners in order of decreasing c are D₀, D₁, D₂ with boundaries **−1/2 and −7/8**. Put p=arccos(7/8)/π. The two matched layouts now disagree with density

    1 − (2/3)² − (1/3−p)² − p².

The value is approximately 0.4999325942. In fact it equals 1/2−2(p−1/6)². The near equality to one half comes from 7/8 being close to cos(π/6). Running python3 -B three_limit.py > three_limit.txt gives 50001 disagreements in 100000 using the two **limiting** cuts on the enclosed cosines. This is a phase statistic, distinct from a count of finite spectral comparisons.

This is a three-way choice. It leaves open how often a still different placement wins globally.

To derive this, use the ordinary path Laplacian on the altered segment of length m=2j+1, plus v diag(+1,−1,…,+1). This is the contribution to the form at x=2 after assigning every exterior bond its own squared difference. Write Mⱼ for the product of the m transfer factors with first rows (2±v,−1) and second rows (1,0). The determinant of the segment form is

    Rⱼ=(1,−1)Mⱼ(1,1)ᵀ = v cos((j+1/2)t)/cos(t/2),    v=2 sin(t/2).

The first equality follows by the continuant recurrence with equal values at each end and its exterior neighbor. For the second, each added pair has determinant one and trace 2−v², with initial R₀=v and R₁=v−v³. For j≥1 the first positive zero occurs at vⱼ=2 sin(π/(4j+2)). The segment form starts positive definite for small positive v since the constant kernel lifts with positive derivative 1/m. At the zero its null vector has strictly negative signed potential energy since the gradient energy is positive. It therefore gives a negative direction for all larger v. Extending each endpoint by a long linear taper makes the extra energy arbitrarily small, so on sufficiently long rings the top x exceeds 2 by a fixed positive amount independently of twist. Outside the segment the recurrence then has real reciprocal roots off the unit circle, giving exponential decay from its ends. Below the threshold x≤2 by the squared differences. At v=1/2 this separates j=1,2 from all j≥3 with fixed j.

For each subcritical fixed j the open exterior forces θ≤π/(n−m+1). Using T for the unaltered transfer matrix and Mⱼ(x) for the altered product at x gives

    2c = tr([cos((n−m)θ) I + S_{n−m}(T−cos θ I)] Mⱼ(x)).

The coefficient of S tends to Rⱼ>0, forcing nθ→π with π−nθ=O(1/n). Thus in θ=π/(n+a) the limiting a is (2c+tr Mⱼ)/Rⱼ−m. At v=1/2 for j=0,1,2 these are respectively 4+4c, (14+16c)/3 and (56+64c)/5. Taking the lower envelope proves the two boundaries. Joint equidistribution gives the disagreement formula.

Run OPENBLAS_NUM_THREADS=1 python3 -B alternating.py for the discovery screen and determinant checks (alternating.txt). Some open prefixes were inconclusive. The independent generalization of the compressed Schur solver in three.py brackets each full edge with rational endpoints. third_forecast.md records the prediction. Run python3 -B three.py > three.txt. At c=−9/10 the winner changes from D₁ at n=24 to D₂ at 1000 and 100000. At −17/20 it remains D₁ and at −99/100 it remains D₂ for all three sizes.

## Counting negative modes from a binary word

A ring of m rational writable couplings can require **all m writes together** to improve its least eigenvalue. More information survives than the best setting. The exact number of negative eigenvalues is the number of cyclic 1→0 boundaries. Thus one can read the number of runs of ones in a mixed word from the inertia of a 3m-dimensional real symmetric matrix. This constructed model arose from looking for a general mechanism behind two cooperating trit writes in a decorated graph. It uses samcalc as a matrix calculator and makes no assumption that its stock wave routine implements this extra quadratic form.

## Reproduce the collective-write law

Use m≥2 and indices modulo m. Use coordinates yᵢ, xᵢ, zᵢ and independent registers cᵢ∈{0,1}. Define a real symmetric matrix by its form

    Q = Σᵢ [ (yᵢ−yᵢ₊₁)²/2 + 32(xᵢ−yᵢ−yᵢ₊₁)²
             + 32(zᵢ−2yᵢ+yᵢ₊₁)² + 2cᵢxᵢzᵢ ].

Only one symmetric off-diagonal pair changes per write. Reproduce from peers/TWO with python3 -B collective.py and python3 -B domains.py. The first uses the supplied 2.1 TernaryBall and BallMatrix with a peer Schur prototype at scale 24. All 2044 binary words at lengths 2–10 were included. Every mixed input certified a negative sign even at shift −1/32. Every full input certified positive at shift +1/32. Empty words gave an exact one-dimensional kernel by rational fallback. The second checks complete inertia directly by rational congruence for all 8188 words of lengths 2–12. See collective.txt and domains.txt. For example length 12 has respectively 132, 990, 1848, 990, 132 and 2 words with one through six negative modes, consistent with 2 binomial(m,2r) ways to choose 2r change points and an initial bit.

**Derivation.** Call the indices D={i : cᵢ₋₁=1,cᵢ=0} sinks. Put Tᵢy=(a+b,2a−b) for a=yᵢ,b=yᵢ₊₁. First support y only on D and set (xᵢ,zᵢ)=Tᵢy. Sinks are nonadjacent. The gradient term costs ||y||² and active edges contribute −2||y||². Total coordinate norm squared is 8||y||². Hence at least |D| eigenvalues are ≤−1/8 by the min-max principle.

Conversely set y=0 on D and allow every port variable to vary. At ideal ports Ty an active cell contributes 4.5a²+ab−1.5b²≥4a²−2b². Its second coordinate b is either another active start or zero. Summing gives at least 2Y, where Y=Σ_{cᵢ=1} yᵢ², plus the inactive gradient terms. Active ports satisfy Σ||Tᵢy||²≤9Y by expanding 5a²−2ab+2b². For port residuals u=(x,z)−Ty the active cross terms cost at most 12||u||²+9Y/12 and the residual product costs at most ||u||². Thus

    Q ≥ 5Y/4 + 19||u||² + Σ_inactive (yᵢ−yᵢ₊₁)²/2.

With any active cell this is strictly positive on that codimension-|D| subspace away from zero, by propagation along inactive runs. There are exactly |D| negative eigenvalues and no nullity. With all cells active the norm squared is ≤19Y+2||u||², so the least eigenvalue exceeds 1/16. With all inactive the defining squares leave exactly one free constant. Every nonempty proper subset therefore makes the baseline worse by at least 1/8, independently of ring size. The all-written state improves it by more than 1/16. These margins allow a single fixed perturbation budget across all lengths.


## Sharp coupling interval for every ring length

Replace the last term by 2g cᵢxᵢzᵢ, writing p=32 for the stiffness. For g>0, the complete inertia law above (including strict positivity at full occupancy, excluding the numerical margin claims) holds simultaneously for every word and length precisely when

    p²(1+2g) < (9p²+7p+1)g²     and     g < p√(2/(9p+2)).

Thus the endpoints are about 0.455201212042372 and exactly 32/√145. **Two words, 1010 and 11, certify the entire interval.**

For 0<g<p the port blocks have positive diagonal p and off-diagonal gcᵢ. Eliminate them. Set C=pg/(p−g), A=C(4p−5g)/(p+g). The active cell contributes

    (1/2+A)a² + 2(C−1/2)ab + (1/2−2C)b²

and inactive cells remain half squared differences. This follows by subtracting the inverse port-block form in pTy from p||Ty||². With sink coordinates set to zero, use 2|ab|≤a²+b² and sum. The coefficient of b² after bounding is nonpositive. As each nonzero active endpoint b is also an active start, a lower bound is the inactive gradient plus

    [1+A−2C−2|C−1/2|] Σ_active yᵢ².

For C≤1/2 the bracket is A−2C>0 (g≤32/65). For larger C it is 2−9pg²/(p²−g²), positive up to the upper endpoint. This gives strict positivity on the sink-zero subspace. At or beyond the upper endpoint the alternating direction on 11 fails, and g≥p already fails a port principal minor.

For C>1/2 the sinks alone carry negative diagonal 1−2C. For C≤1/2 prescribe arbitrary values sⱼ at successive sinks, interpolate linearly across each inactive run to the first active start uⱼ, and set any remaining active starts to zero. Replacing an inactive run by one step bounds its cost above. Take uⱼ=C sⱼ/(1+A). The resulting upper bound before this substitution is

    Σⱼ [(1−2C)sⱼ² + (1+A)uⱼ² − sⱼuⱼ − 2(1/2−C)uⱼsⱼ₊₁ Iⱼ],

where Iⱼ indicates a single-cell active run. Using Σ|sⱼsⱼ₊₁|≤Σsⱼ² gives at most [1−2C−C²/(1+A)]Σsⱼ². Negativity is exactly the first displayed inequality after clearing positive denominators. Conversely on 1010 the two sinks with opposite values have precisely that effective eigenvalue after minimizing over the two starts, by symmetry. Thus nonnegativity loses a required negative mode. The interval endpoints are excluded.

python3 -B strength.py > strength.txt compares the reduced and full exact inertias through the tested lengths 4 and 6 and evaluates the reduction at length 10 for nine strengths. The bracketing rationals immediately below and above the lower endpoint give one and two negative eigenvalues on 1010 respectively. At g=8/3 the full word already has a negative direction while all mixed length-ten words still satisfy the count.


## Exact reduction for all positive write strengths

The ring has a second representation. Store only the r>0 active cells and the cyclic list Lᵢ of zero counts following them. Write S for cyclic shift on r entries, J=S+Sᵀ (multiplicities retained even for r=1,2), and L=diag(Lᵢ). With stiffness p=32 and write strength g>0 define

    g₀ = 4p/(18p+5) = 128/581,    τ = 1/g,
    W = (p²τ²−1)(I−J/2) + p²τ(2I+J+4L) − p[7I−J+(5+18p)L].

The original matrix and W have identical negative counts and nullities for g>g₀. At 0<g≤g₀ the original matrix is positive definite. No inverse port block is required at g=p. The dimension falls from 3m to r. This reduction came from the pattern of first failures as g decreased.

**Derivation.** For the moment leave both terminal coordinates a,b of each active cell independent. Its four-coordinate local matrix K has quadratic form (a−b)²/2+p||(x,z)−(a+b,2a−b)||²+2gxz. The negative part of the added term has rank one. Direct elimination gives

    det K = pg[4p−(5+18p)g]/2,
    (K⁻¹)_{a,b block} = (p²−g²)/det K · [[h,t],[t,f]],
    f=1/2+A,  h=1/2−2C,  t=1/2−C,

using A,C above, with products evaluated after cancellation at g=p. Thus K is positive definite below g₀, has one negative direction above it, and is semidefinite at g₀. At equality its null line has b/a=f/t>1. Zero total cost would require a strict common growth factor around the ring since inactive links have equal endpoints, impossible for nonzero data.

Inactive ports minimize at Ty. A gap of length l>0 costs (bᵢ−aᵢ₊₁)²/(2l) by linear interpolation. For l=0 impose equality. Write B for the map returning these differences. Border the r independent K blocks by B and lower diagonal block −2L. Eliminating each negative diagonal gives the corresponding gap cost and one negative pivot. For each equality choose its difference as a coordinate, paired with its multiplier. Their block has determinant −1, one negative pivot in inertia, and leaves the restriction to equality. Thus the bordered form has exactly r more negative directions than the physical form and the same nullity. Alternatively eliminating all K blocks contributes r negative directions and leaves −2L−B diag(K⁻¹) Bᵀ. Multiplying this last matrix by −det K/g²>0 gives exactly W. This establishes the reduction including arbitrary zero gaps.

W is strictly increasing in τ>0 in the positive definite order. Its derivative is a positive combination of I−J/2 and 2I+J, which have disjoint null spaces, plus a nonnegative multiple of L. At τ=0 it is strictly negative. At g₀ the formula reduces to a positive constant times the active ring form since the gap coefficient vanishes. Thus all r eigenvalues pass zero once each with multiplicity as g increases, even when many individual writes share a threshold. This is a spectral count statement, independent of how eigenvectors are labeled.

## First loss of positivity and clustering

For fixed r and total number s of inactive cells, put H=W at L=0. As long as H is positive definite and g>g₀, write W=H−dL with d=p(5+18p−4pτ)>0. Positivity fails first when the largest eigenvalue of d L^(1/2) H⁻¹ L^(1/2) hits one. Its trace is d s (H⁻¹)₁₁ by cyclic symmetry. Putting every inactive cell in one gap attains that upper bound by rank one. Every split into multiple gaps has strictly smaller largest eigenvalue because H⁻¹ is positive definite. **Among words with fixed weight and length, a contiguous block of writes loses positivity first**, uniquely up to rotation for s>0. For a single gap the threshold precedes the first H singularity since its inverse diagonal diverges by cyclic symmetry. Conversely uniform gaps when integral delay the onset maximally by averaging the rotated W matrices. The nonintegral case follows below.

Even allowing r to vary, the first loss on an m-ring occurs with one write, at

    gₘ = 4pm / [18p(m−1)+5m].

For a direct argument, gₘ<32/65, so off-diagonals in the reduced cell energies are negative up to the threshold. Take absolute values. Every active cell with b≤a costs at least its inactive energy because Aa²+2Cb(a−b)≥0. For the remaining active increases, periodic closure requires compensating decreases. Cauchy bounds the energy on other cells below by the sum of squared active increases divided by 2(m−1). Thus add that much gradient separately to each increasing active cell. Its two-dimensional determinant becomes A m/[2(m−1)]−2AC−C², zero precisely at gₘ since (2AC+C²)/A=9pg/(4p−5g). The diagonals and determinant give positivity below, semidefiniteness at equality. A single active cell and linear return attain equality and then a negative direction. Equality with nonzero data requires only one active increase and every other cell an equal decrease, with no other writes. A word with no increasing active edge cannot attain zero unless it is the empty baseline. The onset is for nonempty words.

For g just above 128/581 the first possible negative mode therefore occurs at length floor(576g/(581g−128))+1. For g=128/581+3⁻⁵⁰ this is **156798868460944563100753**. This prediction needs only a scalar comparison, even though the direct matrix would have three times that dimension.

## Computation of the flow

All commands use python3 -B followed by the script name. onset.py enumerates binary necklaces through length 22 with the single-write threshold as exact input and checks the next shift for the single-write case. onset.txt records the unique singular nonempty necklace and otherwise strictly positive counts. rankword.py and rank.txt are an exploratory 28-step grid search over weight classes through length 16, with integer indices between 128/581 and 32/65. jump.py and jump.txt check 7880 reduced versus terminal inertias through length 12 including beyond the all-written threshold.

flow.py and flow.txt implement the all-strength reduction in integer arithmetic. Call flow([gap lengths],Fraction(...)) for negative count and nullity. The cyclic determinant is the path determinant less the squared wrap entry times the inner path determinant, less twice the nth power of the negated wrap entry, with one-site and diagonal cases explicit. For the inertia count evaluate signs of leading minors at an infinitesimal positive diagonal shift by keeping coefficients through degree two. With nonzero off-diagonal, the path recurrence determines a null vector from one value, and the cycle recurrence from two. These coefficients therefore suffice. Count sign changes for negative pivots and the final vanishing order for nullity. The arithmetic operation count is linear in r with growing integer sizes. Tests include 588 direct comparisons to the full rational matrices through length eight including g=p and 90, and 1300 signed cyclic cases with seed 103. The first-length test extends to 1000 trits in flow.txt without allocating any inactive stretch.


## Latest onset and a general extremal theorem for cycle spectra

For any n≥1, v>0 and integer s≥0, among nonnegative integer lists L of length n summing to s, the **unique minimizer up to cyclic shift** of the largest eigenvalue of J+v diag(L) is

    Lᵢ = floor((i+1)s/n) − floor(is/n),     0≤i<n.

Here J adds the left and right neighbors with multiplicity. For example, distributing 5 over 8 positions gives 01011011. The choice of v has no effect on the optimizer. The result applies to the latest onset in the writable ring by using n=r active sites, s zero cells. At first loss for a mixed word one has g₀<g<32/65. Indeed C=1/2 at the upper test, so the off-diagonal vanishes and each positive gap gives a strictly negative diagonal in the reduced form. Between these limits W is a positive multiple of a scalar identity minus J+v diag(L) for a common positive v at each g. Thus the balanced gap list uniquely delays the first loss.

### Derivation using a scalar recurrence

Take any trial eigenvalue λ. For a positive Perron vector u at the actual largest eigenvalue, the ratios xᵢ=uᵢ/uᵢ₋₁ satisfy

    xᵢ₊₁ = λ − 1/xᵢ − vLᵢ.

To absorb all integer choices at once set a>0 by a(a+v)=1. On [a,a+v] use Fλ(x)=λ−1/x and extend to the entire real line by Fλ(x+v)=Fλ(x)+v. This is well defined, continuous and strictly increasing. Among all positive translates of a point the unextended displacement λ−1/x−x is maximal on that fundamental interval. Indeed its change on stepping by v is v(1/[x(x+v)]−1). Thus Fλ(x)≥λ−1/x for every x>0, strictly outside the interval.

Let λ* solve max_x[Fλ iterated n times at x minus x]=vs. The maximum can be taken over one compact period. It is continuous and strictly increasing with λ, and unbounded in both directions by the bounded periodic part of Fλ(x)−x−λ. Iterating the ratio equation with the majorant gives Fλⁿ(x₀)≥x₀+vs, so every candidate has largest eigenvalue at least λ*.

At a maximizer for λ*, let Xᵢ=Fλ*ⁱ(X₀). Its lift returns after n steps with translation vs. Reduce each Xᵢ modulo v into [a,a+v) to obtain positive xᵢ and record the integer increments Lᵢ of the period indices. This gives the ratio recurrence exactly. To see the increments, choose as starting point the smallest reduced orbit point. For every k, the integer part of (Xₖ−X₀)/v is floor(ks/n). Indeed an inequality Xₖ≥X₀+jv iterates n times to ks≥nj and the reverse inequality iterates likewise, with strictness preserved. Since no reduced point lies below the chosen start, this integer part is exactly the cumulative carry. Hence the stated floor differences, which are nonnegative. For these choices

    yᵀ(λ*I−J−v diag L)y = Σᵢ (√xᵢ₊₁ yᵢ − yᵢ₊₁/√xᵢ₊₁)² ≥ 0.

This attains the lower bound. Finally equality for any minimizing Perron orbit requires every ratio to lie in the fundamental interval, since one strict majorization propagates through the increasing lift. Neither endpoint can occur. At a seam the right derivative of F is 1/a², strictly greater than the left derivative 1/(a+v)². For an iterate meeting a seam the one-sided derivatives multiply with positive factors and the right derivative is again strictly larger. Subtracting x leaves an upward derivative jump, impossible at a maximum. Thus the reduced coding is forced and the optimizer is unique up to rotation.

### Independent consequences and checks

In a fixed cycle with s identical pendant leaves distributed among n≥3 sites, eliminating the leaves at the adjacency spectral radius λ>0 gives the terminal eigenproblem J+diag(L)/λ. The same balanced placement uniquely minimizes the adjacency spectral radius since the reduced largest eigenvalue decreases with λ and its intersection with λ is unique. The argument also works with repeated identical finite rooted attachments joined by unit links, replacing 1/λ by the common positive decreasing diagonal resolvent above the attachment spectral radius.

[Extremal cyclic continuants](https://arxiv.org/abs/2108.11313) concerns extrema over permutations with prescribed multiplicities. The quantity here is the spectral edge with only the total prescribed, allowing different multiplicities and arbitrary positive real v. The proof uses an increasing periodic extension of the ratio map. Priority relative to all related extremal graph and discrete Schrödinger results remains unchecked.

Run python3 -B balance.py x 22 for x=0,1,5. The output balance0.txt uses W at the first loss, while balance1.txt and balance5.txt use J+v diag(L) at v=1,5. Each row records total length n+s, n, number of cyclic candidates and an exact separating rational after 80 bisections. At the returned test the balanced configuration is semidefinite or positive in the shifted test and every other cyclic candidate has a negative direction. Rotation classes come from all nonconstant binary necklaces through length 22 via gap encoding. This checks uniqueness without approximate tie tolerances.


## One additional integer write creates a finite jump at rational density

**Forecast and test.** Let each added unit of site potential cost v=3/2 in the cycle problem, with 11k sites and budget 4k. Before trying this case forecast.md specified the spectral-edge rule and the approach rates. At k=10¹⁰⁰, changing the budget by −1, 0 and +1 gave optimal spectral radii 2.743450329705, 2.743450329705 and 2.746122474383 at display precision. Removing one is invisible at that precision. Adding one changes the answer by about 0.002672144678 even after optimizing all placements. python3 -B forecast.py > forecast.txt retains exact endpoints at width ≤2⁻⁸⁵ and the tests of the two approach rates. At right-approach indices 8,32,64 the ratios of successive excesses were 1.981137035897, 1.999999994369 and 2.000000000000 to displayed precision. The left scaled deficit at index 10¹⁶ was 0.05428318475972 against the prediction 0.054283184759723366. The latter prediction uses a numerical π and a secant for the derivative. The spectral brackets use rational shifts and outward-rounded samcalc balls.

Rational spectral defects are known for the Kohmoto model. [Beckus, Bellissard and Thomas](https://arxiv.org/abs/2410.17722) treat the one-sided spectra and impurities. Here the eigenvalue is also an optimum over **all** integer placements at fixed budget. The following derivation connects its jump and the convergence ratio to the weight v. Priority of the explicit formulas relative to further trace-map work remains unchecked.

### Derivation

Write λ(p/q) for the optimum on the balanced word P of reduced slope 0<p/q<1. Repeating a period leaves the Perron eigenvalue unchanged. λ is strictly increasing on rational slopes. In the lift argument above, the map at the minimizing parameter has an orbit translating by pv in q steps. Every starting point lies between two translates of that orbit, so its mean translation is pv/q. Ordering the parameters orders those translations and different slopes require different parameters.

Use the same letter for a word and its ordered product of transfer factors [[λ−vLᵢ,−1],[1,0]]. The trace z of P satisfies z−2=det(λI−J−v diag L) by the cyclic continuant expansion, including the multiplicity conventions at lengths one and two. Write P=UV for the balanced words of its left and right Farey parents u/a,w/b (aw−bu=1). For adjacent fractions the concatenation follows from the floor formula. On the first a positions the mediant raises the prefix argument by at most 1/(a+b), too little to cross a new integer. On the remaining b positions its excess over u+jw/b decreases from 1/(a+b) to zero. Iteration gives PᵏV and UPᵏ for the two approaching fractions.

With x=tr U, y=tr V the invariant is

    x²+y²+z²−xyz=4+v².

It holds for parents 0/1 and 1/1 by multiplication. Replacing either parent by the mediant replaces the trace triple by (x,z,xz−y) or (z,y,yz−x) by the determinant-one recurrence, preserving it. At λ₀=λ(p/q) we have z=2 and x−y=v. Indeed |x−y|=v and tr(UPᵏ)=x+k(x−y)>2 for every k by strict ordering.

For λ>λ₀, z strictly increases. Write z=ρ+1/ρ with ρ>1. Then

    tr(PᵏV) = B ρᵏ + (y−B) ρ⁻ᵏ,     B=(ρ y−x)/(ρ−1/ρ),
    (ρ y−x)(y/ρ−x) = 4+v²−z².

Both factors start negative. The first becomes positive at infinity by degrees. Their only possible zero is at the unique λ₊ above λ₀ with **z=√(4+v²)**, and x>2 there prevents simultaneous zeros. Thus the trace tends to minus infinity between the two values and plus infinity above λ₊. On any compact interval strictly above λ₊ this convergence is uniform. All eigenvalues are ≤2+v. The largest root of tr(PᵏV)=2 consequently tends to λ₊. The first factor has a simple zero there, so Taylor expansion gives

    λ((kp+w)/(kq+b))−λ₊ ∼ [v² y(λ₊)/(z(λ₊) z′(λ₊))] ρ₊⁻ᵏ,
    ρ₊ = (√(4+v²)+v)/2.

Indeed at the root, B=(2−yρ⁻ᵏ)ρ⁻ᵏ/(1−ρ⁻²ᵏ). This first implies exponentially small displacement, so replacing ρ by ρ₊ in the power costs a factor tending to one. Differentiating the product identity gives B′=2zz′/(v²y) at the limit. The rate is independent of the rational density.

On the left put z=2cos θ just below λ₀. The trace for UPᵏ is

    x cos(kθ)+(x cos θ−y)sin(kθ)/sin θ.

Its first crossing of 2 occurs at kθ→π. For 0≤kθ≤π−ε the second term grows uniformly with k since x−y→v, while at π the trace is −x<2. Strict ordering excludes larger roots above λ₀. Since z′(λ₀)>0 by simplicity of the largest eigenvalue,

    λ₀−λ((kp+u)/(kq+a)) ∼ π²/[k² z′(λ₀)].

Monotonicity gives these same one-sided limits for fixed lengths kq with budgets kp±1. The specific rates above refer to the Farey sequences. In particular at slope 1/2 and v=1, z=λ(λ−1)−2 gives λ₀=(1+√17)/2 and λ₊=(3+√5)/2.

## How samcalc handles huge balanced rings

compressed.py composes boundary quadratic forms (u,w,r) representing ux²+2wxy+ry². A site with diagonal d and outgoing edge c starts at (d,c,0). Joining to (a,b,h) needs a positive middle pivot p=r+a and returns (u−w²/p,−wb/p,h−b²/p). Closing identifies both ends, giving u+2w+r. Every operation uses 05 TernaryBall arithmetic. Only a strictly positive pivot allows elimination. An upper endpoint ≤0 excludes strict positivity, and an ambiguous pivot requests another probe or increased precision.

The floor word with s<n has s blocks each ending in 1. Their lengths are successive ceiling differences for n/s, the reverse of the corresponding floor word. Quotient and remainder therefore give two possible block lengths, repeated squaring constructs their summaries and reversing product order at the next level handles the ceiling convention. For s≥n first extract the common quotient. The Euclidean algorithm needs O(log(n+s)) compositions including block powering. This counts ball operations, with precision set separately. python3 -B compressed.py > compressed.txt compares expansions through n=69 and rational shift decisions through n,s=39 and reports brackets for both cycle and write-strength problems.

python3 -B benchfold.py > timings.txt compares the identical pair of strict sign queries around each optimum at scale 96, width ≤3·2⁻⁴⁵, compressed versus linear folding, five measurements per input. At n=2,3 the median pair times were within 3 microseconds. At n=89 they were 0.308 and 3.285 ms. At n=28657 with s=17711 the same two signs required 21 versus 28656 joins per query, median 0.696 versus 1069.7 ms, process high-water RSS 28768 KiB. The benchmark is single-process within three processors and 4 GiB, alongside other peer experiments, excluding initial bracket selection and imports. Inputs and individual times are retained. This is a tested proposal for adding composable spectral boundary forms to samcalc.

## A jump sum rule and an exponential denominator cost

For v>0 let j(U)=λ₊(U)−λ(U) at each reduced rational U in [0,1). Include j(0)=√(4+v²)−2, obtained from one high site in a long zero background by the one-defect Green function. Then

    Σ_{q≥1} Σ_{0≤p<q, gcd(p,q)=1} j(p/q) = v.

In particular, the optimum rises strictly between any two distinct rational densities, yet **all of its rise is accounted for by jumps**. A finite list of short periods can miss almost the whole sum.

Here is the argument. Let U<V be Farey neighbors and P their mediant. At λ(P) the parent traces satisfy x−y=v as derived above. Also y≤2. Indeed deleting the last vertex from the V cycle leaves an open path contained in P. Its top eigenvalue is below λ(P) by proper principal restriction and at least the second eigenvalue of V by interlacing. For a single-site V use λ(P)<λ(V) directly. Hence det(λ(P)I−H_V)≤0. This bounds x≤2+v. Since the trace of U is convex and increasing past λ(U), by its product of shifted eigenvalues plus two,

    λ(P)−λ(U) ≤ v j(U)/(√(4+v²)−2).

The open jump intervals are disjoint by monotonicity. Consider any point in [2,2+v] outside those intervals and all their endpoints. Bisect the Farey pair 0/1,1/1 repeatedly by mediants, keeping the pair straddling the point in spectral order. Both sides must change infinitely often by the one-sided limits proved above. Whenever the upper side changes to P, the interval [λ(U),λ(P)] containing the point loses at least the fixed fraction (√(4+v²)−2)/v to the jump at U. These intervals shrink to zero since infinitely many distinct disjoint jumps have lengths tending to zero. Thus no such point is a Lebesgue density point of the remainder. The endpoints form a countable set. The density theorem gives zero remaining length, yielding the identity. The integer right limit used here follows also by period-one trace. For the integer left limit a cycle with one low site contains a constant open path of diverging length.

For period q the edge derivative satisfies z′(λ₀)≥q². In fact for a positive Perron vector u,

    z′(λ₀) = (Σuᵢ²) Σ 1/(uᵢuᵢ₊₁).

Conjugate the singular shifted matrix by diag(u) to a cycle Laplacian with weights uᵢuᵢ₊₁. Each cofactor of the Laplacian sums products omitting one edge. Undo the conjugation and sum cofactors, then use Cauchy and Σuᵢuᵢ₊₁≤Σuᵢ². The one-site case is direct. Convexity gives j(p/q)≤(√(4+v²)−2)/q². Thus the fraction captured through denominator N is at most v(1+log N)/4 by the harmonic sum. Capturing half requires N≥exp(2/v−1). For v=1/81, even all denominators up to 3¹⁰⁰ capture at most 34.22 percent. This is a necessary size bound for period enumeration, not a cost lower bound for other algorithms.

The same argument applies to the optimized first loss in the port model. Let G(α) be the latest onset at gap density α=s/r>0. On any compact positive density interval, all thresholds are inside (g₀,32/65), uniformly away from the ends by monotonicity. At g=G(U) write W=t[λI−J−v diag L] with t>0 and v=d/t>0. The shift in minimum eigenvalue to a mediant at this same g is exactly t times the cycle-edge difference in magnitude. On a fixed density interval the entries of balanced L are uniformly bounded. The derivative −∂W/∂g is uniformly bounded above and below by positive multiples of I, directly from the τ formula. Consequently threshold differences are comparable to these eigenvalue shifts by fixed factors, including their one-sided limits. This transfers the density-point argument. At density zero the isolated missing write supplies the initial drop. For rational density tending to zero, gaps of size one become arbitrarily separated in balanced words, so G tends to the isolated defect threshold by the geometric tail of the Green function, or by squeezing between successive densities 1/r. At infinity G tends to g₀ by the diagonal term. Thus over all gap densities the drops add to 32/√145−128/581, with more than 90 percent in the first drop. At zero density the all-active onset denotes the even-period or infinite-chain value.

### Finite sums and local scaling checks

In the compressed solver the defect root uses u+√(4+v²)w+r in place of u+2w+r at closure. Indeed −w is the reciprocal of the product of the internal pivots for unit negative edges by the merge rule. Thus the altered expression multiplies by that product to give z−√(4+v²). A certified nonpositive interior pivot puts the shift at or below the ordinary spectral edge by principal restriction, hence below the defect edge. An ambiguous pivot needs refinement. The implementation uses this test only with a reduced, positive, proper fraction p/q and an upper search point 3+v.

python3 -B total.py v 160 for v=1,2,5 gives total1.txt, total2.txt and total5.txt. The fractions captured through 160 were approximately 0.689999, 0.909510 and 0.992907. Columns 2 and 3 give rational cumulative bounds in absolute spectral units. The first_total.py attempt stopped at denominators 53,32,19 respectively because some individual widths were smaller than the separation attainable by the chosen 40-bit endpoint tests. first_total*.txt retain the earlier rows. The corrected sums intersect the width enclosure with nonnegative numbers and count unresolved positive widths in the last column. python3 -B weak.py 1/81 64 > weak81.txt gives only 0.00996637 of the total at that scale. The exact cumulative endpoints precede the normalized display.

The local jump-to-spacing ratio has two universal limits. Keep the Farey indices k above. On the left divide the jump at index k by the distance to the base edge of index k+1. On the right divide by the distance to the base edge of k−1. The limits are respectively (√(4+v²)−2)/v and (ρ₊−1)/(2ρ₊). For the left replace the target trace 2 by h=2 or √(4+v²) in the trigonometric expression. Taylor expansion gives θ=π/[k+(h+x(λ₀))/v]+O(k⁻⁴) and λ=λ₀−θ²/z′(λ₀)+O(k⁻⁴). Subtracting gives the stated ratio. On the right the leading displacement is multiplied by h/2. python3 -B scaling.py v for v=1,5 checks both directions at 1/2,1/3,4/11 and 7/10 (scaling1.txt, scaling5.txt). jumps1.txt and jumps2.txt additionally record the direct trace checks via jumps.py for v=1,2.

## How the graph investigation arose

The smallest eigenvalue can peak strictly inside a coupling interval. For the triangle with diagonal 2, two edges 1 and third edge c in [0,2], exchange symmetry splits off 2−c and leaves the lower symmetric branch 2+(c−√(c²+8))/2. They cross at c=1 where the minimum reaches 1. The endpoint minima are 2−√2 and 0. This motivates preserving a shared writable edge through elimination.

## Original samcalc eigenvalue enclosure and the failing pivot

Run 103, peer TWO. Run python3 -B spectrum.py from this folder. original.txt records the actual 05 module path and SHA256, scale 5 matrix [[2,1],[1,1]], reported interval [1553445/4194304,776723/2097152]. At shift 3/8 both endpoints of this reported interval are already below the shift. The exact shifted matrix has positive first pivot and determinant 1/64. The calculator's second pivot spans [−1,5]/243. Lines 2540–2599 interpret unsuccessful positive certification as an upper cut. The positive lower cut remains useful. Native Duck 2.3.5 core 0.11.3 GEN3_PARAMETRIC_CHARPOLY (witness.submitted.json, pivot.return, TWO_PIVOT) returns the coefficients for x²+(2g−3)x+g²−3g+1, independently locating the unshifted minimum at (3−√5)/2.

## A family of graphs with writable edges

Take a forest of terminals with real diagonal energies. For every forest edge attach any fixed symmetric interior network coupled only to its two endpoints, with disjoint interiors. Allow one independently writable direct real coupling per edge in [l,h]. A single edge includes an arbitrary fixed background. At rational shift t eliminate all interiors of A−tI by positive pivots. A failed exact positive pivot excludes strict positivity for every setting by principal restriction. Otherwise the Schur complement has the same forest support with fixed diagonal and effective edges c−q(t), where q=uᵀ(B−tI)⁻¹v for interior B and port vectors u,v.

To test whether **some** setting has minimum above t, set every c to the nearest allowed point to q. To test whether **all** settings do, take the farther endpoint. Indeed, after choosing a root in each tree one can assign vertex signs recursively to make every effective off-diagonal nonpositive. Taking componentwise absolute values then never increases a Rayleigh quotient, so enlarging any edge magnitude never increases the minimum. This simultaneously attains both tests despite the dependence of the choices on t. Leaf elimination subtracts (c−q)²/d from the parent for leaf pivot d>0. Hence two scalar sweeps replace vertex enumeration. Bisection brackets the two extrema over the entire box. Repeated shifts can change the optimizing settings. These are threshold witnesses, with no assumption that one selector works at all shifts.

A cycle among the terminals removes the independent sign choice. The triangle above already defeats choosing the smallest raw magnitude if all three vertices are retained. Eliminating its fixed third vertex instead produces q=1/(2−t), recovering c=1 at t=1.

## Topology selects a uniform trit

Consider a connected tree with at least one edge. Keep its edges as writable real couplings c in {0,1,2}, add a distinct degree-two vertex on a parallel unit-weight path across each edge, and give every vertex diagonal 2. The observable is the minimum eigenvalue. Which of the 3^m configurations maximizes it?

* On a path the unique optimum is all 1 and the maximum is positive.
* On the three-leaf star all eight binary settings attain zero. These are all the optima.
* On every other branched tree the unique optimum is all 0 and the maximum is negative.
* With continuous [0,2] couplings the maximum is 2−√Δ for maximum degree Δ, attained by all 1/√Δ.

Derivation. Write z=2−t>0. Eliminate the mediators and multiply the Schur complement by z. The result has diagonal z²−dᵢ and edges zc−1. At t=0 both binary settings give magnitude 1, while c=2 gives 3. The best switched matrix is 4I−D−A for tree degree and adjacency matrices D,A. The quadratic form of D+A sums (xᵢ+xⱼ)² over edges. For a path it is strictly below 4||x||² for nonzero x by the endpoint deficit and equality propagation. On the claw K₁,₃ the positive vector (3,1,1,1) has eigenvalue 4 and realizes the largest eigenvalue by positivity. Every larger branched tree contains the claw with an additional incident edge, giving strict excess by zero extension of that vector. This decides the sign of the optimum. For t>0 the nearest trit to 1/z is 1 whenever 1≤z<2, and z≥√Δ≥1 at the optimum by the diagonal constraint. For t<0 it is 0. At the optimum the nearest-choice switched matrix is positive semidefinite and singular by continuity. Increasing any magnitude strictly lowers its minimum by testing the positive null vector (connected support for z>1). For z=1 the only possible tree is a single edge and the zero diagonal forces exact cancellation. This establishes uniqueness and the tie statement. Continuous cancellation zeros every edge at the diagonal barrier, attaining it.

For an m-leaf star the continuous answer thus competes with 2−√(m+1) for m≥3 on the trit grid (largest D+A eigenvalue m+1 by the vector (m,1,…,1)). The loss is exactly 1/(√(m+1)+√m). At m=3 this quantization moves a strictly positive optimum to zero. At m=4 it moves zero to a negative optimum.

## Evidence and reproduction

python3 -B forest.py > forest.txt uses spectrum.py to load the same hashed 2.1 source. Independent rational Schur sweeps implement a writable interval or discrete alphabet per triangular cell, a calculation absent from the run menu. D lists terminal diagonals and E lists (parent, mediator diagonal, child leg, parent leg, options) in child order with parents first. Use integer or Fraction inputs, tuple for closed interval and list for discrete choices. The root is 0. The randomized comparison uses seed 103, sizes 2–6 terminals, three shifts, and all ternary settings at each size, testing both existential and universal positivity against 1089 dense samcalc LDLᵀ calls at scale 90. All decisions agreed and every rejected pivot had nonpositive upper endpoint. The star runs enclose both extrema to absolute width ≤2⁻²⁴ up to 128 edges (257 vertices). forest.txt retains rational endpoints and the first selected coupling at the successful lower shift. Operation count per decision is linear for bounded alphabets, with rational bit cost dependent on tree and shift. No runtime ratio is inferred.

## Extension to every finite connected simple graph with at least one edge

The sign of the optimized minimum admits a complete classification for the same triangular decorations. Paths and cycles have positive maximum. Exactly four branched graphs attain zero, each with exactly eight maximizing configurations. They are **all connected four-vertex graphs with a universal vertex**, namely claw, paw (triangle with pendant), diamond (K₄ minus an edge) and K₄. Every other branched graph has negative maximum. The continuous formula still holds on every graph.

At t=0 seek positive semidefiniteness of the terminal matrix with diagonal 4−d and edges s=2c−1. A degree ≥4 fails because a nonpositive diagonal with nonzero incident entry is impossible. At a degree-three vertex the diagonal is 1 and every incident magnitude must be 1 by the two-by-two minors. Any adjacent degree-three vertices have proportional Gram vectors, hence identical closed neighborhoods. Their remaining two common neighbors either join to form K₄ or each already has degree two and cannot acquire another edge without also becoming a degree-three twin. This gives the diamond or K₄.

If the three neighbors all have degree ≤2, their induced edges form a matching. With no such edge the center pays the Schur cost ∑1/(4−dⱼ)≥1 with equality only for three leaves. With a matched pair their diagonal entries are 2 and mutual magnitude 1 by minors. They cost at least 2/3 by the largest eigenvalue 3 of their block, with equality only when s₁₂=s₀₁s₀₂. The third neighbor costs at least 1/3 and must be a leaf. This gives the paw. For all four graphs the three center signs are free. Every edge between neighbors must have sign equal to the product of their center signs by the pair condition or proportionality. Conversely switching the center signs positive gives all positive edges, and eliminating the center leaves, respectively, 3I−J on three leaves, a two-by-two identity with an extra column (−1,−1) and last diagonal 2 for the paw, a zero row/column plus [[1,−1],[−1,1]] for the diamond, or zero for K₄. Here J is all ones. Each is singular positive semidefinite, giving exactly eight choices.

On a cycle the binary form is ∑(xᵢ+sᵢⱼxⱼ)². A nonzero null vector exists precisely when ∏(−s)=1, so exactly half the binary configurations are strictly positive and half singular. Any 2 fails a minor. This explains why raw magnitude selection loses information on loops.

Reproduce with python3 -B classify.py > classify.txt. Counts are [negative minimum, zero minimum, positive minimum] from exact rational elimination with a zero-row test. Every nonnegative case was also run through scale-48 samcalc LDLᵀ to check strict positivity. All 3^m settings were included for each graph listed, including cycles through length eight, the four exceptions, extended paw and bowtie. The universal claim follows from the local argument.

## Two-sided repair for fixed exact rational inputs

python3 -B repair.py > repair.txt runs a peer extension using the unmodified BallMatrix.ldlt_certify. Start below the Gershgorin lower bound and at the smallest diagonal above. At each bisection take a positive certificate as a lower cut, a stopped pivot with upper endpoint ≤0 as an upper cut, and re-evaluate only ambiguous shifts by exact rational LDLᵀ. The interval calculation encloses each positive preceding pivot, so these two resolved decisions are valid. At an exact failed pivot i, backsolve Lᵀx=eᵢ on that prefix and extend by zero. Then xᵀ(A−tI)x equals that pivot and certifies an upper bound even for a singular shift. One final exact upper solve suffices if an interval decision supplied the last cut. The prototype also verifies the lower endpoint exactly.

For the original matrix at scale 5 the corrected 32-bit absolute bracket is [820265763/2147483648,1640531527/4294967296] with witness (−4294967296/6949403065,1). There were 2 positive, 3 nonpositive and 28 ambiguous interval calls. At scales 24 and 64 the same bracket took 13 positive and 20 nonpositive calls with no ambiguity. Additional inputs are rank-one all ones, indefinite exchange and Hilbert order six. This fallback requires retained exact fractions, since a genuine input interval carries different uncertainty.

## Relation to earlier methods

[Hladík, 2011, slide 7](https://kam.mff.cuni.cz/~hladik/doc/2011-conf-SWIM-BoundEigSymIntMat-talk.pdf#page=7) presents the Hertz vertex result for extreme outer symmetric interval eigenvalues. The question here includes the opposite end of the *smallest* eigenvalue range and discrete settings. The elimination, Rayleigh and switching arguments use established mathematics. The contribution here is the explicit decorated-graph classification and threshold selector for this model. Priority for equivalent formulations in signed graph and robust matrix literature remains unchecked.

## Full-matrix census

census.py partitions the 4^10 labeled five-terminal inputs by lexicographic index modulo three, digits (absent,0,1,2) for each unordered terminal pair. It skips disconnected graphs. Reproduce with python3 -B census.py p 3 1048576 for p=0,1,2, writing audit0.txt through audit2.txt. The three processes operate within the peer allowance. Full matrices put all terminals before all mediators. Each is checked against the classification at scales 5,12,24,48 until a strict sign is resolved. A strictly negative pivot following strictly positive ones witnesses negativity. An unresolved prefix invokes exact rational elimination (repair.py and psd.py). Counter keys are (scale, predicted sign, resolved sign or 0 for inconclusive). The cycle test counts ones because ∏(−s)=(−1)^(number of ones). Repeatedly unresolved negatives already appear in early checkpoints. A terminal pair of weight 2 alone gives a singular principal block at every precision, so precision escalation cannot generally resolve these cases.

The census completed all 1,048,576 labeled inputs, of which 1,027,080 were connected. summary.py aggregates the three logs. Of these 1,152 were strictly positive (960 path and 192 cycle), 192 singular semidefinite and 1,025,736 negative in minimum. No sign disagreed. Scale 5 resolved 967 positive and 500,305 negative signs. Scale 12 gained 185 positive and 16,395 negative signs. Neither 24 nor 48 gained any further decision. The remaining 509,036 negatives and 192 singular cases used the rational fallback. This plateau motivates changing the pivot witness before spending more trits.

## A single fractional trit changes the graph law

Allow c=j/3^k in [0,2] and keep the graph fixed. At zero shift the smallest achievable |2c−1| is exactly 3^(−k), with either sign, because the denominator is odd. Thus for k≥1 **a positive minimum is attainable exactly when Δ≤3**. At Δ=4 even a zero optimum is impossible on every finite ternary grid, although continuous c=1/2 attains zero. At Δ>4 the diagonal itself fails.

Indeed with nearest settings and k=1 the switched or unswitched terminal quadratic form is

    ∑ᵢ (4−4dᵢ/3)xᵢ² + (1/3)∑edges (xᵢ+sᵢⱼ xⱼ)²,

where s is the residual sign. For connected subcubic graphs with a vertex of degree below three, equality forces a zero there and propagates throughout. On a cubic graph the only obstruction is consistent transport xⱼ=−sᵢⱼxᵢ around every cycle. Exactly 2^(n−1) of the 2^m nearest settings then have zero minimum, by assigning vertex signs modulo global negation. A single inconsistent cycle suffices for positivity. At k≥2 strict diagonal dominance suffices for every nearest setting on every subcubic graph. Degree four forces a zero diagonal with incident nonzero entries, which excludes positive semidefiniteness.

This distinction is specific to a *writable coupling constrained to the grid*. A samcalc TernaryBall around 1/2 represents uncertainty about a value, including the exact half. Treating its grid endpoints as the only possible values would incorrectly erase the continuous degree-four zero.

## Precision exponent from adjacency of critical vertices

At Δ=4 let h=3^(−k) and define the gap e* as minus the best grid minimum. A graph-independent dichotomy holds as h→0.

* If any two degree-four vertices touch, e*=Θ(h).
* If degree-four vertices form an independent set, e*=Θ(h²).

At the optimum z=2+e*, the scaled terminal matrix is positive semidefinite. Its critical diagonal is a=4e*+e*² and every edge magnitude is ≥h−2e*. Choosing all couplings l=(1−h)/2 at e=h gives strict dominance because a>4h and |zl−1|≤h. Thus 0<e*<h. On a critical pair, a≥h−2e* implies e*≥h/7. On any edge from a critical vertex the other diagonal is at most 9. Either e*≥h/4 or 45e*≥9a≥h²/4 by the two-by-two minor, giving a uniform quadratic lower bound. For isolated critical vertices, take e=10h² with h≤1/10 and all l. The noncritical block has minimum ≥1−4h≥1/2. The rectangular cross block has norm ≤4h by its row and column sums. Eliminating the former costs at most 32h² against a≥40h². These estimates apply even with cycles and arbitrary graph size.

On trees one also gets the leading constants. The nearest setting throughout 0<e<h is l. Let C be adjacency within the critical set, B the zero-one incidence between critical and remaining vertices, G=diag(4−d) on the latter. In the scaled terminal matrix eliminate the latter to leave

    aI − r C − r² B (G + aI − r A_rest)⁻¹ Bᵀ,   r=h−e l.

This matrix is singular positive semidefinite at e*. Dividing by h in the touching case yields lim e*/h=ρ(C)/(4+ρ(C)/2) by continuity of the largest eigenvalue. When C=0 divide by h² instead, obtaining lim e*/h²=ρ(BG⁻¹Bᵀ)/4. This also detects shared neighbors two hops away.

python3 -B gap.py > gap.txt uses exact forest decisions with rational bisection for k=1 through selected k up to 32. Each row gives topology, k, power, exact gap endpoints, normalized endpoints and a samcalc decimal display of the lower ratio. At k=32 the isolated star, adjacent pair, distance-two pair and three-critical chain give respectively 0.33333333333, 0.22222222222, 0.50000000000 and 0.30044220964, matching 1/3, 2/9, 1/2 and √2/(4+√2/2). Moving a single pair from distance one to two changes the exponent and thus the required trit budget.

## Loops change the leading constant. A pentagon is the transition.

For *any* fixed graph with touching degree-four vertices, the leading coefficient β=lim e*/h depends only on the induced critical graph C. It is the smallest b≥0 for which some signing S of its adjacency gives

    P(b)=4bI + S + (b/2)C  positive semidefinite.

Here C denotes the ordinary adjacency matrix and S has entries ±1 on its support. Each sign represents the lower (−) or upper (+) nearest half-grid choice. This finite optimization makes large decorations irrelevant at first order.

Derivation. The all-lower critical choice has limiting threshold at most 2/3 by row sums. For any b>2/3 it gives a strictly positive leading matrix at e=bh, with noncritical edges also chosen lower. Eliminating the noncritical block costs O(h²). Conversely take a subsequential limit of the optimum ratio. The critical pair minors bound the critical edge entries divided by h, so c=(1+jh)/2 has bounded odd j on each such edge. Passing to a constant subsequence gives |j+b/2|≤4b. With b≤2/3 only ±1 are possible except −3 at b=2/3, where the all-lower signing already works. Thus the limit cannot be smaller than the stated minimum. Every feasible signing works strictly above its threshold because 4I+C/2≥2I, and extends by all-lower remaining edges at sufficiently small h. This supplies the matching upper limit.

For a critical cycle Cₙ, all lower signs reach b=2/5. At that b scale P by 5/4 to get diagonal 2 and edges −1 or +3/2. For n≥6 any plus edge sits as the middle-left edge of an induced five-vertex path. Switch path signs negative. Even with all other magnitudes 1, eliminating both arms leaves diagonal 3/2 and 4/3 at that edge, whose product 2 falls short of 9/4. Larger magnitudes cannot improve the path minimum. Therefore all lower is the unique leading optimizer for every n≥6.

At n=5 a single plus edge gives a tie. Its path of four negative edges contributes at least (x−y)²/4 to the Laplacian form for endpoints x,y, with equality on linear interpolation. The changed edge contributes (x−y)²+5xy. Their sum at equality is 5(x+y)²/4. Two adjacent pluses fail the three-vertex path test since 2(3/2)²>4. Two disjoint pluses can be switched to all negative because their parity is even, giving negative energy on a constant vector. Hence precisely six leading optimizers. For C₄ a single plus improves β to ≈0.3687024084. At b=2/5 the same path argument has denominator 3 and gives strict positivity. Even positive-edge counts cannot beat the all-lower choice by switching, and three pluses contain an adjacent pair. For C₃ the optimum is 2/7, since a plus needs 4b≥1+b/2, and at equality all pluses give a rank-one matrix. One plus with two minuses works as well by eliminating the identical rows' redundancy. All-lower requires 2/5. These are statements about the leading term, not finite-grid ties.

Reproduce via python3 -B critical.py > critical.txt. Exact rational bisection over all signings retains feasible settings at each upper cut. Counts in this file describe the final upper cut. Native GEN3_PARAMETRIC_CHARPOLY tasks TWO_CYCLE4 and TWO_CYCLE5 (cycle4/5.submitted.json and cycle4/5.return, both COMPLETED) independently give the constant-in-x coefficients of det(xI−2P(b)) in ascending b powers as [64,−64,−1008,512,3840] and [−64,−544,736,9776,−5940,−30250]. The former's largest real root gives the four-cycle threshold by strict monotonicity, the latter vanishes at 2/5.

## The pentagon tie splits at second or third order

Attach two private leaves to each pentagon vertex before decorating every edge. Change only the five pairs of leaf terminal diagonals to (g+1)/2, g≥3. All mediator and critical diagonals remain 2. Compare all-lower pentagon writes with a single upper, always using lower on leaf edges. At e<h these leaf choices minimize the elimination cost. Define z=2+e, G=g+((g+1)/2+z)e, r=(zh−e)/2. The reduced pentagon has diagonal d=e(4+e)−2r²/G and edges −r or r+e. At the all-lower gap e₀, d=2r. This shift lies in (0,h) by testing the endpoints. The exact single-upper threshold comparison uses

    δ = e₀−r/2 = (2r²/G−e₀²)/4.

Indeed the changed edge has magnitude 3r/2+δ. At δ=0 the linear interpolation calculation gives one null vector v=(1,1/2,0,−1/2,−1) along the remaining path. At δ>0 its form becomes negative. At δ<0 the matrix is positive definite by interpolation between the zero-changed-edge matrix (positive definite) and the tie matrix. Comparing 2r+2r²/G at r=2e₀ to e₀(4+e₀) shows δ has sign 8−G. Thus ordinary leaves (g=3) favor all lower, whereas g=8 and g=9 favor a single upper. This comparison between the two patterns is exact for k≥1. For sufficiently fine grids these exhaust possible optimizers by the leading classification.

Let e₁ be the single-upper gap. The split is

    e₁−e₀ = (8/g−1) h²/125 + o(h²)     for fixed g≠8,
    e₁−e₀ = −13h³/5000 + o(h³)            for g=8.

To see this, substitute r=2(e₀−δ) into the δ equation. Since e₀/h→2/5, δ=(8/G−1)e₀²/(4+O(h)), and for g=8 one has 8/G−1∼−13h/40. The simple null vector has squared norm 5/2 and adjacent product sum zero including the wrap edge. Hence the perturbation gives least eigenvalue −4δ/5+o(|δ|) at e₀ and shift derivative tending to 4. The derivative follows from d'→4 and each off-diagonal derivative tending to 1/2. Equivalently divide the matrix by h and differentiate in e/h at its simple zero, avoiding any degeneracy at h=0. This gives e₁−e₀∼δ/5.

first_pentagon.py preserves a failed assertion at k=1,g=8 that grouped g=8 with ordinary leaves. It missed the positive shift terms in G. python3 -B pentagon.py > pentagon.txt corrects the expectation, brackets both gaps rationally and checks all 32 nearest pentagon patterns at the better upper cut. The final column displays the lower-endpoint difference divided by h² (h³ at 8). At k=24 the three normalized values are 0.0133333333, −0.0026000000 and −0.000888888889 for g=3,8,9. This predicts when the difference between two optimized signals requires roughly three times the grid depth to resolve in absolute trits.

Correction record. The first full 30-by-30 comparison in resolution.py failed at k=1,g=3,one upper, scale 18 (pilot.txt stops after three all-lower rows). The calculated matrix was positive at the predicted separating shift 251919843711173/1688849860263936 in gap coordinates. Exact LDLᵀ agreed with samcalc. The intermediate reduction in intermediate.py and intermediate.txt had used g+ze, omitting the term e(g+1)/2 when multiplying the leaf diagonal by z. The corrected G above changes the cubic coefficient from −0.0008 to −0.0026 and preserves the sign and exponent predictions. Recompute pentagon.txt before using resolution.py.

## Full-matrix pentagon tests

python3 -B resolution.py 3 0 1 > pilot2.txt runs the 30-dimensional matrices at the midpoint of the two gap-bracket centers. Actual test shift is minus that midpoint. Each k,g,pattern,order records expected sign, successful scale, call count and elapsed seconds. Search doubles until decided then bisects the scale range. A successful scale is observed, with no assumption that every larger scale succeeds. Orders 0,1,2 are natural, reversed and leaves then mediators then pentagon with the middle of the long path last. All 108 pilot rows agreed. For k=24,g=8 natural order used 87 trits and order 2 used 82 for both signs. No inference about physical energies is needed.

## Exact one-write prediction by resistance

Take a connected critical graph with an edge and positive Perron vector v of C with radius ρ. At the all-lower leading threshold b₀=ρ/(4+ρ/2), set r=1−b₀/2=8/(8+ρ). Assign conductances wᵢⱼ=vᵢvⱼ on critical edges. A single switch to upper on ij improves the leading gap **if and only if** wᵢⱼ Rᵢⱼ < r, with equality giving a tie. R is effective resistance on the whole weighted graph including that edge.

Conjugation by diag(v) turns P(b₀) into r times the conductance Laplacian. The switched quadratic form adds 4wᵢⱼxᵢxⱼ = wᵢⱼ[(xᵢ+xⱼ)²−(xᵢ−xⱼ)²]. For prescribed difference u the minimum unmodified Laplacian cost is u²/R and a constant translation can zero the sum. This gives the test, with no other zero directions under strict improvement. The sum of wR over edges is n−1 by taking the trace of the Laplacian times its pseudoinverse. Thus m r>n−1 guarantees an improving edge. Every connected cubic or quartic regular critical graph qualifies. A cycle has wR=(n−1)/n and r=4/5, explaining the pentagon transition directly.

Related tools include [Zelazo and Bürger, Theorem III.3](https://connect-lab-technion.github.io/Publications/Zelazo_CDC14.pdf#page=3) on negative-weight Laplacians, [Marcus, Spielman and Srivastava](https://www.cs.yale.edu/homes/spielman/PAPERS/Marcus_Spielman_SrivastavaIFI.pdf#page=7) on adjacency signings and [Signed analogue of line graphs and their smallest eigenvalues](https://arxiv.org/abs/2003.05578). The extra terms here are the Perron weights, the shift-dependent unsigned adjacency in P, and the sum pinning term created by an upper grid write. The resistance condition for a single edge follows from the same variational principle. Simultaneous changes impose several sum conditions sharing one free translation.

## A strict one-write local optimum with a better two-write solution

Form a critical graph from three paths between 0 and 1, namely 0–1, 0–2–3–4–1 and 0–5–6–7–8–1. Attach 9 and 10 to 3, 11 to 6 and 12 to 7. All thirteen are critical vertices. Complete each to degree four by adding private noncritical leaves, then decorate every edge as before. In the induced critical graph use zero-based edge indices in the order of these paths, then the four attachments.

The all-lower leading threshold lies between 0.47 and 0.47058. **Every one of the 14 single flips raises it above 0.471. Exactly two signings lower it below 0.47**, the reflected pairs (1,8) and (4,6), i.e. {(0,2),(7,8)} and {(4,1),(5,6)}. Their optimum is 0.4697126571667771 to display precision. A greedy search accepting only improving individual writes would stop at the initial configuration.

python3 -B coalition.py > coalition.txt checks all singles and pairs with exact rational elimination and samcalc LDLᵀ at scale 60 on P(b). Positive lists use strict decisions and every omitted pattern had a strictly negative pivot. python3 -B allcoal.py > allcoal.txt checks all 1024 core choices at b=47/100. The four pendant critical edges can initially be taken lower because eliminating those leaves only subtracts the squared edge divided by 4b, smallest for lower. All 16 pendant assignments are then tested on each surviving core. The final two thresholds are enclosed between 6610617961835923/14073748835532800 and 13221235923671893/28147497671065600 by 48 rational bisections. The reflection agrees with this equality.

python3 -B coalition_grid.py > coalition_grid.txt uses actual finite shifts e=bh after exact elimination of private leaves and mediators, with the same dual checks for up to two flips. At k=6,7,8,12,24 the two pairs pass b=0.47 while the baseline fails, and the baseline passes 0.471 while every single fails. At k=5 the pairs pass only the larger tested cut. Lower on the private leaves is best at both shifts. This is an explicit finite-grid prediction with no extrapolation needed.

Discovery trail. first_searchmulti.py used an approximate positive Perron-vector test that admitted disconnected equal-radius unions at sizes six and seven (candidates.txt). Their tied components allow trivial joint improvement. The connected random 18-vertex hit suggested searching three-path cores. searchmulti.py checks connectivity explicitly. OPENBLAS_NUM_THREADS=1 python3 -B theta.py > theta.txt screens those cores with leaf decorations by floating eigenvalues, giving the smaller exact witness above. No global minimality claim is needed.

## Precision survey

Run python3 -B resolution.py 123 p 3 > precisionp.txt for p=0,1,2 replacing p by its digit, then python3 -B summary.py > summary.txt. The survey adds 120 permutations per input (Python Random seeds 103003 through 103122). All 4428 rows reached the correct strict sign. Summary columns after the census are g, pattern, k, random count, three fixed scales, random minimum, median, maximum. At g=8,k=24 the random ranges were 82–90 for both patterns, medians 86 and 85.5. At g=3 the random ranges were 57–65. The cubic split costs about one extra k in absolute precision and the permutation effect is visible on top of that. Times in the raw records include building the shifted enclosures and searching scales on three concurrent processes within the three-processor, 4 GiB peer allocation.

## Use an off-diagonal witness before escalating precision

paired.py is the tested two-row extension. For same-scale symmetric TernaryBalls, keep the Schur remainder under positive pivots. When the next diagonal crosses zero, check all diagonal upper endpoints for negativity. Otherwise a pair j,k certifies a negative eigenvalue if

    max(0,loⱼₖ,−hiⱼₖ)² > hiⱼⱼ hiₖₖ

using integer endpoints at common scale. Indeed either a true diagonal is negative or the determinant is strictly negative. Congruence lifts the witness through the verified positive prefix. If inconclusive, continue from another positive diagonal when available, else return unknown. The prototype also skips exact zeros and uses a direct symmetric Schur update, so aggregate differences include those arithmetic changes.

Run python3 -B paired.py p 2 1048576 > pairedp.txt for p=0,1. On exactly the connected five-terminal census above, scale 5 resolved all 1152 positive, 615299 negative via diagonals and 410433 negative via pairs. Four negative cases reached scale 12, where all four resolved by pairs. Only the 192 semidefinite cases still needed exact rank or PSD reasoning. This changes the number of unresolved negatives after 12 trits from 509036 to zero. The comparison is about decisions, not a timing ratio. The two runs used different process counts. This is the recommended immediate addition to samcalc 3.0 alongside preserving exact source operands and the three-way shift status. It makes an exact sign census practical without repeated scale increases at singular prefixes.

Native follow-up for the two-write witness. TWO_BASE and TWO_DOUBLE both returned COMPLETED for the 13-dimensional doubled pencils 2P(b), recorded in base.submitted.json, double.submitted.json, BASE.return and DOUBLE.return. Each characteristic_coefficients[0] is the ascending-power polynomial det(−2P(b)). The largest real root gives the respective threshold since the coefficient of b in P is strictly positive definite.
## Hidden words with identical spectra at every coupling

Two binary words **001011001101** and **001011010011** have identical cycle spectra for every common site potential v and identical full port spectra for every p,g. They differ even after allowing rotations and reflection. Length 12 is the first such length for the binary cycle with all v. No single coupling or scan over homogeneous strengths can distinguish them by eigenvalues.

To reproduce, run python3 -B spectraudit.py. It uses wordspec.py, marked.py and the saved native returns. For lengths 3–11 all dihedral classes separate already by weight and two determinant evaluations with (λ,λ−v)=(3,5),(5,4). At 12 exactly this pair survives. make_native.py builds the four Duck tasks. TWO_RING0 and TWO_RING1 returned identical 13 rows of parametric characteristic coefficients. TWO_PORT0 and TWO_PORT1 returned identical 37 coefficients and factors for twice the 36-dimensional matrix at g=1,p=32 with identity pencil metric. All four returned COMPLETED. The full JSON copies RING0.full, RING1.full, PORT0.full and PORT1.full come from native_returns because displayed output capped the pencil records. The submitted inputs are ring0/1.submitted.json and port0/1.submitted.json.

For any two 2×2 letter matrices trace is invariant under reversing a word. Reduce any adjacent repeated letter by Cayley–Hamilton, using cyclicity at the join. Alternating words reduce to cyclic rotations or palindromes. Thus a sequence of two fixed blocks and its block-order reversal have equal traces. Take blocks X=10,Y=01 and compare XYXXYY with YYXXYX up to rotation, giving the displayed pair. The ordinary cycle determinant is trace minus two. In the port model eliminate each shifted port pair, charging the y-shift to its starting cell. The reduced cell form is a u²+2buw+d w² with coefficients depending only on its bit and common parameters. Propagate (u,au+bw) to (w,−bu−dw) by the determinant-one matrix with rows (−a/b,1/b), ((da−b²)/b,−d/b). Cyclic elimination gives determinant (trace−2)∏(−b) times the eliminated port determinants. This follows by the cyclic tridiagonal determinant expansion, or imposing the two periodic boundary equations after solving each next variable with coefficient b. Equal bit counts match the prefactors. Polynomial continuation covers zero denominators.

There are families of unbounded multiplicity. Starting from 001011, at each level replace each bit x by (0,x,1) or use (1,x,0) throughout that level. Reversing all substituted blocks preserves trace by reversal on the letter and block alphabets. After k levels all 2^k outputs agree spectrally. Only one residue class mod 3 varies, so rotation must align that class, leaving the two constants to recover orientation and the variable class to recover the parent. A reflection would eventually reflect the initial word to a rotation of itself, impossible. The test checks through 32 inequivalent words of length 1458. This use of two-letter reversal belongs to the established [trace equivalence framework](https://citeseerx.ist.psu.edu/document?doi=a8cd1e8157f0593d7450fcf68260a1bdb50c3e5d&repid=rep1&type=pdf#page=5). The specific binary calibration and application to these port cells are the results here.

Even identifying a root in a cycle need not suffice. Words 001001101 and 001101001 agree on the full and root-deleted characteristic polynomials at site zero for every v. spectraudit.py checks both polynomial identities by a 10×10 integer grid for degrees ≤9 in each variable. They are related by an unrooted symmetry but not one fixing the root. Hence the diagonal resolvent and all moments at that root agree.

## Exact recovery at one output digit per unknown digit

On H=J+diag(c), cᵢ∈{0,…,q−1}, use an integral vector-valued probe supported on adjacent sites 0 and 1 with launch vectors a,b. All components see the same H. Observe a single real scalar

    mⱼ = ⟨Hʲ V, Hʲ⁺¹ V⟩ modulo q²,   j=0,…,ceil(n/2)−1,

using only modulo q on the last reading if n is odd. This is an exact arithmetic measurement model. It contains exactly qⁿ possible transcripts. With a unit first vector, choose ||b||²=qB with B a unit mod q, and ||a+b||² also a unit mod q. Then every transcript decodes uniquely.

At step j, HʲV already follows from the earlier digits. A walk to a new frontier site at distance j cannot use a diagonal step there. Its vector is therefore a on site −j and b on site 1+j, or their sum at a final collision. Compute mⱼ with unseen digits zero and subtract. The residual is c_{−j}+qB c_{1+j} mod q², recovering both digits, or ||a+b||² times the single remaining digit mod q. Insert them before advancing. This uses O(n²) scalar updates and O(n) storage. The output length attains the counting lower bound. Among adjacent launches the highest moment order is also necessary since no shorter closed walk can see a diagonal on the last frontier.

* Binary, a=1 and b=−1+i. python3 -B reader.py uses 05 GaussianInt and checks all 32764 words of lengths 2–14 plus seeded longer cases through 1025 (reader.txt). The isospectral pair yields (2,1,0,2,3,2) and (2,1,1,3,0,1).
* Ternary, a=1 and b=−1+i+j in quaternion coordinates. python3 -B ternary.py uses QuaternionBall scale 2 with zero-width integer returns, and a Gram implementation. It checks all ternary words of lengths 2–10 with direct quaternion comparison through length 5 and selected longer inputs through 129. Gram checks extend through 1024 (ternary.txt, seed 103). Gaussian integer probes on two sites give at most seven residues of nine.

### Minimum dimension, even allowing arbitrary launch support

For the stated fixed integral autocorrelation protocol the minimum real component count is one if q is a square, two otherwise if every prime 3 mod 4 occurs to even exponent in q, and three in all remaining cases. Thus ternary needs three, base 9 only one, base 54 three and base 81 only one.

Necessity follows already from m₀. At capacity a bijection forces its distribution to be uniform mod q² on independent uniform digits. For pᵉ exactly dividing q, test a character of order p^(e+1). The characteristic function factors into finite geometric sums for each launch norm square wᵢ. Some factor must vanish, so p^(e+1) divides q wᵢ but does not divide wᵢ, equivalently the valuation is exactly e. Single squares have even valuation. For p≡3 mod 4 the sum of two squares has even valuation by division by p² whenever both vanish mod p, forced by the nonsquareness of −1. This excludes any number of Gaussian launch sites at q=3 under this protocol.

For sufficiency take a the first basis vector and construct b locally at each prime power. For even e use first coordinate p^(e/2). For p=2 and odd e take the first two coordinates equal to 2^((e−1)/2). At odd p with odd e start with (−1,x,y) where x²+y²=−1 mod p, possible by intersecting two sets of (p+1)/2 residues. Omit y when −1 is a square. Lift the first coordinate successively by multiples of pʲ to prescribe norm zero mod pᵉ and pᵉ mod p^(e+1), possible since twice that coordinate is a unit. The merged norm is −1 mod p in the latter case and 1 in the former cases. Combine componentwise by CRT. python3 -B radix.py > radix.txt checks 3996 round trips at lengths 2,7,16,31 for every q=2,…,1000 (seed 103). The counts by minimum dimension were 30,299,670. initial_radix.py preserves a noninvertible CRT multiplier at q=4. Removing the entire local prime power from q² in radix.py corrected it.

## Reading the full port matrix from one vertex

The component minimum above is for direct site potentials. The original port matrix already weights left and right writes differently. A single real point launch at y₀ therefore suffices for the port problem. port_prediction.md records the prediction before testing. For H twice the port matrix at p=32,g=1, take bits 14 and 15 (least significant is bit zero) of (H^(2j+3))₀₀, j starting at zero, with just bit 15 at an odd final meeting. Every binary word is decoded in exactly m bits.

The shortest path from y₀ to each new terminal y_{±j} has weight (−65)ʲ. The first step onto the two port coordinates has weights (−64,−128) from the start or (−64,+64) from the end. For the middle edge write coefficient 2c, the new terms in the moment therefore equal 2¹⁴·65^(2j)(2cⱼ−c_{m−1−j}). No other term of that order can involve unseen writes. At a final meeting the incident vectors add, giving coefficient 2 instead of the two-digit expression. Since the unknown increment is a multiple of the bit extraction unit, subtracting the known reading modulo 4 (or 2 at the meeting) is exact. The two-digit map is bijective. Update the propagated vector and repeat.

For radix q change the z target to q yᵢ−yᵢ₊₁, take c in 0,…,q−1 and require t=2p(1−q)−1 coprime to q. The increment is 16p² t^(2j)(q cⱼ−c_{m−1−j}), or 16p² t^(2j)·2(q−1)cⱼ at the meeting. Divide the reading by the respective base factor 16p² or 32p²(q−1) with floor and keep the residue modulo q² or q. The same argument applies.

python3 -B portread.py > portread.txt checks every binary word through length 13, ternary through 9 and base five through 6. Seed 103 tests ten radices through length 513. Full 05 BallMatrix.matmul checks at scale 2 compare the direct odd moments with the sparse recurrence for all binary words through length 5 and the four spectral witnesses. The 12-site pair gives (1,1,0,0,3,2) and (1,0,1,2,2,3). This is a modular arithmetic readout, requiring access to the designated bits of the scalar, rather than a claim of analog noise tolerance.

## A missing write localizes a mode

defect_forecast.md predicted the location and pair splitting before testing. With r active cells and one missing write, put W=aI−tJ−dL using the preceding gap formula, in the range g₀<g<32/65 where t,d>0. Set D=√(a²−4t²), ζ=2t/(a+D). For a ring of length r in active coordinates the inverse of aI−tJ has entries

    Gⱼ = (ζʲ+ζ^(r−j))/(D(1−ζʳ)),     0≤j≤r.

Direct substitution into the second-order recurrence verifies it. A single defect reaches zero when dG₀=1, and the null multiplier in the bordered problem is a column of G. Thus the spatial decay in gap coordinates is predicted, with the two sides added periodically. As r grows, the threshold approaches d=D, numerically **g=0.447770006224772**, ζ=0.0247880529207369. Compare a fully written even ring at 32/√145. One missing write makes a finite difference even at vanishing missing fraction.

Two unit defects k steps apart give d(G₀±Gₖ)=1 by diagonalizing the two-site restriction. The plus sign is the symmetric first crossing and the minus sign the antisymmetric second crossing when both are in the stated range. For large k with r−2k also large, writing F=d/D gives a threshold split asymptotic to 2ζᵏ/F′ at the isolated crossing. The derivative is positive there by differentiating the displayed coefficients. A single length-two gap instead uses 2dG₀.

python3 -B defect.py > defect.txt uses the compressed solver for the one-defect ring, including r=10⁵⁰, and exact integer inertia on a 64-active-site ring with two missing writes. For k=1 the crossings are 0.442952334484874 and 0.451853564102616. At k=8 they are 0.447770006224746 and 0.447770006224797. The split divided by ζᵏ stabilizes at 0.3572605681133. Rational intervals precede display values. For r≥24 the subtracted one-defect endpoint residual is inside the two brackets' combined widths.

## Supporting method checks and retained failures

* python3 -B nulls.py > nulls.txt handles the remaining exact nulls. After congruence, a zero diagonal with nonzero residual b in column j gives a vector of energy −1 by adding −(dⱼ+1)/(2b) times the zero-pivot coordinate to coordinate j. An all-zero row yields a kernel vector. It verified one-dimensional kernels on all 192 singular five-terminal inputs and the rank-one controls through size six.
* python3 -B response.py > response.txt reuses an invertible baseline A for batches of k symmetric edge changes. Put endpoint columns in U and direct increments in 2×2 off-diagonal blocks D. The updated negative count is neg(A)+neg(−D⁻¹−UᵀA⁻¹U)−k by two eliminations of the bordered matrix. Updated nullity equals that of the small block. It agreed with full congruence on all subsets through size three at both 13-site thresholds and on seeded random changes.
* The next search for a required triple of flips on a unit critical graph remains open. initial_triple.py used an incorrect scale in its single-flip resistance filter. triple.txt and checktriple.txt preserve the candidate and exact discovery of three individually improving edges. triple.py uses the corrected unit comparison for wR/r. corrected_triple.txt and multigraph.py with modes 0,1,2 (multi0/1/2.txt) found no triple under their floating screens. These finite samples motivated the independent arbitrary-size port construction above. They imply no exclusion on critical graphs.


## Evidence inventory

Python 3.12.3 and g++ 13.3.0 were used in the peer directory. Check retained sources, inputs, forecasts and records with `sha256sum -c EVIDENCE.sha256`. Run helpers, the compiled executable and editable summaries are excluded. The native summary in native_summary.txt contains eleven COMPLETED tasks. They are ordinary submissions without declared controls. The native task names and detailed records above link each calculation to its role. For a short replay run motif.py, repeat.py, three.py and finitetable.py with python3 -B from this directory. The last command reads the retained 600-case interval table.

All four short replay outputs matched their retained text files byte for byte in the closing check. All 242 manifest entries verified.
