import json,os,sys,tempfile,zipfile,hashlib,platform,subprocess,random,math,time,resource
from pathlib import Path
from decimal import Decimal as D,localcontext
from statistics import median
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations,product
here=Path(__file__).resolve().parent
deps=Path(os.getenv('BENCH_DEPS',here.parents[2]/'SAMcalc_Benchmark/de6-deps')).resolve()
os.environ['PYTHONPATH']=str(deps/'py')
sys.path.insert(0,os.environ['PYTHONPATH'])
import gmpy2 as g
sys.set_int_max_str_digits(0)
def digest(data):return hashlib.sha256(data).hexdigest()
z=here.parents[1]/'downloads/Duck-Essential-0.6.0.pyz'
assert digest(z.read_bytes())=='00d088a2f97dfad0d8e40729292eb299b5220a940e6d377a6819daee3d9c474b'
tmp=tempfile.TemporaryDirectory()
with zipfile.ZipFile(z) as a:a.extractall(tmp.name)
sys.path.insert(0,str(Path(tmp.name)/'duck_essential/ui'))
from engine import sc
import lab,experiments36
yc=next((deps/'yc').glob('*/y-cruncher'))
def record(**row):
    with open('samples.jsonl','a') as f:print(json.dumps(row,sort_keys=True),file=f)
