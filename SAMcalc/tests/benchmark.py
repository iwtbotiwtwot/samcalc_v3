"""Local v3 measurements. Run from the samcalc3 directory."""
import hashlib
import json
from pathlib import Path
import platform
import random
from statistics import median
import sys
from time import perf_counter_ns
from fractions import Fraction as Q

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import samcalc_v3_0 as sc


def measure(f, repeats=3):
    times = []
    for _ in range(repeats):
        t = perf_counter_ns()
        r = f()
        times.append(perf_counter_ns()-t)
    return r,median(times)


def benchmark():
    report = dict(version=sc.__version__,python=platform.python_version(),
                  engine_sha256=hashlib.sha256(Path(sc.__file__).read_bytes()).hexdigest(),
                  seed=104,repeats=3,convolutions=[])
    rng = random.Random(104)
    for n in (128,512,1024,2048):
        a = [sc.TernaryBall.from_fraction(rng.randrange(-3**40,3**40),3**40,320)
             for _ in range(n)]
        def run(method):
            return sc.polynomial_square(a,terms=n,method=method)
        p,pt = measure(lambda:run('packed'))
        q,qt = measure(lambda:run('direct'))
        assert p == q and all(v.lo == v.hi for v in p)
        # Independent check by direct multiplication on selected coefficients.
        for j in (0,1,n//2,n-1):
            assert p[j].lo * 3**320 == sum(a[i].lo*a[j-i].lo for i in range(j+1))
        report['convolutions'].append(dict(terms=n,compact_scale=sc.compact_scale(a)[0].scale,
              packed_ns=pt,direct_ns=qt,ratio=round(qt/pt,2),same=True))
    report['range']=[]
    for expr in ('exp(-1e50)','sqrt(1e-6000)','(1+1e-120)-1','sin(1e300)'):
        (k,x),ns = measure(lambda:sc.evaluate(expr,28))
        report['range'].append(dict(expression=expr,trits=k,result=x.scientific(28),ns=ns))
    return report


if __name__ == '__main__':
    print(json.dumps(benchmark(),indent=2))
