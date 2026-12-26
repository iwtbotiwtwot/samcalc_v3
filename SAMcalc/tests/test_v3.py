"""Independent exact checks of the v3 arithmetic and CLI."""
from fractions import Fraction as Q
import itertools
import json
import random
import subprocess
import sys
import unittest
import samcalc_v3_0 as sc

B, S, M = sc.TernaryBall, sc.ScaledTernaryBall, sc.BallMatrix


class Scale(unittest.TestCase):
    def test_random_signed(self):
        rng = random.Random(103)
        for _ in range(300):
            a,b = [Q(rng.randrange(-100,101) or 1, rng.randrange(1,100))*Q(10)**rng.randint(-320,320)
                   for i in range(2)]
            x,y = S.from_fraction(a,80), S.from_fraction(b,64)
            for z,answer in [(x+y,a+b),(x-y,a-b),(x*y,a*b),(x/y,a/b),(x**-3,a**-3)]:
                l,h = z.to_fraction_bounds()
                self.assertLessEqual(l,answer)
                self.assertGreaterEqual(h,answer)
                self.assertTrue(z.to_ball(90).contains_fraction(answer))
            l,h = abs(x).sqrt().to_fraction_bounds()
            self.assertLessEqual(l*l,abs(a))
            self.assertGreaterEqual(h*h,abs(a))

    def test_extreme_exponents(self):
        a = S(B.from_int(1),10**50)
        self.assertEqual((a/a).to_fraction_bounds(),(1,1))
        for x in (a+1,a-1):
            self.assertTrue(x.m.contains_fraction(Q(1)))
        with self.assertRaises(OverflowError):
            a.to_fraction_bounds()
        k,z = sc.evaluate("exp(-1e50)")
        low,high,p = z.scientific(18)
        self.assertEqual(p,-43429448190325182765112891891660508229439700580367)
        self.assertTrue(z.log().contains_fraction(Q(-10**50)))

    def test_log_mul(self):
        a,b = [sc.LogTernaryBall.from_scaled(S.from_fraction(x)) for x in (-7,13)]
        for t,q in [(a*b,-91),(a/b,Q(-7,13)),(a**2,49)]:
            l,h = t.scaled().to_fraction_bounds()
            self.assertLessEqual(l,q)
            self.assertGreaterEqual(h,q)

    def test_cancellation(self):
        k,u = sc.evaluate("(1 + 1e-120) - 1",28)
        self.assertGreater(k,64)
        l,h = u.to_fraction_bounds()
        self.assertLessEqual(l,Q(1,10**120))
        self.assertGreaterEqual(h,Q(1,10**120))
        self.assertLessEqual((h-l)*10**28,l)
        with self.assertRaises(ArithmeticError):
            sc.evaluate("(1 + 1e-120) - 1",28,64)

    def test_stable_functions(self):
        for name in ('log1p','expm1','sin'):
            _,x = sc.evaluate(name+'(1e-90)',30)
            a,b = x.to_fraction_bounds()
            t = Q(1,10**90)
            self.assertTrue(a <= t+t*t and b >= t-t*t)
        self.assertLess(sc.evaluate("cosm1(1e-40)")[1].m.hi,0)
        n = 10**40
        d = sc.sqrt_difference(B.from_int(n*n+1,140),B.from_int(n*n,140))
        l,h = d.to_fraction_bounds()
        self.assertTrue((l+n)**2<=n*n+1<=(h+n)**2)

    def test_absolute_zero(self):
        k,v = sc.evaluate("sin(pi)",30,absolute=True)
        self.assertTrue(v.contains_zero())
        self.assertLessEqual(v.width_ulps()*10**30,3**k)

    def test_syntax(self):
        for arg in ("__import__('sys')","open(1)","pi.__class__","True","2**pi","[1][0]","1+("):
            with self.assertRaises((ValueError,SyntaxError)):
                sc.evaluate(arg)
        self.assertEqual(sc.evaluate("log(1)")[1].m.lo,0)
        with self.assertRaises(TypeError):
            S.from_fraction(0.1)


