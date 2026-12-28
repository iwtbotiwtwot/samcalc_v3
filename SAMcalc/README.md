# SAMcalc 3.2.0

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

Import `samcalc_v3_2` explicitly when working alongside older installations. The local alias `samcalc.py` and companion Gaussian kernel both use this engine.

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
