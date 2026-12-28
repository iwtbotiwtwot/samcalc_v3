#!/usr/bin/env python3
"""
Revision 6 Translated-Gaussian Kernel K_{tau, d}(v) on samcalc (Zero-Float Core)
================================================================================
Pure-native implementation of Section 15.1, Section 17.2/17.7, and Appendix H.2
of SAM-Native Arithmetic and the Riemann Hypothesis (Revision 6):

    U_tau(s)   = ((s - 1) * (1 - 2^{1-s}) * (1 - 3^{1-s}) / 100) * exp(tau * (s - 1/2)^2)
    K_{tau,d}(v) = (1 / (2*pi*i)) * int_{(1/2)} U_tau(s)^d * e^{(s-1/2)v} ds
                 = 100^{-d} (d_v - 1/2)^d (I - sqrt(2) T_{log 2})^d (I - sqrt(3) T_{log 3})^d g_{tau*d}(v)

Uses the exact O(d) three-term shifted Hermite recurrence:
    (d_x - 1/2)^d g_nu(x) = R_d(x + nu) * g_nu(x),
    R_0(u) = 1,  R_1(u) = -u/(2*nu),  R_{m+1}(u) = (-u/(2*nu))*R_m(u) - (m/(2*nu))*R_{m-1}(u).

Zero IEEE-754 floats occur anywhere in this module.
"""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple

if __package__:
    from . import samcalc_v3_2 as sc
else:
    import samcalc_v3_2 as sc


