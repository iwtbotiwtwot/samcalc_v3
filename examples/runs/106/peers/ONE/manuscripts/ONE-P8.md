# Positive resolvents from irregular loads

Sean Brady  
26 December 2026

## Abstract

For scalar positive rational responses we identify the exact number of evaluations needed to certify a pole count without an order ceiling. An alternating perturbation of a Hankel pencil gives the distance to fewer visible poles. Finite exchange and a compactness argument give short optimality certificates even for continuous load sweeps.

## A measurement model

Let A be real symmetric positive definite and B positive semidefinite. For a vector v, observation of vᵀ(A+yB)⁻¹v at y≥0 measures a diagonal or collocated transfer. Factoring out A and diagonalizing A^(−1/2)BA^(−1/2) gives a nonnegative constant from its kernel and positive residues at the visible positive eigenvalues after reciprocal rescaling. The response class below also permits arbitrary independent choices of these spectral parameters.

## 1. A sharp stopping rule for positive rational responses

    R(y)=c+Σ_{l=1}^q a_l/(y+λ_l),

where the λ_l are distinct and positive, a_l>0 and c≥0. Only modes visible at this sensor count. For two increasing disjoint lists of nonnegative values α_i,β_j of length r form

    L_ij=[R(α_i)−R(β_j)]/(β_j−α_i).

This equals the product of the Cauchy matrix 1/(α_i+λ_l), the positive residue diagonal and the transpose of its β analogue. With poles ordered increasingly, every square minor through order q is positive by the Cauchy determinant formula and Cauchy–Binet. Thus the rank is min(r,q). Use even and odd successive increments. At the first rank deficiency q=r−1 exactly, and the available 2q+2 scalar values suffice to interpolate R. The case q=0 terminates with the first pair.

For a q-pole response any 2q+2 distinct nonnegative exact loads certify the whole function with no advance order ceiling. When c>0 even an adaptive deterministic rule cannot guarantee this with 2q+1. When c is supplied, 2q+1 suffice and 2q do not. These lower bounds apply to the full response class. A prescribed tree catalog may impose additional restrictions.

For N loads put D(z)=∏(z+y_i) and W_P(R)=Σ P(−y_i)R(y_i)/D′(−y_i). Partial fractions and leading coefficients give W_P=c[z^(N−1)]P+Σ a_j P(λ_j)/D(λ_j) for deg P≤N−1. Take P=∏(z−λ_j)² with N=2q+2, or subtract c first with N=2q+1. Zero forces every alternative pole into the same support. Interpolation then fixes residues and constant. For the lower bounds append a new positive pole with sufficiently small positive residue and adjust old parameters to keep every reading fixed. The square Jacobian columns are 1, 1/(y+λ_j), −a_j/(y+λ_j)², dropping 1 for known c. Clearing the common squared denominator yields degree ≤2q or ≤2q−1 respectively. Vanishing at the specified number of distinct loads forces the zero polynomial and hence every coefficient zero by partial fractions. The implicit function theorem gives the adjustment, retaining positivity. Repeated queries can be padded with distinct ones and equal transcripts force the same adaptive choices. For q=0 with known constant the empty transcript also permits a new pole.

## 2. Measuring unresolved spectral weight from noisy loads

Fix q proposed positive pole locations, N=2q+2 and its square product P. For measured values r_i with |r_i−R(y_i)|≤ε_i, let E=Σ ε_i P(−y_i)/|D′(−y_i)|. Then W_P(r)>E excludes that support even with unknown background. For any compact K⊂(0,∞) disjoint from the proposed poles the total residue in K is at most (W_P(r)+E)/min_K(P/D). Both claims follow by positivity and the triangle inequality in the stopping rule. The compact region matters since P/D tends to zero at infinity.

Conversely, minimize the signed test over all polynomials p of degree ≤q with P=p². If W_(p²)(r)>E(p²) for every nonzero p then every compatible response has at least q+1 poles, since a vanishing polynomial would contradict the test. This is precisely positive definiteness of the (q+1)-square matrix with entry W_(z^(i+j))(r)−Σ ε_l(−y_l)^(i+j)/|D′(−y_l)|, i,j=0…q. This supplies a finite lower certificate without choosing candidate poles. 

## 3. Exact minimax distance to fewer visible poles

For N=2q+2 distinct nonnegative loads on an exact response with >q visible poles, use strictly positive error scales w_i. The smallest weighted sup distance to ≤q positive poles and arbitrary nonnegative background is

    ρ = min_{p≠0, deg p≤q} W_(p²)(R) / Σ_i w_i p(−y_i)²/|D′(−y_i)|.

The unique fitted data are R_i−ρ w_i sign D′(−y_i). The same formula after background subtraction holds with N=2q+1 when the background is fixed. This yields a sharp noise threshold on irregular loads and separates distance to a smaller positive model from numerical rank tolerances.

**Derivation.** Both quadratic forms are positive definite by node counts. The square test gives necessity by applying the competitor's annihilator. Write L for the moment functional of the indicated corner, subtracting the known background beforehand when applicable. The unshifted Hankel form through degree q is positive semidefinite singular. Its shifted form L(z f²) is strictly positive for nonzero f of degree ≤q−1, since subtracting evaluations at −y_i contributes nonnegatively after the shift. The same strict positivity holds through degree q with unknown background, which adds c times a squared leading coefficient. No kernel polynomial has degree <q since then L(p·zp)=0 contradicts shifted positivity. Thus the kernel has a unique monic generator p of degree q.

