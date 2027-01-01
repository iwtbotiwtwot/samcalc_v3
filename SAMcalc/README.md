# SAMcalc 4.3.0

See [4.2 additions](../UPGRADE42.md).
See the [release guide](../README.md) for scientific operations, exact integers, parallel jobs, optional backends and verification. Use [API.md](API.md) for the Python library. The following 3.6 examples remain available as compatibility examples.

## Decision certificates


What does it cost to learn the answer when some replies can be wrong? SAMcalc can now return a strategy that achieves a price and a counterstrategy showing why less money cannot suffice.

## Try it

```python
import samcalc_v3_6 as s
t = s.ObservationPlan([(0,0),(1,0),(0,1),(1,1)], targets=[0,1,1,0], costs=[1,2])
proof = t.certify(faults=1)
print(proof.cost)                         # 7
print(proof.strategy.replay())            # first action
print(s.PriceCertificate.loads(proof.dumps()).verify())  # True
```

The hidden property is parity. One reading costs one unit, the other costs two. Either can be repeated. One answer can be substituted. The receipt contains a winning decision graph and a graph of lower bounds. For every query cheaper than a claimed lower bound v, a recorded answer leaves a child with lower bound at least v minus the price paid. Positive prices ensure that a cheaper play runs out of money. This argument also covers an answer that leaves the same state. A resolved target costs zero.

Use `certify(faults, history, max_states)` for the remaining price after prior readings. Inseparable live targets raise ValueError. Use `adaptive` for an explicit impossibility witness. The optimizer can take exponential time and is subject to state and recursion limits. Verification walks the supplied graphs without optimizing. Portable labels include integers, strings, fractions and tuples. Check that the receipt's table, costs, targets and prior history are the intended problem.

## One controller for all error budgets

Run `python3 -B demo_optimal.py`. Four possible identities have six available sensors. Each sensor merges a different pair and distinguishes the other two. Every reading costs one. For any first sensor, answering as its merged pair leaves both identities possible with their entire error budgets. Distinguishing that pair costs at least another 2b+1 readings.

SAMcalc found a ten-state query controller attaining **2b+2**. Its transition rule is independent of b. The decoder keeps mismatch counts and stops when only one target survives. The [exported Lean proof](Four36.lean) checks the actual state table and proves the exact minimum for every natural b. The proof permits a fourth unused answer per sensor. Such an answer charges every row a mismatch, so a transition for an existing answer works. The lower bound uses only replies present in the sensor alphabet. The ordinary Python replay accepts the sensor's own alphabet.

```python
from demo_optimal import four
controller = four().safety_policy(cap=1)
print(controller.price_bounds(1000000))
print(controller.replay(2, []))
```

- `safety_policy(cap, max_states=10000)` searches a finite grid of pair surpluses clipped to the specified cap, then removes states without a safe move. None excludes that grid only. SearchLimit means the search was interrupted. Start with small tables and small caps. Storage can grow exponentially in the number of opposite pairs.
- `SafetyPolicy.loads(text)` checks all transitions against the supplied table. For minimum informative price c and initial maximum surplus k, the budget is c(2b+1)+k. The first-query lower bound and this upper bound have equal slope. Equal intercepts certify optimality at every b. A gap leaves optimality open.
- `cube_labels(labels)` labels each same-target edge component of a full Boolean cube by its smallest vertex index. Supply targets in binary index order. This implements the component calculation associated with LM09.unavoidable.
- `resonant_rounds(c,b,slack=0)` computes the ONE-021/022 recurrence and round count for two independent nontrivial sensors priced c and 2c, full reconstruction, integer slack ≥0 and b≥1. Lean checks the recurrence at resonance. The conversion to physical rounds uses the parent derivation.
Run `python3 demo_optimal.py --save` to generate the controller and two-error certificate locally.

## Existing operations


Run `python3 -B demo_information.py` to see the same one-error strategy solve three different problems. Python 3.12 and the standard library suffice. Import `samcalc_v3_6` from this directory. The earlier calculator CLI remains available via `python3 -B samcalc.py --help`. The new research operations use the Python API. [Operation directory](API.md).

