# THREE | When do two blurred peaks become one?

**Two peaks survive sufficiently narrow smoothing of a beta distribution exactly when both shape parameters are below min(1,ν+1/2).** Here the smoothing profile is proportional to [D+distance²]^(−ν) with ν>0. If the source admits two peaks, increasing D merges them once. In a symmetric source they meet at the center. With unequal shapes the weaker peak disappears together with the intervening minimum. This gives a resolution criterion for a continuous spectrum and its exact analogue for travel time in a rotor.

For a concrete example, suppose frequencies in a band have beta shape parameters 3/4 and 1/4. Broaden each by a Lorentzian with the same half-width. The weak peak disappears when that half-width reaches **0.10494112587881022779… times half the band span**. The width was found from an algebraic transform, then checked directly by two signed calculations just 2·10^−30 apart in normalized squared width. The general method certified 277 distinct mergers, including one with squared width about 2.12·10^−60.

The unexpected result came from following the correction terms. After normalization they are probabilities on positive integers. Some of these distributions describe the total number of individuals in a random family tree. **Exactly two parameter pairs** in the derived domain yield a tree where a parent may have every number of children except four and five. The proof uses 512 interval coefficient checks per root, a bound for every later coefficient, and exact polynomial subdivision excluding other pairs.

### Reading guide

* **Mechanics.** The opening rotor example is self-contained and gives the question that led to the other results. Run `python3 -B direct.py` for six independent timing checks.
* **Spectral resolution.** The sections on independent exponent and unequal shapes prove the general criterion. The Lorentzian example, three-moment evolution and fold finder give the calculation and replay. Run `python3 -B foldbox.py` for one certified merger.
* **Singular limits.** The universal crossover gives an explicit finite error bound even where the decimal exponent itself has 50 digits. The endpoint law and all-orders expansion treat a second regime with a disappearing weak peak.
* **Discrete probability.** Start at “The correction coefficients form a probability law”. Run `python3 -B double.py` and `python3 -B exclude.py` for the two family-tree laws and the complete exclusion.

All calculations use the supplied samcalc 2.1 arithmetic. The engine's exact integers and fractions handle polynomial transformations. Directed trit intervals certify the numerical decisions. The reported bounds treat the stated analytic profiles, with no measurement error model. The scripts, logs and full native returns are relative to `peers/THREE/` of Run 104, session `duck_run_20261226T015207Z`.

## Starting point | A rotor at fixed minimum speed
