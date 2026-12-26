# Recovering a mixture from threshold curves and landmarks

Sean Brady

26 December 2026

## Abstract

A detector may retain the distance to a simpler model while discarding its raw trace. For delayed windows we derive a quotient of positive exponential sums and a finite identification test under affine independence of the log factors. For sliding triples in a finite record we study which raw landmarks restore uniqueness. An adjacent pair suffices under the stated full-rank assumptions. Another mask admits 32,768 physical completions of a 46-reading record.

## Measurement model

Let m_j=Σ_i a_i x_i^j with a_i>0 and distinct factors in (0,1]. A threshold is the least uniform absolute error permitting a fit with at most k positive sources. Each window admits its own fitted amplitudes. We first recall the consecutive-window formula, then distinguish recovery from delayed scalar measurements and completion from overlapping windows.

### Measurement law

Let m_j = ∫x^j dμ on [0,1], j=0,…,2n−2, with finite positive μ of support size at least n≥2. Amplitudes are free, including total intensity. Put H_ij=m_{i+j} for 0≤i,j<n and v_i=(−1)^i. Then the smallest maximum absolute change to the readings that allows at most n−1 sources is

    r = 1/(vᵀH⁻¹v).

For a proposed fit use a monic polynomial p of degree n−1 vanishing at its factors, padding roots in [0,1] if needed. The fit integrates p² to zero. The absolute coefficient sum of p² is p(−1)² by alternating signs. Thus error ≥ ∫p² dμ / p(−1)² ≥ r by Cauchy–Schwarz in H. Equality forces coefficients proportional to H⁻¹v.

Normalize that minimizing polynomial q by q(−1)=1. Then ∫q f dμ = r f(−1) for every polynomial of degree ≤n−1. Consequently q is orthogonal through degree n−2 for (1+x)dμ. It has n−1 simple interior roots, since otherwise multiplying by its interior sign-change factors would give a nonzero one-signed integral against that measure. Define L(f)=∫f dμ−r f(−1). It annihilates q times every polynomial of degree ≤n−1. Divide any f of degree ≤2n−2 by q and interpolate the remainder at its roots. This represents L by weights L(ℓ_i) at these roots for the cardinal polynomials ℓ_i. Each weight equals L(ℓ_i²)>0 by strict Cauchy–Schwarz since ℓ_i is lower degree than q. This constructs the unique closest trace m_j−r(−1)^j (all coefficients of q² are nonzero). If both competing traces may move by ε around a common observation, their boxes first meet at ε=r/2.

Example with unit amplitudes at 1/4 and 3/4 gives (2,1,5/8), r=2/37. The closest single decay has amplitude 72/37 and factor 13/24.

## Spectroscopy from the error thresholds alone

From each delayed window of 2k+1 consecutive samples keep one scalar, the smallest maximum absolute error R_k(t) of a k-source fit starting at t. Discard the raw trace and the fitted parameters. **These scalars can themselves recover the original spectrum.** For five unknown sources and k=2, two late scalars supplied a rational candidate, then 198 earlier ones verified it exactly. Together they determine the following unique spectrum among all positive mixtures of at most five distinct positive factors:

| factor | amplitude |
|---|---|
| 11/12 | 3 |
| 3/5 | 5 |
| 3/10 | 7 |
| 1/5 | 11 |
| 1/8 | 13 |

`python3 -B spectrometer.py generate > generate.log` makes only_radii.json by the orthogonal polynomial sum in flow.py. In a separate process `python3 -B spectrometer.py > spectrometer.log` reads just the integer delays and exact Fraction thresholds. The inversion has no factor grid. The two proposal times are 1024 and 1025. Verification includes 0 through 197. The late values are exact, so this experiment concerns identifiability, without a claim that ordinary measurement precision would suffice.

### Subset formula

Order factors x₀>…>x_{n−1}>0 here. Write V_I for the Vandermonde product on I, X_I the product of factors, A_I the product of amplitudes and B_I=∏_{i∈I}(1+x_i)². For k<n,

    R_k(t) = Σ_{|I|=k+1} V_I² A_I X_I^t / Σ_{|J|=k} V_J² A_J B_J X_J^t.

