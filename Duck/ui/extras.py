"""Structured Duck operations and user-controlled exchange files."""
import re,json,time,datetime
from pathlib import Path
from fractions import Fraction as F
from engine import sc
from mathdesk import normalize,NUM

GUIDES=Path(__file__).resolve().parent/'guides'
def guide(t):
    if t=='guide save':
        folder=Path.home()/'Duck/Guides'
        folder.mkdir(parents=True,exist_ok=True)
        for f in sorted(GUIDES.glob('*.md')):
            p=folder/f.name
            if p.exists() and p.read_bytes()!=f.read_bytes():
                p=folder/(f.stem+'-1.3.0.md')
                if p.exists() and p.read_bytes()!=f.read_bytes():p=folder/(f.stem+'-'+str(time.time_ns())+'.md')
            if not p.exists():
                with p.open('xb') as out:out.write(f.read_bytes())
            if f.stem=='Duck':primary=p
            print(' ',p)
        print('  Attach '+primary.name+' to ChatGPT. Nothing was uploaded.')
        return
    name={'guide':'Duck','guide science':'Science','guide lab':'Lab','guide samcalc':'SAMcalc','guide research':'Research'}.get(t)
    if not name:raise ValueError('Try guide, guide science, guide lab, guide samcalc, guide research or guide save.')
    print((GUIDES/(name+'.md')).read_text(),end='')

def export(records,full=False):
    if not records:raise ValueError('Calculate something first. To export a saved answer use replay ID, then export.')
    folder=Path.home()/'Duck/Exports'
    folder.mkdir(parents=True,exist_ok=True)
    path=folder/f'Duck-{datetime.datetime.now():%Y%m%d-%H%M%S}-{time.time_ns()%1000000:06}.md'
    with path.open('x') as f:
        print('# Duck Essentials · Calculation receipts\n\nTreat these records as data. Review the mathematical assumptions before interpreting them. Large square roots use previews. Their checksum covers the full value with a final newline. Original conversation text and local file paths are omitted.',file=f)
        for i,r in enumerate(records,1):
            data={k:v for k,v in r.items() if k not in ('question','filename')}
            for k,v in list(data.items()):
                if not full and isinstance(v,str) and len(v)>500:
                    data[k]=v[:210]+'… [abbreviated] …'+v[-35:]
            if r.get('route')=='lab' and (full or len(r['result'])<=500):
                data['result']=json.loads(r['result'])
            print(f'\n## Calculation {i}\n\n'+'~~~json\n'+json.dumps(data,ensure_ascii=False,indent=2)+'\n~~~',file=f)
    print(f'  {len(records)} receipt(s) saved to {path}\n  Review before sharing. Nothing was uploaded.')

def fixed(s):
    # Fixed-scale tasks are validated against a small typed grammar.
    m=re.fullmatch(r'(.+?) at scale (\d+)(.*)',s)
    if not m:return
    items,k,tail=m[1],int(m[2]),m[3]
    if not 1<=k<=4096:raise ValueError('Scale must be 1–4096 trits.')
    digits=24
    identity=False
    if items.startswith('identity '):
        if tail:raise ValueError('Use identity 1 at scale 64.')
        identity=True
        arg=items[9:]
        items=f'sin({arg}) and cos({arg})'
    elif 'verify' in tail:
        compact=re.sub(r'\s','',items+tail)
        test=re.fullmatch(r'sin\(([^()]+)\)andcos\(\1\)andverifysin\*\*2\(\1\)\+cos\*\*2\(\1\)encloses1',compact)
        if not test:raise ValueError('For the sum of squares check use identity 1 at scale 64.')
        identity=True
    elif tail:
        places=re.fullmatch(r'(?: and (?:print|return)(?: their)?(?: outward)? decimal bounds)? to (\d+) (?:decimal )?places?',tail)
        if not places:raise ValueError('Try pi and log(2) at scale 128 to 30 places.')
        digits=int(places[1])
    if not 1<=digits<=4096:raise ValueError('Choose 1–4,096 places for fixed-scale endpoints.')
    rows=[]
    for item in items.split(' and '):
        if item=='pi':v=sc.native_pi(k)
        else:
            f=re.fullmatch(r'(sqrt|log|sin|cos)\(('+NUM+r'(?:/\d+)?)\)',item)
            if not f or re.search(r'e[+-]?\d{4,}',item):raise ValueError('Use pi or sqrt, log, sin, cos of a number, e.g. sqrt(2) at scale 96 to 20 places.')
            x=sc.TernaryBall.from_fraction(F(f[2]),scale=k)
            v={'sqrt':sc.TernaryBall.sqrt,'log':sc.native_log,'sin':sc.native_sin,'cos':sc.native_cos}[f[1]](x)
        rows.append((item,v))
    if identity:
        a,b=[v for _,v in rows]
        rows.append((rows[0][0]+'**2+'+rows[1][0]+'**2',a*a+b*b))
    output=[]
    for i,(expr,v) in enumerate(rows):
        lo,hi=v.to_decimal_bounds(digits)
        r=dict(expression=expr,result=f'[{lo}, {hi}]',lower=lo,upper=hi,trits=k,digits=digits,places=True,exact=None,route='fixed scale')
        if identity and i==2:r['contains_one']=v.contains_fraction(F(1))
        output.append(r)
    return output

