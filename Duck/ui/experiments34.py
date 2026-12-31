"""Bounded local Duck experiments for SAMcalc 3.4."""
from engine import sc
from itertools import product
import re

EXAMPLES={
    'weights':'1000 17 999999999999','seven':'8','w8':'7 63 125',
    'cyclic':'01101001 4 0','persist':'11101 2','rhword':'64 +',
    'observe':'00 01 10 11 | 0 0 1 1 | 1','strategy':'4 1','bivar':'1 1 | 0 0 1 1 1 2 | 0 0 3 1 1 4'
}

def run(op,raw):
    def num(x,lo=0,hi=10**18):
        if not re.fullmatch('[+-]?[0-9]{1,20}',x) or not lo<=int(x)<=hi:
            raise ValueError(f'Expected an integer from {lo} to {hi}.')
        return int(x)
    def bits(x):
        if not re.fullmatch('[01]{1,256}',x):raise ValueError('Use 1–256 binary digits.')
        return tuple(map(int,x))
    a=raw.split()
    if op=='weights':
        n,k,f=a
        return sc.weight_price(num(n,3,1000000),num(k,2,128),num(f))
    if op=='seven' and len(a) in (1,2):
        g=sc.SevenObserver(num(a[0]))
        if len(a)==2:
            for bit in bits(a[1]):g.answer(bit)
        possible,j=g.read()
        return {'worst case':g.limit,'possible weights':possible,'next site (0–6)':j,'history':g.history}
    if op=='w8' and 3<=len(a)<=4:
        r=sc.w8_records(num(a[0],0,255),[num(x,0,255) for x in a[1:3]],num(a[3],0,8) if len(a)==4 else 0)
        j=r['joint']
        return {'orientations':len(r['orbit']),'individual classes':[x['classes'] for x in r['records']],
                'joint classes':j['classes'],'full recovery':j['recovers_target'],**j['pairs'][0,1]}
    if op=='cyclic':
        word,w,b=a
        return sc.cyclic_records(bits(word),num(w,1),num(b))
    if op=='persist' and 1<=len(a)<=3:
        return vars(sc.PersistenceBlock.read(bits(a[0]),num(a[2]) if len(a)==3 else None).repeat(num(a[1]) if len(a)>1 else 1))
    if op=='rhword' and len(a)==2 and a[1] in ('+','-'):
        d=list(sc.base54_differences(num(a[0],1,256)))
        word=list(sc.persistence_bits(d,1 if a[1]=='+' else -1))
        return {'finite prefix only':''.join(map(str,word)),**vars(sc.PersistenceBlock.read(word)),'differences':d}
    if op=='observe':
        rows,targets,b=raw.split('|')
        rows=rows.split()
        if not 2<=len(rows)<=8 or max(map(len,rows))>5:raise ValueError
        t=sc.ObservationPlan([bits(x) for x in rows],list(map(num,targets.split())))
        b=num(b.strip(),0,1)
        result={'minimal truthful sets':t.minimal_sets()}
        for name in ('fixed','adaptive'):
            p=getattr(t,name)(b,max_states=12000)
            if not t.verify(p,b):raise ArithmeticError('Verification failed.')
            result[name]={k:p[k] for k in ('cost','first','columns','witness') if k in p}
        return result
    if op=='strategy' and 2<=len(a)<=3:
        rows=list(product((0,1),repeat=num(a[0],1,5)))
        t=sc.ObservationPlan(rows,[sum(x)%2 for x in rows])
        p=t.strategy(num(a[1],0,1))
        data=p.dumps()
        q=sc.Strategy.loads(data)
        return {'parity cost':q.plan['cost'],'states searched':p.plan['states'],'saved nodes':len(q.plan['policy']),
                'bytes':len(data.encode()),'verified':q.verify(),'replay':q.replay(bits(a[2]) if len(a)>2 else ()),'policy JSON':data}
    if op=='bivar':
        degree,left,right=raw.split('|')
        def poly(text):
            v=text.split()
            if not v or len(v)%3:raise ValueError
            p={}
            for i in range(0,len(v),3):
                key=(num(v[i]),num(v[i+1]))
                p[key]=p.get(key,0)+num(v[i+2],-10**18)
            return p
        x=sc.bivariate(poly(left),poly(right),tuple(map(num,degree.split())),0)
        return {'exact coefficient':x.lo}
    raise ValueError('Check guide lab.')