Indeed the minimum **squared** norm with polynomial p(−1)=1 is the Gram determinant in the basis 1,(1+x),x(1+x),…,x^(k−1)(1+x), divided by the determinant on the last k vectors (Schur complement). Expand both by Cauchy–Binet. Empty products give the zero-source convention R₀(t)=m(t).

### A uniqueness test that also sees hidden factors

For fixed 1≤k<n suppose the true log factors are affinely independent over the rationals. Equality of R_k on every nonnegative integer delay implies equality of the entire finite positive spectrum, with no bound needed on the competitor size. For competitors with at most n factors it suffices to use **2 binom(n,k) binom(n,k+1)** distinct delays. A competitor with ≤k factors has zero threshold. Otherwise cross multiplication gives a sum with at most that many exponential terms, hence equality after collecting identical bases by the exponential zero count.

On the rational span of all log factors apply any rational-linear map to the real numbers. Replace each log factor by its image. Keep the original numerical coefficients fixed, including the Vandermonde factors. Only the exponents change. Equal sums of logs still map to equal sums, so the collected cross-product identity persists. In the resulting ratio the leading exponential rate as the new delay tends to infinity is the (k+1)st largest mapped log factor. Indeed all coefficients are positive and the top k sums cancel in the exponent. This order statistic agrees in **every** direction.

Affine independence lets any true log factor occupy that position on an open set of directions. On such a set some competitor form must coincide with it identically, since finitely many proper hyperplanes cannot cover an open set. Thus all true factors occur. Any extra log factor must evaluate at or below the (k+1)st value in all generic directions or it would raise that statistic (then use continuity). It must lie in the rational affine span, since otherwise one could hold all differences of true logs at zero and raise the extra value relative to them. Its affine coordinates sum to one, yet each is nonpositive by mapping the true logs to values differing by a unit spike at that coordinate, up to a common additive constant. This is impossible. With identical factors choose any strict ordering of mapped logs. Leading coefficients give the amplitude of the (k+1)st factor times a known positive factor, recovering each amplitude. For the displayed spectrum, ratios to 3/10 are 55/18, 2, 2/3, 5/12. Independence follows successively from primes 11,5,3,2. The 200 samples therefore certify uniqueness among up to five sources.

### Constructing the inverse by subtracting resolved modes

Set c=x_k, S={x₀,…,x_{k−1}} and

    α_i = a_i ∏_{x∈S, x≠x_i} ((x_i−x)/(1+x))².

The leading term is α_k c^t. Thus R_k(t+1)/R_k(t) tends to c, and R_k(t)/c^t tends to α_k. Maintain a known contiguous block L,…,U around k. Make its partial curve by undoing the α transformation using only known members of S and applying the subset formula with order k−L to this smaller spectrum. Subtract it from the true curve. The next leading term is whichever of the following has larger base, ignoring absent sides:

    + α_{U+1} x_{U+1}^t,
    − (α_k² / α_{L−1}) ((1+c)/(x_{L−1}−c))² (c²/x_{L−1})^t.

To verify, keep in both sums exactly those subsets containing all indices below L and none above U. Factoring out these compulsory slow modes and their Vandermonde interactions gives the stated partial curve. Among omitted numerator terms, the leading fast replacement exchanges k for U+1. Among omitted denominator terms, the leading slow omission exchanges L−1 for k. Corrections from a slow omission in the numerator require a replacement strictly below c, and a fast inclusion in the denominator displaces a factor strictly above c. These corrections are of strictly smaller exponential order than the corresponding displayed contributions. For clarity, let A,B be the full numerator and denominator, and A₀,B₀ their retained sums. The exact residual is

    [(A−A₀) − (A₀/B₀)(B−B₀)] / B.

The fast replacement divided by the leading denominator has coefficient α_{U+1}. For i=L−1 the slow replacement relative to that denominator has coefficient

    (a_k/a_i) ((1+c)/(1+x_i))² ∏_{x∈S, x≠x_i} ((c−x)/(x_i−x))²
      = (α_k/α_i) ((1+c)/(x_i−c))².

Multiplication by −A₀/B₀ supplies the other factor −α_k c^t. Thus the sign tells which side to reveal. This works at the level of exact asymptotic data whenever x_i x_j≠c² for all i<k<j. A tie can mix the two contributions.

