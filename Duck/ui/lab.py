"""Bounded, local research commands. Operands are literal data only."""
import re
from fractions import Fraction as F
from engine import sc

EXAMPLES = {
    'historyof':'35/54', 'forecast':'UUDU', 'ambiguity':'0101010101',
    'clockrates':'1/2 5/8 9/16', 'jumps':'8 1/4 1/2 3/4 1',
    'sensors':'1 0 0 0 0 0 0 1', 'capacity':'49',
    'floorsum':'1000 7 3 -2', 'moment':'100 7 3 -2 1 2',
    'multiply':'1 -1 0 1 | 1 0 -1 1', 'poly':'1 -2 1 | 0 1/3 1 2',
    'recurrence':'0 1 ; 1 1 | 0 1',
    'spectrum':'96', 'bands':'8 1/12 1/3 -1/9 1/9',
    'readings':'+0-+', 'recover':'4 1 1 | 30 999 -34 36',
    'walk':'9 15 3', 'period':'9 2', 'risk':'80', 'poisson':'2 0 1 3',
    'probability':'1/2 120', 'phase':'0 3 6', 'angle':'1 -1',
    'carry':'1 0', 'states':'', 'decode':'+0-', 'trits':'7 width 4',
    'split':'1 2 3 4', 'plan':'2 | 1 2 3 4 5', 'roundingplan':'1/3 3/2 7/6',
    'sample':'1010 1 2 4', 'update':'0 yes 1/5 | 1 1', 'faults':'3 0 | 0 no ; 1 yes'
}

import experiments34
import experiments35
import experiments36
EXAMPLES.update(sc.EXPERIMENTS)
EXAMPLES.update(experiments36.EXAMPLES)
EXAMPLES.update(experiments35.EXAMPLES)
EXAMPLES.update(experiments34.EXAMPLES)

def menu():
    print('  SAMcalc 4.3.0   /   experiments     ·     guide lab for syntax and limits')
    items=[(k+' '+v).strip() for k,v in EXAMPLES.items()]
    for a,b in zip(items[::2],items[1::2]+['']):
        print(f'    {a:39} {b}')
    print('  Each line is a separate input. Use export last to share the latest result.')

def integer(t,low=None,high=None):
    m=re.fullmatch(r'(-?\d+)(?:\^(\d+))?',t)
    if not m or len(m[1])>250 or int(m[2] or 1)>1000:
        raise ValueError('Use integers or powers such as 10^100.')
    x=int(m[1])
    if m[2]:
        if abs(x)>100:raise ValueError('Use a power base up to 100.')
        x=x**int(m[2])
    if (low is not None and x<low) or (high is not None and x>high):
        raise ValueError('Outside command limits. See guide lab.')
    return x

def rational(t):
    if not re.fullmatch(r'[+-]?\d+(?:/\d+|\.\d+)?',t):
        raise ValueError('Use a signed integer, fraction or decimal.')
    return F(t)

def word(t):
    if not re.fullmatch('[+0-]{1,128}',t): raise ValueError('Use +, 0 and - only.')
    return tuple(' -0+'.index(x)-2 for x in t)

def reply(t):
    if t not in ('yes','no'):raise ValueError('Use yes or no.')
    return t=='yes'

