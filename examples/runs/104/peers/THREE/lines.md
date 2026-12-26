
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
