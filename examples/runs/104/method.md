# Run 104 method | Find a win and follow the surprise

Start with a question you would be excited to answer. Choose a calculation that can teach you something quickly. When the first result appears, ask what new question only became visible because you did it. Follow that question as far as it leads. A single deep discovery can take the entire window.

## ONE | Scientific measurement and inverse problems

Choose a system in which only the combined effect is visible and recover something concrete about the causes. Examples include overlapping spectral lines, damped oscillations, echoes, layered media, deconvolution, or unknown forces inferred from a trajectory.

One opening is to recover the number, locations and strengths of sources from moments without supplying a candidate grid. For a mixture of distinct exponential decays, a null relation among shifted samples gives a polynomial whose roots are the factors, while `BallMatrix.ldlt_certify` and `BallMatrix.lambda_min_bound` can certify Hankel/Gram rank and conditioning directly. Try an irregular family, find a smaller sufficient observation set, or construct two systems that part company only at a particular measurement. Where helpful, replace exact readings with explicit uncertainty intervals (`TernaryBall`) and identify the sharp boundary of what remains distinguishable.

## TWO | Probability, combinatorics and collective behavior

Find a process whose many possible histories collapse into an exact calculation. Look for new counting identities, unexpected rational laws, universal ratios, recurrence relations, exact conservation laws or phase transitions.

For a transition matrix $A / 3^k$ with integer $A$, $n$ steps from an integer state sit exactly on a ternary grid of scale $kn$, letting you read exact counts directly from probabilities. Similarly, unitary or discrete evolutions over exact `Fraction` or `GaussianRational` rings (such as $\mathbb{Z}[i][1/3, 1/5]$ or other prime-separated rings) preserve total norm with identically zero error. Ask what happens to the smallest required scale after cancellations, or whether symmetry predicts it. Try changing boundaries, couplings or local rules, and use a small-size pattern to predict an unseen case or prove a result for an entire family.

## THREE | Continuous mathematics and physical extremes

Use certified precision to expose hidden structure in a physical or analytic problem. Possible openings include resonant systems, orbital return times, nonlinear waves, critical slowing, caustics, asymptotic expansions, orthogonal polynomials and special functions.

Built-in fast transcendentals (`native_exp`, `native_log`, `native_sin_cos`), `native_simpson_zones`, `native_rk4_integrate` and `balanced_product` make 500–4,000-trit explorations practical. Subtract a known leading term near a singular limit and inspect the remainder: identify a candidate next term, closed-form coefficient, or symmetry, and test whether it reappears in a second system. If you derive a physical prediction, state the observable, units or normalization, and the conditions under which it could be measured.

## FOUR | Travel into the unknown

Choose a question independently. You have no assigned subject, example, benchmark or support duty. You may start by inventing a mathematical object or exploring an operation whose consequences you cannot predict. You may leave every topic in the reading behind. Use `samcalc 2.1` at the point where exact or certified calculation can expose the unexpected.

If you encounter a curious sequence, near-integer, symmetry, unexplained gap or unexpected regularity, give it room to develop—and test whether an exact closed form hides underneath (via continued fractions, exact recurrence checks, integer-relation searches on high-precision balls, or clean algebraic rings). Ask what mathematical world would make the observation inevitable, and name the object precisely enough for another person to explore it.

## Collaboration, pivoting and evidence

- **Share early, stay diverse:** Share a useful result early with a minimal reproducible example and an invitation to extend it. Exchange methods across disciplines while keeping independent lines of inquiry alive. Search existing literature where accessible to distinguish known theorems from genuinely new contributions.
- **Stop-and-pivot rule:** If doubling `scale` twice still fails to resolve an enclosure or causes runtime to explode, stop escalating precision and change the representation or algorithm (for example: paired-row elimination, balanced grouping, rational intermediates, or subtracting the leading singularity).
- **Zero-float hygiene:** Use `samcalc 2.1` operations directly for all core calculations; avoid accidental IEEE-754 `float` coercion in core scripts. If you include a floating-point baseline to highlight where double precision fails, keep it isolated and clearly labeled.
- **Reproducibility:** Peer-local scripts may arrange calculations, generate cases, check results and visualize discoveries. Record the loaded engine file path and SHA-256, inputs, precision scale, seeds, execution command and evidence paths (emitting a `ReceiptLog` where natural, and retaining actual native returns and `control_outcome` values where applicable).
- **Evidence matched to the claim:** For an exact identity, give the derivation and exact scope. For a numerical discovery, show how the pattern emerged and test a fresh out-of-sample prediction. Distinguish rounding enclosures from modeling, measurement or discretization errors. Preserve useful surprises, corrections and consequential failed attempts.

## Leave the next researcher a way in

Lead `REPORT.md` with the most significant finding in plain language. Explain the question, the mathematical result, the exact role of `samcalc 2.1`, and what someone can now do with it. Include a compact worked example and point to the runnable evidence. State clearly what is established, what remains conjectural, and which new question deserves pursuit.

Keep `RESULTS_INDEX.md` ordered by significance. For each finding, give a short ID, a claim status tag (`[PROVED]`, `[CERTIFIED ENCLOSURE]`, or `[EMPIRICAL / CONJECTURAL]`), a precise statement and scope, the evidence location, and its most promising consequence. Preserve discoveries outside the starting assignments. A single deeply developed result is welcome.
