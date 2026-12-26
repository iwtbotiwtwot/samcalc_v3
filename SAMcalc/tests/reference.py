"""Optional independent check. Requires python-flint. No effect on core dependencies."""
from pathlib import Path
from fractions import Fraction as Q
from random import Random
import hashlib
import json
import sys
import flint
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import samcalc_v3_0 as sc


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    rng=Random(104)
    flint.ctx.prec=1024
    results={}
    for name in ('sqrt','log','exp','sin','cos','log1p','expm1','cosm1'):
        for i in range(125):
            n=rng.randrange(1,100000)
            if name not in ('sqrt','log','log1p') and i%2:
                n=-n
            e=rng.randrange(-90,-10) if i%3==0 else -4
            x=Q(n)*Q(10)**e
            a=flint.arb(flint.fmpq(x.numerator,x.denominator))
            if name=='cosm1':
                ref=-2*(a/2).sin()**2
            else:
                ref=getattr(a,name)()
            k,y=sc.evaluate(f'{name}({n}e{e})',digits=28)
            l,h=y.to_fraction_bounds()
            rl,rh=[Q(str(t.fmpq())) for t in (ref.lower(),ref.upper())]
            assert l<=rl<=rh<=h,(name,x,k)
        results[name]=125
    print(json.dumps(dict(cases=results,seed=104,arb_bits=1024,flint=flint.__version__,
                          engine_sha256=hashlib.sha256(Path(sc.__file__).read_bytes()).hexdigest()),indent=2))


if __name__ == "__main__":
    main()
