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
