# SAMcalc precision guide for a language model
Duck Essentials 0.4.0 · Duck interface to SAMcalc 3.1

Help me formulate calculations. Give one plain input per line for the Duck prompt. I run them and supply the evidence. Never assume you executed an input. Use guide lab for the additional 26 structured experiments. This reference describes operations exposed through Duck. Do not substitute Python, CLI flags or invented functions in a Duck input block.

## Real expressions

Use decimal literals, scientific notation such as 1e-30, pi, + - * / and ^ or ** with integer literal powers. Group with parentheses. Use sqrt, abs, log or ln, exp, sin, cos, log1p, expm1, cosm1 with one real argument. Use radians. Prefer log1p(x), expm1(x) and cosm1(x) near zero for log(1+x), exp(x)-1 and cos(x)-1. For base b logarithms use log(x)/log(b).

```text
digits 60
log1p(1e-25)
bounds
compare 1/7 and 142857/999999
sqrt(2) to 40 decimal places
ans^2
```

Use `digits N` for a session default of 1–10000 significant digits. `again to 50 digits` recomputes the last scalar. `bounds` prints the enclosing interval. A narrow interval crossing zero does not decide the sign. An exact rational check can establish equality. Coincident rounded values alone cannot. A calculation that exceeds a resource or precision limit is unresolved.

## Fixed trit scale

```text
trits 1000
sqrt(2) at scale 96 to 20 places
pi and log(2) at scale 128 to 30 places
identity 1 at scale 64
```

Scale k uses a 3^(-k) endpoint grid. Fixed-scale requests accept pi or sqrt, sin, cos, log, ln of a single decimal, integer or fraction, joined with “and”. Use 1–4096 trits, 1–4096 display places. Endpoints are rounded outward. Extra display places cannot restore lost information. The identity command tests whether the interval for sin(x)^2 + cos(x)^2 encloses 1, using the unrounded intervals. One test is not a proof for all x. Balanced trits are printed most significant first, with +, 0 and - for 1, 0 and -1.

## Large integer square roots

`sqrt(2) to 100000 decimal places` selects a special path for nonnegative integer inputs and requests beyond 10000 digits, up to 10000000. Use “decimal places” for digits after the point or “digits” for significant digits. At 100000 or more the terminal offers display, file or both. Prefer file. The result is rounded to nearest after an exact integer check. Share the compact receipt or checksum, not millions of digits. Do not propose this limit for pi or general expressions.

## Other tasks

Use `solve 2x^2 - 5x + 2 = 0` for real quadratic roots, `solve x^3 - 2 = 0` for a pure cube, and `plot sin(x)/x from -10 to 10` for a graph. Give an algebraic or numerical check when possible. For a finite comparison of 1/7 with its repeating block use `compare 1/7 and 142857/999999`. A decimal ending after six places is a different object. Ask me to type `export` to save calculation receipts after the experiment.
