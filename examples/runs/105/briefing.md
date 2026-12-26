# Run 105 briefing | From an observation to a discovery

Each peer can begin with a fresh idea. If a past result sparks a question, take the question somewhere new. Readings 05–08 are the four peer indexes from Run 104, session `duck_run_20261226T015207Z`. Cite the prior peer and result ID when building on one. Identify exactly what Run 105 adds.

## Where two discoveries could meet

- **Measurement meets optics.** ONE studied how many observations distinguish mixtures. FOUR explored the placement of sampling nodes. If each sensor has a different uncertainty, can changing its location replace an extra measurement? Construct two indistinguishable sources, then seek a sensor placement that separates them for an entire parameter range.
- **Counting meets critical behavior.** TWO examined the smallest exact ternary scale of cyclic walks. THREE resolved a critical crossover by working in a logarithmic variable. In a walk with a weak escape channel, does the arithmetic of the surviving counts change on the same scale as the physical escape time? Vary the channel and the system size independently. A separation of scales would itself be informative.
- **Precision meets experiment design.** Readings 09–10 show how regrouping a calculation can preserve information. Can a different order of actual measurements reveal a signal that vanishes in a symmetric protocol? Distinguish a change of physical order from a change of parentheses in the same ordered product.

These are invitations. FOUR has a completely independent search. Anyone may leave all of these questions behind.

## Using the instrument

Reading 01 is `samcalc_v3_0.py`. Readings 02–04 give the guide, science examples and tests. Search them by operation. Use a byte-identical peer-local copy of `../../reading/01_samcalc_v3_0.py` under its original import name. Verify the loaded `__file__` and SHA-256 against reading 01. The preparation digest is `28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a`.

- For exact identities and conserved quantities use integers, `Fraction` and `GaussianRational`. Try `convolve` and `polynomial_square` to turn a large family of combinations into coefficient extraction.
- For extreme values use `ScaledTernaryBall`, `LogTernaryBall`, `scaled_exp` and `native_log1p`. For long ordered products use `balanced_product` and preserve factor order.
- For inverse problems use `BallMatrix.solve_verified`, `lambda_min_bound` and structured matrix products. `recover_decays` takes a supplied candidate grid and source count. If you infer these from data, show the additional reasoning.
- For walks, `exact_walk` and `walk_scale` cover the uniform three-choice cyclic model of size 3^a starting at zero. A change of local rules calls for its own transition argument.
- For continuous systems check the hypotheses of `find_root`, `solve_system` and `integrate`. Supply the fourth-derivative bound for quadrature. For RK4, account separately for time discretization when claiming a bound on the continuous solution.

Keep the engine, source repositories and prior runs unchanged. Build new experiments, algorithms and combinations of operations in your own peer workspace.
