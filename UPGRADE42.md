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
