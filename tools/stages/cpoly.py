# Polynomials in ascending order; canonical zero is [0].
def _poly42(p):
    a=list(map(_F42,p)) or [_F42(0)]
    while len(a)>1 and not a[-1]:a.pop()
    return a
def _peval42(p,x):
    y=0
    for a in reversed(p):y=y*x+a
    return y
def _pd42(p):return _poly42(i*c for i,c in enumerate(p) if i)
def _pmul42(a,b):
    a,b=_poly42(a),_poly42(b)
    u=_m42.lcm(*(x.denominator for x in a));v=_m42.lcm(*(x.denominator for x in b))
    z=_integer_convolution([int(x*u) for x in a],[int(x*v) for x in b],len(a)+len(b)-1,'auto')
    return _poly42(_F42(x,u*v) for x in z)
def poly_divide(p,q):
    p,q=_poly42(p),_poly42(q)
    _need42(q!=[0],'Zero polynomial divisor')
    s=[0]*max(1,len(p)-len(q)+1)
    while p!=[0] and len(p)>=len(q):
        k=len(p)-len(q);s[k]=p[-1]/q[-1]
        for i,c in enumerate(q):p[i+k]-=s[k]*c
        p=_poly42(p)
    return _poly42(s),p
def poly_gcd(p,q):
    p,q=_poly42(p),_poly42(q)
    while q!=[0]:p,q=q,poly_divide(p,q)[1]
    return [x/p[-1] for x in p] if p[-1] else p
def square_free(p):
    p=_poly42(p);_need42(p!=[0],'Zero polynomial has infinitely many roots')
    g=poly_gcd(p,_pd42(p));w=poly_divide(p,g)[0]
    factors=[];i=1
    while len(w)>1:
        y=poly_gcd(w,g);z=poly_divide(w,y)[0]
        if len(z)>1:factors.append((i,[v/z[-1] for v in z]))
        w,g=y,poly_divide(g,y)[0];i+=1
    return factors
def _sturm42(p):
    seq=[p,_pd42(p)]
    while True:
        r=poly_divide(*seq[-2:])[1]
        if r==[0]:return seq
        seq.append([-v for v in r])
def _variation42(seq,x):
    v=[y>0 for p in seq if (y:=_peval42(p,x))]
    return sum(a!=b for a,b in zip(v,v[1:]))
def real_roots(p,places=12):
    _need42(type(places)==int and places>=0)
    factors=square_free(p)
    if not factors:return []
    w=[1];subs=[]
    for i,f in factors:w=_pmul42(w,f);subs.append((i,_sturm42(f)))
    seq=_sturm42(w);M=_F42(2+_m42.ceil(max(map(abs,w[:-1]))))
    stack=[(-M,M,_variation42(seq,-M),_variation42(seq,M))];out=[]
    while stack:
        a,b,l,r=stack.pop()
        if l==r:continue
        x=(a+b)/2
        if l-r==1:
            z=next((t for t in (b,x,_F42(_m42.ceil(x)),_F42(_m42.floor(x))) if a<t<=b and not _peval42(w,t)),None)
            if z is not None or (b-a<=_F42(1,10**places) and _peval42(w,a)):
                i=next(i for i,S in subs if _variation42(S,a)>_variation42(S,b))
                out.append(dict(lower=a if z is None else z,upper=b if z is None else z,multiplicity=i))
                continue
        v=_variation42(seq,x)
        stack.extend([(x,b,v,r),(a,x,l,v)])
    return out
def resultant(p,q):
    p,q=_poly42(p),_poly42(q);s=_F42(1)
    if p==[0] or q==[0]:return 0
    while len(q)>1:
        m,n=len(p)-1,len(q)-1
        r=poly_divide(p,q)[1]
        if r==[0]:return 0
        s*=(-1)**(m*n)*q[-1]**(m-len(r)+1)
        p,q=q,r
    return s*q[0]**(len(p)-1)
def discriminant(p):
    p=_poly42(p);n=len(p)-1;_need42(n>0)
    return (-1)**(n*(n-1)//2)*resultant(p,_pd42(p))/p[-1]

def series(op,n,a,b=()):
    _need42(type(n)==int and n>=1)
    def cut(z):return (list(map(_F42,z))+[_F42(0)]*n)[:n]
    A,B=cut(a),cut(b)
    def mul(u,v):return cut(_pmul42(u,v))
    def compose(u,v):
        _need42(not v[0],'Inner series needs zero constant term')
        t=cut([])
        for c in reversed(u):
            t=mul(t,v);t[0]+=c
        return t
    if op=='multiply':return mul(A,B)
    if op=='compose':return compose(A,B)
    if op=='diff':return cut(_pd42(_poly42(a)))
    if op=='integrate':return cut([0]+[v/(i+1) for i,v in enumerate(A)])
    if op=='divide':
        _need42(B[0]!=0,'Denominator needs nonzero constant')
        t=[]
        for j in range(n):t.append((A[j]-sum(t[j-k]*B[k] for k in range(1,j+1)))/B[0])
        return t
    if op=='revert':
        _need42(n>1 and not A[0] and A[1],'Need zero constant and nonzero linear term')
        # Lagrange inversion
        r=series('divide',n,[1],A[1:]);v=cut([1]);t=[0]
        for j in range(1,n):v=mul(v,r);t.append(v[j-1]/j)
        _need42(compose(A,t)==cut([0,1]),'Reversion failed')
        return t
    _need42(A[0]==(1 if op=='log' else 0),'Formal log needs constant 1 and exp needs 0')
    if op=='log':return series('integrate',n,series('divide',n,_pd42(A),A))
    if op=='exp':
        t=[_F42(1)]
        for i in range(1,n):t.append(sum(j*A[j]*t[i-j] for j in range(1,i+1))/i)
        return t
    raise ValueError('Unknown series operation')
