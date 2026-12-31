"""Subprocess adapter. Write a fixed-decimal file with one integer digit."""
import sys
from pathlib import Path
sys.set_int_max_str_digits(0)
_,tool,op,n,base=sys.argv
n=int(n)
if tool=='Duck':
    sys.path.insert(0,str(Path(base)/'duck_essential/ui'))
    from engine import sc
    if op=='sqrt':
        import large
        try: out=large.compute(2,n)[0]
        finally:
            while large.allocated:large.clear(large.allocated.pop())
    else:
        k=(n+20)*210//100
        x=(sc.native_pi if op=='pi' else sc.native_ln2)(k)
        p=3**k
        def rnd(v):return (2*v*10**n+p)//(2*p)
        assert rnd(x.lo)==rnd(x.hi)
        out=str(rnd(x.lo)).zfill(n+1)
        out=out[0]+'.'+out[1:]
else:
    import gmpy2 as g
    if op=='sqrt':
        x=2*g.mpz(10)**(2*n)
        r=(g.isqrt(4*x)+1)//2
        assert (2*r-1)**2<=4*x<(2*r+1)**2
        out=str(r)
        out=out[0]+'.'+out[1:]
    else:
        with g.context(precision=(n+24)*3322//1000):
            x=g.const_pi() if op=='pi' else g.log(g.mpfr(2))
            out=format(x,'.%df'%n)
Path('out.txt').write_text(out)
