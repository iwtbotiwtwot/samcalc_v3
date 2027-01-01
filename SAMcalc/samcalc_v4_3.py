#!/usr/bin/env python3
"""
SAM-Native Arithmetic Calculator v4.3 (samcalc_v4_3.py)
==================================================
V4 adds scientific intervals, exact integer tools, optional GMP commands and checkpointed pi.
V3: scaled intervals, packed algebra, spectral bounds, inverse problems.
Arithmetic V Edition: Exact Z[i][1/3, 1/5] + Gear 3/4/5 (PROJ3) CRT Tower
Zero-float, zero-external-dependency native arithmetic engine implementing:
  Layer 0: Balanced ternary, directed 3^{-k} integer ball arithmetic (TernaryBall),
           Gaussian integers Z[i], GaussianBall, and exact integer linear recurrences.
  Layer 1: Octahedral receiver (8-bit W8), F_3[i], Base-54 wheel, mod-108 CRT register,
           lossless Eq. (7) encoder/decoder, mod-4 Heisenberg gate H(a,b,c),
           QP093A conjugate accounts, mechanical swap actions, and reciprocal clocks.
  Layer 2: Paired-prime arithmetic T_P, dilation ALU D_p, partner switching Eq. (22),
           exact rational / TernaryBall energy & overlap <U,V>_X, continuous-weight
           derivative V'_t, and Section 11 one-bit binary history tracker.
  Layer 3: General native model backend (BallMatrix linear algebra, interval arithmetic for the
           RK4 stepper, Hankel scattering contraction, deterministic SHA-256 receipts).
  Layer 4: Command-line interface and interactive REPL.

All core arithmetic uses strictly arbitrary-precision Python `int` and `Fraction`
(plus `math.isqrt` / `math.gcd`). No IEEE-754 `float` operations occur in any calculation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from dataclasses import dataclass
from fractions import Fraction
from typing import Callable, Dict, List, Optional, Sequence, Tuple


# =============================================================================
# LAYER 0: BALANCED TERNARY, DIRECTED 3^{-k} BALLS, GAUSSIAN INTS & RECURRENCES
# =============================================================================

_POW3_CACHE: Dict[int, int] = {0: 1}


def pow3(k: int) -> int:
    """Cached exact power 3**k for k >= 0."""
    if k < 0:
        raise ValueError("pow3 requires k >= 0")
    val = _POW3_CACHE.get(k)
    if val is None:
        val = 3 ** k
        _POW3_CACHE[k] = val
    return val


def floor_div(a: int, b: int) -> int:
    """Exact floor(a / b) for b != 0."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    if b < 0:
        a, b = -a, -b
    return a // b


def ceil_div(a: int, b: int) -> int:
    """Exact ceil(a / b) for b != 0."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    if b < 0:
        a, b = -a, -b
    return -((-a) // b)


def isqrt_floor(n: int) -> int:
    if n < 0:
        raise ValueError("isqrt of negative integer")
    return math.isqrt(n)


def isqrt_ceil(n: int) -> int:
    if n < 0:
        raise ValueError("isqrt of negative integer")
    if n == 0:
        return 0
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def icbrt_floor(n: int) -> int:
    """Exact integer floor(n**(1/3)) via Newton's method (zero floats)."""
    if n < 0:
        return -icbrt_floor(-n)
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 2) // 3)
    while True:
        x_next = (2 * x + n // (x * x)) // 3
        if x_next >= x:
            while (x + 1) ** 3 <= n:
                x += 1
            while x ** 3 > n:
                x -= 1
            return x
        x = x_next


def int_to_trits(n: int) -> List[int]:
    """Convert integer n to least-significant-first balanced trits in {-1, 0, 1}."""
    if n == 0:
        return [0]
    trits: List[int] = []
    x = n
    while x != 0:
        rem = x % 3
        if rem == 2:
            trits.append(-1)
            x = (x + 1) // 3
        else:
            trits.append(rem)
            x = (x - rem) // 3
    return trits


def trits_to_int(trits: Sequence[int]) -> int:
    """Convert least-significant-first balanced trits in {-1, 0, 1} to int."""
    total = 0
    p = 1
    for t in trits:
        if t not in (-1, 0, 1):
            raise ValueError(f"Invalid balanced trit: {t}")
        total += t * p
        p *= 3
    return total


def format_trits(n: int, width=None, *, low_first=False) -> str:
    """Human-readable most-significant-first balanced ternary string using +, 0, -."""
    sym = {1: "+", 0: "0", -1: "-"}
    ts = int_to_trits(n)
    if width is not None:
        if type(width) is not int or width < len(ts):
            raise ValueError("Insufficient trit width")
        ts.extend([0]*(width-len(ts)))
    return "".join(sym[t] for t in (ts if low_first else reversed(ts)))


def parse_trits(s: str) -> int:
    """Parse most-significant-first balanced ternary string (+, 0, -, or T for -1)."""
    s = s.strip()
    if not s:
        raise ValueError("Empty trit string")
    sym = {"+": 1, "1": 1, "0": 0, "-": -1, "T": -1, "t": -1}
    trits = [sym[ch] for ch in reversed(s)]
    return trits_to_int(trits)


# Default precision scale: 3^64 ~ 3.43e30 (~30 decimal digits)
DEFAULT_SCALE = 64


@dataclass(frozen=True)
class TernaryBall:
    """
    Certified outward-rounded interval [lo * 3^{-scale}, hi * 3^{-scale}].
    Strictly integer-backed: zero IEEE-754 floats are ever used.
    """
    lo: int
    hi: int
    scale: int = DEFAULT_SCALE

    def __post_init__(self) -> None:
        if self.scale < 0:
            raise ValueError("scale must be >= 0")
        if any(not isinstance(t, int) for t in (self.lo, self.hi, self.scale)):
            raise TypeError("TernaryBall endpoints and scale must be integers")
        if self.lo > self.hi:
            raise ValueError(f"Invalid interval: lo={self.lo} > hi={self.hi}")

    @classmethod
    def from_int(cls, n: int, scale: int = DEFAULT_SCALE) -> "TernaryBall":
        v = n * pow3(scale)
        return cls(v, v, scale)

    @classmethod
    def from_fraction(cls, num: "int | Fraction", den: int = 1, scale: int = DEFAULT_SCALE) -> "TernaryBall":
        if isinstance(num, Fraction) and den == 1:
            num, den = num.numerator, num.denominator
        if den == 0:
            raise ZeroDivisionError("Zero denominator")
        if den < 0:
            num, den = -num, -den
        scaled = num * pow3(scale)
        return cls(floor_div(scaled, den), ceil_div(scaled, den), scale)

    @classmethod
    def from_decimal(cls, s: str, scale: int = DEFAULT_SCALE) -> "TernaryBall":
        """Parse an exact decimal string (e.g. '-0.008' or '1e-6') without float."""
        f = Fraction(s.strip())
        return cls.from_fraction(f.numerator, f.denominator, scale)

    def rescale(self, new_scale: int) -> "TernaryBall":
        if new_scale == self.scale:
            return self
        if new_scale > self.scale:
            factor = pow3(new_scale - self.scale)
            return TernaryBall(self.lo * factor, self.hi * factor, new_scale)
        factor = pow3(self.scale - new_scale)
        return TernaryBall(floor_div(self.lo, factor), ceil_div(self.hi, factor), new_scale)

    def _align(self, other: "TernaryBall | int | Fraction") -> Tuple["TernaryBall", "TernaryBall"]:
        if isinstance(other, TernaryBall):
            if self.scale == other.scale:
                return self, other
            s = max(self.scale, other.scale)
            return self.rescale(s), other.rescale(s)
        if isinstance(other, int):
            return self, TernaryBall.from_int(other, self.scale)
        if isinstance(other, Fraction):
            return self, TernaryBall.from_fraction(other.numerator, other.denominator, self.scale)
        raise TypeError(f"Unsupported operand type for TernaryBall: {type(other)}")

    def __neg__(self) -> "TernaryBall":
        return TernaryBall(-self.hi, -self.lo, self.scale)

    def __pos__(self) -> "TernaryBall":
        return self

    def __abs__(self) -> "TernaryBall":
        if self.lo >= 0:
            return self
        if self.hi <= 0:
            return -self
        return TernaryBall(0, max(-self.lo, self.hi), self.scale)

    def __add__(self, other: "TernaryBall | int | Fraction") -> "TernaryBall":
        a, b = self._align(other)
        return TernaryBall(a.lo + b.lo, a.hi + b.hi, a.scale)

    def __radd__(self, other: "int | Fraction") -> "TernaryBall":
        return self.__add__(other)

    def __sub__(self, other: "TernaryBall | int | Fraction") -> "TernaryBall":
        a, b = self._align(other)
        return TernaryBall(a.lo - b.hi, a.hi - b.lo, a.scale)

    def __rsub__(self, other: "int | Fraction") -> "TernaryBall":
        a, b = self._align(other)
        return TernaryBall(b.lo - a.hi, b.hi - a.lo, a.scale)

    def __mul__(self, other: "TernaryBall | int | Fraction") -> "TernaryBall":
        if isinstance(other, int):
            if other >= 0:
                return TernaryBall(self.lo * other, self.hi * other, self.scale)
            return TernaryBall(self.hi * other, self.lo * other, self.scale)
        a, b = self._align(other)
        p = pow3(a.scale)
        prods = (a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi)
        return TernaryBall(floor_div(min(prods), p), ceil_div(max(prods), p), a.scale)

    def __rmul__(self, other: "int | Fraction") -> "TernaryBall":
        return self.__mul__(other)

    def __truediv__(self, other: "TernaryBall | int | Fraction") -> "TernaryBall":
        if isinstance(other, int):
            if other == 0:
                raise ZeroDivisionError("division by zero")
            if other > 0:
                return TernaryBall(floor_div(self.lo, other), ceil_div(self.hi, other), self.scale)
            return TernaryBall(floor_div(self.hi, other), ceil_div(self.lo, other), self.scale)
        a, b = self._align(other)
        if b.lo <= 0 <= b.hi:
            raise ZeroDivisionError("Interval division straddling zero")
        p = pow3(a.scale)
        q_lo = min(
            floor_div(a.lo * p, b.lo),
            floor_div(a.lo * p, b.hi),
            floor_div(a.hi * p, b.lo),
            floor_div(a.hi * p, b.hi),
        )
        q_hi = max(
            ceil_div(a.lo * p, b.lo),
            ceil_div(a.lo * p, b.hi),
            ceil_div(a.hi * p, b.lo),
            ceil_div(a.hi * p, b.hi),
        )
        return TernaryBall(q_lo, q_hi, a.scale)

    def __rtruediv__(self, other: "int | Fraction") -> "TernaryBall":
        a, b = self._align(other)
        return b.__truediv__(a)

    def __pow__(self, n: int) -> "TernaryBall":
        if not isinstance(n, int):
            raise TypeError("TernaryBall ** requires integer exponent")
        if n == 0:
            return TernaryBall.from_int(1, self.scale)
        if n < 0:
            return TernaryBall.from_int(1, self.scale) / (self ** (-n))
        if n == 2 and self.lo < 0 < self.hi:
            p = pow3(self.scale)
            m = max(-self.lo, self.hi)
            return TernaryBall(0, ceil_div(m * m, p), self.scale)
        res = TernaryBall.from_int(1, self.scale)
        base = self
        exp = n
        while exp > 0:
            if exp & 1:
                res = res * base
            exp >>= 1
            if exp > 0:
                base = base * base
        return res

    def sqrt(self) -> "TernaryBall":
        """Exact certified outward-rounded square root via integer isqrt."""
        if self.lo < 0:
            raise ValueError("sqrt of interval with negative lower bound")
        p = pow3(self.scale)
        return TernaryBall(isqrt_floor(self.lo * p), isqrt_ceil(self.hi * p), self.scale)

    def contains_zero(self) -> bool:
        return self.lo <= 0 <= self.hi

    def contains_fraction(self, f: Fraction) -> bool:
        p = pow3(self.scale)
        return self.lo * f.denominator <= f.numerator * p <= self.hi * f.denominator

    def width_ulps(self) -> int:
        return self.hi - self.lo

    def midpoint_int(self) -> int:
        return (self.lo + self.hi) // 2

    def midpoint_ball(self) -> "TernaryBall":
        m = self.midpoint_int()
        return TernaryBall(m, m, self.scale)

    def hull(self, other: "TernaryBall") -> "TernaryBall":
        a, b = self._align(other)
        return TernaryBall(min(a.lo, b.lo), max(a.hi, b.hi), a.scale)

    def strictly_less(self, other: "TernaryBall | int | Fraction") -> bool:
        a, b = self._align(other)
        return a.hi < b.lo

    def strictly_greater(self, other: "TernaryBall | int | Fraction") -> bool:
        a, b = self._align(other)
        return a.lo > b.hi

    def to_fraction_bounds(self) -> Tuple[Fraction, Fraction]:
        p = pow3(self.scale)
        return Fraction(self.lo, p), Fraction(self.hi, p)

    @staticmethod
    def _scaled_int_to_dec(val: int, scale: int, digits: int, round_up: bool) -> str:
        neg = val < 0
        aval = -val if neg else val
        p3 = pow3(scale)
        p10 = 10 ** digits
        mag_up = (not neg and round_up) or (neg and not round_up)
        scaled = ceil_div(aval * p10, p3) if mag_up else floor_div(aval * p10, p3)
        int_part, frac_part = divmod(scaled, p10)
        sign = "-" if (neg and (int_part != 0 or frac_part != 0)) else ""
        if digits == 0:
            return f"{sign}{int_part}"
        return f"{sign}{int_part}.{frac_part:0{digits}d}"

    @staticmethod
    def _scaled_int_to_dec_nearest(val: int, scale: int, digits: int) -> str:
        neg = val < 0
        aval = -val if neg else val
        p3 = pow3(scale)
        p10 = 10 ** digits
        scaled = (2 * aval * p10 + p3) // (2 * p3)
        int_part, frac_part = divmod(scaled, p10)
        sign = "-" if (neg and (int_part != 0 or frac_part != 0)) else ""
        if digits == 0:
            return f"{sign}{int_part}"
        return f"{sign}{int_part}.{frac_part:0{digits}d}"

    def to_decimal_bounds(self, digits: int = 12) -> Tuple[str, str]:
        return (
            self._scaled_int_to_dec(self.lo, self.scale, digits, round_up=False),
            self._scaled_int_to_dec(self.hi, self.scale, digits, round_up=True),
        )

    def to_decimal_mid(self, digits: int = 12) -> str:
        mid = (self.lo + self.hi) // 2
        return self._scaled_int_to_dec_nearest(mid, self.scale, digits)

    def to_sci(self, sig_digits: int = 8, extra_pow10: int = 0) -> str:
        """Pure-integer scientific notation for arbitrary magnitude TernaryBalls (zero floats)."""
        mid = (self.lo + self.hi) // 2
        if mid == 0:
            return "0.0"
        neg = mid < 0
        aval = -mid if neg else mid
        p3 = pow3(self.scale)
        est = ((aval.bit_length() - p3.bit_length()) * 30103) // 100000
        e10 = est
        while True:
            if e10 >= 0:
                lhs = aval
                rhs = p3 * (10 ** e10)
            else:
                lhs = aval * (10 ** (-e10))
                rhs = p3
            if lhs < rhs:
                e10 -= 1
            elif lhs >= 10 * rhs:
                e10 += 1
            else:
                break
        shift = sig_digits - e10
        if shift >= 0:
            scaled = (2 * aval * (10 ** shift) + p3) // (2 * p3)
        else:
            den = p3 * (10 ** (-shift))
            scaled = (2 * aval + den) // (2 * den)
        s = str(scaled)
        if len(s) > sig_digits + 1:
            e10 += 1
            s = s[:-1]
        sign_str = "-" if neg else ""
        tot_exp = e10 + extra_pow10
        return f"{sign_str}{s[0]}.{s[1:]}e{tot_exp:+03d}"

    def __repr__(self) -> str:
        d_lo, d_hi = self.to_decimal_bounds(12)
        if d_lo == d_hi:
            return f"TernaryBall({d_lo}, ulps={self.width_ulps()}, scale=3^{self.scale})"
        return f"TernaryBall([{d_lo}, {d_hi}], ulps={self.width_ulps()}, scale=3^{self.scale})"


# --- Certified Pure-Integer Transcendental Primitives over TernaryBall ---

_PI_CACHE: Dict[int, TernaryBall] = {}
_LN2_CACHE: Dict[int, TernaryBall] = {}


def _atan_inv_int(m: int, ws: int) -> TernaryBall:
    """Certified atan(1/m) for integer m >= 2 via exact-denominator alternating series."""
    p = pow3(ws)
    m2 = m * m
    m_pow = m
    lo_sum = 0
    hi_sum = 0
    k = 0
    while True:
        denom = (2 * k + 1) * m_pow
        t_lo = p // denom
        if t_lo == 0:
            # Alternating series remainder lies in [-1, +1] ulp (strictly < 1/denom < 1/p)
            if k % 2 == 0:
                hi_sum += 1
            else:
                lo_sum -= 1
            break
        t_hi = ceil_div(p, denom)
        if k % 2 == 0:
            lo_sum += t_lo
            hi_sum += t_hi
        else:
            lo_sum -= t_hi
            hi_sum -= t_lo
        m_pow *= m2
        k += 1
    return TernaryBall(lo_sum, hi_sum, ws)


def native_pi(scale: int = DEFAULT_SCALE) -> TernaryBall:
    """Certified pi = 16*atan(1/5) - 4*atan(1/239) purely in integer arithmetic."""
    cached = _PI_CACHE.get(scale)
    if cached is not None:
        return cached
    ws = scale + 10
    res = (16 * _atan_inv_int(5, ws) - 4 * _atan_inv_int(239, ws)).rescale(scale)
    _PI_CACHE[scale] = res
    return res


def native_ln2(scale: int = DEFAULT_SCALE) -> TernaryBall:
    """Certified ln(2) = 2 * sum_{k>=0} 1/((2k+1) * 3^{2k+1}) purely in integer arithmetic."""
    cached = _LN2_CACHE.get(scale)
    if cached is not None:
        return cached
    ws = scale + 10
    p = pow3(ws)
    lo_sum = 0
    hi_sum = 0
    k = 0
    power3 = 3
    while True:
        denom = (2 * k + 1) * power3
        t_lo = (2 * p) // denom
        if t_lo == 0:
            # Geometric tail bounded by (2p / denom) * (9/8) < 2 ulps
            hi_sum += ceil_div(2 * p * 9, denom * 8)
            break
        t_hi = ceil_div(2 * p, denom)
        lo_sum += t_lo
        hi_sum += t_hi
        power3 *= 9
        k += 1
    res = TernaryBall(lo_sum, hi_sum, ws).rescale(scale)
    _LN2_CACHE[scale] = res
    return res


def _exp_point_fast(v: int, ws: int) -> TernaryBall:
    """
    Certified exp(v / 3^ws) via binary argument reduction (|u| <= 2^{-r})
    with adaptive guard trits (zero floats, O(sqrt(ws)) Taylor terms).
    """
    p = pow3(ws)
    r = max(4, min(48, math.isqrt(ws)))
    av = abs(v)
    k = 0
    limit = max(1, p >> r)
    while av > limit:
        av = (av + 1) >> 1
        k += 1
    extra_trits = (k * 70) // 100 + 16
    ws2 = ws + extra_trits
    p2 = pow3(ws2)
    mul = pow3(extra_trits)
    v2 = v * mul
    d = 1 << k
    v_lo = floor_div(v2, d)
    v_hi = ceil_div(v2, d)

    def _taylor_small(u: int) -> TernaryBall:
        s_lo = p2
        s_hi = p2
        t_lo = p2
        t_hi = p2
        j = 1
        while True:
            den = j * p2
            if u >= 0:
                nt_lo = floor_div(t_lo * u, den)
                nt_hi = ceil_div(t_hi * u, den)
            else:
                nt_lo = floor_div(t_hi * u, den)
                nt_hi = ceil_div(t_lo * u, den)
            t_lo, t_hi = nt_lo, nt_hi
            s_lo += t_lo
            s_hi += t_hi
            if max(abs(t_lo), abs(t_hi)) <= 1:
                s_lo -= 2
                s_hi += 2
                break
            j += 1
        return TernaryBall(s_lo, s_hi, ws2)

    b_lo = _taylor_small(v_lo)
    b_hi = _taylor_small(v_hi) if v_hi != v_lo else b_lo
    val = TernaryBall(b_lo.lo, b_hi.hi, ws2)
    for _ in range(k):
        val = val * val
    return val.rescale(ws)


def native_exp(x: TernaryBall) -> TernaryBall:
    """Certified exp(x) for arbitrary TernaryBall x via monotonicity + fast reduction."""
    if x.lo == x.hi == 0:
        return TernaryBall.from_int(1,x.scale)
    ws = x.scale + 12
    xw = x.rescale(ws)
    e_lo = _exp_point_fast(xw.lo, ws)
    e_hi = _exp_point_fast(xw.hi, ws) if xw.hi != xw.lo else e_lo
    return TernaryBall(e_lo.lo, e_hi.hi, ws).rescale(x.scale)


def _log_point_fast(val_int: int, ws: int) -> TernaryBall:
    """
    Certified ln(val_int / 3^ws) via power-of-2 normalization + repeated integer
    isqrt reduction + atanh series (zero floats, handles 4,096+ trits in ~0.1s).
    """
    p = pow3(ws)
    num = val_int
    den = p
    k2 = 0
    while 2 * num > 3 * den:
        den <<= 1
        k2 += 1
    while 4 * num < 3 * den:
        num <<= 1
        k2 -= 1
    r = max(4, min(40, math.isqrt(ws) // 2 + 4))
    extra_trits = (r * 70) // 100 + 16
    ws2 = ws + extra_trits
    p2 = pow3(ws2)
    xb = TernaryBall(floor_div(num * p2, den), ceil_div(num * p2, den), ws2)
    for _ in range(r):
        xb = xb.sqrt()
    one = TernaryBall.from_int(1, ws2)
    y = (xb - one) / (xb + one)
    y2 = y * y
    term = 2 * y
    acc = term
    j = 1
    while True:
        term = term * y2
        add_t = term / (2 * j + 1)
        acc = acc + add_t
        if max(abs(add_t.lo), abs(add_t.hi)) <= 1:
            acc = TernaryBall(acc.lo - 2, acc.hi + 2, ws2)
            break
        j += 1
    res = (acc * (1 << r)).rescale(ws)
    if k2 != 0:
        res = res + k2 * native_ln2(ws)
    return res


def native_log(x: TernaryBall) -> TernaryBall:
    """Certified ln(x) for strictly positive TernaryBall x."""
    if x.lo == x.hi == pow3(x.scale):
        return TernaryBall.from_int(0,x.scale)
    if x.lo <= 0:
        raise ValueError("native_log requires strictly positive interval")
    ws = x.scale + 12
    xw = x.rescale(ws)
    l_lo = _log_point_fast(xw.lo, ws)
    l_hi = _log_point_fast(xw.hi, ws) if xw.hi != xw.lo else l_lo
    return TernaryBall(l_lo.lo, l_hi.hi, ws).rescale(x.scale)


def _sin_cos_point_fast(v: int, ws: int) -> Tuple[TernaryBall, TernaryBall]:
    """Certified (sin(v/3^ws), cos(v/3^ws)) via halving + double-angle identities."""
    r = max(4, min(40, math.isqrt(ws) // 2 + 4))
    p = pow3(ws)
    av = abs(v)
    k = 0
    limit = max(1, p >> r)
    while av > limit:
        av = (av + 1) >> 1
        k += 1
    extra_trits = (k * 130) // 100 + 18
    ws2 = ws + extra_trits
    mul = pow3(extra_trits)
    v2 = v * mul
    d = 1 << k
    u_ball = TernaryBall(floor_div(v2, d), ceil_div(v2, d), ws2)
    u2 = u_ball * u_ball
    s_acc = u_ball
    c_acc = TernaryBall.from_int(1, ws2)
    s_t = u_ball
    c_t = TernaryBall.from_int(1, ws2)
    j = 1
    while True:
        c_t = -(c_t * u2) / ((2 * j - 1) * (2 * j))
        s_t = -(s_t * u2) / ((2 * j) * (2 * j + 1))
        c_acc = c_acc + c_t
        s_acc = s_acc + s_t
        if max(abs(c_t.lo), abs(c_t.hi), abs(s_t.lo), abs(s_t.hi)) <= 1:
            s_acc = TernaryBall(s_acc.lo - 2, s_acc.hi + 2, ws2)
            c_acc = TernaryBall(c_acc.lo - 2, c_acc.hi + 2, ws2)
            break
        j += 1
    one2 = TernaryBall.from_int(1, ws2)
    for _ in range(k):
        s_new = 2 * s_acc * c_acc
        c_new = 2 * (c_acc * c_acc) - one2
        s_acc, c_acc = s_new, c_new
    return s_acc.rescale(ws), c_acc.rescale(ws)


def native_sin_cos(x: TernaryBall) -> Tuple[TernaryBall, TernaryBall]:
    """Certified (sin(x), cos(x)) via quadrant reduction + 1-Lipschitz enclosure."""
    if x.lo == x.hi == 0:
        return x, TernaryBall.from_int(1,x.scale)
    # Retain the requested absolute accuracy after quotient times pi/2.
    magnitude = max(abs(x.lo),abs(x.hi))
    ws = x.scale + 12 + max(0,_order(Fraction(magnitude))-x.scale+1)
    xw = x.rescale(ws)
    pi_b = native_pi(ws)
    half_pi = pi_b / 2
    hp_mid = half_pi.midpoint_int()
    x_mid = xw.midpoint_int()
    q = (x_mid + hp_mid // 2) // hp_mid if x_mid >= 0 else -((-x_mid + hp_mid // 2) // hp_mid)
    r = xw - q * half_pi
    r_mid = r.midpoint_int()
    rad = ceil_div(r.hi - r.lo, 2) + 1
    if abs(r_mid) > pi_b.hi:
        unit = TernaryBall(-pow3(x.scale), pow3(x.scale), x.scale)
        return unit, unit
    sr_pt, cr_pt = _sin_cos_point_fast(r_mid, ws)
    sr = TernaryBall(sr_pt.lo - rad, sr_pt.hi + rad, ws)
    cr = TernaryBall(cr_pt.lo - rad, cr_pt.hi + rad, ws)
    quad = q % 4
    if quad == 0:
        s, c = sr, cr
    elif quad == 1:
        s, c = cr, -sr
    elif quad == 2:
        s, c = -sr, -cr
    else:
        s, c = -cr, sr
    p = pow3(x.scale)
    s = s.rescale(x.scale)
    c = c.rescale(x.scale)
    s = TernaryBall(max(-p, s.lo), min(p, s.hi), x.scale)
    c = TernaryBall(max(-p, c.lo), min(p, c.hi), x.scale)
    return s, c


def native_sin(x: TernaryBall) -> TernaryBall:
    return native_sin_cos(x)[0]


def native_cos(x: TernaryBall) -> TernaryBall:
    return native_sin_cos(x)[1]


@dataclass(frozen=True)
class GaussianInt:
    """Exact Gaussian integer a + b*i in Z[i]."""
    re: int
    im: int = 0

    def __add__(self, other: "GaussianInt | int") -> "GaussianInt":
        if isinstance(other, int):
            return GaussianInt(self.re + other, self.im)
        return GaussianInt(self.re + other.re, self.im + other.im)

    def __radd__(self, other: int) -> "GaussianInt":
        return self.__add__(other)

    def __sub__(self, other: "GaussianInt | int") -> "GaussianInt":
        if isinstance(other, int):
            return GaussianInt(self.re - other, self.im)
        return GaussianInt(self.re - other.re, self.im - other.im)

    def __neg__(self) -> "GaussianInt":
        return GaussianInt(-self.re, -self.im)

    def __mul__(self, other: "GaussianInt | int") -> "GaussianInt":
        if isinstance(other, int):
            return GaussianInt(self.re * other, self.im * other)
        return GaussianInt(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def __rmul__(self, other: int) -> "GaussianInt":
        return self.__mul__(other)

    def conj(self) -> "GaussianInt":
        return GaussianInt(self.re, -self.im)

    def norm_sq(self) -> int:
        return self.re * self.re + self.im * self.im

    def mod(self, m: int) -> "GaussianInt":
        return GaussianInt(self.re % m, self.im % m)

    def pow_mod(self, exp: int, m: int) -> "GaussianInt":
        res = GaussianInt(1, 0)
        base = self.mod(m)
        e = exp
        while e > 0:
            if e & 1:
                res = (res * base).mod(m)
            e >>= 1
            if e > 0:
                base = (base * base).mod(m)
        return res

    def __str__(self) -> str:
        if self.im == 0:
            return str(self.re)
        if self.re == 0:
            if self.im == 1:
                return "i"
            if self.im == -1:
                return "-i"
            return f"{self.im}i"
        sign = "+" if self.im > 0 else "-"
        aim = abs(self.im)
        im_s = "i" if aim == 1 else f"{aim}i"
        return f"{self.re}{sign}{im_s}"


def bal3(v: int) -> int:
    """Exact balanced ternary residue modulo 3 in {-1, 0, +1}."""
    r = v % 3
    return -1 if r == 2 else r


def is_pure_3_5(n: int) -> bool:
    """Return True iff positive integer |n| = 3^a * 5^b (pure Z[i][1/3, 1/5] denominator)."""
    x = abs(n)
    if x == 0:
        return False
    while x % 3 == 0:
        x //= 3
    while x % 5 == 0:
        x //= 5
    return x == 1


@dataclass(frozen=True)
class GaussianRational:
    """
    Exact Gaussian rational a + b*i in Q(i) (Arithmetic V wave ring Z[i][1/3, 1/5]).
    Strictly Fraction-backed: zero floats, zero trig, zero sqrt, exact conservation.
    """
    re: Fraction
    im: Fraction = Fraction(0, 1)

    @classmethod
    def from_ints(cls, re: int, im: int = 0) -> "GaussianRational":
        return cls(Fraction(re, 1), Fraction(im, 1))

    @classmethod
    def from_gaussian_int(cls, z: GaussianInt) -> "GaussianRational":
        return cls(Fraction(z.re, 1), Fraction(z.im, 1))

    def __add__(self, o: "GaussianRational | int | Fraction") -> "GaussianRational":
        if isinstance(o, (int, Fraction)):
            return GaussianRational(self.re + o, self.im)
        return GaussianRational(self.re + o.re, self.im + o.im)

    def __radd__(self, o: "int | Fraction") -> "GaussianRational":
        return self.__add__(o)

    def __sub__(self, o: "GaussianRational | int | Fraction") -> "GaussianRational":
        if isinstance(o, (int, Fraction)):
            return GaussianRational(self.re - o, self.im)
        return GaussianRational(self.re - o.re, self.im - o.im)

    def __neg__(self) -> "GaussianRational":
        return GaussianRational(-self.re, -self.im)

    def __mul__(self, o: "GaussianRational | int | Fraction") -> "GaussianRational":
        if isinstance(o, (int, Fraction)):
            return GaussianRational(self.re * o, self.im * o)
        return GaussianRational(
            self.re * o.re - self.im * o.im,
            self.re * o.im + self.im * o.re,
        )

    def __rmul__(self, o: "int | Fraction") -> "GaussianRational":
        return self.__mul__(o)

    def conj(self) -> "GaussianRational":
        return GaussianRational(self.re, -self.im)

    def norm_sq(self) -> Fraction:
        return self.re * self.re + self.im * self.im

    def __truediv__(self, o: "GaussianRational | int | Fraction") -> "GaussianRational":
        if isinstance(o, (int, Fraction)):
            if o == 0:
                raise ZeroDivisionError("division by zero")
            return GaussianRational(self.re / o, self.im / o)
        denom = o.norm_sq()
        if denom == 0:
            raise ZeroDivisionError("division by zero GaussianRational")
        num = self * o.conj()
        return GaussianRational(num.re / denom, num.im / denom)

    def __pow__(self, n: int) -> "GaussianRational":
        if not isinstance(n, int):
            raise TypeError("GaussianRational ** requires integer exponent")
        if n == 0:
            return GQ_ONE
        if n < 0:
            return GQ_ONE / (self ** (-n))
        res = GQ_ONE
        base = self
        e = n
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e > 0:
                base = base * base
        return res

    def is_unitary(self) -> bool:
        return self.norm_sq() == 1

    def is_pure_3_5(self) -> bool:
        return is_pure_3_5(self.re.denominator) and is_pure_3_5(self.im.denominator)

    def to_gaussian_ball(self, scale: int = DEFAULT_SCALE) -> "GaussianBall":
        return GaussianBall(
            TernaryBall.from_fraction(self.re, 1, scale),
            TernaryBall.from_fraction(self.im, 1, scale),
        )

    def __str__(self) -> str:
        if self.im == 0:
            return str(self.re)
        if self.re == 0:
            return f"{self.im}i"
        sign = "+" if self.im > 0 else "-"
        return f"{self.re}{sign}{abs(self.im)}i"


GQ = GaussianRational
GQ_ZERO = GaussianRational(Fraction(0, 1), Fraction(0, 1))
GQ_ONE = GaussianRational(Fraction(1, 1), Fraction(0, 1))
GQ_I = GaussianRational(Fraction(0, 1), Fraction(1, 1))
# Exact non-closing Pythagorean unitary U345 = (3 - 4i) / 5 in Z[i][1/5] (|U345|^2 == 1)
U345 = GaussianRational(Fraction(3, 5), Fraction(-4, 5))
U345_CONJ = GaussianRational(Fraction(3, 5), Fraction(4, 5))


def w9_octave_gate(L: GaussianRational, R: GaussianRational) -> bool:
    """
    Exact Arithmetic V W9 opening gate (zero divisions, zero pi, zero floats):
      score = 9 + 18 * Re(conj(L)*R) / (|L|^2 + |R|^2) > 12
      <==> E_+ / W > 1/12 = pi * A_0
      <==> |L + R|^2 / (|L|^2 + |R|^2) > 4/3   (Pythagorean perfect fourth)
      <==> |L + R|^2 > 2 * |L - R|^2           (exact 2:1 octave!).
    """
    return (L + R).norm_sq() > 2 * (L - R).norm_sq()


@dataclass(frozen=True)
class GaussianBall:
    """Certified complex ball re + i*im over TernaryBall (zero floats)."""
    re: TernaryBall
    im: TernaryBall

    @classmethod
    def from_ints(cls, re: int, im: int = 0, scale: int = DEFAULT_SCALE) -> "GaussianBall":
        return cls(TernaryBall.from_int(re, scale), TernaryBall.from_int(im, scale))

    @classmethod
    def from_gaussian_int(cls, z: GaussianInt, scale: int = DEFAULT_SCALE) -> "GaussianBall":
        return cls.from_ints(z.re, z.im, scale)

    def __add__(self, other: "GaussianBall") -> "GaussianBall":
        return GaussianBall(self.re + other.re, self.im + other.im)

    def __sub__(self, other: "GaussianBall") -> "GaussianBall":
        return GaussianBall(self.re - other.re, self.im - other.im)

    def __neg__(self) -> "GaussianBall":
        return GaussianBall(-self.re, -self.im)

    def __mul__(self, other: "GaussianBall | TernaryBall | int") -> "GaussianBall":
        if isinstance(other, (int, TernaryBall)):
            return GaussianBall(self.re * other, self.im * other)
        return GaussianBall(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def conj(self) -> "GaussianBall":
        return GaussianBall(self.re, -self.im)

    def norm_sq(self) -> TernaryBall:
        return self.re * self.re + self.im * self.im

    def __truediv__(self, other: "GaussianBall | TernaryBall | int") -> "GaussianBall":
        if isinstance(other, (int, TernaryBall)):
            return GaussianBall(self.re / other, self.im / other)
        denom = other.norm_sq()
        num = self * other.conj()
        return GaussianBall(num.re / denom, num.im / denom)

    def __pow__(self, n: int) -> "GaussianBall":
        """Certified integer power via exponentiation by squaring (contains enclosure growth)."""
        if not isinstance(n, int):
            raise TypeError("GaussianBall ** requires integer exponent")
        scale = self.re.scale
        if n == 0:
            return GaussianBall.from_ints(1, 0, scale)
        if n < 0:
            return GaussianBall.from_ints(1, 0, scale) / (self ** (-n))
        res = GaussianBall.from_ints(1, 0, scale)
        base = self
        e = n
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e > 0:
                base = base * base
        return res


@dataclass(frozen=True)
class QuaternionBall:
    """
    Certified quaternion q = w + x*i + y*j + z*k over TernaryBall (zero floats).
    Supports noncommuting rotation histories with balanced-tree composition.
    """
    w: TernaryBall
    x: TernaryBall
    y: TernaryBall
    z: TernaryBall

    @classmethod
    def from_fractions(
        cls,
        w: "int | Fraction",
        x: "int | Fraction",
        y: "int | Fraction",
        z: "int | Fraction",
        scale: int = DEFAULT_SCALE,
    ) -> "QuaternionBall":
        return cls(
            TernaryBall.from_fraction(w, 1, scale),
            TernaryBall.from_fraction(x, 1, scale),
            TernaryBall.from_fraction(y, 1, scale),
            TernaryBall.from_fraction(z, 1, scale),
        )

    def __mul__(self, o: "QuaternionBall") -> "QuaternionBall":
        return QuaternionBall(
            self.w * o.w - self.x * o.x - self.y * o.y - self.z * o.z,
            self.w * o.x + self.x * o.w + self.y * o.z - self.z * o.y,
            self.w * o.y - self.x * o.z + self.y * o.w + self.z * o.x,
            self.w * o.z + self.x * o.y - self.y * o.x + self.z * o.w,
        )

    def conj(self) -> "QuaternionBall":
        return QuaternionBall(self.w, -self.x, -self.y, -self.z)

    def norm_sq(self) -> TernaryBall:
        return self.w * self.w + self.x * self.x + self.y * self.y + self.z * self.z

    def max_width_ulps(self) -> int:
        return max(self.w.width_ulps(), self.x.width_ulps(), self.y.width_ulps(), self.z.width_ulps())


def balanced_product(items: Sequence[object], op: Optional[Callable[[object, object], object]] = None) -> object:
    """Order-preserving balanced binary-tree reduction for associative operations."""
    if not items:
        raise ValueError("balanced_product requires a non-empty sequence")
    combine = (lambda a, b: a * b) if op is None else op
    cur = list(items)
    while len(cur) > 1:
        nxt = []
        n = len(cur)
        for i in range(0, n - 1, 2):
            nxt.append(combine(cur[i], cur[i + 1]))
        if n & 1:
            nxt.append(cur[-1])
        cur = nxt
    return cur[0]


def native_simpson(
    fn: Callable[[Fraction], TernaryBall],
    a: Fraction,
    b: Fraction,
    panels: int,
    scale: int = DEFAULT_SCALE,
) -> TernaryBall:
    """Pure-TernaryBall composite Simpson's rule over [a, b] (panels must be even)."""
    if panels <= 0 or (panels & 1):
        raise ValueError("native_simpson requires a positive even number of panels")
    h = (b - a) / panels
    acc = TernaryBall.from_int(0, scale)
    for k in range(panels + 1):
        xk = a + k * h
        w = 1 if (k == 0 or k == panels) else (4 if (k & 1) else 2)
        acc = acc + w * fn(xk).rescale(scale)
    return acc * TernaryBall.from_fraction(h, 3, scale)


def native_simpson_zones(
    fn: Callable[[Fraction], TernaryBall],
    zones: Sequence[Tuple[Fraction, Fraction, int]],
    scale: int = DEFAULT_SCALE,
) -> TernaryBall:
    """Multi-zone composite Simpson quadrature over contiguous rational intervals."""
    total = TernaryBall.from_int(0, scale)
    for a, b, n_pan in zones:
        total = total + native_simpson(fn, a, b, n_pan, scale)
    return total


class LinearRecurrence:
    """Exact integer linear recurrence a_{k+r} = sum_{j=0}^{r-1} coeff[j] * a_{k+r-1-j}."""

    def __init__(self, initial: Sequence[int], coeffs: Sequence[int]) -> None:
        if len(initial) != len(coeffs):
            raise ValueError("initial and coeffs must have equal length")
        self.coeffs = tuple(coeffs)
        self._seq = list(initial)

    def __getitem__(self, k: int) -> int:
        if k < 0:
            raise IndexError("Recurrence index must be >= 0")
        while len(self._seq) <= k:
            nxt = 0
            n = len(self._seq)
            for j, c in enumerate(self.coeffs):
                nxt += c * self._seq[n - 1 - j]
            self._seq.append(nxt)
        return self._seq[k]

    def prefix(self, n: int) -> List[int]:
        if n > 0:
            _ = self[n - 1]
        return self._seq[:n]


# Exact Run 79 cosine recurrence: c_0=1, c_1=1, c_{k+2} = 2 c_{k+1} - 9 c_k
COS_DELTA_SEQ = LinearRecurrence(initial=(1, 1), coeffs=(2, -9))


# =============================================================================
# LAYER 1: F_3[i], BASE-54 WHEEL, OCTAHEDRON, MOD-108 REGISTER, HEISENBERG & CLOCKS
# =============================================================================

@dataclass(frozen=True)
class F3i:
    """
    Strictly typed 9-element finite field F_3[i] (distinct from Base-54 wheel).
    Coordinates stored in balanced form {-1, 0, 1}.
    """
    x: int
    y: int = 0

    def __post_init__(self) -> None:
        def bal3(v: int) -> int:
            r = v % 3
            return -1 if r == 2 else r
        object.__setattr__(self, "x", bal3(self.x))
        object.__setattr__(self, "y", bal3(self.y))

    def __add__(self, other: "F3i") -> "F3i":
        return F3i(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "F3i") -> "F3i":
        return F3i(self.x - other.x, self.y - other.y)

    def __mul__(self, other: "F3i") -> "F3i":
        return F3i(self.x * other.x - self.y * other.y, self.x * other.y + self.y * other.x)

    def inv(self) -> "F3i":
        if self.x == 0 and self.y == 0:
            raise ZeroDivisionError("0 has no inverse in F_3[i]")
        norm = (self.x * self.x + self.y * self.y) % 3
        return F3i(self.x * norm, -self.y * norm)

    def __truediv__(self, other: "F3i") -> "F3i":
        return self * other.inv()

    def __pow__(self, n: int) -> "F3i":
        if n < 0:
            return self.inv() ** (-n)
        res = F3i(1, 0)
        base = self
        e = n
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e > 0:
                base = base * base
        return res


class Base54Wheel:
    """
    Exact cyclic group (Z/54Z)^x = <5> with 0..17 exponent indexing.
    Mirror pairs satisfy 5^{r+9} == -5^r (mod 54). Reverse step is *11 (5*11 == 1 mod 54).
    """
    MOD = 54
    ORDER = 18
    GEN = 5
    INV_GEN = 11
    POWERS: Tuple[int, ...] = tuple(pow(5, r, 54) for r in range(18))
    DLOG: Dict[int, int] = {pow(5, r, 54): r for r in range(18)}
    DLOG_MOD27: Dict[int, int] = {pow(5, r, 27): r for r in range(18)}

    @classmethod
    def residue(cls, r: int) -> int:
        return cls.POWERS[r % 18]

    @classmethod
    def index(cls, n: int) -> int:
        r = n % 54
        if r not in cls.DLOG:
            raise ValueError(f"{n} is not a unit modulo 54 (must be coprime to 6)")
        return cls.DLOG[r]

    @classmethod
    def index_mod27(cls, n: int) -> int:
        r = n % 27
        if r not in cls.DLOG_MOD27:
            raise ValueError(f"{n} is not coprime to 3")
        return cls.DLOG_MOD27[r]

    @classmethod
    def mirror(cls, r: int) -> int:
        return (r + 9) % 18

    @classmethod
    def lag_lift(cls, k: int) -> GaussianInt:
        """Gaussian integer lag L_k = c_k * i^{k-7} (mod 54), order 36 for k >= 2."""
        ck = COS_DELTA_SEQ[k] % 54
        phase_pow = (k - 7) % 4
        i_pows = (GaussianInt(1, 0), GaussianInt(0, 1), GaussianInt(-1, 0), GaussianInt(0, -1))
        return (i_pows[phase_pow] * ck).mod(54)

    @classmethod
    def centered_weight_fraction(cls, k: int) -> Fraction:
        """Exact centered residue of 11^k mod 54 divided by 25 (Section 4E / 4L)."""
        r = pow(11, k, 54)
        c = r - 54 if r > 27 else r
        return Fraction(c, 25)


# Canonical right-handed octant mapping for the 8-bit W8 face register
_OCTANTS: Tuple[Tuple[int, int, int], ...] = (
    (1, 1, 1), (-1, 1, 1), (-1, -1, 1), (1, -1, 1),
    (1, 1, -1), (-1, 1, -1), (-1, -1, -1), (1, -1, -1),
)
_OCT_TO_BIT: Dict[Tuple[int, int, int], int] = {pt: i for i, pt in enumerate(_OCTANTS)}


def _rot_pt(pt: Tuple[int, int, int], axis: int) -> Tuple[int, int, int]:
    x, y, z = pt
    if axis == 0:
        return (x, -z, y)
    if axis == 1:
        return (z, y, -x)
    if axis == 2:
        return (-y, x, z)
    raise ValueError(f"axis must be 0 (X), 1 (Y), or 2 (Z); got {axis}")


def _build_axis_rings() -> Tuple[Tuple[Tuple[int, ...], Tuple[int, ...]], ...]:
    all_axes = []
    for axis in (0, 1, 2):
        rings = []
        for coord in (1, -1):
            pts = [pt for pt in _OCTANTS if pt[axis] == coord]
            ring = [pts[0]]
            for _ in range(3):
                ring.append(_rot_pt(ring[-1], axis))
            rings.append(tuple(_OCT_TO_BIT[p] for p in ring))
        all_axes.append(tuple(rings))
    return tuple(all_axes)


_AXIS_RINGS = _build_axis_rings()


@dataclass(frozen=True)
class OctahedronTile:
    """
    8-bit settled face tile (W8) with exact octahedral rotations, invariants,
    switch costs, Gaussian scans, and half-unit swap actions.
    """
    byte: int

    def __post_init__(self) -> None:
        if not (0 <= self.byte <= 255):
            raise ValueError(f"W8 byte must be in 0..255, got {self.byte}")

    def bits(self) -> Tuple[int, ...]:
        return tuple((self.byte >> j) & 1 for j in range(8))

    def ring_signs(self) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
        """Return (r_ring, t_ring) with entries in {-1, +1}."""
        b = self.bits()
        r = tuple(1 if b[j] else -1 for j in range(4))
        t = tuple(1 if b[j + 4] else -1 for j in range(4))
        return r, t

    def trits(self) -> Tuple[int, int, int, int]:
        """Difference word T_j = s_j - s_{j+4} = (r_j - t_j)/2 in {-1, 0, 1}."""
        b = self.bits()
        return (b[0] - b[4], b[1] - b[5], b[2] - b[6], b[3] - b[7])

    @staticmethod
    def ring_invariants(s: Sequence[int]) -> Tuple[int, int, GaussianInt]:
        """Return (S, B, Q) from Eq. (2) for a 4-sign ring s in {-1, 1}^4."""
        S = sum(s)
        B = s[0] - s[1] + s[2] - s[3]
        Q = GaussianInt((s[0] - s[2]) // 2, (s[3] - s[1]) // 2)
        return S, B, Q

    @staticmethod
    def switch_cost_27(s: Sequence[int]) -> int:
        """Exact integer 27 * C(s) = 43 - 4S - 10B - 64 Re(Q) + 96 Im(Q)."""
        S, B, Q = OctahedronTile.ring_invariants(s)
        return 43 - 4 * S - 10 * B - 64 * Q.re + 96 * Q.im

    def gaussian_scan(self) -> GaussianInt:
        """Z(a) = Q(r) - Q(t) = (a_0 - a_2) + i*(a_3 - a_1)."""
        a = self.trits()
        return GaussianInt(a[0] - a[2], a[3] - a[1])

    def rot(self, axis: int, turns: int = 1) -> "OctahedronTile":
        """Apply `turns` positive quarter-turns about axis (0=X, 1=Y, 2=Z)."""
        t = turns % 4
        if t == 0:
            return self
        out = 0
        for b in range(8):
            if (self.byte >> b) & 1:
                pt = _OCTANTS[b]
                for _ in range(t):
                    pt = _rot_pt(pt, axis)
                out |= 1 << _OCT_TO_BIT[pt]
        return OctahedronTile(out)

    def quarter_turn_action_twice(self, axis: int, offset: int) -> int:
        """Exact integer 2 * A_ex for ONE positive quarter-turn at `offset` mod 4 (Section 4N)."""
        off = offset % 4
        total = 0
        for ring in _AXIS_RINGS[axis]:
            vals = [(self.byte >> ring[(off + j) % 4]) & 1 for j in range(4)]
            moving = vals[3]
            for j in (2, 1, 0):
                if vals[j] != moving:
                    total += 1
        return total

    def command_action_twice(self, axis: int, cmd: int, offset: int) -> Tuple[int, "OctahedronTile"]:
        """Execute `cmd` mod 4 serial quarter turns; return (2 * A_ex, new_tile)."""
        total = 0
        cur = self
        for _ in range(cmd % 4):
            total += cur.quarter_turn_action_twice(axis, offset)
            cur = cur.rot(axis, 1)
        return total, cur

    def orbit(self) -> List[int]:
        """Return sorted list of all byte states reachable by octahedral rotations."""
        seen = {self.byte}
        stack = [self]
        while stack:
            cur = stack.pop()
            for ax in (0, 1, 2):
                nxt = cur.rot(ax, 1)
                if nxt.byte not in seen:
                    seen.add(nxt.byte)
                    stack.append(nxt)
        return sorted(seen)

    def j_activity(self, axis: int) -> int:
        """
        Exact squared ring-difference product J_ax(s) across the two 4-face rings
        perpendicular to `axis` (0=X, 1=Y, 2=Z). On orbit(67), every tile has
        exactly two active axes (J = 32) and one dark axis (J = 0).
        """
        r0, r1 = _AXIS_RINGS[axis]
        def _l2(ring: Tuple[int, ...]) -> int:
            y = [1 if ((self.byte >> i) & 1) else -1 for i in ring]
            return (y[0] - y[2]) ** 2 + (y[1] - y[3]) ** 2
        return _l2(r0) * _l2(r1)

    def active_axes(self) -> Tuple[int, ...]:
        """Return sorted tuple of axes with J_ax(s) > 0."""
        return tuple(ax for ax in (0, 1, 2) if self.j_activity(ax) > 0)

    def pythagorean_unitary(self) -> GaussianRational:
        """
        Exact octahedral Blaschke/Cayley unitary u(s) = Z(s) / conj(Z(s)) = Z(s)^2 / |Z(s)|^2.
        Across all 24 orientations of orbit(67), |Z(s)|^2 in {1, 5}, so u(s) lies
        strictly in Z[i][1/5] with |u(s)|^2 == 1 identically.
        """
        z = self.gaussian_scan()
        n2 = z.norm_sq()
        if n2 == 0:
            raise ValueError(f"Tile byte {self.byte} has zero Gaussian scan Z(s)=0")
        z2 = z * z
        return GaussianRational(Fraction(z2.re, n2), Fraction(z2.im, n2))


class WorkRegister:
    """
    Exact Eq. (4) integer work record, Eq. (7) lossless trit-word encoder/decoder,
    and Eq. (C2) mod-108 CRT register stepping.
    """

    @staticmethod
    def work_integer(word: Sequence[int]) -> int:
        """Eq. (4): A_n = sum_{j=0}^{n-1} 3^j * m_j * c_{n-1-j}."""
        n = len(word)
        total = 0
        p3 = 1
        for j, m in enumerate(word):
            if m not in (-1, 0, 1):
                raise ValueError(f"Invalid trit {m} at index {j}")
            total += p3 * m * COS_DELTA_SEQ[n - 1 - j]
            p3 *= 3
        return total

    @staticmethod
    def phase_omega(A: int) -> GaussianInt:
        """Eq. (6): omega = i^A in {1, i, -1, -i}."""
        table = (GaussianInt(1, 0), GaussianInt(0, 1), GaussianInt(-1, 0), GaussianInt(0, -1))
        return table[A % 4]

    @staticmethod
    def encode_trits(word: Sequence[int]) -> Tuple[int, GaussianInt]:
        """Eq. (7): injective map (m_0,...,m_{n-1}) -> (A_n mod 3^{n-1}, i^{A_n})."""
        n = len(word)
        if n == 0:
            return (0, GaussianInt(1, 0))
        A = WorkRegister.work_integer(word)
        return (A % pow3(n - 1), WorkRegister.phase_omega(A))

    @staticmethod
    def decode_trits(residue_mod_3n1: int, omega: GaussianInt, n: int) -> Tuple[int, ...]:
        """Exact inverse of Eq. (7) recovering all n balanced trits from (A_n mod 3^{n-1}, i^{A_n})."""
        if n == 0:
            return ()
        omega_map = {
            GaussianInt(1, 0): 0,
            GaussianInt(0, 1): 1,
            GaussianInt(-1, 0): 2,
            GaussianInt(0, -1): 3,
        }
        if omega not in omega_map:
            raise ValueError(f"Invalid quarter-turn phase omega={omega}")
        target_mod4 = omega_map[omega]

        rem = residue_mod_3n1 % pow3(n - 1)
        trits: List[int] = []
        for j in range(n - 1):
            ck_mod3 = COS_DELTA_SEQ[n - 1 - j] % 3
            mj_mod3 = (rem * ck_mod3) % 3
            mj = -1 if mj_mod3 == 2 else mj_mod3
            trits.append(mj)
            modulus = pow3(n - 1 - j)
            diff = (rem - mj * COS_DELTA_SEQ[n - 1 - j]) % modulus
            assert diff % 3 == 0
            rem = diff // 3

        partial_mod4 = sum((1 if j % 2 == 0 else -1) * trits[j] for j in range(n - 1)) % 4
        sign_last = 1 if (n - 1) % 2 == 0 else -1
        for cand in (-1, 0, 1):
            if (partial_mod4 + sign_last * cand) % 4 == target_mod4:
                trits.append(cand)
                return tuple(trits)
        raise ValueError("Inconsistent (residue, omega) pair — no valid last trit exists")

    @staticmethod
    def step_mod108(B: int, e: int, m: int) -> Tuple[int, int]:
        """Eq. (C2): B' = 65*B - 27*(-1)^e * m (mod 108), e' = 1 - e."""
        if m not in (-1, 0, 1):
            raise ValueError(f"Invalid trit m={m}")
        sgn = 1 if (e % 2 == 0) else -1
        Bp = (65 * B - 27 * sgn * m) % 108
        return Bp, 1 - (e % 2)


_RING3K_CACHE: Dict[int, "Ring3kRegister"] = {}


@dataclass(frozen=True)
class Ring3kRegister:
    """
    Arithmetic V 3-adic CRT Register Tower (Gear k >= 2):
      Ring Z / 3^k Z = U_{2*3^{k-1}} (active wheel)  U  I_{3^{k-1}} (closure ideal 3Z/3^k Z),
      CRT modulus N_k = 4 * 3^k, universal exact inverse = 5:
        B' = alpha_k * B + beta_k * (-1)^e * m + gamma_k * c  (mod 4 * 3^k),
        B  = 5 * (B' - beta_k * (-1)^e * m - gamma_k * c)     (mod 4 * 3^k).
    Canonical SAM gears:
      - Gear 3: M=27,  N=108 = 4*27,  (alpha,beta,gamma)=( 65,  81,  28), |I|= 9 (2 trits: compressed scan)
      - Gear 4: M=81,  N=324 = 18^2,  (alpha,beta,gamma)=( 65,  81, 244), |I|=27 (3 trits: scan + sym x)
      - Gear 5: M=243, N=972 = 12*81, (alpha,beta,gamma)=(389, 729, 244), |I|=81 (4 trits: LOSSLESS W8 word)
    Strictly tower-compatible: Gear 5 mod 324 == Gear 4, Gear 4 mod 108 == Gear 3!
    """
    gear_k: int
    M: int
    N: int
    alpha: int
    beta: int
    gamma: int
    ideal_size: int
    unit_size: int

    @classmethod
    def gear(cls, k: int) -> "Ring3kRegister":
        if k < 2:
            raise ValueError("Ring3kRegister requires gear k >= 2")
        cached = _RING3K_CACHE.get(k)
        if cached is not None:
            return cached
        M = pow3(k)
        N = 4 * M
        inv5 = pow(5, -1, M)
        # Solve alpha == inv5 (mod M) and alpha == 1 (mod 4)
        # Since M is odd, inv5 + r*M hits 1 (mod 4) for unique r in {0,1,2,3}
        alpha = inv5
        while alpha % 4 != 1:
            alpha += M
        beta = M if (k % 2 == 0) else (3 * M)
        gamma = (3 * M + 1) if (k % 2 == 0) else (M + 1)
        assert (5 * alpha) % N == 1
        assert beta % M == 0 and beta % 4 == 1
        assert gamma % M == 1 and gamma % 4 == 0
        reg = cls(
            gear_k=k, M=M, N=N, alpha=alpha, beta=beta, gamma=gamma,
            ideal_size=M // 3, unit_size=2 * (M // 3),
        )
        _RING3K_CACHE[k] = reg
        return reg

    def step(self, B: int, e: int, m: int, c_ideal: int = 0) -> Tuple[int, int]:
        """Execute one lossless Ring-3^k / Mod-(4*3^k) CRT register update."""
        if m not in (-1, 0, 1):
            raise ValueError(f"Invalid trit m={m}")
        if c_ideal % 3 != 0:
            raise ValueError(f"c_ideal={c_ideal} must lie in closure ideal 3Z/{self.M}Z")
        c_mod = c_ideal % self.M
        sgn = 1 if (e & 1) == 0 else -1
        Bp = (self.alpha * B + self.beta * sgn * m + self.gamma * c_mod) % self.N
        return Bp, 1 - (e & 1)

    def invert(self, Bp: int, ep: int, m: int, c_ideal: int = 0) -> Tuple[int, int]:
        """Exact lossless inverse using the universal inverse multiplier 5."""
        e = 1 - (ep & 1)
        sgn = 1 if e == 0 else -1
        c_mod = c_ideal % self.M
        B = (5 * (Bp - self.beta * sgn * m - self.gamma * c_mod)) % self.N
        return B, e

    def project_down(self, B: int, target_k: int) -> int:
        """Exact tower homomorphism projecting Gear k register B onto Gear target_k <= k."""
        if target_k < 2 or target_k > self.gear_k:
            raise ValueError(f"target_k={target_k} must satisfy 2 <= target_k <= {self.gear_k}")
        return B % (4 * pow3(target_k))

    def decode_ideal_trits(self, c_ideal: int) -> Tuple[int, ...]:
        """Decode c in I_{3^{k-1}} = 3Z/3^k Z into (k-1) balanced trits (t0, t1, ...)."""
        if c_ideal % 3 != 0:
            raise ValueError(f"c_ideal={c_ideal} must be divisible by 3")
        q = (c_ideal // 3) % self.ideal_size
        out: List[int] = []
        for _ in range(self.gear_k - 1):
            t = bal3(q)
            out.append(t)
            q = (q - t) // 3
        return tuple(out)

    def encode_w8_feedback(self, a_word: Sequence[int], z_partner: GaussianInt) -> int:
        """
        Tower-compatible above-floor W8 -> below-floor I_{3^{k-1}} encoder:
          - Gear 3 (I_9):  (H, J) mod 3                    [2-trit compressed scan]
          - Gear 4 (I_27): (H, J, a0+a2) mod 3             [3-trit partial]
          - Gear 5+ (I_81): (H, J, a0+a2, a1+a3) mod 3     [4-trit LOSSLESS W8 word!]
        Guarantees encode(Gear 5) % 81 == encode(Gear 4) and encode(Gear 4) % 27 == encode(Gear 3).
        """
        Za = GaussianInt(a_word[0] - a_word[2], a_word[3] - a_word[1])
        prod = Za.conj() * z_partner
        t0 = bal3(prod.re)
        if self.gear_k == 2:
            return (3 * t0) % 9
        t1 = bal3(prod.im)
        if self.gear_k == 3:
            return (3 * t0 + 9 * t1) % 27
        t2 = bal3(a_word[0] + a_word[2])
        if self.gear_k == 4:
            return (3 * t0 + 9 * t1 + 27 * t2) % 81
        t3 = bal3(a_word[1] + a_word[3])
        return (3 * t0 + 9 * t1 + 27 * t2 + 81 * t3) % self.M

    @staticmethod
    def recover_w8_4trit(c_81: int, z_partner: GaussianInt) -> Tuple[int, int, int, int]:
        """Exact lossless inverse of Gear-5 encoding: recover all 4 balanced trits of W8."""
        reg5 = Ring3kRegister.gear(5)
        t0, t1, t2, t3 = reg5.decode_ideal_trits(c_81)
        zv_n2 = z_partner.norm_sq() % 3
        if zv_n2 not in (1, 2):
            raise ValueError("Partner Z_v must have norm coprime to 3 (all 24 orbit(67) tiles satisfy this)")
        cZa = GaussianInt(t0, t1) * z_partner.conj() * zv_n2
        dx = bal3(cZa.re)
        dy = bal3(-cZa.im)
        sx, sy = t2, t3
        return (bal3(-(sx + dx)), bal3(-(sy - dy)), bal3(-(sx - dx)), bal3(-(sy + dy)))


class Ring3kBond:
    """
    Exact 2-tile (W9_L + W9_R = Theta_18) bidirectional bond stepper across the
    Arithmetic V Gear tower (Gears 3, 4, 5), defaulting to canonical `PROJ3`
    tower-compatible steering (exact G5 -> G4 -> G3 projection on W8 turns while
    carrying lossless 4-trit I_81 closure history at Gear 5!).
    """

    def __init__(self, gear_k: int = 5, steer_mode: str = "PROJ3", active_j: bool = True) -> None:
        if gear_k < 3:
            raise ValueError("Ring3kBond requires gear_k >= 3")
        if steer_mode not in ("PROJ3", "FULL4"):
            raise ValueError("steer_mode must be 'PROJ3' or 'FULL4'")
        self.gear_k = gear_k
        self.reg = Ring3kRegister.gear(gear_k)
        self.steer_mode = steer_mode
        self.active_j = active_j

    def step(
        self,
        sL: int,
        BL: int,
        eL: int,
        sR: int,
        BR: int,
        eR: int,
    ) -> Dict[str, object]:
        """Execute one bidirectional bond contact and return updated state + exact action."""
        tL = OctahedronTile(sL)
        tR = OctahedronTile(sR)
        wL = tL.trits()
        wR = tR.trits()
        mL = wL[BL & 3]
        mR = wR[BR & 3]
        zL = tL.gaussian_scan()
        zR = tR.gaussian_scan()

        # Below -> Above closure in I_{3^{k-1}} (non-trivial for opposite lanes E + O)
        ca = (BL + BR) % self.reg.M if ((BL + BR) % 3 == 0) else 0
        trits_ca = self.reg.decode_ideal_trits(ca)
        t0 = trits_ca[0]
        t1 = trits_ca[1]
        t2 = trits_ca[2] if len(trits_ca) >= 3 else 0
        t3 = trits_ca[3] if len(trits_ca) >= 4 else 0

        # Above -> Below feedback into Gear k ideal
        cL = self.reg.encode_w8_feedback(wL, zR)
        cR = self.reg.encode_w8_feedback(wR, zL)
        BLp, eLp = self.reg.step(BL, eL, mL, cL)
        BRp, eRp = self.reg.step(BR, eR, mR, cR)

        if self.steer_mode == "FULL4":
            cmdL = (BLp + t0 + t3) & 3
            cmdR = (BRp - t0 - t3) & 3
            axL = (1 + mL + t1 + t2) % 3
            axR = (1 + mR - t1 - t2) % 3
        else:
            cmdL = (BLp + t0) & 3
            cmdR = (BRp - t0) & 3
            axL = (1 + mL + t1) % 3
            axR = (1 + mR - t1) % 3

        if self.active_j:
            if tL.j_activity(axL) == 0:
                axL = tL.active_axes()[BL & 1]
            if tR.j_activity(axR) == 0:
                axR = tR.active_axes()[BR & 1]

        a2L, ntL = tL.command_action_twice(axL, cmdL, 0)
        a2R, ntR = tR.command_action_twice(axR, cmdR, 0)
        return {
            "sL": ntL.byte, "BL": BLp, "eL": eLp,
            "sR": ntR.byte, "BR": BRp, "eR": eRp,
            "write_L": ntL.byte != sL, "write_R": ntR.byte != sR,
            "a2L": a2L, "a2R": a2R, "c_arith": ca,
            "cL": cL, "cR": cR, "J_bond": (zL.conj() * zR).im,
        }

    def trace_orbit(
        self,
        sL: int,
        BL: int,
        eL: int,
        sR: int,
        BR: int,
        eR: int,
        max_steps: int = 3000,
    ) -> Optional[Dict[str, object]]:
        """Trace a 2-tile bond until exact closure (returns None if period > max_steps)."""
        seen: Dict[Tuple[int, int, int, int, int, int], int] = {}
        traj: List[Dict[str, object]] = []
        for step_idx in range(max_steps):
            st = (sL, BL, eL, sR, BR, eR)
            if st in seen:
                start = seen[st]
                cyc = traj[start:step_idx]
                return {
                    "transient": start,
                    "period": step_idx - start,
                    "writes_L": sum(1 for r in cyc if r["write_L"]),
                    "writes_R": sum(1 for r in cyc if r["write_R"]),
                    "tile_pair_L": sorted({r["prev_sL"] for r in cyc}),
                    "tile_pair_R": sorted({r["prev_sR"] for r in cyc}),
                    "distinct_uL": len({r["prev_BL"] % self.reg.M for r in cyc}),
                    "distinct_uR": len({r["prev_BR"] % self.reg.M for r in cyc}),
                    "distinct_c_arith": len({r["c_arith"] for r in cyc}),
                    "total_action_twice": sum(r["a2L"] + r["a2R"] for r in cyc),
                    "step_action_twice_set": sorted({r["a2L"] + r["a2R"] for r in cyc}),
                }
            seen[st] = step_idx
            res = self.step(sL, BL, eL, sR, BR, eR)
            res["prev_sL"], res["prev_sR"] = sL, sR
            res["prev_BL"], res["prev_BR"] = BL, BR
            traj.append(res)
            sL, BL, eL = res["sL"], res["BL"], res["eL"]
            sR, BR, eR = res["sR"], res["BR"], res["eR"]
        return None


@dataclass(frozen=True)
class HeisenbergGate:
    """
    Exact mod-4 Heisenberg gate H(a, b, c) = K^c R^a D^b acting on C (+) C^8.
    Multiplication law (Section 4): H(a,b,c) H(u,v,w) = H(a+u, b+v, c+w+b*u) (mod 4).
    """
    a: int
    b: int
    c: int = 0

    def __post_init__(self) -> None:
        object.__setattr__(self, "a", self.a % 4)
        object.__setattr__(self, "b", self.b % 4)
        object.__setattr__(self, "c", self.c % 4)

    def __mul__(self, other: "HeisenbergGate") -> "HeisenbergGate":
        return HeisenbergGate(
            self.a + other.a,
            self.b + other.b,
            self.c + other.c + self.b * other.a,
        )

    def __pow__(self, n: int) -> "HeisenbergGate":
        if n < 0:
            inv = HeisenbergGate(-self.a, -self.b, -self.c + self.a * self.b)
            return inv ** (-n)
        res = HeisenbergGate(0, 0, 0)
        base = self
        e = n
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e > 0:
                base = base * base
        return res

    def apply_9d(self, vec: Sequence[GaussianInt]) -> Tuple[GaussianInt, ...]:
        """
        Act on 9D state (scalar, ring0[0..3], ring1[0..3]) with right factor first:
        D |j> = i^j |j>, R |j> = |j+1 mod 4>, K = diag(1, i I_8).
        """
        if len(vec) != 9:
            raise ValueError("9D vector required")
        i_pows = (GaussianInt(1, 0), GaussianInt(0, 1), GaussianInt(-1, 0), GaussianInt(0, -1))
        scalar = vec[0]
        rings = [list(vec[1:5]), list(vec[5:9])]
        for r in rings:
            for j in range(4):
                r[j] = r[j] * i_pows[(j * self.b) % 4]
        for idx in range(2):
            old = rings[idx]
            rings[idx] = [old[(k - self.a) % 4] for k in range(4)]
        kc = i_pows[self.c]
        for r in rings:
            for j in range(4):
                r[j] = r[j] * kc
        return (scalar, *rings[0], *rings[1])


@dataclass(frozen=True)
class ConjugateAccount:
    """
    Exact QP093A conjugate partition account (p, g) from Sections 4I, 4K, 4N.
    All quantities are exact rational Fractions (and certified TernaryBall for delays).
    """
    p: int
    g: int

    def __post_init__(self) -> None:
        if self.p <= 0 or self.g < 0:
            raise ValueError("Require p > 0 and g >= 0")

    @property
    def P(self) -> int:
        return self.p * (12 ** self.g)

    @property
    def Q(self) -> Fraction:
        return Fraction(self.p, 12 ** self.g)

    @property
    def M_minus(self) -> Fraction:
        return Fraction(5 * self.P, 4)

    @property
    def M_plus(self) -> Fraction:
        return Fraction(6 * self.P, 4)

    @property
    def M_obs_minus(self) -> Fraction:
        return self.M_minus + Fraction(5 * self.p * self.p, 48)

    @property
    def M_obs_plus(self) -> Fraction:
        return self.M_plus - Fraction(6 * self.p * self.p, 48)

    @property
    def G(self) -> Fraction:
        return Fraction(self.p * (12 ** (self.g + 1) - 11 * self.p), 48)

    @property
    def R_g(self) -> Fraction:
        return Fraction(1, 11) - self.Q / 12

    def advance_depth(self) -> "ConjugateAccount":
        return ConjugateAccount(self.p, self.g + 1)

    def swap_delay(self, action_twice: int, scale: int = DEFAULT_SCALE) -> TernaryBall:
        """Certified delay delta_t = pi * A_ex / (2*P) = pi * (2*A_ex) / (4*P)."""
        return (native_pi(scale) * action_twice) / (4 * self.P)

    def residual_delay(self, H: int, scale: int = DEFAULT_SCALE) -> TernaryBall:
        """Certified Section 4O scale-step residual Delta_t = 11*pi*H / (24*P)."""
        return (native_pi(scale) * (11 * H)) / (24 * self.P)

    def grant_probability(
        self,
        H: int,
        g_f: TernaryBall,
        detuning: Optional[TernaryBall] = None,
        p_adm: Optional[TernaryBall] = None,
        scale: int = DEFAULT_SCALE,
    ) -> TernaryBall:
        """Certified Section 4Q funded transfer grant probability (hbar=1)."""
        T = self.residual_delay(H, scale)
        gf = g_f.rescale(scale)
        dg = TernaryBall.from_int(0, scale) if detuning is None else detuning.rescale(scale)
        padm = TernaryBall.from_int(1, scale) if p_adm is None else p_adm.rescale(scale)
        omega_sq = gf * gf + (dg * dg) / 4
        omega = omega_sq.sqrt()
        s = native_sin(omega * T)
        return padm * (gf * gf / omega_sq) * (s * s)


@dataclass(frozen=True)
class ReceiverState:
    """Complete discrete mechanical receiver state (Section 4J / 4O)."""
    tile: OctahedronTile
    B: int
    e: int
    k: int = 0
    account: Optional[ConjugateAccount] = None

    def step(self) -> Tuple["ReceiverState", int, int]:
        """
        Execute one mechanical contact (Section 4J / 4O):
          m = T_{B mod 4}, B' = 65 B - 27(-1)^e m (mod 108),
          axis = 1 + m, cmd = B' mod 4, offset c = (k - B) mod 4.
        Returns (next_state, action_twice, m).
        """
        T = self.tile.trits()
        m = T[self.B % 4]
        Bp, ep = WorkRegister.step_mod108(self.B, self.e, m)
        axis = 1 + m
        cmd = Bp % 4
        offset = (self.k - self.B) % 4
        action_twice, next_tile = self.tile.command_action_twice(axis, cmd, offset)
        nxt = ReceiverState(next_tile, Bp, ep, (self.k + 1) % 36, self.account)
        return nxt, action_twice, m


class ReciprocalClock:
    """
    Pure-native reciprocal receiver algebra (C4)-(C8) and certified TernaryBall
    first-order & event-level clock simulation (zero floats).
    """

    @staticmethod
    def gaussian_product(a: Sequence[int], b: Sequence[int]) -> GaussianInt:
        """Eq. (C4): conj(Z(a)) * Z(b) = H + i*J."""
        Za = GaussianInt(a[0] - a[2], a[3] - a[1])
        Zb = GaussianInt(b[0] - b[2], b[3] - b[1])
        return Za.conj() * Zb

    @staticmethod
    def four_bearing_sum(a: Sequence[int], b: Sequence[int]) -> int:
        """Exact numerator of Eq. (C5): sum_{j=0}^3 (a_{j+1}*b_j - b_{j+1}*a_j)."""
        return sum(a[(j + 1) % 4] * b[j] - b[(j + 1) % 4] * a[j] for j in range(4))

    @staticmethod
    def D_values(a: Sequence[int], b: Sequence[int]) -> Tuple[Fraction, Fraction, Fraction, Fraction]:
        """Eq. (C7) vertex values D_0..D_3 = (J, H, -J, -H) / 4."""
        prod = ReciprocalClock.gaussian_product(a, b)
        H, J = prod.re, prod.im
        return (Fraction(J, 4), Fraction(H, 4), Fraction(-J, 4), Fraction(-H, 4))

    @staticmethod
    def D_interp(D_vals: Sequence[Fraction], z: TernaryBall) -> TernaryBall:
        """Piecewise-linear interpolation D(z) on [0, 4) mod 4 over TernaryBall."""
        p = pow3(z.scale)
        j = floor_div(z.lo, p)
        if floor_div(z.hi, p) != j:
            j2 = floor_div(z.hi, p)
            b1 = ReciprocalClock.D_interp(D_vals, TernaryBall(z.lo, (j + 1) * p - 1, z.scale))
            b2 = ReciprocalClock.D_interp(D_vals, TernaryBall(j2 * p, z.hi, z.scale))
            return b1.hull(b2)
        lam = z - j
        d0 = TernaryBall.from_fraction(D_vals[j % 4], 1, z.scale)
        d1 = TernaryBall.from_fraction(D_vals[(j + 1) % 4], 1, z.scale)
        return (TernaryBall.from_int(1, z.scale) - lam) * d0 + lam * d1

    @staticmethod
    def exact_equilibrium(a: Sequence[int], b: Sequence[int], sigma: int, beta: Fraction) -> List[Tuple[Fraction, str]]:
        """
        Find all exact rational first-order equilibria sigma*D(z) = beta on [0, 4)
        and classify each as 'attracting' (descending) or 'repelling' (ascending).
        """
        D_vals = ReciprocalClock.D_values(a, b)
        eqs: List[Tuple[Fraction, str]] = []
        for j in range(4):
            y0 = sigma * D_vals[j] - beta
            y1 = sigma * D_vals[(j + 1) % 4] - beta
            if y0 == 0 and y1 != 0:
                kind = "attracting" if y1 < 0 else "repelling"
                eqs.append((Fraction(j, 1), kind))
            elif (y0 > 0 and y1 < 0) or (y0 < 0 and y1 > 0):
                lam = y0 / (y0 - y1)
                kind = "attracting" if y0 > y1 else "repelling"
                eqs.append((Fraction(j, 1) + lam, kind))
        return eqs

    @staticmethod
    def simulate_pair_exact_events(
        a: Sequence[int],
        b: Sequence[int],
        eps: Fraction,
        delta: Fraction,
        sigma: int,
        z0: Fraction,
        n_x_ops: int,
        scale: int = DEFAULT_SCALE,
    ) -> TernaryBall:
        """
        Pure-native event-driven paired clock simulation of (C1) & (C6) using TernaryBall
        with zero IEEE-754 floats! Advances through `n_x_ops` exact integer X crossings,
        returning the certified relative offset z = u_Y - u_X at the end.
        """
        one = TernaryBall.from_int(1, scale)
        v_table: Dict[Tuple[int, int], Tuple[TernaryBall, TernaryBall]] = {}
        for jx in range(4):
            fx, qx = a[jx], a[(jx + 1) % 4]
            for jy in range(4):
                fy, qy = b[jy], b[(jy + 1) % 4]
                Ax = 2 * eps + sigma * eps * qx * fy
                Ay = 2 * eps + delta + sigma * eps * qy * fx
                vx = (one - TernaryBall.from_fraction(Ax, 1, scale)).sqrt()
                vy = (one - TernaryBall.from_fraction(Ay, 1, scale)).sqrt()
                v_table[(jx, jy)] = (vx, vy)

        nx = 0
        p = pow3(scale)
        z0_ball = TernaryBall.from_fraction(z0, 1, scale)
        ny = floor_div(z0_ball.lo, p)
        px = TernaryBall.from_int(0, scale)
        py = z0_ball - ny

        while nx < n_x_ops:
            vx, vy = v_table[(nx % 4, ny % 4)]
            dt_x = (one - px) / vx
            dt_y = (one - py) / vy
            if dt_x.strictly_less(dt_y):
                py = py + vy * dt_x
                px = TernaryBall.from_int(0, scale)
                nx += 1
            elif dt_y.strictly_less(dt_x):
                px = px + vx * dt_y
                py = TernaryBall.from_int(0, scale)
                ny += 1
            else:
                if dt_x.midpoint_int() <= dt_y.midpoint_int():
                    py = py + vy * dt_x
                    px = TernaryBall.from_int(0, scale)
                    nx += 1
                else:
                    px = px + vx * dt_y
                    py = TernaryBall.from_int(0, scale)
                    ny += 1

        return (ny - nx) + (py - px)


# =============================================================================
# LAYER 2: PAIRED-PRIME ARITHMETIC, DILATION ALU, OVERLAP & BINARY HISTORY
# =============================================================================

def sieve_primes(limit: int) -> List[int]:
    """Exact sieve of Eratosthenes returning all primes <= limit."""
    if limit < 2:
        return []
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if is_p[i]:
            is_p[i * i : limit + 1 : i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i in range(2, limit + 1) if is_p[i]]


def sieve_mobius_omega(limit: int) -> Tuple[List[int], List[int]]:
    """Return (mu, omega) lists indexed 0..limit."""
    mu = [0] * (limit + 1)
    omega = [0] * (limit + 1)
    spf = list(range(limit + 1))
    for i in range(2, math.isqrt(limit) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    mu[1] = 1
    for n in range(2, limit + 1):
        p = spf[n]
        m = n // p
        if m % p == 0:
            mu[n] = 0
        else:
            mu[n] = -mu[m]
            omega[n] = omega[m] + 1
    return mu, omega


def build_block_pairing(primes_ge5: Sequence[int], pattern: Sequence[Tuple[int, int]]) -> List[Tuple[int, int]]:
    """Build a prime pairing from 1-based block positions, e.g. [(1,2)] or [(1,3),(2,4)]."""
    B = max(max(a, b) for a, b in pattern)
    pairs: List[Tuple[int, int]] = []
    for start in range(0, len(primes_ge5), B):
        block = primes_ge5[start : start + B]
        if len(block) == B:
            for a, b in pattern:
                pairs.append((block[a - 1], block[b - 1]))
        else:
            for k in range(0, len(block) - 1, 2):
                pairs.append((block[k], block[k + 1]))
            if len(block) % 2 == 1:
                pairs.append((block[-1], primes_ge5[-1] + 1000))
    return pairs


class PairedPrimeEngine:
    """
    Exact native prime-pairing engine (Sections 5-14):
      - Reversible trit-word integers T_P and quarter phase z(n) with z(n)^2 = mu(n)
      - Exact Dirichlet convolution transfers f_P = mu * h and mu = f_P * g
      - Dilation operator D_p, paired step V_{j+1} = V_j - (D_p + D_q)V_j
      - Exact partner-switch operator (D_a - D_d)(D_c - D_b)U (Eq. 22)
      - Exact Fraction and TernaryBall inner product <U, V>_X with 1/(n(n+1)) weights
      - Continuous weight V_t(x) and exact derivative V'_t(x) (Section 13)
      - Section 11 one-bit binary history s_r and H_V(R)
    """

    def __init__(self, pairs: Sequence[Tuple[int, int]]) -> None:
        self.pairs = list(pairs)
        self.prime_to_pair: Dict[int, Tuple[int, int]] = {}
        for j, (p, q) in enumerate(self.pairs):
            self.prime_to_pair[p] = (j, 1)
            self.prime_to_pair[q] = (j, -1)

    @classmethod
    def consecutive(cls, limit: int) -> "PairedPrimeEngine":
        ps = [p for p in sieve_primes(limit) if p >= 5]
        return cls(build_block_pairing(ps, [(1, 2)]))

    def encode_trit_word(self, n: int) -> Dict[int, int]:
        """Map n in T_P to sparse trit dict {pair_idx: +1 or -1}; raises ValueError if n not in T_P."""
        if n <= 0:
            raise ValueError("n must be positive")
        if n == 1:
            return {}
        if n % 2 == 0 or n % 3 == 0:
            raise ValueError(f"{n} is not coprime to 6")
        word: Dict[int, int] = {}
        rem = n
        d = 5
        while d * d <= rem:
            if rem % d == 0:
                rem //= d
                if rem % d == 0:
                    raise ValueError(f"{n} is not squarefree (divisible by {d}^2)")
                idx, sgn = self.prime_to_pair[d]
                if idx in word:
                    raise ValueError(f"{n} selects both primes in pair {self.pairs[idx]}")
                word[idx] = sgn
            d += 2 if d % 6 == 5 else 4
        if rem > 1:
            idx, sgn = self.prime_to_pair[rem]
            if idx in word:
                raise ValueError(f"{n} selects both primes in pair {self.pairs[idx]}")
            word[idx] = sgn
        return word

    def decode_trit_word(self, word: Dict[int, int]) -> int:
        """Exact inverse: sparse trit dict {pair_idx: +1 or -1} -> integer n in T_P."""
        n = 1
        for idx, m in word.items():
            if m == 1:
                n *= self.pairs[idx][0]
            elif m == -1:
                n *= self.pairs[idx][1]
            elif m != 0:
                raise ValueError(f"Invalid trit {m}")
        return n

    def phase_z(self, word: Dict[int, int]) -> GaussianInt:
        """Eq. (9): z(n) = i^{sum_j (-1)^j m_j(n)}."""
        exp = sum((1 if j % 2 == 0 else -1) * m for j, m in word.items())
        return WorkRegister.phase_omega(exp)

    def generate_fP_and_phases(self, N: int) -> Tuple[List[int], Dict[str, int]]:
        """Generate exact f_P[0..N] and phase counts {1, i, -1, -i} through N."""
        items: List[Tuple[int, int]] = [(1, 0)]
        for j, (p, q) in enumerate(self.pairs):
            if p > N and q > N:
                continue
            sgn = 1 if (j % 2 == 0) else -1
            dp = sgn % 4
            dq = (-sgn) % 4
            new_items: List[Tuple[int, int]] = []
            if p <= N:
                lim_p = N // p
                for n, ph in items:
                    if n <= lim_p:
                        new_items.append((n * p, (ph + dp) % 4))
            if q <= N:
                lim_q = N // q
                for n, ph in items:
                    if n <= lim_q:
                        new_items.append((n * q, (ph + dq) % 4))
            items.extend(new_items)
        fP = [0] * (N + 1)
        counts = [0, 0, 0, 0]
        for n, ph in items:
            counts[ph] += 1
            fP[n] = 1 if (ph % 2 == 0) else -1
        summary = {
            "retained": len(items),
            "z_1": counts[0],
            "z_i": counts[1],
            "z_neg1": counts[2],
            "z_negi": counts[3],
            "M_P": counts[0] - counts[1] + counts[2] - counts[3],
        }
        return fP, summary

    @staticmethod
    def dirichlet_convolve(a: Sequence[int], b: Sequence[int], N: int) -> List[int]:
        out = [0] * (N + 1)
        for d in range(1, N + 1):
            ad = a[d]
            if ad == 0:
                continue
            for m in range(1, N // d + 1):
                out[d * m] += ad * b[m]
        return out

    @staticmethod
    def dirichlet_inverse(a: Sequence[int], N: int) -> List[int]:
        """Exact Dirichlet inverse of arithmetic function a with a[1] == 1."""
        if a[1] != 1:
            raise ValueError("dirichlet_inverse requires a[1] == 1")
        inv = [0] * (N + 1)
        inv[1] = 1
        for n in range(2, N + 1):
            s = 0
            d = 1
            while d * d <= n:
                if n % d == 0:
                    if d > 1:
                        s += a[d] * inv[n // d]
                    q = n // d
                    if q != d and q > 1:
                        s += a[q] * inv[d]
                d += 1
            inv[n] = -s
        return inv

    @staticmethod
    def dilate(V: Sequence[int], a: int) -> List[int]:
        """Exact dilation (D_a V)[n] = V[n // a] for 0 <= n < len(V)."""
        N = len(V)
        out = [0] * N
        for n in range(a, N):
            out[n] = V[n // a]
        return out

    @staticmethod
    def partner_switch_diff(U: Sequence[int], a: int, b: int, c: int, d: int) -> List[int]:
        """Eq. (22): (D_a - D_d)(D_c - D_b)U = U(x/ac) - U(x/ab) - U(x/cd) + U(x/bd)."""
        N = len(U)
        ac, ab, cd, bd = a * c, a * b, c * d, b * d
        return [
            (U[x // ac] if x >= ac else 0)
            - (U[x // ab] if x >= ab else 0)
            - (U[x // cd] if x >= cd else 0)
            + (U[x // bd] if x >= bd else 0)
            for x in range(N)
        ]

    @staticmethod
    def inner_product_exact(U: Sequence[int], V: Sequence[int], X: int) -> Fraction:
        """Exact rational <U, V>_X = sum_{n=1}^{X-1} U[n]*V[n] / (n*(n+1))."""
        total = Fraction(0, 1)
        for n in range(1, X):
            prod = U[n] * V[n]
            if prod:
                total += Fraction(prod, n * (n + 1))
        return total

    @staticmethod
    def inner_product_ball(U: Sequence[int], V: Sequence[int], X: int, scale: int = DEFAULT_SCALE) -> TernaryBall:
        """Scalable certified TernaryBall inner product <U, V>_X (zero floats, O(X) time)."""
        p = pow3(scale)
        lo_sum = 0
        hi_sum = 0
        for n in range(1, X):
            prod = U[n] * V[n]
            if prod == 0:
                continue
            den = n * (n + 1)
            num = prod * p
            lo_sum += floor_div(num, den)
            hi_sum += ceil_div(num, den)
        return TernaryBall(lo_sum, hi_sum, scale)

    def overlap_trace(
        self,
        X: int,
        reverse: bool = False,
        exact_fraction: bool = False,
        scale: int = DEFAULT_SCALE,
    ) -> Dict[str, object]:
        """
        Execute Section 8 sequential pair adjoining through integer X in pure native
        arithmetic (either exact Fraction or certified TernaryBall).
        """
        active = [(p, q) for (p, q) in self.pairs if p <= X or q <= X]
        if reverse:
            active = list(reversed(active))

        V = [0] + [1] * (X - 1)
        if exact_fraction:
            sum_a = Fraction(0, 1)
            sum_b = Fraction(0, 1)
            neg_a = 0
            for p, q in active:
                W = [0] * X
                for n in range(1, X):
                    val = 0
                    if n >= p:
                        val += V[n // p]
                    if n >= q:
                        val += V[n // q]
                    W[n] = val
                E = Fraction(1, 1) + self.inner_product_exact(V, V, X)
                ip = self.inner_product_exact(V, W, X)
                wn2 = self.inner_product_exact(W, W, X)
                aj = ip / E
                bj = wn2 / E
                sum_a += aj
                sum_b += bj
                if aj < 0:
                    neg_a += 1
                V = [V[n] - W[n] for n in range(X)]
            E_final = Fraction(1, 1) + self.inner_product_exact(V, V, X)
            return {
                "X": X,
                "order": "reverse" if reverse else "forward",
                "pairs_used": len(active),
                "E_J": TernaryBall.from_fraction(E_final, 1, scale),
                "sum_a": TernaryBall.from_fraction(sum_a, 1, scale),
                "sum_b": TernaryBall.from_fraction(sum_b, 1, scale),
                "neg_a": neg_a,
            }

        one = TernaryBall.from_int(1, scale)
        sum_a_b = TernaryBall.from_int(0, scale)
        sum_b_b = TernaryBall.from_int(0, scale)
        neg_a = 0
        for p, q in active:
            W = [0] * X
            for n in range(1, X):
                val = 0
                if n >= p:
                    val += V[n // p]
                if n >= q:
                    val += V[n // q]
                W[n] = val
            E = one + self.inner_product_ball(V, V, X, scale)
            ip = self.inner_product_ball(V, W, X, scale)
            wn2 = self.inner_product_ball(W, W, X, scale)
            aj = ip / E
            bj = wn2 / E
            sum_a_b = sum_a_b + aj
            sum_b_b = sum_b_b + bj
            if aj.hi < 0:
                neg_a += 1
            V = [V[n] - W[n] for n in range(X)]
        E_final_b = one + self.inner_product_ball(V, V, X, scale)
        return {
            "X": X,
            "order": "reverse" if reverse else "forward",
            "pairs_used": len(active),
            "E_J": E_final_b,
            "sum_a": sum_a_b,
            "sum_b": sum_b_b,
            "neg_a": neg_a,
        }

    def continuous_weight_derivative(self, X: int, t: Fraction, single_primes: bool = False) -> Fraction:
        """Exact Section 13 derivative V'_t(X) as a Fraction."""
        mu, omega = sieve_mobius_omega(X)
        if single_primes:
            coeffs = mu
        else:
            coeffs, _ = self.generate_fP_and_phases(X)
        total = Fraction(0, 1)
        for n in range(2, X + 1):
            c = coeffs[n]
            if c != 0:
                om = omega[n]
                total += Fraction(c * om, 1) * (t ** (om - 1))
        return total

    @staticmethod
    def binary_history(V: Sequence[int], R: int) -> Tuple[List[int], int]:
        """
        Section 11 one-bit binary history tracker at squares r = 1..R:
          s_r = s_{r-1} + (+1 if V[r^2] >= 3*r*s_{r-1} else -1), H_V(R) = 1 + max |s_r|.
        """
        if len(V) <= R * R:
            raise ValueError(f"V must cover up to R^2={R*R}")
        s = [0]
        max_abs = 0
        for r in range(1, R + 1):
            prev = s[-1]
            nxt = prev + (1 if V[r * r] >= 3 * r * prev else -1)
            s.append(nxt)
            if abs(nxt) > max_abs:
                max_abs = abs(nxt)
        return s, 1 + max_abs

    @staticmethod
    def make_energy_weights(X: int, scale: int = DEFAULT_SCALE) -> Tuple[List[int], List[int]]:
        """Precompute exact floor/ceil 3^scale / (n*(n+1)) weights for 1 <= n < X."""
        p = pow3(scale)
        w_lo = [0] * X
        w_hi = [0] * X
        for n in range(1, X):
            d = n * (n + 1)
            w_lo[n] = p // d
            w_hi[n] = (p + d - 1) // d
        return w_lo, w_hi

    @staticmethod
    def ip_int_fast(
        U: Sequence[int],
        V: Sequence[int],
        X: int,
        w_lo: Sequence[int],
        w_hi: Sequence[int],
        scale: int = DEFAULT_SCALE,
    ) -> TernaryBall:
        """Fast certified TernaryBall <U, V>_X using precomputed weights."""
        lo = 0
        hi = 0
        for n in range(1, X):
            prod = U[n] * V[n]
            if prod > 0:
                lo += prod * w_lo[n]
                hi += prod * w_hi[n]
            elif prod < 0:
                lo += prod * w_hi[n]
                hi += prod * w_lo[n]
        return TernaryBall(lo, hi, scale)

    @staticmethod
    def omega_gram_tables(
        X: int,
        coeffs: Sequence[int],
        omega: Sequence[int],
        primes_list: Sequence[int],
        scale: int = 44,
    ) -> Dict[str, object]:
        """
        Build exact Foundations Rev. 4 omega-graded Gram matrices G[j][l] = <S_j, S_l>_X
        and dilation-overlap Gram tables for small (p <= sqrt(X)) and large (p > sqrt(X))
        primes, enabling exact evaluation of both raw V_t(x) and the S_1-orthogonalized
        pole-cancelled path V_t^{perp}(x) = V_t(x) - (<V_t, S_1>_X / ||S_1||_X^2) * S_1(x).
        """
        w_lo, w_hi = PairedPrimeEngine.make_energy_weights(X, scale)
        max_om = max(omega[n] for n in range(1, X) if coeffs[n] != 0)
        K = max_om + 1
        S_k = [[0] * X for _ in range(K)]
        for n in range(1, X):
            om = omega[n]
            for k in range(K):
                S_k[k][n] = S_k[k][n - 1]
            c = coeffs[n]
            if c:
                S_k[om][n] += c

        r2 = math.isqrt(X)
        D_sm = [[0] * X for _ in range(K)]
        D_lg = [[0] * X for _ in range(K)]
        for k in range(K):
            sk = S_k[k]
            ds = D_sm[k]
            dl = D_lg[k]
            for p in primes_list:
                if p >= X:
                    continue
                tgt = ds if p <= r2 else dl
                for n in range(p, X):
                    tgt[n] += sk[n // p]

        ip = PairedPrimeEngine.ip_int_fast
        G = [[ip(S_k[j], S_k[l], X, w_lo, w_hi, scale) for l in range(K)] for j in range(K)]
        G_sm = [[ip(S_k[j], D_sm[l], X, w_lo, w_hi, scale) for l in range(K)] for j in range(K)]
        G_lg = [[ip(S_k[j], D_lg[l], X, w_lo, w_hi, scale) for l in range(K)] for j in range(K)]
        return {"K": K, "G": G, "G_sm": G_sm, "G_lg": G_lg, "scale": scale}


class FactoredGaussianKernel:
    """
    Certified pure-integer TernaryBall evaluator for the normalized Rev. 6
    Gaussian-Hermite translation kernel 100^d * K_{tau,d}(v) (3 native_exp calls).
    """

    def __init__(self, tau: Fraction, d: int, scale: int) -> None:
        self.tau = tau
        self.d = d
        self.scale = scale
        self.ws = scale + 20
        self.nu = TernaryBall.from_fraction(tau * d, 1, self.ws)
        self.four_nu = 4 * self.nu
        self.inv_two_nu = TernaryBall.from_int(1, self.ws) / (2 * self.nu)
        self.ln2 = native_ln2(self.ws)
        self.ln3 = native_log(TernaryBall.from_int(3, self.ws))
        pi_b = native_pi(self.ws)
        self.pref = TernaryBall.from_int(1, self.ws) / (4 * pi_b * self.nu).sqrt()

        binom = [math.comb(d, k) for k in range(d + 1)]
        self.s_ab: List[Tuple[int, int, TernaryBall]] = []
        self.w_ab: List[TernaryBall] = []
        for a in range(d + 1):
            sa = a * self.ln2
            for b in range(d + 1):
                s = sa + b * self.ln3
                sgn = -1 if ((a + b) & 1) else 1
                coeff = sgn * binom[a] * binom[b]
                e_s = native_exp(-(s * s) / self.four_nu)
                self.s_ab.append((a, b, s))
                self.w_ab.append(coeff * e_s)

    def eval_norm_ball(self, v: TernaryBall) -> TernaryBall:
        vw = v.rescale(self.ws)
        w0 = vw + self.nu
        e_v = native_exp(-(vw * vw) / self.four_nu)
        r2 = native_exp((w0 * self.ln2) * self.inv_two_nu)
        r3 = native_exp((w0 * self.ln3) * self.inv_two_nu)
        d = self.d
        one = TernaryBall.from_int(1, self.ws)
        p2 = [one]
        p3 = [one]
        for _ in range(d):
            p2.append(p2[-1] * r2)
            p3.append(p3[-1] * r3)
        inv2nu = self.inv_two_nu
        acc = TernaryBall.from_int(0, self.ws)
        for (a, b, s), wab in zip(self.s_ab, self.w_ab):
            w = w0 - s
            h_prev = one
            h_cur = -(w * inv2nu)
            for k in range(1, d):
                h_nxt = -(w * h_cur + k * h_prev) * inv2nu
                h_prev, h_cur = h_cur, h_nxt
            acc = acc + wab * p2[a] * p3[b] * h_cur
        return (self.pref * e_v * acc).rescale(self.scale)


# =============================================================================
# LAYER 3: GENERAL NATIVE MODEL BACKEND (MATRICES, ODE STEPPER, HANKEL, RECEIPTS)
# =============================================================================

class BallMatrix:
    """General dense linear algebra over certified TernaryBall (zero floats)."""

    def __init__(self, rows: Sequence[Sequence[TernaryBall]]) -> None:
        self.rows = [list(r) for r in rows]
        if self.rows and any(len(row)!=len(self.rows[0]) for row in self.rows):
            raise ValueError("Ragged matrix")
        self.m = len(self.rows)
        self.n = len(self.rows[0]) if self.m > 0 else 0

    @classmethod
    def from_fractions(cls, data: Sequence[Sequence["Fraction | int"]], scale: int = DEFAULT_SCALE) -> "BallMatrix":
        return cls([
            [TernaryBall.from_fraction(x, 1, scale) if isinstance(x, Fraction) else TernaryBall.from_int(x, scale) for x in row]
            for row in data
        ])

    def matmul(self, other: "BallMatrix") -> "BallMatrix":
        if self.n != other.m:
            raise ValueError(f"Shape mismatch: ({self.m},{self.n}) x ({other.m},{other.n})")
        columns = list(zip(*other.rows))
        return BallMatrix([[balanced_dot_product(row, col) for col in columns]
                           for row in self.rows])

    def solve(self, b: Sequence[TernaryBall]) -> List[TernaryBall]:
        """Certified Gaussian elimination with partial pivoting on integer midpoints."""
        if self.m != self.n or len(b) != self.n:
            raise ValueError("Square system required")
        n = self.n
        A = [row[:] for row in self.rows]
        rhs = list(b)
        for col in range(n):
            piv = max(range(col, n), key=lambda r: abs(A[r][col].midpoint_int()))
            if A[piv][col].contains_zero():
                raise ZeroDivisionError(f"Pivot interval at column {col} contains zero")
            if piv != col:
                A[col], A[piv] = A[piv], A[col]
                rhs[col], rhs[piv] = rhs[piv], rhs[col]
            pv = A[col][col]
            for r in range(col + 1, n):
                factor = A[r][col] / pv
                for c in range(col, n):
                    A[r][c] = A[r][c] - factor * A[col][c]
                rhs[r] = rhs[r] - factor * rhs[col]
        x = [TernaryBall.from_int(0, rhs[0].scale)] * n
        for r in range(n - 1, -1, -1):
            acc = rhs[r]
            for c in range(r + 1, n):
                acc = acc - A[r][c] * x[c]
            x[r] = acc / A[r][r]
        return x

    def ldlt_certify(
        self,
        shift: Optional[TernaryBall] = None,
    ) -> Tuple[bool, List[TernaryBall], int]:
        """Certified outward-rounded interval LDL^T factorization of (M - shift*I)."""
        if not self.m or self.m != self.n or any(self.rows[i][j] != self.rows[j][i]
                for i in range(self.n) for j in range(i)):
            raise ValueError("ldlt_certify requires a square symmetric matrix")
        n = self.n
        scale = self.rows[0][0].scale
        zero = TernaryBall.from_int(0, scale)
        one = TernaryBall.from_int(1, scale)
        L = [[zero for _ in range(n)] for _ in range(n)]
        D = [zero for _ in range(n)]
        sh = shift.rescale(scale) if shift is not None else None

        for i in range(n):
            acc = self.rows[i][i] if sh is None else (self.rows[i][i] - sh)
            for k in range(i):
                lik = L[i][k]
                acc = acc - (lik * lik) * D[k]
            if acc.lo <= 0:
                D[i] = acc
                return False, D[: i + 1], i
            D[i] = acc
            L[i][i] = one
            for j in range(i + 1, n):
                s = self.rows[j][i]
                for k in range(i):
                    s = s - L[j][k] * L[i][k] * D[k]
                L[j][i] = s / D[i]
        return True, D, -1

    def solve_verified(self, b, candidate=None):
        """Bound the error by ||R(b-Ax)||∞/(1-||I-RA||∞) for all input intervals."""
        n = self.n
        if n == 0 or self.m != n or len(b) != n:
            raise ValueError("Square nonempty system required")
        centers, radii = [], []
        for row in self.rows:
            bounds = [x.to_fraction_bounds() for x in row]
            centers.append([(l+h)/2 for l,h in bounds])
            radii.append([(h-l)/2 for l,h in bounds])
        k = max(x.scale for row in self.rows for x in row)
        rhs = [x.to_fraction_bounds() if isinstance(x,TernaryBall)
               else (_rational(x),)*2 for x in b]
        inv = _inverse(centers)
        if candidate is None:
            trial = _matvec(inv, [(l+h)/2 for l,h in rhs])
        else:
            if len(candidate) != n:
                raise ValueError("Wrong candidate length")
            trial = [_rational(x) for x in candidate]
        # R is the exact rational inverse of the midpoint matrix.
        abs_inv = [[abs(z) for z in row] for row in inv]
        defect = max(_matvec(abs_inv, list(map(sum,radii))))
        if defect >= 1:
            raise ArithmeticError("Inconclusive inverse residual. Rebuild input intervals more tightly.")
        nominal = _matvec(centers, trial)
        residual = [max(abs(l-y),abs(h-y))+u for (l,h),y,u in
                    zip(rhs, nominal, _matvec(radii,list(map(abs,trial))))]
        radius = max(_matvec(abs_inv,residual))/(1-defect)
        out = [_bounds(x-radius,x+radius,k) for x in trial]
        return {"solution":out, "candidate":trial, "inverse_defect":defect,
                "candidate_error_bound":radius}

    def lambda_min_bound(self, bisect_steps=20):
        """Two-sided bounds for a real symmetric interval matrix.

        Exact fraction-free tests on the midpoint decide positive definiteness
        for each shift. A symmetric perturbation of infinity norm r shifts
        each eigenvalue by at most r. No inconclusive pivot becomes a cut.
        """
        n = self.n
        if not n or self.m != n or bisect_steps < 0:
            raise ValueError("Need a nonempty symmetric matrix and nonnegative step count")
        k = max(x.scale for row in self.rows for x in row)
        rows = [[x.rescale(k) for x in row] for row in self.rows]
        if any(rows[i][j]!=rows[j][i] for i in range(n) for j in range(i)):
            raise ValueError("Expected symmetric intervals")
        a = [[x.lo+x.hi for x in row] for row in rows]
        unit = 2*pow3(k)
        rad = max(sum(x.width_ulps() for x in row) for row in rows)
        hi = Fraction(min(a[i][i] for i in range(n)))
        lo = Fraction(min(a[i][i]-sum(abs(x) for x in a[i])+abs(a[i][i])
                          for i in range(n)))
        if lo < hi and hi > 0 and _pd_shift(a, Fraction(0)):
            lo = max(lo, Fraction(0))
            if not lo:
                # Find a relative starting bracket for very small positive roots.
                probe = hi/2
                while probe > rad:
                    if _pd_shift(a, probe):
                        lo = probe
                        break
                    hi, probe = probe, probe/2
        for _ in range(bisect_steps):
            if lo == hi:
                break
            mid = (lo+hi)/2
            if _pd_shift(a, mid):
                lo = mid
            else:
                hi = mid
        lb,ub = (lo-rad)/unit, (hi+rad)/unit
        return dict(certified_pd=lb>0, dim=n, scale=f"3^{k}",
                    provably_indefinite=ub<0 and any(a[i][i]>rad for i in range(n)),
                    negative_minimum=ub<0, midpoint_max_perturbation=Fraction(rad,unit),
                    lambda_min_lb_fraction=lb, lambda_min_ub_fraction=ub,
                    lambda_min_certified_lb=_scientific_bound(lb,False),
                    lambda_min_upper_bracket=_scientific_bound(ub,True),
                    max_pivot_ulps=None, method="exact midpoint shifts + row radius")


def _scientific_bound(q, upper, digits=12):
    if not q:
        return "0"
    e = ((abs(q.numerator).bit_length()-q.denominator.bit_length())*30103)//100000
    v = q / Fraction(10)**e
    while abs(v) < 1:
        v *= 10
        e -= 1
    while abs(v) >= 10:
        v /= 10
        e += 1
    z = v*10**digits
    t = (ceil_div if upper else floor_div)(z.numerator,z.denominator)
    return f"{'-' if t<0 else ''}{abs(t)//10**digits}.{abs(t)%10**digits:0{digits}d}e{e:+d}"


def _pd_shift(a, shift):
    """Sylvester criterion via integer Bareiss elimination."""
    n = len(a)
    b = [[x*shift.denominator for x in row] for row in a]
    for i in range(n):
        b[i][i] -= shift.numerator
    prev = 1
    for j in range(n):
        p = b[j][j]
        if p <= 0:
            return False
        for i in range(j+1,n):
            for h in range(i,n):
                b[i][h] = (p*b[i][h] - b[j][i]*b[j][h])//prev
        prev = p
    return True


def _bounds(lo,hi,k):
    return _B(floor_div(lo.numerator*pow3(k),lo.denominator),
              ceil_div(hi.numerator*pow3(k),hi.denominator), k)


def _matvec(a,v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]


def _inverse(a):
    n = len(a)
    m = [[Fraction(x) for x in row]+[Fraction(i==j) for j in range(n)]
         for i,row in enumerate(a)]
    for i in range(n):
        pivot = max(range(i,n),key=lambda j:abs(m[j][i]))
        if m[pivot][i] == 0:
            raise ArithmeticError("Singular midpoint matrix")
        m[i],m[pivot] = m[pivot],m[i]
        d = m[i][i]
        m[i] = [v/d for v in m[i]]
        for j in range(n):
            if j!=i and m[j][i]:
                q = m[j][i]
                m[j] = [x-q*y for x,y in zip(m[j],m[i])]
    return [row[n:] for row in m]


def find_root(fn, lower, upper, *, digits=20, scale=DEFAULT_SCALE, max_scale=4096,
              derivative=None, max_steps=4096):
    """Bracket a zero of a continuous real function with an interval extension.
    If supplied, derivative must enclose f' throughout its input interval.
    A derivative of strict sign establishes uniqueness.
    """
    lo,hi = _rational(lower),_rational(upper)
    if not (lo < hi and digits > 0 and 0 < scale <= max_scale):
        raise ValueError("Invalid bracket, digits or precision")
    k = scale
    target = Fraction(1,10**digits)

    def sign(t):
        nonlocal k
        while True:
            v = fn(_B.from_fraction(t,scale=k))
            if not isinstance(v,TernaryBall):
                raise TypeError("fn must return a TernaryBall")
            if v.lo > 0:
                return 1
            if v.hi < 0:
                return -1
            if v.lo == v.hi:
                return 0
            if k == max_scale:
                return None
            k = min(max_scale,2*k)

    a,b = sign(lo),sign(hi)
    if a == 0:
        hi = lo
    elif b == 0:
        lo = hi
    elif a is None or b is None or a == b:
        raise ValueError("Need certified opposite signs or an exact endpoint root")
    for step in range(max_steps+1):
        if hi-lo <= target:
            while _bounds(lo,hi,k).width_ulps()*10**digits > pow3(k) and k < max_scale:
                k = min(max_scale,2*k)
            box = _bounds(lo,hi,k)
            if box.width_ulps()*10**digits <= pow3(k):
                return dict(root=box, steps=step, scale=k,
                            unique=derivative is not None and not derivative(box).contains_zero())
        if step == max_steps or lo == hi:
            break
        # A midpoint can be the exact zero without being representable.
        for frac in (Fraction(1,2),Fraction(1,3),Fraction(2,3)):
            t = lo+(hi-lo)*frac
            st = sign(t)
            if st is None:
                continue
            if not st:
                lo = hi = t
            elif st == a:
                lo = t
            else:
                hi = t
            break
        else:
            break
    raise ArithmeticError("Root width unresolved within the work limits")


def recover_decays(samples, count, candidates):
    """Recover a positive exponential mixture on a supplied exact rational grid.
    Consecutive samples start at t=0. Every observation is checked on return.
    """
    y = list(map(_rational,samples))
    if not isinstance(count,int) or count < 1 or len(y) < 2*count:
        raise ValueError("Use at least twice as many readings as sources")
    h = [y[i:i+count] for i in range(count)]
    poly = _matvec(_inverse(h), [-v for v in y[count:2*count]])+[Fraction(1)]
    roots = set()
    for x in candidates:
        x = _rational(x)
        if not 0 < x <= 1:
            raise ValueError("Decay factors must be in (0,1]")
        value = 0
        for a in reversed(poly):
            value = value*x + a
        if not value:
            roots.add(x)
    if len(roots)!=count:
        raise ValueError("Supplied grid does not contain the required distinct factors")
    roots = sorted(roots)
    v = [[x**j for x in roots] for j in range(count)]
    weights = _matvec(_inverse(v), y[:count])
    pairs = list(zip(roots,weights))
    if min(weights)<=0 or any(sum(w*x**j for x,w in pairs)!=t for j,t in enumerate(y)):
        raise ValueError("No positive mixture matching all samples")
    return pairs


def with_adaptive_scale(
    fn: Callable[[int], object],
    accept: Callable[[object], bool],
    init_scale: int = DEFAULT_SCALE,
    max_scale: int = 512,
) -> Tuple[int, object]:
    """Run a certified TernaryBall computation with automatic precision escalation."""
    if not 1 <= init_scale <= max_scale:
        raise ValueError("Invalid precision range")
    scale = init_scale
    last = None
    while scale <= max_scale:
        last = fn(scale)
        if accept(last):
            return scale, last
        if scale == max_scale:
            break
        scale = min(max_scale, scale + max(32, scale // 2))
    return scale, last


def native_rk4_integrate(
    rhs: Callable[[TernaryBall, List[TernaryBall]], List[TernaryBall]],
    y0: Sequence[TernaryBall],
    t0: TernaryBall,
    dt: TernaryBall,
    steps: int,
) -> Tuple[TernaryBall, List[TernaryBall]]:
    """
    Pure-native RK4 ODE integrator over TernaryBall (zero floats).
    Allows arbitrary continuous dynamical systems to run natively in 3^{-k} arithmetic.
    """
    t = t0
    y = list(y0)
    half_dt = dt / 2
    for _ in range(steps):
        k1 = rhs(t, y)
        y2 = [yi + half_dt * ki for yi, ki in zip(y, k1)]
        k2 = rhs(t + half_dt, y2)
        y3 = [yi + half_dt * ki for yi, ki in zip(y, k2)]
        k3 = rhs(t + half_dt, y3)
        y4 = [yi + dt * ki for yi, ki in zip(y, k3)]
        k4 = rhs(t + dt, y4)
        y = [
            yi + (dt * (a + 2 * b + 2 * c + d)) / 6
            for yi, a, b, c, d in zip(y, k1, k2, k3, k4)
        ]
        t = t + dt
    return t, y


def hankel_scattering_hs_norm_sq(n_terms: int = 18, scale: int = 72) -> TernaryBall:
    """
    Run 100 Section 5.2 (FOUR F15) certified Hankel Hilbert-Schmidt norm squared:
      ||H||_HS^2 = sum_{j,l >= 1} a_j * a_l / (2j + 2l + 1)^2,
      a_j = 2 * (-1)^j * (2*pi)^(2j) / (2j)! * (-2j / (2j+1))^3
    Computed 100% natively in TernaryBall arithmetic with certified tail enclosure.
    """
    ws = scale + 12
    two_pi = 2 * native_pi(ws)
    two_pi_sq = two_pi * two_pi
    a: List[TernaryBall] = []
    pow_2pi = TernaryBall.from_int(1, ws)
    fact = 1
    for j in range(1, n_terms + 1):
        pow_2pi = pow_2pi * two_pi_sq
        fact *= (2 * j - 1) * (2 * j)
        sgn = -2 if (j % 2 == 1) else 2
        num = sgn * (-8 * j * j * j)
        den = fact * ((2 * j + 1) ** 3)
        a.append((pow_2pi * num) / den)

    total = TernaryBall.from_int(0, ws)
    for j in range(1, n_terms + 1):
        aj = a[j - 1]
        for l in range(1, n_terms + 1):
            d = 2 * j + 2 * l + 1
            total = total + (aj * a[l - 1]) / (d * d)

    if n_terms >= 18:
        tail = TernaryBall.from_fraction(2, 10 ** 14, ws)
        total = TernaryBall(total.lo - tail.hi, total.hi + tail.hi, ws)
    return total.rescale(scale)


class ArithVBrickWall:
    """
    Pure-Algebraic Arithmetic V Wave-to-Ring Brick-Wall Engine over Z[i][1/3, 1/5]
    and the 3-adic CRT Register Tower (default: Gear 5 mod 972 = 12F, PROJ3).

    - Resting substrate: uniform W8 brick wall s = [67] * (2*C) on a bipartite
      2 x C ladder (open corners deg 2, interior deg 3) or closed pure-deg-3 torus.
    - Spatial scattering: exact Grover coin G_3 = (2/3)J_3 - I_3 (denom 3) and
      Pythagorean 3-4-5 corner splitter (1/5)[[3, 4i], [4i, 3]] (denom 5).
    - Matter back-reaction: turned W8 tiles impart u(s_v) = Z(s_v)/conj(Z(s_v))
      in Z[i][1/5]; local delayed action triggers non-closing U345 = (3-4i)/5.
    - W9 gate: exact 2-adic octave inequality |L + R|^2 > 2 * |L - R|^2.
    - Conserved quantities: EXACT zero work error (Fraction == Fraction),
      exact lossless CRT inversion (universal inverse 5), hard-core inventory
      W_l - M_l^Phi == 0, and 100% pure 3^a * 5^b wave denominators.
    """

    def __init__(
        self,
        cols: int = 6,
        gear_k: int = 5,
        coupling_mode: str = "PROJ3",
        feedback_mode: str = "local",
        periodic: bool = False,
        active_j: bool = True,
    ) -> None:
        if cols < 2 or (periodic and (cols % 2 != 0 or cols < 4)):
            raise ValueError("cols must be >= 2 (and even >= 4 for periodic pure-deg3 torus)")
        if coupling_mode not in ("PROJ3", "CHIRAL5", "FULL4"):
            raise ValueError("coupling_mode must be 'PROJ3', 'CHIRAL5', or 'FULL4'")
        if feedback_mode not in ("none", "uniform", "local"):
            raise ValueError("feedback_mode must be 'none', 'uniform', or 'local'")
        self.C = cols
        self.N = 2 * cols
        self.gear_k = gear_k
        self.reg = Ring3kRegister.gear(gear_k)
        self.coupling_mode = coupling_mode
        self.feedback_mode = feedback_mode
        self.periodic = periodic
        self.active_j = active_j

        # Build exact bipartite 2 x C ladder / torus + 3 disjoint matchings + distances
        self.adj: List[List[int]] = [[] for _ in range(self.N)]
        self.edges: List[Tuple[int, int]] = []
        for c in range(cols):
            u, v = c, cols + c
            self.adj[u].append(v)
            self.adj[v].append(u)
            self.edges.append((u, v))
        c_lim = cols if periodic else (cols - 1)
        for r in range(2):
            for c in range(c_lim):
                u, v = r * cols + c, r * cols + ((c + 1) % cols)
                self.adj[u].append(v)
                self.adj[v].append(u)
                self.edges.append((u, v))
        m0 = tuple((r * cols + c, r * cols + ((c + 1) % cols)) for r in range(2) for c in range(0, c_lim, 2))
        m1 = tuple((c, cols + c) for c in range(cols))
        m2 = tuple((r * cols + c, r * cols + ((c + 1) % cols)) for r in range(2) for c in range(1, c_lim, 2))
        self.matchings = (m0, m1, m2)
        self.dist = [[0] * self.N for _ in range(self.N)]
        for u in range(self.N):
            ru, cu = divmod(u, cols)
            for v in range(self.N):
                rv, cv = divmod(v, cols)
                dc = abs(cu - cv)
                if periodic:
                    dc = min(dc, cols - dc)
                self.dist[u][v] = abs(ru - rv) + dc

        # Precompute orbit(67) lookup tables for fast exact stepping
        self._orbit67 = tuple(OctahedronTile(67).orbit())
        self._trits = {b: OctahedronTile(b).trits() for b in self._orbit67}
        self._zscan = {b: OctahedronTile(b).gaussian_scan() for b in self._orbit67}
        self._tile_u = {b: OctahedronTile(b).pythagorean_unitary() for b in self._orbit67}
        self._jtab = {(b, ax): OctahedronTile(b).j_activity(ax) for b in self._orbit67 for ax in (0, 1, 2)}
        self._act_ax = {b: OctahedronTile(b).active_axes() for b in self._orbit67}
        self._rot = {
            (b, ax, cmd): (OctahedronTile(b).command_action_twice(ax, cmd, 0)[0], OctahedronTile(b).rot(ax, cmd).byte)
            for b in self._orbit67 for ax in (0, 1, 2) for cmd in range(4)
        }

    def run(
        self,
        launches: Sequence[Tuple[int, int, int, int]] = ((0, 1, 1, 0),),
        W_init_sites: Sequence[int] = (0,),
        n_ticks: int = 24,
    ) -> Dict[str, object]:
        """Run exact Z[i][1/3, 1/5] wave propagation / collision for `n_ticks` ticks."""
        C, N = self.C, self.N
        amp: Dict[Tuple[int, int], GaussianRational] = {}
        for u, v in self.edges:
            amp[(u, v)] = GQ_ZERO
            amp[(v, u)] = GQ_ZERO

        i_pows = (GQ_ONE, GQ_I, -GQ_ONE, -GQ_I)
        for u, v, a_int, ph_q in launches:
            val = i_pows[ph_q % 4] * Fraction(a_int, 1)
            amp[(u, v)] = amp[(u, v)] + val
            amp[(v, u)] = amp[(v, u)] + val
        W_target = sum((val.norm_sq() for val in amp.values()), Fraction(0, 1))

        # Tower-aligned checkerboard initial registers (identical mod 108 across Gears 3, 4, 5!)
        e_108 = [b for b in range(108) if b % 3 == 1]
        o_108 = [b for b in range(108) if b % 3 == 2]
        B = [
            e_108[(c * 3 + r) % len(e_108)] if ((r + c) & 1) == 0 else o_108[(c * 3 + r + 1) % len(o_108)]
            for v in range(N) for r, c in [divmod(v, C)]
        ]
        s = [67] * N
        e = [0] * N
        W_inv = [1 if v in W_init_sites else 0 for v in range(N)]
        M_inv = W_inv[:]
        H_cur = [0] * N
        H_hist = [[0] * N]
        chirality = [1] * N

        opens = writes = hops_W = upper_trit_events = 0
        writes_col = [0] * C
        first_open_col = [-1] * C
        distinct_ca = set()

        for tick in range(n_ticks):
            # 1. Exact Z[i][1/5] delayed lift phase U345
            if self.feedback_mode != "none":
                local_h = [0] * N
                for v in range(N):
                    for u in range(N):
                        d = self.dist[u][v]
                        ti = tick - 1 - d
                        if ti >= 0 and d <= 1:
                            local_h[v] += H_hist[ti][u]
                sum_h = sum(local_h)
                for u, v in self.edges:
                    trig = (sum_h > 0) if self.feedback_mode == "uniform" else (N * (local_h[u] + local_h[v]) > 2 * sum_h)
                    if trig:
                        ph = U345_CONJ if (self.coupling_mode == "CHIRAL5" and chirality[u] * chirality[v] < 0) else U345
                        amp[(u, v)] = amp[(u, v)] * ph
                        amp[(v, u)] = amp[(v, u)] * ph

            # 2. Exact 2-adic octave W9 gate: |L + R|^2 > 2 * |L - R|^2
            for u, v in self.matchings[tick % 3]:
                if w9_octave_gate(amp[(u, v)], amp[(v, u)]):
                    opens += 1
                    cu, cv = u % C, v % C
                    if first_open_col[cu] == -1:
                        first_open_col[cu] = tick
                    if first_open_col[cv] == -1:
                        first_open_col[cv] = tick

                    wu, wv = self._trits[s[u]], self._trits[s[v]]
                    mu, mv = wu[B[u] & 3], wv[B[v] & 3]
                    zu, zv = self._zscan[s[u]], self._zscan[s[v]]
                    J_g = (zu.conj() * zv).im

                    ca = (B[u] + B[v]) % self.reg.M if ((B[u] + B[v]) % 3 == 0) else 0
                    distinct_ca.add(ca)
                    t_ca = self.reg.decode_ideal_trits(ca)
                    t0, t1 = t_ca[0], t_ca[1]
                    t2 = t_ca[2] if len(t_ca) >= 3 else 0
                    t3 = t_ca[3] if len(t_ca) >= 4 else 0
                    if t2 != 0 or t3 != 0:
                        upper_trit_events += 1

                    c_u = self.reg.encode_w8_feedback(wu, zv)
                    c_v = self.reg.encode_w8_feedback(wv, zu)
                    Bup, eup = self.reg.step(B[u], e[u], mu, c_u)
                    Bvp, evp = self.reg.step(B[v], e[v], mv, c_v)
                    assert self.reg.invert(Bup, eup, mu, c_u) == (B[u], e[u])
                    assert self.reg.invert(Bvp, evp, mv, c_v) == (B[v], e[v])

                    if self.coupling_mode == "FULL4":
                        cmdu, cmdv = (Bup + t0 + t3) & 3, (Bvp - t0 - t3) & 3
                        axu, axv = (1 + mu + t1 + t2) % 3, (1 + mv - t1 - t2) % 3
                    else:
                        cmdu, cmdv = (Bup + t0) & 3, (Bvp - t0) & 3
                        axu, axv = (1 + mu + t1) % 3, (1 + mv - t1) % 3
                        if self.coupling_mode == "CHIRAL5":
                            if t2 != 0:
                                chirality[u] = t2
                            if t3 != 0:
                                chirality[v] = t3

                    if self.active_j:
                        if self._jtab[(s[u], axu)] == 0:
                            axu = self._act_ax[s[u]][B[u] & 1]
                        if self._jtab[(s[v], axv)] == 0:
                            axv = self._act_ax[s[v]][B[v] & 1]
                    a2u, sup = self._rot[(s[u], axu, cmdu)]
                    a2v, svp = self._rot[(s[v], axv, cmdv)]

                    if sup != s[u]:
                        writes += 1
                        writes_col[cu] += 1
                    if svp != s[v]:
                        writes += 1
                        writes_col[cv] += 1
                    s[u], B[u], e[u] = sup, Bup, eup
                    s[v], B[v], e[v] = svp, Bvp, evp

                    if W_inv[u] + W_inv[v] == 1 and (a2u > 0 or a2v > 0) and J_g != 0:
                        W_inv[u], W_inv[v] = W_inv[v], W_inv[u]
                        M_inv[u], M_inv[v] = M_inv[v], M_inv[u]
                        hops_W += 1

                    H_cur[u] += a2u
                    H_cur[v] += a2v

            for l in range(N):
                assert W_inv[l] == M_inv[l]
            assert sum(W_inv) == len(W_init_sites)

            # 3. Exact Z[i][1/3, 1/5] unitary vertex scattering
            new_amp: Dict[Tuple[int, int], GaussianRational] = {}
            for v in range(N):
                nbrs = self.adj[v]
                ins = [amp[(nb, v)] for nb in nbrs]
                if len(nbrs) == 2:
                    outs = [
                        (ins[0] * 3 + GQ_I * (ins[1] * 4)) * Fraction(1, 5),
                        (GQ_I * (ins[0] * 4) + ins[1] * 3) * Fraction(1, 5),
                    ]
                else:
                    t3_s = (ins[0] + ins[1] + ins[2]) * Fraction(2, 3)
                    outs = [t3_s - x for x in ins]
                if s[v] != 67:
                    outs[0] = outs[0] * self._tile_u[s[v]]
                for nb, ov in zip(nbrs, outs):
                    new_amp[(v, nb)] = ov
            amp = new_amp

            assert sum((val.norm_sq() for val in amp.values()), Fraction(0, 1)) == W_target
            H_hist.append(H_cur[:])

        max_bits = 0
        for val in amp.values():
            assert val.is_pure_3_5()
            max_bits = max(max_bits, val.re.denominator.bit_length(), val.im.denominator.bit_length())

        return {
            "cols": C,
            "gear_k": self.gear_k,
            "modulus_crt": self.reg.N,
            "coupling_mode": self.coupling_mode,
            "feedback_mode": self.feedback_mode,
            "periodic": self.periodic,
            "ticks": n_ticks,
            "opens": opens,
            "writes": writes,
            "writes_col": writes_col,
            "first_open_col": first_open_col,
            "hops_W": hops_W,
            "distinct_ca_states": len(distinct_ca),
            "ideal_capacity": self.reg.ideal_size,
            "upper_trit_events": upper_trit_events,
            "exact_work_err": "0",
            "pure_Z_i_1_3_1_5": True,
            "max_den_bits": max_bits,
        }


class ReceiptLog:
    """Deterministic JSON receipt builder with SHA-256 checksums and zero-float attestation."""

    def __init__(self, title: str) -> None:
        self.title = title
        self.entries: List[Dict[str, object]] = []

    def record(self, name: str, passed: bool, data: Dict[str, object]) -> None:
        self.entries.append({"check": name, "passed": passed, "data": data})

    def to_dict(self) -> Dict[str, object]:
        payload = {
            "engine": "samcalc 4.3 (SAM-Native Arithmetic Calculator)",
            "zero_float_core": True,
            "title": self.title,
            "all_passed": all(e["passed"] for e in self.entries),
            "checks_total": len(self.entries),
            "entries": self.entries,
        }
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        payload["sha256"] = hashlib.sha256(canonical).hexdigest()
        return payload

    def save(self, path: str) -> Dict[str, object]:
        obj = self.to_dict()
        with open(path, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, sort_keys=True)
        return obj


# =============================================================================
# BUILT-IN VERIFICATION SUITE (REPRODUCES ALL FOUNDATIONS REV 3 + REV 6 BENCHMARKS)
# =============================================================================

# =============================================================================
# V3 | Independent magnitude, interval precision and stable elementary functions
# =============================================================================

__version__ = "4.3.0"
_B = TernaryBall
_Q = Fraction


def _rational(x):
    if not isinstance(x, (int, Fraction, str)):
        raise TypeError("Use int, Fraction or a decimal string for exact input")
    return Fraction(x)


def _down(n, d):
    """Floor division by 3**d without constructing a gigantic denominator."""
    if d >= abs(n).bit_length() + 1:
        return -1 if n < 0 else 0
    return n // 3**d


def _shift(b, d):
    if d >= 0:
        return b * 3**d
    return _B(_down(b.lo, -d), -_down(-b.hi, -d), b.scale)


def _order(x):
    """Exact floor(log_3(x)) on positive fractions."""
    e = (x.numerator.bit_length() - x.denominator.bit_length()) * 63093 // 100000
    y = x / (_Q(3)**e)
    while y < 1:
        e -= 1
        y *= 3
    while y >= 3:
        e += 1
        y /= 3
    return e


@dataclass(frozen=True)
class ScaledTernaryBall:
    """An outward interval m * 3**e. The exponent is an independent integer."""
    m: TernaryBall
    e: int = 0

    def __post_init__(self):
        if not isinstance(self.e, int) or not isinstance(self.m, TernaryBall):
            raise TypeError("Expected a ternary interval and an integer exponent")
        n = max(abs(self.m.lo), abs(self.m.hi))
        if n == 0:
            object.__setattr__(self, 'e', 0)
        else:
            d = _order(_Q(n)) - self.m.scale
            if d:
                object.__setattr__(self, 'm', _shift(self.m, -d))
                object.__setattr__(self, 'e', self.e + d)

    @classmethod
    def from_fraction(cls, value, scale=DEFAULT_SCALE):
        q = _rational(value)
        e = _order(abs(q)) if q else 0
        return cls(_B.from_fraction(q / (_Q(3)**e), scale=scale), e)

    @property
    def scale(self):
        return self.m.scale

    def to_fraction_bounds(self, max_exponent=1000000):
        if abs(self.e) > max_exponent:
            raise OverflowError("Use the mantissa and exponent or log() for this magnitude")
        q = _Q(3)**self.e
        return self.m.lo * q / pow3(self.scale), self.m.hi * q / pow3(self.scale)

    def to_ball(self, scale=None):
        scale = self.scale if scale is None else scale
        if self.e > 1000000:
            raise OverflowError("Fixed grid conversion would expand the exponent")
        # Retag the input scale after a single directed shift.
        v = _shift(self.m, self.e + scale - self.scale)
        return _B(v.lo, v.hi, scale)

    def _coerce(self, x):
        if isinstance(x, ScaledTernaryBall):
            return x
        if isinstance(x, TernaryBall):
            return type(self)(x)
        return type(self).from_fraction(x, self.scale)

    def __neg__(self):
        return type(self)(-self.m, self.e)

    def __abs__(self):
        return type(self)(abs(self.m), self.e)

    def __add__(self, x):
        x = self._coerce(x)
        if self.m.lo == self.m.hi == 0:
            return x
        if x.m.lo == x.m.hi == 0:
            return self
        k = max(self.scale, x.scale)
        e = max(self.e, x.e)
        return type(self)(_shift(self.m.rescale(k), self.e-e) +
                          _shift(x.m.rescale(k), x.e-e), e)

    __radd__ = __add__

    def __sub__(self, x):
        return self + (-self._coerce(x))

    def __rsub__(self, x):
        return (-self) + x

    def __mul__(self, x):
        x = self._coerce(x)
        return type(self)(self.m * x.m, self.e + x.e)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = self._coerce(x)
        return type(self)(self.m / x.m, self.e - x.e)

    def __rtruediv__(self, x):
        return self._coerce(x) / self

    def __pow__(self, n):
        if not isinstance(n, int):
            raise TypeError("Integer exponent required")
        if n < 0:
            return (1 / self)**(-n)
        r, b = self._coerce(1), self
        while n:
            if n & 1:
                r = r * b
            n >>= 1
            if n:
                b = type(self)(b.m**2, 2*b.e)
        return r

    def sqrt(self):
        return type(self)((self.m * (3 if self.e % 2 else 1)).sqrt(), self.e // 2)

    def log(self):
        k = self.scale + abs(self.e).bit_length() + 8
        return (native_log(self.m.rescale(k)) +
                self.e * native_log(_B.from_int(3, k))).rescale(self.scale)

    def scientific(self, digits=18):
        """Return two outward decimal mantissas and a shared base-ten exponent."""
        if digits < 1:
            raise ValueError("digits must be positive")
        if self.m.lo == self.m.hi == 0:
            return "0", "0", 0
        k = max(self.scale, 3*digits) + 10 + abs(self.e).bit_length()
        u = self.e * native_log(_B.from_int(3, k))
        ln10 = native_log(_B.from_int(10, k))
        v = u / ln10
        j = v.midpoint_int() // pow3(k)
        factor = native_exp(u - j*ln10)
        m = self.m.rescale(k) * factor
        if max(abs(m.lo), abs(m.hi)) >= 10*pow3(k):
            m, j = m/10, j+1
        return (*m.to_decimal_bounds(digits), j)


@dataclass(frozen=True)
class LogTernaryBall:
    """Signed nonzero quantity stored by sign and an interval for ln(abs(x))."""
    sign: int
    logabs: TernaryBall

    def __post_init__(self):
        if self.sign not in (-1, 1) or not isinstance(self.logabs, TernaryBall):
            raise ValueError("Expected sign ±1 and a log interval")

    @classmethod
    def from_scaled(cls, x):
        if x.m.contains_zero():
            raise ValueError("A logarithm requires a definite nonzero sign")
        return cls(1 if x.m.lo > 0 else -1, abs(x).log())

    def __mul__(self, other):
        return type(self)(self.sign*other.sign, self.logabs+other.logabs)

    def __truediv__(self, other):
        return type(self)(self.sign*other.sign, self.logabs-other.logabs)

    def __pow__(self, n):
        if not isinstance(n, int):
            raise TypeError("Integer exponent required")
        return type(self)(self.sign if n % 2 else 1, self.logabs*n)

    def scaled(self):
        x = self.logabs
        k = x.scale + max(abs(x.lo), abs(x.hi)).bit_length() + 8
        l3 = native_log(_B.from_int(3, k))
        e = (x.rescale(k)/l3).midpoint_int() // pow3(k)
        rem = x.rescale(k) - e*l3
        if max(abs(rem.lo), abs(rem.hi)) > 4*pow3(k):
            raise _Refine("Log interval too wide for normalized conversion")
        return ScaledTernaryBall(self.sign * native_exp(rem).rescale(x.scale), e)


def scaled_exp(x):
    return LogTernaryBall(1, x).scaled()


def adaptive(fn, digits=24, start=64, limit=4096, absolute=False):
    """Rebuild inputs at each scale. Return (scale, result) only on success."""
    if min(digits, start) < 1 or limit < start:
        raise ValueError("Require positive digits and 1 <= start <= limit")
    k = start
    while True:
        try:
            result = fn(k)
            b = result.m if isinstance(result, ScaledTernaryBall) else result
            if not isinstance(b, TernaryBall):
                raise TypeError("Expected a fixed or scaled ternary interval")
            if absolute and isinstance(result, ScaledTernaryBall):
                raise TypeError("Absolute tolerance requires fixed-scale output")
            size = pow3(b.scale) if absolute else (
                0 if b.contains_zero() else min(abs(b.lo), abs(b.hi)))
            if b.width_ulps()*10**digits <= size:
                return k, result
        except (ZeroDivisionError, _Refine):
            if k == limit:
                raise
        if k == limit:
            raise ArithmeticError(f"Requested accuracy unresolved at {limit} trits")
        k = min(limit, 2*k)


def _guard(x):
    # Increase precision in proportion to the size of the small difference.
    n = max(abs(x.lo), abs(x.hi))
    return x.scale + 12 + (max(0, x.scale - _order(_Q(n))) if n else 0)


def native_expm1(x):
    return (native_exp(x.rescale(_guard(x))) - 1).rescale(x.scale)


def native_log1p(x):
    return native_log(1 + x.rescale(_guard(x))).rescale(x.scale)


def native_cosm1(x):
    return (-2 * native_sin(x.rescale(_guard(x))/2)**2).rescale(x.scale)


def sqrt_difference(x, y):
    """sqrt(x)-sqrt(y), rationalized away from the double zero."""
    a, b = x.sqrt(), y.sqrt()
    if (a+b).contains_zero():
        return a-b
    return (x-y)/(a+b)


# =============================================================================
# V3 | Common scales, packed convolutions and structured operators
# =============================================================================

def _common(values):
    items = list(values)
    if not items or any(not isinstance(x, TernaryBall) for x in items):
        raise ValueError("Expected a nonempty sequence of TernaryBall values")
    k = max(x.scale for x in items)
    return [v.rescale(k) for v in items], k


def compact_scale(values):
    """Remove the common power of three from all endpoints, with no rounding."""
    v, k = _common(values)
    g = pow3(k)
    for x in v:
        g = math.gcd(g, x.lo, x.hi)
        if g == 1:
            return v
    new = k - _order(_Q(g))
    return [_B(x.lo//g, x.hi//g, new) for x in v]


def balanced_sum(values):
    return balanced_product(list(values), lambda a, b: a+b)


def balanced_matrix_product(matrices):
    return balanced_product(list(matrices), lambda a, b: a.matmul(b))


def _rounded(lo, hi, src, dest):
    if src <= dest:
        return _B(lo, hi, src).rescale(dest)
    return _B(_down(lo, src-dest),
              -_down(-hi, src-dest), dest)


def balanced_dot_product(left, right, scale=None):
    """Accumulate endpoint products as integers, then round out once."""
    a, ka = _common(left)
    b, kb = _common(right)
    if len(a) != len(b):
        raise ValueError("Dot product lengths differ")
    lo = hi = 0
    for x, y in zip(a, b):
        p = (x.lo*y.lo, x.lo*y.hi, x.hi*y.lo, x.hi*y.hi)
        lo += min(p)
        hi += max(p)
    return _rounded(lo, hi, ka+kb, max(ka, kb) if scale is None else scale)


def _integer_convolution(a, b, size, method):
    if method == "auto":
        method = "packed" if min(len(a), len(b), size) >= 96 else "direct"
    if method == "direct":
        return [sum(a[i]*b[j-i] for i in range(max(0, j-len(b)+1), min(j+1, len(a))))
                for j in range(size)]
    if method != "packed":
        raise ValueError("Expected auto, direct or packed")
    # Offset signed digits to nonnegative ones. Prefix sums undo the offset
    # exactly, including the shorter overlaps at the ends of the sequence.
    u, v = max(0, -min(a)), max(0, -min(b))
    bound = (max(a)+u)*(max(b)+v)*min(len(a), len(b))
    width = max(1, (max(bound, max(a)+u, max(b)+v).bit_length()+7)//8)

    def pack(x, offset):
        raw = b''.join((t+offset).to_bytes(width, "little") for t in x)
        return int.from_bytes(raw, "little")

    def prefix(x):
        sums = [0]
        for t in x:
            sums.append(sums[-1]+t)
        return sums

    x = pack(a, u)
    y = x if a is b else pack(b, v)
    raw = (x*y).to_bytes((len(a)+len(b)-1)*width, "little")
    pa, pb = prefix(a), prefix(b)
    out = []
    for j in range(size):
        i0, i1 = max(0, j-len(b)+1), min(j+1, len(a))
        sa = pa[i1]-pa[i0]
        sb = pb[j+1-i0]-pb[j+1-i1]
        z = int.from_bytes(raw[j*width:(j+1)*width], "little")
        out.append(z - v*sa - u*sb - (i1-i0)*u*v)
    return out


def convolve(left, right, *, terms=None, scale=None, method="auto"):
    """Ordinary polynomial product, coefficients in increasing degree order."""
    a, ka = _common(left)
    b, kb = (a, ka) if left is right else _common(right)
    size = len(a)+len(b)-1
    if terms is not None:
        if terms < 1:
            raise ValueError("terms must be positive")
        size = min(size, terms)
    square = a is b
    a = compact_scale(a[:size])
    b = a if square else compact_scale(b[:size])
    xa = [x.lo for x in a]
    xb = xa if square else [x.lo for x in b]
    src = a[0].scale + b[0].scale
    dest = max(ka,kb) if scale is None else scale
    def conv(x, y):
        return _integer_convolution(x, y, size, method)
    mids = conv(xa, xb)
    wa = [x.hi-x.lo for x in a]
    wb = wa if square else [x.hi-x.lo for x in b]
    if not any(wa) and not any(wb):
        return [_rounded(x, x, src, dest) for x in mids]
    # x = lo + [0,w]. Bound each cross-term by its sign and include w_a*w_b.
    pos = lambda x: [max(i, 0) for i in x]
    neg = lambda x: [min(i, 0) for i in x]
    down = conv(neg(xa), wb)
    up = conv(pos(xa), wb)
    down2 = down if square else conv(wa, neg(xb))
    up2 = up if square else conv(wa, pos(xb))
    cross = conv(wa, wb)
    return [_rounded(z+l+r, z+h+t+w, src, dest)
            for z,l,r,h,t,w in zip(mids,down,down2,up,up2,cross)]


def polynomial_square(coeffs, **options):
    return convolve(coeffs, coeffs, **options)


def toeplitz_matvec(column, row, vector):
    """First column and first row specify a rectangular Toeplitz matrix."""
    if not column or not row or row[0] != column[0] or len(row) != len(vector):
        raise ValueError("Inconsistent Toeplitz dimensions or corner")
    start = len(row)-1
    return convolve(list(row[:0:-1])+list(column), vector, terms=start+len(column))[start:]


def hankel_matvec(moments, vector):
    """H[i,j] = moments[i+j]. No dense matrix is formed."""
    if len(moments) < len(vector) or not vector:
        raise ValueError("Insufficient Hankel moments")
    n = len(vector)
    return toeplitz_matvec(moments[n-1:], moments[n-1::-1], vector[::-1])


def circulant_matvec(column, vector):
    if len(column) != len(vector):
        raise ValueError("Expected a square circulant")
    out = convolve(column, vector)
    n = len(column)
    return [out[j]+out[j+n] if j+1<n else out[j] for j in range(n)]


def _menus(m, steps):
    if not isinstance(m, int) or m < 1:
        raise ValueError("Expected 3**a sites")
    t = m
    while t % 3 == 0:
        t //= 3
    rows = [tuple(x) for x in steps]
    if t != 1 or any(len(x)!=3 or any(not isinstance(i,int) for i in x) for x in rows):
        raise ValueError("Expected 3**a sites and integer jump triples")
    return rows


def walk_scale(m, steps):
    """Minimum final ternary scale on a cyclic 3-power group with uniform triples."""
    rows = _menus(m, steps)
    cost = 0
    while m > 1:
        q = m//3
        if not any(len({i%m for i in row}) == 3 and len({i%q for i in row}) == 1
                   for row in rows):
            break
        m, cost = q, cost+1
    if m == 1:
        return cost
    d = active = 0
    for row in rows:
        b = 1
        while b < m and len({i%(3*b) for i in row}) == 1:
            b *= 3
        if b < m:
            active += 1
            d += b*(len({i%(3*b) for i in row})-1)
    return cost + active - max(0, (d-m//3)//(2*m//3))


def exact_walk(m, steps):
    """Exact distribution from site zero. Verify the forecast on integer counts."""
    rows = _menus(m, steps)
    k = walk_scale(m, rows)
    counts = [1]+[0]*(m-1)
    for a,b,c in rows:
        counts = [counts[(i-a)%m]+counts[(i-b)%m]+counts[(i-c)%m] for i in range(m)]
    divisor = 3**(len(rows)-k)
    if any(x%divisor for x in counts) or (k and all(x%(3*divisor)==0 for x in counts)):
        raise ArithmeticError("Scale forecast disagrees with exact counts")
    return [_B(x//divisor, x//divisor, k) for x in counts]


@dataclass(frozen=True)
class ScaledGaussianBall:
    """Rectangular complex enclosure with independent component exponents."""
    re: ScaledTernaryBall
    im: ScaledTernaryBall

    @classmethod
    def from_fractions(cls, re, im=0, scale=DEFAULT_SCALE):
        return cls(*(ScaledTernaryBall.from_fraction(x,scale) for x in (re,im)))

    def __add__(self, other):
        return type(self)(self.re+other.re, self.im+other.im)

    def __neg__(self):
        return type(self)(-self.re,-self.im)

    def __sub__(self, other):
        return self+(-other)

    def __mul__(self, other):
        return type(self)(self.re*other.re-self.im*other.im,
                          self.re*other.im+self.im*other.re)

    def conj(self):
        return type(self)(self.re,-self.im)

    def norm_sq(self):
        return self.re**2+self.im**2


@dataclass(frozen=True)
class ScaledQuaternionBall:
    """Hamilton product with independent ternary component exponents."""
    w: ScaledTernaryBall
    x: ScaledTernaryBall
    y: ScaledTernaryBall
    z: ScaledTernaryBall

    @classmethod
    def from_fractions(cls,w,x,y,z,scale=DEFAULT_SCALE):
        return cls(*(ScaledTernaryBall.from_fraction(a,scale) for a in (w,x,y,z)))

    def __mul__(self, other):
        # The original Hamilton product uses only componentwise arithmetic.
        q = QuaternionBall.__mul__(self,other)
        return type(self)(q.w,q.x,q.y,q.z)

    def conj(self):
        return type(self)(self.w,-self.x,-self.y,-self.z)

    def norm_sq(self):
        return self.w**2+self.x**2+self.y**2+self.z**2


def solve_system(fn, jacobian, box, *, iterations=12):
    """Interval contraction for a continuously differentiable square system.

    fn and jacobian receive lists of balls and must enclose the true values.
    Each admitted image is inside its input box with infinity norm contraction
    below one. Returns a local existence and uniqueness enclosure.
    """
    x,k = _common(box)
    n = len(x)
    if iterations < 1:
        raise ValueError("iterations must be positive")
    magnitude = lambda a: max(abs(a.lo),abs(a.hi))
    for step in range(iterations):
        m = [t.midpoint_ball() for t in x]
        f = list(fn(m))
        j = [list(row) for row in jacobian(x)]
        if len(f)!=n or len(j)!=n or any(len(row)!=n for row in j):
            raise ValueError("Expected n functions with an n by n Jacobian")
        def at_scale(v):
            return v.rescale(k) if isinstance(v,_B) else _B.from_fraction(_rational(v),scale=k)
        f = list(map(at_scale,f))
        j = [list(map(at_scale,row)) for row in j]
        center = [[_Q(a.lo+a.hi,2*pow3(k)) for a in row] for row in j]
        pre = [list(map(at_scale,row)) for row in _inverse(center)]
        err = [[int(i==h)-balanced_dot_product(pre[i],col)
                for h,col in enumerate(zip(*j))] for i in range(n)]
        rho = max(sum(map(magnitude,row)) for row in err)
        delta = [v-u for v,u in zip(x,m)]
        image = [m[i]-balanced_dot_product(pre[i],f)+balanced_dot_product(err[i],delta)
                 for i in range(n)]
        if rho >= pow3(k) or any(t.lo<a.lo or t.hi>a.hi for t,a in zip(image,x)):
            if not step:
                raise ArithmeticError("No contraction certified on this box")
            break
        result = {"solution":image, "unique":True, "contraction":_Q(rho,pow3(k)),
                  "steps":step+1}
        if image == x:
            break
        x = image
    return result


def integrate(fn, a, b, panels, fourth_bound, scale=DEFAULT_SCALE):
    """Composite Simpson with supplied uniform bound on |f''''| over [a,b].
    The callback takes a TernaryBall and must enclose f on that input."""
    a,b,M = map(_rational, (a,b,fourth_bound))
    if panels < 2 or panels%2 or M < 0:
        raise ValueError("Expected a positive even panel count and nonnegative derivative bound")
    def evaluate(q):
        return fn(_B.from_fraction(q,scale=scale))
    v = native_simpson(evaluate,a,b,panels,scale)
    err = M*abs(b-a)**5/(180*panels**4)
    return v + _bounds(-err,err,scale)


def balanced_series(terms, absolute_tail=0):
    """Enclose a sum with a supplied absolute bound on the omitted tail."""
    a,k = _common(terms)
    t = _rational(absolute_tail)
    if t < 0:
        raise ValueError("Negative tail bound")
    return balanced_sum(a) + _bounds(-t,t,k)


def balanced_polynomial(coefficients, x):
    """Divide-and-conquer evaluation of coefficients in ascending order."""
    a = list(coefficients)
    if not a:
        raise ValueError("Missing coefficients")
    while len(a)>1:
        a = [a[i]+x*a[i+1] if i+1<len(a) else a[i] for i in range(0,len(a),2)]
        if len(a)>1:
            x = x*x
    return a[0]


def evaluate(expression, digits=24, max_scale=4096, *, absolute=False, exact_first=True):
    """Calculate a real expression with exact decimal parsing, without eval."""
    import ast
    import io
    import tokenize
    import operator

    if not 1 <= digits <= max_scale:
        raise ValueError("Require 1 <= digits <= max_scale")
    tokens = []
    try:
        stream = list(tokenize.generate_tokens(io.StringIO(expression.strip()).readline))
    except tokenize.TokenError as exc:
        raise ValueError("Malformed expression") from exc
    for token in stream:
        if token.type == tokenize.NUMBER:
            tokens.append((tokenize.STRING, repr(token.string)))
        elif token.type in (tokenize.STRING, tokenize.COMMENT):
            raise ValueError("Only decimal numbers and arithmetic are supported")
        else:
            tokens.append((token.type,token.string))
    tree = ast.parse(tokenize.untokenize(tokens).strip(),mode="eval").body
    ops = {ast.Add:operator.add, ast.Sub:operator.sub, ast.Mult:operator.mul,
           ast.Div:operator.truediv}
    functions = {"sin":native_sin, "cos":native_cos, "log1p":native_log1p,
                 "expm1":native_expm1, "cosm1":native_cosm1}
    S = ScaledTernaryBall

    def visit(node,k):
        if isinstance(node,ast.Constant) and isinstance(node.value,str):
            return S.from_fraction(node.value,k)
        if isinstance(node,ast.Name) and node.id == "pi":
            return S(native_pi(k))
        if isinstance(node,ast.UnaryOp) and isinstance(node.op,(ast.UAdd,ast.USub)):
            a = visit(node.operand,k)
            return -a if isinstance(node.op,ast.USub) else a
        if isinstance(node,ast.BinOp):
            a = visit(node.left,k)
            if isinstance(node.op,ast.Pow):
                b = node.right
                sign = 1
                if isinstance(b,ast.UnaryOp) and isinstance(b.op,(ast.UAdd,ast.USub)):
                    sign = -1 if isinstance(b.op,ast.USub) else 1
                    b = b.operand
                if not isinstance(b,ast.Constant) or not isinstance(b.value,str):
                    raise ValueError("Use a literal integer exponent")
                return a**(sign*int(b.value))
            if type(node.op) in ops:
                return ops[type(node.op)](a,visit(node.right,k))
        if (isinstance(node,ast.Call) and isinstance(node.func,ast.Name)
                and len(node.args)==1 and not node.keywords):
            name = node.func.id
            if name in ("sin","cos"):
                try:
                    operand = rational(node.args[0])
                except NotImplementedError:
                    pass
                else:
                    return S(functions[name](_B.from_fraction(operand,scale=k+10)))
            a = visit(node.args[0],k)
            if name == "sqrt":
                if a.m.lo < 0 <= a.m.hi:
                    raise _Refine("Uncertain square-root domain")
                return a.sqrt()
            if name == "log":
                if a.m.lo <= 0 < a.m.hi:
                    raise _Refine("Uncertain logarithm domain")
                return S(a.log())
            if name == "abs":
                return abs(a)
            if name == "exp":
                return scaled_exp(a.to_ball(k+10))
            if name in functions:
                if name == "log1p" and (1+a).m.lo<=0 < (1+a).m.hi:
                    raise _Refine("Uncertain log1p domain")
                if name == "expm1" and a.e > 5:
                    if a.m.hi < 0 and a.m.hi <= -pow3(a.scale) and a.e > k.bit_length()+1:
                        return S(_B(-pow3(k),1-pow3(k),k))
                    return scaled_exp(a.to_ball(k+10))-1
                extra = max(0,-a.e)*(2 if name=="cosm1" else 1)
                if extra>100000:
                    raise OverflowError("Use a series bound for this small argument")
                result = functions[name](a.to_ball(k+extra+10))
                y = S(result)
                return S(y.m.rescale(k),y.e)
        raise ValueError("Unsupported expression. Use + - * / **, pi or a listed function.")

    def rational(node):
        if isinstance(node, ast.Constant) and isinstance(node.value,str):
            return Fraction(node.value)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op,(ast.UAdd,ast.USub)):
            x = rational(node.operand)
            return -x if isinstance(node.op,ast.USub) else x
        if isinstance(node,ast.BinOp):
            x = rational(node.left)
            if type(node.op) in ops:
                return ops[type(node.op)](x,rational(node.right))
            if isinstance(node.op,ast.Pow):
                b = node.right
                sign = 1
                if isinstance(b,ast.UnaryOp) and isinstance(b.op,(ast.UAdd,ast.USub)):
                    sign = -1 if isinstance(b.op,ast.USub) else 1
                    b = b.operand
                if isinstance(b,ast.Constant) and isinstance(b.value,str):
                    e = sign*int(b.value)
                    if abs(e)*max(x.numerator.bit_length(),x.denominator.bit_length()) <= 1000000:
                        return x**e
        raise NotImplementedError

    try:
        exact = rational(tree) if exact_first else None
    except NotImplementedError:
        exact = None

    def compute(k):
        result = visit(tree,k) if exact is None else S.from_fraction(exact,k)
        return result.to_ball(k) if absolute else result
    return adaptive(compute,digits,min(max_scale,max(64,2*digits+10)),max_scale,absolute)


class _Refine(ArithmeticError):
    pass


def _print_expression(expression, digits=24, max_scale=4096, absolute=False):
    k,v = evaluate(expression,digits,max_scale,absolute=absolute)
    if absolute:
        l,h = v.to_decimal_bounds(digits+2)
        print(f"[{l}, {h}]  ({k} working trits, absolute tolerance)")
        return
    l,h,e = v.scientific(digits+2)
    print(f"[{l}, {h}] * 10^{e}  ({k} working trits)")


def _verify_v3(log):
    S = ScaledTernaryBall
    a = S.from_fraction("1e-3000")
    lo,hi = (a*a).sqrt().to_fraction_bounds()
    assert lo <= _Q(1,10**3000) <= hi and (hi-lo)*10**27 <= lo
    big = scaled_exp(_B.from_int(10**50,120))
    assert big.log().contains_fraction(_Q(10**50))
    log.record("scaled_and_log",True,{"tiny_exponent":-3000,"exp_3_exponent":big.e})

    k,v = evaluate("(1+1e-80)-1",22,exact_first=False)
    assert k>64 and v.to_fraction_bounds()[0] <= _Q(1,10**80) <= v.to_fraction_bounds()[1]
    log.record("adaptive_cancellation",True,{"working_trits":k})

    a = [_B.from_fraction(i-99,3**8,320) for i in range(200)]
    p = polynomial_square(a,method="packed")
    assert p==polynomial_square(a,method="direct") and all(t.lo==t.hi for t in p)
    assert balanced_dot_product(a,a[::-1])==p[199]
    assert hankel_matvec(a,a[:100])[0]==balanced_dot_product(a[:100],a[:100])
    log.record("packed_and_structured",True,{"terms":len(p),"compact_scale":compact_scale(a)[0].scale})

    m = BallMatrix.from_fractions([[2,1],[1,1]],5)
    r = m.lambda_min_bound(32)
    l,h = r["lambda_min_lb_fraction"],r["lambda_min_ub_fraction"]
    assert _Q(3,8)<l<h<_Q(2,5) and l*l-3*l+1>=0 and h*h-3*h+1<=0
    verified = m.solve_verified([3,2])
    assert all(t.contains_fraction(_Q(1)) for t in verified["solution"])
    log.record("spectrum_and_residual",True,{"lower":str(l),"upper":str(h)})

    w = exact_walk(27,[(0,1,2),(0,3,6),(0,9,18)]*10)
    assert w==[_B(1,1,3)]*27
    log.record("walk_forecast",True,{"sites":27,"steps":30,"minimum_trits":3})

    r = find_root(lambda x:x*x-2,1,2,digits=28,derivative=lambda x:2*x)
    l,h=r["root"].to_fraction_bounds()
    assert r["unique"] and l*l<2<h*h and h-l<=_Q(1,10**28)
    integral = integrate(lambda x:x**4,0,1,32,24)
    assert integral.contains_fraction(_Q(1,5))
    log.record("nonlinear_and_integral",True,{"sqrt2":r["root"].to_decimal_bounds(26)})

    grid = [_Q(i,100) for i in range(1,100)]
    sources = [(grid[2],7),(grid[47],11),(grid[48],3)]
    sample = [sum(a*x**j for x,a in sources) for j in range(6)]
    assert recover_decays(sample,3,grid) == sources
    log.record("exact_inverse",True,{"sources":3,"observations":6})


def run_verification(receipt_path: Optional[str] = None, verbose: bool = True) -> bool:
    if not __debug__:
        raise RuntimeError("Verification requires assertions enabled")
    log = ReceiptLog("V3 + Foundations Rev 3/4 + Run 100 Rev 6 + Arithmetic V (G3/G4/G5 PROJ3) Native Verification")

    # 1. Balanced ternary & directed 3^{-k} ball transcendentals
    for n in (-1511, -53, -1, 0, 1, 27, 54, 108, 65536):
        assert trits_to_int(int_to_trits(n)) == n
        assert parse_trits(format_trits(n)) == n
    pi_b = native_pi(64)
    pi_lo, pi_hi = pi_b.to_decimal_bounds(20)
    pi_ok = pi_lo == "3.14159265358979323846" and pi_hi == "3.14159265358979323847"
    assert pi_ok, f"Unexpected pi bounds: {pi_lo}, {pi_hi}"
    e_ln2 = native_exp(native_ln2(64))
    assert e_ln2.contains_fraction(Fraction(2, 1))
    ln_e = native_log(native_exp(TernaryBall.from_fraction(7, 3, 64)))
    assert ln_e.contains_fraction(Fraction(7, 3))
    s1, c1 = native_sin_cos(TernaryBall.from_int(1, 64))
    pyth = s1 * s1 + c1 * c1
    assert pyth.contains_fraction(Fraction(1, 1))
    log.record("layer0_ternary_balls", True, {
        "pi_bounds_20": [pi_lo, pi_hi],
        "exp_ln2_contains_2": True,
        "log_exp_7_over_3_exact": True,
        "sin2_cos2_contains_1": True,
    })

    # 2. Run 79 recurrence, Displays 73/28/70/100, and Eq. (7) injectivity on all 81 words
    c8 = COS_DELTA_SEQ.prefix(8)
    assert c8 == [1, 1, -7, -23, 17, 241, 329, -1511]
    disp_cases = [
        (73, (1, 1, -1, 0), -53, 1, GaussianInt(0, -1)),
        (28, (-1, 1, 1, 0), 11, 11, GaussianInt(0, -1)),
        (70, (0, 0, 0, 1), 27, 27, GaussianInt(0, -1)),
        (100, (0, 0, 0, -1), -27, 27, GaussianInt(0, 1)),
    ]
    for _, word, A_exp, mod54_exp, om_exp in disp_cases:
        A = WorkRegister.work_integer(word)
        assert A == A_exp and A % 54 == mod54_exp and WorkRegister.phase_omega(A) == om_exp
    decoded_ok = 0
    seen_pairs = set()
    for m0 in (-1, 0, 1):
        for m1 in (-1, 0, 1):
            for m2 in (-1, 0, 1):
                for m3 in (-1, 0, 1):
                    w = (m0, m1, m2, m3)
                    enc = WorkRegister.encode_trits(w)
                    seen_pairs.add(enc)
                    assert WorkRegister.decode_trits(enc[0], enc[1], 4) == w
                    decoded_ok += 1
    assert len(seen_pairs) == 81
    log.record("sec2_3_displays_and_eq7_bijection", True, {"c0_to_c7": c8, "bijective_4trit_words": decoded_ok})

    # 3. F_3[i] field, Base-54 wheel, order-36 lag lift, and mod-4 Heisenberg gate
    f3_elems = [F3i(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1)]
    for z in f3_elems:
        if z != F3i(0, 0):
            assert z * z.inv() == F3i(1, 0)
            assert z ** 8 == F3i(1, 0)
    assert Base54Wheel.POWERS[:9] == (1, 5, 25, 17, 31, 47, 19, 41, 43)
    assert Base54Wheel.lag_lift(7) == GaussianInt(1, 0)
    assert GaussianInt(0, 11).pow_mod(36, 54) == GaussianInt(1, 0)
    R = HeisenbergGate(1, 0, 0)
    D = HeisenbergGate(0, 1, 0)
    K = HeisenbergGate(0, 0, 1)
    assert D * R == K * R * D
    assert (R * D) ** 4 == HeisenbergGate(0, 0, 2)
    v0 = tuple(GaussianInt(k + 1, 0) for k in range(9))
    v4 = ((R * D) ** 4).apply_9d(v0)
    assert v4[0] == v0[0] and all(v4[k] == -v0[k] for k in range(1, 9))
    log.record("sec1_3_4_f3i_wheel_heisenberg", True, {"F3i_units_order": 8, "wheel_order": 18, "lag_order": 36, "DR_eq_KRD": True})

    # 4. Mod-108 CRT register, 3-signal meeting (Sec 4B), Stage I (Sec 4J), and 4O lift cycles
    assert WorkRegister.step_mod108(91, 1, 0) == (83, 0)
    assert WorkRegister.step_mod108(64, 1, 1) == (83, 0)
    st = ReceiverState(OctahedronTile(132), B=90, e=0, k=0)
    seq_132 = [st.tile.byte]
    for _ in range(7):
        st, _, _ = st.step()
        seq_132.append(st.tile.byte)
    assert seq_132 == [132, 66, 160, 5, 10, 10, 80, 33]
    assert OctahedronTile(67).rot(2, 1).byte == 134
    assert OctahedronTile(67).rot(2, 3).byte == 41
    assert len(OctahedronTile(67).orbit()) == 24
    acts_A, acts_B = [], []
    sA = ReceiverState(OctahedronTile(138), B=2, e=0, k=7)
    sB = ReceiverState(OctahedronTile(138), B=2, e=0, k=25)
    for _ in range(4):
        sA, aA, _ = sA.step()
        sB, aB, _ = sB.step()
        acts_A.append(aA // 2)
        acts_B.append(aB // 2)
    assert acts_A == [4, 4, 3, 3] and acts_B == [3, 3, 4, 4]
    log.record("sec4a_4o_receiver_mechanics", True, {"stage1_132_seq": seq_132, "liftA_4steps": acts_A, "liftB_4steps": acts_B})

    # 5. Four-bearing identity (C5) on all 81^2 pairs + Case 375 native clock event check
    words = [(a0, a1, a2, a3) for a0 in (-1, 0, 1) for a1 in (-1, 0, 1) for a2 in (-1, 0, 1) for a3 in (-1, 0, 1)]
    for a in words:
        for b in words:
            assert ReciprocalClock.four_bearing_sum(a, b) == ReciprocalClock.gaussian_product(a, b).im
    a375 = (0, -1, 1, 1)
    b375 = (-1, 0, 1, -1)
    eq375 = ReciprocalClock.exact_equilibrium(a375, b375, sigma=1, beta=Fraction(1, 100))
    assert eq375[0] == (Fraction(124, 125), "attracting")
    z_end = ReciprocalClock.simulate_pair_exact_events(
        a375, b375, eps=Fraction(1, 10**6), delta=Fraction(1, 10**8), sigma=1, z0=Fraction(124, 125), n_x_ops=40, scale=48
    )
    assert abs(z_end - TernaryBall.from_fraction(124, 125, 48)).strictly_less(TernaryBall.from_fraction(1, 10**9, 48))
    log.record("sec4c_4e_four_bearing_and_case375", True, {"pairs_checked": 6561, "case375_eq": "124/125 (0.992)", "z_after_40_native_ops": z_end.to_decimal_mid(10)})

    # 6. QP093A conjugate accounts, Partition 6, and certified swap/residual delays
    acc12 = ConjugateAccount(12, 0)
    acc1 = ConjugateAccount(1, 1)
    assert (acc12.M_minus, acc12.M_plus, acc12.M_obs_plus) == (Fraction(15, 1), Fraction(18, 1), Fraction(0, 1))
    assert (acc1.M_minus, acc1.M_plus, acc1.M_obs_plus) == (Fraction(15, 1), Fraction(18, 1), Fraction(143, 8))
    p6_R = [ConjugateAccount(6, g).R_g for g in (0, 1, 2)]
    assert p6_R == [Fraction(-9, 22), Fraction(13, 264), Fraction(277, 3168)]
    delay_4p = ConjugateAccount(8, 0).swap_delay(3, 48).to_decimal_mid(6)
    assert delay_4p == "0.294524"
    log.record("sec4i_4q_accounts_and_delays", True, {"partition6_R_g": [str(r) for r in p6_R], "3pi_over_32": delay_4p})

    # 7. Paired-prime engine: trit bijection, Dirichlet transfer, Sec 13 derivative, Sec 14 X=256 energy
    eng = PairedPrimeEngine.consecutive(1024)
    for n in (1, 5, 7, 55, 65, 5 * 11 * 17):
        w = eng.encode_trit_word(n)
        assert eng.decode_trit_word(w) == n
        assert eng.phase_z(w) * eng.phase_z(w) == GaussianInt(-1 if len(w) % 2 else 1, 0)
    mu256, _ = sieve_mobius_omega(256)
    fP256, _ = eng.generate_fP_and_phases(256)
    mu_inv = PairedPrimeEngine.dirichlet_inverse(mu256, 256)
    h = PairedPrimeEngine.dirichlet_convolve(fP256, mu_inv, 256)
    g = PairedPrimeEngine.dirichlet_inverse(h, 256)
    assert PairedPrimeEngine.dirichlet_convolve(mu256, h, 256) == fP256
    assert PairedPrimeEngine.dirichlet_convolve(fP256, g, 256) == mu256
    d_pair = eng.continuous_weight_derivative(256, Fraction(1, 2), single_primes=False)
    d_sing = eng.continuous_weight_derivative(256, Fraction(1, 2), single_primes=True)
    assert d_pair == Fraction(-29, 1) and d_sing == Fraction(15, 4)
    tr_fwd = eng.overlap_trace(256, reverse=False, exact_fraction=False, scale=48)
    tr_rev = eng.overlap_trace(256, reverse=True, exact_fraction=False, scale=48)
    assert tr_fwd["E_J"].to_decimal_mid(6) == "9.042230"
    assert tr_rev["E_J"].to_decimal_mid(6) == "9.042230"
    assert tr_fwd["sum_a"].to_decimal_mid(6) == "-0.475521"
    assert tr_rev["sum_a"].to_decimal_mid(6) == "-0.652137"
    assert tr_fwd["neg_a"] == 25 and tr_rev["neg_a"] == 23
    M_prefix = [0]
    for n in range(1, 257):
        M_prefix.append(M_prefix[-1] + mu256[n])
    s_hist, H_val = PairedPrimeEngine.binary_history(M_prefix, 16)
    for r in range(1, 17):
        assert abs(M_prefix[r * r] - 3 * r * s_hist[r]) <= 3 * r
    log.record("sec5_14_paired_primes_and_energy", True, {
        "deriv_256_paired": str(d_pair),
        "deriv_256_single": str(d_sing),
        "E_256_fwd": tr_fwd["E_J"].to_decimal_mid(6),
        "sum_a_256_fwd": tr_fwd["sum_a"].to_decimal_mid(6),
        "sum_a_256_rev": tr_rev["sum_a"].to_decimal_mid(6),
        "H_M_16": H_val,
    })

    # 8. General Native Models: Run 100 Hankel scattering norm + Linear solve + RK4 Harmonic Oscillator
    hs_sq = hankel_scattering_hs_norm_sq(n_terms=18, scale=64)
    lo_hs, hi_hs = hs_sq.to_decimal_bounds(13)
    tt_star_lb = (TernaryBall.from_int(1, 64) - hs_sq).to_decimal_bounds(6)[0]
    assert hs_sq.strictly_greater(TernaryBall.from_decimal("0.3713227928427", 64))
    assert hs_sq.strictly_less(TernaryBall.from_decimal("0.3713227928430", 64))
    A_mat = BallMatrix.from_fractions([[3, 1], [1, 2]], 48)
    sol = A_mat.solve([TernaryBall.from_int(9, 48), TernaryBall.from_int(8, 48)])
    assert sol[0].contains_fraction(Fraction(2, 1)) and sol[1].contains_fraction(Fraction(3, 1))
    dt = native_pi(48) / 128
    _, y_osc = native_rk4_integrate(
        lambda t, y: [y[1], -y[0]],
        [TernaryBall.from_int(1, 48), TernaryBall.from_int(0, 48)],
        TernaryBall.from_int(0, 48),
        dt,
        64,
    )
    assert abs(y_osc[0]).strictly_less(TernaryBall.from_fraction(1, 10**7, 48))
    assert abs(y_osc[1] + 1).strictly_less(TernaryBall.from_fraction(1, 10**7, 48))
    log.record("layer3_general_native_models", True, {
        "hankel_HS_sq_bounds": [lo_hs, hi_hs],
        "TT_star_lower_bound": tt_star_lb,
        "oscillator_at_pi_over_2": [y_osc[0].to_decimal_mid(9), y_osc[1].to_decimal_mid(9)],
    })

    # 9. samcalc 2.0 Upgrades: icbrt_floor, to_sci, balanced_product/QuaternionBall,
    #    native_simpson, BallMatrix.ldlt_certify, and 1,024-trit fast transcendentals
    assert icbrt_floor(65536 * 65536) == 1625 and (1625 ** 3 <= 65536 ** 2 < 1626 ** 3)
    q1 = QuaternionBall.from_fractions(Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), 48)
    q2 = QuaternionBall.from_fractions(Fraction(1, 2), Fraction(-1, 2), Fraction(1, 2), Fraction(-1, 2), 48)
    q_chain = balanced_product([q1, q2] * 32)
    assert q_chain.norm_sq().contains_fraction(Fraction(1, 1))
    simp_pi4 = native_simpson(
        lambda x: TernaryBall.from_int(1, 48) / (TernaryBall.from_int(1, 48) + TernaryBall.from_fraction(x * x, 1, 48)),
        Fraction(0, 1), Fraction(1, 1), 32, 48
    )
    assert abs(4 * simp_pi4 - native_pi(48)).strictly_less(TernaryBall.from_fraction(1, 10**8, 48))
    H8 = BallMatrix([[TernaryBall.from_fraction(1, i + j + 1, 64) for j in range(8)] for i in range(8)])
    cert_h8 = H8.lambda_min_bound(bisect_steps=16)
    assert cert_h8["certified_pd"] and cert_h8["lambda_min_lb_fraction"] > Fraction(1, 10**10)
    e_1024 = native_exp(TernaryBall.from_int(1, 1024))
    ln_e_1024 = native_log(e_1024)
    assert ln_e_1024.contains_fraction(Fraction(1, 1)) and ln_e_1024.width_ulps() <= 16
    s_1024, c_1024 = native_sin_cos(TernaryBall.from_int(1, 1024))
    assert (s_1024 * s_1024 + c_1024 * c_1024).contains_fraction(Fraction(1, 1))
    log.record("samcalc_v2_upgrades", True, {
        "icbrt_floor_exact": True,
        "quaternion_balanced_64_unit_norm": True,
        "native_simpson_pi_match": (4 * simp_pi4).to_decimal_mid(10),
        "H8_ldlt_lambda_min_lb": cert_h8["lambda_min_certified_lb"],
        "transcendentals_1024_trits_ulps": ln_e_1024.width_ulps(),
    })

    # 10. samcalc 2.1 Arithmetic V: Z[i][1/3,1/5], exact octave W9 gate, G3/G4/G5 PROJ3 tower,
    #     1,944/1,944 lossless 4-trit W8 <-> I_81 bijection, Period-162 resonator & exact Brick Wall
    # (a) Exact W9 octave gate equivalence on [-3, 3]^4
    for a in range(-3, 4):
        for b in range(-3, 4):
            for c in range(-3, 4):
                for d in range(-3, 4):
                    W = a * a + b * b + c * c + d * d
                    if W == 0:
                        continue
                    L_q = GQ.from_ints(a, b)
                    R_q = GQ.from_ints(c, d)
                    assert w9_octave_gate(L_q, R_q) == (6 * (a * c + b * d) > W)
    # (b) Orbit(67) Pythagorean unitaries in Z[i][1/5] + non-closing U345^k
    orb67 = OctahedronTile(67).orbit()
    norm_cnt: Dict[int, int] = {}
    for b_o in orb67:
        to = OctahedronTile(b_o)
        n2 = to.gaussian_scan().norm_sq()
        norm_cnt[n2] = norm_cnt.get(n2, 0) + 1
        uo = to.pythagorean_unitary()
        assert uo.is_unitary() and uo.is_pure_3_5()
        assert len(to.active_axes()) == 2
    assert norm_cnt == {1: 8, 5: 16}
    seen_u = {GQ_ONE}
    u_cur = GQ_ONE
    for _ in range(64):
        u_cur = u_cur * U345
        assert u_cur.is_unitary() and u_cur.is_pure_3_5() and u_cur not in seen_u
        seen_u.add(u_cur)
    # (c) Ring3kRegister tower (k=2..6), universal inverse 5, exact G5 -> G4 -> G3 homomorphism
    g3, g4, g5 = Ring3kRegister.gear(3), Ring3kRegister.gear(4), Ring3kRegister.gear(5)
    assert (g3.alpha, g3.beta, g3.gamma, g3.N) == (65, 81, 28, 108)
    assert (g4.alpha, g4.beta, g4.gamma, g4.N) == (65, 81, 244, 324)
    assert (g5.alpha, g5.beta, g5.gamma, g5.N) == (389, 729, 244, 972)
    assert g5.alpha % g4.N == g4.alpha and g5.beta % g4.N == g4.beta and g5.gamma % g4.N == g4.gamma
    assert g4.alpha % g3.N == g3.alpha and g4.beta % g3.N == g3.beta and g4.gamma % g3.N == g3.gamma
    # (d) Exhaustive 1,944/1,944 lossless 4-trit W8 <-> I_81 bijection + exact G5 -> G4 -> G3 projection
    w81 = [(a0, a1, a2, a3) for a0 in (-1, 0, 1) for a1 in (-1, 0, 1) for a2 in (-1, 0, 1) for a3 in (-1, 0, 1)]
    for b_p in orb67:
        zp = OctahedronTile(b_p).gaussian_scan()
        seen_c5 = set()
        for w_t in w81:
            c5 = g5.encode_w8_feedback(w_t, zp)
            c4 = g4.encode_w8_feedback(w_t, zp)
            c3 = g3.encode_w8_feedback(w_t, zp)
            assert c5 % 81 == c4 and c4 % 27 == c3
            assert Ring3kRegister.recover_w8_4trit(c5, zp) == w_t
            seen_c5.add(c5)
        assert len(seen_c5) == 81
    # (e) Exact Gear-5 Period-162 (= L) lossless orthogonal resonator on (84, 138)
    orb162 = Ring3kBond(gear_k=5, steer_mode="PROJ3", active_j=True).trace_orbit(138, 46, 0, 84, 62, 0, max_steps=400)
    assert orb162 is not None and orb162["period"] == 162
    assert orb162["writes_L"] == 162 and orb162["writes_R"] == 162
    assert orb162["step_action_twice_set"] == [14] and orb162["total_action_twice"] == 162 * 14
    assert orb162["distinct_uL"] == 162 and orb162["distinct_uR"] == 162
    # (f) Pure Z[i][1/3, 1/5] Brick Wall: exact G3 == G4 == G5 PROJ3 invariance & uniform==none vs local!
    bw_none = ArithVBrickWall(cols=6, gear_k=5, coupling_mode="PROJ3", feedback_mode="none").run(n_ticks=24)
    bw_unif = ArithVBrickWall(cols=6, gear_k=5, coupling_mode="PROJ3", feedback_mode="uniform").run(n_ticks=24)
    bw_g3 = ArithVBrickWall(cols=6, gear_k=3, coupling_mode="PROJ3", feedback_mode="local").run(n_ticks=24)
    bw_g4 = ArithVBrickWall(cols=6, gear_k=4, coupling_mode="PROJ3", feedback_mode="local").run(n_ticks=24)
    bw_g5 = ArithVBrickWall(cols=6, gear_k=5, coupling_mode="PROJ3", feedback_mode="local").run(n_ticks=24)
    assert bw_none["writes_col"] == bw_unif["writes_col"]
    assert bw_g3["writes_col"] == bw_g4["writes_col"] == bw_g5["writes_col"]
    assert bw_g5["opens"] > bw_none["opens"] and bw_g5["distinct_ca_states"] > bw_g3["distinct_ca_states"]
    log.record("arithmetic_v_g345_proj3", True, {
        "octave_gate_exact": True,
        "orbit67_unitaries_in_Z_i_1_5": True,
        "u345_non_closing_64": True,
        "lossless_w8_I81_bijections": 1944,
        "G5_period162_resonator_U162_sweep": [orb162["distinct_uL"], orb162["distinct_uR"]],
        "brickwall_G3_G4_G5_PROJ3_exact_invariance": True,
        "brickwall_local_opens_vs_none": [bw_g5["opens"], bw_none["opens"]],
        "brickwall_G5_closure_states_hit": f"{bw_g5['distinct_ca_states']}/81",
        "brickwall_exact_work_err": "0",
    })

    _verify_v3(log)
    if evaluate("10**1000+1-10**1000",40)[1].to_fraction_bounds() != (1,1):
        raise ArithmeticError("Rational cancellation")
    if alternating_counts(8)[3]!=9 or floor_sum(10**100,2,1)!=10**100*(10**100-2)//4:
        raise ArithmeticError("Research operation verification")
    log.record("v31_research",True,{"alternating_length":8,"three_misses":9})
    if (turn_history(turn_probability("UUDU")) != ("UUDU","DDUD")
            or schedule_ambiguity("01"*5) != 2049
            or one_lie_capacity(49) != 10755932877130
            or sensor_capacity([1]*14) != 54
            or clock_rates(["1/2","5/8","9/16"])["masses"][0] != Fraction(1,16)
            or jump_correlations(8,["1/4","1/2","3/4",1])["correlations"] != (-4,1,0,0)):
        raise ArithmeticError("Observation verification")
    log.record("v32_observation",True,{"operations":7,"history":"UUDU","radii":14})
    experiment=ObservationPlan([(0,0),(0,1),(1,0),(1,1)],targets=[0,0,1,1])
    policy=experiment.adaptive(1)
    if policy['cost']!=3 or not experiment.verify(policy,1):
        raise ArithmeticError("Adaptive observation verification")
    log.record("v33_observation",True,{"faults":1,"cost":3})
    policy=ObservationPlan([(0,),(1,)]).strategy(1)
    clone=Strategy.loads(policy.dumps()).merge(policy)
    if clone.lift(2,[1]*4).get("target")!=1 or weight_price(7,4,4)["adaptive"]!=17:
        raise ArithmeticError("Strategy check")
    if PersistenceBlock.read([1,1,0,1]).repeat(2).total!=10:
        raise ArithmeticError("Boundary check")
    log.record("v34_strategy",True,{"seven_price":17,"policy_nodes":len(clone.plan["policy"])})
    Sg = ScaledGaussianBall.from_fractions
    Sq = ScaledQuaternionBall.from_fractions
    z = Sg('1e-900', '1e-900')
    l,h = (z*z.conj()).re.to_fraction_bounds()
    assert l <= Fraction(2,10**1800) <= h
    q = Sq(0,1,0,0)*Sq(0,0,1,0)
    assert q.z.to_fraction_bounds() == (1,1)
    log.record("scaled_complex_and_quaternion",True,{"norm_decimal_exponent":-1800})

    box = [_B(7*3**79//2, 5*3**79,80)]*2
    solution = solve_system(lambda x:[x[0]**2+x[1]**2-4,x[0]-x[1]],
                            lambda x:[[2*x[0],2*x[1]],[1,-1]],box)
    for t in solution["solution"]:
        lo,hi=t.to_fraction_bounds()
        assert lo**2 <= 2 <= hi**2
    log.record("nonlinear_system",True,{"steps":solution["steps"],"unique":solution["unique"]})

    result = log.save(receipt_path) if receipt_path else log.to_dict()
    if verbose:
        print(f"=== {result['engine']} ===")
        print(f"Zero-float core: {result['zero_float_core']} | Checks: {result['checks_total']} | All passed: {result['all_passed']}")
        for e in result["entries"]:
            status = "PASS" if e["passed"] else "FAIL"
            print(f"  [{status}] {e['check']}: {e['data']}")
        print(f"Receipt SHA-256: {result['sha256']}")
    return bool(result["all_passed"])


# =============================================================================
# LAYER 4: CLI & INTERACTIVE NATIVE REPL
# =============================================================================

def run_repl() -> None:
    print("samcalc 4.3 (zero-float core, 3^{-k} balls). Type 'help' or 'quit'.")
    scale = DEFAULT_SCALE
    while True:
        try:
            line = input("sam> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        parts = line.split()
        cmd = parts[0].lower()
        try:
            if cmd in ("quit", "exit", "q"):
                break
            elif cmd == "help":
                print(
                    "Commands:\n"
                    "  calc EXPR                     Adaptive interval arithmetic, e.g. calc sqrt(2)\n"
                    "  trits <int>                   Convert integer to balanced ternary (+/0/-)\n"
                    "  fromtrits <+-0 string>        Convert balanced ternary string to integer\n"
                    "  wheel <n>                     Base-54 wheel index h(n) and mirror\n"
                    "  encode <m0 m1 ...>            Eq. (7) lossless trit-word encoding\n"
                    "  step108 <B> <e> <m>           Eq. (C2) mod-108 CRT register update\n"
                    "  tile <byte> [axis turns]      Octahedron W8 trits, Z(a), or rotation\n"
                    "  account <p> <g>               QP093A conjugate account & R_g\n"
                    "  primes <X> [fwd|rev]          Paired-prime energy & overlap trace\n"
                    "  pi | ln2 | sqrt <frac> | exp <frac> | log <frac> | sin <frac> | cos <frac>\n"
                    "  hankel [terms]                Run 100 certified Hankel HS norm\n"
                    "  gear <k> [B e m c]            Arithmetic V Ring-3^k CRT gear & step/inverse\n"
                    "  unitary <byte>                Octahedron Z(s)/conj(Z(s)) in Z[i][1/5] & active axes\n"
                    "  gate <Lr Li Rr Ri>            Exact W9 octave gate |L+R|^2 > 2*|L-R|^2\n"
                    "  brickwall [C] [k] [ticks]     Pure Z[i][1/3,1/5] PROJ3 brick wall (err=0)\n"
                    "  verify                        Run full verification suite\n"
                )
            elif cmd == "calc":
                _print_expression(line[len(cmd):].strip())
            elif cmd == "trits":
                n = int(parts[1])
                print(f"{n} = {format_trits(n)} (lsf: {int_to_trits(n)})")
            elif cmd == "fromtrits":
                print(parse_trits(parts[1]))
            elif cmd == "wheel":
                n = int(parts[1])
                h = Base54Wheel.index(n)
                mh = Base54Wheel.mirror(h)
                print(f"{n} mod 54 = {n % 54} -> h={h}, mirror h={mh} (residue {Base54Wheel.residue(mh)})")
            elif cmd == "encode":
                word = [int(x) for x in parts[1:]]
                A = WorkRegister.work_integer(word)
                res, om = WorkRegister.encode_trits(word)
                print(f"A_{len(word)}={A}, mod 3^{len(word)-1}={res}, mod 54={A % 54}, omega={om}")
            elif cmd == "step108":
                Bp, ep = WorkRegister.step_mod108(int(parts[1]), int(parts[2]), int(parts[3]))
                print(f"B'={Bp} (mod 54: {Bp % 54}, mod 4: {Bp % 4}), e'={ep}")
            elif cmd == "tile":
                t = OctahedronTile(int(parts[1]))
                if len(parts) >= 4:
                    nt = t.rot(int(parts[2]), int(parts[3]))
                    print(f"byte {t.byte} -> {nt.byte}, trits={nt.trits()}, Z={nt.gaussian_scan()}")
                else:
                    print(f"byte={t.byte} ({t.byte:08b}), trits={t.trits()}, Z={t.gaussian_scan()}")
            elif cmd == "account":
                acc = ConjugateAccount(int(parts[1]), int(parts[2]))
                print(f"P={acc.P}, Q={acc.Q}, M-={acc.M_minus}, M+={acc.M_plus}, G={acc.G}, R_g={acc.R_g}")
            elif cmd == "primes":
                X = int(parts[1])
                rev = len(parts) > 2 and parts[2].lower().startswith("r")
                tr = PairedPrimeEngine.consecutive(X).overlap_trace(X, reverse=rev, scale=48)
                print(f"X={X} ({tr['order']}): pairs={tr['pairs_used']}, E_J={tr['E_J'].to_decimal_mid(8)}, sum_a={tr['sum_a'].to_decimal_mid(8)}, sum_b={tr['sum_b'].to_decimal_mid(8)}, neg_a={tr['neg_a']}")
            elif cmd == "pi":
                print(native_pi(scale))
            elif cmd == "ln2":
                print(native_ln2(scale))
            elif cmd == "sqrt":
                print(TernaryBall.from_decimal(parts[1], scale).sqrt())
            elif cmd == "exp":
                print(native_exp(TernaryBall.from_decimal(parts[1], scale)))
            elif cmd == "log":
                print(native_log(TernaryBall.from_decimal(parts[1], scale)))
            elif cmd == "sin":
                print(native_sin(TernaryBall.from_decimal(parts[1], scale)))
            elif cmd == "cos":
                print(native_cos(TernaryBall.from_decimal(parts[1], scale)))
            elif cmd == "hankel":
                nt = int(parts[1]) if len(parts) > 1 else 18
                hs = hankel_scattering_hs_norm_sq(nt, 64)
                print(f"||H||_HS^2 = {hs}, TT* >= {(TernaryBall.from_int(1, 64) - hs).to_decimal_bounds(8)[0]} I")
            elif cmd == "gear":
                gk = int(parts[1])
                reg = Ring3kRegister.gear(gk)
                if len(parts) >= 5:
                    Bv, ev, mv = int(parts[2]), int(parts[3]), int(parts[4])
                    cv = int(parts[5]) if len(parts) >= 6 else 0
                    Bp, ep = reg.step(Bv, ev, mv, cv)
                    Bi, ei = reg.invert(Bp, ep, mv, cv)
                    print(f"Gear {gk} (mod {reg.N}): ({Bv},{ev},m={mv},c={cv}) -> B'={Bp}, e'={ep} | inv=({Bi},{ei})")
                else:
                    print(f"Gear {gk}: M=3^{gk}={reg.M}, N={reg.N}, alpha={reg.alpha} (inv=5), beta={reg.beta}, gamma={reg.gamma}, |U|={reg.unit_size}, |I|={reg.ideal_size}")
            elif cmd == "unitary":
                t = OctahedronTile(int(parts[1]))
                print(f"byte={t.byte}, Z={t.gaussian_scan()}, u(s)={t.pythagorean_unitary()}, active_axes={t.active_axes()}")
            elif cmd == "gate":
                Lq = GQ(Fraction(parts[1]), Fraction(parts[2]))
                Rq = GQ(Fraction(parts[3]), Fraction(parts[4]))
                ep, em = (Lq + Rq).norm_sq(), (Lq - Rq).norm_sq()
                print(f"W9 octave gate: {'OPEN' if w9_octave_gate(Lq, Rq) else 'CLOSED'} (|L+R|^2={ep}, 2*|L-R|^2={2*em})")
            elif cmd == "brickwall":
                cols = int(parts[1]) if len(parts) >= 2 else 6
                gk = int(parts[2]) if len(parts) >= 3 else 5
                tks = int(parts[3]) if len(parts) >= 4 else 24
                bw = ArithVBrickWall(cols=cols, gear_k=gk, coupling_mode="PROJ3", feedback_mode="local").run(n_ticks=tks)
                print(f"2x{cols} Gear {gk} PROJ3 ({tks}t): opens={bw['opens']}, writes={bw['writes']}, ca={bw['distinct_ca_states']}/{bw['ideal_capacity']}, err={bw['exact_work_err']}, pure35={bw['pure_Z_i_1_3_1_5']} ({bw['max_den_bits']}b)")
            elif cmd == "verify":
                run_verification()
            else:
                print(f"Unknown command '{cmd}'. Type 'help'.")
        except Exception as exc:
            print(f"Error: {exc}")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="samcalc 4.3 — arbitrary-precision ternary interval calculator",
        epilog="Also available: --experiments, --experiment COMMAND, --replay-experiment FILE, pi-job --help. Expressions: pi, abs, sqrt, exp, log, sin, cos, log1p, expm1, cosm1, + - * / **. "
               "Example: --calc 'sqrt(2)' --digits 60")
    parser.add_argument("--version", action="version", version="samcalc "+__version__)
    parser.add_argument("--calc", metavar="EXPR", help="Evaluate an interval expression with automatic precision")
    parser.add_argument("--digits", type=int, default=24, help="Relative precision target for --calc")
    parser.add_argument("--absolute",action="store_true",help="Use an absolute width target near zero")
    parser.add_argument("--max-scale", type=int, default=4096, help="Working trit ceiling for --calc")
    parser.add_argument("--verify", action="store_true", help="Run full verification suite")
    parser.add_argument("--receipt", type=str, default=None, help="Save verification JSON receipt to path")
    parser.add_argument("--gear", type=int, default=None, help="Print Arithmetic V Ring-3^k CRT gear parameters")
    parser.add_argument("--repl", action="store_true", help="Launch interactive native calculator REPL")
    args = parser.parse_args(argv)

    if args.calc is not None:
        try:
            _print_expression(args.calc,args.digits,args.max_scale,args.absolute)
        except (ValueError, TypeError, ArithmeticError, SyntaxError) as exc:
            parser.error(str(exc))
        return 0
    if args.gear is not None:
        reg = Ring3kRegister.gear(args.gear)
        print(f"Gear {reg.gear_k}: M=3^{reg.gear_k}={reg.M}, N=4*M={reg.N} | alpha={reg.alpha} (inv=5), beta={reg.beta}, gamma={reg.gamma} | |U|={reg.unit_size}, |I|={reg.ideal_size}")
        return 0
    if args.verify or args.receipt:
        ok = run_verification(receipt_path=args.receipt, verbose=True)
        return 0 if ok else 1
    if args.repl or len(sys.argv) == 1:
        run_repl()
        return 0
    return 0



# SAMcalc 3.1 research operations
from bisect import bisect_left, bisect_right
from itertools import product
from collections import Counter
from math import lcm, comb

_digits = (-1, 0, 1)

def _intball(x):
    return _B.from_int(x, 0)


def _parameters(n, d):
    if min(n, d) < 1:
        raise ValueError("Positive width and channel count required")
    if d <= n:
        return [pow3((i+1)*n//d-i*n//d) for i in range(d)], [(i, False) for i in range(d)]
    q, r = divmod(d, n)
    return [3]*n, [(i, False) for _ in range(q) for i in range(n)] + [
        (i, True) for i in range(n) if (i+1)*r//n > i*r//n]


def compatible_words(width, bands):
    """Signed cyclic channels in high-first order. None erases one channel."""
    tests = _intervals(width, list(bands))
    counts = _hist(tests)
    misses, word = _nearest(tests)
    if not counts[misses] or sum(counts) != 3**width:
        raise ArithmeticError("Inconsistent population")
    return dict(counts=counts, misses=misses, witness=word, ties=counts[misses])


class BandPlan:
    """Compile reusable paired scans for rational endpoints scaled by 3**n and floored."""
    def __init__(self, pairs):
        self.bands = tuple((_rational(a), _rational(b)) for a,b in pairs)
        if not self.bands or any(a>b for a,b in self.bands):
            raise ValueError("Expected ordered inclusive bands")
        self.scans = _scans(self.bands)

    def counts(self, schedule):
        schedule = tuple(schedule)
        if not schedule or any(type(i)!=int or not 0<=i<len(self.bands) for i in schedule):
            raise ValueError("Expected a nonempty sequence of band indices")
        return _scan_hist(self.scans, schedule)

    def export(self):
        left,right,edges,sizes = self.scans
        return dict(bands=[[str(a),str(b)] for a,b in self.bands],
                    left=left,right=right,edges=edges,sizes=sizes,version=__version__)


def walk_digits(m, multiplicities, k):
    """THREE-64–66. Normalized numerator residues, in a repeated block."""
    _menus(m, multiplicities)
    if type(k)!=int or k<1 or any(type(v)!=int or v<=0 for v in multiplicities.values()):
        raise ValueError("Positive integer widths and multiplicities required")
    scale, block = _guard_walk(m, multiplicities, k)
    return dict(scale=scale, width=k, sites=m, repeat=m//len(block), residues=block)


def probability_pair(steps, scale=256, initial=Fraction(1,2)):
    """Positive majority (1), all (0), any (2) recurrences for independent triples."""
    x = _rational(initial)
    if not 0<=x<=1:
        raise ValueError("Expected a probability")
    p,q = (ScaledTernaryBall.from_fraction(v,scale) for v in (x,1-x))
    for d in steps:
        if d==0:
            p,q=p**3,q*(q*q+3*p*q+3*p*p)
        elif d==2:
            q,p=q**3,p*(p*p+3*p*q+3*q*q)
        elif d==1:
            p,q=p*p*(p+3*q),q*q*(q+3*p)
        else:
            raise ValueError("Expected 0, 1 or 2")
    return p,q


def floor_moments(n,m,a,b=0,degree=3):
    """Sum x**i floor((ax+b)/m)**j over 0 <= x < n for i+j <= degree.
    Iterative Euclidean descent in the binomial basis, after TWO-75.
    """
    if any(type(t)!=int for t in (n,m,a,b,degree)) or min(n,degree)<0 or m<=0:
        raise ValueError("Integer inputs, n and degree nonnegative, m positive")
    stack=[]
    while True:
        A,a=divmod(a,m)
        B,b=divmod(b,m)
        y=(a*(n-1)+b)//m if n else 0
        stack.append((n,A,B,y))
        if not y:
            break
        n,m,a,b=y,a,m,m-b+a-1

    def choose(x,j):
        return comb(x,j) if x>=0 else (-1)**j*comb(j-x-1,j)

    moments={}
    while stack:
        n,A,B,y=stack.pop()
        vals={(i,0):comb(n,i+1) for i in range(degree+1)}
        for i in range(degree):
            for j in range(1,degree+1-i):
                vals[i,j]=vals[i,0]*comb(y,j)-moments.get((j-1,i+1),0)
        moments=vals.copy()
        if A or B:
            for i,j in vals:
                if not j:
                    continue
                total=0
                for q in range(j+1):
                    seq=[comb(x,i)*choose(A*x+B,j-q) for x in range(i+j-q+1)]
                    for p in range(len(seq)):
                        total+=seq[0]*vals[p,q]
                        seq=[v-u for u,v in zip(seq,seq[1:])]
                moments[i,j]=total
    # x^i = sum_p p! S(i,p) binom(x,p)
    coeff=[[1]]
    for i in range(1,degree+1):
        prev=coeff[-1]+[0]
        coeff.append([0]+[p*(prev[p]+prev[p-1]) for p in range(1,i+1)])
    return {(i,j):sum(u*v*moments[p,q] for p,u in enumerate(coeff[i])
                      for q,v in enumerate(coeff[j])) for i,j in moments}


def floor_sum(n,m,a,b=0):
    return floor_moments(n,m,a,b,1)[0,1]


@dataclass(frozen=True)
class PackedPolynomial:
    value: int
    length: int
    bound: int
    signed: bool

    @property
    def radix(self):
        r=3
        while r <= (2 if self.signed else 1)*self.bound:
            r*=3
        return r

    def unpack(self):
        x,r=self.value,self.radix
        result=[]
        for _ in range(self.length):
            x,y=divmod(x,r)
            if self.signed and y>r//2:
                x,y=x+1,y-r
            if abs(y)>self.bound:
                raise ArithmeticError("Coefficient outside declared bound")
            result.append(y)
        if x:
            raise ArithmeticError("Packed value exceeds width")
        return result


def pack_polynomial(coeffs,bound,signed=True):
    coeffs=list(coeffs)
    if type(bound)!=int or bound<0 or any(type(x)!=int or abs(x)>bound or
                                         (not signed and x<0) for x in coeffs):
        raise ValueError("Invalid coefficient or bound")
    r=PackedPolynomial(0,len(coeffs),bound,signed).radix
    value=0
    for x in reversed(coeffs):
        value=value*r+x
    return PackedPolynomial(value,len(coeffs),bound,signed)


def packed_product(a,b):
    a,b=list(a),list(b)
    if not a or not b:
        return []
    u,v=max(map(abs,a)),max(map(abs,b))
    bound=max(u,v,min(len(a),len(b))*u*v)
    value=pack_polynomial(a,bound).value*pack_polynomial(b,bound).value
    return PackedPolynomial(value,len(a)+len(b)-1,bound,True).unpack()


def recurrence_stream(initial, rule):
    """rule(n) gives (oldest-first integer weights, divisor) for output index n."""
    window=list(initial)
    if not window or any(type(x)!=int for x in window):
        raise ValueError("Integer seeds required")
    yield from window
    n=len(window)
    while True:
        weights,d=rule(n)
        weights=tuple(weights)
        if len(weights)!=len(window) or type(d)!=int or not d or any(type(x)!=int for x in weights):
            raise ValueError("Invalid recurrence")
        x,r=divmod(sum(u*v for u,v in zip(window,weights)),d)
        if r:
            raise ArithmeticError(f"Inexact division at index {n}")
        yield x
        window=window[1:]+[x]
        n+=1


def polynomial_batch(coeffs, points, digits=24, limit=4096, *, absolute=True):
    """Ascending coefficients. Independent adaptive Horner enclosures per point."""
    coeffs=list(map(_rational,coeffs))
    for point in points:
        x=_rational(point)
        def compute(k):
            t=_B.from_fraction(x,scale=k)
            y=_B.from_int(0,k)
            for c in reversed(coeffs):
                y=y*t+_B.from_fraction(c,scale=k)
            return y
        yield adaptive(compute,digits,min(64,limit),limit,absolute)


def walk_summary(m, steps):
    """THREE-02 per-level continuation invariant. None denotes a covered level."""
    rows=_menus(m,steps)
    a=d=0
    out=[]
    q=1
    while q<m:
        splits=[len({x%(3*q) for x in row}) for row in rows if len({x%q for x in row})==1]
        a+=sum(r>1 for r in splits)
        d+=q*sum(r-1 for r in splits)
        out.append(None if 3 in splits else (2*q*a-d,int(d<q)))
        q*=3
    return tuple(out)


def continuation_scale(summary, steps):
    a=len(summary)
    other=walk_summary(3**a,steps)
    for j in reversed(range(a)):
        if other[j] is None or summary[j] is None:
            continue
        q=3**j
        l=2*q
        s,b=summary[j]
        t,c=other[j]
        return a-1-j+(s+t+q+l-1)//l-int(b and c and (-s)%l+(-t)%l<q)
    return a


def carry_step(carry, pair, rotation=U345):
    """One low-first Gaussian digit. Return next exact carry and emitted digit."""
    if len(pair)!=2 or any(x not in _digits for x in pair):
        raise ValueError("Expected two balanced trits")
    def project(x):
        if x.denominator%3==0:
            raise ValueError("Denominator must be invertible modulo three")
        return bal3(x.numerator*x.denominator)
    z=carry+rotation*GaussianRational.from_ints(*pair)
    y=GaussianRational.from_ints(project(z.re),project(z.im))
    return (z-y)/3,y


def carry_table(rotation=U345, limit=10000):
    """Breadth-first states and transition indices in lexicographic trit-pair order."""
    states=[GaussianRational.from_ints(0)]
    index={states[0]:0}
    rows=[]
    for c in states:
        row=[]
        for pair in product(_digits,repeat=2):
            t,_=carry_step(c,pair,rotation)
            if t not in index:
                if len(states)>=limit:
                    raise OverflowError("State budget exceeded. Use carry_step.")
                index[t]=len(states)
                states.append(t)
            row.append(index[t])
        rows.append(row)
    return states,rows


@dataclass(frozen=True)
class Phase9:
    """Q[z]/(z^6+z^3+1) in ascending powers of exp(2 pi i/9)."""
    coeffs: tuple

    def __post_init__(self):
        c=list(map(_rational,self.coeffs))
        while len(c)>6:
            x=c.pop()
            c[-3]-=x
            c[-6]-=x
        object.__setattr__(self,'coeffs',tuple(c+[Fraction(0)]*(6-len(c))))

    @classmethod
    def root(cls,j=1):
        return cls([0]*(j%9)+[1])

    def __add__(self,other):
        if not isinstance(other,Phase9):
            other=Phase9([other])
        return Phase9([a+b for a,b in zip(self.coeffs,other.coeffs)])

    __radd__=__add__

    def __neg__(self):
        return Phase9([-c for c in self.coeffs])

    def __sub__(self,other):
        return self+(-other)

    def __mul__(self,other):
        if not isinstance(other,Phase9):
            return Phase9([x*_rational(other) for x in self.coeffs])
        out=[Fraction(0)]*11
        for i,x in enumerate(self.coeffs):
            for j,y in enumerate(other.coeffs):
                out[i+j]+=x*y
        return Phase9(out)

    __rmul__=__mul__

    def embed(self,k):
        if math.gcd(k,9)!=1:
            raise ValueError("Embedding must preserve primitive roots")
        return sum((self.root(i*k)*x for i,x in enumerate(self.coeffs)),Phase9([]))

    def conjugate(self):
        return self.embed(-1)

    def is_zero(self):
        return not any(self.coeffs)

    def parallel(self,other):
        if self.is_zero() or other.is_zero():
            raise ValueError("Zero has no direction")
        z=self*other.conjugate()
        return z==z.conjugate()

    def ball(self,scale=DEFAULT_SCALE):
        k=scale+12
        x=y=_B.from_int(0,k)
        for i,c in enumerate(self.coeffs):
            if c:
                s,t=native_sin_cos(native_pi(k)*(2*i)/9)
                x,y=x+t*c,y+s*c
        return GaussianBall(x.rescale(scale),y.rescale(scale))


def native_atan2(y,x,scale=DEFAULT_SCALE):
    """Enclose the principal angle for a rectangle excluding origin and branch cut."""
    def ends(v):
        return v.to_fraction_bounds() if isinstance(v,_B) else (_rational(v),)*2
    a,b=ends(x)
    c,d=ends(y)
    if a<=0<=b and c<=0<=d:
        raise ValueError("Possible origin")
    if a<0 and c<0<=d:
        raise ValueError("Crosses the negative real branch cut")
    k=scale+16
    pi=native_pi(k)
    def positive(t):
        if t>1:
            return pi/2-positive(1/t)
        if t>Fraction(1,2):
            return pi/4-positive((1-t)/(1+t))
        u=_B.from_fraction(t,scale=k)
        factor=-(u*u)
        acc=_B.from_int(0,k)
        # Alternating-series remainder <= (1/2)^(2k+1) <= 3^-k.
        for i in reversed(range(k)):
            acc=acc*factor+_B.from_fraction(1,2*i+1,k)
        return u*acc+_B(-1,1,k)
    def angle(x,y):
        if x==0:
            return pi/2 if y>0 else -pi/2
        t=positive(abs(y/x))
        if x<0:
            t=pi-t
        return -t if y<0 else t
    corners=[angle(x,y) for x,y in product((a,b),(c,d))]
    return _B(min(t.lo for t in corners),max(t.hi for t in corners),k).rescale(scale)


def posterior_query(weights):
    """Exact weighted median threshold over ordered hypotheses, ties to lower cut."""
    w=list(map(_rational,weights))
    total=sum(w)
    if len(w)<2 or min(w)<0 or not total:
        raise ValueError("Need two or more nonnegative weights of positive sum")
    left=0
    cuts=[]
    for i,x in enumerate(w[:-1]):
        left+=x
        cuts.append((abs(total-2*left),i,left))
    _,cut,left=min(cuts)
    return dict(cut=cut,yes=left,no=total-left,posterior=[x/total for x in w])


def decision_tree(weights, rounds):
    """Minimum expected remaining list length under ordered, noiseless binary cuts."""
    from functools import lru_cache
    w=list(map(_rational,weights))
    if not w or min(w)<0 or not sum(w) or type(rounds)!=int or rounds<0:
        raise ValueError("Invalid weights or depth")
    prefix=[Fraction(0)]
    for x in w:
        prefix.append(prefix[-1]+x)
    @lru_cache(None)
    def plan(i,j,r):
        if j-i==1 or r==0:
            return (prefix[j]-prefix[i])*(j-i),(i,j)
        def split(h):
            a,l=plan(i,h,r-1)
            b,t=plan(h,j,r-1)
            return a+b,(h,l,t)
        return min((split(h) for h in range(i+1,j)),key=lambda x:x[0])
    cost,tree=plan(0,len(w),min(rounds,len(w).bit_length()))
    return cost/prefix[-1],tree


def transfer_recurrence(matrix, start):
    """First exact Krylov dependence, with vectors proving the relation for all shifts."""
    a=[list(map(_rational,row)) for row in matrix]
    v=list(map(_rational,start))
    n=len(v)
    if not n or len(a)!=n or any(len(row)!=n for row in a):
        raise ValueError("Square matrix and matching vector required")
    basis={}
    vectors=[]
    for i in range(n+1):
        vectors.append(tuple(v))
        row=v[:]
        relation=[Fraction(0)]*(n+1)
        relation[i]=Fraction(1)
        for pivot,(u,c) in basis.items():
            t=row[pivot]
            row=[x-t*y for x,y in zip(row,u)]
            relation=[x-t*y for x,y in zip(relation,c)]
        if not any(row):
            return dict(order=i,weights=[-x for x in relation[:i]],vectors=vectors)
        pivot=next(j for j,x in enumerate(row) if x)
        d=row[pivot]
        basis[pivot]=([x/d for x in row],[x/d for x in relation])
        v=[sum(x*y for x,y in zip(r,v)) for r in a]
    raise ArithmeticError("Missing dependence")


def signed_readings(word, channels=None):
    """High first. With more channels than trits, repeat and add auxiliary views."""
    n=len(word)
    rad,meta=_parameters(n,n if channels is None else channels)
    blocks=[]
    p=0
    for r in rad:
        k=len(int_to_trits(r))-1
        blocks.append(trits_to_int(word[p:p+k][::-1]))
        p+=k
    out=[]
    for i,aux in meta:
        v=0
        for offset in range(len(rad)):
            j=(i+offset)%len(rad)
            sign=-1 if (j>i) != (aux and j!=i) else 1
            v=v*rad[j]+sign*blocks[j]
        out.append(v)
    return out


def recover_word(width, readings, tolerance=0, faults=0):
    if any(type(x)!=int or x<0 for x in (tolerance,faults)):
        raise ValueError("Expected nonnegative integer budgets")
    readings=list(readings)
    result=compatible_words(width,[None if x is None else (x-tolerance,x+tolerance)
                                   for x in readings])
    count=sum(result["counts"][:faults+1])
    prediction=signed_readings(result["witness"],len(readings))
    result.update(feasible=count,word=result["witness"] if count==1 else None,
                  residuals=[None if x is None else x-y for x,y in zip(readings,prediction)])
    return result


def poisson_tails(mean, cuts, scale=128):
    """P(X>k), sorted-cut reuse. Enclose at both endpoints by monotonicity."""
    bounds=mean.to_fraction_bounds() if isinstance(mean,_B) else (_rational(mean),)*2
    cuts=list(cuts)
    if bounds[0]<0 or any(type(k)!=int for k in cuts):
        raise ValueError("Nonnegative mean and integer thresholds required")
    def tails(x):
        # Scaled terms keep tiny starting masses even at large means.
        p=scaled_exp(_B.from_fraction(-x,scale=scale+16))
        cdf=p
        out={}
        i=0
        for k in sorted(set(cuts)):
            while i<k:
                i+=1
                p=p*Fraction(x,i)
                cdf=cdf+p
            out[k]=(_B.from_int(1,scale)-cdf.to_ball(scale) if k>=0 else _B.from_int(1,scale))
        return out
    lo,hi=map(tails,bounds)
    return [_B(max(0,lo[k].lo),min(pow3(scale),hi[k].hi),scale) for k in cuts]


def precision_report(expression,digits=24,max_scale=4096,*,absolute=False):
    k,v=evaluate(expression,digits,max_scale,absolute=absolute)
    b=v if absolute else v.m
    e=0 if absolute else v.e
    return dict(expression=expression,version=__version__,digits=digits,absolute=absolute,
                work=k,lo=b.lo,hi=b.hi,width=b.hi-b.lo,unit_exponent=e-b.scale)


def export_record(path, operation, inputs, result):
    """Lossless tagged JSON, hexadecimal integers avoid large decimal conversion limits."""
    import dataclasses
    def encode(x):
        if x is None or isinstance(x,(str,bool)):
            return x
        if isinstance(x,int):
            return {"integer":hex(x)}
        if isinstance(x,Fraction):
            return {"rational":[hex(x.numerator),hex(x.denominator)]}
        if dataclasses.is_dataclass(x):
            return {"type":type(x).__name__,"fields":encode(vars(x))}
        if isinstance(x,dict):
            return {"pairs":[[encode(k),encode(v)] for k,v in x.items()]}
        if isinstance(x,(list,tuple)):
            return {type(x).__name__:[encode(v) for v in x]}
        raise TypeError(type(x).__name__)
    data=json.dumps(dict(engine=__version__,python=sys.version,operation=operation,
                         inputs=encode(inputs),result=encode(result)),sort_keys=True).encode()
    with open(path,"xb") as f:
        f.write(data)
    return hashlib.sha256(data).hexdigest()


def rounding_schedule(values):
    """Unbiased exact integer allocations via a shared rational offset."""
    values=list(map(_rational,values))
    if not values or min(values)<0 or sum(values)%1:
        raise ValueError("Nonnegative rational populations with integer sum required")
    period=lcm(*(x.denominator for x in values))
    sums=[0]
    for x in values:
        sums.append(sums[-1]+int(x*period))
    cuts=sorted({(-x)%period for x in sums}|{period})
    blocks=[]
    for a,b in zip(cuts,cuts[1:]):
        rounded=[(x+a)//period for x in sums]
        blocks.append((a,b,[v-u for u,v in zip(rounded,rounded[1:])]))
    return dict(period=period,blocks=blocks)


def sampling_error(bits,sizes):
    """All q phases, count ones on a systematic sample of m among q positions."""
    q=len(bits)
    if not q or any(x not in (0,1) for x in bits):
        raise ValueError("Expected a binary circular record")
    runs=sum(x and not bits[i-1] for i,x in enumerate(bits)) or int(all(bits))
    out={}
    for m in sizes:
        if type(m)!=int or not 1<=m<=q:
            raise ValueError("Sample size outside record")
        counts=[sum(bits[(j+i*q)//m] for i in range(m)) for j in range(q)]
        errors=[q*x-m*sum(bits) for x in counts]
        out[m]=dict(mse=Fraction(sum(x*x for x in errors),q**3),
                    worst=Fraction(max(map(abs,errors)),q))
    return dict(runs=runs,by_size=out)


def update_threshold(weights, cut, answer, flip):
    """Independent symmetric response errors. Yes means index <= cut."""
    flip=_rational(flip)
    w=list(map(_rational,weights))
    if type(answer)!=bool or not 0<=flip<=1 or not 0<=cut<len(w)-1 or min(w)<0:
        raise ValueError("Invalid reply model")
    v=[x*((1-flip) if (i<=cut)==answer else flip) for i,x in enumerate(w)]
    z=sum(v)
    if not z:
        raise ValueError("Impossible observation")
    return [x/z for x in v]


def bounded_replies(size,replies,budget):
    """Return all ordered indices compatible with at most budget false answers."""
    if type(size)!=int or size<1 or type(budget)!=int or budget<0:
        raise ValueError("Invalid size or budget")
    replies=list(replies)
    if any(type(a)!=bool or type(c)!=int or not 0<=c<size-1 for c,a in replies):
        raise ValueError("Invalid reply")
    return [i for i in range(size) if sum((i<=c)!=a for c,a in replies)<=budget]

# DRX-000115 THREE/guard.py
def _walk_weight(row,m):
    b=1
    while b<m and len({x%(3*b) for x in row})==1:b*=3
    return 0 if b==m else b*(len({x%(3*b) for x in row})-1)

def _guard_walk(m,H,k,guard=2):
    assert k>=1 and m>=1 and all(len(row)==3 and n>0 for row,n in H.items())
    L=1
    while L<m:L*=3
    assert L==m
    top=0
    while m>1 and any(_walk_weight(row,m)==2*(m//3) for row in H):
        m//=3
        top+=1
    if m==1:return top,[1]
    q=m//3
    mod=3**(k+guard)
    def val(d):return max(0,(d-q)//(2*q))
    def times(x,y):
        a,u=x
        b,v=y
        loss=val(a+b)-val(a)-val(b)
        div=3**loss
        raw=circulant_matvec([_B.from_int(z,0) for z in u],[_B.from_int(z,0) for z in v])
        if not all(z.lo%div==0 for z in raw):raise ArithmeticError('lost divisibility')
        return a+b,[z.lo//div%mod for z in raw]
    def power(x,n):
        acc=None
        while n:
            if n%2:acc=x if acc is None else times(x,acc)
            n//=2
            if n:x=times(x,x)
        return acc
    items=[]
    translation=0
    active=0
    for row,n in H.items():
        d=_walk_weight(row,m)
        if not d:
            translation+=row[0]*n
            continue
        active+=n
        c=Counter(x%m for x in row)
        items.append(power((d,[c[i] for i in range(m)]),n))
    d,v=balanced_product(items,times) if items else (0,[1]+[0]*(m-1))
    return top+active-val(d),[v[(i-translation)%m]%(3**k) for i in range(m)]


# DRX-000115 FOUR/ledger.py
def _intervals(n,bands):
    """Return tests grouped by starting trit. Each test is a union of _intervals."""
    rad,meta=_parameters(n,len(bands))
    tests=[[] for _ in range(n)]
    N=pow3(n)
    offsets=[]
    p=0
    for m in rad:
        offsets.append(p)
        p+=len(int_to_trits(m))-1
    for (i,aux),band in zip(meta,bands):
        if band is None: continue
        l,h=band
        if any(type(x)!=int for x in (l,h)) or h<l: raise ValueError('integer band')
        l=max(l,-(N//2))
        h=min(h,N//2)
        union=[]
        if l<=h:
            if aux:
                union=[(l,h)]
            else:
                H=N//rad[i]
                # Each leading block v gives one reversed run of H integers.
                a=(l+H//2)//H
                b=(h+H//2)//H
                for v in sorted({a,b}):
                    union.append((max(H*v-H//2,2*H*v-h),min(H*v+H//2,2*H*v-l)))
                if b>a+1:
                    union.append((H*(a+1)-H//2,H*(b-1)+H//2))
        tests[offsets[i]].append(union)
    return tests

def _graph(tests):
    n=len(tests)
    N=pow3(n)
    R=N+1
    H=N//3
    # Coordinates below are twice the true coordinate, so cuts are odd.
    seeds=[{-N,N,-H,H} for _ in range(n)]
    for j,row in enumerate(tests):
        for u in row:
            for l,h in u: seeds[j].update((2*l-1,2*h+1))
    cuts=[set() for _ in range(n)]
    for j,row in enumerate(seeds):
        for z in row:
            for t in range(2*n):
                cuts[(j+t)%n].update((z,-z))
                z=(3*z+R)%(2*R)-R
    cuts=list(map(sorted,cuts))
    graph=[]
    for j,row in enumerate(cuts):
        nxt=cuts[(j+1)%n]
        layer=[]
        for l,h in zip(row,row[1:]):
            x=(l+1)//2
            miss=sum(not any(a<=x<=b for a,b in u) for u in tests[j])
            digit=(x+H//2)//H
            left=3*l-2*R*digit
            right=3*h-2*R*digit
            i=bisect_left(nxt,left)
            end=bisect_right(nxt,right)-1
            layer.append((miss,digit,range(i,end)))
        graph.append(layer)
    return cuts,graph

def _hist(tests):
    """SAMcalc exact arithmetic. One ternary slot per coefficient."""
    cuts,g=_graph(tests)
    n=len(g)
    base=pow3(n+1)
    d=sum(map(len,tests))
    powers={i:_intball(pow3((n+1)*i)) for i in range(d+1)}
    total=_intball(0)
    for start in range(len(g[0])):
        cur={start:_intball(1)}
        for layer in g:
            dest={}
            for i,v in cur.items():
                miss,_,out=layer[i]
                if miss: v=v*powers[miss]
                for j in out:
                    dest[j]=dest[j]+v if j in dest else v
            cur=dest
        target=len(g[0])-1-start
        if target in cur: total=total+cur[target]
    assert total.lo==total.hi and total.scale==0
    z=total.lo
    ans=[]
    for i in range(d+1):
        z,t=divmod(z,base)
        ans.append(t)
    assert z==0 and sum(ans)==pow3(n)
    return ans

def _nearest(tests):
    """One minimizing word, not necessarily unique."""
    _,g=_graph(tests)
    best=(sum(map(len,tests))+1,())
    for start in range(len(g[0])):
        cur={start:(0,())}
        for layer in g:
            dest={}
            for i,(cost,a) in cur.items():
                miss,digit,out=layer[i]
                v=cost+miss,a+(digit,)
                for j in out:
                    if j not in dest or v<dest[j]: dest[j]=v
            cur=dest
        target=len(g[0])-1-start
        if target in cur: best=min(best,cur[target])
    return best


# DRX-000115 FOUR/compilebands.py
def _cap(x,q):
    return max(-2*q,min(2*q,x))
def _close(initial,step):
    V=[initial]
    indices={initial:0}
    transitions=[]
    for state in V:
        row=[]
        for x in _digits:
            t=step(state,x)
            if t not in indices:
                indices[t]=len(V)
                V.append(t)
            row.append(indices[t])
        transitions.append(row)
    return V,transitions

def _scans(pairs):
    q=lcm(*(a.denominator for pair in pairs for a in pair))
    ends=[tuple(int(q*a) for a in pair) for pair in pairs]
    def cap(c):return min(3*q,max(-3*q,c))
    cs=sorted({cap(q*x-3*p) for x in _digits for pair in ends for p in pair})
    for c in cs:
        for a in _digits:
            h=cap(3*c-q*a)
            if h not in cs: cs.append(h)
    idx={c:j for j,c in enumerate(cs)}
    perm={a:[idx[cap(3*c-q*a)] for c in cs] for a in _digits}
    Z,R=_close(tuple(_cap(-c,q) for c in cs),lambda v,a:tuple(v[j] for j in perm[a]))
    needed={x:[tuple(idx[cap(q*x-3*p)] for p in pair) for pair in ends] for x in _digits}
    rs=sorted({v[i] for v in Z for x in _digits for pair in needed[x] for i in pair})
    pos={r:i for i,r in enumerate(rs)}
    X,L=_close(tuple(_cap(-r,q) for r in rs),lambda v,a:tuple(_cap(3*z+q*a,q) for z in v))
    # Quotient each scan by future score comparisons.
    probes=sorted({(pos[v[u]],pos[v[w]]) for v in Z for x in _digits for u,w in needed[x]})
    def minimize(T,obs):
        classes=[0]*len(T)
        while True:
            table={}
            nxt=[]
            for i,o in enumerate(obs):
                key=o,tuple(classes[j] for j in T[i])
                nxt.append(table.setdefault(key,len(table)))
            if nxt==classes:break
            classes=nxt
        reps=[classes.index(i) for i in range(max(classes)+1)]
        return reps,[tuple(classes[j] for j in T[i]) for i in reps]
    lp,l=minimize(L,[tuple(v[u]>=1-q and v[w]<=0 for u,w in probes) for v in X])
    def cost(a,b,x,h):
        u,w=needed[x][h]
        return int(not (X[a][pos[Z[b][u]]]>=1-q and X[a][pos[Z[b][w]]]<=0))
    rp,r=minimize(R,[tuple(cost(i,j,x,h) for i in lp for x in _digits for h in range(len(pairs))) for j in range(len(Z))])
    edges=[]
    for i,a in enumerate(lp):
        for j,b in enumerate(rp):
            for t,x in enumerate(_digits):
                edges.append((i*len(r)+r[j][t],l[i][t]*len(r)+j,x,tuple(cost(a,b,x,h) for h in range(len(pairs)))))
    return len(l),len(r),edges,(q,len(X),len(Z))
def _scan_hist(scans,schedule):
    l,r,edges,_=scans
    n=len(schedule)
    base=pow3(n+1)
    v=[_intball(int(i<r)) for i in range(l*r)]
    for h in schedule:
        w=[_intball(0)]*(l*r)
        for i,j,x,c in edges:
            w[j]=w[j]+(v[i]*base if c[h] else v[i])
        v=w
    total=sum(v[::r],_intball(0)).lo
    ans=[]
    for _ in range(n+1):
        total,b=divmod(total,base)
        ans.append(b)
    assert total==0 and sum(ans)==pow3(n)
    return ans


# DRX-000115 FOUR/sixstate.py
def _six(z):
    # Representatives times 24 in intervals with endpoints ±1/3,±1/4,0.
    a=[[0]*6 for _ in range(6)]
    for j,x in enumerate((-10,-7,-3,3,7,10)):
        for p,q in product((-1,0,1),repeat=2):
            v=72*p+24*q+x
            i=sum(v>cut for cut in (-72,-54,0,54,72))
            hit=i==5 or (p==0 and q==-1 and x<6)
            loss=q!=0 or abs(x)>8
            a[i][j]+=z**(1-int(hit)+int(loss))
    return BallMatrix.from_fractions(a,0)


# DRX-000115 FOUR/quartic.py
def _initial(g):
    M=_six(g)
    X=M
    out=[]
    for m in range(1,6):
        if m>=2:
            v=sum(X.rows[i][5-i].lo for i in range(6))
            a,r=divmod(v,g**(m-1))
            assert r==0
            out.append(_intball(a))
        if m<5:X=X.matmul(M)
    return out

def _conv(a,b,terms=None):
    return convolve(a,b,method='direct',terms=terms,scale=0)

def _quartic(g):
    coeff=[[0],[0],[0,-3,10,0,2],[3,-13,-10,-8],[3,15,12],[-5,-7],[1]]
    q=[balanced_polynomial(list(map(lambda x:_intball(int(x)),a)),_intball(g)) for a in coeff[2:][::-1]]
    assert q[0]==_intball(1)
    p=_conv(q,_initial(g),4)
    return p,q

def _extract(p,q,m):
    while m:
        complement=[x if j%2==0 else -x for j,x in enumerate(q)]
        a=_conv(p,complement)
        b=_conv(q,complement)
        p=a[m%2::2]
        q=b[::2]
        m//=2
    assert q[0]==_intball(1)
    return p[0].lo

def alternating_counts(n):
    if n<4 or n%2: raise ValueError("Even length >=4 required")
    m=n//2
    g=pow3(n+1)
    p,q=_quartic(g)
    v=_extract(p,q,m-2)
    v+=m+(1-m)*g+g**(m-2)*(1+(m-2)*g-(m-1)*g*g)
    values=[0]*(m-1)
    for i in range(m+2):
        v,u=divmod(v,g)
        values.append(u)
    assert v==0 and sum(values)==pow3(n)
    return values




# DRX-000115 THREE/periods.py
def pulse_period(s,k):
    if type(k)!=int or k<1: raise ValueError("Positive width required")
    # summary at all projections. Each pulse is one active weight-one double.
    a=len(s)
    levels=[j for j in range(a) if s[j] is not None]
    if not levels:return 0,1
    j=levels.pop()
    q=3**j
    e=2*q
    S,b=s[j]
    first=max(0,q-(-S%e)) if b else 0
    def scale(h,t):
        Q=3**h
        E=2*Q
        V,c=s[h]
        return (V+(E-1)*t+Q+E-1)//E-int(c and (-V)%E+t<Q)
    if levels:
        h=levels[-1]
        def gap(t):return scale(j,t)-scale(h,t)-(j-1-h)
    else:
        def gap(t):return scale(j,t)-j
    def settled(t):
        if t<first:return False
        jump=t+e-((t-S-q)%e)
        return min(gap(t),gap(jump))>k
    L,R=first-1,first+e*(k+2)
    assert settled(R)
    while R>L+1:
        mid=(L+R)//2
        if settled(mid):R=mid
        else:L=mid
    return R,12 if j==0 else 2*e*3**k


# DRX-000116. Exact observation and inversion.
def _measurement(x):
    if isinstance(x, (float, bool)):
        raise TypeError("Pass exact integers, fractions or decimal strings.")
    return Fraction(x)


def _recover_profile(matrix, rhs, error, skip=0):
    """Absolute error applies independently to measured entries only."""
    error = _measurement(error)
    if error < 0:
        raise ValueError("Negative measurement uncertainty")
    inv = _inverse(matrix)
    values = tuple(sum(a*b for a, b in zip(row, rhs)) for row in inv)
    gains = tuple(sum(map(abs, row[skip:])) for row in inv)
    return values, max(gains), tuple((v-error*g, v+error*g) for v,g in zip(values,gains))


def clock_rates(probabilities, error=0):
    """ONE-339. Equal full-turn bins, fresh uniform phase. Output bin masses."""
    y = tuple(map(_measurement, probabilities))
    n = len(y)+1
    if n < 2 or any(not 0 <= v <= 1 for v in y):
        raise ValueError("Expected one or more equality probabilities in [0,1]")
    m = 4*n
    def area(x):
        turns, u = divmod(x,m)
        return turns*m*m//2 + (u*(m-u) if u <= m//2 else m*m//4+(u-m//2)**2)
    schedule = [(k,q) for q in (0,1) for k in range(1,(n+q-1)//2+1)]
    # Each row integrates the triangular coincidence kernel over each bin.
    matrix = [[1]*n]
    for k,q in schedule:
        edges = [area(4*k*i+q*n) for i in range(n+1)]
        matrix.append([Fraction(n*(b-a), m*m*k) for a,b in zip(edges,edges[1:])])
    x, gain, bounds = _recover_profile(matrix, (1,)+y, error, 1)
    return dict(schedule=schedule, masses=x, gain=gain, bounds=bounds,
                physical_estimate=all(v>=0 for v in x))


def jump_correlations(q, mse, error=0):
    """FOUR-01. Recover circular first-difference correlations at lags 1..q//2."""
    y = tuple(map(_measurement, mse))
    if type(q) is not int or q < 2 or len(y)!=q//2 or any(v<0 for v in y):
        raise ValueError("Supply q >= 2 and floor(q/2) nonnegative count MSEs")
    def entry(m,d):
        r=m*d%q
        return Fraction(-r*(q-r)*(1 if 2*d==q else 2),2*q*q)
    lags=range(1,q//2+1)
    x,gain,bounds=_recover_profile([[entry(m,d) for d in lags] for m in lags],y,error)
    return dict(correlations=x, gain=gain, bounds=bounds)


def turn_probability(history):
    """TWO-142. Exact next reversal probability for iid continuous observations."""
    from itertools import accumulate
    if not history or set(history)-set("UD"):
        raise ValueError("Use U for up and D for down, e.g. UUDU")
    counts=[1,0]
    for a,b in zip(history,history[1:]):
        prefix=list(accumulate(counts))
        counts=prefix[::-1]+[0] if a!=b else [prefix[-1]-x for x in [0]+prefix]
    return Fraction(sum(i*x for i,x in enumerate(reversed(counts),1)),
                    (len(counts)+1)*sum(counts))


def turn_history(probability, limit=64):
    """Invert an exact probability up to global reversal. Limit counts comparisons."""
    p=_measurement(probability)
    if not 0<p<1 or type(limit) is not int or limit<1:
        raise ValueError("Use a probability in (0,1) and a positive search limit")
    history="U"
    flip=str.maketrans("UD","DU")
    for _ in range(limit):
        pivot=turn_probability(history)
        if p==pivot:
            return history,history.translate(flip)
        # Prepend an equal direction or a turn, keeping the first step U.
        same=(p>pivot) ^ (history[-1]=="D")
        history="U"+(history if same else history.translate(flip))
    raise ValueError("No exact history within the comparison limit")


def sensor_capacity(counts):
    """THREE-177. Counts by integer drift radius. Seven sharp follow-ups, one lie."""
    c=list(counts)
    if any(type(x) is not int or x<0 for x in c):
        raise ValueError("Use nonnegative counts by radius, starting at zero")
    c += [0]*max(0,14-len(c))
    helpers=sum(c[6:9])
    sharp=min(c[0],helpers)
    near=min(c[1],helpers-sharp+c[9])
    a,b=c[0]-sharp,c[1]-near
    s=c[9]-max(0,near-helpers+sharp)
    t=sum(c[10:14])
    bonus=min(2*a,s+t,a-1+s,a+s//2) if a else -(b%2)
    return (12+sum((12-2*d)*c[d] for d in range(2,6))
            +12*sharp+10*near+10*a+9*b+bonus)


def schedule_ambiguity(schedule):
    """TWO-11. Maximum compatible histories for the binary orientation schedule."""
    if not schedule or set(schedule)-set("01"):
        raise ValueError("Supply a nonempty binary schedule")
    runs=[1]
    for a,b in zip(schedule,schedule[1:]):
        if a==b:
            runs.append(1)
        else:
            runs[-1]+=1
    total=3
    for k in runs:
        total*=((1<<(k+1))+(-1)**k)//3
    return total


def one_lie_capacity(questions):
    """THREE-114. Table lookup from compact.log, with depth 0 included."""
    table=(1,
        1,1,2,2,4,7,12,22,40,76,142,268,500,944,1788,3389,6444,12286,
        23464,44928,86158,165518,318492,613678,1184048,2287378,4423992,
        8565632,16601550,32207208,62538600,121537788,236386300,460110860,
        896219150,1746873746,3407136648,6649432516,12984757321,25370290292,
        49596190434,97004565294,189822354648,371624930210,727873934342,
        1426242586438,2795819157894,5482721370212,10755932877130)
    if type(questions) is not int or not 0<=questions<len(table):
        raise ValueError("Recorded question counts range from 0 to 49")
    return table[questions]


# SAMcalc 3.3 — finite experiments with a declared recovery target.
class SearchLimit(RuntimeError):
    """The work budget ran out. This makes no assertion about feasibility."""


class ObservationPlan:
    """Finite deterministic sensor table, with a property per source.

    Rows are possible sources. Columns are repeatable measurements. One fault
    substitutes one answer within that column's alphabet. Costs are positive
    integers. Equality and hashing define exact labels. No probabilities assumed.
    """
    def __init__(self, rows, targets=None, costs=None):
        self.rows = tuple(tuple(row) for row in rows)
        if not self.rows:
            raise ValueError("Need at least one source")
        self.n, self.m = len(self.rows), len(self.rows[0])
        if any(len(row)!=self.m for row in self.rows):
            raise ValueError("Inconsistent row lengths")
        self.targets = tuple(range(self.n) if targets is None else targets)
        self.costs = tuple([1]*self.m if costs is None else costs)
        if len(self.targets)!=self.n or len(self.costs)!=self.m:
            raise ValueError("One target per row and one cost per column")
        if any(type(c) is not int or c<1 for c in self.costs):
            raise ValueError("Costs must be positive integers")

        def partition(labels):
            result={}
            for i,label in enumerate(labels):
                if isinstance(label,(float,complex)) or label!=label:
                    raise TypeError("Use exact, reflexive, hashable labels")
                result[label]=result.get(label,0)|(1<<i)
            return result
        self._targets=partition(self.targets)
        self._sensors=tuple(partition(column) for column in zip(*self.rows))
        self._all=(1<<self.n)-1

    @classmethod
    def trajectories(cls, sources, step, read, steps, target=None, costs=None):
        """Measure the initial state at time 0, then after each update through steps."""
        cls._natural(steps)
        rows=[]
        goals=[]
        for i,source in enumerate(sources):
            goals.append(i if target is None else target(source))
            x=source
            row=[read(x)]
            for _ in range(steps):
                x=step(x)
                row.append(read(x))
            rows.append(row)
        return cls(rows,goals,costs)

    @staticmethod
    def _natural(x):
        if type(x) is not int or x<0:
            raise ValueError("Expected a nonnegative integer")
        return x

    def _column(self,j):
        if self._natural(j)>=self.m:
            raise ValueError("Unknown sensor")
        return self._sensors[j]

    @staticmethod
    def _ids(mask):
        while mask:
            bit=mask & -mask
            yield bit.bit_length()-1
            mask-=bit

    def _done(self,mask):
        if not mask:
            return True
        label=self.targets[(mask & -mask).bit_length()-1]
        return not mask & ~self._targets[label]

    def witness(self,columns=None):
        """Two sources with different targets but identical chosen readings, or None."""
        cols=tuple(range(self.m) if columns is None else columns)
        for j in cols:
            self._column(j)
        seen={}
        for i,row in enumerate(self.rows):
            k=seen.setdefault(tuple(row[j] for j in cols),i)
            if self.targets[k]!=self.targets[i]:
                return k,i
        return None

    def minimal_sets(self,max_states=100000):
        """All inclusion-minimal sufficient column sets in the truthful model."""
        from itertools import combinations
        self._natural(max_states)
        found=[]
        for size in range(self.m+1):
            for subset in combinations(range(self.m),size):
                max_states-=1
                if max_states<0:
                    raise SearchLimit("Subset limit")
                if any(s.issubset(subset) for s in found):
                    continue
                if self.witness(subset) is None:
                    found.append(frozenset(subset))
        return tuple(tuple(sorted(s)) for s in found)

    def _advance(self,state,mask):
        # Layer k stores exactly the sources that already used k substitutions.
        return tuple((bits&mask)|((state[k-1]&~mask) if k else 0)
                     for k,bits in enumerate(state))

    def _history(self,history,faults):
        state=(self._all,)+(0,)*self._natural(faults)
        if hasattr(self,'_spent'):
            layers=[0]*(faults+1)
            for i,k in enumerate(self._spent):
                if k<=faults:
                    layers[k]|=1<<i
            state=tuple(layers)
        for j,label in history:
            column=self._column(j)
            if label not in column:
                raise ValueError("Reply outside this sensor's alphabet")
            state=self._advance(state,column[label])
        return state

    def infer(self,history=(),faults=0):
        state=self._history(history,faults)
        return dict(layers=tuple(tuple(self._ids(bits)) for bits in state),
                    targets=tuple(t for t,bits in self._targets.items() if bits&sum(state)),
                    consistent=bool(sum(state)))

    def fixed(self,faults=0,max_states=100000):
        """Minimum cost multiset of sensors. Distinct target words need distance 2b+1."""
        from functools import lru_cache
        if any(getattr(self,"_spent",())): raise ValueError("Use adaptive for residual games")
        distance=2*self._natural(faults)+1
        self._natural(max_states)
        bad=self.witness()
        if bad is not None:
            return dict(cost=None,witness=bad)
        if self._done(self._all):
            return dict(cost=0,columns=(),states=0)
        pairs=set()
        for i,x in enumerate(self.rows):
            for k in range(i):
                if self.targets[i]!=self.targets[k]:
                    pairs.add(sum(1<<j for j,y in enumerate(self.rows[k]) if x[j]!=y))
        # A superset of another constraint is redundant.
        keep=[]
        for mask in sorted(pairs,key=lambda t:(t.bit_count(),t)):
            if not any(mask&v==v for v in keep):
                keep.append(mask)
        @lru_cache(None)
        def solve(req):
            nonlocal max_states
            max_states-=1
            if max_states<0:
                raise SearchLimit("Fixed plan state limit")
            if not any(req):
                return 0,()
            pivot=keep[req.index(max(req))]
            choices=[]
            for j in self._ids(pivot):
                left=tuple(max(0,r-((v>>j)&1)) for v,r in zip(keep,req))
                cost,cols=solve(left)
                choices.append((cost+self.costs[j],(j,)+cols))
            return min(choices)
        cost,cols=solve((distance,)*len(keep))
        return dict(cost=cost,columns=tuple(sorted(cols)),states=solve.cache_info().currsize)

    def adaptive(self,faults=0,history=(),max_states=100000):
        """Minimum attainable price and a replayable strategy."""
        return self._plan36(faults,history,max_states,False)

    def certify(self,faults=0,history=(),max_states=100000):
        """Prove optimal remaining cost for the specified table and history."""
        return self._plan36(faults,tuple((j,a) for j,a in history),max_states,True)

    def safety_policy(self,cap,max_states=10000):
        """Bounded controller search. None only excludes this clipped grid."""
        return _safety_policy(self,cap,max_states)

    def _plan36(self,faults,history,max_states,certify):
        """Minimax cost to resolve the target from a history. Returns a replayable policy."""
        from functools import lru_cache
        start=self._history(history,faults)
        if not sum(start):
            raise ValueError("Inconsistent history")
        self._natural(max_states)
        bad=self.witness()
        if bad is not None:
            live=tuple(self._ids(sum(start)))
            sub=ObservationPlan((self.rows[i] for i in live),(self.targets[i] for i in live))
            bad=sub.witness()
            if bad is not None:
                if certify:
                    raise ValueError("Inseparable targets",tuple(live[i] for i in bad))
                return dict(cost=None,witness=tuple(live[i] for i in bad))
        @lru_cache(None)
        def solve(state):
            nonlocal max_states
            max_states-=1
            if max_states<0:
                raise SearchLimit("Adaptive plan state limit")
            live=sum(state)
            if self._done(live):
                return 0,None
            best=None
            for j,col in enumerate(self._sensors):
                if best and self.costs[j]>=best[0]:
                    continue
                # A constant truthful response leaves the state unchanged.
                if any((mask&live)==live for mask in col.values()):
                    continue
                worst=0
                for mask in col.values():
                    nxt=self._advance(state,mask)
                    if not sum(nxt):
                        continue
                    worst=max(worst,solve(nxt)[0])
                    if best and self.costs[j]+worst>=best[0]:
                        break
                else:
                    best=(self.costs[j]+worst,j)
            if best is None:
                raise ArithmeticError("No separating measurement")
            return best
        cost,first=solve(start)
        policy={}
        def visit(state):
            if state in policy:
                return
            value,j=solve(state)
            if j is None:
                policy[state]=dict(target=self.targets[next(self._ids(sum(state)))],cost=0)
                return
            branches={a:self._advance(state,m) for a,m in self._sensors[j].items()}
            branches={a:s for a,s in branches.items() if sum(s)}
            policy[state]=dict(column=j,cost=value,branches=branches)
            for s in branches.values():
                visit(s)
        visit(start)
        plan=dict(cost=cost,first=first,root=start,policy=policy,states=solve.cache_info().currsize)
        if not certify:
            return plan
        lower={}
        todo=[start] if cost else []
        while todo:
            state=todo.pop()
            if state in lower:
                continue
            value=solve(state)[0]
            replies={}
            lower[state]=(value,replies)
            for j,col in enumerate(self._sensors):
                if self.costs[j]>=value:
                    continue
                for a,mask in col.items():
                    child=self._advance(state,mask)
                    if sum(child) and self.costs[j]+solve(child)[0]>=value:
                        replies[j]=a
                        todo.append(child)
                        break
                else:
                    raise ArithmeticError("No obstruction at claimed lower bound")
        plan['states']=solve.cache_info().currsize
        result=PriceCertificate(Strategy(self,plan,faults,history),lower)
        if not result.verify():
            raise ArithmeticError("Invalid optimality certificate")
        return result

    def verify(self,plan,faults=0,history=()):
        """Check witness or attainable cost for every allowed reply. Optimality uses search."""
        start=self._history(history,faults)
        if not sum(start):
            raise ValueError("Inconsistent history")
        if plan['cost'] is None:
            i,k=plan['witness']
            return (0<=i<self.n and 0<=k<self.n and bool(sum(start)&(1<<i))
                    and bool(sum(start)&(1<<k)) and self.targets[i]!=self.targets[k]
                    and self.rows[i]==self.rows[k])
        if 'columns' in plan:
            if start!=(self._all,)+(0,)*faults:
                raise ValueError("Fixed plans start before any readings")
            cols=plan['columns']
            for j in cols:
                self._column(j)
            return (sum(self.costs[j] for j in cols)==plan['cost'] and
                    all(sum(x[j]!=self.rows[k][j] for j in cols)>2*faults
                        for i,x in enumerate(self.rows) for k in range(i)
                        if self.targets[i]!=self.targets[k]))
        nodes=plan['policy']
        if plan['root']!=start or nodes[start]['cost']!=plan['cost'] or nodes[start].get('column')!=plan['first']:
            return False
        seen=set()
        todo=[start]
        while todo:
            st=todo.pop()
            if st in seen:
                continue
            seen.add(st)
            node=nodes[st]
            if self._done(sum(st)):
                if node!=dict(target=self.targets[next(self._ids(sum(st)))],cost=0):
                    return False
                continue
            j=node['column']
            expected={a:self._advance(st,m) for a,m in self._column(j).items()}
            expected={a:s for a,s in expected.items() if sum(s)}
            if node['branches']!=expected or st in expected.values():
                return False
            if node['cost']!=self.costs[j]+max(nodes[s]['cost'] for s in expected.values()):
                return False
            todo.extend(expected.values())
        return seen==nodes.keys()

    def residual(self,used):
        """A new experiment with row-specific prior substitution counts."""
        other=ObservationPlan(self.rows,self.targets,self.costs)
        other._spent=tuple(self._natural(i) for i in used)
        if len(other._spent)!=self.n:
            raise ValueError("One prior count per row")
        return other

    def joint(self,*records):
        """Joint fibers and exact pairwise independence for uniform source rows."""
        from collections import Counter
        from itertools import combinations
        labels=[tuple(r['labels']) for r in records]
        if not labels or any(len(x)!=self.n for x in labels):
            raise ValueError("Supply records in the same source order")
        pairs={}
        for i,j in combinations(range(len(labels)),2):
            x,y=labels[i],labels[j]
            a,b=Counter(x),Counter(y)
            z=Counter(zip(x,y))
            pairs[i,j]=dict(independent=len(z)==len(a)*len(b) and
                all(count*self.n==a[u]*b[v] for (u,v),count in z.items()),
                left_determines_right=len(z)==len(a),right_determines_left=len(z)==len(b))
        groups={}
        for i,key in enumerate(zip(*labels)):
            groups.setdefault(key,[]).append(i)
        return dict(classes=len(groups),groups=groups,pairs=pairs,
            recovers_target=all(len({self.targets[i] for i in g})==1 for g in groups.values()))

    def strategy(self,faults=0,history=(),max_states=100000):
        h=tuple(history)
        return Strategy(self,self.adaptive(faults,h,max_states),faults,h)

    def common_record(self, views, faults=0):
        """Finest deterministic label that every listed view can decode separately.

        Each view is a sequence of sensor indices, including repetitions. For
        b substitutions two words can share a reply iff distance <= 2b.
        Return a spanning forest of these forced equalities as evidence.
        """
        views=tuple(tuple(v) for v in views)
        if not views:
            raise ValueError("Supply at least one view")
        threshold=2*self._natural(faults)
        parent=list(range(self.n))
        forest=[]
        def root(i):
            while parent[i]!=i:
                parent[i]=parent[parent[i]]
                i=parent[i]
            return i
        def link(i,k,v):
            a,b=root(i),root(k)
            if a!=b:
                parent[max(a,b)]=min(a,b)
                forest.append((i,k,v))
        for v,cols in enumerate(views):
            for j in cols:
                self._column(j)
            seen={}
            for i,row in enumerate(self.rows):
                word=tuple(row[j] for j in cols)
                if word in seen:
                    link(i,seen[word],v)
                else:
                    if threshold:
                        for other,k in seen.items():
                            if sum(a!=b for a,b in zip(word,other))<=threshold:
                                link(i,k,v)
                    seen[word]=i
        labels=tuple(root(i) for i in range(self.n))
        groups={}
        for i,label in enumerate(labels):
            groups.setdefault(label,[]).append(i)
        return dict(labels=labels,groups=tuple(tuple(g) for g in groups.values()),
                    forest=tuple(forest),classes=len(groups),
                    target_recoverable=all(len({self.targets[i] for i in g})==1
                                           for g in groups.values()))



# 3.4. DRX-000117 ONE residuals, TWO buffered translation, FOUR replay.
def _wire34(x):
    if x is None or type(x) in (int,str,bool):
        return x
    if isinstance(x,Fraction):
        return {"q":[x.numerator,x.denominator]}
    if isinstance(x,tuple):
        return [_wire34(a) for a in x]
    raise TypeError("Portable labels must be integers, strings, booleans, fractions, null or tuples")

def _read34(x):
    if type(x) is list:
        return tuple(map(_read34,x))
    if type(x) is dict and set(x)=={'q'}:
        a,b=x['q']
        if type(a)==type(b)==int and b>0:
            return Fraction(a,b)
    if x is None or type(x) in (int,str,bool):
        return x
    raise ValueError("Invalid label")

class Strategy:
    """A checked, transferable decision DAG. Verification proves attainability."""
    def __init__(self,table,plan,faults=0,history=()):
        self.table,self.plan,self.faults,self.history=table,plan,faults,tuple(history)
        if plan.get('cost') is None:
            raise ValueError("Unrecoverable targets",plan.get('witness'))
        if not self.verify():
            raise ValueError("Invalid adaptive strategy")

    def verify(self):
        p=self.plan
        return ('policy' in p and 'columns' not in p and
            all(type(v['cost']) is int and v['cost']>=0 for v in p['policy'].values())
            and self.table.verify(p,self.faults,self.history))

    def replay(self,replies=()):
        """Return the next action or final target, with paid and remaining cost."""
        state=self.plan['root']
        nodes=self.plan['policy']
        paid=0
        for i,a in enumerate(replies,1):
            node=nodes[state]
            if a not in node.get('branches',{}):
                raise ValueError("Unexpected reply",i)
            paid+=self.table.costs[node['column']]
            state=node['branches'][a]
        node=nodes[state]
        return dict(paid=paid,remaining=node['cost'],state=state,
            **({'target':node['target']} if 'target' in node else {'column':node['column']}))

    def _context(self):
        t=self.table
        return (t.rows,t.targets,t.costs,getattr(t,'_spent',None),self.faults,self.history)

    def dumps(self):
        if not self.verify():
            raise ValueError("Strategy changed")
        # Transitions and terminal labels are determined by the table, so omit them.
        nodes=tuple((s,v.get('column'),v['cost']) for s,v in sorted(self.plan['policy'].items()))
        return json.dumps(_wire34(('SAMcalc.strategy.1',self._context(),nodes)),separators=(',',':'))

    @classmethod
    def loads(cls,text):
        tag,context,encoded=_read34(json.loads(text))
        if tag!='SAMcalc.strategy.1' or not encoded:
            raise ValueError("Unknown or empty strategy")
        rows,targets,costs,used,b,h=context
        t=ObservationPlan(rows,targets,costs)
        if used is not None:
            t=t.residual(used)
        if t._natural(b)+1!=len(encoded[0][0]):
            raise ValueError("Fault budget mismatch")
        root=t._history(h,b)
        nodes={}
        for s,j,c in encoded:
            if (len(s)!=b+1 or any(type(v)!=int or v<0 or v>t._all for v in s)
                    or s in nodes or not sum(s) or sum(s)>t._all):
                raise ValueError("Invalid node",s)
            if j is None:
                nodes[s]=dict(target=t.targets[next(t._ids(sum(s)))],cost=c)
            else:
                edges={a:t._advance(s,m) for a,m in t._column(j).items()}
                nodes[s]=dict(column=j,cost=c,branches={a:z for a,z in edges.items() if sum(z)})
        for s,v in nodes.items():
            for child in v.get('branches',{}).values():
                if child not in nodes:
                    raise ValueError("Missing continuation",s)
        if root not in nodes:
            raise ValueError("Missing root")
        return cls(t,dict(root=root,policy=nodes,cost=nodes[root]['cost'],
                          first=nodes[root].get('column'),states=len(nodes)),b,h)

    def merge(self,*others):
        """Best reachable continuations among supplied actions, with recomputed costs."""
        options={}
        for obj in (self,)+others:
            if obj._context()!=self._context() or not obj.verify():
                raise ValueError("Incompatible strategies")
            for s,v in obj.plan['policy'].items():
                options.setdefault(s,[]).append(v)
        # Remaining lives strictly decrease on every permitted non-self edge.
        best={}
        def lives(s):
            return sum((len(s)-i)*x.bit_count() for i,x in enumerate(s))
        for s in sorted(options,key=lives):
            def recost(v):
                if 'target' in v:
                    return 0
                return self.table.costs[v['column']]+max(best[z]['cost'] for z in v['branches'].values())
            v=min(options[s],key=recost)
            best[s]=dict(v,cost=recost(v))
        root=self.plan['root']
        nodes={}
        todo=[root]
        while todo:
            s=todo.pop()
            if s not in nodes:
                nodes[s]=best[s]
                todo.extend(nodes[s].get('branches',{}).values())
        return Strategy(self.table,dict(root=root,first=best[root].get('column'),
            cost=best[root]['cost'],policy=nodes,states=len(nodes)),self.faults,self.history)

    def lift(self,m,replies=(),*,margin=False):
        """Scale a fresh policy by buffering or unit-cost leader margins."""
        if not self.table._natural(m) or self.history or any(getattr(self.table,'_spent',())):
            raise ValueError("Need a positive multiplier and a fresh strategy")
        t=self.table
        B=sum(c*(len(col)-1) for c,col in zip(t.costs,t._sensors))
        bound=m*self.plan['cost']+(m-1)*B
        if margin:
            if any(c!=1 for c in t.costs):
                raise ValueError("Margin lifting requires unit costs")
            bound=m*(self.plan['cost']+1)-1
        s=self.plan['root']
        counts={}
        actual=[0]*t.n
        budget=m*(self.faults+1)-1
        done=t._done(t._all)
        live=t._all
        paid=0
        nodes=self.plan['policy']
        for i,a in enumerate(replies,1):
            j=nodes[s].get('column')
            if done or j is None or a not in t._sensors[j]:
                raise ValueError("Unexpected reply",i)
            paid+=t.costs[j]
            for z in t._ids(live):
                actual[z]+=t.rows[z][j]!=a
                if actual[z]>budget:
                    live ^= 1<<z
            if not live:
                raise ValueError("Inconsistent physical observations",i)
            done=t._done(live)
            key=j,a
            counts[key]=counts.get(key,0)+1
            if margin:
                lead=counts[key]-max(counts.get((j,x),0) for x in t._sensors[j] if x!=a)
            else:
                lead=counts[key]
            if lead==m:
                if margin:
                    counts.clear()
                else:
                    counts[key]=0
                if a not in nodes[s]['branches']:
                    raise ValueError("Inconsistent packet",i)
                s=nodes[s]['branches'][a]
        node=nodes[s]
        if done:
            return dict(faults=budget,bound=bound,paid=paid,target=t.targets[next(t._ids(live))])
        return dict(faults=budget,bound=bound,paid=paid,
                    **({'target':node['target']} if 'target' in node else {'column':node['column']}))


    def permute(self,rows,columns):
        """Transport a policy. Both permutations map OLD indices to NEW."""
        t=self.table
        rows,columns=tuple(rows),tuple(columns)
        def inverse(p,n):
            if any(type(x)!=int for x in p) or sorted(p)!=list(range(n)):
                raise ValueError("Expected a permutation")
            out=[0]*n
            for i,j in enumerate(p):
                out[j]=i
            return out
        ri,ci=inverse(rows,t.n),inverse(columns,t.m)
        other=ObservationPlan([[t.rows[i][j] for j in ci] for i in ri],
            [t.targets[i] for i in ri],[t.costs[j] for j in ci])
        if hasattr(t,'_spent'):
            other=other.residual(t._spent[i] for i in ri)
        def move(s):
            return tuple(sum(1<<rows[i] for i in t._ids(mask)) for mask in s)
        nodes={}
        for s,v in self.plan['policy'].items():
            u=dict(v)
            if 'column' in u:
                u.update(column=columns[v['column']],branches={a:move(z) for a,z in v['branches'].items()})
            nodes[move(s)]=u
        root=move(self.plan['root'])
        return Strategy(other,dict(root=root,first=nodes[root].get('column'),
            cost=nodes[root]['cost'],policy=nodes,states=len(nodes)),self.faults,
            tuple((columns[j],a) for j,a in self.history))

@dataclass(frozen=True)
class PersistenceBlock:
    """Fixed-cap binary persistence summary. Exact concatenation in original order."""
    length:int=0
    prefix:int=0
    suffix:int=0
    longest:int=0
    total:int=0
    cap:Optional[int]=None

    def __post_init__(self):
        for x in (self.length,self.prefix,self.suffix,self.longest,self.total):
            ObservationPlan._natural(x)
        if self.cap is not None:
            ObservationPlan._natural(self.cap)
        if max(self.prefix,self.suffix)>self.longest or self.longest>self.length:
            raise ValueError("Invalid run lengths")

    def _mass(self,n):
        m=n if self.cap is None else min(self.cap,n)
        return m*(m+1)//2+(n-m)*m

    @classmethod
    def read(cls,bits,cap=None):
        n=start=tail=best=total=0
        for bit in bits:
            if type(bit) not in (int,bool) or bit not in (0,1):
                raise ValueError("Expected a stream of binary integers")
            if bit and n==start:
                start+=1
            n+=1
            tail=tail+1 if bit else 0
            best=max(best,tail)
            total+=tail if cap is None else min(cap,tail)
        return cls(n,start,tail,best,total,cap)

    def __add__(self,other):
        if self.cap!=other.cap:
            raise ValueError("Blocks must share the same cap")
        a,b=self.suffix,other.prefix
        cross=self._mass(a+b)-self._mass(a)-self._mass(b)
        return PersistenceBlock(self.length+other.length,
            self.prefix+(b if self.prefix==self.length else 0),
            other.suffix+(a if other.suffix==other.length else 0),
            max(self.longest,other.longest,a+b),self.total+other.total+cross,self.cap)

    def repeat(self,count):
        """Exponentiation by squaring for exactly repeated blocks."""
        ObservationPlan._natural(count)
        result=PersistenceBlock(cap=self.cap)
        block=self
        while count:
            if count&1:
                result=result+block
            count>>=1
            if count:
                block=block+block
        return result


def base54_differences(count):
    """Exact D_{2i} for i=1..count by prime-power events. Sieve through 8 count²."""
    limit=8*ObservationPlan._natural(count)**2
    if not limit:
        return
    sieve=bytearray([1])*(limit+1)
    events={}
    for p in range(2,limit+1):
        if not sieve[p]:
            continue
        if p*p<=limit:
            sieve[p*p::p]=bytes((limit-p*p)//p+1)
        power=p*p
        while power<=limit:
            events[power]=p
            power*=p
    # At x, product = lcm(1..x), threshold = 54**(digit_index+1).
    # Process both interleaved sampling grids in one pass.
    queries={a*i*i for a in (4,8) for i in range(1,count+1)}
    digits={}
    product,threshold,index=1,54,0
    for x in range(2,limit+1):
        if sieve[x] or x in events:
            product*=x if sieve[x] else events[x]
        if x in queries:
            while product>=threshold:
                threshold*=54
                index+=1
            digits[x]=index
    for i in range(1,count+1):
        yield digits[8*i*i]-2*digits[4*i*i]

def persistence_bits(differences,sign=1,start=1):
    """Theorem 3 receiver. Supply consecutive exact D_{2i}, starting at i=start."""
    if type(sign)!=int or sign not in (-1,1) or not ObservationPlan._natural(start):
        raise ValueError("Choose sign ±1 and a positive start")
    for i,x in enumerate(differences,start):
        if type(x)!=int:
            raise ValueError("Use integer differences")
        yield int(sign*((x+64*i)//(128*i)) >= (i&-i))

def w8_records(seed,masks,faults=0):
    """Uniform orbit and all rotations of each observation mask, TWO-2."""
    orbit=OctahedronTile(seed).orbit()
    t=ObservationPlan([OctahedronTile(v).bits() for v in orbit])
    records=[]
    for mask in masks:
        views=[tuple(j for j,b in enumerate(OctahedronTile(v).bits()) if b)
               for v in OctahedronTile(mask).orbit()]
        records.append(t.common_record(views,faults))
    return dict(orbit=orbit,records=records,joint=t.joint(*records))

def cyclic_records(word,width,faults=0):
    """FOUR: phase classes for every translated window by subgroup generation."""
    from math import gcd
    x=tuple(word)
    n=len(x)
    if not n or not ObservationPlan._natural(width):
        raise ValueError("Nonempty word and positive width required")
    q,w=divmod(width,n)
    step=n
    distances=[]
    for i in range(n):
        v=[a!=x[(j+i)%n] for j,a in enumerate(x)]
        now=low=sum(v[:w])
        for j in range(n):
            now+=v[(j+w)%n]-v[j]
            low=min(low,now)
        d=q*sum(v)+low
        distances.append(d)
        if d<=2*ObservationPlan._natural(faults):
            step=gcd(step,i)
    return dict(classes=step,labels=tuple(i%step for i in range(n)),distances=tuple(distances))

def bivariate(left,right,degree,scale=DEFAULT_SCALE):
    """Single coefficient of two sparse polynomials. No flattening or stride aliasing."""
    def pair(p):
        i,j=p
        return ObservationPlan._natural(i),ObservationPlan._natural(j)
    a,b=pair(degree)
    def ball(v):
        if isinstance(v,TernaryBall):
            return v
        if type(v) is int or isinstance(v,Fraction):
            return TernaryBall.from_fraction(Fraction(v),scale=scale)
        raise TypeError("Expected int, Fraction or TernaryBall")
    result=TernaryBall.from_int(0,scale)
    for p in right:
        pair(p)
    for p,v in left.items():
        i,j=pair(p)
        key=(a-i,b-j)
        if key in right:
            result=result+ball(v)*ball(right[key])
    return result


# DRX-000117 TWO-82..85, adapted from exact, seven_price and observe.
def _seven_optimum(d):
 return min((max(3*d+2*a,2*d+3*b+(d-a-b)//2,2*d+3*(d-a-b)),a,b) for a in range(d+1) for b in range(a,d+1))

def seven_price(faults=0):
 d=ObservationPlan._natural(faults)+1
 if type(d)!=int or d<=0:raise ValueError('positive integer lives required')
 if d<=8:
  return (5,7,11,14,17,21,24,28)[d-1],None
 q,r=divmod(d-9,40)
 v,a,b=_seven_optimum(r+9)
 return v+134*q,(a+7*q,b+15*q)

from functools import lru_cache as _memo34

def _seven_labels(x,r):
 return tuple(w for w in (1,4) if sum(max(0,-v) for v in x[:w])+sum(max(0,v) for v in x[w:])<r)
@_memo34(None)
def _seven_small(x,r):
 if len(_seven_labels(x,r))<2:return 0,None
 def child(i,y):
  a=list(x);a[i]+=y;t=r-(x[i]*y<0)
  return _seven_small(tuple(sorted((max(-t,min(t,u)) for u in a),reverse=True)),t)[0]
 return min((1+max(child(i,-1),child(i,1)),i) for i in range(7) if abs(x[i])<r and (i==0 or x[i]!=x[i-1]))
class SevenObserver:
 """One vs four lit sites. read() returns live weights and a zero-based site."""
 def __init__(self,faults=0):
  b=faults
  self.limit,self.thresholds=seven_price(b)
  self.r=b+1
  self.rank=1
  self.v=[0]*7
  self.history=[]
 def read(self):
  order=sorted(range(7),key=lambda i:-self.v[i])
  x=tuple(self.v[i] for i in order)
  live=_seven_labels(x,self.r)
  if len(live)<2:return live,None
  if self.thresholds:
   while self.rank<3 and x[self.rank]<=-self.thresholds[self.rank-1]:self.rank+=1
   return live,order[self.rank]
  j=_seven_small(tuple(max(-self.r,min(self.r,t)) for t in x),self.r)[1]
  return live,order[j]
 def answer(self,y):
  if y not in (0,1):raise ValueError('Use 0 or 1')
  _,j=self.read()
  if j is None:raise ValueError('No further reading requested')
  self.history.append((j,y))
  sign=2*y-1
  self.r-=self.v[j]*sign<0
  self.v[j]+=sign

def weight_price(n,k,faults=0):
    """DRX-000117 THREE-49..52. Exact guarded unit price for weight 1 vs k.
    A null adaptive price means the rule did not decide. No source rows built.
    """
    from math import comb,prod
    d=ObservationPlan._natural(faults)+1
    m=ObservationPlan._natural(n)-ObservationPlan._natural(k)
    if k<2 or m<1:
        raise ValueError("Require 2 <= k < n")
    def rate(n,k):
        return 2+Fraction(m,k-1)/prod(1-Fraction(1,m*i) for i in range(2,k))
    def trial(n,k,d,t):
     M=n-k;S=0;h=[]
     for i in range(1,k-1):
      a=(i*(t-2*d+1)-1-d+S)//(M*i-1)
      h.append(a);S+=a
     h.append((t-2*d)//M)
     return h
    def price(n,k,d):
     assert n>=k+2 and k>=3 and rate(n,k)>3
     lo=0;hi=n*2*d
     while hi-lo>1:
      t=(lo+hi)//2
      if sum(trial(n,k,d,t))>=d:hi=t
      else:lo=t
     a=trial(n,k,d,lo);b=trial(n,k,d,hi)
     return hi,a,b,(0<=min(a+b) and a==sorted(a) and b==sorted(b) and b[-2]<b[-1] and (n>=2*k-1 or hi>=3*d+n-k-1))
    def certify(n,k,d):
     T,L,B,ok=price(n,k,d)
     if ok:return T,'basic'
     M=n-k
     if min(L)<0 or L!=sorted(L):return None,'lower'
     if T==2*d+M and k>=2*d:return T,'fixed'
     if min(B)<0 or B!=sorted(B):return None,'upper'
     for i,h in enumerate(B[:-1]):
      lo=B[i-1] if i else 0
      if lo==h:continue
      for G in [lo,h-1]:
       if 3*d-sum(B[:i])+(M-1)*(G+1)-(k-i-2)*G>T:return None,'rank'
     return T,'affine'
    def quote(n,k,d):
     if not all(type(i)==int for i in (n,k,d)) or d<1 or not 2<=k<n:
      raise ValueError('require 2 <= k < n and d >= 1')
     m=n-k
     r=dict(sites=n,weights=[1,k],faults=d-1,rows=n+comb(n,k),adaptive=None)
     if k==2:
      r.update(adaptive=n*d,method='THREE-49')
     elif k==3 and n>=5:
      a=(m-1)*d//(2*m-1)
      f,h=min((max(3*d+(m-1)*j,2*d+m*(d-j)),-j) for j in (a,a+1))
      r.update(adaptive=f,second_rank_threshold=-h,method='THREE-50')
     elif m>=2 and rate(n,k)>3:
      t,a,b,ok=price(n,k,d)
      r.update(slope=str(rate(n,k)),lower_levels=a,upper_levels=b,certified=ok,method='THREE-51')
      if ok:r.update(adaptive=t)
     else:r.update(method='outside scalar rule')
     return r
    out=quote(n,k,d)
    if out['method']=='THREE-51' and not out['certified']:
        t,guard=certify(n,k,d)
        out.update(adaptive=t,guard=guard,method='THREE-52')
    out['certified']=out['adaptive'] is not None
    return out


# 3.5: adapted from DRX-000119 FOUR-042–045 rankplan.py and transfer.py.
from functools import lru_cache
from itertools import combinations as _combos, product as _product

def _rank_bits(mask):
    while mask:
        b = mask & -mask
        yield (b.bit_length() - 1)
        mask ^= b

def _rank_mask(cols):
    z = 0
    for i in cols:
        z |= 1 << i
    return z

def _rank_solve(N, rank, probes, targets, costs, limit):
    probes = tuple(probes)
    if costs is None:
        costs = [1] * len(probes)
    if len(probes) != len(costs) or any((type(c) != int or c < 1 for c in costs)):
        raise ValueError('One positive integer cost per probe')
    inf = 3 * sum(costs) + 1
    T = _rank_mask(targets)
    allmask = (1 << N) - 1
    if (_rank_mask(probes) | T) & ~allmask:
        raise ValueError('Column out of range')

    @lru_cache(None)
    def r(m):
        return rank(frozenset(_rank_bits(m)))

    @lru_cache(None)
    def cl(m):
        return m | _rank_mask((i for i in _rank_bits(allmask ^ m) if r(m | 1 << i) == r(m)))

    def eliminate(F, I, keep, e):
        return cl(F | 1 << e | _rank_mask((x for j, x in enumerate(I) if j not in keep)))
    plan = {}

    @lru_cache(None)
    def val(dirty, F, I):
        if len(plan) >= limit:
            raise RuntimeError('Rank search state limit')
        state = (dirty, F, I)
        if not T & ~F:
            plan[state] = (0, None, ())
            return 0
        best = (inf, None, ())
        P = F | _rank_mask(I)
        for e, w in zip(probes, costs):
            if F >> e & 1 or w >= best[0]:
                continue
            jump = r(P | 1 << e) > r(P)
            if not dirty:
                if jump:
                    moves = [('any', (False, F, tuple(sorted(I + (e,)))))]
                else:
                    retire = tuple((j for j, x in enumerate(I) if r(P ^ 1 << x | 1 << e) == r(P)))
                    if not retire:
                        raise ValueError('Inconsistent projection or transfer state')
                    rest = tuple((x for j, x in enumerate(I) if j not in retire))
                    cycle = tuple(sorted((e,) + tuple((I[j] for j in retire))))
                    moves = [('match', (False, cl(F | _rank_mask(cycle)), rest)), ('mismatch', (True, cl(F | _rank_mask(rest)), cycle))]
            elif jump:
                moves = [('any', (True, cl(F | 1 << e), I))]
            else:
                groups = []
                for i in range(len(I)):
                    for g in groups:
                        D = F | _rank_mask((x for j, x in enumerate(I) if j not in (i, g[0])))
                        if r(D | 1 << e) == r(D):
                            g.append(i)
                            break
                    else:
                        groups.append([i])
                if not len(groups) > 1:
                    raise ValueError('Inconsistent projection or transfer state')
                moves = []
                for g in groups:
                    J = tuple((I[j] for j in g))
                    H = eliminate(F, I, g, e)
                    if len(J) == 1:
                        H = cl(H | _rank_mask(J))
                        J = ()
                    moves.append((tuple(g), (True, H, J)))
            cost = w + max((val(*child) for _, child in moves))
            if cost < best[0]:
                best = (cost, e, tuple(moves))
        plan[state] = best
        return best[0]
    root = (False, cl(0), ())
    if T & ~cl(_rank_mask(probes)):
        return (None, {}, root)
    answer = val(*root)
    return (answer, plan, root)

def _realize(table, probes, solution, limit):
    total, abstract, root = solution
    if total is None:
        raise ValueError('Unrecoverable target')
    if hasattr(table, '_spent'):
        raise ValueError('Expected fresh table')
    if len(set(probes)) != len(probes):
        raise ValueError('Expected distinct columns')
    selectors = []
    for j in range(len(probes)):
        d = {}
        for i, row in enumerate(table.rows):
            d[row[j]] = d.get(row[j], 0) | 1 << i
        selectors.append(d)
    nodes = {}
    start = ((1 << len(table.rows)) - 1, 0)

    def visit(state, key, H):
        if len(nodes) >= limit:
            raise RuntimeError('Strategy expansion limit')
        cost, e, moves = abstract[key]
        if state in nodes:
            if not cost == nodes[state]['cost']:
                raise ValueError('Inconsistent projection or transfer state')
            return
        if e is None:
            nodes[state] = dict(cost=0, target=table.targets[next(_rank_bits(sum(state)))])
            return
        j = probes.index(e)
        dirty, F, I = key
        A, B = state
        if dirty and len(moves) > 1:
            wrong = {i: next((h for h, (p, v) in enumerate(H) if table.rows[i][p] != v)) for i in _rank_bits(B)}
            occ = sorted(set(wrong.values()), key=lambda h: (probes[H[h][0]], h))
            if not tuple((probes[H[h][0]] for h in occ)) == I:
                raise ValueError('Inconsistent projection or transfer state')
        children = {}
        for a, M in selectors[j].items():
            child = (A & M, A & ~M | B & M)
            if not sum(child):
                continue
            if len(moves) == 1:
                nxt = moves[0][1]
            elif not dirty:
                nxt = dict(moves)['match' if child[0] else 'mismatch']
            else:
                live = {wrong[i] for i in _rank_bits(child[1])}
                nxt = dict(moves)[tuple((h for h, x in enumerate(occ) if x in live))]
            children[a] = child
            visit(child, nxt, H + [(j, a)])
        nodes[state] = dict(cost=cost, column=j, branches=children)
    visit(start, root, [])
    return Strategy(table, dict(cost=total, root=start, first=nodes[start].get('column'), policy=nodes), 1)


def _whole(x, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError(f"Expected an integer >= {minimum}")
    return x


class ProjectionRank:
    """Projection counts q**r(S). One substituted response, repeated probes allowed."""
    def __init__(self, rows, q, max_subsets=65536):
        table = ObservationPlan(rows)
        self.rows = tuple(dict.fromkeys(table.rows))
        self.q = _whole(q, 2)
        self.m = table.m
        if 1 << self.m > _whole(max_subsets, 1):
            raise RuntimeError("Projection validation subset limit")
        powers = {q**i: i for i in range(self.m+1)}
        ranks = []
        for mask in range(1 << self.m):
            cols = tuple(_rank_bits(mask))
            count = len({tuple(row[i] for i in cols) for row in self.rows})
            if count not in powers or powers[count] > len(cols):
                raise ValueError("Projection is not a q-power within its dimension", cols, count)
            ranks.append(powers[count])
        self.profile = tuple(ranks)
        self._rank = lambda cols: self.profile[_rank_mask(cols)]

    @classmethod
    def graph(cls, edges):
        """Rank oracle for relative group labels on edges, without enumerating assignments."""
        edges = tuple(tuple(e) for e in edges)
        for a,b in edges:
            hash(a); hash(b)
        def rank(cols):
            parent = {}
            def root(v):
                while v in parent:
                    v = parent[v]
                return v
            for i in cols:
                a,b = map(root, edges[i])
                if a != b:
                    parent[a] = b
            return len(parent)
        self = cls.__new__(cls)
        self.m, self.rows, self.q, self.profile = len(edges), None, None, None
        self._rank = rank
        return self

    def solve(self, probes=None, targets=None, costs=None, *, expand=False, max_states=100000):
        """Minimum worst-case cost for the target columns. None cost means impossible."""
        probes, targets = [tuple(range(self.m) if x is None else x) for x in (probes, targets)]
        if any(_whole(i) >= self.m for i in probes+targets) or len(set(probes))!=len(probes):
            raise ValueError("Invalid column index or duplicate probe")
        if expand and self.rows is None:
            raise ValueError("Expansion requires explicit rows")
        costs = (1,)*len(probes) if costs is None else tuple(costs)
        solution = _rank_solve(self.m,self._rank,probes,targets,costs,_whole(max_states,1))
        cost,policy,root = solution
        result = dict(cost=cost,states=len(policy),policy=policy,root=root,
                      first=policy[root][1] if policy else None, faults=1)
        if expand and cost is not None:
            view = ObservationPlan([tuple(row[i] for i in probes) for row in self.rows],
                                   [tuple(row[i] for i in targets) for row in self.rows],costs)
            result['strategy'] = _realize(view,probes,solution,max_states)
        return result


@dataclass(frozen=True)
class CompletionPrice:
    """FOUR-073. Direct construction assumes certified (width, max distance-two count)."""
    m: int
    J: int

    def __post_init__(self):
        if 2*_whole(self.J,2)>_whole(self.m,6):
            raise ValueError("Impossible neighborhood")

    @classmethod
    def validate(cls, rows, max_events=2000000):
        """Verify index-one strength m-3 and derive J. Full row targets, unit costs."""
        t = ObservationPlan(rows)
        m = _whole(t.m,6)
        alph = [set(col) for col in zip(*t.rows)]
        q = _whole(len(alph[0]),2)
        if any(len(a)!=q for a in alph) or t.n!=q**(m-3):
            raise ValueError("Not a common-size unique completion table")
        if t.n*m*(m-1)//2*(q-1)**2 > _whole(max_events,1):
            raise RuntimeError("Distance-two enumeration limit")
        for cols in _combos(range(m),m-3):
            if len({tuple(r[i] for i in cols) for r in t.rows}) != t.n:
                raise ValueError("Nonunique projection",cols)
        counts = {}
        for r in t.rows:
            for i,j in _combos(range(m),2):
                for x,y in _product(alph[i]-{r[i]},alph[j]-{r[j]}):
                    w = r[:i]+(x,)+r[i+1:j]+(y,)+r[j+1:]
                    counts[w] = counts.get(w,0)+1
        return cls(m,max(counts.values()))

    def cost(self, faults):
        """All-budget analytic price under FOUR-033 hypotheses, not a policy."""
        m,J,d = self.m,self.J,_whole(faults)+1
        a,s = divmod(d,3)
        l = m-2*J
        if d<=4:
            return (m-3,m-1,m+J-1,2*m-1)[d-1]
        if J==2:
            return 2*d-1+(m-4)*((d+2)//3)
        if l==0:
            return J*d-1
        if l==1:
            return J*d+int(m==7 and s==1)
        if l==2:
            return d*(2*J+1)//2+int((m,d)==(8,7))
        return a*(m+J)+(-1,m-J-3,m-2)[s]+int((J,d)==(3,7))


def quarter_schedule(n):
    """N-1 (lag, offset in turns) pairs for N equal bins. Grid.sufficient."""
    _whole(n,2)
    return tuple((k,Fraction(q,4)) for q in (0,1) for k in range(1,(n+q-1)//2+1))


def quarter_matrix(n):
    """Exact height-to-agreement matrix. Normalization first. DRX-000116 ONE-339."""
    def H(x,m):
        j,u = divmod(x,m)
        return j*m*m//2+(u*(m-u) if 2*u<=m else m*m//4+(u-m//2)**2)
    schedule = quarter_schedule(n)
    rows = [[Fraction(1,n)]*n]
    m = 4*n
    for k,offset in schedule:
        z = int(m*offset)
        rows.append([Fraction(H(4*k*(i+1)+z,m)-H(4*k*i+z,m),m*m*k) for i in range(n)])
    return rows


def quarter_recover(readings, scale=160):
    """Readings in schedule order. Return verified heights, gain and domain diagnostics."""
    vals = tuple(readings)
    n = len(vals)+1
    mat = quarter_matrix(n)
    _whole(scale,1)
    rhs = [v if isinstance(v,TernaryBall) else _rational(v) for v in vals]
    for v in rhs:
        lo,hi = v.to_fraction_bounds() if isinstance(v,TernaryBall) else (v,v)
        if hi<0 or lo>1:
            raise ValueError("Reading outside [0,1]")
    out = BallMatrix.from_fractions(mat,scale=scale).solve_verified([1]+rhs)
    bounds = [x.to_fraction_bounds() for x in out['solution']]
    out.update(schedule=quarter_schedule(n),gain=max(sum(map(abs,row[1:])) for row in _inverse(mat)),
               heights_status=('incompatible' if any(h<0 for l,h in bounds) else
                               'nonnegative' if all(l>=0 for l,h in bounds) else 'unresolved'),
               theorem='Grid.sufficient')
    return out


def carry_observations(rotation=U345, limit=10000, max_pairs=100000):
    """Two directional sensor labels per transition, compatible pairs and joint moves."""
    states, rows = carry_table(rotation,limit)
    if len(states)**2 > _whole(max_pairs,1):
        raise RuntimeError("Pair graph limit")
    table = []
    for state,row in zip(states,rows):
        moves = []
        for (x,y),q in zip(_product(_digits,repeat=2),row):
            _,u = carry_step(state,(x,y),rotation)
            moves.append((q,(x,int(u.im)),(y,int(u.re))))
        table.append(tuple(moves))
    graph = {}
    for i,a in enumerate(table):
        for j,b in enumerate(table):
            shared = tuple((x,y,p,q, (1 if r==t else 0)+(2 if s==v else 0))
                           for x,(p,r,s) in enumerate(a) for y,(q,t,v) in enumerate(b)
                           if r==t or s==v)
            if shared:
                graph[i,j] = shared
    return dict(states=tuple(states),transitions=tuple(table),
                compatible=frozenset(graph),common=graph)


def cactus_blocks(edges):
    """Check a connected simple cactus by its fundamental cycles. A bridge counts twice."""
    tree, chords, seen = {}, [], set()
    for a,b in edges:
        key = frozenset((a,b))
        if a==b or key in seen:
            raise ValueError("Expected simple undirected edges")
        seen.add(key)
        tree.setdefault(a,[]); tree.setdefault(b,[])
        stack,visited = [a],{a}
        while stack:
            u = stack.pop()
            for v in tree[u]:
                if v not in visited:
                    stack.append(v); visited.add(v)
        if b in visited:
            chords.append((a,b))
        else:
            tree[a].append(b); tree[b].append(a)
    if not seen or len(seen)-len(chords)!=len(tree)-1:
        raise ValueError("Expected nonempty connected cactus")
    used, lengths = set(), []
    for a,b in chords:
        parent,stack = {a:a},[a]
        while stack:
            u = stack.pop()
            for v in tree[u]:
                if v not in parent:
                    stack.append(v); parent[v]=u
        length = 1
        while b!=a:
            edge = frozenset((b,parent[b]))
            if edge in used:
                raise ValueError("Cycles share an edge")
            used.add(edge)
            b = parent[b]
            length += 1
        lengths.append(length)
    return tuple(sorted(lengths+[2]*(len(seen)-len(chords)-len(used))))


@dataclass(frozen=True)
class CyclePhase:
    """Signed cycle work state, after initial spanning reads. Abstract outcomes only."""
    blocks: tuple
    lives: int

    def __post_init__(self):
        _whole(self.lives,1)
        if not isinstance(self.blocks,tuple) or not self.blocks:
            raise ValueError("Missing cycle blocks")
        for x in self.blocks:
            if (not isinstance(x,tuple) or len(x)<2 or any(type(t)!=int for t in x)
                    or x!=tuple(sorted(x)) or x[0]+x[1]<0):
                raise ValueError("Invalid signed cycle state")

    @classmethod
    def start(cls, lengths, faults=5):
        return cls(tuple((0,)+(1,)*(_whole(n,2)-1) for n in lengths),_whole(faults)+1)

    def active(self):
        return tuple(i for i,x in enumerate(self.blocks) if x[0]+x[1]<self.lives)

    def next(self, i, event):
        if _whole(i) not in self.active():
            raise ValueError("Inactive block")
        x = list(self.blocks[i])
        s = x[0]+x[1]
        d = self.lives
        if event=='ordinary':
            x[0]+=1
        elif event=='tie' and s==0:
            x[1]+=1
        elif event=='debit' and s>0:
            x[0]-=1
            d-=1
        else:
            raise ValueError("Impossible event at this phase")
        return CyclePhase(self.blocks[:i]+(tuple(sorted(x)),)+self.blocks[i+1:],d)

    def replay(self, events):
        phase = self
        for i,event in events:
            phase = phase.next(i,event)
        return phase


    def plan(self, max_states=100000):
        """Minimax over signed work states. Counts remaining work after the spanning reads."""
        _whole(max_states,1)
        policy = {}
        def visit(state):
            if state in policy:
                return policy[state][0]
            if len(policy)>=max_states:
                raise RuntimeError("Signed phase state limit")
            policy[state] = None
            best = None
            for i in state.active():
                u,v = state.blocks[i][:2]
                alt = 'debit' if u+v else 'tie'
                children = {event:state.next(i,event) for event in ('ordinary',alt)}
                cost = 1+max(visit(child) for child in children.values())
                if best is None or cost<best[0]:
                    best = cost,i,children
            policy[state] = best or (0,None,{})
            return policy[state][0]
        cost = visit(self)
        return dict(cost=cost,first=policy[self][1],root=self,policy=policy,states=len(policy))


def cactus_price(edges):
    """Five substitutions, independent cycle products, full relative recovery. THREE-015."""
    lengths = cactus_blocks(edges)
    sizes = [n-1 for n in lengths]
    jobs = sorted(((w,t,i) for i,a in enumerate(sizes)
                   for w,t in ((5*a,1),(3*a,a+1),(a,a+1))),reverse=True)
    elapsed = peak = 0
    for priority,length,_ in jobs:
        elapsed += length
        peak = max(peak, elapsed-1+priority)
    return dict(cost=sum(sizes)+5+peak, lengths=lengths, jobs=jobs,
                phase=CyclePhase.start(lengths),faults=5)


def event_partition(events, initial=(), scale=64):
    """Exact joint mask law for a uniform draw in [0,1]. Each (position,label) toggles a bit."""
    _whole(scale,1)
    active,groups = set(initial),{}
    for point,label in events:
        x = _rational(point)
        if not 0<=x<=1:
            raise ValueError("Breakpoint outside unit interval")
        groups.setdefault(x,set()).symmetric_difference_update((label,))
    law,cells = {},[]
    left = Fraction(0)
    for x in sorted(set(groups)|{Fraction(1)}):
        if x>left:
            mask = frozenset(active)
            law[mask] = law.get(mask,0)+x-left
            cells.append((left,x,mask))
        active.symmetric_difference_update(groups.get(x,()))
        left=x
    entropy = TernaryBall.from_int(0,scale)
    for mass in law.values():
        t = TernaryBall.from_fraction(mass,scale=scale)
        entropy = entropy-t*native_log(t)
    return dict(cells=cells,law=law,entropy_bits=entropy/native_log(TernaryBall.from_int(2,scale)))


def jump_convolution(jumps, limit):
    """Exact cumulative sum of jump[j] * mu[d]/d at j*d, jumps indexed from one."""
    mu,_ = sieve_mobius_omega(_whole(limit,1))
    out = [Fraction(0)]*(limit+1)
    for j,v in enumerate(jumps,1):
        if j>limit:
            break
        z = _rational(v)
        if z:
            for d in range(1,limit//j+1):
                if mu[d]:
                    out[j*d] += z*mu[d]/d
    for i in range(1,limit+1):
        out[i] += out[i-1]
    return out

_CATALOG_HASH = "e41187e4bd85d101c0f39f0beb35bdcd08dcbbf98fac8abbf41f4d3e7be9188f"

def lean_catalog(*terms):
    """Offline search of checked declaration types and dependencies. Does not invoke Lean."""
    from pathlib import Path
    from hashlib import sha256
    data = Path(__file__).with_name('lm12.json').read_bytes()
    if sha256(data).hexdigest()!=_CATALOG_HASH:
        raise ValueError("Lean catalog digest mismatch")
    return [row for row in json.loads(data)
            if all(t.casefold() in ' '.join(row.values()).casefold() for t in terms)]



# LM-09: executable certificates. Lean checks the mathematical statements, not this Python code.
class PriceCertificate:
    """A winning strategy and a DAG of lower bounds for all competing moves."""
    def __init__(self,strategy,lower):
        self.strategy=strategy
        self.lower=lower

    @property
    def cost(self):
        return self.strategy.plan['cost']

    def verify(self):
        """Replay both witnesses without invoking the minimax solver."""
        try:
            s=self.strategy
            if not s.verify() or type(self.cost) is not int:
                return False
            t=s.table
            todo=[(s.plan['root'],self.cost)] if self.cost else []
            seen=set()
            while todo:
                state,need=todo.pop()
                value,replies=self.lower[state]
                if type(value) is not int or value<need:
                    return False
                if state in seen:
                    continue
                seen.add(state)
                live=sum(state)
                if t._done(live):
                    return False
                required={j for j,c in enumerate(t.costs) if c<value}
                if set(replies)!=required or any(type(j) is not int for j in replies):
                    return False
                for j,a in replies.items():
                    child=t._advance(state,t._sensors[j][a])
                    # Equal states are legal: finite money decreases on every move.
                    todo.append((child,value-t.costs[j]))
            return seen==self.lower.keys()
        except (KeyError,ValueError,TypeError,IndexError,AttributeError):
            return False

    def dumps(self):
        if not self.verify():
            raise ValueError("Invalid price certificate")
        nodes=tuple((x,v,tuple(sorted(r.items()))) for x,(v,r) in sorted(self.lower.items()))
        return json.dumps(_wire34(('SAMcalc.price.1',self.strategy.dumps(),nodes)),separators=(',',':'))

    @classmethod
    def loads(cls,text):
        tag,policy,nodes=_read34(json.loads(text))
        if tag!='SAMcalc.price.1':
            raise ValueError("Unknown certificate format")
        lower={}
        for x,v,answers in nodes:
            if x in lower or len(dict(answers))!=len(answers):
                raise ValueError("Duplicate state or response")
            lower[x]=(v,dict(answers))
        out=cls(Strategy.loads(policy),lower)
        if not out.verify():
            raise ValueError("Invalid lower bound")
        return out


class SafetyPolicy:
    """Finite pair-surplus controller with a separate history-dependent decoder."""
    def __init__(self,table,pairs,c,start,moves):
        self.table,self.pairs,self.c,self.start,self.moves=table,pairs,c,start,moves

    def budget(self,faults):
        return self.c*(2*_whole(faults)+1)+max(self.start)

    def verify(self):
        try:
            t=self.table
            pairs,c=_pair_menu(t)
            if pairs!=self.pairs or c!=self.c or self.start not in self.moves:
                return False
            for x,(j,edges) in self.moves.items():
                if len(x)!=len(pairs) or any(type(n) is not int or n<0 for n in x):
                    return False
                if type(j) is not int or not 0<=j<t.m or edges.keys()!=t._sensors[j].keys():
                    return False
                for a,y in edges.items():
                    if y not in self.moves:
                        return False
                    for k,(u,v) in enumerate(pairs):
                        gain=c*((t.rows[u][j]!=a)+(t.rows[v][j]!=a))
                        if y[k]+t.costs[j]>x[k]+gain:
                            return False
            return True
        except (ValueError,TypeError,KeyError,IndexError,AttributeError):
            return False

    def price_bounds(self,faults):
        """An opposite pair survives the first query with at most one total miss."""
        if not self.verify():
            raise ValueError("Invalid controller")
        t=self.table
        # After a collision both endpoints still have b+1 lives. Otherwise
        # answering as one endpoint leaves 2b+1 combined lives (possibly resolved at b=0).
        offset=min(cost+(self.c if any(t.rows[u][j]==t.rows[v][j]
                    for u,v in self.pairs) else 0) for j,cost in enumerate(t.costs))
        upper=self.budget(faults)
        lower=2*self.c*faults+offset
        return dict(lower=lower,upper=upper,optimal_for_all_budgets=lower==upper)

    def dumps(self):
        if not self.verify():
            raise ValueError("Invalid controller")
        t=self.table
        moves=tuple((x,j,tuple(edges.items())) for x,(j,edges) in sorted(self.moves.items()))
        return json.dumps(_wire34(('SAMcalc.safety.1',t.rows,t.targets,t.costs,self.start,moves)),
                          separators=(',',':'))

    @classmethod
    def loads(cls,text):
        tag,rows,targets,costs,start,nodes=_read34(json.loads(text))
        if tag!='SAMcalc.safety.1':
            raise ValueError("Unknown controller format")
        t=ObservationPlan(rows,targets,costs)
        pairs,c=_pair_menu(t)
        moves={}
        for x,j,edges in nodes:
            if x in moves or len(dict(edges))!=len(edges):
                raise ValueError("Duplicate state or edge")
            moves[x]=(j,dict(edges))
        out=cls(t,pairs,c,start,moves)
        if not out.verify():
            raise ValueError("Invalid controller")
        return out

    def replay(self,faults,replies=()):
        """Same query machine for every b. Track misses only for stopping and decoding."""
        if not self.verify():
            raise ValueError("Invalid controller")
        t=self.table
        budget=self.budget(faults)
        misses=[0]*t.n
        live=list(range(t.n))
        state=self.start
        paid=0
        def done():
            return all(t.targets[i]==t.targets[live[0]] for i in live)
        for a in replies:
            if done():
                raise ValueError("Already resolved")
            j,edges=self.moves[state]
            if a not in edges:
                raise ValueError("Unknown reply")
            paid+=t.costs[j]
            state=edges[a]
            for i in live:
                misses[i]+=int(t.rows[i][j]!=a)
            live=[i for i in live if misses[i]<=faults]
            if not live:
                raise ValueError("Inconsistent replies")
        result=dict(paid=paid,budget=budget,state=state)
        if done():
            return dict(result,target=t.targets[live[0]])
        return dict(result,column=self.moves[state][0])

def _pair_menu(t):
    if hasattr(t,'_spent') or len(t._targets)<2 or t.witness() is not None:
        raise ValueError("Need a fresh, separated nonconstant table")
    pairs=tuple((i,j) for i in range(t.n) for j in range(i) if t.targets[i]!=t.targets[j])
    return pairs,min(t.costs[j] for j,col in enumerate(t._sensors) if len(col)>1)

def _safety_policy(t,cap,max_states):
    """Greatest safe subset of the reachable grid with each surplus clipped at cap."""
    from collections import deque
    pairs,c=_pair_menu(t)
    start=(_whole(cap),)*len(pairs)
    _whole(max_states,1)
    queue=deque([start])
    known={start}
    action={}
    incoming={}
    while queue:
        x=queue.popleft()
        action[x]={}
        for j,col in enumerate(t._sensors):
            price=t.costs[j]
            if len(col)==1 or price>cap+2*c:
                continue
            edges={}
            for a,mask in col.items():
                y=tuple(min(cap,x[k]+c*(2-((mask>>u)&1)-((mask>>v)&1))-price)
                        for k,(u,v) in enumerate(pairs))
                if min(y)<0:
                    break
                edges[a]=y
            else:
                action[x][j]=edges
                for y in set(edges.values()):
                    incoming.setdefault(y,[]).append((x,j))
                    if y not in known:
                        if len(known)>=max_states:
                            raise SearchLimit("Safety grid state limit")
                        known.add(y)
                        queue.append(y)
    queue.extend(x for x in known if not action[x])
    while queue:
        for x,j in incoming.get(queue.popleft(),()):
            if j in action[x]:
                del action[x][j]
                if not action[x]:
                    queue.append(x)
    if not action[start]:
        return None
    moves={}
    queue.append(start)
    while queue:
        x=queue.popleft()
        if x in moves:
            continue
        j=min(action[x],key=lambda j:(t.costs[j],j))
        moves[x]=(j,action[x][j])
        queue.extend(action[x][j].values())
    out=SafetyPolicy(t,pairs,c,start,moves)
    if not out.verify():
        raise ArithmeticError("Controller verification failed")
    return out


def resonant_rounds(c,b,slack=0):
    """ONE-021/022. Two independent sensors at prices c and 2c, b>=1."""
    c,b,S=_whole(c,1),_whole(b,1),_whole(slack)
    cap=max(0,b-S//c)
    step=1+S//(2*c)
    advances=(cap+step-1)//step
    return dict(advances=advances,rounds=1 if S>=2*b*c else max(2,advances+1),
                budget=(2*b+1)*2*c+c+S)


def cube_labels(labels):
    """Components of same-target edges of a full Boolean cube, little-endian mask order."""
    goals=tuple(labels)
    n=len(goals)
    if not n or n&(n-1):
        raise ValueError("Need 2^d target labels")
    if any(isinstance(x,(float,complex)) or x!=x for x in goals):
        raise TypeError("Use exact labels")
    group=[None]*n
    for i in range(n):
        if group[i] is not None:
            continue
        group[i]=i
        todo=[i]
        while todo:
            x=todo.pop()
            for j in range(n.bit_length()-1):
                y=x^(1<<j)
                if group[y] is None and goals[x]==goals[y]:
                    group[y]=i
                    todo.append(y)
    return tuple(group)



_legacy_main = main

# special
"""Local prototype. Exact rational terms plus SAMcalc ternary enclosures."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, prod

sf_S=420
sf_N=128
sf_K=56
def sf_ball(x):
    if isinstance(x,TernaryBall):return x
    return TernaryBall.from_fraction(Q(x),scale=sf_S)
def sf_log(x):return native_log(sf_ball(x))
def sf_exp(x):return native_exp(sf_ball(x))
def sf_pi():return native_pi(sf_S)
def sf_root(x):return sf_ball(x).sqrt()
def sf_bounds(x,err):
    return balanced_series([sf_ball(x)],absolute_tail=abs(err))
def sf_need(test,msg):
    if not test:raise ValueError(msg)
@lru_cache(None)
def sf_B(n):
    if n==0:return Q(1)
    if n>1 and n%2:return Q(0)
    return -sum(comb(n+1,j)*sf_B(j) for j in range(n))/(n+1)
def sf_check(x):
    sf_need(abs(x)<=100 and x.denominator<=10**8,'Use a rational of magnitude at most 100, denominator at most 10^8.')
def sf_shift(x):
    sf_check(x)
    sf_need(x>0 or x.denominator!=1,'Nonpositive integers are poles.')
    count=sf_N-int(x)
    return x+count,[x+i for i in range(count)]
def sf_loggamma(x):
    t,steps=sf_shift(x)
    def term(k):return sf_B(2*k)/(2*k*(2*k-1)*t**(2*k-1))
    y=sf_log(t)*(t-Q(1,2))-t+sf_log(2*sf_pi())/2-sf_log(abs(prod(steps)))
    return sf_bounds(y+sum(map(term,range(1,sf_K))),term(sf_K))
def sf_gamma(x):
    _,steps=sf_shift(x)
    return sf_exp(sf_loggamma(x))*(1 if prod(steps)>0 else -1)
def sf_psi(x):
    t,steps=sf_shift(x)
    def term(k):return sf_B(2*k)/(2*k*t**(2*k))
    return sf_bounds(sf_log(t)-Q(1,2)/t-sum(1/y for y in steps)-sum(map(term,range(1,sf_K))),term(sf_K))
def sf_hurwitz(s,a=Q(1)):
    sf_need(2<=s<=32 and a>0,'Use an integer order 2..32 and positive shift.')
    t=a+sf_N
    h=sum((a+i)**(-s) for i in range(sf_N))+t**(1-s)/(s-1)+t**(-s)/2
    def term(k):
        return sf_B(2*k)*comb(s+2*k-2,2*k-1)/(2*k*t**(s+2*k-1))
    return sf_bounds(h+sum(map(term,range(1,sf_K))),term(sf_K))
def sf_L(d):
    chars={-3:[1,-1],-4:[1,0,-1],-7:[1,1,-1,1,-1,-1],-8:[1,0,1,0,-1,0,-1]}
    sf_need(d in chars,'Use -3, -4, -7 or -8 at s=2.')
    return sum(c*sf_hurwitz(2,Q(i,abs(d))) for i,c in enumerate(chars[d],1) if c)/(d*d)
def sf_agm(x,y):
    sf_check(x);sf_check(y)
    sf_need(min(x,y)>0,'AGM needs positive arguments.')
    a,b=sf_ball(max(x,y)),sf_ball(min(x,y))
    for _ in range(18):a,b=(a+b)/2,sf_root(a*b)
    return TernaryBall(b.lo,a.hi,sf_S)
def sf_series(first,ratio):
    # Callers guarantee |ratio| <= 1/2 from term 96 onwards.
    x=first
    total=x
    for j in range(1,501):
        x=x*ratio(j)
        if j>=96 and abs(x)<Q(1,10**142):return sf_bounds(total,2*abs(x))
        total+=x
    raise ArithmeticError('No tail certificate at 500 terms.')
def sf_small(x):
    sf_check(x)
    sf_need(abs(x)<=4,'Series path uses |x| <= 4. See guide next for optional backends.')
def sf_bessel(n,x,modified=False):
    sf_small(x)
    sf_need(0<=n<=64,'Integer order 0..64.')
    return sf_series((x/2)**n/factorial(n),lambda k:(1 if modified else -1)*x*x/(4*k*(k+n)))
def sf_airy(x,bi):
    sf_small(x)
    def f(r):return sf_series(x**r,lambda k:x**3/((3*k+r)*(3*k+r-1)))
    u=sf_exp(sf_log(3)/3)
    y=f(0)/(u*u*sf_gamma(Q(2,3)))
    z=f(1)/(u*sf_gamma(Q(1,3)))
    return sf_root(3)*(y+z) if bi else y-z
def sf_special(name,x):
    if name=='gamma':return sf_gamma(x)
    if name=='loggamma':return sf_loggamma(x)
    if name=='digamma':return sf_psi(x)
    if name=='zeta':
        sf_need(x.denominator==1,'Integer order needed.')
        return sf_hurwitz(int(x))
    if name=='dirichlet':return sf_L(x)
    if name in ('airyai','airybi'):return sf_airy(x,name=='airybi')
    sf_small(x)
    if name in ('erf','erfc'):
        v=sf_series(x,lambda k:-x*x*(2*k-1)/(k*(2*k+1)))*2/sf_root(sf_pi())
        return v if name=='erf' else 1-v
    if name in ('fresnelc','fresnels'):
        r=int(name=='fresnels')
        return sf_series(x**(2*r+1)/(2*r+1),lambda k:-x**4*(4*k+2*r-3)/((2*k+r)*(2*k+r-1)*(4*k+2*r+1)))
    if name=='ei':
        sf_need(x!=0,'Ei has a singularity at zero.')
        return -sf_psi(Q(1))+sf_log(abs(x))+sf_series(x,lambda k:x*k/(k+1)**2)
    if name=='li2':
        sf_need(-1<=x<=1,'Real dilogarithm in [-1,1].')
        if x==1:return sf_pi()**2/6
        if x>Q(1,2):return sf_pi()**2/6-sf_log(x)*sf_log(1-x)-sf_special(name,1-x)
        if x<0:return -sf_special(name,x/(x-1))-sf_log(1-x)**2/2
        return sf_series(x,lambda k:x*k*k/(k+1)**2)
    raise ValueError('Unknown function')
def sf_uppergamma(a,x):
    sf_check(a);sf_small(x)
    sf_need(a>0 and x>=0,'Upper incomplete gamma uses a>0 and 0<=x<=4.')
    if x==0:return sf_gamma(a)
    return sf_gamma(a)-sf_exp(sf_log(x)*a-x)*sf_series(1/a,lambda k:x/(a+k))
def sf_const(key):
    if key=='catalan':return sf_L(-4)
    if key=='euler':return -sf_psi(Q(1))
    if key=='gompertz':return -sf_exp(1)*sf_special('ei',Q(-1))
    if key=='sierpinski':return sf_pi()*(2*sf_log(2)+3*sf_log(sf_pi())-2*sf_psi(Q(1))-4*sf_loggamma(Q(1,4)))
    a,b=sf_root(2),sf_ball(1)
    for _ in range(12):a,b=(a+b)/2,sf_root(a*b)
    gauss=sf_ball(1)/TernaryBall(b.lo,a.hi,sf_S)
    if key=='gauss':return gauss
    if key=='lemniscate':return 2*sf_pi()*gauss
    if key=='weierstrass':return sf_exp(sf_pi()/8+sf_log(2)*Q(3,4))/(2*sf_pi()*gauss)
    raise ValueError('Use catalan, euler, gompertz, sierpinski, gauss, lemniscate or weierstrass')

def sf_neumann(n,x):
    """Second-kind integer Bessel via Y0 and its derivative, then recurrence."""
    sf_small(x)
    sf_need(x>0 and 0<=n<=16,'Y requires 0<x<=4 and integer order 0..16.')
    h=a=d=Q(0)
    term=Q(1)
    for k in range(1,113):
        h+=Q(1,k)
        term*=-x*x/(4*k*k)
        a-=h*term
        d+=2*k*h*term/x
    # Both tails decrease in absolute value from here.
    f=sf_log(x/2)-sf_psi(Q(1))
    u=2*(f*sf_bessel(0,x)+sf_bounds(a,h*term))/sf_pi()
    v=2*(f*sf_bessel(1,x)-sf_bessel(0,x)/x+sf_bounds(d,224*h*term/x))/sf_pi()
    if n==0:return u
    for j in range(1,n):u,v=v,v*(2*j/x)-u
    return v

# tasks
import math,operator
from fractions import Fraction as Q


sci_FNS='gamma loggamma digamma erf erfc airyai airybi ei li2 fresnelc fresnels zeta dirichlet'.split()
sci_EXAMPLES={k:'1' for k in sci_FNS}
sci_EXAMPLES.update(gamma='1/3',loggamma='1/2',digamma='1/2',li2='1/2',zeta='3',dirichlet='-7',gammainc='1/2 1',besselj='0 1',bessely='0 1',besseli='0 1',agm='1 2',constant='catalan')
sci_EXACT=dict(factorial='60',multifac='15 3',doublefac='15',choose='100 40',fib='100',lucas='100',
           iroot='513 3',squaretest='81',perfectpower='-125',gcdext='21 55',lcm='12 18',popcount='1023',
           hamdist='123 456',bitset='12 0',bitclear='13 0',bitflip='13 1',bittest='13 1',bitlength='123',bitmask='16',
           scan0='7 0',scan1='24 0')
sci_EXAMPLES.update(sci_EXACT)
sci_EXAMPLES['pihex']='1000 64'
def sci_integer_root(x,k):
    sf_need(k>0 and x>=0,'Require nonnegative integer and positive degree.')
    if k==2:r=math.isqrt(x)
    elif x<2 or k==1:r=x
    elif k>=x.bit_length():r=1
    else:
        r=0
        for j in reversed(range((x.bit_length()+k-1)//k)):
            if (r+(1<<j))**k<=x:r+=1<<j
    return r,x-r**k
def sci_limit(n):
    sf_need(0<=n<=10000,'Use an integer 0..10000.')
    return n
def sci_exact(op,raw):
    args=list(map(int,raw.split()))
    sf_need(len(args)==len(sci_EXACT[op].split()),'Wrong number of arguments')
    x=args[0]
    y=args[1] if len(args)>1 else None
    if op=='iroot':
        r,v=sci_integer_root(x,sci_limit(y))
        return dict(root=r,remainder=v,exact=v==0)
    if op=='squaretest':return dict(square=x>=0 and math.isqrt(x)**2==x)
    if op=='perfectpower':
        if abs(x)<=1:return dict(power=True,base=x,degree=3)
        for k in range(2,abs(x).bit_length()+1):
            if x<0 and k%2==0:continue
            a,v=sci_integer_root(abs(x),k)
            if not v:return dict(power=True,base=a if x>0 else -a,degree=k)
        return dict(power=False)
    if op=='gcdext':
        a,b,u,v,w,z=x,y,1,0,0,1
        while b:
            q=a//b
            a,b,u,v,w,z=b,a%b,w,z,u-q*w,v-q*z
        t=1 if a>=0 else -1
        return dict(gcd=abs(a),u=u*t,v=v*t,verified=u*x+v*y==a)
    if op=='lcm':return dict(lcm=math.lcm(x,y))
    if op in ('fib','lucas'):
        a,b=0,1
        for bit in bin(sci_limit(x))[2:]:
            c,d=a*(2*b-a),a*a+b*b
            a,b=(d,c+d) if bit=='1' else (c,d)
        return {op:a if op=='fib' else 2*b-a}
    if op=='choose':return dict(binomial=math.comb(sci_limit(x),sci_limit(y)))
    if op.endswith('fac') or op=='factorial':
        step={'factorial':1,'doublefac':2}.get(op,y)
        sf_need(sci_limit(step)>0,'Stride must be positive.')
        return {op:math.prod(range(sci_limit(x),0,-step))}
    sf_need(x>=0 and (y is None or y>=0),'Use unsigned operands.')
    if op=='bitmask':return dict(mask=(1<<sci_limit(x))-1)
    if op=='hamdist':return dict(distance=(x^y).bit_count())
    if op=='popcount':return dict(ones=x.bit_count())
    if op=='bitlength':return dict(length=x.bit_length())
    flag=1<<sci_limit(y)
    if op in ('scan1','scan0'):
        a=(x if op=='scan1' else ~x)>>y
        return dict(index=None if a==0 else y+(a&-a).bit_length()-1)
    return {op:{'bitclear':x&~flag,'bitflip':x^flag,'bitset':x|flag,'bittest':bool(x&flag)}[op]}
def sci_run(op,raw,digits):
    if op=='pihex':return sci_pihex(*map(int,raw.split()))
    if op in sci_EXACT:
        from decimal import Decimal
        values=sci_exact(op,raw)
        # Serialize very large integers as exact decimal strings without disabling Python safeguards.
        return {'method':'exact integer',**{k:str(Decimal(v)) if type(v) is int and v.bit_length()>2100 else v for k,v in values.items()}}
    if op=='constant':v=sf_const(raw)
    else:
        sf_need(all(len(t)<64 and 'e' not in t.lower() for t in raw.split()),'Use small fractions or plain decimals.')
        a=list(map(Q,raw.split()))
        if op in sci_FNS:
            x,=a
            v=sf_special(op,x)
        elif op in ('besselj','besseli','bessely'):
            n,x=a
            sf_need(n.denominator==1,'Order must be an integer.')
            v=sf_neumann(int(n),x) if op=='bessely' else sf_bessel(int(n),x,op=='besseli')
        elif op=='gammainc':v=sf_uppergamma(*a)
        else:v=sf_agm(*a)
    places=min(digits,100)
    lo,hi=v.to_decimal_bounds(places)
    return dict(method='SAMcalc ternary interval',trits=sf_S,decimal_places=places,lower=lo,upper=hi)

def sci_pihex(offset,width):
    """BBP with outward integer endpoints. Offset zero begins with 243f."""
    sf_need(0<=offset<=1000000 and 1<=width<=512,'Offset 0..1000000 and count 1..512.')
    for guard in (16,32,64):
        m=width+guard
        scale=16**m
        lo=hi=0
        for j,c in [(1,4),(4,-2),(5,-1),(6,-1)]:
            x=0
            for i in range(offset+1):
                d=8*i+j
                x+=scale*pow(16,offset-i,d)//d
            for i in range(1,m+1):
                x+=(scale>>(4*i))//(8*(offset+i)+j)
            # Each floor loses less than one, remaining scaled tail <=1/15.
            y=x+offset+m+2
            lo+=min(c*x,c*y)
            hi+=max(c*x,c*y)
        if lo//16**guard==hi//16**guard:
            return dict(offset=offset,count=width,hexadecimal=format((lo//16**guard)%16**width,f'0{width}x'),guard=guard)
    raise ArithmeticError('Digit boundary unresolved.')

# optional
"""Optional accelerated commands. No global changes to the caller's MPFR context."""
from itertools import product
import os, sys, re
from pathlib import Path


def acc_lib():
    dep=os.environ.get('DUCK_GMP')
    if dep and dep not in sys.path:sys.path.append(dep)
    try:import gmpy2 as g
    except ImportError:raise ValueError('Optional gmpy2 unavailable. Native commands still work.') from None
    return g

acc_EXAMPLES={'mp':'128 nearest sqrt 2','fastspectrum':'96'}
def acc_run(op,raw,digits):
    g=acc_lib()
    if op=='fastspectrum':
        n=int(raw)
        sf_need(4<=n<=1024 and n%2==0,'Even length 4..1024.')
        c=acc_port(n,g)
        assert sum(c)==3**n and min(c)>=0
        i=next(j for j,x in enumerate(c) if x)
        return {'backend':'gmpy2 '+g.version(),'population':sum(c),'minimum misses':i,'best words':c[i],'counts by misses':c}
    bits,mode,*a=raw.split()
    bits=int(bits)
    sf_need(2<=bits<=32768,'Precision 2..32768 bits.')
    modes=dict(nearest=g.RoundToNearest,up=g.RoundUp,down=g.RoundDown,zero=g.RoundToZero,away=g.RoundAwayZero)
    sf_need(mode in modes,'Rounding: nearest up down zero away')
    opts=dict(precision=bits,round=modes[mode])
    sf_need(a,"Supply an MP operation.")
    if a[0]=='range':
        low,high=map(int,a[1:3])
        sf_need(-1000000<=low<0<high<=1000000,'Require -10^6 <= emin < 0 < emax <= 10^6.')
        opts.update(emin=low,emax=high)
        a=a[3:]
    kind,*v=a
    sf_need(all(re.fullmatch(r'[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:e[+-]?[0-9]{1,6})?',t) for t in v),'Plain decimal operands required.')
    with g.context(**opts) as c:
        c.clear_flags()
        if kind=='random':
            seed,count=map(int,v)
            sf_need(0<=seed<2**128 and 1<=count<=32,'Seed 0..2^128-1, count 1..32.')
            state=g.random_state(seed)
            val=[str(g.mpfr_random(state)) for _ in range(count)]
        elif kind.startswith('c.'):
            sf_need(mode=='nearest','Complex commands use nearest mode.')
            fn=kind[2:]
            sf_need(fn in 'add sub mul div sqrt log exp sin cos'.split(),'Unknown complex operation.')
            sf_need(len(v)==(4 if fn in ('add','sub','mul','div') else 2),'Supply real imaginary pairs.')
            val=str(getattr(g,fn)(*[g.mpc(g.mpfr(x),g.mpfr(y)) for x,y in zip(v[::2],v[1::2])]))
        else:
            sf_need(kind in ('next_above next_below next_toward sqrt add sub mul div gamma gamma_inc lngamma digamma log exp sin cos ai erf erfc j0 j1 y0 y1 jn yn agm zeta eint li2 const_pi const_euler const_catalan').split(),'Unknown real operation.')
            values=list(map(g.mpfr,v))
            if kind in ('jn','yn'):
                values[0]=int(v[0])
                sf_need(abs(values[0])<=10000,'Limit order to 10000.')
            val=str(getattr(g,kind)(*values))
        flags=[i for i in 'underflow overflow divzero invalid erange inexact'.split() if getattr(c,i)]
        return dict(backend='gmpy2 '+g.version(),bits=bits,rounding=mode,emin=c.emin,emax=c.emax,value=val,flags=flags)
def acc_port(n,g):
    # The same six-state transfer and quartic coefficient problem, with GMP integers.
    z=g.mpz(3)**(n+1)
    M=[[g.mpz(0)]*6 for _ in range(6)]
    for j,x in enumerate([-10,-7,-3,3,7,10]):
        for p,q in product(range(-1,2),repeat=2):
            i=sum(72*p+24*q+x>y for y in (-72,-54,0,54,72))
            hit=i==5 or (p==0 and q==-1 and x<6)
            M[i][j]+=z**(1-hit+int(q!=0 or abs(x)>8))
    R=M
    init=[]
    for k in range(1,5):
        R=[[sum(a*b for a,b in zip(r,c)) for c in zip(*M)] for r in R]
        init.append(sum(R[i][5-i] for i in range(6))//z**k)
    def mul(a,b):
        c=[g.mpz(0)]*(len(a)+len(b)-1)
        for i,u in enumerate(a):
            for j,v in enumerate(b):c[i+j]+=u*v
        return c
    Q=[1,-5-7*z,3+15*z+12*z*z,3-13*z-10*z*z-8*z**3,-3*z+10*z*z+2*z**4]
    P=mul(Q,init)[:4]
    m=n//2
    k=m-2
    while k:
        alt=[v*(-1)**i for i,v in enumerate(Q)]
        P=mul(P,alt)[k%2::2]
        Q=mul(Q,alt)[::2]
        k//=2
    v=P[0]+m+(1-m)*z+z**(m-2)*(1+(m-2)*z-(m-1)*z*z)
    out=[0]*(m-1)
    for _ in range(m+2):
        v,a=divmod(v,z)
        out.append(int(a))
    assert v==0
    return out


# pi_job
"""Independent resumable Chudnovsky preview. Integer endpoints and atomic JSON blocks."""
import argparse,hashlib,json,math,os,sys,tempfile
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

job_A,job_B,job_C=13591409,545140134,640320**3//24
def job_join(left,right):
    p,q,t=left
    P,Q,T=right
    return p*P,q*Q,t*Q+p*T
def job_split(a,b):
    if a+1==b:
        p=(6*a-5)*(2*a-1)*(6*a-1) if a else 1
        q=a**3*job_C if a else 1
        return p,q,(-1 if a%2 else 1)*p*(job_A+job_B*a)
    m=(a+b)//2
    return job_join(job_split(a,m),job_split(m,b))
def job_sha(data):return hashlib.sha256(data).hexdigest()
def job_atomic(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name,path)
def job_load(job):
    path,a,b=job
    if not path.is_file():return
    try:
        data,tag=path.read_bytes().rsplit(b'\n',1)
        if job_sha(data)!=tag.decode():return
        i,j,*v=json.loads(data)
        if i==a and j==b and len(v)==3:return tuple(int(x,16) for x in v)
    except (ValueError,TypeError):return
def job_work(job):
    path,a,b=job
    data=json.dumps([a,b,*map(hex,job_split(a,b))]).encode()
    job_atomic(path,data+b'\n'+job_sha(data).encode())
def job_fold(jobs):
    if len(jobs)==1:
        v=job_load(jobs[0])
        if v is None:raise RuntimeError('Block changed. Rerun to rebuild.')
        return v
    k=len(jobs)//2
    return job_join(job_fold(jobs[:k]),job_fold(jobs[k:]))
def job_main(argv):
    parser=argparse.ArgumentParser(description="Checkpointed parallel pi calculation")
    parser.add_argument('places',type=int)
    parser.add_argument('--workers',type=int,default=2)
    parser.add_argument('--blocks',type=int,default=16)
    parser.add_argument('--dir',action='append',type=Path)
    parser.add_argument('--backend',choices=['native','gmp'],default='native')
    parser.add_argument('--cache-merges',action='store_true')
    parser.add_argument('--pause-after',type=int)
    a=parser.parse_args(argv)
    n=a.places
    if not(1<=n<=(10000000 if a.backend=="gmp" else 1000000) and 1<=a.workers<=32 and 1<=a.blocks<=4096 and (a.pause_after is None or a.pause_after>0)):parser.error('1..1000000 native or 10000000 GMP places, 1..32 workers, 1..4096 blocks. Pause after a positive count.')
    dirs=[p/f'duck-pi-v1-{n}-{a.blocks}' for p in (a.dir or [Path.home()/'Duck/Jobs'])]
    for folder in dirs:folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    terms=n//14+5
    k=min(a.blocks,terms)
    jobs=[(dirs[i%len(dirs)]/f'part-{i}.json',terms*i//k,terms*(i+1)//k) for i in range(k)]
    pending=[j for j in jobs if job_load(j) is None]
    print(f'Reused {k-len(pending)}/{k} blocks. Workers {a.workers}.',flush=True)
    if pending:
        with ProcessPoolExecutor(max_workers=a.workers) as ex:
            list(ex.map(_work43 if a.backend=="gmp" else job_work,pending[:a.pause_after]))
    if a.pause_after and len(pending)>a.pause_after:
        print('Paused. Repeat without --pause-after to resume.')
        return
    # Positive alternating series. Consecutive partial sums bracket its limit.
    s,stats=_finish43(jobs,terms,n,a.backend,a.cache_merges)
    print('Merge backend',a.backend,'reused',stats['reused'],'written',stats['written'])
    data=(s[0]+'.'+s[1:]+'\n').encode()
    out=dirs[0]/'pi.txt'
    job_atomic(out,data)
    manifest={'merge_backend':a.backend,'merges':stats,'places':n,'terms':terms,'sha256':job_sha(data),'method':'Chudnovsky, two partial sums and integer root enclosure',
        'block_hashes':[job_sha(j[0].read_bytes()) for j in jobs]}
    job_atomic(out.with_suffix('.json'),json.dumps(manifest,indent=2).encode())
    print(out,job_sha(data))


# 4.1 · Exact observation, LM-X01-D/E/F
def _orbit_rank(rows):
    basis={}
    for row in rows:
        v=list(map(Fraction,row))
        for j,b in basis.items():
            if v[j]:v=[x-v[j]*y for x,y in zip(v,b)]
        p=next((i for i,x in enumerate(v) if x),None)
        if p is not None:basis[p]=[x/v[p] for x in v]
    return len(basis)

def _orbit_matrix(matrix):
    a=[list(map(_rational,row)) for row in matrix]
    if not a or any(len(r)!=len(a) for r in a):raise ValueError("Expected a nonempty square matrix")
    return a

def operator_order(matrix):
    """Degree of the minimal polynomial by rational matrix powers."""
    A=_orbit_matrix(matrix);n=len(A)
    P=[[int(i==j) for i in range(n)] for j in range(n)]
    rows=[]
    for _ in range(n):
        rows.append(sum(P,[]))
        P=[[sum(x*y for x,y in zip(row,col)) for col in zip(*A)] for row in P]
    return _orbit_rank(rows)

def observe(matrix,start,readout):
    """Exact start and scalar minimal recurrences, with a finite Hankel certificate."""
    A=_orbit_matrix(matrix);n=len(A)
    x=list(map(_rational,start));u=list(map(_rational,readout))
    if len(x)!=n or len(u)!=n:raise ValueError('Expected matching vectors')
    v=transfer_recurrence(A,x);d=v['order']
    y=[sum(a*b for a,b in zip(u,row)) for row in v['vectors'][:d]]
    for i in range(d,2*n):
        y.append(sum(a*b for a,b in zip(v['weights'],y[i-d:i])))
    if any(y):
        M=[[int(i+1==j) for j in range(d)] for i in range(d-1)]+[v['weights']]
        s=transfer_recurrence(M,y[:d])
    else:s=dict(order=0,weights=[])
    h=_orbit_rank([y[i:i+n] for i in range(n)])
    if s['order']!=h:raise ArithmeticError('Hankel check failed')
    m=operator_order(A)
    out=dict(operator_order=m,vector_order=d,scalar_order=h,start_loss=m-d,readout_loss=d-h,
             weights=s['weights'],samples=y,hankel_rank=h)
    if n==2:
        (a,b),(c,e)=A;i,j=x;p,q=u
        out.update(start_factor=c*i*i+(e-a)*i*j-b*j*j,readout_factor=b*p*p+(e-a)*p*q-c*q*q)
    return out

def probe_design(n):
    """Fixed rational probes. Dimensions above three use the E grid."""
    if type(n)!=int or n<1:raise ValueError("Expected a positive dimension")
    if n==1:yield [1],[1]
    elif n==2:yield from [([1,0],[0,1]),([0,1],[1,0]),([1,1],[1,-1])]
    elif n==3:yield from SEVEN41
    else:
        for t in range(n*(n*n-1)+1):
            yield [t**j for j in range(n)],[t**(n*j) for j in range(n)]

def probe_matrix(matrix,all_pairs=False):
    A=_orbit_matrix(matrix);rows=[]
    for x,u in probe_design(len(A)):
        r=observe(A,x,u)
        rows.append(dict(start=x,readout=u,**r))
        if not all_pairs and r['scalar_order']==r['operator_order']:break
    return dict(trials=rows,full=[i+1 for i,r in enumerate(rows) if r['scalar_order']==r['operator_order']])

def face_scan(upper,lower):
    """SAM Foundations rev5, time order. Equal pairs have two lifts."""
    if len(upper)!=4 or len(lower)!=4 or any(x not in (-1,1) for x in [*upper,*lower]):raise ValueError('Two rings of four signs required')
    trits=[(x-y)//2 for x,y in zip(upper,lower)]
    work=sum(x*y for x,y in zip(trits,(-23,-21,9,27)))
    def quarter(r):return [(r[0]-r[2])//2,(r[3]-r[1])//2]
    return dict(trits=trits,value=trits_to_int(trits),work=work,wheel=work%54,quarter=work%4,upper_Q=quarter(upper),lower_Q=quarter(lower),preimages=2**trits.count(0),
                agreement=[(x+y)//2 for x,y in zip(upper,lower)])

def recovery_margin(width,channels,erasures=0,faults=0,tolerance=0):
    """122 FOUR-002. Installed signed_readings layout, worst-case budgets."""
    if any(type(x)!=int or x<0 for x in (width,channels,erasures,faults,tolerance)) or min(width,channels)<1 or erasures>channels:raise ValueError('Invalid channel budgets')
    k=channels-erasures-2*faults
    gap=3**((k-1)*width//channels) if k>0 else 0
    return dict(gap=gap,max_tolerance=(gap-1)//2 if gap else None,guaranteed=2*tolerance<gap)

# Adapted from DRX-000122 THREE blocks.py
"""Exact ordered-pair enumerator. Tests per block are (auxiliary?, limit) pairs."""
from collections import defaultdict
def _pair_setup(widths,tests):
 assert len(widths)==len(tests)>0 and min(widths)>0
 N=3**sum(widths)
 M=N+1
 rad=[3**b for b in widths]
 cuts=[{-M,0,M} for _ in widths]
 specials=[]
 for i,row in enumerate(tests):
  B=rad[i]
  P=N//B
  spec={0}
  seeds=set()
  for aux,t in row:
   assert t>=0
   if aux: seeds.add(t)
   else:
    for a in {t//P,(t+P-1)//P}:
     if a>=B:continue
     spec.update((a,-a))
     seeds.update((2*P*a-t,2*P*a+t))
  specials.append(sorted(spec))
  for x in seeds:
   if abs(x)>M:continue
   for k in range(len(widths)):
    j=(i+k)%len(widths)
    x%=M
    cuts[j].update((x,-x,M-x,x-M))
    x*=rad[j]
 def cells(s):
  s=sorted(s)
  return [(s[j//2],s[(j+1)//2]) for j in range(2*len(s)-1)]
 return N,rad,list(map(cells,cuts)),specials

def _pair_layers(widths,tests):
 N,rad,cells,specials=_pair_setup(widths,tests)
 M=N+1
 for i,B in enumerate(rad):
  P=N//B
  targets=cells[(i+1)%len(rad)]
  edges=[]
  for a,b in cells[i]:
   weights=defaultdict(int)
   for j,(c,e) in enumerate(targets):
    if (a==b)!=(c==e):continue
    lo=max(1-B,-((c-B*a)//M))
    hi=min(B-1,(B*b-e)//M)
    if lo>hi:continue
    def add(l,h):
     if l>h:return
     cost=0
     for aux,t in tests[i]:
      if aux:cost+=max(abs(a),abs(b))>t
      elif l==h and abs(P*abs(l)-t)<P:
       cost+=max(abs(2*P*l-a),abs(2*P*l-b))>t
      else:cost+=P*abs(l)>t
     weights[j,cost]+=(h-l+1)*(2*B-abs(l)-abs(h))//2
    for x in specials[i]:
     if lo<=x<=hi:
      add(lo,x-1)
      add(x,x)
      lo=x+1
    add(lo,hi)
   edges.append([(j,c,w) for (j,c),w in weights.items()])
  yield edges

def _pair_profile(widths,tests):
 L=list(_pair_layers(widths,tests))
 m=len(L[0])
 hist=[0]*(sum(map(len,tests))+1)
 for start in range(m):
  dp={(start,0):1}
  for edges in L:
   nxt=defaultdict(int)
   for (i,k),v in dp.items():
    for j,c,w in edges[i]:nxt[j,k+c]+=v*w
   dp=nxt
  for (j,k),v in dp.items():
   if j==m-start-1:hist[k]+=v
 N=3**sum(widths)
 if sum(hist)!=N*N:raise ArithmeticError("Population mismatch")
 hist[0]-=N
 return hist
def _pair_installed(n,limits):
 m=len(limits)
 widths=[(i+1)*n//m-i*n//m for i in range(m)] if m<=n else [1]*n
 tests=[[] for _ in widths]
 slots=[(i,False) for _ in range(m//len(widths)) for i in range(len(widths))]
 r=m%len(widths)
 slots.extend((i,True) for i in range(n) if (i+1)*r//n>i*r//n)
 for (i,aux),t in zip(slots,limits):
  if t is not None:tests[i].append((aux,t))
 return _pair_profile(widths,tests)

SEVEN41=(((2, -4, -5), (-4, -3, -4)), ((-4, 4, -5), (-5, 3, 2)), ((5, -4, -4), (-2, -4, 5)), ((0, -2, -5), (3, 2, -4)), ((-5, -5, 0), (4, 5, -4)), ((5, 4, 2), (3, 4, -5)), ((4, 2, -3), (-1, 3, -4)))
def pair_profile(width,limits,faults=0):
    """None masks an installed slot. Limits are pair differences, not error radii."""
    limits=list(limits)
    if type(width)!=int or width<1 or not limits or type(faults)!=int or faults<0 or any(t is not None and (type(t)!=int or t<0) for t in limits):raise ValueError("Invalid pair profile")
    hist=_pair_installed(width,limits)
    return dict(counts=hist,ambiguous_pairs=sum(hist[:2*faults+1]),population=3**width)

# 122 ONE demo.py. Recover exact binary words with the (1,-2)/11 pilot.
def pilot_measure(word):
    q=len(word)
    if q<2 or any(x not in (0,1) for x in word):raise ValueError('Binary word of length >=2 required')
    z=[11*x for x in word];z[0]+=1;z[1]-=2
    return [Fraction(sum((q*sum(z[(j+i*q)//m] for i in range(m))-m*sum(z))**2 for j in range(q)),121*q**3) for m in range(1,q//2+1)]

def pilot_decode(q,mse):
 from itertools import product
 F=Fraction
 mse=list(map(_measurement,mse))
 result=jump_correlations(q,mse)
 j=result['correlations']
 J=[0]+list(j)+list(reversed(j[:(q-1)//2]))
 J[0]=-sum(J)
 C=[0,-J[0]/2]
 for d in range(1,q-1):C.append(2*C[-1]-C[-2]-J[d])
 P=[1,-2]+[0]*(q-2)
 ac=lambda y,d:sum(a*b for a,b in zip(y,y[d:]+y[:d]))
 R=[11*c-F(ac(P,d)-ac(P,0),11) for d,c in enumerate(C)]
 if any(t.denominator!=1 for t in R):return []
 R=[int(t)%11 for t in R]
 # Binary folding, retain paths
 V=list(product(range(2),repeat=2))
 out=[]
 for v in V:
    def ok(w,u,d):
        return (w[0]+u[1]-2*(w[1]+u[0])-2*(v[1]-2*v[0]))%11==R[d]
    paths=[[v]]
    for d in range(1,(q+1)//2):
        paths=[path+[u] for path in paths for u in V if ok(path[-1],u,d)]
    for path in paths:
        w=path[-1]
        if not (w[0]==w[1] if q%2 else ok(w,w[::-1],q//2)):continue
        x=[None]*q
        for d,(a,b) in enumerate(path,1):x[d]=a;x[1-d]=b
        out.append(tuple(x))
 return [x for x in out if pilot_measure(x)==mse]

def gln_lookup(query,limit=8,root=None):
    """Read local GLnDesk data only. Use @module:line to retrieve verified context."""
    import sqlite3,re,os
    from pathlib import Path
    home=Path(root or os.environ.get('DUCK_GLN') or Path.home()/'SAM_Research_Overflow/LeanMachine/GLnDesk').resolve()
    if not (home/'catalog.sqlite').is_file():raise ValueError('Set DUCK_GLN to an indexed GLnDesk directory')
    if not 1<=limit<=30:raise ValueError('Choose 1 to 30 results')
    rev=json.loads((home/'data/receipt.json').read_text())['rev']
    db=sqlite3.connect((home/'catalog.sqlite').as_uri()+'?mode=ro',uri=True)
    try:
        db.execute('pragma query_only=on')
        if query.startswith('@'):
            match=re.fullmatch(r'@(\d+):(\d+)',query)
            if not match:raise ValueError('Expected @module:line')
            mid,ln=map(int,match.groups())
            row=db.execute('select path,sha from modules where id=?',(mid,)).fetchone()
            if not row:raise ValueError('Unknown module')
            path,h=row;src=(home/'data/src').resolve();file=(src/path).resolve()
            if not file.is_relative_to(src):raise ValueError('Invalid source path')
            b=file.read_bytes()
            if hashlib.sha256(b).hexdigest()!=h:raise ValueError('Source hash mismatch')
            lines=b.decode().splitlines()
            if not 1<=ln<=len(lines):raise ValueError('Line out of range')
            return dict(revision=rev,path=path,sha256=h,first=max(1,ln-2),lines=[x[:1200] for x in lines[max(0,ln-3):ln+7]])
        tokens=re.findall(r'[^\W_]+',query)
        if not 1<=len(tokens)<=10:raise ValueError('Use 1 to 10 search terms')
        q=' AND '.join('"'+t+'"*' for t in tokens)
        rows=db.execute('select mid,ln,kind,name,path,sha from hits join modules on mid=modules.id where hits match ? order by hits.rowid limit ?',(q,limit))
        return dict(revision=rev,matches=[dict(id=f'@{i}:{l}',kind=k,name=v,path=p,sha256=h) for i,l,k,v,p,h in rows])
    finally:db.close()

OBS_EXAMPLES={'orbitread':'1 2 ; 0 1 | 0 1 | 0 1','probes':'1 2 0 ; 0 1 3 ; 0 0 1',
 'unfaces':'0 0 0 0 0 +-??????','faces':'+--+ +---','margin':'6 4 1 0 3','pairprofile':'4 0 0 - 0','pilot':'10110010',
 'unpilot':'2 16/121','gln':'pow_mem_sols'}
def _obs_run(op,args):
    def matrix(text):
        A=[row.split() for row in text.split(';')]
        if not 1<=len(A)<=12 or any(len(r)!=len(A) for r in A):raise ValueError('Use a square matrix up to 12 rows')
        if any(len(x)>45 or 'e' in x.lower() for row in A for x in row):raise ValueError('Use short literal entries')
        return A
    a=args.split()
    if op=='gln':return gln_lookup(args)
    if op=='orbitread':
        M,x,u=args.split('|')
        if 'e' in args.lower():raise ValueError('Use literal fractions')
        return observe(matrix(M),x.split(),u.split())
    if op=='probes':
        A=matrix(args)
        return probe_matrix(A,all_pairs=len(A)<=3)
    if op=='unfaces':
        if len(a)!=6 or len(a[5])!=8 or set(a[5])-set('+-?'):raise ValueError('Supply wheel, four Q coordinates and eight + - ? signs')
        known={i:1 if c=='+' else -1 for i,c in enumerate(a[5]) if c!='?'}
        return dict(rings=face_candidates(int(a[0]),list(map(int,a[1:3])),list(map(int,a[3:5])),known))
    if op=='faces':
        if len(a)!=2 or any(c not in '+-' for c in ''.join(a)):raise ValueError('Use two sign strings')
        return face_scan(*[[1 if c=='+' else -1 for c in row] for row in a])
    if op=='margin':
        if len(a)!=5 or not 1<=int(a[0])<=10000:raise ValueError('Use width channels erasures faults tolerance')
        return recovery_margin(*map(int,a))
    if op=='pairprofile':
        if not 3<=len(a)<=14 or not 1<=int(a[0])<=64:raise ValueError('Use width (1–64), faults and up to 12 limits')
        return pair_profile(int(a[0]),[None if t=='-' else int(t) for t in a[2:]],int(a[1]))
    if op=='pilot':
        if not 2<=len(args)<=64 or set(args)-set('01'):raise ValueError('Use 2–64 bits')
        return dict(mse=pilot_measure(list(map(int,args))))
    if op=='unpilot':
        if not a or not 2<=int(a[0])<=64 or 'e' in args.lower():raise ValueError('Use length 2–64 then exact MSEs')
        return dict(words=pilot_decode(int(a[0]),a[1:]))

def hidden_modes(n,pairs):
    """LM-X01-E. Construct a full-order integer matrix hiding a mode from each fixed pair."""
    from math import lcm
    Q=Fraction
    rank=_orbit_rank
    def mv(A,v):return [sum(x*y for x,y in zip(row,v)) for row in A]
    if type(n)!=int or n<1:raise ValueError('Positive dimension required')
    pairs=[(list(map(_rational,x)),list(map(_rational,u))) for x,u in pairs]
    if len(pairs)>n*(n-1) or any(len(v)!=n or len(u)!=n for v,u in pairs):raise ValueError('Use at most n(n−1) pairs of dimension n')
    def dot(u,v):return sum(x*y for x,y in zip(u,v))
    def transpose(M):return list(zip(*M))
    def mm(M,N):return [[dot(u,v) for v in transpose(N)] for u in M]
    def eye(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
    def reduce(R,n):
     R=[list(map(Q,r)) for r in R];piv=[]
     for j in range(n):
      k=len(piv);i=next((i for i in range(k,len(R)) if R[i][j]),None)
      if i is None:continue
      R[i],R[k]=R[k],R[i];R[k]=[x/R[k][j] for x in R[k]]
      for h in range(len(R)):
       if h!=k:R[h]=[x-R[h][j]*y for x,y in zip(R[h],R[k])]
      piv.append(j)
     return R,piv
    def inverse(M):
     n=len(M);R,p=reduce([list(r)+e for r,e in zip(M,eye(n))],n)
     if len(p)!=n:raise ValueError('singular')
     return [row[n:] for row in R]
    def kernel(M,n):
     R,p=reduce(M,n);out=[]
     for i,e in enumerate(eye(n)):
      if i not in p:
       for j,r in zip(p,R):e[j]=-r[i]
       out.append(e)
     return out
    def complete(v,B,n):
     cols=[v]
     for z in B+eye(n):
      if rank(cols+[z])>len(cols):cols.append(z)
     return transpose(cols)
    def defeat(n,pairs):
     if n==1:return eye(1)
     l=kernel([v for v,u in pairs[:n-1]],n)[0];H=kernel([l],n)
     rest=pairs[n-1:];U=[u for v,u in rest]
     if rank(U)<n:
      w=kernel(U,n)[0]
      return complete(w,H,n)
     idx=[]
     for i,u in enumerate(U):
      if rank([l]+[U[j] for j in idx]+[u])>len(idx)+1:idx.append(i)
     w=kernel([U[j] for j in idx],n)[0]
     P=transpose([w]+H);inv=inverse(P)
     smaller=[(mv(inv,v)[1:],mv(transpose(P),u)[1:]) for i,(v,u) in enumerate(rest) if i not in idx]
     return transpose([w]+transpose(mm(transpose(H),defeat(n-1,smaller))))
    P=defeat(n,pairs+ [([0]*n,[0]*n)]*(n*(n-1)-len(pairs)))
    R=inverse(P)
    M=mm([[x*(i+1) for i,x in enumerate(row)] for row in P],R)
    scale=lcm(*(x.denominator for row in M for x in row))
    A=[[int(x*scale) for x in row] for row in M]
    misses=[[i for i,(x,y) in enumerate(zip(mv(R,v),mv(transpose(P),u))) if x*y==0] for v,u in pairs]
    if any(not m for m in misses) or operator_order(A)!=n:raise ArithmeticError('Witness failure')
    return dict(matrix=A,missing_modes=misses,scale=scale)

def family_observations(form,assignments,start,readout):
    """Signed parameter names or literal rational entries. No expression evaluation."""
    for values in assignments:
        def cell(x):
            if isinstance(x,str) and x.lstrip('-') in values:
                return (-1 if x.startswith('-') else 1)*_rational(values[x.lstrip('-')])
            return _rational(x)
        A=[[cell(x) for x in row] for row in form]
        yield dict(parameters=values,matrix=A,**observe(A,start,readout))

def face_candidates(wheel,upper_Q,lower_Q,known=None):
    """All compatible rings. Indices 0..3 upper, 4..7 lower. Scan starts at 0."""
    from itertools import product
    known={} if known is None else known
    if type(wheel)!=int or not 0<=wheel<54 or len(upper_Q)!=2 or len(lower_Q)!=2 or any(x not in (-1,0,1) for x in [*upper_Q,*lower_Q]) or any(k not in range(8) or v not in (-1,1) for k,v in known.items()):
        raise ValueError('Invalid wheel, Q or known signs')
    out=[]
    for w in product((-1,1),repeat=8):
        if any(w[k]!=v for k,v in known.items()):continue
        r=face_scan(w[:4],w[4:])
        if (r['wheel'],r['upper_Q'],r['lower_Q'])==(wheel,list(upper_Q),list(lower_Q)):
            out.append(''.join('+' if x==1 else '-' for x in w))
    return out

def binary_jumps(q,mse,weight,error):
    """122 TWO-003. Binary rings only, known weight and uniform phases."""
    e=_measurement(error)
    if type(q)!=int or q<2 or type(weight)!=int or not 0<=weight<=q or not 0<=e<Fraction(1,q):
        raise ValueError('Require binary weight 0..q and absolute error strictly below 1/q')
    fixed=[]
    for m,y in enumerate(mse,1):
        y=_measurement(y)
        r=m*weight*(q-m*weight)
        z=Fraction(r+2*q*round((q*q*y-r)/(2*q)),q*q)
        if abs(z-y)>e or z<0 or (m==1 and z!=Fraction(weight*(q-weight),q*q)):
            raise ValueError('Inconsistent with the declared error or weight')
        fixed.append(z)
    return dict(corrected=fixed,**jump_correlations(q,fixed))

# 4.2 portable experiments. Only literal operands are replayed.
from fractions import Fraction as _F42
import math as _m42
def _need42(condition, message='Invalid operands'):
    if not condition: raise ValueError(message)

def _json42(x):
    return json.loads(json.dumps(x,default=str,allow_nan=False))

def _hash42(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def decode_bits(data, count, order='msb', signs=(1,-1)):
    _need42(order in ('msb','lsb') and 0<=count<=8*len(data) and len(signs)==2)
    return [signs[(data[i//8]>>(7-i%8 if order=='msb' else i%8))&1] for i in range(count)]

def experiment_bundle(commands, *, digits=50, inputs=None, conventions=None, checks=(), corrections=()):
    """Single portable JSON document, with literal command order and comparison pairs."""
    _need42(isinstance(commands,(list,tuple)) and commands)
    records=[]
    for cmd in commands:
        try: records.append(experiment_receipt(cmd,digits))
        except (ValueError,ArithmeticError,IndexError,TypeError) as err:
            records.append(dict(error=type(err).__name__,detail=str(err),command=cmd))
    conventions=dict(dict(bit_order='msb',signs=[1,-1],matrix='rows',polynomial='ascending except charpoly and traces',index_origin=0),**(conventions or {}))
    data={}
    for name,raw in (inputs or {}).items():
        data[name]=dict(hex=raw.hex(),sha256=hashlib.sha256(raw).hexdigest(),
            decoded_digest=_hash42(decode_bits(raw, len(raw)*8,conventions['bit_order'],conventions['signs'])))
    tests=[]
    for i,j in checks:
        _need42(0<=i<len(records) and 0<=j<len(records))
        tests.append(dict(pair=[i,j],equal='record' in records[i] and 'record' in records[j] and records[i]['record']['result']==records[j]['record']['result']))
    body=_json42(dict(schema='duck-bundle-1',version=__version__,digits=digits,operands=data,
        conventions=conventions,commands=commands,receipts=records,checks=tests,corrections=corrections))
    return dict(body=body,sha256=_hash42(body))

def verify_bundle(bundle):
    b=bundle['body']
    if _hash42(b)!=bundle['sha256']:return False
    return bundle==experiment_bundle(b['commands'],digits=b['digits'],inputs={k:bytes.fromhex(v['hex']) for k,v in b['operands'].items()},
        conventions=b['conventions'],checks=[c['pair'] for c in b['checks']],corrections=b['corrections'])

def work_ledger(discovery, ordinary, specialized, repetitions=1):
    d,a,b=map(_F42,(discovery,ordinary,specialized))
    _need42(min(d,a,b)>=0 and type(repetitions)==int and repetitions>=0)
    return dict(ordinary=a*repetitions,specialized=d+b*repetitions,break_even=_m42.ceil(d/(a-b)) if a>b else (0 if not d else None))

# DRX-124 ONE, segmented prime powers and packed variance.
def _events42(N,B):
    from heapq import merge
    seeds=sieve_primes(_m42.isqrt(N))
    powers=[]
    for p in seeds:
        x=p*p
        while x<=N:
            powers.append((x,p))
            x*=p
    def ordinary():
        for i in range(2,N+1,B):
            end=min(i+B,N+1)
            z=bytearray([1])*(end-i)
            for p in seeds:
                if p*p>=end:break
                x=max(p*p,((i+p-1)//p)*p)
                if x<end:z[x-i::p]=bytes(1+(end-1-x)//p)
            for j,ok in enumerate(z):
                if ok:yield i+j,i+j
    yield from merge(ordinary(),sorted(powers))

def lcm_digit_events(limit,base=54,block=1048576,bits=128):
    """Yield position, prime, digit jump, floor(log_base(LCM)). Inclusive."""
    _need42(all(type(i)==int for i in (limit,base,block,bits)) and limit>=0 and base>=2 and block>0 and bits>0)
    last=1
    while True:
        a=b=S=1<<bits
        index=0
        for x,p in _events42(limit,block):
            a*=p;b*=p
            f=1;j=0
            while a>=base*S*f:f*=base;j+=1
            if b>=base*S*f:
                bits*=2
                break
            index+=j
            a//=f;b=-(-b//f)
            if x>last:
                last=x
                yield x,p,j,index
        else:return

def lcm_indices(queries,base=54,**opts):
    seq=list(queries)
    _need42(seq==sorted(seq) and all(type(i)==int and i>=0 for i in seq))
    out=[];i=k=0
    for x,_,_,j in lcm_digit_events(seq[-1] if seq else 0,base,**opts):
        while seq[i]<x:out.append(k);i+=1
        k=j
    return out+[k]*(len(seq)-i)

base54_reference=base54_differences
def base54_differences(count):
    r=range(1,ObservationPlan._natural(count)+1)
    q=sorted({j*i*i for i in r for j in (4,8)})
    d=dict(zip(q,lcm_indices(q)))
    for i in r:yield d[8*i*i]-2*d[4*i*i]

pilot_reference=pilot_measure
def _circ42(a,b):
    n=len(a)
    c=_integer_convolution(a,b,2*n-1,'packed')
    return [c[i]+c[n+i] for i in range(n-1)]+[c[n-1]]

def variance_stream(values,denominator=1):
    """Integer inputs divided by denominator. Yield folded slot, numerator, denominator."""
    q=len(values)
    _need42(q>=2 and type(denominator)==int and denominator>0 and all(type(t)==int for t in values))
    a=[v-values[i-1] for i,v in enumerate(values)]
    j=_circ42(a,a[:1]+a[:0:-1])
    den=2*denominator**2*q*q
    if q&(q-1):
        for m in range(1,q//2+1):
            yield m,-sum(c*r*(q-r) for i,c in enumerate(j) for r in [i*m%q]),den
        return
    h=q.bit_length()-1
    powers={}
    for k in range(1,h+1):
        u=[1]
        for _ in range(1,1<<max(0,k-2)):u.append(u[-1]*5%(1<<k))
        powers[k]=u
    layers=[[j[t<<b]*(2 if h-b>=2 else 1) for t in powers[h-b]] for b in range(h)]
    for a in range(h):
        total=[0]*len(powers[h-a])
        for b in range(h-a):
            k=h-a-b
            u=powers[k];size=len(u)
            weights=[sum(layers[b][i::size]) for i in range(size)]
            c=_circ42([-t*((1<<k)-t) for t in u],weights[:1]+weights[:0:-1])
            for i in range(len(total)):total[i]+=c[i%size]<<(2*(a+b))
        for t,num in zip(powers[h-a],total):
            m=t<<a
            yield min(m,q-m),num,den

def variance_profile(word,pilot='raw'):
    _need42(len(word)>=2 and all(t in (0,1) for t in word),'Expected binary history')
    d,u,v={'raw':(1,0,0),'11':(11,1,-2),'8':(8,1,3),'marker':(1,1,0)}[pilot]
    if pilot=='marker':_need42(word[0]==0,'Marker requires empty site zero')
    z=[int(t)*d for t in word];z[0]+=u;z[1]+=v
    out=[None]*(len(z)//2)
    for m,num,den in variance_stream(z,d):out[m-1]=_F42(num,den)
    return out

def pilot_measure(word):
    return variance_profile(word,'11')

def _mat42(A,square=False):
    _need42(A and A[0] and all(len(r)==len(A[0]) for r in A) and (not square or len(A)==len(A[0])),'Check matrix dimensions')
    return [list(map(_F42,r)) for r in A]
def _eye42(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def _dot42(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def _mv42(A,b):return [_dot42(r,b) for r in A]
def _mm42(A,B):return [_mv42(list(zip(*B)),r) for r in A]
def monic_from_traces(n,p):
    p=list(map(_F42,p))
    _need42(1<=n<=len(p),'Supply at least n traces starting at power one')
    c=[_F42(1)]
    for k in range(1,len(p)+1):
        v=-sum(c[j]*p[k-j-1] for j in range(min(k,n+1)))
        if k<=n:c.append(v/k)
        else:_need42(v==0,'Inconsistent surplus trace')
    return c
def trace_profile(A):
    A=_mat42(A,True);n=len(A);P=A;t=[]
    for k in range(n):
        t.append(sum(P[i][i] for i in range(n)))
        if k+1<n:P=_mm42(P,A)
    return dict(traces=t,descending=monic_from_traces(n,t),minimal_degree=operator_order(A))
def solve_readings(A,y,error=None):
    A=_mat42(A,True);n=len(A);y=list(map(_F42,y))
    e=list(map(_F42,[0]*n if error is None else error))
    _need42(len(e)==len(y)==n and min(e)>=0)
    B=_inverse(A);x=_mv42(B,y)
    return dict(center=x,residual=[a-b for a,b in zip(_mv42(A,x),y)],radii=[_dot42(list(map(abs,r)),e) for r in B],inverse=B)

def smith(A):
    """Unimodular row and column operations, including divisibility repair."""
    M=_mat42(A)
    _need42(all(x.denominator==1 for r in M for x in r),'Integer matrix required')
    M=[list(map(int,r)) for r in M]
    m,n=len(M),len(M[0]);U,V=_eye42(m),_eye42(n)
    def row(i,j,t):
        for X in (M,U):X[i]=[a+t*b for a,b in zip(X[i],X[j])]
    def col(i,j,t):
        for X in (M,V):
            for r in X:r[i]+=t*r[j]
    def swap(i,j,k):
        for X in (M,U):X[i],X[k]=X[k],X[i]
        for X in (M,V):
            for r in X:r[j],r[k]=r[k],r[j]
    for k in range(min(m,n)):
        while True:
            v=min(((abs(M[i][j]),i,j) for i in range(k,m) for j in range(k,n) if M[i][j]),default=None)
            if v is None:break
            _,i,j=v;swap(i,j,k)
            if M[k][k]<0:row(k,k,-2)
            p=M[k][k]
            for i in range(k+1,m):row(i,k,-(M[i][k]//p))
            for j in range(k+1,n):col(j,k,-(M[k][j]//p))
            if any(M[i][k] for i in range(k+1,m)) or any(M[k][k+1:]):continue
            bad=next((i for i in range(k+1,m) if any(x%p for x in M[i][k+1:])),None)
            if bad is None:break
            row(k,bad,1)
            # Force a smaller pivot before choosing another minimum.
            for j in range(k+1,n):col(j,k,-(M[k][j]//p))
    d=[M[i][i] for i in range(min(m,n)) if M[i][i]]
    _need42(_mm42(_mm42(U,A),V)==M,'Smith certificate mismatch')
    return dict(U=U,D=M,V=V,factors=d,kernel=[list(v) for v in list(zip(*V))[len(d):]])

def integer_solve(A,b,modulus=None):
    z=smith(A);d=z['factors'];V=z['V'];n=len(V)
    _need42(all(type(x)==int for x in b) and (modulus is None or type(modulus)==int and modulus>1))
    y=_mv42(z['U'],b);x=[0]*n;gen=z['kernel'][:]
    for i,v in enumerate(y):
        a=d[i] if i<len(d) else 0
        g=_m42.gcd(a,modulus or 0)
        if (v%g if g else v):
            return dict(status='infeasible',row=z['U'][i],divisor=g,value=v,smith=z)
        if a:
            if modulus:
                m=modulus//g
                x[i]=v//g*pow(a//g,-1,m)%m
                if g>1:gen.append([r[i]*m%modulus for r in V])
            else:x[i]=v//a
    sol=_mv42(V,x)
    if modulus:sol=[a%modulus for a in sol]
    return dict(status='solved',solution=sol,generators=gen,modulus=modulus,smith=z)

# Polynomials in ascending order; canonical zero is [0].
def _poly42(p):
    a=list(map(_F42,p)) or [_F42(0)]
    while len(a)>1 and not a[-1]:a.pop()
    return a
def _peval42(p,x):
    y=0
    for a in reversed(p):y=y*x+a
    return y
def _pd42(p):return _poly42(i*c for i,c in enumerate(p) if i)
def _pmul42(a,b):
    a,b=_poly42(a),_poly42(b)
    u=_m42.lcm(*(x.denominator for x in a));v=_m42.lcm(*(x.denominator for x in b))
    z=_integer_convolution([int(x*u) for x in a],[int(x*v) for x in b],len(a)+len(b)-1,'auto')
    return _poly42(_F42(x,u*v) for x in z)
def poly_divide(p,q):
    p,q=_poly42(p),_poly42(q)
    _need42(q!=[0],'Zero polynomial divisor')
    s=[0]*max(1,len(p)-len(q)+1)
    while p!=[0] and len(p)>=len(q):
        k=len(p)-len(q);s[k]=p[-1]/q[-1]
        for i,c in enumerate(q):p[i+k]-=s[k]*c
        p=_poly42(p)
    return _poly42(s),p
def poly_gcd(p,q):
    p,q=_poly42(p),_poly42(q)
    while q!=[0]:p,q=q,poly_divide(p,q)[1]
    return [x/p[-1] for x in p] if p[-1] else p
def square_free(p):
    p=_poly42(p);_need42(p!=[0],'Zero polynomial has infinitely many roots')
    g=poly_gcd(p,_pd42(p));w=poly_divide(p,g)[0]
    factors=[];i=1
    while len(w)>1:
        y=poly_gcd(w,g);z=poly_divide(w,y)[0]
        if len(z)>1:factors.append((i,[v/z[-1] for v in z]))
        w,g=y,poly_divide(g,y)[0];i+=1
    return factors
def _sturm42(p):
    seq=[p,_pd42(p)]
    while True:
        r=poly_divide(*seq[-2:])[1]
        if r==[0]:return seq
        seq.append([-v for v in r])
def _variation42(seq,x):
    v=[y>0 for p in seq if (y:=_peval42(p,x))]
    return sum(a!=b for a,b in zip(v,v[1:]))
def real_roots(p,places=12):
    _need42(type(places)==int and places>=0)
    factors=square_free(p)
    if not factors:return []
    w=[1];subs=[]
    for i,f in factors:w=_pmul42(w,f);subs.append((i,_sturm42(f)))
    seq=_sturm42(w);M=_F42(2+_m42.ceil(max(map(abs,w[:-1]))))
    stack=[(-M,M,_variation42(seq,-M),_variation42(seq,M))];out=[]
    while stack:
        a,b,l,r=stack.pop()
        if l==r:continue
        x=(a+b)/2
        if l-r==1:
            z=next((t for t in (b,x,_F42(_m42.ceil(x)),_F42(_m42.floor(x))) if a<t<=b and not _peval42(w,t)),None)
            if z is not None or (b-a<=_F42(1,10**places) and _peval42(w,a)):
                i=next(i for i,S in subs if _variation42(S,a)>_variation42(S,b))
                out.append(dict(lower=a if z is None else z,upper=b if z is None else z,multiplicity=i))
                continue
        v=_variation42(seq,x)
        stack.extend([(x,b,v,r),(a,x,l,v)])
    return out
def resultant(p,q):
    p,q=_poly42(p),_poly42(q);s=_F42(1)
    if p==[0] or q==[0]:return 0
    while len(q)>1:
        m,n=len(p)-1,len(q)-1
        r=poly_divide(p,q)[1]
        if r==[0]:return 0
        s*=(-1)**(m*n)*q[-1]**(m-len(r)+1)
        p,q=q,r
    return s*q[0]**(len(p)-1)
def discriminant(p):
    p=_poly42(p);n=len(p)-1;_need42(n>0)
    return (-1)**(n*(n-1)//2)*resultant(p,_pd42(p))/p[-1]

def series(op,n,a,b=()):
    _need42(type(n)==int and n>=1)
    def cut(z):return (list(map(_F42,z))+[_F42(0)]*n)[:n]
    A,B=cut(a),cut(b)
    def mul(u,v):return cut(_pmul42(u,v))
    def compose(u,v):
        _need42(not v[0],'Inner series needs zero constant term')
        t=cut([])
        for c in reversed(u):
            t=mul(t,v);t[0]+=c
        return t
    if op=='multiply':return mul(A,B)
    if op=='compose':return compose(A,B)
    if op=='diff':return cut(_pd42(_poly42(a)))
    if op=='integrate':return cut([0]+[v/(i+1) for i,v in enumerate(A)])
    if op=='divide':
        _need42(B[0]!=0,'Denominator needs nonzero constant')
        t=[]
        for j in range(n):t.append((A[j]-sum(t[j-k]*B[k] for k in range(1,j+1)))/B[0])
        return t
    if op=='revert':
        _need42(n>1 and not A[0] and A[1],'Need zero constant and nonzero linear term')
        # Lagrange inversion
        r=series('divide',n,[1],A[1:]);v=cut([1]);t=[0]
        for j in range(1,n):v=mul(v,r);t.append(v[j-1]/j)
        _need42(compose(A,t)==cut([0,1]),'Reversion failed')
        return t
    _need42(A[0]==(1 if op=='log' else 0),'Formal log needs constant 1 and exp needs 0')
    if op=='log':return series('integrate',n,series('divide',n,_pd42(A),A))
    if op=='exp':
        t=[_F42(1)]
        for i in range(1,n):t.append(sum(j*A[j]*t[i-j] for j in range(1,i+1))/i)
        return t
    raise ValueError('Unknown series operation')

# Adapted from DRX-122 ONE stable/endtoend, DRX-123 THREE decoder, DRX-124 TWO/THREE.
def _fft42():
    """Independent real FFT inverse. NumPy binary64. q a power of two."""
    import numpy as np
    def blocks(q):
     assert q>=2 and q&(q-1)==0
     t=4
     while t<=q:
        u=np.empty(t//4,dtype=np.int64)
        u[0]=1
        i=1
        while i<len(u):
            u[i:2*i]=u[:i]*pow(5,i,t)%t
            i*=2
        kernel=.5/(t*np.sin(np.pi*np.minimum(u,t-u)/t))**2
        yield u*(q//t),np.conj(np.fft.fft(kernel))
        t*=2

    def inverse(y):
     q=len(y)
     z=np.zeros(q)
     z[q//2]=16*y[q//2]
     for k,b in blocks(q):
        a=y[k]-.25*y[2*k%q]
        z[k]=z[q-k]=np.fft.ifft(np.fft.fft(a)/b).real
     return np.fft.ifft(z).real

    def forward(x):
     q=len(x)
     z=abs(np.fft.fft(x-np.roll(x,1)))**2
     y=np.zeros(q)
     y[q//2]=z[q//2]/16
     for k,b in blocks(q):
        y[k]=y[q-k]=np.fft.ifft(np.fft.fft(z[k])*b).real+.25*y[2*k%q]
     return y


    def recover(y):
     q=len(y)
     j=inverse(y)
     # pilot autocorrelation numerator [10,3,...,3], q>=4
     p=np.zeros(q,dtype=np.int64)
     p[0]=10;p[1]=p[-1]=3
     r=np.rint(8*j-(2*p-np.roll(p,1)-np.roll(p,-1))/8).astype(np.int64)
     r[0]=0
     _need42(r.sum()%2==0,"Inconsistent FFT parity")
     r[0]=-r.sum()//2
     U=np.roll(-np.cumsum(np.cumsum(r)),1)
     U[0]=0
     total=int(U.sum())
     z=bytes((U%8).astype('uint8'))
     for a in (0,1):
        for b in (0,1):
            x=bytearray(q)
            x[0]=a;x[1]=b
            for d in range(1,q//2):
                u=(z[d]+2*(a+3*b)-x[d]-3*x[1-d])%8
                if u not in (0,1,3,4):break
                x[-d]=u%3;x[d+1]=u//3
            else:
                if (2*(x[q//2]+3*x[1-q//2]-a-3*b)-z[q//2])%8:continue
                w=sum(x)
                if total==8*w*(w-q)+8*w-2*q*(a+3*b):yield x
    return inverse,forward,recover
def _decoder42(backend):
    from functools import lru_cache
    from itertools import product

    def neg(x):return tuple(-a for a in x)
    def rotate(x):return (-x[-1],)+x[:-1]
    def diff(x,y):return tuple(a-b for a,b in zip(x,y))
    def square(x,sign=-1):
     n=len(x)
     y=_integer_convolution(x,x,2*n-1,'auto')+[0]
     return tuple(y[i]+sign*y[i+n] for i in range(n))
    @lru_cache(None)
    def root(x):
     if not any(x):return x
     if len(x)==1:
      if x[0]<0:return None
      a=isqrt_floor(x[0])
      return (a,) if a*a==x[0] else None
     E=x[::2];O=x[1::2]
     norm=diff(square(E),rotate(square(O)))
     r=root(norm)
     if r is None:return None
     for rr in (r,neg(r)):
      m=diff(E,rr)
      if any(t%2 for t in m):continue
      u=root(tuple(t//2 for t in m))
      if u is None:continue
      n=diff(E,neg(rr))
      v=root(tuple(t//2 for t in n[1:]+(-n[0],)))
      if v is None:continue
      for w in (v,neg(v)):
       z=tuple(t for pair in zip(u,w) for t in pair)
       if square(z)==x:return z
     return None
    def integer(z):
     if int(z)!=z:raise ValueError("inconsistent measurement")
     return int(z)
    def correlation(P,w,log):
     q=2*len(P)
     response=_binary_jumps42(q,P,backend)
     if log:print('jump_correlations',response)
     j=response['correlations']
     J=(0,)+j+j[-2::-1]
     C=[w,w+sum(J)/2]
     for i in range(1,q-1):C.append(2*C[-1]-C[-2]-J[i])
     return tuple(map(integer,C))
    def invert(raw,marked,log=False):
     q=len(raw)*2
     if len(raw)!=len(marked) or q<2 or q&(q-1):raise ValueError("expected equal dyadic half profiles")
     w=integer((q-1-q*q*(marked[0]-raw[0]))/2)
     C=correlation(raw,w,log);D=correlation(marked,w+1,log)
     B=tuple(D[i]-C[i]-(i==0) for i in range(q))
     return lift(B,C)
    def lift(B,C):
     q=len(B)
     a2=diff(square(B,1),[4*y for y in C])
     M=[]
     m=2
     while m<q:
      u=root(tuple(sum(a2[i::2*m])-sum(a2[i+m::2*m]) for i in range(m)))
      if u is None:raise ValueError('no integral root')
      if any(u):M.append(tuple(m*v for v in (u+neg(u))*(q//(2*m))))
      m*=2
     out=[]
     for signs in product((-1,1),repeat=len(M)):
      x=[]
      for i in range(q):
       t=q*B[i]+sum(a*v[i] for a,v in zip(signs,M))
       if t not in (0,2*q):break
       x.append(t//(2*q))
      else:out.append(tuple(x))
     return sorted(out)
    def plan(Y,joint=True):
     q=len(Y[0])
     cols={};C=[]
     for i,b in enumerate(Y[0]):
      pat=tuple(y[i]^b for y in Y)
      if not any(pat):C.append(0);continue
      C.append(1<<cols.setdefault(pat,len(cols)))
     _need42(2**len(cols)==len(Y),'Inconsistent component decomposition')
     full=len(Y)-1
     options={}
     for t in range(1,q//2):
      v=C[t]|C[2*t]
      if joint:v|=C[3*t%q]
      if v:options.setdefault(v,t)
     dp={0:()}
     for mask in range(full):
      if mask not in dp:continue
      for v,t in options.items():
       if mask|v not in dp or len(dp[mask])+1<len(dp[mask|v]):dp[mask|v]=dp[mask]+(t,)
     return dp[full]
    def response(y,t,joint):
     a=face_scan([2*y[j*t%len(y)]-1 for j in range(4)],[2*y[-j*t%len(y)]-1 for j in range(4)])
     return (a['wheel'],a['quarter']) if joint else a['wheel']
    return invert,plan,response,root
def _bounded42(n,cols):
 from functools import lru_cache

 full=(1<<n)-1
 best={}
 @lru_cache(None)
 def f(a,b,r):
  if (a|b).bit_count()<=1:return True
  if not r or (r+1)*a.bit_count()+b.bit_count()>1<<r:return False
  for j,c in enumerate(cols):
   if (a|b)&c in (0,a|b):continue
   left=(a&~c,(b&~c)|(a&c));right=(a&c,(b&c)|(a&~c))
   if f(*right,r-1) and f(*left,r-1):
    if (a,b) not in best or r<best[a,b][0]:
     best[a,b]=(r,j,left,right)
    return True
  return False
 cost=next(r for r in range(1,3*n) if f(full,0,r))
 nodes={}
 def visit(st):
  if st in nodes:return nodes[st]['cost']
  live=sum(st)
  if live.bit_count()==1:
   nodes[st]=dict(target=live.bit_length()-1,cost=0)
   return 0
  r,j,l,h=best[st]
  value=1+max(visit(l),visit(h))
  nodes[st]=dict(cost=value,column=j,branches={0:l,1:h})
  return value
 root=(full,0)
 _need42(visit(root)==cost)
 return dict(first=nodes[root]['column'],root=root,cost=cost,policy=nodes)

def product_price(a,c,b,H=()):
    from collections import Counter
    _need42(a and len(a)==len(c) and min(a)>=2 and min(c)>0 and b>=0 and all(0<=i<len(a) and 0<=v<a[i] for i,v in H))

    pairs=[]
    for j,k in enumerate(a):
        votes=Counter(y for i,y in H if i==j)
        u,v=sorted((votes[i] for i in range(k)),reverse=True)[:2]
        b-=sum(votes.values())-u
        pairs.append((c[j],j,u-v))
    if b<0:raise ValueError('Inconsistent transcript')
    F=sum(w for w,j,g in pairs if not g)
    prev={}
    V=0
    for w,j,g in sorted(pairs,reverse=True):
        if g>b:continue
        prev[j]=V if g else 0
        F+=w*(b+1-g-(g==0))
        V=max(V,F+b*w)
    prices=[max(V,w+prev.get(j,V)) for w,j,g in pairs]
    return dict(cost=V,remaining=b,forced=prices,optimal=[j for j,v in enumerate(prices) if v==V])

def _symmetric42(P):
    import numpy as np
    v=np.asarray(P,dtype=float)
    _need42(len(P)>=1 and not len(P)&(len(P)-1) and np.isfinite(v).all())
    return np.concatenate(([0.],v,v[-2::-1]))

def _binary_jumps42(q,P,backend):
    if backend=='dense' or (backend=='auto' and q<=16):return jump_correlations(q,P)
    try:vals=_fft42()[0](_symmetric42(P))
    except ImportError:
        if backend=='auto' and q<=128:return jump_correlations(q,P)
        raise ValueError('FFT requires NumPy. Choose dense for exact fallback.')
    return dict(correlations=tuple(_F42(round(float(x))) for x in vals[1:q//2+1]))

def noisy_pilot(profile,error=0,verify=True):
    """DRX-122 D=8. FFT proposes candidates, exact forward comparison certifies."""
    from time import perf_counter
    e=_F42(error)
    _need42(0<=e<_F42(1,256) and len(profile)>=2,'Need q>=4 and error strictly below 1/256')
    try:recover=_fft42()[2]
    except ImportError:raise ValueError('FFT requires NumPy')
    t=perf_counter()
    words=[''.join(map(str,w)) for w in recover(_symmetric42(profile))]
    dt=perf_counter()-t;t=perf_counter()
    if verify:
        words=[w for w in words if all(abs(_F42(v)-r)<=e for v,r in zip(profile,variance_profile(list(map(int,w)),'8')))]
    _need42(words,'No compatible word found. Check precision or error model.')
    return dict(candidates=words,pilot='(1,3)/8',rounding='strictly below 1/256',sharp='strictly below 1/200',verified=verify,decode_seconds=dt,verification_seconds=perf_counter()-t if verify else None)

def two_scan(raw,marked,joint=True,backend='auto'):
    _need42(type(joint)==bool)
    raw,marked=tuple(map(_measurement,raw)),tuple(map(_measurement,marked))
    _need42(backend in ('auto','fft','dense') and len(raw)==len(marked)>0 and not len(raw)&(len(raw)-1))
    inv,plan,read,_=_decoder42(backend)
    Y=inv(raw,marked)
    _need42(Y and Y[0][0]==0,'No compatible binary histories')
    # One exact replay certifies the FFT-rounded input to the algebraic lift.
    _need42(tuple(variance_profile(Y[0]))==raw and tuple(variance_profile(Y[0],'marker'))==marked,'Exact replay failed')
    steps=plan(Y,joint)
    codes=[tuple(read(y,t,joint) for t in steps) for y in Y]
    _need42(len(set(codes))==len(Y),'Contact verification failed')
    return dict(histories=[''.join(map(str,y)) for y in Y],contacts=steps,reports=codes,joint=joint,verified=True)

def follow_plan(plan,answers=(),faults=0,erasures=0):
    """Repeat until remaining substitutions + 1 agree. None denotes an erasure."""
    from collections import Counter
    _need42(min(faults,erasures)>=0)
    live=list(range(len(plan['histories'])));i=0;c=Counter()
    for a in answers:
        _need42(i<len(plan['contacts']),'Transcript continues after decision')
        if a is None:
            erasures-=1;_need42(erasures>=0,'Erasure budget exceeded');continue
        if plan["joint"]:a=tuple(a)
        c[a]+=1
        if c[a]>faults:
            faults-=sum(c.values())-c[a]
            live=[j for j in live if _json42(plan['reports'][j][i])==_json42(a)]
            _need42(live and faults>=0,'Inconsistent replies')
            i+=1;c.clear()
    _need42(any(sum(c.values())-c[tuple(plan['reports'][j][i]) if plan['joint'] else plan['reports'][j][i]]<=faults for j in live) if c else True,'Inconsistent replies')
    return dict(next=plan['contacts'][i] if i<len(plan['contacts']) else None,possible=[plan['histories'][j] for j in live if not c or sum(c.values())-c[tuple(plan['reports'][j][i]) if plan['joint'] else plan['reports'][j][i]]<=faults],faults=faults,erasures=erasures)

def contact_budget(q,faults=0,erasures=0,joint=True,schedule=False):
    _need42(q>=32 and not q&(q-1) and min(faults,erasures)>=0 and all(type(i)==int for i in (q,faults,erasures)))
    h=q.bit_length()-1;N=q//4;k=2*faults+erasures+1
    C=h-(3 if joint else 2)
    def single(n):
        if n<=2:return [(n,0)]
        if n==4:return [(4,0),(4,2),(2,1)]
        return [(n,i) for i in [*range(0,n//2,2),*range(n//2+1,n,2),n//2]]+single(n//4)
    def pairs(n):
        if n==1:return [(1,0)]*2
        r=[(n,i) for i in range(n)]
        return r if n==2 else r+([(2,0),(2,1)] if n==4 else pairs(n//4))
    def D(n):return 1 if n<=2 else n//2+D(n//4)
    fixed=k*D(N)+(k%2)*((h-3)//2) if joint else k*sum(1<<i for i in range(h-2,-1,-2))
    out=dict(fixed=fixed,after_profiles=k*C,feedback=C*(faults+1)+faults+erasures,substitutions=faults,erasures=erasures)
    if schedule:
        S=single(N)*(k%2)+pairs(N)*(k//2) if joint else [(1<<i,j) for i in range(h-2,-1,-2) for j in range(1<<i)]*k
        out['strides']=[pow(3,i,4*n)*(N//n) for n,i in S]
        _need42(len(S)==fixed)
    return out

def fast_policy(rows):
    rows=list(map(tuple,rows));n=len(rows)
    _need42(n>=2 and len(set(rows))==n and len(set(map(len,rows)))==1 and all(x in (0,1) for r in rows for x in r))
    cols=[sum(x<<i for i,x in enumerate(c)) for c in zip(*rows)]
    z=_bounded42(n,cols)
    _need42(ObservationPlan(rows).verify(z,1),'Policy verification failed')
    return z

def ring_candidates(reports,faults=0):
    """Cyclic mod-7 reports. Site queries observe one original trit."""
    from itertools import product
    n=len(reports);_need42(n>=3 and faults>=0)
    rows=[]
    for start in product((-1,0,1),repeat=3):
        x=list(start)
        for i,v in enumerate(reports):
            w=(2*x[i+2]-2*x[i]-v)%7
            if w not in (0,1,6):break
            x.append(-1 if w==6 else w)
        else:
            if x[-3:]==x[:3]:rows.append(x[:n])
    if not rows:return dict(histories=[],next=None,cost=None)
    table=ObservationPlan(rows);plan=table.adaptive(faults)
    _need42(table.verify(plan,faults))
    return dict(histories=rows,next=plan.get('first'),cost=plan['cost'])

def worker_history(n,f,e,reports):
    """Rows are rounds of binary votes, columns workers. -1 denotes a skipped vote."""
    from itertools import combinations
    _need42(n>f>=0 and e>=0 and _m42.comb(n,f)<=100000)
    _need42(all(len(row)==n and set(row)<={-1,0,1} for row in reports))
    feasible=[]
    for S in combinations(range(n),f):
        costs=[[sum(v>=0 and v!=a for j,v in enumerate(row) if j not in S) for a in (0,1)] for row in reports]
        used=sum(map(min,costs))
        if used<=e:
            feasible.append(dict(excluded=S,remaining=e-used,possible=[[a for a in (0,1) if c[a]-min(c)<=e-used] for c in costs]))
    return dict(feasible=feasible,work=sum(v>=0 for row in reports for v in row),rounds=len(reports))

def next_contact(word,answers=(),faults=0,erasures=0,joint=True):
    z=two_scan(variance_profile(word),variance_profile(word,'marker'),joint)
    return follow_plan(z,answers,faults,erasures)

def contact_demo(q=1024):
    """DRX-123 THREE, sharp joint example, with a single substitution."""
    _need42(32<=q<=2048 and q&(q-1)==0)
    atoms=[(j,(4,1,7,9)[j%4]*16**(j//4-1)) for j in range(4,q.bit_length())]
    w=[int(any(t%(1<<j) in (v,(1<<(j-1))-v) for j,v in atoms)) for t in range(q)]
    z=two_scan(variance_profile(w),variance_profile(w,'marker'))
    seq=z['reports'][0]
    transcript=[v for pair in seq for v in (pair,pair)]
    transcript.insert(-1, next(r[-1] for r in z['reports'] if r[-1]!=seq[-1]))
    decision=follow_plan(z,transcript,1)
    fixed=contact_budget(q,schedule=True)
    _need42(decision['possible']==z['histories'][:1] and len(seq)==fixed['after_profiles'] and len(transcript)==contact_budget(q,1)['feedback'])
    return dict(sites=q,candidates=len(z['histories']),fixed=fixed['fixed'],after_profiles=len(seq),contacts=z['contacts'],one_wrong=len(transcript),transcript=transcript,verified=True)

from functools import lru_cache as _cache42
def observability(A,C,stride=1,phase=0):
    A=_mat42(A,True);C=_mat42(C);n=len(A)
    _need42(stride>0 and phase>=0 and len(C[0])==n)
    def advance(B,k):
        P=A
        while k:
            if k%2:B=_mm42(B,P)
            k//=2
            if k:P=_mm42(P,P)
        return B
    C=advance(C,phase);P=advance(_eye42(n),stride);rows=[]
    for _ in range(n):
        rows.extend(C);C=_mm42(C,P)
    M=[list(r) for r in rows];p=[]
    for j in range(n):
        i=len(p)
        t=next((k for k in range(i,len(M)) if M[k][j]),None)
        if t is None:continue
        p.append(j);M[t],M[i]=M[i],M[t]
        M[i]=[x/M[i][j] for x in M[i]]
        for k,r in enumerate(M):
            if k!=i:M[k]=[x-r[j]*y for x,y in zip(r,M[i])]
    kernel=[]
    for j in set(range(n))-set(p):
        v=_eye42(n)[j]
        for k,i in enumerate(p):v[i]=-M[k][j]
        kernel.append(v)
    return dict(rank=len(p),hidden=kernel,rows=rows,sampling_loss=operator_order(A)-operator_order(P))

def finite_memory(step,labels=None):
    n=len(step);_need42(n and all(0<=i<n for i in step))
    labels=list(range(n)) if labels is None else list(labels)
    _need42(len(labels)==n)
    def classes(keys):
        d={}
        for i,k in enumerate(keys):d.setdefault(k,[]).append(i)
        return list(d.values())
    groups=classes(labels);Y=list(range(n));depth=0
    while True:
        new=[step[i] for i in Y]
        if len(set(new))==len(set(Y)):break
        Y=new;depth+=1
    fibers=classes(Y);archive=[0]*n
    for g in fibers:
        for i,v in enumerate(g):archive[v]=i
    while True:
        ids={x:i for i,g in enumerate(groups) for x in g}
        G=classes((ids[i],ids[step[i]]) for i in range(n))
        if len(G)==len(groups):break
        groups=G
    periods=[];unseen=set(Y)
    while unseen:
        j=unseen.pop();i=step[j];k=1
        while i!=j:unseen.remove(i);i=step[i];k+=1
        periods.append(k)
    return dict(depth=depth,periods=sorted(periods),archive_size=max(map(len,fibers)),archive=archive,terminal=Y,indistinguishable=groups)

@_cache42(None)
def _receiver42(x):
    p=x//2048;e=x//1024%2;b=x%256
    m=1+(b>>p&1)-(b>>(p+4)&1)
    p=(p+(5-m if e else 3+m))%4
    perm=((3,2,6,7,0,1,5,4),(4,0,3,7,5,1,2,6),(1,2,3,0,5,6,7,4))[m]
    for _ in range(p):b=sum((b>>i&1)<<j for i,j in enumerate(perm))
    return 2048*p+1024*(1-e)+256*((x//256+1)%4)+b,m

def _val42(s,i):return sum((ord(s[4*i+k])-48)<<(4*k) for k in range(4))

@_cache42(None)
def _archive42(x):
    s=x;r=t=a=b=c=0;orbit=[]
    T=(_lm42t0,_lm42t1,_lm42t2,_lm42t3,_lm42t4,_lm42t5,_lm42t6)
    for j in range(20):
        if j<4:orbit.append(_val42(_lm42clockData,s))
        s,m=_receiver42(s)
        if j<7:
            r=_val42(T[j],3*r+m);t=3*t+m
            a=ord(_lm42tbl39[j*117+3*a+m])-48
            c=ord(_lm42common[(x//2048*7+j)*39+3*c+m])-48
        b=ord(_lm42tbl13[j*39+3*b+m])-48
    return s,a,b,c,r,t,orbit

@_cache42(None)
def _clockmap42():
    D={}
    for x in range(8192):
        s,a,b,c,r,t,O=_archive42(x)
        for j,o in enumerate(O):
            for mode,label in [(152,r//4*4+(r+j)%4),(150,_val42(_lm42msgData,4*t+j))]:
                D[mode,o,label]=x,j
    _need42(len(D)==65536,'Clock collision')
    return D

def receiver_archive(x,h):
    _need42(0<=x<8192 and h>=7)
    s,a,b,c,r,t,O=_archive42(x);j=h%4;o=O[j]
    l=r//4*4+(r+j)%4;k=_val42(_lm42msgData,4*t+j)
    return dict(orbit=o,blind152=l,scheduled150=k,recovered=_clockmap42()[152,o,l],scheduled_recovery=_clockmap42()[150,o,k],endpoint20=s,blind39=a,phase13=b,early13=c,initial_phase=x//2048)

def worker_plan(n,f,e):
    """Balanced repeated votes per bit. Persistent workers and total transient errors."""
    _need42(n>2*f>=0 and e>=0)
    r=2*e//(n-2*f)+1
    return dict(rounds=r,work=n*r,margin=(n-2*f)*r-2*e)

# Tables from LeanMachine LM12 Imported/Archive and Clock
_lm42msgData='00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002100010031001100000000000000000000000000000000009200?200130072000300<2002300:20000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000043002400530034000000000000000000000000000000000000000000000000002000200020002000;800;800?800?8000000000000000000>000<000?000=00080006100510091000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000610021007100310000000000000000000000000000000000000000000000000000000000000000002500650045004500000000000000000000000000000000000000000000000000;100320032001200000000000000000000000000000000004200920052008200000000000000000000000000000000000000000000000000350075005500550000000000000000002900590059002900550026008500?50000000000000000000000000000000000=100<3002200930000000000000000000000000000000000000000000000000000000000000000002200?5003200>5000000000000000000000000000000000000000000000000005700870087005700200010002000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006200<2007200=200000000000000000000000000000000001500?40035001500000000000000000000000000000000000000000000000000:800:800>800>800>000<000?000=00000000000000000000000000000000000;5001500=5003500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000063004100730051000000000000000000000000000000000000000000000000000000000000000000:2002300;200330000000000000000000000000000000000000000000000000000000000000000000000000000000000:000>000;000?00097009700;700;7000000000000000000000000000000000000000000000000008000:0009000;0000000000000000000030063001300730000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000007000600170016000000000000000000000000000000000000000000000000000500>3001500?30000000000000000008100<000>1006100:0008000;00090000000000000000000>0001100?0000100010021001100310000000000000000000000000000000000>0008100?000910040007000500060006200=0007200<00000000000000000006100210071003100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000047007700770047000000000000000000000000000000000041005100510041000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008400;400;4008400<000?000=000>000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000009000;0008000:000000000000000000000000000000000000500>2001500?20000000000000000000000000000000000000000000000000000000000000000008100<1009100=1000000000000000000000000000000000000000000000000000200:2001200;20000000000000000000000000000000000200030003000200000000000000000000000000000000000>600?600?600>6000000000000000000000000000000000000000000000000008200=2009200<200000000000000000000000000000000000000000000000000<600;600=600:600000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000040033001400230000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000100010001000100000000000000000004800680068004800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:400=300;400<3000000000000000000000000000000000060005000700040000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:1002200<10002000000100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006000500070004000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:0008000;0009000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000083000300930013000000000000000000<1000200=10012000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002500040035001400>1000200?10012000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000084004600940056009400<400<400940053008300:300=2006300>200:30083000000000000000000000000000000000000000000000000000400>4001400?40000000000000000000000000000000000000000000000000003000100130011000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001000100007000700170017000000000000000000000000000000000000000000000000002200<2003200=20000000000000000000300530013004300000000000000000000000000000000000000000000000000700051004100810000000000000000000000000000000000000000000000000000000000000000004100410051005100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000<700<700?700?70000000000000000000000000000000000510010004100000000000000000000000000000000000000000000000000000000000000000000000000000000000000420082005200920000000000000000000000000000000000000000000000000022002200320032000000000000000000000000000000000000000000000000006100;1007100:1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:200=100;200<10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:400=400=400:40000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000058007800780058000000000000000000000000000000000064009600740086000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000054009500?400750000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002200;1003200:100460016007600>500=00032001100310000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008500130095000300<0003300=0002300000000000000000000000000000000000000000000000000000000000000000060005000700040008300=3009300<300240055003400450040003000500020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000200011003000010022001100;3000100000000000000000000000000000000000700?6001700>6000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000044001600540006000000000000000000000000000000000000000000000000000000000000000000<100;100=100:100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>5005600?50046000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000<300?400=300>4008100?1009100>1000000000000000000000000000000000000000000000000000000000000000000000000000000000002007200120062000000000000000000000000000000000002005400120044002300?0003300>0000000000000000000000000000000000000000000000000008300030093001300000000000000000000000000000000006100710071006100420002005200120000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000200?2001200>2006600<6007600=60086008600:600:60000000000000000003200:1008200;100100051000000410000000000000000003200<2002200=20082001100920001000000000000000000000000000000000000000000000000000000000000000000:000?000;000>000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004500=6005500<6000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000067009700970067000000000000000000000000000000000000000000000000004100940051008400000000000000000000000000000000000000000000000000=100=1001200?100<000?000=000>000000000000000000000000000000000004000700050006000000000000000000000000000000000000000000000000000460066006600460000000000000000008000;0009000:0000000000000000000000000000000000000000000000000006000600070007000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002100:1003100;100000000000000000000000000000000000000000000000000<700=700=700<7008000=0009000<00000000000000000000000000000000000800002009000120000000000000000000000000000000000:1006100;100710062002200720032000500>4002500050098009800=800=80000000000000000000000000000000000600040007000500000000000000000000000000000000000000000000000000000000000000000000000000000000000:6009600;6008600000000000000000000000000000000002700?4003700>400000000000000000000000000000000000000000000000000<100;300?10083004300=2005300<2000000000000000000:000>1008100>00000000000000000000200>0001200?000000000000000000000000000000000008200>200030062008700:700:700870022007400320064000000000000000000>3001300?30003008100830091009300<100=100=100<1000000000000000000>600>6002700270021002100310031000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008000:0009000;00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000007000400060005000>000=000?000<000000000000000000004000400140014008000;0009000:00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008000800280028000000000000000000000000000000000000000000000000000000000000000000180018003800380000000000000000004000600050007000610061007100710000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000100:1001100;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000<4003400=4002400000000000000000000000000000000000000000000000000000000000000000000000000000000006600;4007600:400620020009200710000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000021007100310061002300820033009200:1009100;10081000000000000000000:100;100;100:1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000072007200920052002100210031003100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008100<3009100=3000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:600>400;600?4000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000800001009000110000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000<600>600=600?60000000000000000000000000000000000000000000000000021000100310011000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000026008400360094000000000000000000000000000000000000000000000000006200:3007200;30000000000000000002200>1003200?100060006001600160000000000000000000100:1002100610082002300:2004300000000000000000000000000000000000000000000000000>1007200?1006200?100=000>100<00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000?600?600370037005700570077007700000000000000000061008100710091000000000000000000000000000000000000000000000000008000900090008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:000:000;000;000000000000000000001003100110021000900390039000900:0009000;00080000000000000000000000000000000000088008800<800<80000000000000000000000000000000000600040007000500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:0008000;000900040006000500070000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000800052009000420000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006000410090007100810081009100910000000000000000000000000000000000000000000000000000000000000000000000000000000000>700?700?700>70000000000000000000000000000000000>000;000?000:0000000000000000000000000000000000000000000000000004100>0008100<000000000000000000000000000000000000000000000000000000000000000000021001100310001000000000000000000000000000000000047005700570047006300920073008200:0003100;00021004200>1005200?1000000000000000000>300?30004001400000000000000000000000000000000000000000000000000<100<1000200>10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000030001000200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008200?4009200>4002100710031006100?300?3001400140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004300<3005300=3000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000200:2001200;2000000000000000000:3004200;300520000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>1009100?100810000000000000000000000000000000000000000000000000000000000000000000000000000000000620052007200420000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000800080009000800065003600950006000000000000000000>1005200?1004200000000000000000000000000000000000000000000000000>700>7001800180000000000000000008000:0009000;0000000000000000000000000000000000000000000000000006300620073007200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000<5007400=50064000000000000000000000000000000000092003300;20053000000000000000000000000000000000000000000000000002100010031001100450024005500340024003400340024000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008500=5009500<500000000000000000000000000000000002500?1003500>10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>3007300?30063000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:200=200;200<2009700;700;7009700>100=3003200:30000000000000000000000000000000000380058005800380000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006300=3007300<300000000000000000000000000000000002500920035008200:100=100;100<1000000000000000000000000000000000000000000000000000000000000000000:200>100;200?100:4001400;400040044008500>400650000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004300<5005300=500>500>500?500?500>3001300?300030000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>000=000?000<0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001006100110071000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000067007700770067000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000<1000300=1001300<200:200=200;2000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000083009300;300630030002000300020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006200?1007200>1000000000000000000000000000000000000000000000000008000;0009000:000300033002000230000000000000000005200030042001300:300?200;300>20000000000000000000000000000000000000000000000000000000000000000000200?1001200>1000000000000000000000000000000000060005000700040000000000000000000:5000500<5002500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000810044009100540000000000000000000000000000000000000000000000000000000000000000000000000000000000:000>000;000?000>200:2000300<20000000000000000000800180018000800<5002600=50036000000000000000000000000000000000028004800480028000000000000000000000000000000000000000000000000008000110090000100210001003100110000000000000000000000000000000000:1007100;1006100000000000000000000000000000000000000000000000000<500:400=500;4000000000000000000<0003100=0002100>000<000?000=000?200;2001300=2008300<3009300=30040004000500050000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000<1001200=1000200000000000000000000000000000000000000000000000000000000000000000064006400740074004400:5005400;500<000:000=000;00000000000000000008100=0009100<00096009600;600;6000000100000000000000000000000000000000000000000000000000000000000:300=200;300<2000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001100;100310071001900490049001900<0007200=0006200<300;300=300:3000000000000000000000000000000000044007500540065008100=0009100<000>300>30004000400<00022000100210040006000500070001300=2003300;200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000440044005400540000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004100>0005100?00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004000600050007000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>300<400?300=400000000001000100000000000000000000000000000000000=1007100=00090000000000000000000000000000000000000000000000000000000000000000000<0000500=0001500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000<300=300=300<30000000000000000002500=4003500<400630033007300230000000000000000000000000000000000560026008600?5000000000000000000000000000000000000000000000000000000000000000000>2002200?20032000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000041008200510092006300830073009300000000000000000045009500550085004600:6005600;60000000000000000000000000000000000:100=400;100<400000000000000000000000000000000000000000000000000>2004300?2005300000000000000000000000000000000000000000000000000<700<700?700?7000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:700:700=700=7000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000009300>200:300?2000000000000000000000000000000000000000000000000000000000000000000660086007600960021000100310011000000000000000000<0008000<100610070004000600050002300:5003300;5004300>1005300?1004300900053008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008100=1009100910000000000000000000000000000000000>3008400?30094000000000000000000<400>000=400?00000000000000000000000000000000000>000:000?000;000000000000000000000000000000000000000000000000000=000510051009100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002600370036002700040035001400250026003600360026002100<0003100=00000000000000000004200510052004100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000600040007000500087008700:700:7000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000620062008200420000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:0009000;0008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>1006200?1007200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>200?200?200>200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000>2005500?200450000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000650063007500730000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004200920052008200=600=60017001700470047006700670000000000000000006100520071004200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000009100=000?10071000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000082006100;2005200<600<600070007004200430052005300430073009300<200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008300;3009300:300;1003200=10012000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000007300?200;300930021006400310074009500?500;50016000000000000000000:1001200;100020000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006200;2007200:2006300:0007300;000:4009000;40080000000000000000000<2009200=2008200270037003700270000000000000000000000000000000000560076007600560000000000000000000000000000000000000000000000000000000000000000006200830072009200000000000000000000000000000000009100?000;000?1000300420013005200000000000000000000000000000000000000000000000000000000000000000081006100<1007100000000000000000072003000:20042006300<3007300=30000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000:10022002200020000000000000000000000000000000000<0004100410081000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000070004000600050000000000000000000000000000000000000000000000000000000000000000000450016007500>5000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006400=1007400<100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005100?0009100=000000000000000000000000000000000000000000000000000?200530073003300000000000000000000000000000000000000000000000000:5006500;5007500000000000000000000000000000000006600360096000600000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006000400070005000=700=7000800080000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004000600050007000>0009200?0008200000000000000000000000000000000002200=1003200<100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008000:0009000;0000000000000000000000000000000000000000000000000000000000000000000000000000000000060004000700050000100:1001100;100000000000000000005003400150024008500>500:500060000000000000000000000000000000000>0005100?0004100000000000000000000000000000000000000000000000000>000:000?000;000:1000200;10012000000000000000000000000000000000001001100110001000000000000000000>200430063002300;700;700>700>7000000000000000000000000000000000043003300530023000000000000000000:5008400;5009400>2001300?20003000000300010002000'
_lm42clockData='00002000200060004000:0006000>00080006000:000>000<000>000>000?000080011000:003100280051002:0071000:0091004:00;1002:00=1006:00?10002002400220064004200:4006200>40082006800:200>800<2006:00>200?1000<0013000>0033002<0053002>007300<20093003500;3009680=3007500?30004002800240068004400:8006400>80084002:00:4006:00<4007100>400?100480015004:003500680055006:0075004:009500:500;5006:00=500>500?50006002<0026006<004600:<006600><0086009680:6007900<6007900>600?9004<0017004>0037006<0057006>007700<:009700;500;7007900=700?500?70008000:0028002:0048004:0068006:0088003100:8007100<800;100>800?100<0001900<2003900<200590096807900>0009900<:00;900>200=9007900?9000:004:002:006:004:005:006:007:008:003500::007500<:00;500>:00?50031011;00>2003;0035005;0075017;00<6009;007500;;007500=;00=700?;000<00<2002<0096804<00<:006<0079008<003900:<007900<<00;900><00?900<4001=0035003=00<6005=0075007=00>4009=00;500;=00>600==00?500?=000>0035002>0075004>00;5006>00?5008>003=00:>007=00<>00;=00>>00?=00<<811?00><813?00=<815?00?<817?00<=819?00>=81;?00==81=?00?=81??0000102010201060104010:0106010>01080106010:010>010<010>010>010?010081011100:103110281051102:1071100:1091104:10;1102:10=1106:10?11002102410221064104210:4106210>41082106810:210>810<2106:10>210?1100<1013100>1033102<1053102>107310<21093103510;3109690=3107510?31004102810241068104410:8106410>81084102:10:4106:10<4107110>410?110481015104:103510681055106:1075104:109510:510;5106:10=510>510?51006102<1026106<104610:<106610><1086109690:6107910<6107910>610?9104<1017104>1037106<1057106>107710<:109710;510;7107910=710?510?71008100:1028102:1048104:1068106:1088103110:8107110<810;110>810?110<0101910<2103910<210591096907910>0109910<:10;910>210=9107910?9100:104:102:106:104:105:106:107:108:103510::107510<:10;510>:10?51031111;10>2103;1035105;1075117;10<6109;107510;;107510=;10=710?;100<10<2102<1096904<10<:106<1079108<103910:<107910<<10;910><10?910<4101=1035103=10<6105=1075107=10>4109=10;510;=10>610==10?510?=100>1035102>1075104>10;5106>10?5108>103=10:>107=10<>10;=10>>10?=10<<911?10><913?10=<915?10?<917?10<=919?10>=91;?10==91=?10?=91??1000202020202060204020:0206020>02080206020:020>020<020>020>020?020082011200:203120282051202:2071200:2091204:20;1202:20=1206:20?12002202420222064204220:4206220>42082206820:220>820<2206:20>220?1200<2013200>2033202<2053202>207320<22093203520;32096:0=3207520?32004202820242068204420:8206420>82084202:20:4206:20<4207120>420?120482015204:203520682055206:2075204:209520:520;5206:20=520>520?52006202<2026206<204620:<206620><20862096:0:6207920<6207920>620?9204<2017204>2037206<2057206>207720<:209720;520;7207920=720?520?72008200:2028202:2048204:2068206:2088203120:8207120<820;120>820?120<0201920<2203920<220592096:07920>0209920<:20;920>220=9207920?9200:204:202:206:204:205:206:207:208:203520::207520<:20;520>:20?52031211;20>2203;2035205;2075217;20<6209;207520;;207520=;20=720?;200<20<2202<2096:04<20<:206<2079208<203920:<207920<<20;920><20?920<4201=2035203=20<6205=2075207=20>4209=20;520;=20>620==20?520?=200>2035202>2075204>20;5206>20?5208>203=20:>207=20<>20;=20>>20?=20<<:11?20><:13?20=<:15?20?<:17?20<=:19?20>=:1;?20==:1=?20?=:1??2000302030203060304030:0306030>03080306030:030>030<030>030>030?030083011300:303130283051302:3071300:3091304:30;1302:30=1306:30?13002302430223064304230:4306230>43082306830:230>830<2306:30>230?1300<3013300>3033302<3053302>307330<23093303530;33096;0=3307530?33004302830243068304430:8306430>83084302:30:4306:30<4307130>430?130483015304:303530683055306:3075304:309530:530;5306:30=530>530?53006302<3026306<304630:<306630><30863096;0:6307930<6307930>630?9304<3017304>3037306<3057306>307730<:309730;530;7307930=730?530?73008300:3028302:3048304:3068306:3088303130:8307130<830;130>830?130<0301930<2303930<230593096;07930>0309930<:30;930>230=9307930?9300:304:302:306:304:305:306:307:308:303530::307530<:30;530>:30?53031311;30>2303;3035305;3075317;30<6309;307530;;307530=;30=730?;300<30<2302<3096;04<30<:306<3079308<303930:<307930<<30;930><30?930<4301=3035303=30<6305=3075307=30>4309=30;530;=30>630==30?530?=300>3035302>3075304>30;5306>30?5308>303=30:>307=30<>30;=30>>30?=30<<;11?30><;13?30=<;15?30?<;17?30<=;19?30>=;1;?30==;1=?30?=;1??30004080402040<0404040:0406040>0408040<040:040>040<040>040>040?040024011400:403140824051408:407140424091404:40;140<240=140<:40?140024042402240914042404:406240;1408240<240:240=140<240<:40>240?140064013400>403340<24053403940734086409340<:40;340<340=3407940?340044082402440<2404440:2406440=1408440<240:440<:40<440>240>440?140424015404:40354086405540<:40754085409540:540;5403540=540;540?54006408640264093404640<:406640;3408640<340:640=340<6407940>640?34031401740;140374071405740?140774035409740;540;7407540=740?540?740084084402840<2404840:4406840<:408840<440:840>240<840>440>840?140<040194068403940<2405940<3407940234199406:40;940>240=9407940?9400:401:402:4095404:405:406:40;5408:403540::40=540<:40;540>:40?54032411;4071403;40<:405;4079407;40<6409;407540;;407940=;407=40?;400<4086402<40<3404<40:6406<40=3408<40<640:<407940<<40>640><40?34013401=4053403=4017405=4057407=401;409=405;40;=401?40==405?40?=400>4035402>4097404>40;5406>40;7408>407540:>40=740<>40?540>>40?74033<01?4037<03?403;<05?403?<07?40;3<09?40;7<0;?40;;<0=?40;?<0??40005080502050<0504050:0506050>0508050<050:050>050<050>050>050?050025011500:503150825051508:507150425091504:50;150<250=150<:50?150025042502250915042504:506250;1508250<250:250=150<250<:50>250?150065013500>503350<25053503950735086509350<:50;350<350=3507950?350045082502450<2504450:2506450=1508450<250:450<:50<450>250>450?150425015504:50355086505550<:50755085509550:550;5503550=550;550?55006508650265093504650<:506650;3508650<350:650=350<6507950>650?35031501750;150375071505750?150775035509750;550;7507550=750?550?750085084502850<2504850:4506850<:508850<450:850>250<850>450>850?150<050195068503950<2505950<3507950235199506:50;950>250=9507950?9500:501:502:5095504:505:506:50;5508:503550::50=550<:50;550>:50?55032511;5071503;50<:505;5079507;50<6509;507550;;507950=;507=50?;500<5086502<50<3504<50:6506<50=3508<50<650:<507950<<50>650><50?35013501=5053503=5017505=5057507=501;509=505;50;=501?50==505?50?=500>5035502>5097504>50;5506>50;7508>507550:>50=750<>50?550>>50?75033=01?5037=03?503;=05?503?=07?50;3=09?50;7=0;?50;;=0=?50;?=0??50006080602060<0604060:0606060>0608060<060:060>060<060>060>060?060026011600:603160826051608:607160426091604:60;160<260=160<:60?160026042602260916042604:606260;1608260<260:260=160<260<:60>260?160066013600>603360<26053603960736086609360<:60;360<360=3607960?360046082602460<2604460:2606460=1608460<260:460<:60<460>260>460?160426015604:60356086605560<:60756085609560:560;5603560=560;560?56006608660266093604660<:606660;3608660<360:660=360<6607960>660?36031601760;160376071605760?160776035609760;560;7607560=760?560?760086084602860<2604860:4606860<:608860<460:860>260<860>460>860?160<060196068603960<2605960<3607960236199606:60;960>260=9607960?9600:601:602:6095604:605:606:60;5608:603560::60=560<:60;560>:60?56032611;6071603;60<:605;6079607;60<6609;607560;;607960=;607=60?;600<6086602<60<3604<60:6606<60=3608<60<660:<607960<<60>660><60?36013601=6053603=6017605=6057607=601;609=605;60;=601?60==605?60?=600>6035602>6097604>60;5606>60;7608>607560:>60=760<>60?560>>60?76033>01?6037>03?603;>05?603?>07?60;3>09?60;7>0;?60;;>0=?60;?>0??60007080702070<0704070:0706070>0708070<070:070>070<070>070>070?070027011700:703170827051708:707170427091704:70;170<270=170<:70?170027042702270917042704:706270;1708270<270:270=170<270<:70>270?170067013700>703370<27053703970737086709370<:70;370<370=3707970?370047082702470<2704470:2706470=1708470<270:470<:70<470>270>470?170427015704:70357086705570<:70757085709570:570;5703570=570;570?57006708670267093704670<:706670;3708670<370:670=370<6707970>670?37031701770;170377071705770?170777035709770;570;7707570=770?570?770087084702870<2704870:4706870<:708870<470:870>270<870>470>870?170<070197068703970<2705970<3707970237199706:70;970>270=9707970?9700:701:702:7095704:705:706:70;5708:703570::70=570<:70;570>:70?57032711;7071703;70<:705;7079707;70<6709;707570;;707970=;707=70?;700<7086702<70<3704<70:6706<70=3708<70<670:<707970<<70>670><70?37013701=7053703=7017705=7057707=701;709=705;70;=701?70==705?70?=700>7035702>7097704>70;5706>70;7708>707570:>70=770<>70?570>>70?77033?01?7037?03?703;?05?703??07?70;3?09?70;7?0;?70;;?0=?70;??0??70008002001081060040800:0006000>0080800600:0800>00<0800>001301?0800281<00005011301280068008:01710012011301:180;180<200<600>1803780020042006000310042004:00>000;1008200<2002:003900<200<:007100;9000600130013013380<2005300<600738086009300<:00;3809680=3007900?380048082001281<20044808:000>00390084808600:180<:00<4808>00;180;9001281<2005201<:00<200968056017900:401<:00:580;501<:007900;501;78006008600>00071004600<:00?000?100860096806:007900<6007900?100?90031001700;180378071005700<>81778035009700;501;7807500=700=>81?780088042002800860048804:008600<:00888046002<008>00<8804>00<600;900228131012<00<6002:006:00968075003101?0013500=<81>200>6003=003?800:001:80680035004:005:806:00;5008:00350096803=00<:00;5007900;=0013011;0071003;80<:005;0075007;80<6009;007900;;807900=;007=00?;800<80<200<20096804<80<:008>0079008<80<60035007900<<80<>00=<81?9003281>200<:0079003900790057017=00;180<>81;501=>81?100?300;780;?800>003500>80075004>00;500?100?5008>00750079007=00<>00?500?900?=0033801?00;3803?80;3805?00?3807?8073809?00;780;?80?380=?00?780??80009002101091061040900:1006100>1080900610:0900>10<0900>101311?0900291<01005111311281068108:11711012111311:190;190<210<610>1903790021042106010311042104:10>010;1108210<2102:103910<210<:107110;9100610131013113390<2105310<610739086109310<:10;3909690=3107910?390049082101291<21044908:100>10391084908610:190<:10<4908>10;190;9101291<2105211<:10<210969056117910:411<:10:590;511<:107910;511;79006108610>01071104610<:10?010?110861096906:107910<6107910?110?91031101710;190379071105710<>91779035109710;511;7907510=710=>91?790089042102810861048904:108610<:10889046102<108>10<8904>10<610;910229131112<10<6102:106:10969075103111?0113510=<91>210>6103=103?900:101:90681035104:105:906:10;5108:10351096903=10<:10;5107910;=1013111;1071103;90<:105;1075107;90<6109;107910;;907910=;107=10?;900<90<210<21096904<90<:108>1079108<90<61035107910<<90<>10=<91?9103291>210<:1079103910791057117=10;190<>91;511=>91?110?310;790;?900>103510>81075104>10;510?110?5108>10751079107=10<>10?510?910?=1033901?10;3903?90;3905?10?3907?9073909?10;790;?90?390=?10?790??9000:0022010:1062040:00:2006200>2080:00620:0:00>20<0:00>201321?0:002:1<02005211321282068208:21712012211321:1:0;1:0<220<620>1:037:0022042206020312042204:20>020;1208220<2202:203920<220<:207120;92006201320132133:0<2205320<62073:086209320<:20;3:096:0=3207920?3:004:0822012:1<22044:08:200>20392084:08620:1:0<:20<4:08>20;1:0;92012:1<2205221<:20<22096:056217920:421<:20:5:0;521<:207920;521;7:006208620>02071204620<:20?020?120862096:06:207920<6207920?120?92031201720;1:037:071205720<>:177:035209720;521;7:07520=720=>:1?7:008:042202820862048:04:208620<:2088:046202<208>20<8:04>20<620;92022:131212<20<6202:206:2096:075203121?0213520=<:1>220>6203=203?:00:201::0682035204:205::06:20;5208:20352096:03=20<:20;5207920;=2013211;2071203;:0<:205;2075207;:0<6209;207920;;:07920=;207=20?;:00<:0<220<22096:04<:0<:208>2079208<:0<62035207920<<:0<>20=<:1?92032:1>220<:2079203920792057217=20;1:0<>:1;521=>:1?120?320;7:0;?:00>203520>82075204>20;520?120?5208>20752079207=20<>20?520?920?=2033:01?20;3:03?:0;3:05?20?3:07?:073:09?20;7:0;?:0?3:0=?20?7:0??:000;0023010;1063040;00:3006300>3080;00630:0;00>30<0;00>301331?0;002;1<03005311331283068308:31713012311331:1;0;1;0<230<630>1;037;0023042306030313042304:30>030;1308230<2302:303930<230<:307130;93006301330133133;0<2305330<63073;086309330<:30;3;096;0=3307930?3;004;0823012;1<23044;08:300>30393084;08630:1;0<:30<4;08>30;1;0;93012;1<2305231<:30<23096;056317930:431<:30:5;0;531<:307930;531;7;006308630>03071304630<:30?030?130863096;06:307930<6307930?130?93031301730;1;037;071305730<>;177;035309730;531;7;07530=730=>;1?7;008;042302830863048;04:308630<:3088;046302<308>30<8;04>30<630;93022;131312<30<6302:306:3096;075303131?0313530=<;1>230>6303=303?;00:301:;0683035304:305:;06:30;5308:30353096;03=30<:30;5307930;=3013311;3071303;;0<:305;3075307;;0<6309;307930;;;07930=;307=30?;;00<;0<230<23096;04<;0<:308>3079308<;0<63035307930<<;0<>30=<;1?93032;1>230<:3079303930793057317=30;1;0<>;1;531=>;1?130?330;7;0;?;00>303530>83075304>30;530?130?5308>30753079307=30<>30?530?930?=3033;01?30;3;03?;0;3;05?30?3;07?;073;09?30;7;0;?;0?3;0=?30?7;0??;000<020<12040604040<012416040>04080<030<1:040>040<0<02341>040?0<0024006400:403140824086402:4071400:4032414:40;1408:40<6406:40?14001<112<00640324121<1:4410>4072<028402<408640<640<24035408>40<=<1<0403241314033<0<240;441394073<068406<403540;3<0<34075403=40?3<004<028402440684044<0<2406440>84084<02:40:4406:40<4<0>240>440?1404240<2404:403540<240<3406:4075404:40<:40:5<0;540<:407940>5<0?54003<154410>40714023<1;441?0413;<02:40<340<:40754039403=40;940;;<023417441;14037<0>2407540;94077<06:407940;540;7<079407=40;=40?7<008<021<128402:4048<0:1<168406:4088<031<1:8407140<8<072<0>840?14006403140<240394086403540<34079400>4033<0<:40;9408>4037<07940?9401241:441<240<:404:<05:<0<:40=:<0<2403540<3407940<:40=:<07940>=<1324172<071403;<0<:40=:<079407;<0<640<=<17540;;<07940>=<17=40?;<00<<0<2402<40<3404<<0<:406<4079408<<03940:<407940<<<0?140><40?9404640714035403=40<640754075407=404>4073<0;540;=40<>4077<0?540?=4023416:403940794072<0=:<0;9407;<0>240754079407=40?140>=<1?940?;<0?0<1>640?1403?<0<=<1>=<1?9407?<0>640<?<1?540;?<0?340>?<1?=40??<000=020=12050605040=012516050>05080=030=1:050>050<0=02351>050?0=0025006500:503150825086502:5071500:5032514:50;1508:50<6506:50?15001=112=00650325121=1:4510>5072=028502<508650<650<25035508>50<==1<0503251315033=0<250;451395073=068506<503550;3=0<35075503=50?3=004=028502450685044=0<2506450>85084=02:50:4506:50<4=0>250>450?1504250<2504:503550<250<3506:5075504:50<:50:5=0;550<:507950>5=0?55003=154510>50715023=1;451?0513;=02:50<350<:50755039503=50;950;;=023517451;15037=0>2507550;95077=06:507950;550;7=079507=50;=50?7=008=021=128502:5048=0:1=168506:5088=031=1:8507150<8=072=0>850?15006503150<250395086503550<35079500>5033=0<:50;9508>5037=07950?9501251:451<250<:504:=05:=0<:50=:=0<2503550<3507950<:50=:=07950>==1325172=071503;=0<:50=:=079507;=0<650<==17550;;=07950>==17=50?;=00<=0<2502<50<3504<=0<:506<5079508<=03950:<507950<<=0?150><50?9504650715035503=50<650755075507=504>5073=0;550;=50<>5077=0?550?=5023516:503950795072=0=:=0;9507;=0>250755079507=50?150>==1?950?;=0?0=1>650?1503?=0<==1>==1?9507?=0>650<?=1?550;?=0?350>?=1?=50??=000>020>12060606040>012616060>06080>030>1:060>060<0>02361>060?0>0026006600:603160826086602:6071600:6032614:60;1608:60<6606:60?16001>112>00660326121>1:4610>6072>028602<608660<660<26035608>60<=>1<0603261316033>0<260;461396073>068606<603560;3>0<36075603=60?3>004>028602460686044>0<2606460>86084>02:60:4606:60<4>0>260>460?1604260<2604:603560<260<3606:6075604:60<:60:5>0;560<:607960>5>0?56003>154610>60716023>1;461?0613;>02:60<360<:60756039603=60;960;;>023617461;16037>0>2607560;96077>06:607960;560;7>079607=60;=60?7>008>021>128602:6048>0:1>168606:6088>031>1:8607160<8>072>0>860?16006603160<260396086603560<36079600>6033>0<:60;9608>6037>07960?9601261:461<260<:604:>05:>0<:60=:>0<2603560<3607960<:60=:>07960>=>1326172>071603;>0<:60=:>079607;>0<660<=>17560;;>07960>=>17=60?;>00<>0<2602<60<3604<>0<:606<6079608<>03960:<607960<<>0?160><60?9604660716035603=60<660756075607=604>6073>0;560;=60<>6077>0?560?=6023616:603960796072>0=:>0;9607;>0>260756079607=60?160>=>1?960?;>0?0>1>660?1603?>0<=>1>=>1?9607?>0>660<?>1?560;?>0?360>?>1?=60??>000?020?12070607040?012716070>07080?030?1:070>070<0?02371>070?0?0027006700:703170827086702:7071700:7032714:70;1708:70<6706:70?17001?112?00670327121?1:4710>7072?028702<708670<670<27035708>70<=?1<0703271317033?0<270;471397073?068706<703570;3?0<37075703=70?3?004?028702470687044?0<2706470>87084?02:70:4706:70<4?0>270>470?1704270<2704:703570<270<3706:7075704:70<:70:5?0;570<:707970>5?0?57003?154710>70717023?1;471?0713;?02:70<370<:70757039703=70;970;;?023717471;17037?0>2707570;97077?06:707970;570;7?079707=70;=70?7?008?021?128702:7048?0:1?168706:7088?031?1:8707170<8?072?0>870?17006703170<270397086703570<37079700>7033?0<:70;9708>7037?07970?9701271:471<270<:704:?05:?0<:70=:?0<2703570<3707970<:70=:?07970>=?1327172?071703;?0<:70=:?079707;?0<670<=?17570;;?07970>=?17=70?;?00<?0<2702<70<3704<?0<:706<7079708<?03970:<707970<<?0?170><70?9704670717035703=70<670757075707=704>7073?0;570;=70<>7077?0?570?=7023716:703970797072?0=:?0;9707;?0>270757079707=70?170>=?1?970?;?0?0?1>670?1703??0<=?1>=?1?9707??0>670<??1?570;??0?370>??1?=70???00001100120013001108112011181310102010<0012011301<00013013101?00101011101210131012800<2002:00>2001281<400:180;1806800<6006:00>6000201120122013201128152011381;1802881<2008600<600<200<:00>200=<810301130123013301<200<:003900?100<2001=00<:00;900968079007900?300028128001281<20044015401640174011201<200:401<:00>000>200;180<>8105012<00:18035004501550165017501:1803500:501;501<:007900;501=>81060086000>008>004601560166017601<2009680<:007900=100=500>600>>811301<600;180<>814701570167017701<:007900;501=>81=300=700=>81?>810480848082008600:080:1808:016:0088019801:801;8011301;1808;01>6000<808<80<200<6002<0035009680750089019901:901;9016<00=<817900==810501:1802:006:00:1805:01>180;5018:019:01::01;:01>180;5017500=>811301;1807100?1003500;5013=00=>818;019;01:;01;;017500=>817=00=?81<0006800<20096801301<:00930097001301<600<:007900<<01=<01><01?<0113016<00>1807500<6007900=300=700;180<>81;501=>81<=01==01>=01?=013100350039003=00;180;5013780;7807100750079007=00<>01=>01>>01?>013380738037807780;380;7803?80;?80;380?380;780?780<?01=?01>?01??010011101120113011109112111191311102110<1012111311<01013113111?01101111111211131112810<2102:10>2101291<410:190;1906810<6106:10>6100211121122113211129152111391;1902891<2108610<610<210<:10>210=<910311131123113311<210<:103910?110<2101=10<:10;910969079107910?310029128101291<21044115411641174111211<210:411<:10>010>210;190<>9105112<10:19035104511551165117511:1903510:511;511<:107910;511=>91061086100>108>104611561166117611<2109690<:107910=110=510>610>>911311<610;190<>914711571167117711<:107910;511=>91=310=710=>91?>910490849082108610:090:1908:116:1088119811:811;8111311;1908;11>6100<908<90<210<6102<1035109690751089119911:911;9116<10=<917910==910511:1902:106:10:1905:11>190;5118:119:11::11;:11>190;5117510=>911311;1907110?1103510;5113=10=>918;119;11:;11;;117510=>917=10=?91<0106810<21096901311<:10931097101311<610<:107910<<11=<11><11?<1113116<10>1907510<6107910=310=710;190<>91;511=>91<=11==11>=11?=113110351039103=10;190;5113790;7907110751079107=10<>11=>11>>11?>113390739037907790;390;7903?90;?90;390?390;790?790<?11=?11>?11??11002110212021302110:1122111:1312102210<2012211321<02013213121?02101211121212131212820<2202:20>22012:1<420:1:0;1:06820<6206:20>620022112212221322112:1522113:1;1:028:1<2208620<620<220<:20>220=<:10321132123213321<220<:203920?120<2201=20<:20;92096:079207920?32002:1282012:1<22044215421642174211221<220:421<:20>020>220;1:0<>:105212<20:1:035204521552165217521:1:03520:521;521<:207920;521=>:1062086200>208>204621562166217621<22096:0<:207920=120=520>620>>:11321<620;1:0<>:14721572167217721<:207920;521=>:1=320=720=>:1?>:104:084:082208620:0:0:1:08:216:2088219821:821;8211321;1:08;21>6200<:08<:0<220<6202<20352096:0752089219921:921;9216<20=<:17920==:10521:1:02:206:20:1:05:21>1:0;5218:219:21::21;:21>1:0;5217520=>:11321;1:07120?1203520;5213=20=>:18;219;21:;21;;217520=>:17=20=?:1<0206820<22096:01321<:20932097201321<620<:207920<<21=<21><21?<2113216<20>1:07520<6207920=320=720;1:0<>:1;521=>:1<=21==21>=21?=213120352039203=20;1:0;52137:0;7:07120752079207=20<>21=>21>>21?>2133:073:037:077:0;3:0;7:03?:0;?:0;3:0?3:0;7:0?7:0<?21=?21>?21??21003110312031303110;1123111;1313102310<3012311331<03013313131?03101311131213131312830<2302:30>23012;1<430:1;0;1;06830<6306:30>630023112312231323112;1523113;1;1;028;1<2308630<630<230<:30>230=<;10331133123313331<230<:303930?130<2301=30<:30;93096;079307930?33002;1283012;1<23044315431643174311231<230:431<:30>030>230;1;0<>;105312<30:1;035304531553165317531:1;03530:531;531<:307930;531=>;1063086300>308>304631563166317631<23096;0<:307930=130=530>630>>;11331<630;1;0<>;14731573167317731<:307930;531=>;1=330=730=>;1?>;104;084;082308630:0;0:1;08:316:3088319831:831;8311331;1;08;31>6300<;08<;0<230<6302<30353096;0753089319931:931;9316<30=<;17930==;10531:1;02:306:30:1;05:31>1;0;5318:319:31::31;:31>1;0;5317530=>;11331;1;07130?1303530;5313=30=>;18;319;31:;31;;317530=>;17=30=?;1<0306830<23096;01331<:30933097301331<630<:307930<<31=<31><31?<3113316<30>1;07530<6307930=330=730;1;0<>;1;531=>;1<=31==31>=31?=313130353039303=30;1;0;53137;0;7;07130753079307=30<>31=>31>>31?>3133;073;037;077;0;3;0;7;03?;0;?;0;3;0?3;0;7;0?7;0<?31=?31>?31??31004110412041304140<012<044<0324120<10640:041324106400>400>40?041014111412141314182402:40<240714021<10>40:44172<0<2403940<:40;940024112412241324148<0:4414<<072<0284086402<40<6408640<:408>40;940034113412341334186406:40<640?140<2408>403540><<1<34079407940?9401041144121<1<240444154416441744112<05441:441;4413241714072<073<012418640:441<:404541554165417541:1<19:41:541=:<0<:407940=:<07;<00<40<240<4401=4046415641664176412<40<34035403=40<6407540><<177<03241<64072<0;9404741574167417741<:40;:41=:<07;<079407=40>=<17?<001<121<12840<2401241:441<240;44188419841:841;841324172<0<6403;<003<123<12:4039408640<:40<340794089419941:941;941934073<0=34077<012414:<0<240<:40:1<15:41<:40=:<08:419:41::41;:41<:40=:<079407;<0234172<0>240?1403540=:<07540>=<18;419;41:;41;;4197407;<0=7407?<0<040<240<240<3403241;4416<407540>040=140<:40=340<<41=<41><41?<412341>2403540:;417441754079407=4072<0>640=:<0>=<1<=41==41>=41?=41<4403540<640754072<0=:<0<=<1>=<1>240=5407940=740<>41=>41>>41?>41<<<1<><1><<1>><1>640>=<1<?<1>?<1<=<1<?<1>=<1>?<1<?41=?41>?41??41005110512051305140=012=044=0325120=10650:051325106500>500>50?051015111512151315182502:50<250715021=10>50:45172=0<2503950<:50;950025112512251325148=0:4514<=072=0285086502<50<6508650<:508>50;950035113512351335186506:50<650?150<2508>503550><=1<35079507950?9501051145121=1<250445154516451745112=05451:451;4513251715072=073=012518650:451<:504551555165517551:1=19:51:551=:=0<:507950=:=07;=00<50<250<4501=5046515651665176512<50<35035503=50<6507550><=177=03251<65072=0;9504751575167517751<:50;:51=:=07;=079507=50>==17?=001=121=12850<2501251:451<250;45188519851:851;851325172=0<6503;=003=123=12:5039508650<:50<350795089519951:951;951935073=0=35077=012514:=0<250<:50:1=15:51<:50=:=08:519:51::51;:51<:50=:=079507;=0235172=0>250?1503550=:=07550>==18;519;51:;51;;5197507;=0=7507?=0<050<250<250<3503251;4516<507550>050=150<:50=350<<51=<51><51?<512351>2503550:;517451755079507=5072=0>650=:=0>==1<=51==51>=51?=51<4503550<650755072=0=:=0<==1>==1>250=5507950=750<>51=>51>>51?>51<<=1<>=1><=1>>=1>650>==1<?=1>?=1<==1<?=1>==1>?=1<?51=?51>?51??51006110612061306140>012>044>0326120>10660:061326106600>600>60?061016111612161316182602:60<260716021>10>60:46172>0<2603960<:60;960026112612261326148>0:4614<>072>0286086602<60<6608660<:608>60;960036113612361336186606:60<660?160<2608>603560><>1<36079607960?9601061146121>1<260446154616461746112>05461:461;4613261716072>073>012618660:461<:604561556165617561:1>19:61:561=:>0<:607960=:>07;>00<60<260<4601=6046615661666176612<60<36035603=60<6607560><>177>03261<66072>0;9604761576167617761<:60;:61=:>07;>079607=60>=>17?>001>121>12860<2601261:461<260;46188619861:861;861326172>0<6603;>003>123>12:6039608660<:60<360796089619961:961;961936073>0=36077>012614:>0<260<:60:1>15:61<:60=:>08:619:61::61;:61<:60=:>079607;>0236172>0>260?1603560=:>07560>=>18;619;61:;61;;6197607;>0=7607?>0<060<260<260<3603261;4616<607560>060=160<:60=360<<61=<61><61?<612361>2603560:;617461756079607=6072>0>660=:>0>=>1<=61==61>=61?=61<4603560<660756072>0=:>0<=>1>=>1>260=5607960=760<>61=>61>>61?>61<<>1<>>1><>1>>>1>660>=>1<?>1>?>1<=>1<?>1>=>1>?>1<?61=?61>?61??61007110712071307140?012?044?0327120?10670:071327106700>700>70?071017111712171317182702:70<270717021?10>70:47172?0<2703970<:70;970027112712271327148?0:4714<?072?0287086702<70<6708670<:708>70;970037113712371337186706:70<670?170<2708>703570><?1<37079707970?9701071147121?1<270447154716471747112?05471:471;4713271717072?073?012718670:471<:704571557165717571:1?19:71:571=:?0<:707970=:?07;?00<70<270<4701=7046715671667176712<70<37035703=70<6707570><?177?03271<67072?0;9704771577167717771<:70;:71=:?07;?079707=70>=?17??001?121?12870<2701271:471<270;47188719871:871;871327172?0<6703;?003?123?12:7039708670<:70<370797089719971:971;971937073?0=37077?012714:?0<270<:70:1?15:71<:70=:?08:719:71::71;:71<:70=:?079707;?0237172?0>270?1703570=:?07570>=?18;719;71:;71;;7197707;?0=7707??0<070<270<270<3703271;4716<707570>070=170<:70=370<<71=<71><71?<712371>2703570:;717471757079707=7072?0>670=:?0>=?1<=71==71>=71?=71<4703570<670757072?0=:?0<=?1>=?1>270=5707970=770<>71=>71>>71?>71<<?1<>?1><?1>>?1>670>=?1<??1>??1<=?1<??1>=?1>??1<?71=?71>?71??7100811081208130810201:08006000>008000<000:000>000<000>000>000?081018111812181318141818:018:017100420091004:00;100<200=100<:00?10002811281228132811281:1804601;1808200<200:200=100<200<:00>200?1000381138123813381<200>180=100<>0186009300<:00;3009680=3007900?300080028000:002:000<002<000>002>008400<200:400<:00<400>200>400?1000:002:004:006:00<20096803500750085819500:581;5003500=500;500?500<000<2003101>200<4003500<<81<=8186009680:600=300<6007900>600?300190039001;003;001=003=001?003?0035009700;500;7007500=700?500?700020112812881<2001201:401<2003500300113018600;8013101;180<600;901060046018:01=100860056019680=5003101?0016:00>600>200>6007500>>810501:1808:01>180:1805:819:01;501<200<:00968079003500;5017500=>810>00;1807100<>01<:00;5017500=>017401=<819700?<017501=>81=700?=010301<200<20096801301<:001=007500<400<60035007500<<81=<81><81?<8113014701>180=300<60057013=00=700>400>600;500?500<=81==81>=81?=811301>1808;017500;180;5019;01=>81>2007900=500=700<>81=>81>>81?>81?080;3803780<?01;900;7803?80=?01?100?300?500?700<?81=?81>?81??8100911091209130910211:09006100>108010<010:010>010<010>010>010?091019111912191319141918:118:117110421091104:10;110<210=110<:10?11002911291229132911291:1904611;1908210<210:210=110<210<:10>210?1100391139123913391<210>190=110<>1186109310<:10;3109690=3107910?310081028100:102:100<102<100>102>108410<210:410<:10<410>210>410?1100:102:104:106:10<21096903510751085919510:591;5103510=510;510?510<010<2103111>210<4103510<<91<=9186109690:610=310<6107910>610?310191039101;103;101=103=101?103?1035109710;510;7107510=710?510?710021112912891<2101211:411<2103510301113118610;8113111;190<610;911061046118:11=110861056119690=5103111?0116:10>610>210>6107510>>910511:1908:11>190:1905:919:11;511<210<:10969079103510;5117510=>910>10;1907110<>11<:10;5117510=>117411=<919710?<117511=>91=710?=110311<210<21096901311<:101=107510<410<61035107510<<91=<91><91?<9113114711>190=310<61057113=10=710>410>610;510?510<=91==91>=91?=911311>1908;117510;190;5119;11=>91>2107910=510=710<>91=>91>>91?>91?090;3903790<?11;910;7903?90=?11?110?310?510?710<?91=?91>?91??9100:110:120:130:10221:0:006200>208020<020:020>020<020>020>020?0:101:111:121:131:141:18:218:217120422091204:20;120<220=120<:20?12002:112:122:132:112:1:1:04621;1:08220<220:220=120<220<:20>220?12003:113:123:133:1<220>1:0=120<>2186209320<:20;32096:0=3207920?320082028200:202:200<202<200>202>208420<220:420<:20<420>220>420?1200:202:204:206:20<22096:03520752085:19520:5:1;5203520=520;520?520<020<2203121>220<4203520<<:1<=:1862096:0:620=320<6207920>620?320192039201;203;201=203=201?203?2035209720;520;7207520=720?520?720022112:128:1<2201221:421<2203520302113218620;8213121;1:0<620;921062046218:21=1208620562196:0=5203121?0216:20>620>220>6207520>>:10521:1:08:21>1:0:1:05::19:21;521<220<:2096:079203520;5217520=>:10>20;1:07120<>21<:20;5217520=>217421=<:19720?<217521=>:1=720?=210321<220<22096:01321<:201=207520<420<62035207520<<:1=<:1><:1?<:113214721>1:0=320<62057213=20=720>420>620;520?520<=:1==:1>=:1?=:11321>1:08;217520;1:0;5219;21=>:1>2207920=520=720<>:1=>:1>>:1?>:1?0:0;3:037:0<?21;920;7:03?:0=?21?120?320?520?720<?:1=?:1>?:1??:100;110;120;130;10231:0;006300>308030<030:030>030<030>030>030?0;101;111;121;131;141;18:318:317130423091304:30;130<230=130<:30?13002;112;122;132;112;1:1;04631;1;08230<230:230=130<230<:30>230?13003;113;123;133;1<230>1;0=130<>3186309330<:30;33096;0=3307930?330083028300:302:300<302<300>302>308430<230:430<:30<430>230>430?1300:302:304:306:30<23096;03530753085;19530:5;1;5303530=530;530?530<030<2303131>230<4303530<<;1<=;1863096;0:630=330<6307930>630?330193039301;303;301=303=301?303?3035309730;530;7307530=730?530?730023112;128;1<2301231:431<2303530303113318630;8313131;1;0<630;931063046318:31=1308630563196;0=5303131?0316:30>630>230>6307530>>;10531:1;08:31>1;0:1;05:;19:31;531<230<:3096;079303530;5317530=>;10>30;1;07130<>31<:30;5317530=>317431=<;19730?<317531=>;1=730?=310331<230<23096;01331<:301=307530<430<63035307530<<;1=<;1><;1?<;113314731>1;0=330<63057313=30=730>430>630;530?530<=;1==;1>=;1?=;11331>1;08;317530;1;0;5319;31=>;1>2307930=530=730<>;1=>;1>>;1?>;1?0;0;3;037;0<?31;930;7;03?;0=?31?130?330?530?730<?;1=?;1>?;1??;100<110<120<130<108400:40<0402341014103<112412341034123413241?0<101<111<121<131<128402:40<240>24021<18941:1<172<0<2408;41<:40><<102<112<122<132<10:404:4019401;40824054414541744186406:404741>64003<113<123<133<12:406:4039403;40<2409340<:40<=41<34097407940<?41104114<1:04154413041<2403241744121412:40:4416:402341>24072<0>64021<1<240:441;441<240<340;4417540:441:941:5<1=:<03540:;41=:<0>=<1064054410>4071403241;441?0413;<0<240<34065417940<64075406741<?<19841=14072<0=<41;841=34073<0?<41;441=340=:<0>=417540=740>=<1>?4108400:4028402:4048404:4068406:40<040>040<240>240<440>440<640>640<0401940<2403940<2405940<3407940>040?040<:40?140>240?1407940?3400:404:402:406:404:405:<16:407:<1<240<:40<34079403540;5407540?54023411;40>2403;4035405;40:;417;40=140?140=340?340=540?540=740?7400<40<2402<40<3404<40<:406<4079402341<64035407540<<<1=<<1><<1?<<1<4401=4035403=40<6405=4075407=4072<06741=:<0>=<1<=<1==<1>=<1?=<10>4035402>4075404>40;5406>40?540>2407540:;41=740<><1=><1>><1?><1<<<11?40=<<13?40<=<15?40==<17?40>640?<<1>=<1>?41<?<1=?<1>?<1??<100=110=120=130=108500:50<0502351015103=112512351035123513251?0=101=111=121=131=128502:50<250>25021=18951:1=172=0<2508;51<:50><=102=112=122=132=10:504:5019501;50825054514551745186506:504751>65003=113=123=133=12:506:5039503;50<2509350<:50<=51<35097507950<?51105114=1:05154513051<2503251745121512:50:4516:502351>25072=0>65021=1<250:451;451<250<350;4517550:451:951:5=1=:=03550:;51=:=0>==1065054510>5071503251;451?0513;=0<250<35065517950<65075506751<?=19851=15072=0=<51;851=35073=0?<51;451=350=:=0>=517550=750>==1>?5108500:5028502:5048504:5068506:50<050>050<250>250<450>450<650>650<0501950<2503950<2505950<3507950>050?050<:50?150>250?1507950?3500:504:502:506:504:505:=16:507:=1<250<:50<35079503550;5507550?55023511;50>2503;5035505;50:;517;50=150?150=350?350=550?550=750?7500<50<2502<50<3504<50<:506<5079502351<65035507550<<=1=<=1><=1?<=1<4501=5035503=50<6505=5075507=5072=06751=:=0>==1<==1===1>==1?==10>5035502>5075504>50;5506>50?550>2507550:;51=750<>=1=>=1>>=1?>=1<<=11?50=<=13?50<==15?50===17?50>650?<=1>==1>?51<?=1=?=1>?=1??=100>110>120>130>108600:60<0602361016103>112612361036123613261?0>101>111>121>131>128602:60<260>26021>18961:1>172>0<2608;61<:60><>102>112>122>132>10:604:6019601;60826054614561746186606:604761>66003>113>123>133>12:606:6039603;60<2609360<:60<=61<36097607960<?61106114>1:06154613061<2603261746121612:60:4616:602361>26072>0>66021>1<260:461;461<260<360;4617560:461:961:5>1=:>03560:;61=:>0>=>1066054610>6071603261;461?0613;>0<260<36065617960<66075606761<?>19861=16072>0=<61;861=36073>0?<61;461=360=:>0>=617560=760>=>1>?6108600:6028602:6048604:6068606:60<060>060<260>260<460>460<660>660<0601960<2603960<2605960<3607960>060?060<:60?160>260?1607960?3600:604:602:606:604:605:>16:607:>1<260<:60<36079603560;5607560?56023611;60>2603;6035605;60:;617;60=160?160=360?360=560?560=760?7600<60<2602<60<3604<60<:606<6079602361<66035607560<<>1=<>1><>1?<>1<4601=6035603=60<6605=6075607=6072>06761=:>0>=>1<=>1==>1>=>1?=>10>6035602>6075604>60;5606>60?560>2607560:;61=760<>>1=>>1>>>1?>>1<<>11?60=<>13?60<=>15?60==>17?60>660?<>1>=>1>?61<?>1=?>1>?>1??>100?110?120?130?108700:70<0702371017103?112712371037123713271?0?101?111?121?131?128702:70<270>27021?18971:1?172?0<2708;71<:70><?102?112?122?132?10:704:7019701;70827054714571747186706:704771>67003?113?123?133?12:706:7039703;70<2709370<:70<=71<37097707970<?71107114?1:07154713071<2703271747121712:70:4716:702371>27072?0>67021?1<270:471;471<270<370;4717570:471:971:5?1=:?03570:;71=:?0>=?1067054710>7071703271;471?0713;?0<270<37065717970<67075706771<??19871=17072?0=<71;871=37073?0?<71;471=370=:?0>=717570=770>=?1>?7108700:7028702:7048704:7068706:70<070>070<270>270<470>470<670>670<0701970<2703970<2705970<3707970>070?070<:70?170>270?1707970?3700:704:702:706:704:705:?16:707:?1<270<:70<37079703570;5707570?57023711;70>2703;7035705;70:;717;70=170?170=370?370=570?570=770?7700<70<2702<70<3704<70<:706<7079702371<67035707570<<?1=<?1><?1?<?1<4701=7035703=70<6705=7075707=7072?06771=:?0>=?1<=?1==?1>=?1?=?10>7035702>7075704>70;5706>70?570>2707570:;71=770<>?1=>?1>>?1?>?1<<?11?70=<?13?70<=?15?70==?17?70>670?<?1>=?1>?71<??1=??1>??1???1'
_lm42t0='000010002000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
_lm42t1='800000001000200030004000500060007000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
_lm42t2='200030004000500060007000610080009000:0008100;000<000=000>0007100?0008100010011002100310041005100000000001000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
_lm42t3='3200000010002000300040007200420050006000?200700080009000520062007200;000:000;0008200<000=000>000110021003100410092005100:20061007100;2008100<200=200>20030009100<300:100?200;100<100>10013002300330043001300530000006300=3003000520073008300;2009300020040001200:30022000000?000010000000300=1000000;300?100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
_lm42t4='=100600000001000>1004100?100=100320002002000120030002200320040003000<100620072000300>1008200;2009200:200>0005000700033006300>200=10010001200>100?200020073000300?1001300130023006000>0007000330080009000:0001500430093005300?400250042006300350045000200;30093009000;00054005500;000<000<300=0002300;0005200?30004001400>000650011002400010075001100>300210062004100340042007000;300610054001200640071009200=400>4004100:1000500;1000000<1002200000042005200;200<20084000000530040000000=200800000005000?1000000730083000000:300;3004200240091000000=300>00000003400?0000000>300720074000000820000006400310044008400740051005200000000007400710000006400810085005500000072008200000000002100940000007200:400;400<40000000000?400<0000000620000000000<0000000000083000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
_lm42t5='9100220000008100210011002200?1002100310041003200220015000200130030004300:400800011002200400012007000<00002004200>3005200620072003100?200=200110075001100030043006100?300>4005100810023006300700034008000<000<300=30093000000?3006000700004003300=1008000;4001500240053003400440015004100:000020012009100=200=00084009300<400=40094002100?300>000;1004100?00001001100;10010006200;100?3003000<10010007000>1005000?4002200510010007100:0001000?100;20005004000>0005200?100600001008200900025003500;000800092005300720000000000:200920043007100500000009100400045007000610000006100:1000000=200=100?10002000100000055007400>2001200:10032002200>300000082009200:200:100;0003000400091003100110020000000=100=100=200>200;20000000300130075002200>2000000:000330000005300>1009100>30043000000=100730000008300<0000000;10003005100;30010009000?000?20000001400320000002300:50034000000?400<200>100:300;000=0005400000093007400<000;50000000000<50094000000?300:4000000?3002200000063007300<300350000000000>40035000000320000000000650000000000<20000000000;4000000000043000000000085000000000095000000000064000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
_lm42t6='1400120044000100<4000100800045009600410003008100<20041009400800087005100<20043008000<4008600910049008000=200=0000500<10011006000560082009700080045008400=5009200<20085008400820040005000=200920091000000=7000800<0000000830008005200070041009000<60011001200500090004200040080000400430093004200=00007008300<0008500<200<4005000010090008300460083008300=3001000040041004200=100=0000000910000004400<20011000200=000520087004000430084008800<0004300900080001200130007001400<30093001200820006004800600011005200=300400055001000<80098004600520016004100010081008100=400<10011008200560017004700800003005000<8008000=100030081008000200047009100<000<1001000950070000500<5008100830006008400810000005200440012000300<7000000<20000000000=2008300<100<000=1000000470005001100020086000000420090000000=200470000004500<10000009500850000005100=2000000<500<5000000<400=30000001100<7005200430013000000030008000000810003004300<300=60040004800<3000000<20043000000060006008200<10057000000440097000000>00015000000=60045000000150000000000010000000000580000000000<60000000000140000000000090000000000570000000000940000000000<7000000000053000000000092000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
_lm42tbl39='201000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000302561647000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000827081454518836773105692000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000=9;;0755496921<4313=078::266<:00000000000000000000000000000000000000000000000000000000000000000000000000000000000000012:6769;813<=>350?>4=:89:=351>?94A<74@?;5200000000000000000000000000000000000000000000000000000000000000000000000000010AI1B1<=F3<C2;2=>>FD9D?2A836:H:94455B7E5E?7I@J@0G10K0000000000000000000000000000000000000000000000000000000000000000F0:31;L5DC48N7QQ2G=M<TC=VTL?:NN6S7?<A8DJ39DH;I<OSFBGB?M>PFOG>KA4JKU9E5I0A@TRP@0RH0E5000000000000000000000000000000000'
_lm42tbl13='562000000000000000000000000000000000000000000:98000000677;4800000000000000000000000000000046000003:<026;9<6028<18;00059703743<4026230009460008<2;887006<371:7940100036225;19268508352834:87:;0;7<<4881819<;<607720437276:115556;90630451:331<3915<<2780::153134<846;7;18920962<5688663847855;<19;044913;93<0<:2023:4801:30012<94046:;3767<532750689718:<5498:;6636;90582561675349<1<70915<8:3:<:0;96206<6;65;8:20;8245:58440966774532378189;10924048875217<<07034993;1;2<6241:0:395019701:3336589;08:1;6022<0710090469<728311344:768::00004962278752501890;;3373<:7976:<5<:<4081947075:305262921;334832;4105032353<8<8;5420117575<:20691<994449105:1<0:392667869430960;69:;70<010079;24242286<<<31<79865;7009;50:0<63:7112;13:;64094470:;;;41688:33:::3189009<<9261561900;00608<22730022310:1010053682121140'
_lm42common='56100000000000000000000000000000000000000000000000000014<020000000000000000000;5001;09000058300000000000000000000006:00801000039000004680000071:0<08<57;00007000<00008<:08000015000261<0008::0:90383;72430012:00000:02<9172;354202170000560008710540114461256501720000272000330837;400000000000000000000000000000000000000000000000003;000000<370000000008670007700000002800000007819;<;1;00000009209:0070:00740000000000003<805089:0141;<5;<<737970001453503:8000033<2360067151;:545158000:4;5;02298666077300:0914<18:8:3405356090<<7145524<0:602761;89;:0:9482330780000000000000000000000000000000000008900000000000000000009<4403000000000000<;700000052491<0000000000868:60000000000<02<53000007<0;3039509<97;4394242:7<8100;;769;56:1873:570003<834;61<0405<32023505274:81<269038;39:6;045707074:677631:28032;3031904390045167609;2872;:150337<0<000000000000000000000000000000000000:;80000000000000000000000000000000006709080000000000000004:63:290<000<97142000:75:4<56047008400009400343<48:1;:0000160180;<000:;:0<06:098527806:0705146974;58;0123<000002<74<<68;<5:47;3942147067<1243566923;1024709037;:7780:010000145389'

def _vertex42(A,b,n):
    from itertools import combinations
    _need42(_m42.comb(len(A)+n,n)<=100000,"Small LP limit exceeded")
    C=A+[[-v for v in r] for r in _eye42(n)];d=b+[0]*n
    for I in combinations(range(len(C)),n):
        try:x=_mv42(_inverse([C[i] for i in I]),[d[i] for i in I])
        except ArithmeticError:continue
        if all(_dot42(r,x)<=v for r,v in zip(C,d)):yield x

def verify_lp(A,b,c,z):
    A=_mat42(A);b=list(map(_F42,b));c=list(map(_F42,c))
    def valid(M,x,rhs):
        return min(x)>=0 and all(a<=b for a,b in zip(_mv42(M,x),rhs,strict=True))
    T=[[-a for a in row] for row in zip(*A)]
    if z['status']=='infeasible':
        y=list(map(_F42,z['dual']))
        return valid(T,y,[0]*len(c)) and _dot42(b,y)<0
    x=list(map(_F42,z['x']))
    if not valid(A,x,b):return False
    if z['status']=='unbounded':
        r=list(map(_F42,z['ray']))
        return valid(A,r,[0]*len(b)) and _dot42(c,r)>0
    y=list(map(_F42,z['dual']))
    return z['status']=='optimal' and valid(T,y,[-v for v in c]) and _dot42(b,y)==_dot42(c,x)==_F42(z['value'])

def linear_max(A,b,c):
    A=_mat42(A);b=list(map(_F42,b));c=list(map(_F42,c))
    m,n=len(b),len(c);_need42(m==len(A) and n==len(A[0]))
    T=[[-a for a in row] for row in zip(*A)];neg=[-v for v in c]
    x=max(_vertex42(A,b,n),key=lambda x:_dot42(c,x),default=None)
    if x is None:z=dict(status='infeasible',dual=next(_vertex42(T+[b],[0]*n+[-1],m)))
    else:
        y=min(_vertex42(T,neg,m),key=lambda y:_dot42(b,y),default=None)
        if y is None:z=dict(status='unbounded',x=x,ray=next(_vertex42(A+[neg],[0]*m+[-1],n)))
        else:z=dict(status='optimal',x=x,value=_dot42(c,x),dual=y)
    _need42(verify_lp(A,b,c,z),'Certificate mismatch')
    return z

def higher_series(q,A,n):
    """Scalar q y'=A y. H_m=q^m y^(m)/y. Ascending coefficients."""
    q,A=_poly42(q),_poly42(A);_need42(q!=[0] and n>=0)
    den=_m42.lcm(*(x.denominator for x in q+A))
    q,A=([int(x*den) for x in p] for p in (q,A))
    h=[1];scale=1
    yield h,scale
    for m in range(n):
        v=[0]*(len(h)+max(len(A),len(q)-1)-1)
        for i,u in enumerate(h):
            if not u:continue
            for j,a in enumerate(A):v[i+j]+=u*a
            for j,a in enumerate(q):
                if i!=m*j:v[i+j-1]+=(i-m*j)*a*u
        while len(v)>1 and not v[-1]:v.pop()
        h=v;scale*=den
        yield h,scale

def higher(q,A,n):
    for h,d in higher_series(q,A,n):pass
    return [_F42(x,d) for x in h]

def curvature_scan(q,A,limit):
    _need42(2<=limit<=10000)
    q,A=_poly42(q),_poly42(A);_need42(q!=[0])
    primes=set(sieve_primes(limit));rows={};skip=[]
    direct=len(q)==3 and q[1]==0 and q[2]==1 and len(A)<=2
    if direct:
        D=-q[0]
        for p in sorted(primes):
            if any(a.denominator%p==0 for a in q+A):skip.append(p);continue
            if p==2:h=higher(q,A,p)
            else:
                # For x²-D, residues at opposite roots give b(1-D^((p-1)/2)).
                b=A[0];v=D.numerator*pow(D.denominator,-1,p)%p
                h=[b*(1-pow(v,p//2,p))]
            rows[p]=[int(x.numerator*pow(x.denominator,-1,p)%p) for x in h]
    else:
        _need42(limit<=512,'General scalar recurrence supports primes through 512')
        for p,(h,d) in enumerate(higher_series(q,A,limit)):
            if p not in primes:continue
            if not d%p or all(x.numerator%p==0 for x in q):skip.append(p);continue
            rows[p]=[x*pow(d,-1,p)%p for x in h]
    for h in rows.values():
        while len(h)>1 and not h[-1]:h.pop()
    patterns={}
    for mod in range(2,17):
        classes={}
        for p,v in rows.items():
            if p>=3:classes.setdefault(p%mod,[]).append(v)
        if classes and all(len(g)>=2 and all(x==g[0] for x in g) for g in classes.values()):
            patterns[mod]={k:g[0] for k,g in classes.items()}
    return dict(numerators=rows,excluded=skip,odd_sample_patterns=patterns,method='quadratic shortcut' if direct else 'recurrence')

def inverse_signature(target,bound):
    _need42(target and 0<=bound<=100 and all(2<p<=10000 for p in target))
    _need42(set(target)<=set(sieve_primes(max(target))))
    return dict(family="q=x^2-D, A=b+a*x",blind='all integral a on odd primes',matches=[
        (D,b) for D in range(-bound,bound+1) for b in range(-bound,bound+1)
        if all(b*(1-pow(D,p//2,p))%p==v for p,v in target.items())])

def local_monodromy(q,A,r,winding=1):
    q,A,r=_poly42(q),_poly42(A),_F42(r)
    v=_peval42(_pd42(q),r)
    _need42(not _peval42(q,r) and v,'Need a simple rational root of q')
    a=_peval42(A,r)/v
    return dict(residue=a,turns=(a*winding)%1,order=(a*winding).denominator)

def polynomial_input(s):
    import ast,re
    if 'x' not in s:return _poly42(s.split())
    def parse(t):
        if isinstance(t,ast.Name) and t.id=='x':return [0,1]
        if isinstance(t,ast.Constant) and type(t.value)==int:return [t.value]
        if isinstance(t,ast.UnaryOp) and isinstance(t.op,ast.USub):return [-x for x in parse(t.operand)]
        _need42(isinstance(t,ast.BinOp),'Use x, integers, + - * and ^')
        a,b=parse(t.left),parse(t.right)
        _need42(max(abs(x) for x in a+b)<(1<<8192) and len(a)+len(b)<=514)
        if isinstance(t.op,ast.Pow):
            _need42(isinstance(t.right,ast.Constant) and 0<=b[0]<=128 and (len(a)-1)*b[0]<=256)
            p=[1]
            for _ in range(b[0]):p=_pmul42(p,a)
            return p
        if isinstance(t.op,ast.Mult):return _pmul42(a,b)
        _need42(isinstance(t.op,(ast.Add,ast.Sub)))
        c=[0]*max(len(a),len(b))
        for i,v in enumerate(a):c[i]+=v
        for i,v in enumerate(b):c[i]+=v if isinstance(t.op,ast.Add) else -v
        return _poly42(c)
    return parse(ast.parse(re.sub(r'(?<=[x0-9)])(?=[(x])','*',s.replace('^','**')),mode='eval').body)

LAB42=dict(contactdemo='1024',ring7='0 0 0 0 0 0 0 0',workercheck='3 1 0 | 1 0 1 ; 0 1 0',nextcontact='01001101 1 0 joint | 27 3',bundle='smith 2 4 ; 6 8 :: roots x^2*(x-1)*(x+2)',ledger='20 10 2 5',
 lcmindex='54 | 1 10 100',variance='01001101 8',fftread='01001101',twoscan='01001101 joint',
 contacts='1024 1 0 joint',prices='2 3 | 1 2 | 1',onefault='00 01 10 11',workers='5 1 2',
 charpoly='1 2 ; 0 1',tracemono='2 | 2 2',solvebounds='1 2 ; 0 1 | 3 1 | 1/10 1/20',
 smith='2 4 ; 6 8',intsolve='2 4 ; 6 8 | 1 0',modsolve='2 4 ; 6 8 | 2 6 | 8',
 roots='x^2*(x-1)*(x+2)',polydiv='-1 0 1 | -1 1',polygcd='-1 0 1 | -1 1',squarefree='0 0 -2 1 1',
 resultant='-1 1 | -2 1',discriminant='-2 0 1',series='revert 6 | 0 1 1',
 obsrank='0 -1 0 ; 1 0 0 ; 0 0 1 | 1 0 1 | 2 0',memory='1 2 2 1 | 0 1 1 0',clockread='44 20',
 higher='1 0 1 | 1 | 3',pcurvature='1 0 1 | 1 | 31',findcurve='3 2 ; 5 0 ; 7 2 | 2',
 monodromy='0 1 | 1/2 | 0',linmax='1 1 ; 1 0 | 4 2 | 3 2')

def _run42(op,raw):
    try:return _json42(_dispatch42(op,raw))
    except (IndexError,KeyError,TypeError,AssertionError,SyntaxError,StopIteration,ArithmeticError) as exc:
        raise ValueError('Check inputs. Example '+op+' '+LAB42[op]) from exc

def _dispatch42(op,raw):
    if op in ("realball","complexball","vecmul"):return _dispatch43(op,raw)
    p=[s.strip() for s in raw.split('|')];a=p[0].split()
    def vec(i,t=_F42):return list(map(t,p[i].split()))
    def mat(i=0,t=_F42):return [list(map(t,r.split())) for r in p[i].split(';')]
    if op=='contactdemo':return contact_demo(int(raw))
    if op=='ring7':return ring_candidates(vec(0,int),int(p[1]) if len(p)>1 else 0)
    if op=='workercheck':return worker_history(*vec(0,int),mat(1,int))
    if op=='nextcontact':
        _need42(len(a)==4 and a[3] in ('joint','wheel'))
        ans=[]
        if len(p)>1:
            for v in p[1].split(';'):
                ans.append(None if v.strip()=='?' else list(map(int,v.split())) if a[3]=='joint' else int(v))
        return next_contact(list(map(int,a[0])),ans,int(a[1]),int(a[2]),a[3]=='joint')
    if op=='bundle':
        cmds=[s.strip() for s in raw.split('::')]
        _need42(all(c and c.split()[0]!='bundle' for c in cmds))
        return experiment_bundle(cmds)
    if op=='ledger':return work_ledger(*vec(0,int))
    if op=='lcmindex':return dict(indices=lcm_indices(vec(1,int),int(p[0])))
    if op=='variance':return dict(profile=variance_profile(list(map(int,a[0])),*a[1:]))
    if op=='fftread':
        _need42(len(p)==2 or len(p)==len(a)==1)
        z=noisy_pilot(variance_profile(list(map(int,a[0])),'8') if len(p)==1 else vec(0),p[1] if len(p)>1 else 0)
        return {k:v for k,v in z.items() if not k.endswith('_seconds')}
    if op=='twoscan':
        _need42((len(p)==1 and (len(a)==1 or len(a)==2 and a[1] in ("joint","wheel"))) or len(p)==2 or len(p)==3 and p[2] in ("joint","wheel"))
        if len(p)>1:return two_scan(vec(0),vec(1),len(p)<3 or p[2]=='joint')
        w=list(map(int,a[0]));return two_scan(variance_profile(w),variance_profile(w,'marker'),a[1:]!=['wheel'])
    if op=='contacts':
        _need42(len(a)==4 and a[3] in ('joint','wheel'))
        return contact_budget(*map(int,a[:3]),a[3]=='joint',True)
    if op=='prices':return product_price(vec(0,int),vec(1,int),int(p[2]),mat(3,int) if len(p)>3 else ())
    if op=='onefault':
        z=fast_policy([list(map(int,r)) for r in a]);z['policy']=[(k,v) for k,v in z['policy'].items()];return z
    if op=='workers':return worker_plan(*vec(0,int))
    if op=='charpoly':return trace_profile(mat())
    if op=='tracemono':return dict(descending=monic_from_traces(int(p[0]),vec(1)))
    if op=='solvebounds':return solve_readings(mat(),vec(1),vec(2))
    if op=='smith':return smith(mat(t=int))
    if op in ('intsolve','modsolve'):return integer_solve(mat(t=int),vec(1,int),int(p[2]) if op=='modsolve' else None)
    if op=='roots':return dict(roots=real_roots(polynomial_input(p[0]),int(p[1]) if len(p)>1 else 12))
    if op in ('polydiv','polygcd','squarefree','discriminant','resultant'):
        f=dict(polydiv=poly_divide,polygcd=poly_gcd,squarefree=square_free,discriminant=discriminant,resultant=resultant)[op]
        return dict(result=f(*(vec(i) for i in range(len(p)))))
    if op=='series':return dict(coefficients=series(a[0],int(a[1]),vec(1),vec(2) if len(p)>2 else ()))
    if op=='obsrank':return observability(mat(),mat(1),*(vec(2,int) if len(p)>2 else []))
    if op=='memory':return finite_memory(vec(0,int),vec(1,int) if len(p)>1 else None)
    if op=='clockread':return receiver_archive(*vec(0,int))
    if op=='higher':return dict(coefficients=higher(vec(0),vec(1),int(p[2])))
    if op=='pcurvature':return curvature_scan(vec(0),vec(1),int(p[2]))
    if op=='findcurve':return inverse_signature(dict(mat(t=int)),int(p[1]))
    if op=='monodromy':return local_monodromy(vec(0),vec(1),_F42(p[2]),int(p[3]) if len(p)>3 else 1)
    if op=='linmax':return linear_max(mat(),vec(1),vec(2))
    raise ValueError('Unknown experiment')

def _bundle_cli42(args):
    from pathlib import Path
    if args[0]=='--verify-bundle':
        ok=verify_bundle(json.loads(Path(args[1]).read_text()))
        print('Replay matched' if ok else 'Mismatch')
        return int(not ok)
    commands=Path(args[1]).read_text().splitlines()
    operands={p:Path(p).read_bytes() for p in args[3:]}
    b=experiment_bundle([c for c in commands if c.strip()],inputs=operands)
    with Path(args[2]).open('x') as f:json.dump(b,f,indent=2)
    print(b['sha256'])
    return 0

# 4.3 local preview
import os as _os43
from pathlib import Path as _Path43

@_cache42(None)
def _vector43(path):
    import ctypes as c
    _need42(_Path43(path).is_absolute(),'Use an absolute trusted library path')
    f=c.CDLL(path).sam_conv
    f.argtypes=[c.POINTER(c.c_int32),c.c_size_t,c.POINTER(c.c_int32),c.c_size_t,c.POINTER(c.c_int64)]
    f.restype=None
    return f

_python43=_integer_convolution
def _integer_convolution(a,b,size,method):
    path=_os43.getenv('SAM_VECTOR43')
    m,n=len(a),len(b)
    if method=='ntt' or path and method in ('auto','packed') and min(m,n)>=4096 and max(m,n)>4096:
        if path and m and n and m+n-1<=2**21:
            u,v=max(map(abs,a)),max(map(abs,b))
            if max(u,v)<2**31 and 2*u*v*min(m,n)<998244353*1004535809:
                z=_transform43(a,b,path)
                return z[:size]+[0]*max(0,size-len(z))
        if method=='ntt':raise ValueError('Transform library, length or coefficient range')
    if path and (method=='vector' or method in ('packed','auto') and 32<=min(m,n) and max(m,n)<=4096):
        import ctypes as c
        u=max(map(abs,a),default=0);v=max(map(abs,b),default=0)
        if m and n and max(u,v)<2**31 and u*v*min(m,n)<2**63:
            z=(c.c_int64*(m+n-1))()
            _vector43(path)((c.c_int32*m)(*a),m,(c.c_int32*n)(*b),n,z)
            return z[:size]+[0]*max(0,size-len(z))
    if method=='vector':raise ValueError('Vector backend unavailable or integer range exceeded')
    return _python43(a,b,size,method)

def precision43(op,values,places=50,complex_mode=False):
    """Enclose literal rational inputs. Principal branches. Absolute decimal places."""
    f=list(map(Fraction,values))
    _need42(1<=places<=10000 and len(f)==(2 if complex_mode else 1)*(2 if op in ('add','sub','mul','div') else 1))
    for extra in (32,128,512,2048):
        k=(places*210+99)//100+extra
        vals=[TernaryBall.from_fraction(x,scale=k) for x in f]
        if complex_mode:
            vals=[GaussianBall(a,b) for a,b in zip(vals[::2],vals[1::2])]
        x=vals[0]
        try:
            if op in ('add','sub','mul','div'):
                import operator
                z={'add':operator.add,'sub':operator.sub,'mul':operator.mul,'div':operator.truediv}[op](x,vals[1])
            elif op in ('sinh','cosh','tanh'):
                if complex_mode:
                    sn,cs=native_sin_cos(x.im)
                    u=GaussianBall(cs,sn)*native_exp(x.re)
                    v=GaussianBall(cs,-sn)*native_exp(-x.re)
                else:u,v=native_exp(x),native_exp(-x)
                z=(u-v)/(u+v) if op=='tanh' else ((u-v) if op=='sinh' else (u+v))/2
            elif op=='tan' and not complex_mode:
                sn,cs=native_sin_cos(x);z=sn/cs
            elif not complex_mode:
                z={'sqrt':lambda t:t.sqrt(),'sin':native_sin,'cos':native_cos,'exp':native_exp,'log':native_log}[op](x)
            else:
                a,b=x.re,x.im
                if op=='exp':
                    s,c=native_sin_cos(b);t=native_exp(a);z=GaussianBall(c*t,s*t)
                elif op=='log':
                    z=GaussianBall(native_log(x.norm_sq())/2,native_atan2(f[1],f[0],k))
                elif op=='sqrt':
                    if not any(f):z=x
                    else:
                        r=x.norm_sq().sqrt()
                        if f[0]>=0:
                            t=((r+a)/2).sqrt();z=GaussianBall(t,b/(t*2))
                        else:
                            t=((r-a)/2).sqrt()
                            if f[1]<0:t=-t
                            z=GaussianBall(b/(t*2),t)
                elif op in ('sin','cos','tan'):
                    s,c=native_sin_cos(a);u=native_exp(b);v=native_exp(-b)
                    ch,sh=(u+v)/2,(u-v)/2
                    sn,cs=GaussianBall(s*ch,c*sh),GaussianBall(c*ch,-s*sh)
                    z=sn/cs if op=='tan' else sn if op=='sin' else cs
                else:raise ValueError('Unknown complex operation')
            parts=[z.re,z.im] if complex_mode else [z]
            if all(t.hi-t.lo<=pow3(k)//10**places for t in parts):
                return dict(trits=k,places=places,bounds=[_decimal43(t,places) for t in parts])
        except ZeroDivisionError:
            if not any(f[len(f)//2:]):raise
    raise ValueError('Precision unresolved')

def _dispatch43(op,raw):
    if op=='vecmul':
        a,b=[list(map(int,p.split())) for p in raw.split('|')]
        _need42(a and b)
        return dict(coefficients=_integer_convolution(a,b,len(a)+len(b)-1,'auto'))
    p,f,*args=raw.split()
    return precision43(f,args,int(p),op=='complexball')

LAB42.update(realball='120 log 2',complexball='120 sqrt 3 4',vecmul='1 -2 3 | 2 1')

def disk_product(left,right,folder,width=1024,stop=None):
    """Disk-backed nonnegative integer multiplication. One file per carry diagonal."""
    import fcntl
    _need42(1<=width<=2000 and (stop is None or stop>0))
    root=_Path43(folder)
    root.mkdir(parents=True,exist_ok=True)
    def identify(f):
        h=hashlib.sha256();n=0
        while chunk:=f.read(65536):
            _need42(chunk.isdigit(),'Expected unsigned ASCII decimal digits only')
            h.update(chunk);n+=len(chunk)
        _need42(n)
        return n,h.hexdigest()
    def limb(f,n,i):
        end=n-width*i;start=max(0,end-width)
        f.seek(start);return int(f.read(end-start))
    with open(left,'rb') as a,open(right,'rb') as b,open(root/'lock','a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        A,B=identify(a),identify(b)
        key=_hash42(['decimal-v1',width,A,B])
        meta=root/'identity'
        if meta.exists():_need42(meta.read_text()==key,'Input or width changed. Use a fresh job directory.')
        else:
            _need42(all(p.name=='lock' for p in root.iterdir()),'Use a dedicated directory')
            job_atomic(meta,key.encode())
        m,n=((v[0]+width-1)//width for v in (A,B))
        base=10**width;carry=done=used=0;prev=key
        def block(i):return root/f'{i}.json'
        for k in range(m+n):
            path=block(k)
            if path.exists():
                try:
                    rec=json.loads(path.read_bytes())
                    payload=rec['data']
                    if payload[:2]==[prev,k] and _hash42(payload)==rec['sha256']:
                        carry=int(payload[2],16);prev=rec['sha256'];used+=1;continue
                except (KeyError,TypeError,ValueError,IndexError):pass
            for i in range(max(0,k-n+1),min(m,k+1)):
                carry+=limb(a,A[0],i)*limb(b,B[0],k-i)
            carry,r=divmod(carry,base)
            payload=[prev,k,hex(carry),str(r).zfill(width)];prev=_hash42(payload)
            job_atomic(path,json.dumps(dict(data=payload,sha256=prev)).encode())
            done+=1
            if stop==done and k+1<m+n:return dict(status='paused',completed=k+1,reused=used)
        _need42(not carry)
        a.seek(0);b.seek(0)
        _need42(A==identify(a) and B==identify(b),'Input changed during job')
        dest=root/'product.txt';digest=hashlib.sha256();length=0
        with tempfile.NamedTemporaryFile(dir=root,delete=False) as out:
            for i in reversed(range(m+n)):
                data=json.loads(block(i).read_bytes())['data']
                _need42(_hash42(data)==prev);prev=data[0]
                v=data[3].encode()
                if not length:v=v.lstrip(b'0')
                if not i and not length and not v:v=b'0'
                digest.update(v);out.write(v);length+=len(v)
            _need42(prev==key);out.flush();_os43.fsync(out.fileno())
        _os43.replace(out.name,dest)
        return dict(status='complete',digits=length,reused=used,computed=done,path=str(dest),sha256=digest.hexdigest())

def _diskcli43(args):
    p=argparse.ArgumentParser()
    for k in ('left','right','folder'):p.add_argument(k)
    p.add_argument('--width',type=int,default=1024);p.add_argument('--stop',type=int)
    print(json.dumps(disk_product(**vars(p.parse_args(args)))))
    return 0

def _decimal43(t,p):
    # Decimal(int) converts exactly without changing Python's global string limits.
    from decimal import Decimal
    d=pow3(t.scale);v=10**p
    def fmt(i):
        z=str(Decimal(abs(i))).zfill(p+1)
        return ('-' if i<0 else '')+z[:-p]+'.'+z[-p:]
    return fmt(t.lo*v//d),fmt(-((-t.hi*v)//d))

@_cache42(None)
def _ntt43(path):
    import ctypes as c
    args=_vector43(path).argtypes
    f=c.CDLL(path).sam_ntt
    f.argtypes=args;f.restype=c.c_int
    return f

def _transform43(a,b,path):
    import ctypes as c
    m,n=len(a),len(b)
    z=(c.c_int64*(m+n-1))()
    if _ntt43(path)((c.c_int32*m)(*a),m,(c.c_int32*n)(*b),n,z):
        raise ArithmeticError('Transform size or allocation failed')
    return z

def large_product(a,b,method='auto'):
    """Exact signed Python integers. Native transform on base-65536 digits."""
    _need42(type(a)==type(b)==int and method in ('auto','ntt','python'))
    path=_os43.getenv('SAM_VECTOR43')
    m,n=((abs(x).bit_length()+7)//8 for x in (a,b))
    if not m or not n:return 0
    if method=='python' or method=='auto' and (not path or min(m,n)<131072 or max(m,n)>2*min(m,n) or m+n-1>2**21):
        return a*b
    _need42(path and m+n-1<=2**21,'Select compiled library and at most 2^21 convolution slots')
    import ctypes as c
    _vector43(path)
    f=c.CDLL(path).sam_product
    f.argtypes=[c.c_char_p,c.c_size_t,c.c_char_p,c.c_size_t,c.POINTER(c.c_ubyte)]
    out=(c.c_ubyte*(m+n))()
    if f(abs(a).to_bytes(m,'little'),m,abs(b).to_bytes(n,'little'),n,out):raise ArithmeticError('Product allocation failed')
    t=int.from_bytes(out,'little')
    return -t if (a<0)!=(b<0) else t

def _fold43(jobs,backend,cache,stats):
    """Keep merged subtrees on disk, keyed by the exact input block digests."""
    g=acc_lib() if backend=='gmp' else None
    def join(l,r):
        p,q,t=l;P,Q,T=r
        if g:return job_join(l,r)
        return large_product(p,P),large_product(q,Q),large_product(t,Q)+large_product(p,T)
    def fold(i,j):
        if j-i==1:
            v=job_load(jobs[i])
            if v is None:raise ValueError('Damaged leaf')
            return tuple(map(g.mpz,v)) if g else v
        k=(i+j)//2
        if cache:
            path=jobs[(i+j-1)%len(jobs)][0].parent/f'merge-{i}-{j}.json'
            key=job_sha(''.join(stats['leaves'][i:j]).encode())
            v=job_load((path,key,j))
            if v is not None:
                stats['reused']+=1
                return tuple(map(g.mpz,v)) if g else v
        v=join(fold(i,k),fold(k,j))
        if cache:
            data=json.dumps([key,j,*map(hex,v)]).encode()
            job_atomic(path,data+b'\n'+job_sha(data).encode())
            stats['written']+=1
        return v
    return fold(0,len(jobs))

def _finish43(jobs,terms,n,backend,cache):
    stats=dict(reused=0,written=0,leaves=[job_sha(j[0].read_bytes()) for j in jobs])
    v=_fold43(jobs,backend,cache,stats)
    w=job_join(v,job_split(terms,terms+1))
    g=acc_lib() if backend=='gmp' else None
    scale=(g.mpz(10) if g else 10)**(n+24)
    root=(g.isqrt if g else math.isqrt)(10005*scale*scale)
    # One quotient; bound the other three roundings by cross multiplication.
    def mul(a,b):return a*b if g else large_product(a,b)
    unit=10**24
    guess=(mul(root*853760,v[1])+v[2]*unit)//(2*v[2]*unit)
    for _,q,t in (v,w):
        residue=mul(root*426880,q)-mul(guess,t*unit)
        if not -t*unit<=2*residue or 2*(residue+426880*q)>=t*unit:
            raise ArithmeticError('Unresolved rounding')
    from decimal import Decimal
    return (str(guess) if g else str(Decimal(guess))),stats

def _work43(job):
    path,a,b=job
    g=acc_lib()
    def split(i,j):
        if j-i<=24:return tuple(map(g.mpz,job_split(i,j)))
        k=(i+j)//2
        return job_join(split(i,k),split(k,j))
    data=json.dumps([a,b,*map(hex,split(a,b))]).encode()
    job_atomic(path,data+b'\n'+job_sha(data).encode())

EXPERIMENTS = {**LAB42, **OBS_EXAMPLES, **sci_EXAMPLES, **acc_EXAMPLES}

def experiment(line, digits=50):
    """Evaluate a literal science command. Optional GMP operations are explicit."""
    if not isinstance(line, str) or not line.strip() or len(line)>700 or not 1<=digits<=10000:
        raise ValueError("Use one command up to 700 characters and 1–10000 digits.")
    op, *args = line.split()
    if op not in EXPERIMENTS:
        raise ValueError("Unknown experiment. See --experiments.")
    if op in LAB42:return _run42(op," ".join(args))
    if op in OBS_EXAMPLES:return json.loads(json.dumps(_obs_run(op," ".join(args)),default=str))
    return (acc_run if op in acc_EXAMPLES else sci_run)(op, " ".join(args), digits)

def experiment_receipt(line, digits=50):
    record = dict(engine=__version__, command=line, digits=digits,
                  backend="gmpy2" if line.split()[:1] and line.split()[0] in acc_EXAMPLES else "SAMcalc",
                  result=experiment(line,digits))
    data=json.dumps(record,sort_keys=True,separators=(",",":"),allow_nan=False)
    return dict(record=json.loads(data), sha256=hashlib.sha256(data.encode()).hexdigest())

def replay_experiment(receipt):
    r=receipt["record"]
    return experiment_receipt(r["command"], r["digits"]) == receipt

def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    if args[:1]==["disk-mul"]:return _diskcli43(args[1:])
    if args[:1] in (["--bundle"],["--verify-bundle"]):return _bundle_cli42(args)
    if args[:1]==["pi-job"]:
        return job_main(args[1:])
    if args[:1]==["--experiments"]:
        print(json.dumps(EXPERIMENTS,indent=2))
        return 0
    if args[:1] in (["--experiment"],["--replay-experiment"]):
        parser=argparse.ArgumentParser()
        group=parser.add_mutually_exclusive_group(required=True)
        group.add_argument("--experiment")
        group.add_argument("--replay-experiment",type=Path)
        parser.add_argument("--digits",type=int,default=50)
        a=parser.parse_args(args)
        try:
            if a.experiment is not None:
                print(json.dumps(experiment_receipt(a.experiment,a.digits),sort_keys=True))
            elif replay_experiment(json.loads(a.replay_experiment.read_text())):
                print("Receipt reproduced.")
            else:
                parser.error("Receipt mismatch")
        except (ValueError,KeyError,IndexError,TypeError,OSError,ArithmeticError) as err:
            parser.error(str(err))
        return 0
    return _legacy_main(args)

if __name__ == "__main__":
    raise SystemExit(main())