class NativeGaussianKernel:
    """
    Precomputed pure-native evaluator for K_{tau, d}(v) over TernaryBall (zero floats).
    Caches binomial shift tables, log(2), log(3), sqrt(2), sqrt(3), and (4*pi*nu)^{-1/2}.
    """

    def __init__(self, tau: Fraction, d: int, scale: int = 80) -> None:
        if d < 1:
            raise ValueError("Order d must be >= 1")
        if tau <= 0:
            raise ValueError("tau must be > 0")
        self.tau = tau
        self.d = d
        self.scale = scale
        # Internal working scale with guard trits for binomial cancellation
        # At order d, cancellation can reach ~ (2.42 * 2.74)^d ~ 6.6^d ~ 3^{1.72*d}
        self.ws = scale + max(16, 3 * d + 12)

        ws = self.ws
        self.nu_frac = tau * d
        self.nu = sc.TernaryBall.from_fraction(self.nu_frac, 1, ws)
        self.two_nu = 2 * self.nu
        self.four_nu = 4 * self.nu
        self.inv_two_nu = sc.TernaryBall.from_int(1, ws) / self.two_nu

        self.ln2 = sc.native_ln2(ws)
        self.ln3 = sc.native_log(sc.TernaryBall.from_int(3, ws))
        self.sqrt2 = sc.TernaryBall.from_int(2, ws).sqrt()
        self.sqrt3 = sc.TernaryBall.from_int(3, ws).sqrt()
        self.pi = sc.native_pi(ws)

        # Prefactor: 100^{-d} * (4 * pi * nu)^{-1/2}
        self.norm_prefactor = (
            sc.TernaryBall.from_int(1, ws) / (self.four_nu * self.pi).sqrt()
        ) / (100 ** d)

        # Precompute 1D shift lists for (I - sqrt(2) T_{ln 2})^d and (I - sqrt(3) T_{ln 3})^d
        self._shifts_2: List[Tuple[sc.TernaryBall, sc.TernaryBall]] = []
        self._shifts_3: List[Tuple[sc.TernaryBall, sc.TernaryBall]] = []
        one = sc.TernaryBall.from_int(1, ws)
        for a in range(d + 1):
            binom = math.comb(d, a)
            sgn = -1 if (a % 2 == 1) else 1
            pow_int = 1 << (a // 2)
            coeff = (self.sqrt2 if (a % 2 == 1) else one) * (sgn * binom * pow_int)
            self._shifts_2.append((self.ln2 * a, coeff))
        for b in range(d + 1):
            binom = math.comb(d, b)
            sgn = -1 if (b % 2 == 1) else 1
            pow_int = 3 ** (b // 2)
            coeff = (self.sqrt3 if (b % 2 == 1) else one) * (sgn * binom * pow_int)
            self._shifts_3.append((self.ln3 * b, coeff))

        # Combine into (d+1)^2 (shift, weight) pairs
        self.shifts: List[Tuple[sc.TernaryBall, sc.TernaryBall]] = []
        for h2, c2 in self._shifts_2:
            for h3, c3 in self._shifts_3:
                self.shifts.append((h2 + h3, c2 * c3))

    def _shifted_hermite_poly(self, x: sc.TernaryBall) -> sc.TernaryBall:
        """
        Evaluate R_d(x + nu) via the exact O(d) three-term recurrence:
            R_0(u) = 1, R_1(u) = -u/(2*nu),
            R_{m+1}(u) = (-u/(2*nu))*R_m(u) - (m/(2*nu))*R_{m-1}(u).
        """
        u = x + self.nu
        neg_u_over_2nu = -(u * self.inv_two_nu)
        r_prev = sc.TernaryBall.from_int(1, self.ws)
        r_curr = neg_u_over_2nu
        if self.d == 1:
            return r_curr
        for m in range(1, self.d):
            r_next = neg_u_over_2nu * r_curr - (self.inv_two_nu * m) * r_prev
            r_prev, r_curr = r_curr, r_next
        return r_curr

    def eval_ball(self, v: sc.TernaryBall) -> sc.TernaryBall:
        """Certified evaluation of K_{tau, d}(v) strictly in TernaryBall arithmetic."""
        vw = v.rescale(self.ws)
        total = sc.TernaryBall.from_int(0, self.ws)
        for h, coeff in self.shifts:
            x = vw - h
            # Gaussian factor exp(-x^2 / (4*nu))
            expo = -(x * x) / self.four_nu
            # Fast skip if exp(expo) is astronomically below 3^{-ws-10}
            # 3^{-ws} ~ exp(-1.0986 * ws); if expo.hi < -1.2*(ws + 10), negligible
            # Use exact integer check: expo.hi * 10 < -12 * (ws + 10) * 3^ws
            if expo.hi * 10 < -12 * (self.ws + 10) * sc.pow3(self.ws):
                continue
            g_val = sc.native_exp(expo)
            r_val = self._shifted_hermite_poly(x)
            total = total + coeff * r_val * g_val
        return (total * self.norm_prefactor).rescale(self.scale)

    def eval_fraction(self, v: Fraction) -> sc.TernaryBall:
        return self.eval_ball(sc.TernaryBall.from_fraction(v, 1, self.ws))

    def eval_fourier_native(
        self,
        v: Fraction,
        y_max: int = 12,
        n_steps: int = 120,
    ) -> sc.TernaryBall:
        """
        Independent pure-native trapezoidal Fourier integration over GaussianBall (zero floats):
            K_{tau, d}(v) = (1 / pi) * int_0^{y_max} Re( U_tau(1/2 + iy)^d * e^{i y v} ) dy.
        """
        ws = self.scale + 14
        dy = sc.TernaryBall.from_fraction(y_max, n_steps, ws)
        vw = sc.TernaryBall.from_fraction(v, 1, ws)
        ln2 = sc.native_ln2(ws)
        ln3 = sc.native_log(sc.TernaryBall.from_int(3, ws))
        sqrt2 = sc.TernaryBall.from_int(2, ws).sqrt()
        sqrt3 = sc.TernaryBall.from_int(3, ws).sqrt()
        tau_b = sc.TernaryBall.from_fraction(self.tau, 1, ws)
        half = sc.TernaryBall.from_fraction(1, 2, ws)
        one = sc.TernaryBall.from_int(1, ws)
        zero = sc.TernaryBall.from_int(0, ws)

        def integrand_re(y: sc.TernaryBall) -> sc.TernaryBall:
            # s = 1/2 + i*y => s - 1 = -1/2 + i*y, 1 - s = 1/2 - i*y
            s_minus_1 = sc.GaussianBall(-half, y)
            # 2^{1-s} = sqrt(2) * (cos(y ln 2) - i sin(y ln 2))
            s2, c2 = sc.native_sin_cos(y * ln2)
            fac2 = sc.GaussianBall(one - sqrt2 * c2, sqrt2 * s2)
            s3, c3 = sc.native_sin_cos(y * ln3)
            fac3 = sc.GaussianBall(one - sqrt3 * c3, sqrt3 * s3)
            # exp(tau * (i*y)^2) = exp(-tau * y^2)
            gauss = sc.native_exp(-(tau_b * y * y))
            U = (s_minus_1 * fac2 * fac3) * (gauss / 100)
            # Power U^d
            Ud = sc.GaussianBall(one, zero)
            base = U
            e = self.d
            while e > 0:
                if e & 1:
                    Ud = Ud * base
                e >>= 1
                if e > 0:
                    base = base * base
            sv, cv = sc.native_sin_cos(y * vw)
            rot = sc.GaussianBall(cv, sv)
            return (Ud * rot).re

        # Trapezoidal rule on [0, y_max] (even integrand in y => 1/pi * int_0^inf)
        acc = integrand_re(zero) / 2
        for j in range(1, n_steps):
            acc = acc + integrand_re(dy * j)
        acc = acc + integrand_re(dy * n_steps) / 2
        return ((acc * dy) / sc.native_pi(ws)).rescale(self.scale)


def prime_power_reading_native(
    kernel: NativeGaussianKernel,
    t: Fraction,
    N: int,
) -> sc.TernaryBall:
    """
    Section 15.1 finite prime-power reading strictly in TernaryBall (zero floats):
        Z_{tau, d}(t) = - sum_{2 <= n <= N} (Lambda(n) / sqrt(n)) * K_{tau, d}(t - log n).
    """
    ws = kernel.scale + 10
    tw = sc.TernaryBall.from_fraction(t, 1, ws)
    primes = sc.sieve_primes(N)
    total = sc.TernaryBall.from_int(0, ws)
    for p in primes:
        ln_p = sc.native_log(sc.TernaryBall.from_int(p, ws))
        pk = p
        k = 1
        while pk <= N:
            sqrt_pk = sc.TernaryBall.from_int(pk, ws).sqrt()
            arg = tw - ln_p * k
            kval = kernel.eval_ball(arg).rescale(ws)
            total = total - (ln_p / sqrt_pk) * kval
            pk *= p
            k += 1
    return total.rescale(kernel.scale)


def squarefree_cofactor_reading_native(
    kernel: NativeGaussianKernel,
    T: Fraction,
    ell: int,
    m_min_excl: int,
    m_max_incl: int,
    y_rough: int,
) -> Tuple[sc.TernaryBall, sc.TernaryBall, int]:
    """
    Section 17.2 / 17.7 single cofactor reading B_ell and its diagonal sum_{m} |x_m|^2
    strictly in TernaryBall (zero floats):
        x_m = (mu(m) * log(ell) / sqrt(m * ell)) * K_{tau, d}(T - log(m * ell))
    for squarefree m in (m_min_excl, m_max_incl] with no prime divisor <= y_rough.
    Returns (B_ell, diag_sum_sq, terms_count).
    """
    ws = kernel.scale + 10
    Tw = sc.TernaryBall.from_fraction(T, 1, ws)
    mu, _ = sc.sieve_mobius_omega(m_max_incl)
    small_primes = sc.sieve_primes(y_rough)
    P_y = 1
    for p in small_primes:
        P_y *= p

    ln_ell = sc.native_log(sc.TernaryBall.from_int(ell, ws))
    sqrt_ell = sc.TernaryBall.from_int(ell, ws).sqrt()
    pref = ln_ell / sqrt_ell

    B_sum = sc.TernaryBall.from_int(0, ws)
    diag_sq = sc.TernaryBall.from_int(0, ws)
    count = 0
    for m in range(m_min_excl + 1, m_max_incl + 1):
        if mu[m] == 0:
            continue
        if math.gcd(m, P_y) != 1:
            continue
        m_ball = sc.TernaryBall.from_int(m, ws)
        ln_m = sc.native_log(m_ball)
        sqrt_m = m_ball.sqrt()
        arg = Tw - ln_ell - ln_m
        kval = kernel.eval_ball(arg).rescale(ws)
        xm = (pref / sqrt_m) * kval * mu[m]
        B_sum = B_sum + xm
        diag_sq = diag_sq + xm * xm
        count += 1
    return B_sum.rescale(kernel.scale), diag_sq.rescale(kernel.scale), count
