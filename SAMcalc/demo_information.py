"""Run locally with python3 -B demo_information.py."""
import samcalc_v3_5 as s
from itertools import product

policies = []
for q in (2,3,5):
    reader=s.ProjectionRank([(x,y,(x+y)%q) for x,y in product(range(q),repeat=2)],q)
    r=reader.solve([0,1],[2],[1,2],expand=True)
    print(q*q,'worlds, rank profile',reader.profile,'cost',r['cost'],
          'verified',r['strategy'].verify())
    policies.append(r['policy'])
assert policies[0]==policies[1]==policies[2]
print('One shared abstract policy for three different alphabets')
r=s.quarter_recover(['1/2','5/8','9/16'])
print('Four-bin heights',*[str(x) for x in r['solution']])
print('First 1024-bin experiment needs',len(s.quarter_schedule(1024)),'exact settings')
c=s.cactus_price([(0,1),(1,2),(2,0),(0,3),(3,4),(4,5),(5,0)])
p=c['phase'].plan()
print('Five substitutions:',p['cost'],'after 5 spanning reads, total',c['cost'],'states',p['states'])
print(s.lean_catalog('Grid.sufficient')[0]['statement'])
