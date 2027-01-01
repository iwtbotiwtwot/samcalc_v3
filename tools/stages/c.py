def _mat42(A,square=False):
    _need42(A and A[0] and all(len(r)==len(A[0]) for r in A) and (not square or len(A)==len(A[0])),'Check matrix dimensions')
    return [list(map(_F42,r)) for r in A]
def _eye42(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def _dot42(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def _mv42(A,b):return [_dot42(r,b) for r in A]
def _mm42(A,B):return [_mv42(list(zip(*B)),r) for r in A]
def monic_from_traces(n,p):
    p=list(map(_F42,p))
    _need42(1<=n<=len(p),'Supply at least n traces starting at power one')
    c=[_F42(1)]
    for k in range(1,len(p)+1):
        v=-sum(c[j]*p[k-j-1] for j in range(min(k,n+1)))
        if k<=n:c.append(v/k)
        else:_need42(v==0,'Inconsistent surplus trace')
    return c
def trace_profile(A):
    A=_mat42(A,True);n=len(A);P=A;t=[]
    for k in range(n):
        t.append(sum(P[i][i] for i in range(n)))
        if k+1<n:P=_mm42(P,A)
    return dict(traces=t,descending=monic_from_traces(n,t),minimal_degree=operator_order(A))
def solve_readings(A,y,error=None):
    A=_mat42(A,True);n=len(A);y=list(map(_F42,y))
    e=list(map(_F42,[0]*n if error is None else error))
    _need42(len(e)==len(y)==n and min(e)>=0)
    B=_inverse(A);x=_mv42(B,y)
    return dict(center=x,residual=[a-b for a,b in zip(_mv42(A,x),y)],radii=[_dot42(list(map(abs,r)),e) for r in B],inverse=B)

def smith(A):
    """Unimodular row and column operations, including divisibility repair."""
    M=_mat42(A)
    _need42(all(x.denominator==1 for r in M for x in r),'Integer matrix required')
    M=[list(map(int,r)) for r in M]
    m,n=len(M),len(M[0]);U,V=_eye42(m),_eye42(n)
    def row(i,j,t):
        for X in (M,U):X[i]=[a+t*b for a,b in zip(X[i],X[j])]
    def col(i,j,t):
        for X in (M,V):
            for r in X:r[i]+=t*r[j]
    def swap(i,j,k):
        for X in (M,U):X[i],X[k]=X[k],X[i]
        for X in (M,V):
            for r in X:r[j],r[k]=r[k],r[j]
    for k in range(min(m,n)):
        while True:
            v=min(((abs(M[i][j]),i,j) for i in range(k,m) for j in range(k,n) if M[i][j]),default=None)
            if v is None:break
            _,i,j=v;swap(i,j,k)
            if M[k][k]<0:row(k,k,-2)
            p=M[k][k]
            for i in range(k+1,m):row(i,k,-(M[i][k]//p))
            for j in range(k+1,n):col(j,k,-(M[k][j]//p))
            if any(M[i][k] for i in range(k+1,m)) or any(M[k][k+1:]):continue
            bad=next((i for i in range(k+1,m) if any(x%p for x in M[i][k+1:])),None)
            if bad is None:break
            row(k,bad,1)
            # Force a smaller pivot before choosing another minimum.
            for j in range(k+1,n):col(j,k,-(M[k][j]//p))
    d=[M[i][i] for i in range(min(m,n)) if M[i][i]]
    _need42(_mm42(_mm42(U,A),V)==M,'Smith certificate mismatch')
    return dict(U=U,D=M,V=V,factors=d,kernel=[list(v) for v in list(zip(*V))[len(d):]])

def integer_solve(A,b,modulus=None):
    z=smith(A);d=z['factors'];V=z['V'];n=len(V)
    _need42(all(type(x)==int for x in b) and (modulus is None or type(modulus)==int and modulus>1))
    y=_mv42(z['U'],b);x=[0]*n;gen=z['kernel'][:]
    for i,v in enumerate(y):
        a=d[i] if i<len(d) else 0
        g=_m42.gcd(a,modulus or 0)
        if (v%g if g else v):
            return dict(status='infeasible',row=z['U'][i],divisor=g,value=v,smith=z)
        if a:
            if modulus:
                m=modulus//g
                x[i]=v//g*pow(a//g,-1,m)%m
                if g>1:gen.append([r[i]*m%modulus for r in V])
            else:x[i]=v//a
    sol=_mv42(V,x)
    if modulus:sol=[a%modulus for a in sol]
    return dict(status='solved',solution=sol,generators=gen,modulus=modulus,smith=z)
