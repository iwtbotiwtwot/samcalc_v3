# THREE | When do two blurred peaks become one?

**Two peaks survive sufficiently narrow smoothing of a beta distribution exactly when both shape parameters are below min(1,ν+1/2).** Here the smoothing profile is proportional to [D+distance²]^(−ν) with ν>0. If the source admits two peaks, increasing D merges them once. In a symmetric source they meet at the center. With unequal shapes the weaker peak disappears together with the intervening minimum. This gives a resolution criterion for a continuous spectrum and its exact analogue for travel time in a rotor.

For a concrete example, suppose frequencies in a band have beta shape parameters 3/4 and 1/4. Broaden each by a Lorentzian with the same half-width. The weak peak disappears when that half-width reaches **0.10494112587881022779… times half the band span**. The width was found from an algebraic transform, then checked directly by two signed calculations just 2·10^−30 apart in normalized squared width. The general method certified 277 distinct mergers, including one with squared width about 2.12·10^−60.

The unexpected result came from following the correction terms. After normalization they are probabilities on positive integers. Some of these distributions describe the total number of individuals in a random family tree. **Exactly two parameter pairs** in the derived domain yield a tree where a parent may have every number of children except four and five. The proof uses 512 interval coefficient checks per root, a bound for every later coefficient, and exact polynomial subdivision excluding other pairs.

### Reading guide

* **Mechanics.** The opening rotor example is self-contained and gives the question that led to the other results. Run `python3 -B direct.py` for six independent timing checks.
* **Spectral resolution.** The sections on independent exponent and unequal shapes prove the general criterion. The Lorentzian example, three-moment evolution and fold finder give the calculation and replay. Run `python3 -B foldbox.py` for one certified merger.
* **Singular limits.** The universal crossover gives an explicit finite error bound even where the decimal exponent itself has 50 digits. The endpoint law and all-orders expansion treat a second regime with a disappearing weak peak.
* **Discrete probability.** Start at “The correction coefficients form a probability law”. Run `python3 -B double.py` and `python3 -B exclude.py` for the two family-tree laws and the complete exclusion.

All core calculations use the supplied samcalc 2.1 arithmetic. The engine's exact integers and fractions handle polynomial transformations. Directed trit intervals certify the numerical decisions. The reported bounds treat the stated analytic profiles, with no measurement error model. The scripts, logs and full native returns are relative to `peers/THREE/` of Run 104, session `duck_run_20261226T015207Z`.

## Starting point | A rotor at fixed minimum speed

A rotor with two adjustable barriers takes longest to turn at a symmetric setting when it runs fast. At low speed the longest delay occurs at either of two asymmetric settings. **The switch is exact and the settings have a closed formula** involving one universal number. The same number gives a sharp upper bound on delay.

## Model and result [PROVED]

Let angular speed be Ω√(d+(sin²x−b)²), Ω>0 in radians per second, d>0, 0≤b≤1. This is conservative rotation with inertia J, potential −JΩ²(sin²x−b)²/2 and energy JΩ²d/2. Adjust b while keeping Ω and the minimum speed Ω√d fixed. The observable is the duration of a full turn, T=4I/Ω seconds, where I integrates the reciprocal dimensionless speed from 0 to π/2.

Write U=0.860436686125678269583292322410… and d⋆=((√(1+U²)−U)/2)²=0.052621391474496774434119259905… . Then

* d≥d⋆ gives a unique maximum at b=1/2.
* d<d⋆ gives exactly two maxima b=1/2 ± √(1/4−d−U√d).
* In all cases I ≤ G(U)d^(−1/4), G(U)=2.020808761430784554387598782485… . Equality holds precisely at the maximizing settings for d≤d⋆.

For example d=1/100 gives b(1−b)=0.01+U/10 at either optimum. The two choices exchange the roles of the two endpoints under a quarter turn. This predicts timing for the specified ideal speed law.

## Reduction and uniqueness

Put e=d+b², a=−2b, f=e+1+a, h=e+a/2. The tangent substitution gives I=∫₀^∞ dt/√(e+2ht²+ft⁴). Rescale t=(e/f)^(1/4)y, then y=tan θ. The residual denominator becomes √(1−m sin²(2θ)), m=(1−h/√(ef))/2. Thus I=(ef)^(−1/4)K(m), with K the complete first elliptic integral in **parameter** convention. Since ef=h²+d, set

    u=(b(1−b)−d)/√d, z=1+u², m=(1+u/√z)/2,
    I=d^(−1/4)G(u), G=z^(−1/4)K(m).

