# 4.3 local preview
import os as _os43
from pathlib import Path as _Path43

@_cache42(None)
def _vector43(path):
    import ctypes as c
    _need42(_Path43(path).is_absolute(),'Use an absolute trusted library path')
    f=c.CDLL(path).sam_conv
    f.argtypes=[c.POINTER(c.c_int32),c.c_size_t,c.POINTER(c.c_int32),c.c_size_t,c.POINTER(c.c_int64)]
    f.restype=None
    return f

_python43=_integer_convolution
def _integer_convolution(a,b,size,method):
    path=_os43.getenv('SAM_VECTOR43')
    m,n=len(a),len(b)
    if method=='ntt' or path and method in ('auto','packed') and min(m,n)>=4096 and max(m,n)>4096:
        if path and m and n and m+n-1<=2**21:
            u,v=max(map(abs,a)),max(map(abs,b))
            if max(u,v)<2**31 and 2*u*v*min(m,n)<998244353*1004535809:
                z=_transform43(a,b,path)
                return z[:size]+[0]*max(0,size-len(z))
        if method=='ntt':raise ValueError('Transform library, length or coefficient range')
    if path and (method=='vector' or method in ('packed','auto') and 32<=min(m,n) and max(m,n)<=4096):
        import ctypes as c
        u=max(map(abs,a),default=0);v=max(map(abs,b),default=0)
        if m and n and max(u,v)<2**31 and u*v*min(m,n)<2**63:
            z=(c.c_int64*(m+n-1))()
            _vector43(path)((c.c_int32*m)(*a),m,(c.c_int32*n)(*b),n,z)
            return z[:size]+[0]*max(0,size-len(z))
    if method=='vector':raise ValueError('Vector backend unavailable or integer range exceeded')
    return _python43(a,b,size,method)