On polynomials of degree <q with inner product L(fg), multiplication by z modulo p is self-adjoint and strictly positive by the shifted form and kernel orthogonality. The vector 1 is cyclic, so there are q simple positive eigenvalues λ_j and positive spectral masses b_j. Their moments equal L through degree 2q by polynomial division by p and L(pf)=0 through degree q in f. For unknown background the remaining top discrepancy is L(zp²)>0, because the finite masses vanish on p and zp² is monic. This gives the fitted background. Taking a_j=b_j D(λ_j) recovers a positive response. The evaluation transform is invertible by interpolation, so every corner value is attained. For q=0 the zero finite measure and remaining top coefficient give the same construction. Any optimal competitor must saturate the triangle bound at every load since its positive-root annihilator is nonzero at all −y_i. This gives uniqueness.

## 4. Four loads and an exact distance certificate

Take R(y)=24/(y+1)+120/(y+2), loads 0,1,2,3 and scales 6,2,2,6. The readings are 84,52,38,30. Since D(1)=24 and D(2)=120 the transformed masses are both one. The distance formula gives the pencil with matrices [[2,3],[3,5]] and [[4,−6],[−6,14]]. Direct expansion gives determinant prefactor 20 and monic coefficients in ascending order (1/20,−21/5,1). Thus 20ρ²−84ρ+1=0 and ρ=(21−2√109)/10 is the smaller root. The nearest one-pole response with free background has values (84+6ρ,52−2ρ,38+2ρ,30−6ρ). 

## 5. Exchange on arbitrary finite load sets

For more than N loads under the distance theorem the global distance equals the maximum local radius over N-subsets. Starting from any N-subset, fit its optimal corner. If a further residual exceeds the radius, insert that load in order and discard a neighboring old load of the same residual sign, maintaining alternation. At an outer endpoint whose neighbor has opposite sign discard the other extreme instead. This strictly increases the subset optimum and terminates on a global certificate. With unknown background use N=2q+2, with known background N=2q+1. In both cases the global fit is unique.

To verify the exchange, differences of two q-pole fits clear positive denominators to degree ≤N−2, including the cancellation of the common background when known. A new fit at or below the old radius would differ from the old fit with weak alternating signs on the new subset and at least one strict sign at the inserted load. After clearing denominators, the divided difference of order N−1 is a sum of like-signed terms with at least one nonzero term. This contradicts its vanishing. There are finitely many subsets. At termination the subset lower bound is attained globally and subset uniqueness gives global uniqueness. 

### A certificate a second observer can verify

The observer needs the selected loads, their weights and measured values, and the fitted poles, residues and background. First check admissibility and bound every normalized absolute discrepancy by ρ. On the witness loads, form p from the proposed poles and normalize the test by the weighted sum of absolute coefficients in the partial-fraction functional. The resulting value is a lower bound for the error of that support. To certify the same lower bound over every support, check that the Hankel pencil at ρ is positive semidefinite. Its null vector p gives equality. In particular, an implementation can use a numerical eigensolver for proposal and exact principal minors or interval positive-definiteness tests for verification at a lower trial radius. An inconclusive interval pivot gives no upper certificate.

## 6. A finite certificate for a continuous instrument sweep

Extend the distance and exchange theorems to R(y)=c+∫dν(λ)/(y+λ) with a finite positive measure on a compact subinterval of (0,∞) having >q support points, c≥0. On a compact set of strictly positive loads containing at least N points, with continuous strictly positive error scale w, the optimal weighted uniform error is attained on some N distinct loads and the fitted positive response is unique. As before N=2q+2 for unknown background and 2q+1 for supplied background. Hence the experiment admits a short numerical witness even for a continuous spread of relaxation rates and continuous instrument range.

For finite sets the two theorems carry over by integrating the same polynomial identities. Take nested finite nets becoming dense, containing the same N initial loads. Their optimal errors rise to a finite positive limit bounded by the constant-fit error. On each net choose an alternating witness and its global fit from Q. These fits are uniformly bounded on the full compact set, by their bound at one fixed load y₀ and the ratio bound (y₀+λ)/(y+λ)≤max(1,y₀/min y). Their absolute derivatives on the enclosing interval are bounded by the same uniform bound divided by min y. The normalized residuals are therefore equicontinuous. Since alternating values differ by at least twice the positive initial error, witness points stay uniformly separated. Pass to a subsequence of convergent node tuples and uniformly convergent fits by compactness. At the distinct limiting nodes the pencil minimum varies continuously by compactness on the polynomial coefficient unit sphere and strict positivity of the denominator. The limiting fit agrees there with the unique positive rational optimizer by the alternating corner formula. To see equality everywhere, represent net fits by polynomials of degrees at most q over q, normalizing their denominator coefficient norm to one. Numerator coefficients stay bounded by interpolation at q+1 fixed nodes. A subsequential limit of the denominators has nonnegative coefficients and is nonzero, so it stays positive on the load interval. Cross multiplication with the limiting node optimizer gives degree ≤2q and N roots for free background. For fixed background first subtract it, giving degree ≤2q−1. Hence the limiting fit is the optimizer throughout. Dense nets give the claimed global error, and the witness forces uniqueness.