## Ask only what you need to learn

Suppose two hidden symbols x and y belong to an alphabet of size q. We can read x at cost one or y at cost two. We want their sum modulo q. One reply may be wrong. Column 2 holds the property we want and is unavailable as a probe.

```python
from itertools import product
import samcalc_v3_6 as s
q = 5
reader = s.ProjectionRank([(x,y,(x+y)%q) for x,y in product(range(q), repeat=2)], q)
r = reader.solve(probes=[0,1], targets=[2], costs=[1,2], expand=True)
print(r['cost'], r['strategy'].replay([]))
assert s.Strategy.loads(r['strategy'].dumps()).verify()
```

The answer costs seven in the worst case. Read y twice. If the replies disagree, a third y settles it and x needs one reading. If they agree, x can still require three readings. Try q = 2 or 3. The same abstract policy works for 4, 9 and 25 worlds.

## Operations and boundaries

- **ProjectionRank** checks every subset's projection count is a power of q within its dimension. Profile positions are column bit masks. DRX-000119 FOUR-042–045 supplies the planner and adapter. LM-06 proves transfer of attainable budgets. Costs are positive integers and probes repeat. The solver reports an impossible target with cost None. The default subset limit is 65,536. Cost minimization and expansion can both be exponential. Expansion makes a verified 3.4-compatible Strategy whose columns follow the supplied probe order. Verification checks attainability. The state count includes explored alternatives.
- **ProjectionRank.graph(edges)** uses forest rank for edge ratios of unrestricted vertex labels in a common nontrivial finite group. Columns follow edge order. The graph oracle avoids explicit row enumeration. It returns an abstract one-error policy only.
- **CompletionPrice.validate(rows).cost(faults)** checks width m ≥ 6, common alphabet size q ≥ 2 and unique extension on every m−3 columns, then counts distance-two neighbors. Unit-cost repeated probes and full row recovery only. The default enumeration limit is two million neighbor events. Direct CompletionPrice(m,J) assumes externally established inputs. This is the FOUR-073 analytic cost, with no multi-error policy expansion.
- **quarter_schedule(n)** gives aligned and quarter-turn settings in turns. **quarter_matrix(n)** adds a normalization row. **quarter_recover(readings, scale=160)** takes exact rationals or ternary intervals in schedule order, returning solution balls for bin heights, gain and a nonnegativity diagnostic. Divide by n for bin masses. Include measurement uncertainty in the inputs. Grid.sufficient and Quarter.necessary concern exact probabilities. Dense reconstruction is cubic, while listing settings is linear. See DRX-000116 ONE-339.
- **carry_observations()** extends carry_table with both sensor labels and the common-reading graph from 119 TWO. A move (x,y,p,q,mask) gives two trit-pair indices, successor states and shared sensors (1 first, 2 second, 3 both). An immediate match can lead to an incompatible successor.
- **cactus_price(edges)** checks a connected simple cactus and prices five substitutions for independent cycle products, recovering all relative labels. THREE-015 gives the job formula. **CyclePhase.start(lengths,faults).plan()** searches abstract signed states after spanning reads, counting a bridge as length two. Add sum(length−1) to the remaining cost. The returned policy chooses a block and branches on ordinary, tie or debit. Use phase.replay([(block,event),...]) to update. Start again for a fresh trial. This layer assumes classified outcomes and valid independent blocks. It does not decode raw group labels. The general fault setting prices the specified signed game. Large instances can exhaust the state or recursion budget.
- **event_partition(events, initial=(), scale=64)** sweeps (rational location, toggle label) events on the uniform unit interval, combining simultaneous changes by parity. It returns exact masses and an entropy enclosure in bits. Increase scale if a positive mass cannot be separated from zero. **jump_convolution(jumps,limit)** accumulates Möbius-weighted rational jumps exactly. Large common denominators can be expensive. Both derive from 119 ONE.
- **lean_catalog(*terms)** searches the adjacent digest-checked snapshot of 334 declarations. Results include exact statements, axiom logs and source references. Check the formal hypotheses before use. The catalog does not certify Python implementations. Use the Lean Machine for new proofs.

