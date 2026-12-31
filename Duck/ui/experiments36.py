"""Bounded SAMcalc 3.6 experiments for Duck."""
from itertools import combinations
import re
from engine import sc

EXAMPLES={'certify':'2','controller':'10^100','cube':'0110','resonance':'1 100 0'}

def four():
    cols=[tuple(a if i==b else i for i in range(4)) for a,b in combinations(range(4),2)]
    return sc.ObservationPlan(zip(*cols))

def run(op,raw,integer):
    groups=[x.split() for x in raw.split('|')]
    if op=='cube':
        if not re.fullmatch('[0-9]{1,512}',raw):
            raise ValueError('Use 1–512 target digits, length a power of two.')
        ids=sc.cube_labels(raw)
        return {'vertices':len(ids),'components':len(set(ids)),'component of each vertex':ids}
    if op=='resonance':
        if len(groups)!=1 or len(groups[0]) not in (2,3):
            raise ValueError('Use c b and optional slack.')
        return sc.resonant_rounds(*(integer(x,0) for x in groups[0]))
    if len(groups[0])!=1:
        raise ValueError('Start with the number of false replies allowed.')
    if op=='controller':
        b=integer(groups[0][0],0)
        if len(groups)>2 or len(groups)==2 and not groups[1]:
            raise ValueError('Use one optional group of replies.')
        replies=[integer(a,0,3) for a in groups[1]] if len(groups)==2 else []
        t=four()
        receipt=t.safety_policy(1).dumps()
        policy=sc.SafetyPolicy.loads(receipt)
        action=policy.replay(b,replies)
        result={'problem':'Four identities, six pair-merging sensors','states':len(policy.moves),
                'verified':policy.verify(),**policy.price_bounds(b),'paid':action['paid']}
        if 'column' in action:
            j=action['column']
            result.update({'next sensor':j,'reply by identity':[r[j] for r in t.rows]})
        else:
            result['identity']=action['target']
        result['controller JSON']=receipt
        return result
    b=integer(groups[0][0],0,5 if len(groups)==1 else 2)
    if len(groups)==1:
        t=four()
    elif len(groups)==4:
        _,words,goals,costs=groups
        if not 2<=len(words)<=8 or any(not re.fullmatch('[0-9]{1,6}',x) for x in words):
            raise ValueError('Use 2–8 rows of 1–6 digits each.')
        t=sc.ObservationPlan([tuple(map(int,w)) for w in words],goals,[integer(c,1,10000) for c in costs])
    else:
        raise ValueError('Use faults alone or faults | rows | targets | costs.')
    proof=t.certify(b,max_states=12000)
    receipt=proof.dumps()
    copy=sc.PriceCertificate.loads(receipt)
    action=copy.strategy.replay()
    return {'minimum worst-case cost':copy.cost,'verified':copy.verify(),
            'winning states':len(copy.strategy.plan['policy']),'blocking states':len(copy.lower),
            'first sensor':action.get('column'),'certificate JSON':receipt}
