# SAMcalc precision guide for a language model
Duck Essentials 1.3.0 · Duck interface to SAMcalc 4.3.0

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

## Computing information with SAMcalc 4.3.0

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

## Optimal decisions with SAMcalc 4.3.0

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
- lemmas searches 766 local Lean declarations. Use the exact hypotheses in the result.

### Design your own problem

```text
certify 1 | 00 10 01 11 | 0 1 1 0 | 1 2
cube 0110
resonance 1 100 0
```

- certify b | rows | targets | costs takes 0–2 false replies, 2–8 space-separated rows of equal width (1–6 digits), one space-separated target per row, and one integer price from 1 to 10000 per column. Use digit targets to avoid case folding. Each digit of a row is the truthful answer to that column. The example asks for parity and should cost seven. Sensor numbers start at zero. Search is capped at 12000 states. A limit is inconclusive. Custom receipts are checked in Python.
- cube takes one target digit per vertex in binary index order. Length must be a power of two up to 512. Equal-target neighbors belong to the same component. Compare 0110 with 0011.
- resonance c b slack gives the budget and feedback rounds for two independent sensors priced c and 2c, full reconstruction, positive integer c and b, and optional nonnegative integer slack. Try increasing slack by one.


# Duck Essentials 1.3.0 · SAMcalc 4.3.0
Use one line at a time at the new Duck prompt. For a language model, put only commands in the code block and label predictions separately. No commands require a paid service. Export full includes lab answers. Use digits 80 to show 80 places on the new interval commands. They display up to 100 decimal places, with 420 fractional trits internally. Width matters even when many places are printed.

## Native special functions and constants
Plain rational or decimal inputs only, with denominator up to 100000000.
- gamma 1/3, loggamma 1/2 (log of absolute gamma), digamma 1/2. Magnitude <=100 except poles.
- gammainc 1/2 1 gives the upper incomplete gamma for 0<a<=100, 0<=x<=4.
- erf 1, erfc 1, airyai 0, airybi 0, fresnelc 1, fresnels 1, ei -1. Magnitude <=4. Ei excludes zero. Fresnel integrates cos(t^2) or sin(t^2) from zero without pi normalization.
- besselj 0 1 and besseli 0 1 accept integer orders 0..64 and |x|<=4. bessely 0 1 accepts orders 0..16 and 0<x<=4.
- li2 1/2 uses the real dilogarithm on [-1,1]. agm 1 2 takes two positive values <=100.
- zeta 3 takes integer order 2..32. dirichlet -7 evaluates L(2,chi_D) for D=-3,-4,-7,-8.
- constant catalan. Also euler (Euler-Mascheroni), gompertz, gauss, lemniscate (full length), sierpinski and weierstrass.

## Exact integers
- factorial 60, multifac 15 3, doublefac 15, choose 100 40, fib 100, lucas 100. Nonnegative indices up to 10000. Multifactorial stride positive.
- iroot 513 3 returns floor root, remainder and exactness. Nonnegative operand, degree 1..10000. squaretest 81, perfectpower -125, gcdext 21 55, lcm 12 18.
- Unsigned bit operations, lowest bit at index 0. popcount 1023, hamdist 123 456, bitlength 123, bitmask 16, bitset 12 0, bitclear 13 0, bitflip 13 1, bittest 13 1, scan0 7 0, scan1 24 0. Last argument on scans is first index to inspect.

- pihex 1000 64 extracts 64 hexadecimal digits of pi after 1000 skipped fractional hex digits using integer BBP bounds. Offset 0..1000000, count 1..512.

## Optional gmpy2 backend
- fastspectrum 1024 computes the same distribution as spectrum 1024 via GMP integers.
- mp 128 nearest sqrt 2. Precision 2..32768 bits. Rounding nearest, up, down, zero, away. Optional exponent range as in mp 50 up range -20 20 exp 50. Check flags. Inputs are rounded to the selected format. A rounded value is not an interval.
- mp 80 nearest next_above 1. Also next_below and next_toward. Other real verbs include add sub mul div sqrt gamma gamma_inc lngamma digamma log exp sin cos ai erf erfc j0 j1 y0 y1 jn yn agm zeta eint li2 const_pi const_euler const_catalan.
- mp 128 nearest c.div 1 1 2 0. Complex arguments are real imaginary pairs. c.add c.sub c.mul c.div c.sqrt c.log c.exp c.sin c.cos use nearest rounding.
- mp 256 nearest random 42 5 generates five reproducible simulation samples with seed 42.

# SAMcalc 4.2 in Duck Essentials 1.2

Start with `contactdemo 1024`. It constructs the sharp joint wheel and dial example from DRX-000123 THREE, calculates both variance profiles, decodes the histories, selects contacts and replays a transcript with a wrong report. The fixed count comes from the worst-case formula. The seven contacts and fifteen replies are executed on this instance. A different family with 512 histories needs just five contacts.

## A · Reproducible experiments

Use `bundle` to join lab commands with ` :: `. Use `export full` to retain complete output. A matching replay includes any recorded failures. Check individual results and comparisons before asserting success. The Python experiment_bundle API accepts named bytes, conventions (bit_order msb or lsb, signs), checks as index pairs, and corrections. Commands are ordered literals. Attached input bytes are evidence and do not substitute into commands. Hashes detect changes against a retained digest. Only replay trusted files. The ledger takes discovery cost, baseline cost per use, new cost per use and repetition count in consistent units. Search 766 catalog entries with `lemmas`.

## B · Exact streams

lcmindex takes a base and sorted queries. Each index is floor(log base of lcm(1,…,n)). Add one for the digit count. variance takes a binary string and optionally raw, marker, 8 or 11. The latter two add (1,3)/8 or (1,-2)/11 to the first two sites. Marker replaces an empty first site with one. Packed convolution handles powers of two. Other lengths use a direct folded sum.

