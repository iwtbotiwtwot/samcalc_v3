#!/usr/bin/env python3
"""
Strict zero-float audit and extended verification tests for samcalc.py.
Run with: python3 test_samcalc.py
"""

import ast
import subprocess
import unittest
from fractions import Fraction

import samcalc_v3_0 as sc


class TestZeroFloatPurity(unittest.TestCase):
    """Static AST audit proving samcalc.py contains zero float literals or float calls."""

    def test_no_floats_in_source(self) -> None:
        with open("samcalc_v3_0.py", "r", encoding="utf-8") as f:
            tree = ast.parse(f.read(), filename="samcalc_v3_0.py")

        float_literals = []
        float_calls = []
        disallowed_math = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                float_literals.append((node.lineno, node.value))
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id == "float":
                    float_calls.append(node.lineno)
                if (
                    isinstance(node.func, ast.Attribute)
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id == "math"
                    and node.func.attr not in ("isqrt", "gcd", "lcm", "comb")
                ):
                    disallowed_math.append((node.lineno, node.func.attr))

        self.assertEqual(float_literals, [], f"Float literals found: {float_literals}")
        self.assertEqual(float_calls, [], f"float() calls found: {float_calls}")
        self.assertEqual(disallowed_math, [], f"Float-returning math calls found: {disallowed_math}")


class TestLayer0BallsAndGaussian(unittest.TestCase):
    def test_negative_exp_and_log(self) -> None:
        # exp(-2) * exp(2) contains 1
        em2 = sc.native_exp(sc.TernaryBall.from_int(-2, 48))
        ep2 = sc.native_exp(sc.TernaryBall.from_int(2, 48))
        self.assertTrue((em2 * ep2).contains_fraction(Fraction(1, 1)))
        # log(1/5) + log(5) contains 0
        l_inv5 = sc.native_log(sc.TernaryBall.from_fraction(1, 5, 48))
        l_5 = sc.native_log(sc.TernaryBall.from_int(5, 48))
        self.assertTrue((l_inv5 + l_5).contains_zero())

    def test_trig_all_quadrants(self) -> None:
        pi_b = sc.native_pi(48)
        for q in (-5, -2, -1, 0, 1, 2, 3, 7):
            x = (pi_b * q) / 3
            s, c = sc.native_sin_cos(x)
            self.assertTrue((s * s + c * c).contains_fraction(Fraction(1, 1)))
        # sin(pi/2) contains 1, cos(pi/2) contains 0
        s_hp, c_hp = sc.native_sin_cos(pi_b / 2)
        self.assertTrue(s_hp.contains_fraction(Fraction(1, 1)))
        self.assertTrue(c_hp.contains_zero())

    def test_gaussian_ball_division(self) -> None:
        z1 = sc.GaussianBall.from_ints(1, 2, 40)
        z2 = sc.GaussianBall.from_ints(3, -1, 40)
        q = z1 / z2  # (1+2i)(3+i)/10 = (1+7i)/10
        self.assertTrue(q.re.contains_fraction(Fraction(1, 10)))
        self.assertTrue(q.im.contains_fraction(Fraction(7, 10)))


