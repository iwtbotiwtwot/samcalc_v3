def _vertex42(A,b,n):
    from itertools import combinations
    _need42(_m42.comb(len(A)+n,n)<=100000,"Small LP limit exceeded")
    C=A+[[-v for v in r] for r in _eye42(n)];d=b+[0]*n
    for I in combinations(range(len(C)),n):
        try:x=_mv42(_inverse([C[i] for i in I]),[d[i] for i in I])
        except ArithmeticError:continue
        if all(_dot42(r,x)<=v for r,v in zip(C,d)):yield x

def verify_lp(A,b,c,z):
    A=_mat42(A);b=list(map(_F42,b));c=list(map(_F42,c))
    def valid(M,x,rhs):
        return min(x)>=0 and all(a<=b for a,b in zip(_mv42(M,x),rhs,strict=True))
    T=[[-a for a in row] for row in zip(*A)]
    if z['status']=='infeasible':
        y=list(map(_F42,z['dual']))
        return valid(T,y,[0]*len(c)) and _dot42(b,y)<0
    x=list(map(_F42,z['x']))
    if not valid(A,x,b):return False
    if z['status']=='unbounded':
        r=list(map(_F42,z['ray']))
        return valid(A,r,[0]*len(b)) and _dot42(c,r)>0
    y=list(map(_F42,z['dual']))
    return z['status']=='optimal' and valid(T,y,[-v for v in c]) and _dot42(b,y)==_dot42(c,x)==_F42(z['value'])

def linear_max(A,b,c):
    A=_mat42(A);b=list(map(_F42,b));c=list(map(_F42,c))
    m,n=len(b),len(c);_need42(m==len(A) and n==len(A[0]))
    T=[[-a for a in row] for row in zip(*A)];neg=[-v for v in c]
    x=max(_vertex42(A,b,n),key=lambda x:_dot42(c,x),default=None)
    if x is None:z=dict(status='infeasible',dual=next(_vertex42(T+[b],[0]*n+[-1],m)))
    else:
        y=min(_vertex42(T,neg,m),key=lambda y:_dot42(b,y),default=None)
        if y is None:z=dict(status='unbounded',x=x,ray=next(_vertex42(A+[neg],[0]*m+[-1],n)))
        else:z=dict(status='optimal',x=x,value=_dot42(c,x),dual=y)
    _need42(verify_lp(A,b,c,z),'Certificate mismatch')
    return z

def higher_series(q,A,n):
    """Scalar q y'=A y. H_m=q^m y^(m)/y. Ascending coefficients."""
    q,A=_poly42(q),_poly42(A);_need42(q!=[0] and n>=0)
    den=_m42.lcm(*(x.denominator for x in q+A))
    q,A=([int(x*den) for x in p] for p in (q,A))
    h=[1];scale=1
    yield h,scale
    for m in range(n):
        v=[0]*(len(h)+max(len(A),len(q)-1)-1)
        for i,u in enumerate(h):
            if not u:continue
            for j,a in enumerate(A):v[i+j]+=u*a
            for j,a in enumerate(q):
                if i!=m*j:v[i+j-1]+=(i-m*j)*a*u
        while len(v)>1 and not v[-1]:v.pop()
        h=v;scale*=den
        yield h,scale

def higher(q,A,n):
    for h,d in higher_series(q,A,n):pass
    return [_F42(x,d) for x in h]

def curvature_scan(q,A,limit):
    _need42(2<=limit<=10000)
    q,A=_poly42(q),_poly42(A);_need42(q!=[0])
    primes=set(sieve_primes(limit));rows={};skip=[]
    direct=len(q)==3 and q[1]==0 and q[2]==1 and len(A)<=2
    if direct:
        D=-q[0]
        for p in sorted(primes):
            if any(a.denominator%p==0 for a in q+A):skip.append(p);continue
            if p==2:h=higher(q,A,p)
            else:
                # For x²-D, residues at opposite roots give b(1-D^((p-1)/2)).
                b=A[0];v=D.numerator*pow(D.denominator,-1,p)%p
                h=[b*(1-pow(v,p//2,p))]
            rows[p]=[int(x.numerator*pow(x.denominator,-1,p)%p) for x in h]
    else:
        _need42(limit<=512,'General scalar recurrence supports primes through 512')
        for p,(h,d) in enumerate(higher_series(q,A,limit)):
            if p not in primes:continue
            if not d%p or all(x.numerator%p==0 for x in q):skip.append(p);continue
            rows[p]=[x*pow(d,-1,p)%p for x in h]
    for h in rows.values():
        while len(h)>1 and not h[-1]:h.pop()
    patterns={}
    for mod in range(2,17):
        classes={}
        for p,v in rows.items():
            if p>=3:classes.setdefault(p%mod,[]).append(v)
        if classes and all(len(g)>=2 and all(x==g[0] for x in g) for g in classes.values()):
            patterns[mod]={k:g[0] for k,g in classes.items()}
    return dict(numerators=rows,excluded=skip,odd_sample_patterns=patterns,method='quadratic shortcut' if direct else 'recurrence')

def inverse_signature(target,bound):
    _need42(target and 0<=bound<=100 and all(2<p<=10000 for p in target))
    _need42(set(target)<=set(sieve_primes(max(target))))
    return dict(family="q=x^2-D, A=b+a*x",blind='all integral a on odd primes',matches=[
        (D,b) for D in range(-bound,bound+1) for b in range(-bound,bound+1)
        if all(b*(1-pow(D,p//2,p))%p==v for p,v in target.items())])

def local_monodromy(q,A,r,winding=1):
    q,A,r=_poly42(q),_poly42(A),_F42(r)
    v=_peval42(_pd42(q),r)
    _need42(not _peval42(q,r) and v,'Need a simple rational root of q')
    a=_peval42(A,r)/v
    return dict(residue=a,turns=(a*winding)%1,order=(a*winding).denominator)
