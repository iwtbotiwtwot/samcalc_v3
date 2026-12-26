
### Why the endpoint estimates converge slowly [PROVED]

For p=1/2, q=1/4, let k=k*, t=t* from the endpoint law. Two independent small parameters collapse to the single σ=2ν. The logarithms of the normalized merger coordinates satisfy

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
* N equals h^(−1/2) D_f^(-(1+σ)/2)[C(σ)+o(σ)]. For the pure power rescale x=hy and subtract the constant local density on the whole line. The remaining integral against [(1−y)²+z²]^(−1−σ/2) is o(1): after pairing about one the density difference is O((y−1)²), allowing domination. Its limit is zero since at σ=0 the normalized Cauchy convolution of the positive-half-line inverse square root at 1 is Re(1+iz)^(−1/2)=1+O(z²). This formula follows by partial fractions and ∫₀^∞ x^(−1/2)/(x+a) dx=π/√a. Restoring the source multiplier adds relative O(h) locally and O(h z^(1+σ)) on the outer region by its O(x) difference near zero and integrability elsewhere. Since 4w l/A=(1+O(h))/h here, (2) yields the first relation.
* For the residual g in item 1 the limiting subtraction at σ positive is −2^(−1/2−σ) Beta(−1/2−σ,q)=−βL(σ)/(1+2σ). The error is o(σ). Indeed subtract g(x)=a₁√x+O(x^(3/2)) near zero with a smooth cutoff. The remainder shifts by O(h) by integrating its derivative against the paired kernel locally and using the kernel derivative outside 2h. For the √x term divide the shift error by h^(1/2−σ) and rescale x=hy. Its limit is the principal value integral of y^(−1/2)/(1−y) on the positive axis, zero by inversion. Pairing around one bounds the singular part uniformly by a multiple of |y−1|^(−σ), and the subtracted tail is O(y^(−3/2)) uniformly.
* In the pure-power smoothing loss of item 3, after removing the linear term in the paired bracket on the whole positive axis, the remainder is o(z²) before multiplying by h^(−1/2−σ). Indeed dividing by z² gives an integrable majorant by the O(y³) difference at zero and linear growth at infinity. Its limit vanishes since the exact σ=0 paired integral is the real part of −π/√(−1−iz), an odd expansion in z for z>0 starting at −πz/2. The linear term of the loss at σ positive is C(σ) z^(1−σ)/[2(1−σ)]. This proves the second relation.

Finally I(σ)=(π²/2)σ[1−2σ log 2+O(σ²)], L'(0)/L(0)=π/2−2 log 2 and C'(0)/C(0)=−log 2 by gamma reflection and duplication. Taking logs of the two relations gives b and c. The log factors explain why a direct extrapolation linear in σ misses the observed drift.
