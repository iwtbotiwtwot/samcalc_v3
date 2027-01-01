import sys,json,itertools,collections,random
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'SAMcalc'))
import samcalc_v4_3 as s
assert __debug__
prod=itertools.product
scans={}
for w in prod([-1,1],repeat=8):
 r=s.face_scan(w[:4],w[4:])
 t=tuple(r['trits'])
 assert r['value']==sum(x*3**i for i,x in enumerate(t))
 assert tuple(x+y for x,y in zip(t,r['agreement']))==w[:4]
 assert tuple(y-x for x,y in zip(t,r['agreement']))==w[4:]
 scans[t]=r
for keys in [('wheel',),('wheel','quarter')]:
 print(keys,collections.Counter(collections.Counter(tuple(r[k] for k in keys) for r in scans.values()).values()))
assert len(scans)==81 and len({(r['wheel'],r['quarter']) for r in scans.values()})==81
print('All 256 configurations')
for q in range(2,10):
 for x in prod([0,1],repeat=q):
  got=s.pilot_decode(q,s.pilot_measure(x))
  assert got==([x] if len(set(x))==2 else [(0,)*q,(1,)*q]),(x,got)
print('1020 pilots')
for n in range(1,5):
 for m in range(1,8):
  words=[s.signed_readings(x,m) for x in prod([-1,0,1],repeat=n)]
  delta=[list(map(lambda a,b:abs(a-b),x,y)) for i,x in enumerate(words) for y in words[:i]]
  for e in range(m):
   gap=min(sorted(row)[m-e-1] for row in delta)
   assert s.recovery_margin(n,m,e)['gap']==gap,(n,m,e,gap)
  for limits in [[0]*m,[None if i%3==1 else 2*i for i in range(m)],[1]*m]:
   hist=[0]*(1+sum(t!=None for t in limits))
   for row in delta:hist[sum(t!=None and x>t for x,t in zip(row,limits))]+=2
   assert s.pair_profile(n,limits)['counts']==hist,(n,m,limits)
print('112 margins and 84 pair profiles')
for i in range(7):
 pairs=list(s.probe_design(3));pairs.pop(i)
 A=s.hidden_modes(3,pairs)['matrix']
 assert s.probe_matrix(A,True)['full']==[i+1]
for n in range(1,7):
 assert s.operator_order(s.hidden_modes(n,[])['matrix'])==n
assert s.observe([[1,0],[0,1]],[0,0],[1,0])['scalar_order']==0
assert [row['scalar_order'] for row in s.family_observations([[1,'w'],[0,1]],[dict(w=0),dict(w=1)],[0,1],[1,0])]==[0,2]
print('Adversaries, degeneracy and family passed')
records=[]
for k,v in list(s.OBS_EXAMPLES.items())+[('gln','@103965:61'),('iroot','513 3')]:
 r=s.experiment_receipt(k+' '+v)
 assert s.replay_experiment(r)
 records.append(r)
(root/'checks/receipts.json').write_text(json.dumps(records,indent=2))
print('10 receipt replays')
from fractions import Fraction as Q
for q in range(2,9):
 for bits in prod([0,1],repeat=q):
  y=[v['mse'] for v in s.sampling_error(bits,range(1,q//2+1))['by_size'].values()]
  e=Q(99,100*q)
  assert s.binary_jumps(q,[x+(-1)**j*e for j,x in enumerate(y)],sum(bits),e)['corrected']==y
try:s.binary_jumps(4,[0,0],0,Q(1,4))
except ValueError:pass
else:raise AssertionError('boundary')
print('508 binary lattice corrections and threshold rejection')