class Bulk(unittest.TestCase):
    def test_signed_products(self):
        rng = random.Random(104)
        for n,m in [(1,5),(19,37),(64,23),(100,151)]:
            def interval(k):
                lo = rng.randint(-2000,2000)
                return B(lo,lo+rng.randrange(7),k)
            a,b = [interval(8) for _ in range(n)],[interval(11) for _ in range(m)]
            out = sc.convolve(a,b,method='packed')
            self.assertEqual(out,sc.convolve(a,b,method='direct'))
            for j,box in enumerate(out):
                low = high = 0
                for i in range(max(0,j-m+1),min(n,j+1)):
                    p = [u*v for u in (a[i].lo,a[i].hi) for v in (b[j-i].lo,b[j-i].hi)]
                    low += min(p)
                    high += max(p)
                self.assertTrue(box.lo*3**8<=low<=high<=box.hi*3**8)
            self.assertEqual(sc.convolve(a,b,terms=3),out[:3])

    def test_compact(self):
        v = [B.from_fraction(i,3**40,320) for i in range(-8,8)]
        self.assertEqual(sc.compact_scale(v)[0].scale,40)
        self.assertEqual(sc.compact_scale([B.from_int(0)])[0].scale,0)
        self.assertEqual(sc.balanced_dot_product(v,v),sc.convolve(v,v[::-1])[15])

    def test_structured_products(self):
        t = [B.from_int(i) for i in (1,2,3,4,5)]
        x = t[:3]
        vals = lambda v:[i.to_fraction_bounds()[0] for i in v]
        self.assertEqual(vals(sc.hankel_matvec(t,x)),[14,20,26])
        self.assertEqual(vals(sc.toeplitz_matvec(t[:2],t[:3],x)),[14,10])
        self.assertEqual(vals(sc.circulant_matvec(x,x)),[13,13,10])
        self.assertEqual(sc.balanced_polynomial(t,B.from_int(2)), B.from_int(129))
        self.assertEqual(sc.balanced_series(x),B.from_int(6))

    def test_walk(self):
        rng = random.Random(104)
        for m in (1,3,9,27,81,243):
            for _ in range(40):
                steps = [tuple(rng.randrange(m) for _ in range(3)) for j in range(rng.randrange(30))]
                v = sc.exact_walk(m,steps)
                self.assertEqual(sum(x.lo for x in v),3**v[0].scale)
                self.assertTrue(all(x.lo==x.hi for x in v))
        with self.assertRaises(ValueError):
            sc.walk_scale(6,[])


class Scientific(unittest.TestCase):
    def test_eigenvalue(self):
        rng = random.Random(104)
        for k in (2,5,16):
            for _ in range(25):
                a,b,c = [Q(rng.randrange(-50,51),7) for i in range(3)]
                r=M.from_fractions([[a,b],[b,c]],k).lambda_min_bound()
                l,h=r['lambda_min_lb_fraction'],r['lambda_min_ub_fraction']
                self.assertTrue(l<=min(a,c) and (a-l)*(c-l)>=b*b)
                self.assertTrue(h>=min(a,c) or (a-h)*(c-h)<=b*b)
                self.assertLessEqual(Q(r['lambda_min_certified_lb']),l)
                self.assertGreaterEqual(Q(r['lambda_min_upper_bracket']),h)
        self.assertFalse(M.from_fractions([[1,1],[1,1]]).lambda_min_bound()['certified_pd'])
        with self.assertRaises(ValueError):
            M.from_fractions([[1,2],[0,1]]).lambda_min_bound()

    def test_interval_residual(self):
        a = M.from_fractions([[Q(1,2),1],[2,1]],20)
        r=a.solve_verified([1,3])
        for x,q in zip(r['solution'],[Q(4,3),Q(1,3)]):
            self.assertTrue(x.contains_fraction(q))
        r=a.solve_verified([1,3],[1,0])
        self.assertGreaterEqual(r['candidate_error_bound'],Q(1,3))
        with self.assertRaises(ArithmeticError):
            M([[B(-1,2,2)]]).solve_verified([1])

    def test_roots(self):
        r=sc.find_root(lambda x:x**3-2,0,2,digits=40,derivative=lambda x:3*x*x)
        l,h=r['root'].to_fraction_bounds()
        self.assertTrue(l**3<=2<=h**3 and r['unique'])
        self.assertLessEqual(h-l,Q(1,10**40))
        with self.assertRaises(ValueError):
            sc.find_root(lambda x:x*x+1,-1,1)
        self.assertTrue(sc.integrate(lambda x:x*x,1,0,32,0).contains_fraction(Q(-1,3)))

    def test_inverse(self):
        grid = [Q(9,10)-Q(i,10**50) for i in range(1,100)]
        rng = random.Random(103)
        pairs = [(x,rng.randint(1,999)) for x in rng.sample(grid,12)]
        y = [sum(w*x**t for x,w in pairs) for t in range(24)]
        self.assertEqual(sc.recover_decays(y,12,grid),sorted(pairs))
        with self.assertRaises(ValueError):
            sc.recover_decays(y+[0],12,grid)

    def test_contraction(self):
        jac = lambda x:[[2*x[0],2*x[1]],[1,-1]]
        f = lambda x:[x[0]**2+x[1]**2-4,x[0]-x[1]]
        result = sc.solve_system(f,jac,[B(3**64,2*3**64,64)]*2)
        self.assertTrue(result['unique'])
        for x in result['solution']:
            lo,hi=x.to_fraction_bounds()
            self.assertTrue(lo**2 <= 2 <= hi**2)
        with self.assertRaises(ArithmeticError):
            sc.solve_system(f,jac,[B(3**64,5*3**64,64)]*2)

    def test_cli(self):
        out = subprocess.check_output([sys.executable,'samcalc_v3.0.py','--calc','sqrt(2)'],text=True)
        self.assertIn('1.41421356',out)
        self.assertEqual(sc.__version__,'3.0.0')