def precision43(op,values,places=50,complex_mode=False):
    """Enclose literal rational inputs. Principal branches. Absolute decimal places."""
    f=list(map(Fraction,values))
    _need42(1<=places<=10000 and len(f)==(2 if complex_mode else 1)*(2 if op in ('add','sub','mul','div') else 1))
    for extra in (32,128,512,2048):
        k=(places*210+99)//100+extra
        vals=[TernaryBall.from_fraction(x,scale=k) for x in f]
        if complex_mode:
            vals=[GaussianBall(a,b) for a,b in zip(vals[::2],vals[1::2])]
        x=vals[0]
        try:
            if op in ('add','sub','mul','div'):
                import operator
                z={'add':operator.add,'sub':operator.sub,'mul':operator.mul,'div':operator.truediv}[op](x,vals[1])
            elif op in ('sinh','cosh','tanh'):
                if complex_mode:
                    sn,cs=native_sin_cos(x.im)
                    u=GaussianBall(cs,sn)*native_exp(x.re)
                    v=GaussianBall(cs,-sn)*native_exp(-x.re)
                else:u,v=native_exp(x),native_exp(-x)
                z=(u-v)/(u+v) if op=='tanh' else ((u-v) if op=='sinh' else (u+v))/2
            elif op=='tan' and not complex_mode:
                sn,cs=native_sin_cos(x);z=sn/cs
            elif not complex_mode:
                z={'sqrt':lambda t:t.sqrt(),'sin':native_sin,'cos':native_cos,'exp':native_exp,'log':native_log}[op](x)
            else:
                a,b=x.re,x.im
                if op=='exp':
                    s,c=native_sin_cos(b);t=native_exp(a);z=GaussianBall(c*t,s*t)
                elif op=='log':
                    z=GaussianBall(native_log(x.norm_sq())/2,native_atan2(f[1],f[0],k))
                elif op=='sqrt':
                    if not any(f):z=x
                    else:
                        r=x.norm_sq().sqrt()
                        if f[0]>=0:
                            t=((r+a)/2).sqrt();z=GaussianBall(t,b/(t*2))
                        else:
                            t=((r-a)/2).sqrt()
                            if f[1]<0:t=-t
                            z=GaussianBall(b/(t*2),t)
                elif op in ('sin','cos','tan'):
                    s,c=native_sin_cos(a);u=native_exp(b);v=native_exp(-b)
                    ch,sh=(u+v)/2,(u-v)/2
                    sn,cs=GaussianBall(s*ch,c*sh),GaussianBall(c*ch,-s*sh)
                    z=sn/cs if op=='tan' else sn if op=='sin' else cs
                else:raise ValueError('Unknown complex operation')
            parts=[z.re,z.im] if complex_mode else [z]
            if all(t.hi-t.lo<=pow3(k)//10**places for t in parts):
                return dict(trits=k,places=places,bounds=[_decimal43(t,places) for t in parts])
        except ZeroDivisionError:
            if not any(f[len(f)//2:]):raise
    raise ValueError('Precision unresolved')

def _dispatch43(op,raw):
    if op=='vecmul':
        a,b=[list(map(int,p.split())) for p in raw.split('|')]
        _need42(a and b)
        return dict(coefficients=_integer_convolution(a,b,len(a)+len(b)-1,'auto'))
    p,f,*args=raw.split()
    return precision43(f,args,int(p),op=='complexball')

LAB42.update(realball='120 log 2',complexball='120 sqrt 3 4',vecmul='1 -2 3 | 2 1')

def disk_product(left,right,folder,width=1024,stop=None):
    """Disk-backed nonnegative integer multiplication. One file per carry diagonal."""
    import fcntl
    _need42(1<=width<=2000 and (stop is None or stop>0))
    root=_Path43(folder)
    root.mkdir(parents=True,exist_ok=True)
    def identify(f):
        h=hashlib.sha256();n=0
        while chunk:=f.read(65536):
            _need42(chunk.isdigit(),'Expected unsigned ASCII decimal digits only')
            h.update(chunk);n+=len(chunk)
        _need42(n)
        return n,h.hexdigest()
    def limb(f,n,i):
        end=n-width*i;start=max(0,end-width)
        f.seek(start);return int(f.read(end-start))
    with open(left,'rb') as a,open(right,'rb') as b,open(root/'lock','a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        A,B=identify(a),identify(b)
        key=_hash42(['decimal-v1',width,A,B])
        meta=root/'identity'
        if meta.exists():_need42(meta.read_text()==key,'Input or width changed. Use a fresh job directory.')
        else:
            _need42(all(p.name=='lock' for p in root.iterdir()),'Use a dedicated directory')
            job_atomic(meta,key.encode())
        m,n=((v[0]+width-1)//width for v in (A,B))
        base=10**width;carry=done=used=0;prev=key
        def block(i):return root/f'{i}.json'
        for k in range(m+n):
            path=block(k)
            if path.exists():
                try:
                    rec=json.loads(path.read_bytes())
                    payload=rec['data']
                    if payload[:2]==[prev,k] and _hash42(payload)==rec['sha256']:
                        carry=int(payload[2],16);prev=rec['sha256'];used+=1;continue
                except (KeyError,TypeError,ValueError,IndexError):pass
            for i in range(max(0,k-n+1),min(m,k+1)):
                carry+=limb(a,A[0],i)*limb(b,B[0],k-i)
            carry,r=divmod(carry,base)
            payload=[prev,k,hex(carry),str(r).zfill(width)];prev=_hash42(payload)
            job_atomic(path,json.dumps(dict(data=payload,sha256=prev)).encode())
            done+=1
            if stop==done and k+1<m+n:return dict(status='paused',completed=k+1,reused=used)
        _need42(not carry)
        a.seek(0);b.seek(0)
        _need42(A==identify(a) and B==identify(b),'Input changed during job')
        dest=root/'product.txt';digest=hashlib.sha256();length=0
        with tempfile.NamedTemporaryFile(dir=root,delete=False) as out:
            for i in reversed(range(m+n)):
                data=json.loads(block(i).read_bytes())['data']
                _need42(_hash42(data)==prev);prev=data[0]
                v=data[3].encode()
                if not length:v=v.lstrip(b'0')
                if not i and not length and not v:v=b'0'
                digest.update(v);out.write(v);length+=len(v)
            _need42(prev==key);out.flush();_os43.fsync(out.fileno())
        _os43.replace(out.name,dest)
        return dict(status='complete',digits=length,reused=used,computed=done,path=str(dest),sha256=digest.hexdigest())

def _diskcli43(args):
    p=argparse.ArgumentParser()
    for k in ('left','right','folder'):p.add_argument(k)
    p.add_argument('--width',type=int,default=1024);p.add_argument('--stop',type=int)
    print(json.dumps(disk_product(**vars(p.parse_args(args)))))
    return 0

def _decimal43(t,p):
    # Decimal(int) converts exactly without changing Python's global string limits.
    from decimal import Decimal
    d=pow3(t.scale);v=10**p
    def fmt(i):
        z=str(Decimal(abs(i))).zfill(p+1)
        return ('-' if i<0 else '')+z[:-p]+'.'+z[-p:]
    return fmt(t.lo*v//d),fmt(-((-t.hi*v)//d))

@_cache42(None)
def _ntt43(path):
    import ctypes as c
    args=_vector43(path).argtypes
    f=c.CDLL(path).sam_ntt
    f.argtypes=args;f.restype=c.c_int
    return f

def _transform43(a,b,path):
    import ctypes as c
    m,n=len(a),len(b)
    z=(c.c_int64*(m+n-1))()
    if _ntt43(path)((c.c_int32*m)(*a),m,(c.c_int32*n)(*b),n,z):
        raise ArithmeticError('Transform size or allocation failed')
    return z

def large_product(a,b,method='auto'):
    """Exact signed Python integers. Native transform on base-65536 digits."""
    _need42(type(a)==type(b)==int and method in ('auto','ntt','python'))
    path=_os43.getenv('SAM_VECTOR43')
    m,n=((abs(x).bit_length()+7)//8 for x in (a,b))
    if not m or not n:return 0
    if method=='python' or method=='auto' and (not path or min(m,n)<131072 or max(m,n)>2*min(m,n) or m+n-1>2**21):
        return a*b
    _need42(path and m+n-1<=2**21,'Select compiled library and at most 2^21 convolution slots')
    import ctypes as c
    _vector43(path)
    f=c.CDLL(path).sam_product
    f.argtypes=[c.c_char_p,c.c_size_t,c.c_char_p,c.c_size_t,c.POINTER(c.c_ubyte)]
    out=(c.c_ubyte*(m+n))()
    if f(abs(a).to_bytes(m,'little'),m,abs(b).to_bytes(n,'little'),n,out):raise ArithmeticError('Product allocation failed')
    t=int.from_bytes(out,'little')
    return -t if (a<0)!=(b<0) else t

def _fold43(jobs,backend,cache,stats):
    """Keep merged subtrees on disk, keyed by the exact input block digests."""
    g=acc_lib() if backend=='gmp' else None
    def join(l,r):
        p,q,t=l;P,Q,T=r
        if g:return job_join(l,r)
        return large_product(p,P),large_product(q,Q),large_product(t,Q)+large_product(p,T)
    def fold(i,j):
        if j-i==1:
            v=job_load(jobs[i])
            if v is None:raise ValueError('Damaged leaf')
            return tuple(map(g.mpz,v)) if g else v
        k=(i+j)//2
        if cache:
            path=jobs[(i+j-1)%len(jobs)][0].parent/f'merge-{i}-{j}.json'
            key=job_sha(''.join(stats['leaves'][i:j]).encode())
            v=job_load((path,key,j))
            if v is not None:
                stats['reused']+=1
                return tuple(map(g.mpz,v)) if g else v
        v=join(fold(i,k),fold(k,j))
        if cache:
            data=json.dumps([key,j,*map(hex,v)]).encode()
            job_atomic(path,data+b'\n'+job_sha(data).encode())
            stats['written']+=1
        return v
    return fold(0,len(jobs))

def _finish43(jobs,terms,n,backend,cache):
    stats=dict(reused=0,written=0,leaves=[job_sha(j[0].read_bytes()) for j in jobs])
    v=_fold43(jobs,backend,cache,stats)
    w=job_join(v,job_split(terms,terms+1))
    g=acc_lib() if backend=='gmp' else None
    scale=(g.mpz(10) if g else 10)**(n+24)
    root=(g.isqrt if g else math.isqrt)(10005*scale*scale)
    # One quotient; bound the other three roundings by cross multiplication.
    def mul(a,b):return a*b if g else large_product(a,b)
    unit=10**24
    guess=(mul(root*853760,v[1])+v[2]*unit)//(2*v[2]*unit)
    for _,q,t in (v,w):
        residue=mul(root*426880,q)-mul(guess,t*unit)
        if not -t*unit<=2*residue or 2*(residue+426880*q)>=t*unit:
            raise ArithmeticError('Unresolved rounding')
    from decimal import Decimal
    return (str(guess) if g else str(Decimal(guess))),stats

def _work43(job):
    path,a,b=job
    g=acc_lib()
    def split(i,j):
        if j-i<=24:return tuple(map(g.mpz,job_split(i,j)))
        k=(i+j)//2
        return job_join(split(i,k),split(k,j))
    data=json.dumps([a,b,*map(hex,split(a,b))]).encode()
    job_atomic(path,data+b'\n'+job_sha(data).encode())
