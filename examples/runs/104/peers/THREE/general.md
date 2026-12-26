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
