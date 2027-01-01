# DRX-124 ONE, segmented prime powers and packed variance.
def _events42(N,B):
    from heapq import merge
    seeds=sieve_primes(_m42.isqrt(N))
    powers=[]
    for p in seeds:
        x=p*p
        while x<=N:
            powers.append((x,p))
            x*=p
    def ordinary():
        for i in range(2,N+1,B):
            end=min(i+B,N+1)
            z=bytearray([1])*(end-i)
            for p in seeds:
                if p*p>=end:break
                x=max(p*p,((i+p-1)//p)*p)
                if x<end:z[x-i::p]=bytes(1+(end-1-x)//p)
            for j,ok in enumerate(z):
                if ok:yield i+j,i+j
    yield from merge(ordinary(),sorted(powers))

def lcm_digit_events(limit,base=54,block=1048576,bits=128):
    """Yield position, prime, digit jump, floor(log_base(LCM)). Inclusive."""
    _need42(all(type(i)==int for i in (limit,base,block,bits)) and limit>=0 and base>=2 and block>0 and bits>0)
    last=1
    while True:
        a=b=S=1<<bits
        index=0
        for x,p in _events42(limit,block):
            a*=p;b*=p
            f=1;j=0
            while a>=base*S*f:f*=base;j+=1
            if b>=base*S*f:
                bits*=2
                break
            index+=j
            a//=f;b=-(-b//f)
            if x>last:
                last=x
                yield x,p,j,index
        else:return

def lcm_indices(queries,base=54,**opts):
    seq=list(queries)
    _need42(seq==sorted(seq) and all(type(i)==int and i>=0 for i in seq))
    out=[];i=k=0
    for x,_,_,j in lcm_digit_events(seq[-1] if seq else 0,base,**opts):
        while seq[i]<x:out.append(k);i+=1
        k=j
    return out+[k]*(len(seq)-i)

base54_reference=base54_differences
def base54_differences(count):
    r=range(1,ObservationPlan._natural(count)+1)
    q=sorted({j*i*i for i in r for j in (4,8)})
    d=dict(zip(q,lcm_indices(q)))
    for i in r:yield d[8*i*i]-2*d[4*i*i]

pilot_reference=pilot_measure
def _circ42(a,b):
    n=len(a)
    c=_integer_convolution(a,b,2*n-1,'packed')
    return [c[i]+c[n+i] for i in range(n-1)]+[c[n-1]]

def variance_stream(values,denominator=1):
    """Integer inputs divided by denominator. Yield folded slot, numerator, denominator."""
    q=len(values)
    _need42(q>=2 and type(denominator)==int and denominator>0 and all(type(t)==int for t in values))
    a=[v-values[i-1] for i,v in enumerate(values)]
    j=_circ42(a,a[:1]+a[:0:-1])
    den=2*denominator**2*q*q
    if q&(q-1):
        for m in range(1,q//2+1):
            yield m,-sum(c*r*(q-r) for i,c in enumerate(j) for r in [i*m%q]),den
        return
    h=q.bit_length()-1
    powers={}
    for k in range(1,h+1):
        u=[1]
        for _ in range(1,1<<max(0,k-2)):u.append(u[-1]*5%(1<<k))
        powers[k]=u
    layers=[[j[t<<b]*(2 if h-b>=2 else 1) for t in powers[h-b]] for b in range(h)]
    for a in range(h):
        total=[0]*len(powers[h-a])
        for b in range(h-a):
            k=h-a-b
            u=powers[k];size=len(u)
            weights=[sum(layers[b][i::size]) for i in range(size)]
            c=_circ42([-t*((1<<k)-t) for t in u],weights[:1]+weights[:0:-1])
            for i in range(len(total)):total[i]+=c[i%size]<<(2*(a+b))
        for t,num in zip(powers[h-a],total):
            m=t<<a
            yield min(m,q-m),num,den

def variance_profile(word,pilot='raw'):
    _need42(len(word)>=2 and all(t in (0,1) for t in word),'Expected binary history')
    d,u,v={'raw':(1,0,0),'11':(11,1,-2),'8':(8,1,3),'marker':(1,1,0)}[pilot]
    if pilot=='marker':_need42(word[0]==0,'Marker requires empty site zero')
    z=[int(t)*d for t in word];z[0]+=u;z[1]+=v
    out=[None]*(len(z)//2)
    for m,num,den in variance_stream(z,d):out[m-1]=_F42(num,den)
    return out

def pilot_measure(word):
    return variance_profile(word,'11')
