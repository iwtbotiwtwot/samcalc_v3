from pathlib import Path
import os,sys,random,time,statistics
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'SAMcalc'),str(root.parent/'SAMcalc_Benchmark/de6-deps/py')]
os.environ['SAM_VECTOR43']=str(root/'dist/vector43.so')
import samcalc_v4_3 as s,gmpy2 as g
assert __debug__
r=random.Random(43)
for n in range(1,82):
 a,b=([r.randint(-1000000,1000000) for _ in range(k)] for k in (n,84-n))
 assert s._integer_convolution(a,b,83,'ntt')==s._python43(a,b,83,'direct')
 x,y=r.getrandbits(8*n),-r.getrandbits(8*(83-n))
 assert s.large_product(x,y,'ntt')==x*y
for n in (8192,32768):
 a,b=([r.randrange(-100,101) for _ in range(n)] for _ in range(2))
 t=time.perf_counter();z=s._integer_convolution(a,b,2*n-1,'auto');u=time.perf_counter()
 v=s._python43(a,b,2*n-1,'packed');w=time.perf_counter()
 assert z==v
 print('coefficients',n,'ntt',u-t,'packed',w-u)
print('operand bytes, python, SAM transform, GMP (seconds)')
for n in (32768,131072,262144,524288):
 a,b=[r.getrandbits(n*8-1)|(1<<(n*8-1)) for _ in range(2)]
 x,y=g.mpz(a),g.mpz(b)
 expected=x*y
 ops=[lambda:a*b,lambda:s.large_product(a,b,'ntt'),lambda:x*y]
 times=[[] for _ in ops]
 for i in range(3):
  for j in range(3):
   k=(i+j)%3;t=time.perf_counter();v=ops[k]();times[k].append(time.perf_counter()-t)
   assert v==expected
 print(n,*map(statistics.median,times))