class TestLayer1ReceiverCensus(unittest.TestCase):
    def test_section4o_isolated_census_3456_starts(self) -> None:
        """Verify Section 4O: 3,456 starting pairs -> 360 active 36-contact cycles, total action 126."""
        orbit67 = sc.OctahedronTile(67).orbit()
        self.assertEqual(len(orbit67), 24)
        regs = [B for B in range(108) if B % 3 != 0]
        self.assertEqual(len(regs), 72)

        active_cycles = 0
        for byte in orbit67:
            tile = sc.OctahedronTile(byte)
            for B in regs:
                for e in (0, 1):
                    # Run 40 steps to reach cycle, then check next 36 steps
                    st = sc.ReceiverState(tile, B, e, k=0)
                    for _ in range(40):
                        st, _, _ = st.step()
                    start_cycle = st
                    tot_a2 = 0
                    for _ in range(36):
                        st, a2, _ = st.step()
                        tot_a2 += a2
                    self.assertEqual(st, start_cycle)
                    if tot_a2 > 0:
                        active_cycles += 1
                        self.assertEqual(tot_a2, 252)  # A_ex = 126 per 36 contacts!
        self.assertEqual(active_cycles, 360)

    def test_section4q_grant_probability(self) -> None:
        acc = sc.ConjugateAccount(6, 0)  # P = 6
        gf = sc.TernaryBall.from_int(1, 48)
        prob = acc.grant_probability(H=1, g_f=gf, scale=48)
        # T = 11*pi/(24*6) = 11*pi/144 ~ 0.23998, sin^2(0.23998) ~ 0.05649
        self.assertTrue(prob.strictly_greater(sc.TernaryBall.from_decimal("0.056", 48)))
        self.assertTrue(prob.strictly_less(sc.TernaryBall.from_decimal("0.057", 48)))


class TestLayer2PrimesExtended(unittest.TestCase):
    def test_partner_switch_eq22_and_X1024_overlap(self) -> None:
        ps = [p for p in sc.sieve_primes(1024) if p >= 5]
        bg_pairs = [(ps[4 + 2 * k], ps[4 + 2 * k + 1]) for k in range(10)]
        f_bg, _ = sc.PairedPrimeEngine(bg_pairs).generate_fP_and_phases(1024)
        U = [0] * 1025
        for n in range(1, 1025):
            U[n] = U[n - 1] + f_bg[n]
        f_old, _ = sc.PairedPrimeEngine([(5, 7), (11, 13)] + bg_pairs).generate_fP_and_phases(1024)
        f_new, _ = sc.PairedPrimeEngine([(5, 11), (7, 13)] + bg_pairs).generate_fP_and_phases(1024)
        V_old = [0] * 1025
        V_new = [0] * 1025
        for n in range(1, 1025):
            V_old[n] = V_old[n - 1] + f_old[n]
            V_new[n] = V_new[n - 1] + f_new[n]
        expected = sc.PairedPrimeEngine.partner_switch_diff(U, 5, 7, 11, 13)
        self.assertEqual([V_old[n] - V_new[n] for n in range(1025)], expected)

        # Verify X = 1024 forward & reverse overlap energies
        eng = sc.PairedPrimeEngine.consecutive(1024)
        fwd = eng.overlap_trace(1024, reverse=False, exact_fraction=False, scale=44)
        rev = eng.overlap_trace(1024, reverse=True, exact_fraction=False, scale=44)
        self.assertEqual(fwd["pairs_used"], 85)
        self.assertEqual(fwd["E_J"].to_decimal_mid(6), "12.698648")
        self.assertEqual(rev["E_J"].to_decimal_mid(6), "12.698648")
        self.assertEqual(fwd["sum_a"].to_decimal_mid(6), "-0.601978")
        self.assertEqual(rev["sum_a"].to_decimal_mid(6), "-0.892439")
        self.assertEqual(fwd["neg_a"], 76)
        self.assertEqual(rev["neg_a"], 80)


class TestCLIAndREPL(unittest.TestCase):
    def test_repl_smoke(self) -> None:
        cmds = "trits -53\nwheel 49\nencode 1 1 -1 0\nstep108 91 1 0\ntile 67 2 1\naccount 6 1\nquit\n"
        res = subprocess.run(["python3", "samcalc_v3_0.py", "--repl"], input=cmds, capture_output=True, text=True, timeout=15)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("h=10", res.stdout)
        self.assertIn("A_4=-53", res.stdout)
        self.assertIn("B'=83", res.stdout)
        self.assertIn("byte 67 -> 134", res.stdout)
        self.assertIn("R_g=13/264", res.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
