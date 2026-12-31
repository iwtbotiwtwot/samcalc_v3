"""Local information experiments."""
from engine import sc
from fractions import Fraction

EXAMPLES={'sumcost':'5 1 2','settings':'8','quarter':'1/2 5/8 9/16','lemmas':'Grid.sufficient','carrymap':''}

def run(op,raw):
    args=raw.split()
    if op=='sumcost':
        q,a,b=map(int,args)
        if not (2<=q<=9 and 1<=min(a,b)<=max(a,b)<=10000):
            raise ValueError('Use q 2–9 and costs 1–10000.')
        rows=[(x,y,(x+y)%q) for x in range(q) for y in range(q)]
        r=sc.ProjectionRank(rows,q).solve([0,1],[2],[a,b],expand=True)
        return {'worlds':q*q,'worst cost':r['cost'],'verified':r['strategy'].verify(),'policy':{str(k):v for k,v in r['policy'].items()}}
    if op=='settings':
        n=int(raw)
        if not 2<=n<=4096:raise ValueError('Use 2–4096 bins.')
        return {'settings':n-1,'lag and turns':sc.quarter_schedule(n)}
    if op=='quarter':
        if not 1<=len(args)<=15 or any(len(t)>64 or set(t)-set('0123456789+-./') for t in args):
            raise ValueError('Use 1–15 rational readings.')
        r=sc.quarter_recover(list(map(Fraction,args)))
        return {'bin heights':list(map(str,r['solution'])),'status':r['heights_status'],'gain':str(r['gain'])}
    if op=='lemmas':
        matches=sc.lean_catalog(*args)
        return {'matches':len(matches),'first 10':matches[:10]}
    if op=='carrymap' and not args:
        return {k:len(v) for k,v in sc.carry_observations().items()}
    raise ValueError