def reference(op,n):
    if op=='sqrt':
        # Decimal-free floor then choose nearest by comparison with midpoint.
        x=2*10**(2*n)
        a=math.isqrt(x)
        assert a*a<=x<(a+1)**2
        return str(a+int(4*x>(2*a+1)**2))
    with localcontext() as c:
        c.prec=n+45
        if op=='pi':
            s=D(13591409)
            m=1
            for i in range(1,n//14+6):
                m=m*(12*i-10)*(12*i-6)*(12*i-2)//i**3
                s+=D(m*(13591409+545140134*i))/(-640320)**(3*i)
            x=426880*D(10005).sqrt()/s
        else:x=D(2).ln()
        return str(round(x*10**n)).zfill(n+1)
def cold():
    for op in ['pi','log','sqrt']:
        for n in ([100000,300000,1000000] if op=='sqrt' else [100,500,1000,2000]):
            ref=reference(op,n)
            names=['Duck','gmpy2','y-cruncher']
            for r in range(3):
                for tool in names[r:]+names[:r]:
                    with tempfile.TemporaryDirectory() as d:
                        y=tool==names[2]
                        cmd=[yc,'skip-warnings','custom',op+(':2' if op!='pi' else ''),f'-dec:{n+24}','-hex:0','-compress:0','-verify:1','-mode:ram'] if y else [sys.executable,'-B',here/'cold.py',tool,op,str(n),tmp.name]
                        start=time.perf_counter_ns()
                        p=subprocess.Popen(cmd,cwd=d,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
                        _,status,u=os.wait4(p.pid,0)
                        elapsed=time.perf_counter_ns()-start
                        p.returncode=os.waitstatus_to_exitcode(status)
                        f=next(Path(d).glob('* - Dec - *.txt'),None) if y else Path(d)/'out.txt'
                        raw=f.read_text().strip() if f and f.exists() else ''
                        a=raw.replace('.','')
                        if y and len(a)==n+25:a=str(int(a[:n+1])+int(a[n+1]>='5')).zfill(n+1)
                        ok=p.returncode==0 and a==ref
                        record(group='cold',op=op,n=n,tool=tool,r=r,ns=elapsed,rssKiB=u.ru_maxrss,ok=ok,code=p.returncode,raw=digest(raw.encode()),digits=digest(a.encode()),reference=digest(ref.encode()))
                        if not ok:raise ValueError((tool,op,n,p.returncode,raw[:50],ref[:50]))
            print(op,n,flush=True)
if __name__=='__main__' and sys.argv[1]=='cold':cold()

def sample(op,n,funcs,check,count=1,group='warm'):
    for f in funcs.values():check(f())
    for r in range(6):
        for label in list(funcs)[::1 if r%2==0 else -1]:
            f=funcs[label]
            start=time.perf_counter_ns()
            for _ in range(count):v=f()
            elapsed=time.perf_counter_ns()-start
            result=check(v)
            record(group=group,op=op,n=n,tool=label,r=r,ns=elapsed/count,calls=count,
                   ok=True,answer=digest(str(result).encode()))
    print(op,n,flush=True)

def equal(x,y):
    if x!=y:raise ValueError(str((x,y))[:140])
    return x

def packfast(a,b):
    # Separate positive/negative parts for linear-time unpacking.
    w=(2*len(a)*max(map(abs,a))*max(map(abs,b))).bit_length()
    w=(w+7)//8
    def parts(v,s):
        return g.mpz.from_bytes(b''.join(max(0,s*i).to_bytes(w,'little') for i in v),'little')
    p,q=parts(a,1),parts(a,-1)
    x,y=parts(b,1),parts(b,-1)
    k=(len(a)+len(b)-1)*w
    plus=(p*x+q*y).to_bytes(k,'little')
    minus=(p*y+q*x).to_bytes(k,'little')
    return [int.from_bytes(plus[i:i+w],'little')-int.from_bytes(minus[i:i+w],'little') for i in range(0,k,w)]

def warm():
    rng=random.Random(121036)
    for n in (128,1024,4096,16384,65536,262144):
        x=rng.getrandbits(n)|(1<<(n-1))
        y=g.mpz(x)
        def check(v):
            v=int(v)
            assert v*v<=x<(v+1)**2
            return v
        sample('isqrt',n,{'Duck':lambda:sc.isqrt_floor(x),'gmpy2':lambda:g.isqrt(y)},check,max(1,200000//n))
        sample('power',n,{'Duck':lambda:sc.TernaryBall.from_int(3,0)**n,
               'gmpy2':lambda:g.mpz(3)**n},lambda v:equal(v.lo if hasattr(v,'lo') and v.lo==v.hi else int(v),3**n),max(1,50000//n))
    for n in (64,128,256,512,1024,2048):
        a,b=([rng.randint(-1000,1000) for i in range(n)] for j in range(2))
        ref=[sum(a[i]*b[k-i] for i in range(max(0,k+1-n),min(n,k+1))) for k in range(2*n-1)]
        def de():
            aa,bb=([sc.TernaryBall(x,x,0) for x in v] for v in (a,b))
            c=sc.convolve(aa,bb,method='packed')
            assert all(x.lo==x.hi for x in c)
            return [x.lo for x in c]
        sample('poly',n,{'Duck':de,'gmpy2':lambda:packfast(a,b)},lambda v:equal(v,ref))
    for n in (10,30,60,100,300,1000):
        a=10**n
        # Target 50 significant digits in sqrt(a^2+1)-a.
        k=math.ceil((n+65)*math.log(10,3))
        def duck():
            x=sc.sqrt_difference(sc.TernaryBall.from_int(a*a+1,k),sc.TernaryBall.from_int(a*a,k))
            return F(x.lo+x.hi,2*3**k)
        def mp(direct=False):
            with g.context(precision=220):
                x=g.sqrt(g.mpz(a*a+1))
                v=x-a if direct else 1/(x+a)
                return F(*map(int,v.as_integer_ratio()))
        def check(x):
            r=round(x*10**(n+50))
            p=10**(n+50)
            assert (2*a*p+2*r-1)**2 <= 4*p*p*(a*a+1) < (2*a*p+2*r+1)**2
            return r
        sample('radical',n,{'Duck':duck,'gmpy2':mp},check,20)
        record(group='control',op='direct',n=n,tool='gmpy2',zero=mp(True)==0,
               correct=round(mp(True)*10**(n+50))==check(mp()))
if __name__=='__main__' and sys.argv[1]=='warm':warm()

def brute(n):
    hist=[0]*(n+1)
    z=3**n
    bands=[(z//12,z//3),(-z//9,z//9)]
    for w in product((-1,0,1),repeat=n):
        misses=0
        for i in range(n):
            v=0
            for k in range(n):
                j=(i+k)%n
                v=3*v+(-w[j] if j>i else w[j])
            l,h=bands[i%2]
            misses+=not l<=v<=h
        hist[misses]+=1
    return hist

def port(n):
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

def hist():
    for n in [4,6,8,10,16,32,64,128,256,512,1024]:
        ref=port(n)
        if n<=10:equal(brute(n),ref)
        if n<=64:equal(list(sc.BandPlan([(F(1,12),F(1,3)),(F(-1,9),F(1,9))]).counts([0,1]*(n//2))),ref)
        assert len(ref)==n+1 and sum(ref)==3**n and min(ref)>=0
        sample('histogram',n,{'Duck':lambda:list(sc.alternating_counts(n)),'gmpy2':lambda:port(n)},lambda v:equal(v,ref))
        record(group='hist',n=n,counts=ref)
if __name__=='__main__' and sys.argv[1]=='hist':hist()

def exhaustive(b):
    columns=[tuple(u if x==v else x for x in range(4)) for u,v in combinations(range(4),2)]
    @lru_cache(None)
    def wins(left,remaining):
        if sum(a>=0 for a in remaining)<=1:return True
        if not left:return False
        for col in columns:
            if all(wins(left-1,tuple(max(-1,a-(v!=reply)) for a,v in zip(remaining,col))) for reply in range(4)):return True
        return False
    for price in range(4*b+5):
        if wins(price,(b,)*4):return price,wins.cache_info().currsize
    raise AssertionError

def bridge(p):
    import re
    # Match Lean literals to the serialized policy, including unused reply labels.
    src=(here/'Verify.lean').read_text()
    states=list(p.moves)
    pairs=list(combinations(range(4),2))
    assert p.c==1 and p.table.costs==(1,)*6 and p.table.targets==tuple(range(4))
    for key,data in dict(row=p.table.rows,l=[a for a,b in pairs],r=[b for a,b in pairs],
        val=[[s[p.pairs.index((v,u))] for u,v in pairs] for s in states],
        ask=[p.moves[s][0] for s in states],
        step=[[states.index(edges.get(a,next(iter(edges.values())))) for a in range(4)] for j,edges in p.moves.values()],
        start=states.index(p.start)).items():
        code=next(line for line in src.splitlines() if line.startswith('def '+key+' :')).split(':= ')[1]
        equal(json.loads(code.replace('!','')),json.loads(json.dumps(data)))

def decisions():
    def policy():
        return sc.SafetyPolicy.loads(experiments36.four().safety_policy(1).dumps())
    p=policy()
    bridge(p)
    Path('controller.json').write_text(p.dumps())
    for b in [0,1,2,3,4,5,10,1000,10**6,10**100]:
        def full():
            f=sc.PriceCertificate.loads(experiments36.four().certify(b).dumps())
            assert f.verify()
            return f.cost
        def check(v):
            if isinstance(v,dict):
                assert v['lower']==v['upper']
                v=v['upper']
            return equal(v,2*b+2)
        tasks={'synthesize':lambda:policy().price_bounds(b),'reuse':lambda:p.price_bounds(b)}
        if b<=5:
            v,states=exhaustive(b)
            check(v)
            f=experiments36.four().certify(b)
            record(group='proof',n=b,states=states,cost=v,win=len(f.strategy.plan['policy']),block=len(f.lower),bytes=len(f.dumps()),sha=digest(f.dumps().encode()))
            tasks.update(certificate=full,exhaustive=lambda:exhaustive(b)[0])
        sample('decide',b,tasks,check,group='decision')
if __name__=='__main__' and sys.argv[1]=='decisions':decisions()
def rerun():
    n=1024
    ref=port(n)
    sample('histogram',n,{'Duck':lambda:list(sc.alternating_counts(n)),'gmpy2':lambda:port(n)},lambda v:equal(v,ref))
    decisions()
if __name__=='__main__' and sys.argv[1]=='rerun':rerun()