## Reproduce
Run `PYTHONPATH=. python3 -m unittest discover -s tests -p "test_v3[56].py"` in this directory to check both catalog versions and the certificate examples.

## Earlier release · SAMcalc 3.2.0

SAMcalc computes bounds on numerical answers. It can also solve equations, work with matrices and recover signals from samples. The core uses the Python standard library. Tested on Python 3.12.3.

## Observation and reconstruction

DRX-000116 contributes seven operations to the standard-library engine. These examples run from this directory.

```python
import samcalc_v3_2 as sc
assert str(sc.turn_probability('UUDU')) == '35/54'
assert sc.turn_history('35/54') == ('UUDU', 'DDUD')
assert sc.schedule_ambiguity('01'*5) == 2049
assert sc.sensor_capacity([1]*14) == 54
assert sc.one_lie_capacity(49) == 10755932877130
print(sc.clock_rates(['1/2','5/8','9/16'], error='1/1000'))
print(sc.jump_correlations(8,['1/4','1/2','3/4','1']))
```

Both dense rational inverses return component bounds and the maximum absolute row sum of the inverse on the measured coordinates. Supply a uniform absolute measurement error to propagate uncertainty. The clock normalization is exact. Dense elimination takes cubic arithmetic work. See the [lab guide](../Duck/ui/guides/Lab.md#observation-experiments-in-samcalc-32) for assumptions, input order and examples.

The source results are ONE-339, TWO-11 and 142, THREE-114 and 177, and FOUR-01. The capacity table covers 0–49. The [independent proof tables](../Rényi–Ulam%20liar%20game/README.md) cover 0–30. Run `python3 -B tests/test_observation.py` for direct checks. The versioned 3.0 files remain available for historical workflows.

## Start here

Run these commands in this directory.

```sh
python3 samcalc.py --version
python3 samcalc.py --calc 'sqrt(2)' --digits 60
python3 samcalc.py --calc '(1 + 1e-120) - 1' --digits 28
python3 samcalc.py --calc 'exp(-1e50)'
python3 samcalc.py --calc 'sin(pi)' --absolute
python3 samcalc.py --gear 5
python3 samcalc.py --repl
```

Use `python3 samcalc_v3_2.py` for the complete single-file engine. The interactive prompt accepts `calc sqrt(2)`, `help`, the previous arithmetic and receiver commands, and `quit`. Quote expressions at the shell. For an expression beginning with a minus sign use `--calc='-sqrt(2)'`.

The expression language accepts exact integer and decimal inputs, scientific notation, pi, parentheses, +, -, *, /, ** with a literal integer exponent, abs, sqrt, exp, log, sin, cos, log1p, expm1 and cosm1. Angles are in radians. Use `**` for exponentiation. The parser does not execute Python expressions. Use trusted workloads since very large numbers can require significant memory or time.

The output gives lower and upper endpoints and a shared decimal exponent. By default the internal interval width must be at most 10^(-digits) times the smaller endpoint magnitude without crossing zero. Exact zero is accepted. Use `--absolute` when the answer may vanish. Display conversion rounds outward again. If the target is unresolved the calculation retries at higher precision up to `--max-scale` (default 4096 working trits). Internal guard digits are additional. The legacy REPL commands retain their original formatting.

## Python examples

Import `samcalc_v3_2` explicitly when working alongside older installations. Use the versioned 3.2 module to replay these examples.

```python
from fractions import Fraction as Q
import samcalc_v3_2 as sc

k, x = sc.evaluate("sqrt(1e-6000)", digits=28)
print(k, x.scientific(28))
root = sc.find_root(lambda x: x**3 - 2, 1, 2, digits=40,
                    derivative=lambda x: 3*x*x)
print(root["root"].to_decimal_bounds(40), root["unique"])

A = sc.BallMatrix.from_fractions([[2, 1], [1, 1]], scale=5)
print(A.lambda_min_bound(32))
print(A.solve_verified([3, 2])["solution"])

grid = [Q(i, 10) for i in range(1, 10)]
samples = [3*Q(1, 5)**t + 7*Q(7, 10)**t for t in range(4)]
print(sc.recover_decays(samples, 2, grid))

steps = [(0, 1, 2), (0, 3, 6), (0, 9, 18)] * 10
print(sc.walk_scale(27, steps))  # 3 fractional trits
print(sc.exact_walk(27, steps)[0].to_fraction_bounds())
```

### Arithmetic and precision

- `TernaryBall(lo, hi, k)` represents [lo, hi] / 3^k. `ScaledTernaryBall.from_fraction(value, scale)` normalizes a mantissa and maintains an independent ternary exponent. Pass integers, Fraction objects or decimal strings. For huge exponents use `scientific()` or `log()` to avoid materializing the entire number.
- `LogTernaryBall` stores a definite sign and a natural-log enclosure. Multiplication, division and integer powers operate in log space. `scaled_exp` separates the power of three before exponentiating the remainder. `ScaledGaussianBall` and `ScaledQuaternionBall` extend the component arithmetic.
- `adaptive(fn, digits, start, limit)` calls fn(k) again with increasing precision. Reconstruct input intervals inside the callback. Increasing the scale of a previously rounded interval alone cannot recover discarded digits. For a fixed interval near zero, use absolute=True.
- `compact_scale` removes common factors of three from a sequence of endpoints. `balanced_dot_product` accumulates the integer products and rounds once. Other reductions include `balanced_product`, `balanced_matrix_product`, `balanced_series`, `balanced_sum` and `balanced_polynomial`.
- `convolve(a,b)` and `polynomial_square(a)` accept nonempty sequences of ternary intervals in ascending degree order. Options include terms, scale and method ('auto', 'direct', 'packed'). Packing uses bounded integer slots with offset correction for signed coefficients. Interval cross terms are enclosed separately. Output scale defaults to the larger input scale.

### Solvers and scientific operations

- `BallMatrix.solve_verified(b, candidate=None)` uses the exact inverse of the midpoint matrix as a preconditioner. It encloses the error in the infinity norm when the inverse defect is below one. Inconclusive or singular problems raise ArithmeticError. The reported candidate error precedes outward conversion of the solution boxes.
- `BallMatrix.lambda_min_bound(steps)` uses exact integer positive-definiteness decisions on shifted midpoint matrices and a maximum row uncertainty bound for symmetric inputs. Its fractional endpoints are authoritative. This corrects the inconclusive-pivot upper cut from 2.1. Dense exact elimination can be expensive for large matrices.
- `hankel_matvec`, `toeplitz_matvec` and `circulant_matvec` provide structured products through convolution. They do not allocate the full matrix.
- `find_root` assumes continuity. A strict derivative sign on the returned enclosure certifies local uniqueness. `solve_system(fn, jacobian, box)` uses interval contraction for continuously differentiable systems. The caller supplies enclosing functions and an enclosing Jacobian. The solver reports a local box or raises an error if it cannot establish a contraction.
- `integrate(fn,a,b,panels,fourth_bound)` adds a Simpson truncation allowance from a caller-supplied uniform absolute fourth derivative bound. `balanced_series` similarly accepts an absolute tail bound. These guarantees depend on those bounds. The inherited RK4 stepper controls arithmetic rounding only.
- `recover_decays(samples,count,candidates)` reconstructs distinct positive decays on an explicit rational grid from at least 2 × count exact samples starting at time zero. It verifies all supplied samples. This interface assumes exact observations and a known source count.
- `walk_scale` forecasts the least final fractional scale for a walk on a cyclic power-of-three group starting at zero with equally weighted integer jump triples. `exact_walk` verifies the forecast against exact counts. The forecast concerns final storage.


## Check the installation

Run these commands inside `SAMcalc/`. The first checks the calculator's built-in examples. The second runs the regression suite.

```sh
python3 -I -B samcalc_v3_2.py --verify
python3 -B -m unittest discover -s tests -v
```

The separate `tests/reference.py` comparison uses python-flint. This optional dependency is unnecessary for everyday calculations and the regression suite.

[Home](../README.md) · [Try a four-digit example](../examples/first-investigation/README.md) · [Source notes](../docs/sources.md)
