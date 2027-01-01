import sys,json,collections,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'SAMcalc'))
import samcalc_v4_3 as s
groups=collections.defaultdict(list)
for w in itertools.product([-1,1],repeat=8):
 r=s.face_scan(w[:4],w[4:])
 assert r["work"]==s.WorkRegister.work_integer(r["trits"])
 for ring,key in [(w[:4],"upper_Q"),(w[4:],"lower_Q")]:
  z=s.OctahedronTile.ring_invariants(ring)[2]
  assert [z.re,z.im]==r[key]
 groups[r['wheel'],tuple(r['upper_Q']),tuple(r['lower_Q'])].append(w)
def word(w):return ''.join('+' if i==1 else '-' for i in w)
result={}
for key,ws in groups.items():
 assert s.face_candidates(*key)==list(map(word,ws))
 assert len({tuple(s.face_scan(w[:4],w[4:])['trits']) for w in ws})==1
for i,j in itertools.combinations(range(8),2):
 n=sum(len({(w[i],w[j]) for w in ws}) for ws in groups.values())
 assert (n==256)==(i%2!=j%2)
 result[str((i,j))]=n
for key,ws in groups.items():
 for w in ws:assert s.face_candidates(*key,{0:w[0],1:w[1]})==[word(w)]
print(json.dumps(dict(fibres=dict(collections.Counter(map(len,groups.values()))),records=result),indent=2))
