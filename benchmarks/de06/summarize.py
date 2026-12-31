import json,collections,statistics,csv
from pathlib import Path
rows=[json.loads(x) for x in open('samples.jsonl')]
groups=collections.defaultdict(list)
seen={}
for r in rows:
    assert r.get('ok',True)
    if 'ns' not in r:continue
    k=(r['group'],r.get('op',''),r['n'])
    v=r.get('answer',r.get('digits'))
    if v:assert seen.setdefault(k,v)==v
    groups[k+(r.get('tool','Duck' if k[0]=='portable' else 'gmpy2'),)].append(r)
assert sum(len(a) for a in groups.values())==724
with open('results.csv','w') as f:
 w=csv.writer(f,lineterminator=chr(10))
 w.writerow(['group','operation','size','implementation','samples','min_ms','median_ms','max_ms','median_child_peak_KiB'])
 for k,rr in groups.items():
    assert len(rr)=={'warm':6,'decision':6,'portable':3,'cold':3,'formula':1}[k[0]]
    t=[r['ns']/1e6 for r in rr]
    w.writerow([*k,len(t),min(t),statistics.median(t),max(t),statistics.median(r['rssKiB'] for r in rr) if 'rssKiB' in rr[0] else ''])
    if k[2] in [5,1024,10**100] and k[0]!='warm' or k[0]=='portable':print(k[0],str(k[2])[:5],k[3],statistics.median(t))
for op in ['isqrt','power','poly','radical','histogram']:
 print(op,sum(statistics.median(x['ns'] for x in r)<statistics.median(x['ns'] for x in groups[a,b,n,'gmpy2']) for (a,b,n,c),r in groups.items() if b==op and c=='Duck'))
