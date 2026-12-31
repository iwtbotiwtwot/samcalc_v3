from bench import *
from itertools import permutations
import re
assert __debug__
def checks():
    decisions_data=json.loads(experiments36.four().certify(2).dumps())
    decisions_data[2]=999999
    try:
        assert not sc.PriceCertificate.loads(json.dumps(decisions_data)).verify()
    except (ValueError,TypeError):pass
    else:raise AssertionError('mutation accepted')
    record(group='mutation',invalid_rejected=True)
    for b in [0,1,2,3,4,5,10,1000,10**6,10**100]:
        k=(6*(2*b+1)+4)//5
        assert k-(k+5)//6>=2*b+1 and k-1-(k+4)//6<2*b+1
        B=g.mpz(b)
        start=time.perf_counter_ns()
        for _ in range(10000):v=2*B+2
        ns=(time.perf_counter_ns()-start)/10000
        record(group='formula',n=b,adaptive=equal(int(v),2*b+2),fixed=k,ns=ns)
    cmds=[(k+' '+v).strip() for k,v in lab.EXAMPLES.items()]
    answers={}
    for cmd in cmds:
        a=json.loads(lab.receipt(cmd,24)['result'])
        assert a
        answers[cmd]=a
    assert len(answers)==51
    Path('lab.json').write_text(json.dumps(answers,indent=1))
    Path('gmpy2-api.txt').write_text('\n'.join(sorted(k for k in dir(g) if not k.startswith('_')))+'\n')
    Path('environment.json').write_text(json.dumps(dict(python=sys.version,platform=platform.platform(),
        cpu=next(l for l in Path('/proc/cpuinfo').read_text().splitlines() if l.startswith('model name')).split(':')[-1].strip(),
        threads=os.cpu_count(),gmpy2=g.version(),gmp=g.mp_version(),mpfr=g.mpfr_version(),
        samcalc=sc.__version__,duck=digest(z.read_bytes()),y_binary=digest(yc.read_bytes()),
        y_formulas=sorted(p.name for p in (yc.parent/'Custom Formulas').glob('*.cfg'))),indent=1))
    for _ in range(3):
        with tempfile.TemporaryDirectory() as d:
            t=time.perf_counter_ns()
            r=subprocess.run([sys.executable,z,'ui','--private','--file','sqrt(2) to 1000000 decimal places'],
                cwd=d,env={**os.environ,'HOME':d},capture_output=True,timeout=90)
            ns=time.perf_counter_ns()-t
            if r.returncode:raise ValueError(r.stderr[:200])
            f,=Path(d).rglob('sqrt2-*.txt')
            data=f.read_text().strip().replace('.','')
            x=g.mpz(data)
            assert (2*x-1)**2<=8*g.mpz(10)**2000000<(2*x+1)**2
            record(group='portable',n=1000000,ns=ns,digits=digest(data.encode()))
if __name__=='__main__':checks()
