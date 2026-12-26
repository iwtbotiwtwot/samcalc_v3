# ONE | Seven readings retain the full power of 108 to distinguish four decays from three

A detector sees the sum of several fading signals. Which readings actually force a more complex source model? In a synthetic experiment with missing times and unequal, asymmetric error bars, the readings at **0, 1, 3, 10, 18, 45 and 120** preserve the entire 108-reading threshold to within 10⁻⁷⁹. The threshold is between 0.01217720180604463437193062678797 and 0.01217720180604463437193062678798 in intensity units. No grid of possible decay rates was supplied.

The general finding is a sharp **2k+1 reading rule**. For arbitrary finite interval data, if no positive mixture of at most k decays can fit, some 2k+1 or fewer readings already exclude every such mixture. This even handles mutually inconsistent readings. For a physically consistent central trace, an improving exchange finds the most informative readings. The separate consecutive-time calculation below first revealed the alternating error that makes the reduction work.

## Worked measurement and independently checkable certificate

At integer times t=0,…,150 excluding residues 2 and 5 modulo 7, take

    m(t) = 2(1/3)^t + 3(3/5)^t + 5(9/10)^t + 7(49/50)^t.

The admissible interval is [m(t)−R(1+t mod 3), m(t)+R(1+t mod 5)], where the remainder is taken before adding one. Factors range over [0,1]. The initial seven times 0,1,4,10,25,60,150 certified a lower bound near 0.005897. Four exchanges more than doubled it. A model with three positive amplitudes and three factors, recorded as integers divided by 3¹⁸⁰, gives an upper bound on all 108 readings. Its signed residuals m−fit on the seven selected times alternate +−+−+−+. Divide positive residuals by the downward budgets and negative magnitudes by the upward budgets. The smallest of those seven ratios is a lower bound. Any strictly better model must differ from this model with six sign changes, impossible for a sum of at most six powers by the cofactor argument below. A factor at zero follows by continuity since the changes would be strict.

Run `python3 -B exchange.py > exchange.log` then `python3 -B verify_exchange.py > verify_exchange.log`. The first script uses samcalc 2.1 BallMatrix solves for Newton corrections on each seven-reading set, rounding iterates to the 180-trit grid. Convergence of Newton is unnecessary for validity of a returned bound. The final TernaryBall residuals alone certify the answer. The second script independently reads just the witness and recomputes exact integer powers and Fraction differences. Outward rounding at 79 decimal places gives adjacent integers in verify_exchange.log. The implementation uses the positive-trace orientation and finite iteration caps. It is a demonstrator, while the finite-exchange theorem assumes exact subset optima.

## The opening calculation — exactly when a source disappears into measurement error
