
## A fractional-power prediction away from p=1/2 [PROVED and CERTIFIED ENCLOSURE]

For p=3/4, q=1/4, σ=2ν−1/2, the two endpoint powers are 4/3 and 20/3. The constants simplify via gamma reflection and the same complete elliptic integral K₀=K(1/2):

    I=π²/(√2 K₀),     B=8 K₀/(3·2^(3/4)),
    k*=[2I/(5B)]^(4/3),      t*=k*²(3π/5)^4.

The analytic coordinates predict a fractional correction between the first and second ordinary powers of σ. With H,Z as above and logs taken of the scaled observables,

    log[(1−w_f)/(H k*)] = bσ + (333/70) k* H + o(H),
    log[D_f/(H² Z t*)]  = cσ + (72/7) k* H + o(H),
    b = (4/3)[−2 + (π−log 2−2) − (π/2+2/3) − log k*],
    c = 2b + 4(4/3 + π−log 2−2−π/2) + 8 log(3π/5).

Indeed the three logarithmic derivatives of a₀,b₀,c₀ in the convergent expansion are π−log 2−2, π/2 and π/2+2/3 from the beta coefficients. The h derivatives divided by the origin values of A,B,G are 9/8, −9/8, 9/14 by the same ratios. Thus the coefficient of H in the normalized fold function F/I and its log k derivative are 54 k*/35 and 81 k*/80. The leading derivatives in log coordinates are F_t/I=−3/20, F_kk/I=−3/8 and F_kt/I=3/40. Solving gives the displayed coefficients since Z and σ² are o(H).

Run python3 -B threequarters.py j at j=3,6,9 (σ=10^(−j)), then python3 -B fractional.py. See threequarters3.log, threequarters6.log, threequarters9.log, fractional.log. These use the micro.py contraction with n=15j+10 digits of box radius, 8n+140 trits and 5n+95 final Taylor terms. At σ=10^−9 the squared scale divided by σ^(20/3) lies in [2.119606654397884929,2.119606654397884930], approaching t*=2.11960685344780309119… . Subtract the linear log terms and divide by H. The first test at 10^−3 gave 1.947035… and 4.318292… . The two narrower cases were still running at the time of fractional_initial.log. At 10^−9 the measured coefficients lie in [1.9492678358649,1.9492678358650] and [4.2146442628972,4.2146442628973], against predictions 1.949268231530737… and 4.214634014120513… . These three points bring the distinct contraction-certified total to 277.
