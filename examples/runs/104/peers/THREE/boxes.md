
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

**Correction recorded.** The first manual evaluation of the p=1/2,q=1/4 endpoint constants in first_constants.py lost a factor two inside the square defining k*. The next in second_constants.py restored it but still omitted the square on k* in t*. The grid trend exposed the mismatch. The formulas in edge_constants.py now substitute directly into the general result. The original two logs are superseded.

### Independent engine cross-check

For ε=10^−50, δ/ε=−1/2, write n=60205999132796239042747778944898605353637976292422. The leading log mantissa is log 4−2−2·10^50 log 2+n log 10. Duck GEN5_LOG_EXPRESSION (THREE_EDGE_LOG, COMPLETED) retained the exact expression and GEN5_LOG_EVALUATE (THREE_EDGE_EVAL, COMPLETED) returned rational endpoints at 512 bits. Both were ordinary tasks, with no control_outcome field. Their full local copies are THREE_EDGE_LOG.json and THREE_EDGE_EVAL.json. The display command clipped the longer JSON, so the comparison reads the actual return. Run python3 -B auxcheck.py. The 420-trit samcalc and independent intervals overlap and give identical 90-place outward decimal bounds (auxcheck.log). This checks the logarithmic cancellation. The finite parameter error is handled separately by the phase bound in crossover.py.
