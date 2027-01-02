"""Independent finite check of the reviewed counts, separate from Lean proofs."""
from itertools import permutations,combinations
from functools import lru_cache
routes=dict(L=4,P=3,H=9,W=17)
pol=[''.join(p) for k in range(5) for p in permutations(routes,k)]
def choose(p,m):
 return next((a for a in p if routes[a]&m==routes[a]),'-')
table={p:tuple(choose(p,m) for m in range(32)) for p in pol}
assert len(set(table.values()))==len(pol)==65
for t,want in [('LPHW',[0,16,20,22,23]),('P',[0,8,8,8,8])]:
 agree=[frozenset(p for p in pol if table[p][m]==table[t][m]) for m in range(32)]
 @lru_cache(None)
 def cover(s):
  return sum(r!='-' and s<=agree[i] for i,r in enumerate(table[t]))
 for k in range(5):
  result=max((cover(frozenset(pol).intersection(*(agree[i] for i in masks))),-sum(i.bit_count() for i in masks),masks) for masks in combinations(range(32),k))
  assert result[0]==want[k]
  print(t,k,result[0],-result[1],result[2])
cost=0
for p in pol:
 candidates=set(pol)
 mask=31
 for k in range(1,5):
  r=choose(p,mask)
  candidates={q for q in candidates if choose(q,mask)==r}
  if candidates=={p}:break
  mask &= ~dict(L=4,P=2,H=8,W=16)[r]
 assert candidates=={p} and k==min(len(p)+1,4)
 cost+=k
assert cost==237
print('Adaptive',cost)
fixed={3,4,9,17,7,13,21,11,19,25}
assert len({tuple(table[p][i] for i in sorted(fixed)) for p in pol})==65
# Each required route subset has a pair differing only on probes exposing exactly that subset.
for m in fixed:
 live={i for i in range(32) if tuple(choose(r,m) for r in routes)==tuple(choose(r,i) for r in routes)}
 assert any({i for i in range(32) if table[p][i]!=table[q][i]}==live for p,q in combinations(pol,2))
print('Fixed',len(fixed)*len(pol))
