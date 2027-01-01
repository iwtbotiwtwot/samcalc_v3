import sys,random,time,statistics,tempfile,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'SAMcalc'))
import samcalc_v4_3 as s
assert __debug__
sys.path.insert(0,str(root.parent/'SAMcalc_Benchmark/de6-deps/py'))
import gmpy2 as g
g.get_context().precision=5000
count=0
for cm in [False,True]:
 for op in ['sqrt','exp','log','sin','cos','tan','sinh','cosh','tanh','add','sub','mul','div']:
  for p in [50,200,1000]:
   for sign in ([1,-1] if cm else [1]):
    a=[2,-3*sign] if cm else [2]
    x=g.mpc(*a) if cm else g.mpfr(*a)
    if op in ['add','sub','mul','div']:
     a+=([5,2] if cm else [5])
     y=getattr(g,op)(x,g.mpc(5,2) if cm else 5)
    else:y=getattr(g,op)(x)
    z=s.precision43(op,a,p,cm)
    for (lo,hi),val in zip(z['bounds'],[y.real,y.imag] if cm else [y]):
     assert g.mpfr(lo)<=val<=g.mpfr(hi),(op,p,cm)
    count+=1
print(count,'MPFR/MPC comparisons')
r=random.Random(43)
for n in [32,256,1024,2048,4096]:
 a,b=([r.randrange(-100,101) for _ in range(n)] for _ in range(2))
 f=lambda method:s._integer_convolution(a,b,2*n-1,method)
 assert f('vector')==f('packed')==s._python43(a,b,2*n-1,'packed')
 for method in ('packed','vector'):
  vals=[]
  for _ in range(9):
   t=time.perf_counter()
   if method=='packed':s._python43(a,b,2*n-1,'packed')
   else:f('vector')
   vals.append(time.perf_counter()-t)
  print(n,method,statistics.median(vals))
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp);a=d/'a';b=d/'b';folder=d/'out'
 for n,x,y in [(1,'0000','123'),(2,'3','7'),(3,'9'*50001,'8'*42019)]:
  a.write_text(x);b.write_text(y);f=folder/str(n)
  first=s.disk_product(a,b,f,512,stop=1)
  assert first['status']=='paused'
  z=s.disk_product(a,b,f,512)
  assert z['reused']==1
  (f/'0.json').write_text('broken')
  z=s.disk_product(a,b,f,512)
  assert z['computed']==1
  assert Path(z['path']).read_text()==str(g.mpz(x,10)*g.mpz(y,10))
  print('resume + damage repair PASS',z['digits'])
z=s.precision43('sqrt',[2],10000)
a,b=z['bounds'][0]
from decimal import Decimal
assert len(a)==10002 and int(Decimal(a.replace('.','')))**2<2*10**20000<int(Decimal(b.replace('.','')))**2
print('10000 places OK')
