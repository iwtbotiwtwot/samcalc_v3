# Run 104 | What can we discover with samcalc?

**Use the existing samcalc 2.1 calculator to accomplish something valuable in the wider world of mathematics, physics, engineering or science. Then follow what the calculation reveals into unexplored territory.**

Pursue two kinds of wins with equal freedom.

1. **Expand what we can calculate.** Take a real mathematical or scientific question and carry it further than we have before. Recover an unknown quantity, compute an exceptional case, solve a family of problems, expose a hidden distinction or give someone a useful answer they can independently check.
2. **Discover something we did not set out to find.** Invent a mathematical object, find a pattern, identify a mechanism, derive a law, formulate a new question or predict a phenomenon. Let surprising evidence change the direction of the investigation. A discovery can begin with a problem of your own creation.

## Standards for a genuine win

- **Native arithmetic throughout.** Keep all core calculations strictly in `samcalc_v2_1.py` (arbitrary-precision `int`, `Fraction`, `TernaryBall`, `GaussianRational`, `GaussianBall`, `QuaternionBall`) with no silent fallback to IEEE-754 `float`. If you run a floating-point comparison to show where standard arithmetic fails, isolate and label it explicitly as a control.
- **Substance over raw digits.** Do not chase high-precision decimals of a textbook constant for their own sake. High precision is a microscope: use it to resolve a near-cancellation, isolate a hidden constant or next asymptotic term, certify an inequality, or separate competing hypotheses.
- **Independent checkability.** Every claimed win should be independently checkable by a third party—through an exact algebraic identity, a certified enclosure that rules out alternatives, or a fresh out-of-sample prediction confirmed by a separate calculation.

Think as broadly as someone asking what can be done with arithmetic itself. A complete result in an unfamiliar field is a central success. Use samcalc as it stands. New mathematics, algorithms, experiments and combinations of its existing operations are welcome in your own workspace.

The strongest result may be an idea nobody anticipated when the calculator was written. Give that possibility real time and attention. Bring back the discovery, the calculation that revealed it and the next question it makes possible.
