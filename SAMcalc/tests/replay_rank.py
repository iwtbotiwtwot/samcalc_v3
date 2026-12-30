"""Reproduce Run 119 FOUR transfercheck families through public APIs."""
import itertools
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import samcalc_v3_5 as s
from itertools import permutations
elements=list(permutations(range(3)))
mul=[[elements.index(tuple(x[y[i]] for i in range(3))) for y in elements] for x in elements]
inv=[r.index(0) for r in mul]
def ratio(a,b):
    return mul[inv[a]][b]

def bits(m):
    return [i for i in range(m.bit_length()) if m>>i&1]

def check(tag,table,q,tests):
    engine=s.ProjectionRank(table,q)
    count=states=attempts=abstract=0
    for P,T,C in tests:
        T=tuple(T)
        plan=s.ObservationPlan([tuple(row[i] for i in P) for row in table],
                               [tuple(row[i] for i in T) for row in table],C)
        got=plan.adaptive(faults=1,max_states=1000000)
        result=engine.solve(P,T,C,expand=True)
        assert got['cost']==result['cost'] and plan.verify(got,faults=1),(tag,P,T,C)
        attempts+=1
        if result['cost'] is not None:
            obj=result['strategy']
            assert s.Strategy.loads(obj.dumps()).verify()
            count+=1
            states+=len(obj.plan['policy'])
            abstract+=result['states']
    print(tag,count,states,'cases',attempts,'explored rank states',abstract,flush=True)
def suite(n,full=False):
 for m in range(1,1<<n):
  P=tuple(bits(m))
  yield P,range(n),None
  if full or m%3==0:
   yield P,[(m+1)%n],[1+(i*3+m)%5 for i in P]
   yield P,[(m+2)%n,(m+4)%n],[1+(i+m)%3 for i in P]
check('binary',[[((x&i).bit_count()%2) for i in range(1,8)] for x in range(8)],2,suite(7,True))
for q in (3,5):
 check('plane'+str(q),[[x]+[(y+i*x)%q for i in range(q)] for x,y in itertools.product(range(q),repeat=2)],q,suite(q+1,True))
check('S3',[[x,y,ratio(x,y)] for x,y in itertools.product(range(6),repeat=2)],6,suite(3,True))
