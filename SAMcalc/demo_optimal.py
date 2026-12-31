"""Two-sided certificates for a single budget and a uniform family."""
import samcalc_v3_6 as sc
from itertools import combinations
import sys
from pathlib import Path

def four():
    columns=[tuple(a if i==b else i for i in range(4)) for a,b in combinations(range(4),2)]
    return sc.ObservationPlan(zip(*columns))

if __name__=='__main__':
    table=four()
    machine=table.safety_policy(1)
    saved=machine.dumps()
    machine=sc.SafetyPolicy.loads(saved)
    print('Controller states',len(machine.moves),'serialized bytes',len(saved))
    for b in range(6):
        receipt=table.certify(b)
        copy=sc.PriceCertificate.loads(receipt.dumps())
        bounds=machine.price_bounds(b)
        assert copy.cost==bounds['lower']==bounds['upper']==2*b+2
        print('b',b,'price',copy.cost,'strategy nodes',len(copy.strategy.plan['policy']),
              'lower nodes',len(copy.lower))
    print('b = 10^100',machine.price_bounds(10**100))
    if '--save' in sys.argv:
        Path('four.safety.json').write_text(saved)
        Path('four.price.json').write_text(table.certify(2).dumps())