The finite implementation proposes rational values via Fraction.limit_denominator from the two late residuals, and verifies using the exact determinant sums. The recovered bases in order are 3/10,1/5,3/20,1/8,27/275. Negative steps three and five encode slower factors. The first denominator cap 10¹⁰ cut off the true third coefficient −139679345169/1564418048000 and led to a zero divisor at step four (spectrometer_first.py and spectrometer_first.log). The corrected cap 10²⁵ works. The cap affects proposal only. Exact equality and the uniqueness argument decide the result.

## Complementary instruments — a moving pattern of invisible amplitudes

This section uses increasing order 0<x₀<…<x_{n−1}≤1. Write L_j for the cardinal value at −1 on all n factors. Give a second mixture the same factors but amplitudes b_j=L_j²/a_j. For any real delay t and l=n−1−k,

    R_k(a,t) R_l(b,−t) = 1.

Use p and q for the polynomials minimizing the two squared norms with p(−1)=q(−1)=1. For any such polynomials through degrees k,l, interpolation gives Σ L_j p(x_j) q(x_j)=1. Cauchy–Schwarz gives a product ≥1. For equality prescribe

    q(x_j) = a_j x_j^t p(x_j)/(R_k L_j).

These values interpolate to degree ≤l. Indeed orthogonality gives Σ a_j x_j^t p(x_j)(1+x_j)x_j^r=0 for 0≤r<k, and 1/L_j=(−1−x_j)P′(x_j)/P(−1), P(z)=∏(z−x_i). Thus Σ q(x_j)x_j^r/P′(x_j)=0. The k independent conditions characterize degree ≤l by the leading interpolation coefficient. Also q(−1)=1 by interpolation of pq. This establishes the reciprocal identity and the nodewise relation. The orthogonal-polynomial part is related to [Borodin’s finite-set duality](https://arxiv.org/abs/math/0101125), here applied to measurement thresholds and delayed mixtures.

### Every pair crosses once, at a prescribed original factor

The k fitted factors of the first mixture rise strictly with t. The l complementary ones fall. For a monic orthogonal polynomial p_t for weights w_j=(1+x_j)a_j x_j^t, write h=p_t/(x−u) at a root u. Differentiating orthogonality against h and using that ∂_t p_t+u′h is divisible by x−u gives

    u′ Σ w_j h(x_j)² = Σ w_j (x_j−u)(log x_j−log u) h(x_j)² > 0.

The reciprocal instrument uses delay −t. Both polynomials are smooth since the moment systems stay positive definite and their roots simple. As t runs from −∞ to +∞ the first roots go from the k smallest factors to the k largest, the second from the l largest to the l smallest. For example the monic first polynomial is the normalized average of ∏_{i∈I}(x−x_i) with weights V_I²∏_{i∈I}w_i over k-subsets (expand the determinant for the monic orthogonal polynomial). Extreme subsets dominate the two limits.

Away from collisions the signs of pq on the factors alternate by the nodewise relation. Hence exactly one of the combined n−1 roots lies in each gap. If one reaches an original factor the other polynomial vanishes there too, and conversely two roots cannot meet inside a gap since the other gaps must still contain roots (or take limits from adjacent noncollision times). Each pair must cross exactly once by monotonicity and the two limits. Number the ascending roots in each instrument starting at one. At a meeting of first root i and second root h, exactly i+h−2 other roots lie below them. Just before the meeting the two roots occupy consecutive gaps by the one-root-per-gap property. Thus they swap adjoining gaps at **x_{i+h−1}**, with zero-based factor indices. Simultaneous swaps at distinct sites are allowed.

At this instant changing that factor’s original positive amplitude arbitrarily leaves the two annihilators and thresholds unchanged, provided the reciprocal amplitude is updated as well. Both minimizing polynomials vanish at the changed site, so their orthogonality and norms persist. In the first fit the assigned strength changes by the amplitude change times x_j^t, since the same alternating correction is subtracted from the original moments. Conversely the sensitivity ∂R_k/∂a_j=x_j^t p(x_j)² follows by differentiating the minimum. Thus the swaps identify every zero of amplitude sensitivity. With n=2k+1 and a_j=|L_j| the delay-zero instruments coincide, R_k=1 and the fit uses exactly x₁,x₃,…,x_{2k−1}.

### Numerical trace

`python3 -B flow.py > flow.log` verifies both dual identities for nine factors 2^(j−8), amplitudes (1,4,2,6,7,3,10,5,9), every k=0,…,8 and t=−12,−1,0,3,17, plus the self-dual example. For k=l=4 the monic-polynomial sum evaluated at a candidate site is, after removing a positive factor, a polynomial in 2^t. Terms involving that site vanish, verified again after multiplying its amplitude by 10⁸⁰. Rational sign isolation and native_log/native_ln2 at scale 180 enclose all 16 crossings to width <10⁻³⁶. The first pair (4,1) meets at x₄ near t=−8.576893728540370. The last pair (1,4) meets there near t=1.493205115333975. The final two integers on each log row are endpoints over 3¹⁸⁰. The analytical count certifies completeness independently of the discovery scan. The excluded initial attempt flow_first.txt and flow_first.log exposed an empty-product division of two integers at degree zero, triggering a failed identity. The corrected version explicitly constructs a Fraction denominator throughout.

### A detector gain that hides all factor spacings

Even an infinite sequence of noiseless thresholds can lose all information about the factor spacings when the detector gain changes with the sample offset. Suppose the local window errors are bounded by R c^j at offset j with 0<c<1. Choose n=2k+1 factors x_i=c y_i≤1 where the y_i consist of 1 and any k distinct reciprocal pairs. Let L_i be the cardinal values at −1 on the **y** nodes. Set a_i=|L_i|. Then at every real delay t the threshold is exactly **c^t**, irrespective of all k spacings.

Indeed dividing by c^j reduces the problem to equal errors on y with amplitudes c^t a_i y_i^t. All polynomial arguments used here hold on any compact positive factor interval. Denote the equal-error radius on y without the common c^t by R(t). Duality gives R(t)R(−t)=1. Reversal p(z)↦(−z)^k p(1/z) preserves degree ≤k and normalization at −1. Since |L(1/y_i)|=y_i^(2k)|L(y_i)| by cardinal interpolation on the reciprocal set, reversal in the squared norm gives R(t)=R(−t). Thus R(t)=1. More generally the same holds when each paired product of amplitudes equals the product of its two absolute cardinal values and the central amplitude is fixed as above. Reversal then converts the amplitudes into their duals, so duality again forces one.

For k=1 this describes all finite mixtures on distinct strictly positive factors giving the curve C c^t for every nonnegative integer t, after multiplying the specified amplitudes by C>0. The subset-sum identity extends equality to real t by collecting bases. The leading bases as t→±∞ force the second largest and second smallest factors both to be c, hence three factors. The normalized middle node is one, so matching the smallest and largest coefficients gives equality of the two outer contrast magnitudes |(y−1)/(y+1)|, forcing reciprocal nodes. For outer y=r and 1/r with r>1 the middle amplitude is C((r+1)/(r−1))² and the product of the outer amplitudes is 4C²r²/(r−1)⁴ by the constant coefficient.

`python3 -B blind.py > blind.log` tests five spectra with k=1,2,4 at six delays each by exact orthogonal sums and 300-trit weighted solves. At c=1/10, t=3 both r=2 and r=4 give 1/1000. Switching back to equal absolute errors separates them at once, giving 9/173000 and 845/7210376 respectively. Changing the budget profile therefore separates these two spectra.

## Error thresholds as a data format — invertible or exponentially ambiguous

An exact spectrum on n distinct strictly positive factors with positive amplitudes can also be encoded by just **2n numbers**, R_k(0),R_k(1) for k=0,…,n−1. The first two are the first two moments. Thereafter the alternating corner H−R vvᵀ is singular of rank k, with positive definite leading k-square block A and last column (b,m_last−R). Thus

    m_last = R + bᵀ A⁻¹ b.

All inputs on the right are known. This triangular decoding gives 2n consecutive moments, which determine the n factors and weights by annihilation and interpolation. It also works on a sliding stream with fixed k and the first 2k moments supplied. More generally, within the class of positive definite moment blocks, replacing any one sample of a 2k+1 block by its threshold is invertible with the other samples given. The sensitivity has strict alternating sign because the minimizing polynomial has strictly positive roots. Indeed the derivative of the minimized quadratic form in sample j is coefficient j of the minimizing polynomial squared. Along the feasible line between any two positive definite traces it cannot vanish.

### Two missing samples can behave very differently

For reference, the three-sample formula is R₁(a,b,c)=(ac−b²)/(a+2b+c). Take a four-sample block (a,b,c,d) and retain (a,r,h,d) where r=R₁ on its first three and h=R₁ on its last three. Put u=(b+c)/(a+b), the first optimal factor. Then

    b=(a−r)u−r,    c=(a−r)u²+r,    d=h+(c+h)²/(b−h).

With b>h the derivative of the last expression in u has sign 4u−v where v=(c+d)/(b+c)=(c+h)/(b−h). Its sign is that of 3u²−4Bu−B for B=(r+h)/(a−r)>0. Thus the inverse folds at v=4u, with at most two positive branches. For example fix a=14399/14390, d=4504321/29797675190, r=9/14390 and h=1/14390. The two valid pairs are

    (101/14390, 14161/20707210) and (401/14390, 29761/20707210).

Each has positive definite moment forms weighted by x and 1−x on linear polynomials.

### B independent folds

Keep every third sample from 0 through 3B and the two internal radii per block as above. There exist records with **exactly 2^B** different positive full-rank moment vectors. First choose moments such that s_i=m_i+m_{i+1}=c^i 2^{i(i−1)} through the required range. Then optimal factors s_{i+1}/s_i quadruple, so all blocks sit at their minima simultaneously. Such interior moments exist. Before scaling c, the Hankel matrices of s_i and s_{i+1} are positive definite by diagonal congruence to (4^(ij)), whose leading determinants are positive Vandermondes. Represent a sufficiently long odd truncation of s by distinct positive atoms, scale their nodes by small c into (0,1) and divide their masses by 1+x. Choose more than 3B nodes so the resulting moment vector is interior by Vandermonde rank. The representation used here follows from the finite moment argument below.

Decrease each h slightly, holding r and the shared endpoints fixed. At fixed u the formula for d increases strictly in h, so lowering h drops the minimum and gives two nearby solutions. Since there are finitely many combinations, all are interior for sufficiently small changes. The at-most-two argument gives exact multiplicity.

For completeness, for moments through degree 2n−1 let H be their n-square Hankel matrix and K its one-step shift. If H,K are positive definite, multiplication by x compressed to degrees <n is H⁻¹K, self-adjoint for H. The vector 1 generates the monomial basis up to degree n−1. Thus its spectral measure has n distinct positive nodes with positive masses, reproducing moments by inner products through degree 2n−2 and the last by the shifted form. If H−K is also positive definite all nodes are below one.

### Direct checks

`python3 -B codecheck.py > codecheck.log` decodes all 18 moments of a nine-source example, checks the rational ambiguity and certifies **32,768 alternatives** on 46 samples (also 8 and 128 alternatives at smaller sizes). For B=3,7,15 take d=3B, c=4^(−d−3), m_{d+1}=s_{d+1} and solve backwards m_i=s_i−m_{i+1}. Reduce h by a fraction 10⁻¹⁶ in each block. Integer and Fraction comparisons bracket the two solutions on either side of u within relative 10⁻⁵. Enclose all affected moments by those bracket endpoints. For K and H−K divide entry i,j by s_{i+j+e}2^((i−j)²), e=1,0 respectively, a positive diagonal congruence since the divisor is √(s_{2i+e}s_{2j+e}). One 180-trit interval LDL certificate for each form covers the entire box. Thus at B=15 every alternative comes from a positive 23-atom fit, and no enumeration of the alternatives is needed.

### If every sliding triple contributes a threshold, exactly which raw samples suffice?

For a finite trace of length at least three, take positive mixtures with positive definite two-by-two Hankel forms on every triple. Suppose all one-source thresholds on consecutive triples are retained. An arbitrary prescribed set of raw readings guarantees unique trace recovery for **every** positive full-rank input iff it contains an adjacent pair. Sufficiency follows by propagating the rank-one equation in both directions. Necessity is more delicate. Even many nonadjacent readings can fail together.

Write s_i=m_i+m_{i+1}, u_i=s_{i+1}/s_i. First construct an interior central trace and a nonzero direction g with g_i=0 at all retained positions and

    g_{i+2}=2u_i g_{i+1}−u_i²g_i.

Between consecutive retained positions j and j+L, L≥2, set u_{i+1}/u_i=sec²(π/L) for i=j,…,j+L−3 if L≥3. Start with g_j=0, g_{j+1} nonzero and propagate. For h≥1 through L divide g_{j+h} by g_{j+1} times the product of u_j through u_{j+h−2}. The result is sec(π/L)^(h−1) sin(hπ/L)/sin(π/L), from the constant-coefficient recurrence. Thus the next zero is exactly j+L. At length two the recurrence gives the zero immediately. Continue between segments and propagate backwards and forwards outside the retained region, using invertibility of the two-term state update. With zero or one retained position there is at most one zero to impose, so choose any nonzero solution satisfying it.

Such central moments exist. Set all unspecified successive ratios to a common sufficiently large value, extending the sequence as needed for a long odd truncation of s. Divide each Hankel entry s_{i+j+e}, e=0 or 1, by √(s_{2i+e}s_{2j+e}). If an unspecified ratio appears between these endpoints (its three consecutive indices lie in the closed interval), the normalized off-diagonal tends to zero as that ratio grows, by strict discrete convexity of the corresponding hinge in log s. Otherwise the ratios there are constant, say r, giving r^(−(i−j)²/2). For fixed parity of endpoints the resulting blocks are positive definite Gaussian matrices. To see the block split explicitly, a single hinge with vertex at a same-parity endpoint would allow two neighboring blocks to share that endpoint. Here each free stretch between prescribed runs has at least two consecutive hinge vertices, so an opposite-parity vertex separates the blocks. Extend by free ratios at the outer ends. Consecutive endpoint pairs not cut by an opposite-parity vertex belong to the same constant-ratio run, since every intervening same-parity free vertex has a free neighbor. Positive definiteness follows for sufficiently large finite ratios. The spectral construction above then gives an interior trace after scaling all factors small and dividing masses by 1+x, which preserves the ratios. Use the resulting scaled u_i in the recurrence for g.

The recurrence gives equality to first order in the perturbation. To obtain **exact twins**, change the central sums s_i to S_i near s_i and choose traces M±εg with M_i+M_{i+1}=S_i. Set S₀=s₀. For a triple of direction entries (a,b,c), let D=a+2b+c and N=ac−b². Equality of the two thresholds after cross multiplication is precisely

    a S_{i+1}² − 2b S_i S_{i+1} + c S_i² = ε² N D.

Here N=−(b−u_i a)². When a≠0 choose

    S_{i+1} = [b S_i + (a u_i−b) √(S_i²−ε² aD)] / a.

When a=0 the equation is linear with b≠0. Both choices approach the central values continuously, even at a double root. Solve backwards for M starting with the original final reading. For small nonzero ε both traces remain interior. All scheduled raw readings and all triple thresholds agree exactly, yet the traces differ. This completes the erasure criterion.

`python3 -B twins.py > twins.log` constructs 14 readings with retained indices 0,3,7,13. The three gaps are 3,4,6. It uses s₀=1, u₀=2⁻⁹⁰, free ratios 4096, g₀=0, g₁=s₁, ε=10⁻¹² and M₁₃=s₁₃. Computation is normalized by s_i. The script verifies the exact recurrence, positive radicals and four 240-trit interval LDL certificates for the two moment vectors, so each comes from seven positive atoms. Equality of all twelve thresholds follows from the displayed identity.

## Remaining question

The gain example exhibits equal threshold curves under tied residual bases. A classification of all such ties beyond the affine-independence theorem remains open.

## Sources and reproducibility

This draft adapts Run 104, `../../../../Run_104/duck_run_20261226T015207Z/peers/ONE/REPORT.md`, lines 33–44 and 410–557. Its evidence register is `../../../../Run_104/duck_run_20261226T015207Z/peers/ONE/RESULTS_INDEX.md`, ONE-33–47. Resolve script names, logs, input files and returns against that directory. The complete inventory appears under R104 in the accompanying manuscript index. The data are synthetic. Preserve the original records and use a separate working copy for generator scripts. The source manifest is `ARTIFACTS.sha256`.