## C · Algebra

Supply literal rows separated by semicolons and argument groups separated by vertical bars. charpoly and tracemono return descending coefficients. Supply dimension and consecutive traces from power one to tracemono. solvebounds takes an invertible matrix, measurements and absolute error radii. smith gives U A V = D and integer kernel generators. intsolve and modsolve take a matrix, right side and for modsolve the modulus.

Other polynomial inputs are ascending, beginning with the constant. roots also accepts integer polynomial expressions in x. An optional group sets decimal isolation width. squarefree returns multiplicities and monic factors, omitting scalar content. polydiv returns quotient and remainder. series takes an operation, coefficient count and one or two series. Operations are multiply, divide, compose, revert, diff, integrate, exp and log. Supply polynomial inputs for composition, zero inner constant for composition of truncated formal series.

## D · Reconstruction and planning

fftread takes a demonstration word or a half profile followed by a vertical bar and an absolute error. Pilot 8 uses a strict error limit below 1/256. Its sharp theoretical radius is 1/200. NumPy proposes candidates. Exact arithmetic checks them. Use noisy_pilot in Python for separate decoding and checking times. Command receipts omit variable timings for replay.

twoscan accepts a word with zero first bit and joint or wheel, or two exact half profiles separated by a vertical bar with optional third group joint or wheel. Use power-of-two lengths. NumPy accelerates jump recovery above 16 sites. The dense fallback runs automatically through 128 without NumPy. contacts takes site count (dyadic, at least 32), substitutions, erasures and mode. It returns worst-case budgets and fixed strides. nextcontact takes a demonstration word, substitutions, erasures, mode and optional semicolon-separated replies. Use ? for erasure. The Python follow_plan API accepts real decoded profiles. Its repetition strategy certifies a sufficient feedback schedule. ring7 decodes cyclic trits from 2x[i+2] - 2x[i] - x[i+3] modulo seven. onefault solves small distinct binary row tables. prices takes alphabet sizes, costs and substitution budget with optional site and value pairs. workers computes balanced majority rounds per bit. workercheck takes worker count, persistent exclusions, total transient errors and binary report rows, one per task. Use -1 for absent votes.

## E · Observation and memory

obsrank takes a matrix, readout rows, then stride and initial phase. It reports hidden directions and sampling loss in recurrence degree. memory takes a deterministic successor list and optional output labels. Archive size assumes a writer that sees the initial state and a known elapsed time. clockread takes reduced receiver code 0–8191 and duration at least seven. It returns LM-12 orbit labels and reconstructed start with time modulo four. The 39 and 13 fields describe the separate fixed 20-step test.

## F · Arithmetic dynamics and optimization

higher takes q, A and order for q y' = A y. It returns the numerator q^m y^(m)/y. pcurvature reduces that numerator at prime orders through the given limit, excluding bad denominators and zero q reductions. The sign convention follows the scalar solution equation. The general limit is 512 and the x²-D family with linear A supports 10000. Residue patterns describe tested primes only. findcurve searches bounded integer D and b for A=b+a x given odd prime and residue pairs. Integral a is invisible here. monodromy takes q, A, a simple rational pole and optional winding count. Turns are fractions of a revolution. linmax maximizes c·x given A x ≤ b and x ≥ 0. Supply A, b and c. The solver enumerates at most 100000 bases per problem and checks the returned certificate.

## G · Try these one at a time


```text
contactdemo 1024
ring7 0 0 0 0 0 0 0 0
workercheck 3 1 0 | 1 0 1 ; 0 1 0
nextcontact 01001101 1 0 joint | 27 3
bundle smith 2 4 ; 6 8 :: roots x^2*(x-1)*(x+2)
ledger 20 10 2 5
lcmindex 54 | 1 10 100
variance 01001101 8
fftread 01001101
twoscan 01001101 joint
contacts 1024 1 0 joint
prices 2 3 | 1 2 | 1
onefault 00 01 10 11
workers 5 1 2
charpoly 1 2 ; 0 1
tracemono 2 | 2 2
solvebounds 1 2 ; 0 1 | 3 1 | 1/10 1/20
smith 2 4 ; 6 8
intsolve 2 4 ; 6 8 | 1 0
modsolve 2 4 ; 6 8 | 2 6 | 8
roots x^2*(x-1)*(x+2)
polydiv -1 0 1 | -1 1
polygcd -1 0 1 | -1 1
squarefree 0 0 -2 1 1
resultant -1 1 | -2 1
discriminant -2 0 1
series revert 6 | 0 1 1
obsrank 0 -1 0 ; 1 0 0 ; 0 0 1 | 1 0 1 | 2 0
memory 1 2 2 1 | 0 1 1 0
clockread 44 20
higher 1 0 1 | 1 | 3
pcurvature 1 0 1 | 1 | 31
findcurve 3 2 ; 5 0 ; 7 2 | 2
monodromy 0 1 | 1/2 | 0
linmax 1 1 ; 1 0 | 4 2 | 3 2
```

## 4.3 precision

realball and complexball take decimal places (1–10000), operation and rational inputs. Use add, sub, mul, div, sqrt, log, exp, sin, cos, tan, sinh, cosh or tanh. Each complex operand uses two numbers, real part first. Principal branches, angles in radians. Results contain outward lower and upper limits, with the real pair first. vecmul convolves integer lists in ascending coefficient order. The optional compiled backend accelerates eligible exact convolutions. Large results may need export full.

```text
realball 120 log 2
complexball 120 sqrt 3 4
complexball 80 exp 0 1
vecmul 1 -2 3 | 2 1
```
