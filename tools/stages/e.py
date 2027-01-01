from functools import lru_cache as _cache42
def observability(A,C,stride=1,phase=0):
    A=_mat42(A,True);C=_mat42(C);n=len(A)
    _need42(stride>0 and phase>=0 and len(C[0])==n)
    def advance(B,k):
        P=A
        while k:
            if k%2:B=_mm42(B,P)
            k//=2
            if k:P=_mm42(P,P)
        return B
    C=advance(C,phase);P=advance(_eye42(n),stride);rows=[]
    for _ in range(n):
        rows.extend(C);C=_mm42(C,P)
    M=[list(r) for r in rows];p=[]
    for j in range(n):
        i=len(p)
        t=next((k for k in range(i,len(M)) if M[k][j]),None)
        if t is None:continue
        p.append(j);M[t],M[i]=M[i],M[t]
        M[i]=[x/M[i][j] for x in M[i]]
        for k,r in enumerate(M):
            if k!=i:M[k]=[x-r[j]*y for x,y in zip(r,M[i])]
    kernel=[]
    for j in set(range(n))-set(p):
        v=_eye42(n)[j]
        for k,i in enumerate(p):v[i]=-M[k][j]
        kernel.append(v)
    return dict(rank=len(p),hidden=kernel,rows=rows,sampling_loss=operator_order(A)-operator_order(P))

def finite_memory(step,labels=None):
    n=len(step);_need42(n and all(0<=i<n for i in step))
    labels=list(range(n)) if labels is None else list(labels)
    _need42(len(labels)==n)
    def classes(keys):
        d={}
        for i,k in enumerate(keys):d.setdefault(k,[]).append(i)
        return list(d.values())
    groups=classes(labels);Y=list(range(n));depth=0
    while True:
        new=[step[i] for i in Y]
        if len(set(new))==len(set(Y)):break
        Y=new;depth+=1
    fibers=classes(Y);archive=[0]*n
    for g in fibers:
        for i,v in enumerate(g):archive[v]=i
    while True:
        ids={x:i for i,g in enumerate(groups) for x in g}
        G=classes((ids[i],ids[step[i]]) for i in range(n))
        if len(G)==len(groups):break
        groups=G
    periods=[];unseen=set(Y)
    while unseen:
        j=unseen.pop();i=step[j];k=1
        while i!=j:unseen.remove(i);i=step[i];k+=1
        periods.append(k)
    return dict(depth=depth,periods=sorted(periods),archive_size=max(map(len,fibers)),archive=archive,terminal=Y,indistinguishable=groups)

@_cache42(None)
def _receiver42(x):
    p=x//2048;e=x//1024%2;b=x%256
    m=1+(b>>p&1)-(b>>(p+4)&1)
    p=(p+(5-m if e else 3+m))%4
    perm=((3,2,6,7,0,1,5,4),(4,0,3,7,5,1,2,6),(1,2,3,0,5,6,7,4))[m]
    for _ in range(p):b=sum((b>>i&1)<<j for i,j in enumerate(perm))
    return 2048*p+1024*(1-e)+256*((x//256+1)%4)+b,m

def _val42(s,i):return sum((ord(s[4*i+k])-48)<<(4*k) for k in range(4))

@_cache42(None)
def _archive42(x):
    s=x;r=t=a=b=c=0;orbit=[]
    T=(_lm42t0,_lm42t1,_lm42t2,_lm42t3,_lm42t4,_lm42t5,_lm42t6)
    for j in range(20):
        if j<4:orbit.append(_val42(_lm42clockData,s))
        s,m=_receiver42(s)
        if j<7:
            r=_val42(T[j],3*r+m);t=3*t+m
            a=ord(_lm42tbl39[j*117+3*a+m])-48
            c=ord(_lm42common[(x//2048*7+j)*39+3*c+m])-48
        b=ord(_lm42tbl13[j*39+3*b+m])-48
    return s,a,b,c,r,t,orbit

@_cache42(None)
def _clockmap42():
    D={}
    for x in range(8192):
        s,a,b,c,r,t,O=_archive42(x)
        for j,o in enumerate(O):
            for mode,label in [(152,r//4*4+(r+j)%4),(150,_val42(_lm42msgData,4*t+j))]:
                D[mode,o,label]=x,j
    _need42(len(D)==65536,'Clock collision')
    return D

def receiver_archive(x,h):
    _need42(0<=x<8192 and h>=7)
    s,a,b,c,r,t,O=_archive42(x);j=h%4;o=O[j]
    l=r//4*4+(r+j)%4;k=_val42(_lm42msgData,4*t+j)
    return dict(orbit=o,blind152=l,scheduled150=k,recovered=_clockmap42()[152,o,l],scheduled_recovery=_clockmap42()[150,o,k],endpoint20=s,blind39=a,phase13=b,early13=c,initial_phase=x//2048)

def worker_plan(n,f,e):
    """Balanced repeated votes per bit. Persistent workers and total transient errors."""
    _need42(n>2*f>=0 and e>=0)
    r=2*e//(n-2*f)+1
    return dict(rounds=r,work=n*r,margin=(n-2*f)*r-2*e)
