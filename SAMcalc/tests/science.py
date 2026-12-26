"""Additional reference computations for samcalc 3.0. Standard library only."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb
import random
import hashlib
import itertools
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import samcalc_v3_0 as sc


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    summary = {"engine_sha256":hashlib.sha256(Path(sc.__file__).read_bytes()).hexdigest()}
    count = 0
    for m,n in [(3,5),(9,3),(27,2)]:
        choices = [(0,i,j) for i in range(m) for j in range(i,m)]
        for rows in itertools.combinations_with_replacement(choices,n):
            result = sc.exact_walk(m,rows)
            assert sum(x.lo for x in result)==3**result[0].scale
            count += 1
    summary["exact_walk_schedules"] = count
    rng = random.Random(104)
    for m in [9,27,81,243]:
        for _ in range(60):
            steps=[]
            for j in range(100):
                b=3**rng.randrange(len(sc.int_to_trits(m)))
                steps.append((0,b*rng.randrange(m),b*rng.randrange(m)))
            sc.exact_walk(m,steps)
    summary["seed_104_random_walks"] = 240
    n=12
    H = [[Q(1,i+j+1) for j in range(n)] for i in range(n)]
    values = [Q(rng.randrange(1,40)) for i in range(n)]
    b = [sum(x*y for x,y in zip(row,values)) for row in H]
    r = sc.BallMatrix.from_fractions(H,128).solve_verified(b)
    assert all(x.contains_fraction(y) for x,y in zip(r['solution'],values))
    assert max(x.width_ulps() for x in r['solution'])*10**36 <= 3**128
    summary["H12_128trits"] = "all 12 components enclosed, widths <= 1e-36"
    # A high index Fibonacci number from the irrational expression, checked
    # against an independent integer recurrence.
    n = 10000
    k=4560
    s = sc.TernaryBall.from_int(5,k).sqrt()
    l,h = ((((1+s)/2)**n)/s).to_fraction_bounds()
    x,y = 0,1
    for i in range(n):
        x,y = y,x+y
    assert x-Q(1,2)<l<=h<x+Q(1,2)
    summary["F10000"] = {"integer_digits":len(str(x)), "last_six":x%10**6}
    # Unbounded ternary random walk. Polynomial coefficients are probabilities.
    p = [sc.TernaryBall.from_fraction(1,3,512)]*3
    for _ in range(9):
        p = sc.polynomial_square(p)
    assert len(p)==1025 and all(t.lo==t.hi for t in p) and sum(x.lo for x in p)==3**512
    assert p[512].lo==sum(comb(512,2*j)*comb(2*j,j) for j in range(257))
    summary["trinomial_walk"] = "512 steps, 1025 exact masses, independent central count"
    print(json.dumps(summary,indent=2))


if __name__ == "__main__":
    main()