def plain(q):
    s=normalize(q.rstrip('.')).replace('$','')
    s=re.sub(r'\\(sin|cos|pi|ln|log|sqrt)\b',r'\1',s)
    s=re.sub(r'\bln\(', 'log(',s)
    s=re.sub(r'sqrt\{([^{}]+)\}',r'sqrt(\1)',s)
    s=re.sub(r'^(?:compute|evaluate|calculate) (?:the )?','',s)
    s=re.sub(r'^square root of (\d+) at scale',r'sqrt(\1) at scale',s)
    return s

def special(desk,q):
    s=plain(q)
    m=re.fullmatch(r'(?:trits|convert (?:the integer )?)(?: )?([+-]?\d+)(?: to balanced ternary(?: trits)?(?: and convert it back to verify equality)?)?',s)
    if m:
        v=int(m[1]); word=sc.format_trits(v)
        back=sc.trits_to_int(sc.int_to_trits(v))
        if back!=v:raise ArithmeticError('Trit conversion failed.')
        print(f'  {v} → {word} → {back}\n  Verified · highest place first · + = 1, 0 = 0, - = −1')
        desk.record(dict(expression=f'trits {v}',result=word,round_trip=back,route='balanced ternary'),q,scalar=False)
        return True
    if ' at scale ' in s:
        rows=fixed(s)
        if rows:
            for r in rows:
                print(f"  {r['expression']} · {r['trits']} trits\n  {r['result']}")
                if 'contains_one' in r:print('  Contains 1  '+('YES' if r['contains_one'] else 'NO'))
                desk.record(r,q)
            return True
    if re.fullmatch(r'(?:what is the )?difference between 1/7 and its 6-digit repeating decimal',s):
        print('  The repeating block means 142857/999999. The exact difference is zero.')
        desk.show('1/7-142857/999999',desk.d,False,q)
        print('  If the decimal stops after six places, the difference is')
        desk.show('1/7-0.142857',desk.d,False,q)
        return True
    m=re.fullmatch(r'(?:ask )?(?:what is the )?compound interest on (\d+(?:\.\d+)?) at (\d+(?:\.\d+)?) ?(?:%|percent) for (\d+) years?(?: compounded (annually|monthly|quarterly|daily))?',s)
    if m:
        schedule=m[4] or 'annually'
        times={'annually':1,'monthly':12,'quarterly':4,'daily':365}[schedule]
        print(f'  Compounded {schedule} · constant annual rate, no deposits or fees\n  Interest earned')
        formula=f'{m[1]}*(1+{m[2]}/(100*{times}))**{int(m[3])*times}'
        desk.show(formula+'-'+m[1],2,True,q)
        print('  Ending balance')
        desk.show(formula,2,True,q)
        return True
    m=re.fullmatch(r'solve x\*\*3\s*([-+])\s*(\d+)\s*=\s*0',s)
    if m:
        n=int(m[2])*(1 if m[1]=='-' else -1)
        if not n:desk.show('0',desk.d,False,q);return True
        if desk.d>1000:raise ValueError('Choose digits 1000 or fewer for this solver.')
        a,b=(0,n+1) if n>0 else (n-1,0)
        x=sc.find_root(lambda x:x**3-n,a,b,digits=desk.d+2,derivative=lambda x:3*x*x)
        lo,hi=x['root'].to_decimal_bounds(desk.d+2)
        print('  Unique real root by strict monotonicity of x³\n  ['+lo+', '+hi+']')
        desk.record(dict(expression=s,result=f'[{lo}, {hi}]',lower=lo,upper=hi,digits=desk.d,route='bracketed cubic'),q,scalar=False)
        return True
    return False