def run(text,digits):
    parts=text.split(maxsplit=1)
    op=parts[0]
    if op not in EXAMPLES or (op=='multiply' and '|' not in text) or op=='trits' and 'width' not in text:return
    raw=parts[1] if len(parts)>1 else ''
    if op in sc.EXPERIMENTS:return sc.experiment(text,digits)
    if op in experiments36.EXAMPLES:return experiments36.run(op,raw,integer)
    if op in experiments35.EXAMPLES:return experiments35.run(op,raw)
    if op in experiments34.EXAMPLES:return experiments34.run(op,raw)
    a=raw.split()
    places=min(digits,100)
    scale=max(96,3*places+32)
    def interval(b):
        lo,hi=b.to_decimal_bounds(places)
        return f'[{lo}, {hi}]'
    def scaled(b):
        l,h,e=b.scientific(places)
        return f'[{l}, {h}] × 10^{e}'
    def pair():
        l,r=raw.split('|')
        if not l.strip() or not r.strip():raise ValueError
        return l.split(),r.split()
    def nums(xs):
        if not 1<=len(xs)<=64:raise ValueError
        return list(map(rational,xs))
    def heading(k):
        return ' '.join(str(x) for x in k)
    if op=='forecast' and len(a)==1 and len(raw)<=128:
        return {'reversal probability':sc.turn_probability(raw.upper())}
    if op=='historyof' and len(a)==1:
        return {'possible histories':sc.turn_history(rational(raw))}
    if op=='ambiguity' and len(a)==1:
        return {'maximum histories':sc.schedule_ambiguity(raw)}
    if op=='clockrates' and len(a)<=31:
        return sc.clock_rates(nums(a))
    if op=='jumps' and a:
        return sc.jump_correlations(integer(a[0],2,64),nums(a[1:]))
    if op=='sensors' and 1<=len(a)<=64:
        return {'capacity':sc.sensor_capacity([integer(v,0) for v in a])}
    if op=='capacity' and len(a)==1:
        return {'ordered one-lie capacity (table)':sc.one_lie_capacity(integer(raw,0,49))}
    if op in {'forecast','historyof','ambiguity','clockrates','jumps','sensors','capacity'}:
        raise ValueError('Check the input size in guide lab.')
    if op=='floorsum' or op=='moment':
        n,m,u,v=map(integer,a[:4])
        if op=='floorsum' and len(a)==4:
            return {'sum':sc.floor_sum(n,m,u,v)}
        if op!='moment':raise ValueError
        i,j=[integer(x,0,6) for x in a[4:]]
        if i+j>6:raise ValueError
        return {'sum':sc.floor_moments(n,m,u,v,i+j)[i,j]}
    if op in ('multiply','poly','recurrence'):
        l,r=pair()
        if op=='multiply':
            if max(len(l),len(r))>128:raise ValueError
            return {'coefficients':sc.packed_product(list(map(integer,l)),list(map(integer,r)))}
        if op=='poly':
            points=nums(r)
            return {'values':[str(x)+' → '+interval(y) for x,(_,y) in zip(points,sc.polynomial_batch(nums(l),points,places))]}
        matrix=[nums(row.split()) for row in raw.split('|')[0].split(';')]
        if len(matrix)>12:raise ValueError
        result=sc.transfer_recurrence(matrix,nums(r))
        return {'order':result['order'],'weights':heading(result['weights']),
                'vectors':[heading(v) for v in result['vectors']]}
    if op in ('spectrum','bands'):
        if op=='spectrum':
            n,=a
            n=integer(n,4,1024)
            counts=sc.alternating_counts(n)
        else:
            n=integer(a[0],1,96)
            ends=nums(a[1:])
            if len(ends) not in (2,4) or any(abs(x)>1 for x in ends):raise ValueError
            from math import lcm
            if lcm(*(x.denominator for x in ends))>36:raise ValueError
            plan=sc.BandPlan(list(zip(ends[::2],ends[1::2])))
            counts=plan.counts([i%len(plan.bands) for i in range(n)])
        best=next(i for i,v in enumerate(counts) if v)
        return {'population':sum(counts),'minimum misses':best,'best words':counts[best],
                'counts by misses':counts}
    if op=='readings':
        w,=a
        return {'channels':sc.signed_readings(word(w))}
    if op=='recover':
        l,r=pair()
        n,e,f=l
        n=integer(n,1,16)
        if not 1<=len(r)<=2*n:raise ValueError
        out=sc.recover_word(n,[None if v=='?' else integer(v) for v in r],integer(e,0),integer(f,0,len(r)))
        out['decision']='unique' if out['feasible']==1 else 'ambiguous' if out['feasible'] else 'inconsistent'
        return out
    if op=='walk' or op=='period':
        m=integer(a[0],1,729)
        k=integer(a[-1],1,64)
        if op=='period' and len(a)==2:
            start,period=sc.pulse_period(sc.walk_summary(m,[]),k)
            return {'onset':start,'period':period}
        if op!='walk' or len(a) not in (3,6):raise ValueError
        row=tuple(map(integer,a[3:])) or (0,0,1)
        return sc.walk_digits(m,{row:integer(a[1],1,10**100)},k)
    if op=='risk' or op=='probability':
        if op=='risk':
            b,=a
            b=integer(b,0,256)
            p,q=sc.probability_pair([1]+[2]*b+[0]*b,scale+2*b+32)
        else:
            x,t=a
            if not re.fullmatch('[012]{1,512}',t):raise ValueError
            p,q=sc.probability_pair(map(int,t),scale+len(t)+32,rational(x))
        return {'success':scaled(p),'failure':scaled(q)}
    if op=='poisson':
        if not 2<=len(a)<=33:raise ValueError
        cuts=[integer(x,-1,5000) for x in a[1:]]
        x=rational(a[0])
        if x>5000:raise ValueError
        return {'P(X > k)':[f'{k} → {interval(b)}' for k,b in zip(cuts,sc.poisson_tails(x,cuts,scale))]}
    if op=='phase':
        if not a:raise ValueError
        z=sum(sc.Phase9.root(integer(x)) for x in a)
        return {'basis':heading(z.coeffs),'exact zero':z.is_zero(),'real':interval(z.ball(scale).re),'imaginary':interval(z.ball(scale).im)}
    if op=='angle':
        y,x=nums(a)
        return {'radians':interval(sc.native_atan2(y,x,scale))}
    if op=='states' and not a:
        return {'3-4-5 rotation states':len(sc.carry_table()[0])}
    if op=='carry':
        x,y=map(integer,a)
        c,out=sc.carry_step(sc.GaussianRational.from_ints(0),(x,y))
        return {'emitted (re im)':heading([out.re,out.im]),'carry (re im)':heading([c.re,c.im])}
    if op=='trits':
        x,tag,w=a
        if tag!='width':raise ValueError
        return {'trits':sc.format_trits(integer(x),integer(w,1,4096))}
    if op=='decode':
        t,=a
        return {'integer':sc.trits_to_int(word(t)[::-1])}
    if op=='split':
        return sc.posterior_query(nums(a))
    if op=='plan':
        l,r=pair()
        if len(r)>32:raise ValueError
        depth,=l
        cost,tree=sc.decision_tree(nums(r),integer(depth,0,16))
        return {'expected remaining':cost,'tree':tree}
    if op=='roundingplan':
        return sc.rounding_schedule(nums(a))
    if op=='sample':
        if not re.fullmatch('[01]{1,256}',a[0]) or not 2<=len(a)<=33:raise ValueError
        return sc.sampling_error(list(map(int,a[0])),list(map(integer,a[1:])))
    if op=='update':
        l,r=pair()
        cut,ans,flip=l
        return {'posterior':sc.update_threshold(nums(r),integer(cut),reply(ans),rational(flip))}
    if op=='faults':
        l,r=pair()
        size,budget=map(integer,l)
        if size>1000:raise ValueError
        replies=[(integer(i),reply(y)) for i,y in (x.split() for x in raw.split('|')[1].split(';'))]
        return {'possible indices':sc.bounded_replies(size,replies,budget)}
    raise ValueError


def receipt(text,digits):
    import json
    op=text.split()[0]
    if op not in EXAMPLES or (op=='multiply' and '|' not in text) or op=='trits' and 'width' not in text:return
    try:
        data=run(text,digits)
    except (IndexError,ValueError,ZeroDivisionError,TypeError) as err:
        raise ValueError(f'{op} · {str(err) or "Check the inputs."}  Try {op} {EXAMPLES[op]}') from None
    result=json.dumps(data,ensure_ascii=False,default=str)
    if len(result)>1500000:raise ValueError('Result too large for a receipt. Try a smaller experiment.')
    return dict(expression=text,route='lab',digits=digits,result=result)

def display(r):
    import json
    for key,value in json.loads(r['result']).items():
        line=value if isinstance(value,str) else json.dumps(value,ensure_ascii=False)
        if len(line)>260:
            line=line[:135]+' … '+line[-65:]+'  (export full for all entries)'
        print('  '+key+'  '+line)
