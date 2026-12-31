# SAMcalc precision guide for a language model
Duck Essentials 0.6.0 · Duck interface to SAMcalc 3.6.0

Help me formulate calculations. Give one plain input per line for the Duck prompt. I run them and supply the evidence. Never assume you executed an input. Use guide lab for the additional 42 structured experiments. This reference describes operations exposed through Duck. Do not substitute Python, CLI flags or invented functions in a Duck input block.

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

## Computing information with SAMcalc 3.6.0

```text
sumcost 5 1 2
settings 4
quarter 1/2 5/8 9/16
carrymap
lemmas Grid.sufficient
```

- sumcost q a b minimizes worst-case cost to recover (x+y) modulo q with one possible false reply. Reads of x and y cost a and b. Use q from 2 to 9 and positive integer costs up to 10000. Verification checks the expanded strategy achieves the cost. Try changing q alone.
- settings n lists the n−1 (lag, offset in turns) pairs for 2–4096 equal bins.
- quarter takes 1–15 exact rational readings in settings order. Supply no normalization row. Divide heights by the number of bins for masses. Rounded measurements entered as decimals are treated as exact.
- carrymap counts entries in each default carry observation table.
- lemmas searches the local Lean catalog by terms and returns up to ten matches. A lookup does not run Lean.

## Optimal decisions with SAMcalc 3.6.0

Start with a small question. How many readings guarantee the correct answer if two replies can be false?

```text
certify 2
controller 2
controller 2 | 0
controller 10^100
lemmas LM09.Table.exactBill
```

Four possible identities are numbered 0 through 3. Each of six sensors merges one pair, returning the smaller number for both, and leaves the other two numbers distinct. Sensors cost one and can repeat. Each false reply must belong to that sensor's alphabet.

- certify b searches for the exact minimum worst-case price at b = 0–5. It checks a winning strategy and evidence that every cheaper strategy can be blocked. For two errors expect six. Use export full for the complete JSON in the receipt.
- controller b uses one ten-state query rule for any nonnegative b. Its lower and upper bounds give the initial worst-case price 2b+2. Large b evaluates the formula without simulating all questions. This example has a separate Lean proof. Duck checks the controller numerically. It does not run Lean.
- To play, choose a hidden identity. Read its entry in “reply by identity” starting at index zero. Append your answer to the full list after | on the next controller command. For example, the first sensor gives 0 for identity 1. Repeat the whole reply history each time. Each line is independent.
- lemmas searches 334 local Lean declarations. Use the exact hypotheses in the result.

### Design your own problem

```text
certify 1 | 00 10 01 11 | 0 1 1 0 | 1 2
cube 0110
resonance 1 100 0
```

- certify b | rows | targets | costs takes 0–2 false replies, 2–8 space-separated rows of equal width (1–6 digits), one space-separated target per row, and one integer price from 1 to 10000 per column. Use digit targets to avoid case folding. Each digit of a row is the truthful answer to that column. The example asks for parity and should cost seven. Sensor numbers start at zero. Search is capped at 12000 states. A limit is inconclusive. Custom receipts are checked in Python.
- cube takes one target digit per vertex in binary index order. Length must be a power of two up to 512. Equal-target neighbors belong to the same component. Compare 0110 with 0011.
- resonance c b slack gives the budget and feedback rounds for two independent sensors priced c and 2c, full reconstruction, positive integer c and b, and optional nonnegative integer slack. Try increasing slack by one.
