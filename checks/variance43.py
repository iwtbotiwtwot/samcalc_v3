import sys,os,time,random,statistics
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'SAMcalc'))
import samcalc_v4_3 as s
rng=random.Random(43)
for n in (1024,2048,4096):
 w=rng.choices([0,1],k=n)
 def run():
  tt=[]
  for _ in range(7):
   t=time.perf_counter();p=s.variance_profile(w,'11');tt.append(time.perf_counter()-t)
  return p,statistics.median(tt)
 os.environ.pop('SAM_VECTOR43',None)
 x,a=run()
 os.environ['SAM_VECTOR43']=str(root/'dist/vector43.so')
 y,b=run()
 assert x==y
 print(n,'packed',a,'vector',b,'ratio',a/b)
for a in (2**31-1,10**40):
 v=[a]*64
 assert s._integer_convolution(v,v,127,'auto')==s._python43(v,v,127,'direct')
print('overflow fallback passed')
