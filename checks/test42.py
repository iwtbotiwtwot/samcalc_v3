import random,sys,time,json,itertools,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'SAMcalc'))
import samcalc_v4_3 as s
assert __debug__
r=random.Random(124)
for op,v in s.LAB42.items():
 t=s.experiment_receipt(op+' '+v)
 assert s.replay_experiment(t),op
print(len(s.LAB42),'receipt round trips')
b=s.experiment_bundle(['roots x^2-2','roots -2 0 1','smith bad'],inputs={'file':b'\xf0'},checks=[(0,1)])
assert b['body']['checks'][0]['equal'] and s.verify_bundle(json.loads(json.dumps(b)))
b['body']['conventions']['bit_order']='lsb'
assert not s.verify_bundle(b)
for base in (2,3,6,10,54,1000):
 a=1;k=0
 for n,v in enumerate(s.lcm_indices(range(501),base,block=33,bits=4)):
  a=math.lcm(a,n or 1)
  while a>=base**(k+1):k+=1
  assert v==k,(n,v,k)
assert list(s.base54_reference(12))==list(s.base54_differences(12))
t=time.perf_counter();print('LCM 1024',len(list(s.base54_differences(1024))),time.perf_counter()-t)
for i in range(500):
 m,n=r.randint(1,5),r.randint(1,5)
 A=[[r.randint(-10,10) for _ in range(n)] for _ in range(m)]
 z=s.smith(A);d=z['factors']
 assert all(b%a==0 for a,b in zip(d,d[1:]))
 assert all(not any(s._mv42(A,v)) for v in z['kernel'])
 b=s._mv42(A,list(range(n)))
 for mod in (None,12):
  y=s.integer_solve(A,b,mod)
  assert all((u-v)%(mod or 10**20)==0 for u,v in zip(b,s._mv42(A,y['solution'])))
print('500 Smith systems')
for status,A,b,c in [('optimal',[[1,1],[1,0]],[4,2],[3,2]),('infeasible',[[1]],[-1],[1]),('unbounded',[[-1]],[0],[1])]:
 z=s.linear_max(A,b,c);assert z['status']==status and s.verify_lp(A,b,c,z)
for D,a,b in itertools.product(range(-4,5),range(-2,3),range(-2,3)):
 q=[-D,0,1];A=[b,a]
 Z=s.curvature_scan(q,A,31)['numerators']
 for p,(h,d) in enumerate(s.higher_series(q,A,31)):
  if p in Z:assert h[0]%p==Z[p][0] and all(x%p==0 for x in h[1:]),(p,D,a,b,h,Z[p])
print('225 curvature families')
for j in (1,2,3):
 assert len(set((s._archive42(i)[0],s._archive42(i)[j],i//2048 if j!=1 else 0) for i in range(8192)))==8192
print('archive 39/13 and clock',len(s._clockmap42()))
for n in range(2,25):
 w=r.choices([0,1],k=n)
 assert s.pilot_reference(w)==s.pilot_measure(w)
for n in (4,8,16,32,64,128,256,512,1024,2048):
 w=[0]+r.choices([0,1],k=n-1);word=''.join(map(str,w))
 t=time.perf_counter();P=s.variance_profile(w,'8');dt=time.perf_counter()-t
 out=s.noisy_pilot(P)
 assert word in out.pop('candidates')
 if n<=1024:
  plan=s.two_scan(s.variance_profile(w),s.variance_profile(w,'marker'))
  assert word in plan['histories']
 if n>=1024:print('FFT',n,dt,out)
for q in [32,64,128,256,512,1024]:
 for f,e in itertools.product(range(3),repeat=2):s.contact_budget(q,f,e,schedule=True)
assert s.contact_budget(1024)['fixed']==174 and s.contact_budget(1024,1)['feedback']==15
print('PASS')
from collections import Counter,defaultdict
d=defaultdict(list)
for x in itertools.product((-1,0,1),repeat=8):
 z=x+x;d[tuple((2*z[i+2]-2*z[i]-z[i+3])%7 for i in range(8))].append(x)
assert Counter(map(len,d.values()))=={1:6169,2:184,3:8}
for k,v in d.items():
 z=s.ring_candidates(k)
 assert z['histories']==list(map(list,v))
 if len(v)>1:assert z['next'] is not None
print('6561 ring histories')
for h in (5,10):
 w=tuple(int(any(t%(4<<j)==1<<j for j in range(h-1))) for t in range(2**h))
 z=s.two_scan(s.variance_profile(w),s.variance_profile(w,'marker'))
 print('joint',len(w),len(z['histories']),z['contacts'])
 assert len(z["contacts"])<=h-3
 atoms=[(j,(4,1,7,9)[j%4]*16**(j//4-1)) for j in range(4,h+1)]
 w=[int(any(t%(1<<j) in (v,(1<<(j-1))-v) for j,v in atoms)) for t in range(2**h)]
 z=s.two_scan(s.variance_profile(w),s.variance_profile(w,"marker"))
 print("sharp joint",len(w),len(z["histories"]),z["contacts"])
 assert len(z["contacts"])==h-3
 a=z['reports'][0];t=[None,(-1,-1),a[0],a[0],*a[1:]]
 assert s.follow_plan(z,t,1,1)['possible']==z['histories'][:1]
print('full tests PASS')
for n in (2,4,8):
 groups=defaultdict(list)
 for bits in itertools.product((0,1),repeat=n-1):
  w=(0,)+bits
  groups[tuple(s.variance_profile(w)),tuple(s.variance_profile(w,'marker'))].append(''.join(map(str,w)))
 for (a,b),v in groups.items():assert s.two_scan(a,b)['histories']==v
for k in range(70):
 p=[1];expected=[]
 for a in sorted(r.sample(range(-8,9),r.randrange(1,5))):
  m=r.randint(1,4);expected.append((a,a,m))
  for _ in range(m):p=s._pmul42(p,[-a,1])
 assert [(e['lower'],e['upper'],e['multiplicity']) for e in s.real_roots(p)]==expected
assert s.real_roots([1,0,1])==[]
for z in s.real_roots([-2,0,1]):
 assert z['upper']-z['lower']<=s._F42(1,10**12) and (z['upper']**2-2)*(z['lower']**2-2)<=0
for n in (16,64,512,2048):
 w=r.choices([0,1],k=n)
 p=s.variance_profile(w,'8')
 e=s._F42(1,300);out=s.noisy_pilot([v+r.choice([-e,e]) for v in p],e)
 assert ''.join(map(str,w)) in out['candidates']
print('Small exhaustive two-scan, repeated root and noisy FFT checks PASS')