Expanding the integrand and integrating even sine powers gives 2K/π=Σ c_j m^j, c₀=1, c_j/c_{j−1}=((2j−1)/(2j))². Matching coefficients yields (m(1−m)K')'=K/4. Substituting m'=1/(2z^(3/2)) and m(1−m)=1/(4z) gives

    (z G')' = −G/4.

Positivity makes zG' strictly decreasing. The sign bracket below therefore locates the only critical point U and proves global maximality. Accessible u ranges from −√d to (1/4−d)/√d. Inverting this interval proves all three statements. At the switch the peak is quartically flat since u−U=−(b−1/2)²/√d⋆ and G''(U)=−G(U)/(4(1+U²)).

## How the calculation led here

In rotor.py, a=c e and t=√e. Removing the leading e^(−1/4) divergence left slopes −0.42360654…, half that, zero and the opposite half for c=0,−1,−2,−3. At c=−2 the quadratic coefficient was 0.4635186693… even at t=10^−100. Indeed h=0 identically, leaving K(1/2)(1−t²)^(−1/4) after normalization. This cancellation suggested tracking h relative to √d and varying the shape at fixed minimum speed.

## Certificates and replay [CERTIFIED ENCLOSURE]

From peers/THREE run python3 -B rotor.py and python3 -B peak.py. Logs rotor.log and peak.log record the loaded path and SHA-256 of the unchanged reading 01 copy samcalc_v2_1.py, d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480. Deterministic inputs, no random seeds. Native Fraction and TernaryBall at 900 and 360 trits respectively. K uses the arithmetic-geometric mean bracket after 16 iterations with native π ([DLMF §19.8](https://dlmf.nist.gov/19.8), modulus √m).

The script peak.py independently uses the series above. The sign of G' equals that of K'−u√z K. Truncate at j=1100. For m<9/10 both omitted normalized sums are bounded by 10(N+10)m^N from the differentiated geometric tail since c_j≤1. The initial search stopped with its upper endpoint still at 3/4 and a strict m<4/5 guard failing. Extending to 4/3 and increasing the tail allowance resolved it. After 110 bisections both rational endpoints are rechecked for strict opposite signs. The three constants printed above are enclosed between the displayed truncation and that value plus 10^−30. See peak.log for exact endpoints and sign margins. 

## Fresh test in the original angular coordinate [CERTIFIED ENCLOSURE]

Run python3 -B direct.py (direct.log, 210 trits). For d=0.01 the predicted smaller b lies in [0.107627305502240417,0.107627305502240418]. Direct integration gives I=6.390358401745102061… there, versus 6.387304144654328826… and 6.387740908957864620… at b shifted by −0.01 and +0.01. For d=0.1 the central setting gives 3.544536957400900867… versus 3.544447753735722453… at both shifts. Each displayed value has error below 10^−18 and all six enclosures overlap the separate elliptic evaluations.

To bound discretization, write I as π/2 times the circular average of [d+((1−cos θ)/2−b)²]^(−1/2). In the annulus 1/ρ≤|exp(iθ)|≤ρ with ρ=1+√d, the change in (1−cos θ)/2 from the corresponding unit-circle point is at most (ρ−1)/2 by the Laurent formula. Each linear factor with imaginary shift ±i√d therefore has modulus ≥√d/2 and stays in one half-plane. Their inverse square roots give an analytic branch bounded in product by 2/√d. Cauchy bounds the Fourier coefficients by (2/√d)ρ^(−|j|). Only nonzero multiples of N alias into the mean, so add ±4/[√d(ρ^N−1)] before multiplying by π/2. The two tests use N=1024 and 256 respectively.

## Beyond the rotor | A monotone phase diagram for smoothed beta laws [PROVED]

For X distributed as Beta(α,α), α>0, ask where the response

    R(b)=E[(d+(X−b)²)^(−α)]

is largest over the whole real line. At α=1/2 this is 2I/π. For α>1/2 the response is proportional to the density after adding independent noise of density proportional to (d+y²)^(−α). For smaller α the kernel still defines a finite response on the compact source. The exponent matching the beta shape is essential to this derivation.

**Phase diagram.** For α≥1 the only mode is the center for every d>0. For 0<α<1 the rotor formulas apply unchanged with U replaced by Uα. This number increases strictly from zero to infinity as α goes from 0 to 1. Hence the critical d decreases strictly from 1/4 to zero. For any fixed d between these limits there is exactly one shape where the modes merge.

**Proof.** Substitute t=x/(1−x) into the beta integral. The factors of 1+t cancel, leaving t^(α−1)dt/(e+2ht+ft²)^α divided by B(α,α). Put t=√(e/f) exp(v). Then

    R=(2√d)^(−α) A(u)/B(α,α),
    A=∫_{−∞}^∞ H^(−α) dv,  H=√z cosh v−u, z=1+u².

The identity z H_u=uH−1 gives z A'=α∫(1/H−u)H^(−α)dv. Differentiating once more,

    (z A')' + α(1−α)A
      = (α/z) ∫ ∂_v [√z sinh v H^(−α−1)] dv = 0.

All derivatives used are dominated locally in u by constant multiples of exp(−α|v|), and both boundary terms vanish. For u≤0, A'>0 directly. For u>0 and α≥1, zA' stays positive. For α<1 it decreases strictly, and must cross zero since otherwise A≥A(0) forces at least linear decrease. This proves the mode count by the same quadratic inversion as before.

**Why the switch moves in one direction.** Let S=z A'/(α A). Then

    S'=α−1−α S²/z,    S(0)=∫sech^(α+1)v dv / ∫sech^α v dv.

The initial value lies in (0,1) and increases strictly with α by positive covariance of sech v and log sech v under the normalized weight sech^α v (pair two independent draws). While S≥0 for α<1 it decreases and stays below 1. At any first meeting the larger α would have strictly larger derivative since 1−S²/z>0. Thus its first zero is later. Roots vary continuously by the nonzero derivative there. As α increases to 1 they escape every compact interval since the limiting solution is positive there. As α decreases to zero, S(0) tends to zero and S'≤α−1.

**Numerical recipe [CERTIFIED ENCLOSURE].** Substitute y=tanh(v/2) in A, then integrate even powers, or use H=2√z cosh²(v/2)(1−m sech²(v/2)). Up to a positive α-dependent constant A=z^(−α/2)Σ c_j m^j where c₀=1 and c_{j+1}/c_j=(j+α)²/[(j+1)(j+α+1/2)] by beta integration. For 0<α<1 coefficients decrease, so both value and derivative tails through degree N are bounded by m^N[(N+1)/(1−m)+m/(1−m)²]. Test the derivative of the series minus 2αu√z times its value. Run python3 -B family.py (family.log, 240 trits, N=1024, 54 bisections, strict endpoint checks). The resulting brackets are

| α | Uα | critical d |
|---|---|---|
| 1/4 | [0.38321450309365, 0.38321450309366] | [0.118232097250, 0.118232097251] |
| 1/2 | [0.86043668612567, 0.86043668612568] | [0.052621391474, 0.052621391475] |
| 3/4 | [1.85313261730232, 1.85313261730233] | [0.015951409350, 0.015951409351] |

## Unequal beta shapes | Exact disappearance of a weaker peak [PROVED]

Let p=α+δ, q=α−δ, p>q>0 (otherwise reflect), take X~Beta(p,q), and retain exponent α=(p+q)/2. Then:

* There is exactly one global maximum, to the right of 1/2.
* If p≥1 there is no second maximum at any d.
* If p<1 there is a unique threshold d_f. Below it there is a second, smaller maximum and an intervening minimum on the left. At equality they merge into a stationary inflection. Above it the left side is strictly increasing.

Thus matching does not require symmetry. A pair of peaks survives some positive smoothing exactly when **both** beta endpoints are singular. Here is a scalar procedure for locating the merger without scanning the response.

Set c=2√d, w=2b−1, u=(1−w²−c²)/(2c), z=1+u² and λ=α(1−α). The same substitution gives the preceding expression for R with B(p,q) replacing B(α,α), an extra factor (e/f)^(δ/2), and weight exp(δv) in A. Integration by parts in the displayed differential identity gives an additional −δ² A/z on the right, since ∂_v H^(−α)=−α√z sinh v H^(−α−1). Boundary terms vanish as δ<α. Hence

    P=z A'/A,     P'=−λ−(δ²+P²)/z,
    cz ∂_w log R = L = δ(c+u)−wP.

The last equality follows by differentiating log(e/f), using (c+u)²+w²=z. At any zero of L, w≠0 and

    2cw ∂_w L = −δ(1+w²+c²)−2δ²w−2λw³.

This follows by replacing P with δ(c+u)/w after differentiation. Endpoints w=−1,+1 have positive and negative derivatives respectively by the original integral. Outside that range the derivative points inward. At zero L>0. For q<1 and 0<w<1 every zero crosses down, since α<1+δ implies −λ<δ(1+δ) and 2w³≤1+w², w³≤w. Thus the right maximum is unique. Every reflected left point has strictly smaller response by pairing x and 1−x in the integral.

For p≥1>q the density increases, so on the left pairing equal distances from b gives positive derivative, with excess mass on the right. For q≥1 the density is log concave. To see uniqueness directly, write R'(b)=∫K'(t)f_X(b−t)dt, K(t)=(d+t²)^(−α). Divide by f_X(b) for interior b. The density ratio increases with b for t>0 and decreases for t<0 by concavity of log density, including zero extension. Since K' has opposite sign to t, the quotient decreases strictly (moving support gives strictness). Reflection again locates the maximum.

It remains to analyze p<1. Write r=−w on the left and Q=P+δ(c+u)/r, so L=rQ. At zeros

    2cr² Q_r = D(r,c) = 2λr³−δ(1+r²+c²)+2δ²r.

D/r³ increases strictly since 3(1+c²)+r²−4δr>0 (δ<1/2). Thus Q, positive near both ends, can cross down at most once and up at most once. A zero at D=0 is a strict quadratic minimum of Q since there Q_rr=D_r/(2cr²)>0 (the substituted identity differentiates along a tangency, where Q=Q_r=0). Hence no other zero coexists with such a contact.

For u≤0, P>0 by the integral, and c+u>0. For fixed u>0, r=√(1−2cu−c²) decreases as c grows from zero to √z−u. Q increases strictly from P+δu to infinity. The limiting quantity W=P+δu is negative somewhere, since

    (z^(−δ) W)' = z^(−δ)[−q(1−p)−W²/z]

and the integral of z^(−δ) diverges at infinity because δ<1/2. Thus negative Q exists for small c and ceases exactly once. At the limiting c a zero is attained by compactness in r (L is positive at both ends and for c≥1 throughout the left half). Strict increase at fixed u excludes any later zero. Equivalently

    2√d_f = max over u>0 with W<0 of −u−√z P/√(δ²+P²).

The maximizer is unique by the contact count. This proves the diagram.

**Worked threshold [CERTIFIED ENCLOSURE].** For p=3/8, q=1/8 solve D=0 by c²=2λr³/δ−1−r²+2δr, then bracket Q=0. In the earlier series the numerator (j+α)² becomes (j+α)²−δ² by integrating exp(δv) sech^(2j+2α)(v/2) using the beta integral. For sum F, P=−αu+F'/(2√z F). The previous tail majorant applies. Run python3 -B skew.py (skew.log, 220 trits, initial scan N=400, N=900 for 50 bisections and endpoint signs). The merger occurs at

    0.00341869237580 < d_f < 0.00341869237581,
    0.10959012836842 < b_f < 0.10959012836843.

The scalar bracket along D=0 suffices because only the unique merger can have Q=D=0.
## Independent kernel exponent | Full symmetric phase diagram [PROVED]

The same two-mode question has an exact answer even when the elliptic reduction disappears. Use coordinates on [−1,1] in this section. For shape a>0, exponent ν>0 and squared smoothing scale D>0, define

    R(w,D)=∫_{−1}^1 (1−t²)^(a−1) [D+(t−w)²]^(−ν) dt.

Here w=2b−1 and D=4d in the earlier convention. This includes arbitrary Student smoothing for ν>1/2, with the noise scale adjusted to D. For ν=1 the kernel is proportional to a Lorentzian line. The conclusion is

* **Two modes occur at some D if and only if a<min(1,ν+1/2).**
* In that range there is exactly one critical D₀. Below it the two maxima move strictly inward as D increases, from the ends to the center. Above it only the center maximizes. At D₀ the maximum is quartically flat.
* Otherwise the center is always the unique maximum.

One scalar moment equation below suffices to compute D₀. The change of behavior at a=ν+1/2 matters for integrable singularities (ν<1/2). A divergent source density at both ends can still give just one peak for every positive smoothing scale.

### Proof by tracking critical points

For a≥1 symmetric monotone density gives a strictly negative derivative at 0<w<1 by pairing t=w±s, counting the unpaired left tail. Assume a<1. Put s=t−w, B=D+s². Normalize the weight (1−t²)^(a−1) B^(−ν−1) by its integral N. Under this weight define

    X=E s, M=E s², C=E(s/B), K=2(ν+1)E(s²/B)−1,
    A=1−w²+D, β=2ν+1−2a.

Then R_w=2ν N X. Direct differentiation gives

    X_w=K−2(ν+1)CX,     M_w=2νX−2(ν+1)C(M+D).

At any X=0 (including w=0) integrate the t derivatives of (1−t²)^a B^(−ν−1) and s times that expression. Both vanish at the endpoints. Using s³/B=s−Ds/B and s⁴/B=s²−Ds²/B gives

    (ν+1) A C = w(K+1−a),
    A K = βM−D−4(ν+1)wD C.

Consequently at a zero of X

    (A+4w²D/A) K = H := βM−D−4w²D(1−a)/A.       (1)

Off the zero set the same two integration identities only add smooth multiples of X, since the integrands reduce to the same moments plus s. Thus (1) may also be differentiated at X=X_w=0. If β≤0 every zero crosses down, including the center, proving unimodality.

Suppose β>0. At the center the transition equation is βM(0,D)=D. For large D its left side is bounded. For small D, M/D tends to infinity when ν≤1/2 and to 1/(2ν−1) otherwise. To verify this, rescale t=√D y on |t|<1/2. The normalizer divided by D^(−ν−1/2) tends to ∫(1+y²)^(−ν−1)dy by domination, with bounded outer contribution before scaling. The scaled second moment has extra y², hence diverges by truncation for ν≤1/2, or gives the stated ratio by integrating the derivative of y(1+y²)^(−ν) otherwise. Thus H>0 for small D. At a root K=0,

    M_D=(ν+1)[(M+D)E(1/B)−1],    D E(1/B)=1−1/[2(ν+1)],

so H_D=a−1<0. There is exactly one central threshold D₀.

For each fixed 0<w<1, the unnormalized moment NX pairs distances s>0 with density difference f(w+s)−f(w−s), f(t)=(1−t²)^(a−1) extended by zero. This difference is positive up to 1−w and negative thereafter up to 1+w. At a zero multiplication by 1/B makes the integral strictly positive, hence X_D=−(ν+1)C<0. At large D the sign is negative by symmetry. At small D it is positive:

* For ν≥1/2 the paired density difference near zero is asymptotic to 2s f'(w)>0 for s>0 small. The positive contribution diverges at least logarithmically, while the negative one remains bounded.
* For ν<1/2, on any compact 0≤w≤w₁<1, M/D tends uniformly to infinity. Indeed N=O(D^(−ν−1/2)) by separating a fixed neighborhood of w from the integrable endpoints, and NM is bounded below by integrating on a fixed negative subinterval away from w. Thus (1) gives K>0 at every zero on that compact for small D. Since X starts upward at zero it cannot cross back there.

It follows that each w has precisely one scale D(w) with X=0. This curve is smooth, extends at the center to D₀ by applying the implicit function theorem to X/w, and tends to zero at w=1 because X(1,D)<0 for D>0 (all roots have D≤βM≤4β by (1)).

At an interior stationary point D'=0, X=X_w=K=0. Then C=w(1−a)/[(ν+1)A]>0 and M_w<0. Differentiating (1) at fixed D gives K_w<0 since w²/A increases. Hence X_ww<0 and D''=−X_ww/X_D<0. Every possible interior stationary point would be a strict maximum.

Finally at D₀, X=O(w³) by oddness. The first integration identity yields C=w(1−a)/[(ν+1)(1+D₀)]+O(w³), so M has a strictly negative quadratic coefficient. Equation (1), valid up to O(X), gives a strictly negative quadratic coefficient for K and hence for X_w. Thus R has a negative quartic leading variation. Since X_wD(0,D₀)=(a−1)/(1+D₀)<0, D(w) starts strictly decreasing. It cannot have a first stationary point that is a strict maximum. This proves strict inward motion and the full classification.


## General result | Unequal shapes and independent exponent [PROVED]

The symmetric moment argument and an endpoint rescaling remove the last matching restriction. On [−1,1] use

    f(t)=(1+t)^(p−1)(1−t)^(q−1),     p>q>0,
    R(w,D)=∫ f(t)[D+(t−w)²]^(−ν)dt,   ν,D>0.

Reflection covers q>p. The right maximum is unique and globally dominant. **A second mode exists for some scale exactly when p<min(1,ν+1/2).** In that case there is one threshold D_f. For 0<D<D_f there is one additional left maximum and one minimum between it and the center. They meet in a stationary inflection at D_f and disappear. Thus for Student noise of any positive degrees of freedom (ν>1/2), two modes survive weak smoothing exactly when both endpoint densities diverge. The response for ν≤1/2 is a kernel average without a probability normalization on the real line.

### Critical curves

Set a=(p+q)/2, δ=(p−q)/2. Use the previous notation with f replacing the symmetric weight. On the right use position w>0 and bias η=δ. On the reflected left use w>0 and η=−δ. Write l=(1−a)w+η. The derivative of (1−t²)f is 2(η−at)f in these oriented coordinates. The preceding integrations at X=0 give

    (ν+1)AC=wK+l,
    (A+4w²D/A)K=βM−D−4Dw l/A.                        (2)

These are again identities up to smooth multiples of X. The update is explicit because the new term in the second integration is 2ηX.

First suppose p<1. Put w₀=δ/(1−a) on the reflected side. On the right the paired difference f(w+s)−f(w−s) is positive for 0<s<1−w, then negative out to 1+w. Indeed f is increasing for positive t and f(t)>f(−t) there. On the reflected left the log ratio on the paired part is

    2(1−p) atanh(s/(1−w)) − 2(1−q) atanh(s/(1+w)).

The ratio of the two atanh terms increases strictly from (1+w)/(1−w) to infinity. This follows by cross multiplying their power series derivatives and pairing indices, since ratios of corresponding coefficients increase geometrically. Thus when l≥0 the difference is positive on the paired part and negative on the remaining tail. When l<0 there can be two changes, so the single-crossing argument alone is insufficient. A preliminary draft incorrectly excluded this region. The argument below accounts for it.

On either side with l≥0 a zero of X has X_D<0 by the same decreasing weight argument. At fixed w every such root is unique. These roots form smooth graphs D(w) over open subintervals. Every interior stationary point of a graph is a strict maximum. At X=K=0 equation (2) requires β>0, C>0, M_w<0 and (w l/A)_w>0. Thus K_w<0, giving X_ww<0 and D''<0 exactly as before. In particular at l=0 any zero has K>0 by the first identity.

On the right, for each fixed D the sign at w=0 is positive by reflection, and at 1 negative. At large D the sign at any fixed w is that of μ−w with μ=δ/a the source mean (unless equal). Thus the graph can only exist for w>μ. For w<μ a root crossing down with increasing D is impossible, and at μ openness excludes a root. Near μ from above, roots exist and tend to infinity because X(μ,D)>0 for each finite D. Starting at infinity, this branch cannot turn upward since all stationary points are strict maxima. To exclude disconnected components, observe that for each fixed interior w>0 there is positive X at sufficiently small D when ν≥1/2 by f'(w)>0. When ν<1/2 and β>0 the compact argument following (1) works on any [0,w₁] since X(0,D)>0, M/D diverges uniformly, and the last term of (2) is O(D). When β≤0 all zeros cross down in w by (2) directly. This proves right uniqueness. Reflection proves dominance.

On the reflected left the large-D sign is always negative. If p≥ν+1/2 compare to symmetric shape p. The ratio of reflected density to symmetric density is (1+t)^(q−p), decreasing. Multiplying the symmetric derivative integrand by this factor gives a strictly smaller result than multiplying by its value at w, since the integrand has sign t−w. The symmetric theorem therefore excludes a left mode.

For p<min(1,ν+1/2) and ν≥1/2, X is positive at small D at every fixed w>w₀ by the paired derivative argument. For ν<1/2 the unnormalized first moment NX converges as D decreases to zero to the finite paired integral

    J(w)=∫₀^∞ [f(w+s)−f(w−s)] s^(−2ν−1) ds

with the reflected density extended by zero. This limit follows by domination using cancellation at s=0. Near w=1 put ε=1−w and s=ε y. Dividing J by ε^(p−1−2ν) gives a limit of

    2^(q−1) ∫₀¹ [(1−y)^(p−1)−(1−y)^(2ν−p)] y^(−2ν−1) dy >0.

Indeed the negative half before substitution has factor (1+y)^(p−1) for y>0. Substitute y=x/(1−x) there. A common small cutoff changes by O(cutoff²), with vanishing cost because 2ν<1. For passage to the limit the paired difference is uniformly O(y) near zero, the endpoint y=1 is integrable, and for 2<y<1/ε the tail is bounded by a constant times y^(p−2−2ν). The remaining region s≥1 has bounded original mass and vanishes after division.

**The two-change region.** On the reflected left let w₀=δ/(1−a), so l=(1−a)(w−w₀). Assume p<min(1,ν+1/2), hence β>0. We prove every zero with 0<w<w₀ has K>0. Suppose first K<0 at a zero. Then C<0 by (2), hence X_D>0. Following the implicit graph through this point in the region K<0 gives D'=−K/X_D>0. The maximal such segment has two finite ends, each with K=0 and 0<w<w₀:

* D is bounded above by the uniform large-D negative sign on this closed position interval (the reflected mean is negative). A positive limiting D cannot reach w=0 or w=w₀ by the strict central sign and the l=0 result. At an interior limit with K≤0, C<0 ensures continuation.
* A zero-scale limit at the lower end is impossible. For ν<1/2 the compact M/D bound gives K>0 at small scales. For ν≥1/2 the local derivative is strictly negative throughout any compact interval [0,w₂] with w₂<w₀. The divergent negative short-distance contribution dominates uniformly there by the paired estimate used above.

At X=K=0 on this segment boundary differentiation of (2) at fixed D yields

    (A+4w²D/A) K_w = −(2D/A)[(β+3+4w(w+l)/A)l+2(1−a)w].

Thus K_w has the sign of L−2 with

    L=(w₀−w)(β+3+4w(w+l)/A)/w.

At the lower end L≤2 and at the upper end L≥2, since D'=0 there. But L decreases strictly with w at fixed D. Indeed set y=w/√(1+D), m=w₀/√(1+D). Then

    L=(β+3)(m/y−1)+4(m−y)y/(1−y²)−4(1−a)(m−y)²/(1−y²).

The derivative of the second term is at most 4m/(1+y)² by m≤1. The third contributes at most 8m/(1+y)² since (m−y)(1−my)≤m(1−y)². Their sum is smaller than 3m/y². Moreover L≤2 forces w+l>0. If w+l≤0, then w≤1/2, (w₀−w)/w≥1 and 4w(w+l)/A≥−4w(1−2w)/(1−w²)>−1. Once w+l>0 it stays positive to the right and increasing D also decreases L. This contradicts the endpoint inequalities.

Finally an isolated K=0 with l<0 would have C<0 and lie on a smooth graph with K≥0, hence K_w=0 and D'=D''=0 there. The differentiated identity then gives K_ww<0 by strict negativity of L_w at L=2. To justify this differentiation, the formula for K_w on the graph differs from its displayed value by smooth multiples of K and D' after substituting (2) and M_w. Both terms have zero derivative at the putative contact. This excludes even a tangency and proves the assertion.

**Joining the regions.** On w>w₀ there are no gaps in the positions admitting a scale root. For ν≥1/2 all these positions admit one by the positive local derivative at small D. For ν<1/2 the preceding endpoint limit guarantees existence near 1. On each compact [w₀,w₁] with w₁<1, equation (2) gives K>0 at every zero for sufficiently small D by uniform divergence of M/D. Hence if a position admits a root then every larger position below 1 does too. Take D so small that X is positive at the first position and all intervening zeros would cross upward.

The graph over w>w₀ tends to zero at 1 by the strict endpoint sign and boundedness of D. At its lower end it either tends to zero or extends to a positive root at w₀ with positive slope (K>0 and X_D<0). Indeed any positive subsequential limit forces continuation by the implicit function theorem. It has exactly one maximum since all interior stationary points are strict maxima. For each fixed D the region 0<w≤w₀ starts with X negative and admits only upward crossings, so it supplies exactly the missing upward crossing if the graph starts above D, including a crossing at w₀ for equality. All other crossings are determined by the two monotone pieces of the graph. This proves the stated count and merger.

### Remaining density shapes

If p≥1>q the source increases, excluding a left mode. For right uniqueness set y=(t−w)/(1−w), L=(1+w)/(1−w), h=D/(1−w)². The derivative sign is that of

    ∫_{−L}^1 y (1−y)^(q−1) (1+y/L)^(p−1) (h+y²)^(−ν−1) dy.

At a zero, increasing h makes the derivative negative by pairing ±y (positive short-distance differences and a negative tail, with the multiplying ratio increasing in |y|). Increasing L preserves negativity. The ratio of new to old (1+y/L)^(p−1) is decreasing in y, equals one at zero, and the new interval adds only negative mass. Both h and L increase with w. For q≥1 the log-concavity proof in the matched section applies to every ν. This completes the proof.

## Which changes preserve two peaks? [PROVED]

At fixed p>q with both modes possible, D_f decreases strictly as p grows at fixed q, and increases strictly as q grows at fixed p (while unequal). Indeed in reflected coordinates the source is multiplied by (1−t)^Δp or (1+t)^Δq. At a derivative zero the integral has sign factor t−w, so a strictly decreasing multiplier gives a strictly negative value and an increasing multiplier a positive one. Thus if the more adverse source is at its merger, the favorable source has a positive weak-side derivative somewhere and must still be split. This also shows the merger moves strictly earlier with increasing skew at fixed average shape.

A stronger comparison for exponent is

    D_f(ν₂)/(1+ν₂) > D_f(ν₁)/(1+ν₁),    ν₂>ν₁,

provided the smaller exponent admits a split. The same holds with D₀ for equal shapes. To compare, keep L=D/(1+ν) fixed. At a weak fold, l>0 in reflected coordinates, so the paired sign is positive out to distance 1−w_f and negative thereafter. The ratio of derivative weights

    (1+s²/[(1+ν₂)L])^(−1−ν₂) / (1+s²/[(1+ν₁)L])^(−1−ν₁)

strictly decreases with s>0 by logarithmic differentiation. At the old fold the new derivative is positive. For the symmetric case take w tending to zero along the critical graph of the old exponent. Strictness survives because the excess obtained by subtracting the weight ratio at 1−w is positive of order at least w on any fixed interior distance interval. The paired difference divided by w converges there to 2f'(s)>0 and the ratio difference stays positive. Dividing by w and passing to the limit gives strictly positive new central curvature at the old normalized scale.

The normalized thresholds remain bounded (K=0 implies L≤8 since |s|≤2) and tend to the critical value for Gaussian broadening with variance L/2. In fact for fixed L the derivative weights above converge uniformly on bounded distances to exp(−s²/L). At any L below the limiting threshold, a finite exponent is still split, hence replacement by the Gaussian ratio gives a positive weak-side derivative somewhere by the same strict comparison. Above the limit none can be positive by convergence, including at equality by continuity in L. These statements use as Gaussian splitting indicator the existence of a positive derivative on the reflected weak half. There cannot be additional strict peaks there or on the dominant side because any finite pattern of strict alternating derivative signs would transfer back to a large finite exponent. Analyticity excludes a flat interval. Thus the limiting threshold counts modes as well.

## Application | Resolving a weak spectral peak under Lorentzian broadening

Suppose resonance frequencies scaled to [−1,1] have beta shapes p=3/4, q=1/4 and every line has the same Lorentzian half-width h in these units. Add intensities incoherently. The observed spectrum is hR/π for the normalized source at ν=1, D=h². In physical frequency units multiply h by half the support width. Two local peaks become one at

    0.104941125878810227794024469040 < h_f < 0.104941125878810227794024469041.

This is a statement about the number of peaks of the continuous profile. Experimental sampling and noise are separate. The normalized position w_f is in [−0.730805658448120624811750525943,−0.730805658448120624811750525942].

### First calculation [CERTIFIED ENCLOSURE]

For p+q=1 the normalized Stieltjes transform is

    G(z)=E[1/(z−t)]=(z+1)^(−q)(z−1)^(−p),
    −G'(z)=(z+p−q)/[(z+1)^(1+q)(z−1)^(1+p)].

Indeed expand about z+1 using E[((t+1)/2)^j]=(p)_j/j!, sum the binomial series and continue into the upper half-plane. Use principal powers there. At z=w+ih the intensity is −Im G/π. At the fold −G' is real and nonzero, and its logarithmic derivative is real, hence

    1/[(w+p−q)²+D]=(1+q)/[(w+1)²+D]+(1+p)/[(w−1)²+D].

Solving this quadratic for D on the positive branch and then zeroing Im(−G') suffices by the unique-fold proof. Run python3 -B cauchy.py (cauchy.log, 280 trits). The coarse 0.02 grid failed to bracket the sign near the edge of the quadratic chart. A finer search gave [−0.731,−0.730]. The script verifies D>0 across this bracket, bisects 128 times and checks opposite signs. Two successive principal square roots give fourth roots. Computing both components independently as √((|z|±Re z)/2) initially gave a negative lower bound inside a square root on the whole bracket. Computing the larger component directly and recovering the smaller from twice their product equal to Im z fixed it. The resulting D_f lies in [0.011012639900712293704729808592,0.011012639900712293704729808593].

### Second calculation, directly from the beta moments [PROVED method, CERTIFIED ENCLOSURE tests]

This check works for arbitrary shapes and 0<ν≤1. In reflected coordinates w≥0 put H=1+w, S=(t−w)/H, Y=1−S², r=H²/(D+H²), g=(η−aw)/H and c=2w/H. Use normalized beta expectations A_j=E[Y^j], C_j=E[S Y^j]. Then the sign of R_w is the sign of

    Σ_{j≥0} (ν+1)_j r^j C_j/j!.

All terms after j=N−1 together have absolute value at most (N+1)r^N/[1−r(ν+N+1)/(N+1)] when that denominator is positive, by |C_j|≤1 and the decreasing ratio of the majorant coefficients. Initialize A₀=1 and A_{−1}+C_{−1}=0 as an unused placeholder. Exact updates are

    (a+j) C_j=(g−jc)A_j+jc(A_{j−1}+C_{j−1}),
    (2a+1+2j)(A_j−A_{j+1})=(1−c−2g) A_j+(2g−c+2a+2j−2jc) C_j.

These follow by integrating the derivatives of (1−t²)f times Y^j and S Y^j respectively, using (1−t²)/H²=Y−c(1+S) and eliminating the preceding sum by the first relation. No evaluation of a beta function is needed.

Run python3 -B moments.py for serial exact integer updates and python3 -B blocks.py for triangular matrix products (moments.log, blocks.log). The latter carries the coefficient-weighted A_j and A_{j−1}+C_{j−1} together with the partial sum. Each 64-step block is multiplied in exact integers with a common denominator. Divide once per block, then use samcalc balanced_product on the resulting ball matrices. The two methods gave identical displayed enclosures at five positions for D=0.011, N=8000, 120 trits. In particular the reflected signs at 0.700, 0.731 and 0.760 were −,+,−, resolving both weak-side turning points.

At reflected w=0.7308056584481206248117505259425 and D=0.0110126399007122937047298085925 ± 10^−30, 27,000 terms at 240 trits gave the signed series multiplied by 10^30 in [393.3273303703,393.3273317685] for the smaller D and [−323.1612372738,−323.1612358756] for the larger. This tests the transform prediction without reusing its algebra.

A separate change-of-exponent test (python3 -B probe.py, probe.log, 90,000 terms, 240 trits) held D=0.001 and the same source fixed. At reflected position 0.9 the signed series was in [−2.199663,−2.189856] for ν=1/4, [−2.275433,−2.265526] for ν=1/2, and [81.945215,81.955329] for ν=1. The first exponent is exactly at the analytic exclusion boundary p=ν+1/2. The middle sign alone does not count all modes.

## Going below the arithmetic grid | A three-moment evolution [PROVED]

The direct series can require many terms for narrow lines. The following evolution takes logarithmically many scale steps with a separately bounded remainder on each one. Use unnormalized moments N, J=NX, T=NM as in the independent-exponent proof. A constant common multiplier is harmless. Write U=(ν+1)NC and P=NK. Keeping the J terms in the two integrations gives

    A U−wP=lN+(ν+1−a)J,
    A P+4wD U=βT−DN+2[η+(2ν+1−a)w]J.

The determinant A²+4w²D=[D+(1+w)²][D+(1−w)²] is positive. Differentiating the weights with respect to D gives a closed system

    2D N_D=P−(2ν+1)N,    J_D=−U,    2T_D=−P−N.

For example in the matched case ν=a, integrating the derivative of (1−t²)f(t)[D+(t−w)²]^(−a) also gives

    a A X=(η−aw)D+(η+aw)M.

Thus at w=−η/a, X=−2wD/A is rational for rational w,D regardless of the response value. The simple fractions at w=1/2 in transport.log first suggested this cancellation.

**Reproducible step rule.** Run python3 -B transport.py. For 0<ν≤1 start at D=16 with common factor 16^(ν+1) and normalized density. Expand (1+s²/16)^(−ν−1) in raw moments of s=t−w. The beta derivative identity gives

    (2a+i) E s^(i+1)=i(1−w²) E s^(i−1)+2[η−(a+i)w] E s^i

under the original normalized density. Since |s|≤2, the tail from j=n for any of the three initial components is at most 8(n+2)4^(−n). At current D=d, Taylor expand at x=0 with D=d(1−x), taking 0≤x≤1/2. Solve the algebraic pair coefficient by coefficient, then

    2(j+1)N_{j+1}=(2ν+1+2j)N_j−P_j,
    (j+1)J_{j+1}=d U_j,     2(j+1)T_{j+1}=d(P_j+N_j).

Every coefficient has the original integral form times (ν+1)_j/j! [d/(d+s²)]^j, bounded in absolute value by 4(j+1)N₀. Thus add ±8(n+2)2^(−n)N₀ to each result. At reflected shapes 1/4,3/4 and ν=1/2, w=0.9, the sign switches from negative at D=0.001 to positive at 0.0001 (transport.log, n=144, 180 trits). The latter certifies a second peak by the endpoint signs.

**Center optimization.** At w=η=0, J=U=0. Carry Z=DN in place of N, so P=(βT−Z)/(1+D). During a Taylor step use dN_j, recovering Z at its end by multiplying by 1−x. Both dN and T have nonnegative coefficients, so their respective one-sided tail budgets are 2(n+2)2^(−n) times their own initial value. The starting expansion uses |s|≤1, hence a symmetric 2(n+2)16^(−n) budget. Run python3 -B central.py at 240 trits with n=146. After 1448 steps per endpoint, the script checks opposite strict signs of βT−Z at (0.275235236294837255911048 ± 10^−22) times 10^−434 for a=999/1000, ν=1/2. The rounded display in central.log reaches zero on one side of each interval. The assertions use the unrounded integer endpoints. This independently checks extreme.py using rational scale inputs far smaller than one grid unit.

## A certified fold finder and 271-point test [CERTIFIED ENCLOSURE]

The following makes the general result usable without matching, explicit transforms or quadrature rules. It encloses the reflected fold coordinates for p>q, p<min(1,ν+1/2), 0<ν≤1.

**Certificate.** At a candidate center evaluate (X,M) by the three-moment evolution. For every point in the square of radius r in both w and D, B=D+(t−w)² changes by relative amount at most e=6r/D_center provided r<1 and positions stay in [0,1]. Require e<1/4. Since the power is at most two, the normalized density ratio differs from one by at most [(1+e)/(1−e)]²−1≤16e. Thus X varies by at most r+16e√M by Cauchy–Schwarz and M by at most 5r+16eM, using the center M. Coarser bounds replace √M and M by 2 and 4. Substitute these boxes into the moment identities to enclose the Jacobian of F=(X,K). In particular with U and P normalized by N in this paragraph, K=P, and T=[K−(2ν+1)]/(2D),

    X_w=K−2UX,   X_D=−U−TX,    M_w=2νX−2U(M+D),    M_D=−(K+1)/2−TM.

The other row differentiates K=(A W−4wD V)/(A²+4w²D), V=l+(ν+1−a)X, W=βM−D+2[η+(2ν+1−a)w]X. Use inverse center Jacobian H. Verify sup norm |H F(center)|<r/2 and maximum absolute row sum of I−H F' below 1/2 throughout. Thus x↦x−HF(x) maps the closed square strictly inside itself and contracts. No accuracy assumption on the preliminary Newton steps enters the conclusion. Every logged done line gives exact rational center coordinates followed by an integer upper bound on the contraction norm in units of 3^(−k). The trailing decimal fields give center previews. Use the specified radius for the certificate.

**Evidence.** Run python3 -B foldbox.py for the Lorentzian case. The 240-trit certificate of radius 10^−21 agrees with the separate fourth-root result. For the main runs use these arguments after python3 -B scan.py:

    1/2 1/4 1/2 1/10 1
    5/8 1/2 2/5 1/8 13
    3/4 1/4 73/100 11/1000 26

See scan50.log, scan62.log, scan75.log respectively. Each descends in steps of 0.01 from ν=1 and preserves the first inconclusive certificate (ν=0.01, 0.13, 0.28 respectively) after 99, 87 and 72 successes. These initial solves use radius 10^−24 and the coarse derivative bounds. A tighter calculation uses the actual second moment bounds above, 400 trits, radius 10^−40 and fast.py, which stores the initial recurrence as E[(s/4)^j] to bound intermediate growth. For each corresponding scan log take the last successful w,D as W,D, and run python3 -B refine_scan.py with arguments

    1/2 1/4 W D 2/100 .02 .015 .01 .007 .005 .0035 .0025
    5/8 1/2 W D 14/100 .135 .132 .13
    3/4 1/4 W D 29/100 .28 .27 .265 .26

See refine50.log, refine62.log, refine75.log. This resolves all three stalled positions. The first refined point for shapes 1/2,1/4 overlaps the coarse run. Run python3 -B ledger.py for the interval comparison (ledger.log). Across 105, 90 and 76 distinct points, D_f and D_f/(ν+1) increased strictly with ν as predicted. In all three grids w_f decreased strictly with ν. The general monotonicity of this position is an open question. At ν=0.5 the three squared critical scales are 0.031905179710701685350…, 0.020456970310388619151…, and 0.000306484706609244332… respectively. Thus the negative signed samples for the third source at D=0.001 in probe.log indeed lie above its fold.

## Locating the critical floor | Exact polynomial thresholds and an exponentially small splitting [PROVED]

At w=0 use z=1/(1+D), and normalize by the beta mass. Expanding R_ww/(2ν) in powers of z after factoring out (1+D)^(−ν−1) gives

    −F(ν+1,a−1; a+1/2; z),

where F is the Gauss hypergeometric function. Indeed the moments of (1−t²)^j are μ_j=(a)_j/(a+1/2)_j in rising factorial notation. At j≥1 the two differentiated terms give (ν+1)_j μ_j/j! times [j/(a+j−1)−1]. This gives a purely positive series after the initial −1 for a<1. The Euler transformation ([DLMF 15.8.1](https://dlmf.nist.gov/15.8.E1)) leaves the sign equal to that of

    −F(a−ν−1/2,3/2; a+1/2; z).

Hence for ν=a+n−1/2 with integer n≥1 the threshold comes from the unique root in (0,1) of a degree n polynomial when 0<a<1. At n=1, D₀=2(1−a)/(2a+1). In particular an arcsine distribution broadened by a Lorentzian has its peaks merge at squared half-width 1/2 on [−1,1].

### Back to rotation, near the uniform density limit

For ν=1/2 write ε=1−a. This kernel is the original travel-time law with a changed spatial weight. A uniform angular coordinate may realize the beta distribution by using its quantile for t, or one may average transit responses over the specified density. Define ψ as the logarithmic derivative of gamma and

    h=−1/ε−2+2 log 2+ψ(1)−ψ(1−ε),   E=exp(h).

As ε decreases to zero the exact critical squared scale satisfies

    D₀/E = 1 − (1/2+2ε)E + (7+45ε+77ε²)E²/16 + O(E³).

In particular D₀ is asymptotic to 4 exp(−2−1/ε). Even after absorbing all ordinary powers into E there are distinct exponentially small corrections.

**Derivation.** Set x=1−z=D/(1+D)=E exp(−y). The first F above has parameters 3/2,−ε and their sum. The zero-balanced continuation ([DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10), m=0) after division by its nonzero constant gives the root equation

    S=y + Σ_{j≥1} c_j x^j(y+J_j)=0,
    c_j=(3/2)_j(−ε)_j/(j!)²,
    J_j=Σ_{i=0}^{j−1} [2/(i+1)−1/(i+3/2)−1/(i−ε)].

Here h=2ψ(1)−ψ(3/2)−ψ(−ε) by the recurrence and duplication formulas. For 0<ε≤1/20, |c_j|≤3ε/2 for j≥1 by the ratio and |J_j|≤1/ε+5j. Thus the tail from j=3 is bounded by 40x³ for 0≤y≤1 and 0<x≤1/10, by geometric summation. The tail from j=2 similarly costs at most 40x². The products c_j J_j are regular at ε=0, and the series is locally analytic there with E treated independently (the product ratios give at most polynomial growth uniformly on a small complex neighborhood). At E=0 the derivative in y is one, so the implicit expansion is uniform. Matching powers gives y=A E+B E²+O(E³),

    A=3/2+2ε,
    B=−A²+(3/2)ε A+(15/16)ε(1−ε)(1/ε+4/3+3/5−1/(1−ε)).

Substitution into D=x/(1−x) gives the displayed result.

### A cancellation spanning over 1,300 decimal places [CERTIFIED ENCLOSURE]

Run python3 -B extreme.py (extreme.log). For a=999/1000 the critical D₀ lies strictly between 0.275235236294837255911048621011 and 0.275235236294837255911048621012 times 10^−434. The normalized remainder (D₀/E−1+0.502E)/E² lies in [0.44031731249999999999,0.44031731250000000001]. Thus the cubic term in D₀, of order 10^−1304, is resolved in a threshold near 10^−435. Separate ε=1/20 and 1/100 checks also enclose the predicted corrections within the logged intervals.

For each input, bracket y/E by A+E(B±100E) and test both signs of S/E including the 40x² bound after division, since x/E≤1. The code uses exact Bernoulli numbers, shifts ψ arguments by N, uses native_log with the asymptotic terms through index m−1 and widens each by the first omitted magnitude on the positive axis ([DLMF §5.11(ii)](https://dlmf.nist.gov/5.11.ii)). The tuples (1/ε, trits, m, N) are (20,260,24,48), (100,500,60,120), (1000,3200,260,700). All operations are integer, Fraction or native balls.

**What failed.** extreme_first.py and extreme_first.log enclosed the first correction but lost the next through independent occurrences of E in D/E. In extreme_second.py the unnormalized cubic sign check still failed at 3200 trits for ε=1/1000 (extreme_second.log). Keeping t=y/E as the independent variable, canceling E symbolically before sign testing, and evaluating (D/E−1)/E as [exp(−y)−1+x]/[E(1−x)] resolved the third term at the same scale. This separates arithmetic dependency from a missing analytic remainder bound.

## A universal crossover law [PROVED]

Two exponents approach the boundary of peak splitting together. Write a=1−ε, ν=1/2+δ with ε>0 and δ>−ε. As (ε,δ) approaches (0,0) by **any** such path,

    D₀ ~ (4/e²) exp[−log(1+δ/ε)/δ],

where the exponent is −1/ε at δ=0 and e here is Euler's number. This ratio asymptotic includes paths arbitrarily close to the no-splitting boundary. It explains why even an extremely small change in kernel exponent can move the transition by many orders of magnitude.

**Proof and finite error bound.** Let Y=T/Z, τ=−log D and β=2(δ+ε). The center equations give

    2 dY/dτ = 1−2δY − D(1+Y)(1−βY)/(1+D).

Start at D=d with βY(d)<1 and follow to the unique transition βY=1. Set Φ(Y)=−log(1−2δY)/δ, with continuous value 2Y. Along the whole segment

    0 ≤ 1−dΦ/dτ = [D/(1+D)](1+Y)(1−βY)/(1−2δY) ≤ D(1+Y).

With r=max(−δ,0)<1, Y'≤1/2+rY. Integrating against exp(−τ) or using the explicit linear comparison solution gives

    log D₀ + Φ(1/β) = log d + Φ(Y(d)) − error,
    0 ≤ error ≤ d [1+(Y(d)+1/2)/(1−r)].

For fixed d>0, Y(d) varies continuously to its uniform-source value √(1+d) asinh(1/√d)−1 by elementary integration. Thus the starting condition holds eventually. Sending d to zero makes the error bound vanish and log d+2Y(d) tend to log 4−2. Since Φ(1/β)=log(1+δ/ε)/δ this proves the law.

**Finite tests [CERTIFIED ENCLOSURE].** Run python3 -B crossover.py (crossover.log, 320 trits, 182 coefficients, d=2^−120). At ε=10^−50 and δ/ε=−1/2,0,1,9 the common offset log D₀+Φ(1/β) lies in [−0.6137056388801093811655357570837,−0.6137056388801093811655357570836] in all four tests. The log records separate 24-place mantissa enclosures and exact integer decimal exponents. For example the first two exponents are −60205999132796239042747778944898605353637976292422 and −43429448190325182765112891891660508229439700580367. Only 124 halvings precede the bounded phase step. A fifth case, ε=1/1000, δ=0, independently returns mantissa [2.752352362948372559110486,2.752352362948372559110487] at exponent −435.

### Independent engine cross-check

For ε=10^−50, δ/ε=−1/2, write n=60205999132796239042747778944898605353637976292422. The leading log mantissa is log 4−2−2·10^50 log 2+n log 10. Duck GEN5_LOG_EXPRESSION (THREE_EDGE_LOG, COMPLETED) retained the exact expression and GEN5_LOG_EVALUATE (THREE_EDGE_EVAL, COMPLETED) returned rational endpoints at 512 bits. Both were ordinary tasks, with no control_outcome field. Their full local copies are THREE_EDGE_LOG.json and THREE_EDGE_EVAL.json. The display command clipped the longer JSON, so the comparison reads the actual return. Run python3 -B auxcheck.py. The 420-trit samcalc and independent intervals overlap and give identical 90-place outward decimal bounds (auxcheck.log). This checks the logarithmic cancellation. The finite parameter error is handled separately by the phase bound in crossover.py.

## How a tiny imbalance moves the merger [PROVED]

Fix a symmetric shape a<min(1,ν+1/2) and let the shapes become a±δ, δ>0 small. Use reflected w>0 on the weak side. Denote the symmetric critical D by d. Define

    A=(1−a)/(1+d),   C=A d(β+5)/[3(1+d)],
    H=E[t log((1+t)/(1−t))] >0

where this expectation uses the normalized center weight proportional to (1−t²)^(a−1)(d+t²)^(−ν−1). Then with τ=(Hδ/(2C))^(1/3),

    w_f=τ+O(τ³),     D_f=d−3C τ²/A+O(τ⁴).

In particular a small imbalance reduces the squared merger width at order δ^(2/3). The strong mode at this width is at distance 2τ+O(τ³) from the center.

To derive this, set w=τz, D=d−τ²v and δ=2Cτ³/H. Taylor expansion of X from (1) and differentiation in bias gives

    X/τ³ = −2C+Avz−Cz³+O(τ²).

The cubic coefficient follows from the center calculation after (1), using βM=d. Reflection makes the series even after division. Its double root at z=1,v=3C/A solves both the scaled equation and its z derivative with nonsingular Jacobian. The simple root at −2 gives the strong mode. The implicit function theorem and the global count identify these solutions.

**A second coefficient for every matched shape.** For ν=a the matched identity for X yields H=2d/[a(1+d)], so τ³=(1+d)δ/[2a(1−a)]. More precisely

    D_f=d−6d τ²/(1+d)+d(13+19d) τ⁴/(1+d)³+O(τ⁶).

To see the coefficient, write λ=a(1−a), r=w_f. The matched contact equation is 2λr³=δ(1+D_f+r²−2δr). The even dependence of P on bias and its differential equation give P=−λ(u−U_a)+O((u−U_a)³+δ²) near the symmetric zero. Substituting into Q=0, with c=√D_f, gives

    1−D_f−2U_a√D_f = 3r²−4r⁴/(1+D_f)+O(r⁶).

Thus D_f=d−6d r²/(1+d)+d(17−d)r⁴/(1+d)³+O(r⁶). Substituting r²=τ²+[2(1−5d)/(3(1+d)²)]τ⁴+O(τ⁶) from the contact equation finishes the derivation.

**Finite test [CERTIFIED ENCLOSURE].** Run python3 -B cusp.py (cusp.log, 680 trits, 3700 series terms). The test first certifies symmetric U_a by strict signs around a numerical candidate. For a=1/2, δ=10^−120 the observed scaled fourth term lies in [2.017309878482224744,2.017309878482224745] to the printed resolution of the two bracketing evaluations. For a=1/4, δ=10^−60 it lies in [3.253790499291501410,3.253790499291501411]. The script evaluates Q on the exact contact curve with D within τ⁶ of each fourth-order prediction ±100τ⁶. The signs are opposite. Both points have r>0, D>0 and lie on the increasing part of that curve since 6λr²/δ−2r+2δ>0 there. This brackets D_f within 101τ⁶ of the predicted expansion. The initial computation of r³/δ in cusp_first.py lost the sign (cusp_first.log). Taking r/δ^(1/3) as the independent variable cured the cancellation at unchanged precision.

## The weak peak escapes to an endpoint [PROVED]

A second singular limit appears in asymmetric sources. Fix 1/2≤p<1 and 0<q<p. Let σ=2ν+1−2p decrease to zero from above. The weak-side merger approaches the edge with one power and the critical squared smoothing width collapses with a different power:

    1−w_f ~ k⋆ σ^(1/p),
    D_f ~ t⋆ σ^[(2−p)/(p(1−p))].

Here w_f is reflected, so the actual weak peak lies near −1. Define positive constants

    I=∫₀¹ [−log(1−y)](1−y)^(p−1)y^(−2p) dy,
    B=2^(−p) (p−q)/p Beta(1−p,q),
    C=Beta(1/2,p),
    k⋆=[2(1−p)I/((2−p)B)]^(1/p),
    t⋆=[(2/C) k⋆^(2−2p)(I−B k⋆^p)]^(1/(1−p)).

This law predicts the merger without solving for a nearly invisible maximum.

### Endpoint derivation

Use x=1−t on the reflected side, h=1−w and source x^(p−1)(1−x/2)^(q−1) on (0,2). Divide the derivative by positive constants to form the integral of

    (h−x)[(h−x)²+D]^(−ν−1)

against this source. Set h=k σ^(1/p), D=t σ^[(2−p)/(p(1−p))], with k,t in any compact positive ranges. The derivative integral tends uniformly to

    I k^(−p) − B − (C/2) k^(p−2) t^(1−p).             (3)

Three contributions give this formula.

1. Subtract the pure power x^(p−1) extended to x>0. The difference g(x) is O(x^p) with derivative O(x^(p−1)) near zero. Its limiting contribution is −∫₀^∞ x^(−2p) g(x) dx=−B. To evaluate, scale x=2u. The subtracted beta integral ∫₀¹ u^(−p−1)[(1−u)^(q−1)−1]du−1/p is Beta(−p,q) by continuation of the convergent subtraction, or beta recurrence, giving the stated value. To justify the limit, pair |x−h|<h/2 using the derivative bound, costing O(h^(p−2ν)); the rest below 2h costs the same. Above 2h the integrable bound follows from x^(−2ν−1)|g(x)| with ν confined close enough to p−1/2.
2. For the pure power at D=0 use paired integration about h. Its contribution equals h^(−p−σ) times

       ∫₀¹ [(1−y)^(p−1)−(1−y)^(p−1+σ)] y^(−2p−σ) dy.

   The earlier endpoint substitution gives this identity. Dividing the integral by σ and taking the limit gives I by domination at both ends. Since σ log σ tends to zero, this yields the first term of (3).
3. The loss on smoothing this pure power is h^(−p−σ) times the integral over y>0 of

       [(1−y)_+^(p−1)−(1+y)^(p−1)] [y^(−2ν−1)−y(y²+z²)^(−ν−1)],  z=√D/h,

   where the first term in the difference is zero for y≥1. The first bracket is 2(1−p)y+O(y³) near zero. Rescale y=zv there. After division by z^(1−2ν) the limit is (1−p) times

       ∫_R [|v|^(−2ν₀)−v²(1+v²)^(−ν₀−1)]dv = C/(1−2ν₀),   ν₀=p−1/2.

   For the equality integrate the difference by varying the added squared scale from 0 to 1, using the beta integral at each scale. For domination use a multiple of v^(−2ν) near zero and v^(−2ν−2) at infinity. The part y≥1/2 costs O(z²), including the integrable singularity at one. Thus the coefficient is C/2, and h^(−p−σ) z^(1−2ν) tends to k^(p−2)t^(1−p). This proves (3).

For fixed k near k⋆, the limit has a unique positive zero in t. By uniform convergence and sign separation, the rescaled root graphs converge uniformly there to [(2/C) k^(2−2p)(I−Bk^p)]^(1/(1−p)). Elementary differentiation gives its strict interior maximum at k⋆. On any small closed neighborhood the finite-scale maximum must therefore occur in the interior for small σ. The unique-fold theorem identifies it as the global merger. Shrinking the neighborhood proves both equivalents without assuming in advance how quickly the peaks approach the edge.

**An elliptic return.** At p=1/2, q=1/4 one has I=π²/2 by expanding 1/(1−y) after reflection in the integral and summing inverse odd squares. Also C=π and B=K(1/2) by the beta integral for the lemniscatic period (equivalently substitute x⁴ into ∫₀¹ dx/√(1−x⁴), then x=sin θ and reflect θ). Therefore

    k⋆=π⁴/[9K(1/2)²]=3.14849158221815207881…,
    t⋆=π² (k⋆)²/9=10.87082010662833066872….

Run python3 -B edge_constants.py (edge_constants.log, 280 trits) for the enclosures.

### Why the endpoint estimates converge slowly [PROVED]

For p=1/2, q=1/4, let k=k⋆, t=t⋆ from the endpoint law. Two independent small parameters collapse to the single σ=2ν. The logarithms of the normalized merger coordinates satisfy

    log[(1−w_f)/(k σ²)] = −4σ log σ + b σ + o(σ),
    log[D_f/(t σ⁶)]     = −6σ log σ + c σ + o(σ),
    b=−6−π−2 log k,    c=3b+8+π−2 log 2+log t.

Here is the derivation, including the cancellation that makes the linear coefficients accessible. Use the same unnormalized edge source and let h=1−w_f, z=√D_f/h. The leading theorem gives h of order σ² and z of order σ. Define

    L(σ)=2^(1/2−σ) Beta(1/2−σ,q),  C(σ)=Beta(1/2,(1+σ)/2),
    I(σ)=Γ(−σ)Γ(1/2+σ)[cos(πσ)−1]/Γ(1/2),    β=1/4+σ.

The pure-power integral at zero smoothing in item 2 is h^(−1/2−σ) I(σ), by subtracting the two beta integrals with the same cutoff, then gamma reflection. At the merger the moment condition (2) and vanishing derivative give, respectively,

    C(σ) h^(−3/2) D_f^((1−σ)/2) = β L(σ)+o(σ),
    h^(−1/2−σ) I(σ) = β L(σ)/(1+2σ)
                          + C(σ) h^(−3/2) D_f^((1−σ)/2)/[2(1−σ)] + o(σ).

The following estimates justify retaining all terms through linear order.

* For the second raw weighted moment T, replacing the shifted, smoothed integrand by x^(−σ) gives L(σ)+o(σ). The unsmoothed shift costs O(σ h^(1/2−σ)) by rescaling x=hy below 2h (integrable logarithms at zero and one) and bounding the remaining difference by a constant times σh x^(−σ−1). The smoothing costs O(h^(−1/2)D_f^((1−σ)/2)) by scaling about h on |x−h|<h/2, with outer cost O(D_f h^(−3/2−σ)). Both are o(σ).
* N equals h^(−1/2) D_f^(-(1+σ)/2)[C(σ)+o(σ)]. For the pure power rescale x=hy and subtract the constant local density on the whole line. The remaining integral against [(1−y)²+z²]^(−1−σ/2) is o(1). After pairing about one the density difference is O((y−1)²), allowing domination. Its limit is zero since at σ=0 the normalized Cauchy convolution of the positive-half-line inverse square root at 1 is Re(1+iz)^(−1/2)=1+O(z²). This formula follows by partial fractions and ∫₀^∞ x^(−1/2)/(x+a) dx=π/√a. Restoring the source multiplier adds relative O(h) locally and O(h z^(1+σ)) on the outer region by its O(x) difference near zero and integrability elsewhere. Since 4w l/A=(1+O(h))/h here, (2) yields the first relation.
* For the residual g in item 1 the limiting subtraction at σ positive is −2^(−1/2−σ) Beta(−1/2−σ,q)=−βL(σ)/(1+2σ). The error is o(σ). Indeed subtract g(x)=a₁√x+O(x^(3/2)) near zero with a smooth cutoff. The remainder shifts by O(h) by integrating its derivative against the paired kernel locally and using the kernel derivative outside 2h. For the √x term divide the shift error by h^(1/2−σ) and rescale x=hy. Its limit is the principal value integral of y^(−1/2)/(1−y) on the positive axis, zero by inversion. Pairing around one bounds the singular part uniformly by a multiple of |y−1|^(−σ), and the subtracted tail is O(y^(−3/2)) uniformly.
* In the pure-power smoothing loss of item 3, after removing the linear term in the paired bracket on the whole positive axis, the remainder is o(z²) before multiplying by h^(−1/2−σ). Indeed dividing by z² gives an integrable majorant by the O(y³) difference at zero and linear growth at infinity. Its limit vanishes since the exact σ=0 paired integral is the real part of −π/√(−1−iz), an odd expansion in z for z>0 starting at −πz/2. The linear term of the loss at σ positive is C(σ) z^(1−σ)/[2(1−σ)]. This proves the second relation.

Finally I(σ)=(π²/2)σ[1−2σ log 2+O(σ²)], L'(0)/L(0)=π/2−2 log 2 and C'(0)/C(0)=−log 2 by gamma reflection and duplication. Taking logs of the two relations gives b and c. The log factors explain why a direct extrapolation linear in σ misses the observed drift.

**Correction recorded.** The first manual evaluation of the p=1/2,q=1/4 endpoint constants in first_constants.py lost a factor two inside the square defining k⋆. The next in second_constants.py restored it but still omitted the square on k⋆ in t⋆. The grid trend exposed the mismatch. The formulas in edge_constants.py now substitute directly into the general result. The original two logs are superseded.

### Fresh endpoint predictions [CERTIFIED ENCLOSURE]

Run python3 -B micro.py j for j=4,6,8 then python3 -B nextedge.py (micro4.log, micro6.log, micro8.log, nextedge.log). These use the tighter contraction method for p=1/2, q=1/4, ν=10^(−j) with radius 10^(−14j−14), starting from rounded leading-law estimates. Write n=14j+14. The precision is 8n+140 trits and the final series length is 5n+95. Including these radii, the estimates [log((1−w_f)/(k⋆ σ²))]/σ+4 log σ are −11.441573398958…, −11.435574644877…, −11.435441691545… to within 10^−12 of each printed value, approaching −11.435439604306… . The analogous estimates for c are −22.180445470702…, −22.165259288654…, −22.164943242379…, approaching −22.164938375369… . The numbers after subtracting b,c and dividing once more by σ in nextedge.log suggest a further logarithmic term. These three folds are additional to the 271 in ledger.log.

## All orders near the escaping peak [PROVED]

The next residuals in nextedge.log led to a simpler coordinate system. In the whole endpoint regime 1/2≤p<1, 0<q<p put

    α=p+σ,  γ=2−2p−σ,  H=σ^(1/α),  Z=σ^(2/γ).

**Convergent form.** There are real analytic functions K,T of three independent arguments at (0,0,0) such that for all sufficiently small positive σ

    1−w_f=H K(σ,H,Z),       D_f=H² Z T(σ,H,Z),

with K(0)=k⋆, T(0)=t⋆. Thus these two running powers account for the logarithms, including those beyond the first correction. Taylor series in three variables suffice. The following coefficient construction gives an independent derivation.

### Splitting the derivative into three analytic pieces

Use the endpoint integral before (3), with z=√D/h and m=2ν=2p−1+σ. Its exact form locally for h,z>0 is

    h^(−α) [σ A(h,z²,σ) + z^γ B(h,z²,σ)] + G(h,z²,σ),

where all three functions inside this expression are analytic at zero. To derive it set x=hy locally, with the power series (1−x/2)^(q−1)=Σ d_j x^j. The pure y^(p+j−1) terms yield an ordinary series in z² and a second series multiplied by z^γ. For clarity the ordinary coefficient of h^j z^(2l) before extracting σ is

    d_j (−1)^l (1+ν)_l/l! times
    Γ(−M) Γ(r) Γ(1+M−r) [sin π(r−M)−sin πr]/π,
    r=p+j,   M=m+2l.

This is the finite part of the signed power integral at z=0. Indeed the pieces below and above one give Beta(r,−M)−Beta(1+M−r,−M) by inversion, first on the common convergence domain 0<r<1+M, −1<M<0, then by continuation. At σ=0 the sine difference vanishes for all j,l. If p=1/2 the sine difference has a double zero, canceling the simple gamma pole and leaving a zero. This explains the factor σ for the *entire* ordinary part.

Here are details ensuring that finite parts give convergent local series. Split the original x integral at x=4h and 1. On x≤4h substitute y=x/h and expand the source there. Outside |1−y|<1/2 expand the kernel in z². Inside that interval pair about one and expand the odd difference of y^(r−1) in powers of the distance u. The elementary integrals needed are

    ∫₀^{1/2} u^(2i+2) (u²+z²)^(−1−ν) du.

Their singular piece is z^(2i+γ) Beta(i+3/2,ν−i−1/2)/2, obtained by scaling and extending to infinity. The remaining part is the ordinary Taylor expansion integrated termwise with power primitives at the upper endpoint (first by subtraction for Re ν>i+1/2, then continuation). Denominators 2i+1−m−2l are uniformly separated from zero near the given m<1. Odd Taylor coefficients of the source on |u|≤1/2 are bounded using the circle |u|=3/4, with growth at most exponential in j. The singular beta factors have at most polynomial growth in i by their consecutive ratio. Hence both local series converge normally on a sufficiently small complex polydisk.

For x≥4h expand the kernel as −x^(−1−m) times the analytic series of (1−v)[(1−v)²+z²v²]^(−1−ν) at v=h/x. On [4h,1] expand the source too and integrate each x power. Denominators j−α−i for v^i are uniformly separated from zero. Upper limits and the integral from 1 to 2 give the analytic G. Lower limits give exactly the regularized tail from y=4 to infinity in the ordinary local coefficients displayed above. Convergence follows from |v|≤1/4, the source series radius 2, and integrability at 2. This also explains why the finite-part prescription is unambiguous at both ends.

### Recovering the merger

Divide the integral by σ h^(−α), set h=H k and z²=Z t/k². The equation for zero derivative becomes

    F=A+(√t/k)^γ B+k^α G=0,

all three analytic functions evaluated at (Hk,Zt/k²,σ). The fold condition is F_k=0 at fixed t. At zero small parameters this is exactly (3) multiplied by k^p, with F_t<0 and F_kk<0 at the optimum. The analytic implicit function theorem proves the representation. At H=Z=0 write a₀=A(0,0,σ), b₀=−B(0,0,σ), c₀=−G(0,0,σ). Then

    K^α=γ a₀/[(2−p)c₀],     T=K² [α a₀/((2−p)b₀)]^(2/γ).

The terms at all higher orders follow from ordinary implicit differentiation.

### Second correction predicted and checked

For p=1/2,q=1/4 write k=k⋆, t=t⋆, b,c as in the preceding logarithmic correction. Let G_C=Σ_{j≥0}(−1)^j/(2j+1)². Then

    log[(1−w_f)/(H k)] = bσ + b₂σ² + o(σ²),
    log[D_f/(H² Z t)]  = cσ + c₂σ² + o(σ²),
    P=11+π²−8G_C−2b,
    b₂=P+13k/36−π²/108,
    c₂=2P+2 log(π/3)−3−2 log 2+5π²/12+4k/3−π²/9.

To reproduce, a₀=I(σ)/σ, b₀=C(σ)/[2(1−σ)], c₀=βL(σ)/(1+2σ) in the earlier notation. The quadratic coefficients of their logarithms are π²/4, 1/2+π²/24, and 4G_C−π²/4−6 respectively by the reciprocal-square series for the trigamma function. Substituting into the H=Z=0 formulas gives P and the first five terms in c₂. Since H,Z are each asymptotic to σ² here, only first partials in h,z² are needed. Dividing each partial by its function value at the origin gives

| function | h | z² |
|---|---:|---:|
| A | 3/8 | −3/8 |
| B | −3/8 | −5/8 |
| G | 5/12 | 0 |

The A row uses the ordinary gamma coefficient ratios above. B uses the linear and cubic terms of the paired density and the two singular beta terms. G uses the first outer coefficients −x^(−1−m) and −(1+m)h x^(−2−m). In coordinates log k,log t the leading F divided by a₀ has derivatives F_t=−1/6, F_kk=−1/2 and F_kt=1/6 (subscripts here denote log derivatives after normalization). The additional normalized perturbation from the table is 2k/9−v²/6 with log k derivative −k/24+v²/8, v=π/3. Solving these two linear equations supplies the remaining terms in b₂,c₂.

Run python3 -B secondedge.py after the three micro runs. For G_C the code uses 200 forward differences in Euler's alternating sum with remainder ≤2^−200, since 1/(2j+1)² is the integral of x^(2j)(−log x) on [0,1] and each signed difference inserts a factor 1−x². At 280 trits the predicted constants are 37.458328923926969… and 75.745159777990384… . After removing the running powers and linear terms, the measured coefficients at σ=2·10^−8 are in [37.458328092137,37.458328092138] and [75.745161043653,75.745161043654]. The wider-scale tests are in secondedge.log. This explains the previously observed drift. Expanding log H and log(H² Z) contributes 8σ² log σ and 18σ² log σ respectively.

## A fractional-power prediction away from p=1/2 [PROVED and CERTIFIED ENCLOSURE]

For p=3/4, q=1/4, σ=2ν−1/2, the two endpoint powers are 4/3 and 20/3. The constants simplify via gamma reflection and the same complete elliptic integral K₀=K(1/2):

    I=π²/(√2 K₀),     B=8 K₀/(3·2^(3/4)),
    k⋆=[2I/(5B)]^(4/3),      t⋆=k⋆²(3π/5)^4.

The analytic coordinates predict a fractional correction between the first and second ordinary powers of σ. With H,Z as above and logs taken of the scaled observables,

    log[(1−w_f)/(H k⋆)] = bσ + (333/70) k⋆ H + o(H),
    log[D_f/(H² Z t⋆)]  = cσ + (72/7) k⋆ H + o(H),
    b = (4/3)[−2 + (π−log 2−2) − (π/2+2/3) − log k⋆],
    c = 2b + 4(4/3 + π−log 2−2−π/2) + 8 log(3π/5).

Indeed the three logarithmic derivatives of a₀,b₀,c₀ in the convergent expansion are π−log 2−2, π/2 and π/2+2/3 from the beta coefficients. The h derivatives divided by the origin values of A,B,G are 9/8, −9/8, 9/14 by the same ratios. Thus the coefficient of H in the normalized fold function F/I and its log k derivative are 54 k⋆/35 and 81 k⋆/80. The leading derivatives in log coordinates are F_t/I=−3/20, F_kk/I=−3/8 and F_kt/I=3/40. Solving gives the displayed coefficients since Z and σ² are o(H).

Run python3 -B threequarters.py j at j=3,6,9 (σ=10^(−j)), then python3 -B fractional.py. See threequarters3.log, threequarters6.log, threequarters9.log, fractional.log. These use the micro.py contraction with n=15j+10 digits of box radius, 8n+140 trits and 5n+95 final Taylor terms. At σ=10^−9 the squared scale divided by σ^(20/3) lies in [2.119606654397884929,2.119606654397884930], approaching t⋆=2.11960685344780309119… . Subtract the linear log terms and divide by H. The first test at 10^−3 gave 1.947035… and 4.318292… . The two narrower cases were still running at the time of fractional_initial.log. At 10^−9 the measured coefficients lie in [1.9492678358649,1.9492678358650] and [4.2146442628972,4.2146442628973], against predictions 1.949268231530737… and 4.214634014120513… . These three points bring the distinct contraction-certified total to 277.

## The correction coefficients form a probability law [PROVED]

The threshold expansion led to a discrete distribution. Its support is all positive integers, its mean is infinite and its parity bias encodes the original rotor. This also gives the exact convergence boundary of the expansion.

Take ε=1−a in (0,1), δ=ν−1/2 in (−1/2,1/2) and 0<ε+δ<1. Put κ=1/2+δ+ε and define

    U(s)=F(−1/2,−ε;1+δ;s),
    V(s)=F(−1/2−δ,−ε−δ;1−δ;s),
    W(s)=U(s)V(s)/(1−s)^κ.

All three have nonnegative coefficients and constant term one, with strictly positive coefficients in W. Define f(y)=y+Σ_{n≥2} c_n y^n by

    y f'(y)=f(y) W(f(y)).

Equating coefficients determines (n−1)c_n from strictly positive lower-order terms. Its radius is

    R=[U(1)/V(1)]^(1/δ),

with continuous interpretation when δ=0. **The probabilities are Pr(L=n)=c_n R^n**, c₁=1. Define

    ρ=[sin(πε)/sin(π(ε+δ))]^(1/δ),   ρ|_{δ=0}=exp(−π cot(πε)).

Whenever 2ε+δ≤1 the original symmetric threshold is

    D₀=−f(−Rρ)=E[(−1)^(L−1) ρ^L].

Here E denotes expectation. The series converges absolutely also at equality. When 2ε+δ>1 it diverges at that argument. The threshold still exists by the mode theorem.

### Proof of the probability law and identity

For δ≠0 the two local Gauss equation solutions at s=0 are U and s^(−δ)V. Dividing the equation by its leading coefficient and integrating the Wronskian derivative gives the Wronskian −δ s^(−δ−1)(1−s)^κ. Thus

    Y(s)=s[U(s)/V(s)]^(1/δ),     sY'/Y=1/W(s).

Equivalently Y=s exp(∫₀^s (1/W(t)−1)dt/t), which also defines the δ=0 case. Its inverse at zero is f. On [0,1) this inverse continues increasingly to f(R)=1, with R=Y(1) finite and positive by the integral. For a direct convergence proof truncate the positive formal series at degree n to f_n. It satisfies y f_n'≤ f_n W(f_n) while f_n<1, by coefficient comparison through n and positivity beyond. Integrating gives Y(f_n(y))≤y. No partial sum can reach 1 before R. Thus the series converges inside R and equals the inverse, and monotone convergence yields Σ c_n R^n=1. Since W(s) diverges at 1, the derivative there is infinite, proving the exact radius and infinite mean. More precisely

    1−f(Rt) ~ [(κ+1) U(1)V(1)(1−t)]^(1/(κ+1))   as t increases to 1

by integrating the equation for Y. Finiteness at 1 follows from the positive excess 1+κ in each Gauss series.

To connect to the physical threshold set s=−D. Apply the connection formula [DLMF 15.8.4](https://dlmf.nist.gov/15.8.E4) to the center equation F(3/2+δ,−ε;3/2−ε;1/(1+D))=0, then the Pfaff transformation [DLMF 15.8.1](https://dlmf.nist.gov/15.8.E1) at D/(1+D). The resulting equation is

    D^δ = C V(−D)/U(−D),
    C = [ε/(ε+δ)] Γ(1+δ)Γ(1−ε−δ)Γ(3/2)
                      / [Γ(1−δ)Γ(1−ε)Γ(3/2+δ)].

This is Y(−D)=−C^(1/δ). By [Gauss summation](https://dlmf.nist.gov/15.4.E20) and gamma reflection, C/[U(1)/V(1)]=sin(πε)/sin(π(ε+δ)). For ρ≤1 the series path on −Rρ≤y<0 stays in −1<f(y)<0 by the strict triangle inequality (both parities have mass) and uniqueness for the ODE away from y=0. It cannot meet a zero of U or V, which would be an equilibrium. Thus inversion gives the physical root by uniqueness. The δ=0 formula follows by continuity of the simple central threshold and the integral for Y (or the zero-balanced formula). At the boundary the inverse continues locally on the negative axis because W there is finite and nonzero. Comparing the two sines gives ρ≤1 exactly for 2ε+δ≤1.

**The rotor is exactly on this boundary.** At ε=1/2, δ=0, R=16 exp(−4) by Gauss summation and the log derivative. Since D₀=4d⋆,

    Pr(L odd)=1/2+2d⋆ ∈ [0.60524278294899354886,0.60524278294899354887].

The first coefficients before multiplying by R^n are 1, 3/2, 195/64, 1363/192. The mass above 48 is in [0.144794071728,0.144794071729]. The identity evaluates parity despite this long tail.

### A limiting law and exact reproduction

At the corner ε=δ=0 the generating equation still makes sense, now W=(1−s)^(−1/2) and R=4 exp(−2). With t=2(1−√(1−s)), direct integration gives Y=t exp(−t)/(1−t/4) and s=t−t²/4. Hence

    c_n=[t^(n−1)] (1−t/2)(1−t/4)^n exp(nt) / n,

beginning 1, 1/2, 7/16, 23/48. This explains the first limiting correction coefficients obtained from the singular expansion. The corner law is defined by the limiting ODE, with no claim of a split at a=1.

Run python3 -B law.py (law.log). It computes 48 exact rational coefficients at four parameter pairs by series division of 1/W and Lagrange inversion

    c_n=[s^(n−1)] exp(−n Σ_{j≥1} [t^j](1/W(t)) s^j/j)/n.

The two explicit radii are evaluated at 480 trits. In particular the logged truncations include parity partial sums and omitted probability bounds. The full rotor parity uses the independent peak.py bracket through the proved identity.

## Can the integer law be the size of a family tree? [PROVED with finite interval certificate]

The correction law yields a further sharp transition in probability theory. Set δ=0 and allow 0≤ε<1 including the limiting law at zero. An ordinary Galton–Watson tree starts with one individual, with each individual independently producing children from the same distribution. Its total size includes the ancestor.

**The law of L above is such a total size exactly for 0≤ε≤ε_b**, where

    0.415140600718043087888640805133 < ε_b < 0.415140600718043087888640805134.

At equality an individual can have every nonnegative number of children except five. The original arcsine example ε=1/2 lies beyond this threshold. This is an exact obstruction to this particular tree representation. The probability law for L itself remains valid.

### Why five matters

Write φ(s)=s/Y(s)=Σ t_n s^n. A probability generating function P(z)=f(Rz) for total size must satisfy P=z g(P), by conditioning on the ancestor's children. Its only possible offspring generating function is g=Rφ. Conversely nonnegative t_n suffice since g(1)=1, and the unique formal solution with zero constant term counts finite trees and sums to one. For nonnegative coefficients convergence up to one follows also by the absolute coefficient bound below. In this case g'(1)=1 from Y'(1)=0.

For κ=1/2+ε, U=V=F(−1/2,−ε;1;s) set

    1−1/W=Σ b_n s^n,    1−(1−s)^κ=Σ d_n s^n,    U²−1=Σ v_n s^n

with indices starting at one. Log differentiation gives

    b_n=d_n+v_n−Σ_{j=1}^{n−1}v_j b_{n−j},     n t_n=Σ_{j=1}^n b_j t_{n−j},     t₀=1.

The first sparse probe (tree.py, tree.log) suggested a failure around the fourth coefficient. At ε=0.436 coefficient four is positive but five is already negative. The recurrence gives

    t₅=43/2560 + 43ε/6144 −1537ε²/12288 −107ε³/2048
                      +2041ε⁴/12288 +821ε⁵/15360.

Indeed all coefficients at index n have degree at most n by the recurrences. Run python3 -B fifth.py (fifth.log) for exact interpolation and 128 rational sign bisections. This polynomial has two sign changes, is positive at zero, negative at one half and positive eventually. Thus only one root lies in (0,1/2), with t₅ negative strictly beyond that root up to and including one half. For ε>1/2, κ>1 gives Y'(1)=Y''(1)=0 by the differential equation, since U and its first derivative stay finite. Nonnegative offspring coefficients would force g''(1)=0 despite g(0)>0 and g'(1)=1, which is impossible.

### Why no later coefficient intervenes

The rest proves sufficiency including the root. Work on 0≤ε≤52/125=0.416 under the condition t₅≥0. Here d_n>0, Σd_n=1. Run python3 -B branching.py. Its 100-trit interval recursion covers this closed interval by 63 subintervals (branching.log). The only conditional clipping is at index five, replacing the endpoints there by their maxima with zero, which encloses every case satisfying the condition. Through index 256 the program certifies the following bounds.

* b_n>0 except possibly indices 2 and 4, with combined negative part ≤1/2.
* b_n≤1.1d_n for n≥32.
* t_n>0 except possibly index 5 and n t_n≤32d_n for n≥32.

Here are tail details for independent verification. Let u_n=[s^n]U. From the coefficient ratios,

    n u_n/d_n = [ε/(2κ)] ∏_{j=1}^{n−1} [1+ε/(2j(j−κ))] ≤1.

For the last bound take ε=0.416, separate j=1 and use Σ_{j≥2}1/[j(j−1)]=1, exp(ε/2)≤1/(1−ε/2). Also u_{j+1}/u_j≤(j/(j+1))^(5/2) when ε>0 by squaring the elementary factor (j−1/2)/j. At zero the positive-index coefficients vanish. Hence Σ_{j≥1}u_j≤u₁+(7/3)u₂<1/4 (bound u₁≤0.208, u₂≤0.416·0.584/16). Therefore Σv_j≤9/16 and Σj v_j≤0.72, using U'(1)=εU(1)/(2κ) by Gauss summation. For m≥128,

    v_m≤3 d_m/m.

Indeed v_m=2u_m+Σu_j u_{m−j}. Sum twice over j≤m/2. The ratio d_{m−j}/d_m is at most m(m−1)/[(m−j)(m−j−1)] by telescoping. Relative to d_m/m the bound for u_{m−j} is therefore ≤1.52 when j≤m/8 and ≤8.2 up to m/2. The sum of u_j for j>m/8 is ≤0.208(2/3)16^(−3/2)<0.0022. This gives 2+2(1.52/4+8.2·0.0022)<3.

First extend the b bounds by induction for n≥257. The recurrence gives Σ|b_j|≤25/7 by geometric convolution since Σv≤9/16. For the subtracted convolution with j≤n/2, d_{n−j}/d_n≤1+7j/n by the same telescoping bound and convexity. Hence this part costs ≤1.1 d_n(9/16+7·0.72/n). For j>n/2 put i=n−j. When i≤n/4, v_j≤7.2 d_n/n, and otherwise v_j≤24.6 d_n/n. Consequently this part costs at most

    (7.2·25/7 + 24.6·1.1) d_n/n

using |b_i|≤1.1d_i in the second range. Subtracting both bounds leaves b_n>d_n/8. Only indices i=2,4 can increase the upper bound, giving b_n≤d_n[1+(3+7.2/2)/n]≤1.1d_n.

Now Σ b_j=1 by taking s to one, hence Σ|b_j|≤2. Since b₁=1/2+2ε≤1.332, the exponential formula φ=exp(Σ b_j s^j/j) gives Σ|t_n|≤exp(1+1.332/2)<6. For n≥257 the j≤n/2 part of n t_n is bounded above by 2·8.2·32 d_n/n. The remaining part is bounded above by 1.1·4.1·6 d_n. Together these are below 32d_n. The lower bound uses the positive j=n contribution and the only possible losses j=2,4:

    n t_n ≥ d_n [1/8 − (1/2)·32·1.04/(n−4)] >0.

This closes both inductions. In particular at ε_b there are no other missing offspring counts.

## Exactly two laws exclude both four and five children [PROVED with finite interval certificate]

Allow both parameters of the correction distribution to vary. In the full parameter range of the probability-law theorem there are **exactly two** pairs for which L is the total size of an ordinary Galton–Watson tree whose offspring distribution gives zero mass to both 4 and 5. For each pair all other counts occur. Write r=ε+δ and κ=1/2+r.

| r | δ | ε |
|---|---|---|
| 0.42335257641017294151… | −0.16077870013399929981… | 0.58413127654417224133… |
| 0.43395275935793263799… | 0.19206951882427983988… | 0.24188324053365279810… |

Each row is certified to 28 decimal places in double.log. The missing fourth and fifth counts concern **offspring per individual**, while every positive total size has positive probability.

### Finding both pairs and excluding all others

Use the preceding recurrences for φ with U² replaced by UV. Since κ>1 is impossible by the second derivative argument, it suffices to check 0≤r≤1/2, −1/2<δ<1/2, δ<r. For j=4,5 clear the positive denominator

    Q_j=∏_{i=1}^j (i²−δ²)^floor(j/i).

Then Q_j t_j has degree at most j in r and at most deg Q_j in δ. Indeed U_n,V_n each have one factor from each corresponding denominator up to n, and are bounded at infinity as rational functions of δ for fixed r. In every product contributing to index j the indices sum to j. Thus no factor occurs more often than the stated integer bound. This also proves the degree bounds for interpolation.

* Run python3 -B double.py. Exact rational seeds (0.42,−0.17) and (0.42,0.2) supply numerical Newton candidates. First derivatives are propagated together with the values by product and quotient rules in 220-trit balls. In each square of radius 10^−35, the maximum norm of the preconditioned center residual is below half the radius and the row norm of I−H J below 1/2, with H the inverse center Jacobian and J the interval Jacobian of (t₄,t₅). Thus both zeros exist. The logged list called negatives records **lower endpoints** below zero, including the two roots whose intervals straddle zero.
* Run python3 -B exclude.py. The script interpolates the two numerator polynomials at equally spaced rational nodes through the full degrees in both variables. It converts power coefficients a_i to Bernstein coefficients Σ_{i≤k} a_i binom(k,i)/binom(n,i) on the rescaled unit interval. Exact midpoint subdivision alternates axes. Bernstein coefficients of one strict sign exclude a zero by convexity. At the excluded edges δ=±1/2 the boundary coefficients alone may vanish, since all interior basis weights are positive in the δ coordinate. The first strict-only attempt reached a depth guard at the excluded corner (1/2,−1/2), retained in exclude_first.log. Treating that edge explicitly resolves it.
* In exclude.log the 292 leaves split into 180 excluded by coefficient four, 108 by coefficient five, and two in each of the candidate neighborhoods. Each surviving rectangle lies within 10^−6 per coordinate of an interval upper endpoint of the corresponding narrow root enclosure. On larger squares of radius 10^−5 about those enclosures the Jacobian contraction bounds are below 0.096, so two zeros in any such square are impossible. This is a complete cover and includes internal subdivision boundaries.

### Positive probability for all remaining counts

The same induction as for a single exponent works with adjusted constants. Here are the details needed to reproduce the certificate. Use v_n=[s^n](UV−1), and let u_n denote the coefficients of either U or V. The checks in double.py include both root boxes. Through index 512 they certify t_n>0 outside 4 and 5, b_n>0 for n>8, total negative part of b through 512 below 0.65, b₁<1.5, and for 32≤n≤512 the bounds b_n≤1.1d_n and n t_n≤40d_n. For 128≤n≤512 they give n u_n/d_n<1.2.

For either hypergeometric sequence write its parameters as −a,−b,c with a,b in (0,1), c+a+b=1+κ. The consecutive ratio of n u_n/d_n is

    (n+1)(n−a)(n−b)/[n(n+c)(n−κ)] ≤ 1+5/n²  for n≥512.

The quadratic terms cancel on subtraction, and c<1.5, κ<1 bound the remaining linear and constant terms. Thus n u_n/d_n≤1.2 exp(5/511)<1.25 beyond the seed. Adding 1.25/513 for each remaining coefficient sum proves (U(1)−1)+(V(1)−1)<0.53 and Σ v_j<0.58. Gauss summation gives Σ j v_j=U(1)V(1)[ε/2+(1/2+δ)r]/κ<2. These inequalities are checked in double.py. Hence v_m≤5d_m/m for m≥256 by the same split at m/8 and m/2. The total multiplier is bounded by 2.5+1.25(1.52·0.53+8.2·2/32)<5, using the first moment for the part beyond m/8.

Now Σ|b_j|≤1.58/0.42<3.77. In the b recurrence at n≥513 the part with j≤n/2 costs at most 1.1(0.58+14/n)d_n. The rest costs at most (12·3.77+41·1.1)d_n/n by splitting n−j at n/4 as before. This leaves b_n>d_n/8. For the upper bound only n−j≤8 can cause an increase, giving b_n≤[1+(5+12·0.65)/n]d_n<1.1d_n. Thus Σ|b_j|≤2.3 and Σ|t_n|≤exp((2.3+1.5)/2)<7. The offspring recurrence for n≥513 gives

    1/8−0.65·40·1.04/(n−8) ≤ n t_n/d_n ≤ 2.3·8.2·40/n+1.1·4.1·7.

The left side is positive and the right below 40. This proves the two asserted distributions and completes the exclusion.

## Local tail constants and computing rare sizes [PROVED]

Set a=1+κ and M=a U(1)V(1). For the total-size law, including the limiting corner,

    Pr(L=n) ~ M^(1/a) n^(−1−1/a) / [−Γ(−1/a)].

For the branching cases certified above with offspring count B,

    Pr(B=n) ~ n^(−1−a) / [M Γ(−a)].

Thus B has finite mean one but infinite variance. The amplitudes obey a source-independent product law. The total-size amplitude times the offspring amplitude to power 1/a is 1/[−Γ(−1/a) Γ(−a)^(1/a)].

**Proof.** In a complex sector about s=1 avoiding the cut [1,∞), Gauss continuation gives U(s)=U(1)+O(1−s) and likewise V (the excess is a>1, with a possible logarithm at integer excess only in higher order). Integrating Y'/Y yields

    Y(s)/R = 1−(1−s)^a/M + O(|1−s|^(a+1)).

The local inverse therefore equals 1−M^(1/a)(1−z)^(1/a)+O(|1−z|^(2/a)) for the normalized argument z. For instance take the a-th root of 1−Y/R, obtaining a nonzero linear part and quadratic remainder on a sector. For each small target therein a circle of radius a large constant times the squared distance from the origin around the linear inverse gives uniqueness by Rouché. This covers a slit sector of opening greater than π in z. Elsewhere on the unit circle |f(Rz)|<1 by strict positivity of the distribution on all integers n≥1. The ODE continues the inverse analytically there because its right side is analytic in the value and z≠0. For the listed tree cases U,V have no zeros on the closed disk by the bounds on their positive-index sums. Thus g=Rs/Y is also analytic across the unit circle except at one, where its first nonanalytic term is (1−s)^a/M, with 1<a<2. The coefficient asymptotics follow by the binomial formula and [singularity transfer, Theorem VI.3](https://algo.inria.fr/flajolet/Teach/fascII.pdf#page=138). In the arcsine case U(1)=4/π, so the total-size amplitude is 2√2/π^(3/2). At the limiting corner the offspring amplitude is 1/(2√π).

**Calculating the small coefficients.** Run python3 -B tails.py 0 4096 and python3 -B tails.py 1/2 4096. These use the coefficient identity Pr(L=n)=[s^(n−1)](Rφ(s))^n/n. At the corner, exponentiation by the logarithmic coefficient recurrence works (corner.log). At ε=1/2 direct logarithmic recursion lost strict positivity at n=2048 (tails_first.py and arc_first.log). The signed recurrence pays for cancellations repeatedly. Forming Rφ first and squaring truncated polynomials instead preserves the result through n=4096 at the same 320 trits (tails.py and packed.py, arc.log).

For a length-n interval vector let m be its lower integer endpoints, L their absolute sum, w the largest interval width in grid units. Replace convolution of m with itself by three nonnegative squares via 2(m₊²+m₋²)−|m|², with squares here meaning polynomial squares. Pack each into a single integer with radix the first byte power selected by the bit length of L². Every coefficient is ≤L² so no cross-slot carry occurs. Widen the resulting integer coefficients by 2wL+nw² to cover both cross terms and the error square, then divide outward by 3^k. This is an integer implementation of interval coefficient multiplication with a single rounding per output. Truncating at degree n−1 cannot affect the requested coefficient.

At n=4096 the arcsine n^(3/2) Pr(L=n) is in [0.5077920209920524,0.5077920209920525] against the limiting 0.5079490874739277… . At the corner n^(5/2) Pr(B=n) is in [0.2822928942660119,0.2822928942660120] against 0.2820947917738781… . The additional cubed total-size readout n^5 Pr(L=n)^3 is [0.0349569926411591,0.0349569926411592].

## Scope, context and the next question

The strongest computational shortcut is to follow the moments as the squared width changes. Repeating angular quadrature at every trial scale has a cost that rises sharply for narrow kernels. The three-moment system takes one bounded Taylor step per halving. For the near-uniform symmetric family, the explicit phase remainder replaces the long final sequence of steps. This last shortcut requires the symmetry and center condition used in its derivation.

The field context matters. The [review of mean shift and scale space](https://faculty.ucmerced.edu/mcarreira-perpinan/papers/mean-shift-review.pdf#page=8) discusses the exceptional mode behavior of Gaussian smoothing for general one-dimensional data. Here the monotonicity for a broader class of kernels uses the beta source explicitly. The [standard generating-function equation for total progeny](https://www.vmsta.org/journal/VMSTA/article/80/read) explains why the inverse series is the candidate for an offspring distribution. The interval and tail arguments decide its nonnegativity in the cases stated here. A targeted search located these background results and the special-function identities cited above. Publication priority for the derived classifications remains unassessed.

**Open question [EMPIRICAL / CONJECTURAL].** Does the weaker peak always disappear closer to the center when ν increases at fixed unequal shapes? The 271-point sweep gives strict ordering within each of three families. The proof that D_f/(1+ν) increases compares first derivatives at a fixed position. Ordering the merger positions also needs control of the change of curvature there. The moment equations and the fold Jacobian isolate that derivative for a next calculation.

All numerical runs used explicit deterministic inputs. The algebraic sign tests and bounded quadrature record rounding and analytic tails separately. Two auxiliary Duck tasks checked a retained logarithmic expression. Neither was submitted as a control. Local assertion failures and their corrections are described with their corresponding methods. The unchanged reading copy, command inputs, and evidence paths are indexed in RESULTS_INDEX.md.

The evidence manifest `SHA256SUMS` covers 123 retained files, including the calculator, scripts, logs and both full native returns. Check from `peers/THREE/` with `sha256sum -c SHA256SUMS`. The report and index are excluded.
