"""Local large square roots. GMP objects are released after every request."""
from ctypes import *
import sys,time,hashlib
from pathlib import Path
lib=CDLL("libgmp.so.10")
def fun(name,*args):
    f=getattr(lib,'__gmpz_'+name)
    f.argtypes=args
    f.restype=None
    return f
P=c_void_p
U=c_ulong
init=fun('init',P)
imp=fun('import',P,U,c_int,U,c_int,U,P)
exp=fun('export',P,P,c_int,U,c_int,U,P)
sqrt=fun('sqrt',P,P)
power=fun('ui_pow_ui',P,U,U)
mul=fun('mul',P,P,P)
inc=fun('add_ui',P,P,U)
div=fun('fdiv_q',P,P,P)
cmp=fun('cmp',P,P)
cmp.restype=c_int
fmt=fun('get_str',P,c_int,P)
def num(data=None):
    a=create_string_buffer(32)
    allocated.append(a)
    init(a)
    if data:imp(a,len(data),1,1,1,0,data)
    return a
def fastsqrt(v):
    b=v.to_bytes((v.bit_length()+7)//8,'big')
    a=num(b); y=num();sqrt(y,a)
    out=create_string_buffer(len(b));size=c_size_t()
    exp(out,byref(size),1,1,1,0,y)
    return int.from_bytes(out.raw[:size.value],'big')

import samcalc_v3_1 as sc
import math, os, datetime, signal
allocated=[]
clear=fun('clear',P)
def require(ok):
    if not ok:raise ArithmeticError("Exact verification failed. No result saved.")

def compute(value,places):
    # Use the same ternary grid as TernaryBall.sqrt with GMP integer roots.
    k=(places*20959033)//10000000+48
    src=sc.TernaryBall.from_int(value,k)
    scale=sc.pow3(k)
    raw=src.lo*scale
    left=fastsqrt(raw)
    ball=sc.TernaryBall(left,left+int(math.isqrt(value)**2!=value),k)
    def load(n):return num(n.to_bytes(max(1,(n.bit_length()+7)//8),'big'))
    a,b,p=map(load,(ball.lo,ball.hi,scale))
    d,r,u,v,w,t=[num() for _ in range(6)]
    factor=load(value)
    power(d,10,places)
    mul(u,p,p);mul(u,u,factor)
    mul(v,a,a);require(cmp(v,u)<=0)
    mul(v,b,b);require(cmp(u,v)<=0)
    # Each enclosing endpoint rounds to the same decimal integer.
    power(t,2,1)
    for x,y in ((a,r),(b,w)):
        mul(y,x,d);mul(y,y,t);div(y,y,p);inc(y,y,1);div(y,y,t)
    require(cmp(r,w)==0)
    # (2r-1)^2 <= 4*value*10^(2*places) < (2r+1)^2
    mul(u,d,d);mul(u,u,factor);mul(u,u,t);mul(u,u,t)
    mul(b,r,t);inc(v,b,1);mul(v,v,v);require(cmp(u,v)<0)
    if value:
        fun('sub_ui',P,P,U)(v,b,1);mul(v,v,v);require(cmp(v,u)<=0)
    out=create_string_buffer(places+len(str(value))+8)
    fmt(out,10,r)
    s=out.value.decode().zfill(places+1)
    return s[:-places]+'.'+s[-places:],k

def run(value,digits,places,mode):
    if not 1<=digits<=10000000 or value<0 or value.bit_length()>1024:
        raise ValueError("Use a nonnegative integer up to 1024 bits and at most 10,000,000 digits.")
    n=digits if places or not value else digits-len(str(math.isqrt(value)))
    if n<1:raise ValueError('Request more decimal places.')
    if not mode and digits>=100000:
        if sys.stdin.isatty() and sys.stdout.isatty():
            signal.alarm(0)
            print("  That’s a lot of numbers! Would you like them here or in a file?")
            print("  1  Display here     2  Save to file (default)     3  Both")
            choice=input("  Your choice [2] › ").strip() or '2'
            if choice not in ('1','2','3'):raise ValueError("Cancelled. Choose 1, 2 or 3.")
            mode={'1':'display','2':'file','3':'both'}[choice]
        else:mode='file'
    mode=mode or 'display'
    signal.alarm(600)
    start=time.monotonic()
    print(f'  Computing and verifying {n:,} decimal places locally …  Ctrl+C cancels.',file=sys.stderr,flush=True)
    try:result,k=compute(value,n)
    finally:
        while allocated: clear(allocated.pop())
    data=(result+'\n').encode()
    digest=hashlib.sha256(data).hexdigest()
    preview=result[:45]+'…'+result[-14:]
    receipt=dict(expression=f'sqrt({value})',result=preview,places=places,digits=digits,
                 trits=k,decimal_places=n,sha256=digest,seconds=round(time.monotonic()-start,3),
                 verification='Exact integer squares checked the ternary enclosure and nearest decimal rounding.',
                 route='SAMcalc ternary grid with GMP integer square root')
    if mode in ('file','both'):
        folder=Path.home()/'Duck/Results'
        folder.mkdir(parents=True,exist_ok=True)
        path=folder/f'sqrt{value}-{n}.txt'
        if len(path.name)>220 or path.exists():
            path=folder/f'sqrt-{n}-{time.time_ns()}.txt'
        with path.open('xb') as f:f.write(data)
        receipt['filename']=path.name
        print('  Saved',path)
    print('  '+(result if mode in ('both','display') else preview))
    print(f"  Verified · {n:,} decimal places · rounded to nearest · {receipt['seconds']} s")
    print('  SHA-256  '+digest)
    return receipt
