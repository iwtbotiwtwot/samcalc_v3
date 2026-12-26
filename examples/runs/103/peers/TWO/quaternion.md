# TWO · Identical three-point statistics, different spectral decisions

**Can two cyclic layouts look identical to every three-point measurement and still favor different placements of the same potential?** Yes. Using the calculator's Pythagorean unitary on two quaternion axes gives a 24-cell pair. Repeating each layout k times, the choices disagree on a set of repetition counts with exact density **4/9**. The first 100000 trials gave 44461 disagreements. A single fourth-order count identifies the missing information on the entire matched family.

The model is a new spectral experiment built from the working quaternion, Pythagorean and spectral routines. The measurement here means translation-averaged products of the binary letter field at arbitrary offsets through order three. The decision compares two specified potential layouts by largest eigenvalue. Other findings below include a complete integer placement theorem with periodic boundary conditions, a mode count from a binary write word, and probes that recover all hidden digits even when every eigenvalue agrees.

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

## Which axes hide the distinction?

Replace j by t i+√(1−t²) j. For the same A and B the scalar-part difference is

    −25952256 (t−1)²(t+1)(3823872t²−7729456t−1136453) / 95367431640625.

Besides parallel axes this has a noncommuting blind angle with cosine (483091−25√482044333)/477984. The zero follows by tracking products in the basis I,X,Y,XY with x=tr X, y=tr Y, z=tr XY. Cayley–Hamilton gives YX=(z−xy)I+yX+xY−XY and XYX=zX+Y−yI. Substitute x=y=6/5 and z=(18−32t)/25. traces.py uses SymPy in the installed engine virtual environment for the symbolic expansion unavailable in the menu's matrix-pencil operation. traces.txt retains the unspecialized factorization.

At equal scalar part 1/2 the trace difference is identically zero from the factor x²−1. At equal scalar part √2/2, the remaining polynomial after x²(x²−1)(z−2)(x²−z−2)² is −z(z−2), adding one near-parallel order since z=1−t. angle_prediction.md and python3 -B angle.py > angle.txt compare these predictions with direct 192-trit quaternion products. Across t=−0.137654609426946 to −0.137654609426944 the difference changes from about −3.52·10⁻¹⁵ to +1.81·10⁻¹⁵. With t=1−3^(−2k), successive difference ratios approach 81 for U345 and 729 for scalar part √2/2. All half-scalar intervals contained zero.

