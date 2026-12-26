
## All orders near the escaping peak [PROVED]

The next residuals in nextedge.log led to a simpler coordinate system. In the whole endpoint regime 1/2≤p<1, 0<q<p put

    α=p+σ,  γ=2−2p−σ,  H=σ^(1/α),  Z=σ^(2/γ).

**Convergent form.** There are real analytic functions K,T of three independent arguments at (0,0,0) such that for all sufficiently small positive σ

    1−w_f=H K(σ,H,Z),       D_f=H² Z T(σ,H,Z),

with K(0)=k*, T(0)=t*. Thus these two running powers account for the logarithms, including those beyond the first correction. Taylor series in three variables suffice. The following coefficient construction gives an independent derivation.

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

For p=1/2,q=1/4 write k=k*, t=t*, b,c as in the preceding logarithmic correction. Let G_C=Σ_{j≥0}(−1)^j/(2j+1)². Then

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

Run python3 -B secondedge.py after the three micro runs. For G_C the code uses 200 forward differences in Euler's alternating sum with remainder ≤2^−200, since 1/(2j+1)² is the integral of x^(2j)(−log x) on [0,1] and each signed difference inserts a factor 1−x². At 280 trits the predicted constants are 37.458328923926969… and 75.745159777990384… . After removing the running powers and linear terms, the measured coefficients at σ=2·10^−8 are in [37.458328092137,37.458328092138] and [75.745161043653,75.745161043654]. The wider-scale tests are in secondedge.log. This explains the previously observed drift: expanding log H and log(H² Z) contributes 8σ² log σ and 18σ² log σ respectively.
