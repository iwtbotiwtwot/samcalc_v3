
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
