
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

For fixed r and total number s of inactive cells, put H=W at L=0. As long as H is positive definite and g>g₀, write W=H−dL with d=p(5+18p−4pτ)>0. Positivity fails first when the largest eigenvalue of d L^(1/2) H⁻¹ L^(1/2) hits one. Its trace is d s (H⁻¹)₁₁ by cyclic symmetry. Putting every inactive cell in one gap attains that upper bound by rank one. Every split into multiple gaps has strictly smaller largest eigenvalue because H⁻¹ is positive definite. **Among words with fixed weight and length, a contiguous block of writes loses positivity first**, uniquely up to rotation for s>0. For a single gap the threshold precedes the first H singularity since its inverse diagonal diverges by cyclic symmetry. Conversely uniform gaps when integral delay the onset maximally by averaging the rotated W matrices. The nonintegral case is a further question.

Even allowing r to vary, the first loss on an m-ring occurs with one write, at

    gₘ = 4pm / [18p(m−1)+5m].

For a direct argument, gₘ<32/65, so off-diagonals in the reduced cell energies are negative up to the threshold. Take absolute values. Every active cell with b≤a costs at least its inactive energy because Aa²+2Cb(a−b)≥0. For the remaining active increases, periodic closure requires compensating decreases. Cauchy bounds the energy on other cells below by the sum of squared active increases divided by 2(m−1). Thus add that much gradient separately to each increasing active cell. Its two-dimensional determinant becomes A m/[2(m−1)]−2AC−C², zero precisely at gₘ since (2AC+C²)/A=9pg/(4p−5g). The diagonals and determinant give positivity below, semidefiniteness at equality. A single active cell and linear return attain equality and then a negative direction. Equality with nonzero data requires only one active increase and every other cell an equal decrease, with no other writes. A word with no increasing active edge cannot attain zero unless it is the empty baseline. The onset is for nonempty words.

For g just above 128/581 the first possible negative mode therefore occurs at length floor(576g/(581g−128))+1. For g=128/581+3⁻⁵⁰ this is **156798868460944563100753**. This prediction needs only a scalar comparison, even though the direct matrix would have three times that dimension.

## Computation of the flow

All commands use python3 -B followed by the script name. onset.py enumerates binary necklaces through length 22 with the single-write threshold as exact input and checks the next shift for the single-write case. onset.txt records the unique singular nonempty necklace and otherwise strictly positive counts. rankword.py and rank.txt are an exploratory 28-step grid search over weight classes through length 16, with integer indices between 128/581 and 32/65. jump.py and jump.txt check 7880 reduced versus terminal inertias through length 12 including beyond the all-written threshold.

flow.py and flow.txt implement the all-strength reduction in integer arithmetic. Call flow([gap lengths],Fraction(...)) for negative count and nullity. The cyclic determinant is the path determinant less the squared wrap entry times the inner path determinant, less twice the nth power of the negated wrap entry, with one-site and diagonal cases explicit. For the inertia count evaluate signs of leading minors at an infinitesimal positive diagonal shift by keeping coefficients through degree two. With nonzero off-diagonal, the path recurrence determines a null vector from one value, and the cycle recurrence from two. These coefficients therefore suffice. Count sign changes for negative pivots and the final vanishing order for nullity. The arithmetic operation count is linear in r with growing integer sizes. Tests include 588 direct comparisons to the full rational matrices through length eight including g=p and 90, and 1300 signed cyclic cases with seed 103. The first-length test extends to 1000 trits in flow.txt without allocating any inactive stretch.
