"""Duck Essentials · local Duck build"""
import sys,os
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
sys.path.insert(1,str(ROOT.parent))
import re, argparse, json, datetime, signal, resource, subprocess
from mathdesk import calculate,parse,validate,graph,normalize,NUM
from di import MODEL,EXE
import exchange, extras, lab
os.umask(0o077)
VERSION='Duck Essentials 1.3.0 · duck · SAMcalc 4.3.0'
STATE=Path.home()/'.local/state/duck'
LOG=STATE/'history.jsonl'
HELP="""  WORK WITH YOUR LLM
    guide            guide samcalc    guide research     guide save
    guide lab        guide science     export last      export full        export
    Attach Duck.md in ChatGPT. Use export full for complete lab tables.

  PLAY ONE LIE
    guess     guess 30     guess levels     guess explain
    Pick a secret number. Answer yes or no. You may lie once.

  EXPLORE SAMcalc 4.3.0
    contactdemo 1024      roots x^2*(x-1)*(x+2)
    pcurvature 1 0 1 | 1 | 31     guide lab
    controller 10^100     certify 2             cube 0110
    resonance 1 100 0     lemmas LM09.Table.exactBill
    sumcost 5 1 2         settings 8            lemmas Grid.sufficient
    strategy 4 1          weights 1000 17 999999999999
    w8 7 63 125           seven 8               rhword 64 +
    lab                   spectrum 96           risk 80
    recover 4 1 1 | 30 999 -34 36               phase 0 3 6
    floorsum 10^100 2 1 0                       walk 9 15 3
    Type lab to see all 94 experiments (two optional). Use | between input groups.

  CALCULATE
    trits 1000                     identity 1 at scale 64
    pi and log(2) at scale 128 to 30 places
    solve x^3 - 2 = 0              sqrt(2) to 100000 decimal places
    What is the square root of 2 to 50 decimal places?
    15 percent of 240          (3/2)^12 / 2^7
    sine of 30 degrees         exp(1) - 1
    solve x^2 - 2 = 0          compare 1/3 and 0.3333
    plot sin(x) from -7 to 7   fifths    chaos    rounding
    ask What is the diagonal of a 5 by 12 rectangle?

  CONTINUE
    ans * 2      again to 60 digits      explain      bounds
    digits 40    history     replay 1     research <question>
    search Fourier           read 105     help        quit

  Angles default to radians. Use ^ for integer powers. Solve supports
  real linear and quadratic polynomials and x^3 - N = 0 for integers N.
  Plain arithmetic stays local. Ask uses Qwen and requests approval.
  Research saves a local draft. No paid agent or upload is launched."""
def load():
    if not LOG.exists():return []
    return [json.loads(l) for l in LOG.read_text().splitlines() if l.strip()]

def roots(text):
    s=normalize(text).replace(' ','').replace('**','^')
    if '=' not in s:s+='=0'
    if s.count('=')!=1:raise ValueError('Use one equals sign.')
    from fractions import Fraction
    c=[Fraction(0)]*3
    for j,side in enumerate(s.split('=')):
        parts=re.findall('[+-]?[^+-]+',side)
        if not parts or ''.join(parts)!=side:raise ValueError('Try solve x^2 - 2 = 0')
        for token in parts:
            m=re.fullmatch(r'([+-]?)((?:\d+(?:\.\d*)?|\.\d+)(?:/\d+)?)?(\*?x(?:\^2)?)?',token)
            if not m or not (m[2] or m[3]) or (m[3] and m[3].startswith('*') and not m[2]):raise ValueError('Try solve 2x^2 - 5x + 2 = 0')
            degree=0 if not m[3] else (2 if '^' in m[3] else 1)
            c[degree]+=(-1)**j* (-1 if m[1]=='-' else 1)*Fraction(m[2] or '1')
    z,b,a=c
    if not a:
        if not b:print('All real numbers solve it.' if not z else 'No solution.');return []
        return [str(-z/b)]
    disc=b*b-4*a*z
    print('  Discriminant =',disc)
    if disc<0:print('  No real roots.');return []
    if not disc:return [str(-b/(2*a))]
    from math import isqrt
    r=Fraction(isqrt(disc.numerator),isqrt(disc.denominator))
    if r*r==disc:return [str((-b+t*r)/(2*a)) for t in (-1,1)]
    return [f'({-b}{op}sqrt({disc}))/({2*a})' for op in ('-','+')]

class Desk:
    def __init__(self,args):
        self.args=args
        self.d=args.digits
        self.last=None
        self.failed=False
        self.records=[]
    def record(self,r,q,scalar=True):
        r.update(question=q,version=VERSION,time=datetime.datetime.now().astimezone().isoformat())
        self.failed=False
        if scalar:self.last=r
        self.records.append(r)
        if not self.args.private:
            STATE.mkdir(parents=True,exist_ok=True)
            with LOG.open('a') as f:f.write(json.dumps(r)+'\n')
    def show(self,s,d,places,q,route='direct'):
        mode=getattr(self.args,'mode',None)
        root=re.fullmatch(r'sqrt\(\s*(\d+)\s*\)',s)
        if d>10000:
            if not root:raise ValueError("Above 10,000 digits use sqrt of a nonnegative integer.")
            import large
            r=large.run(int(root[1]),d,places,mode)
            self.record(r,q)
            return r
        r=calculate(s,d,places,comparison=route=='compare')
        r['route']=route
        if mode in ('file','both'):
            folder=Path.home()/'Duck/Results'
            folder.mkdir(parents=True,exist_ok=True)
            dest=folder/('result-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')+'.txt')
            with dest.open('x') as f:f.write(r['result']+'\n')
            print('  Saved',dest)
        self.record(r,q)
        if mode=='file':return r
        print('  '+s+'\n  → '+r['result'])
        if r['exact'] and len(r['exact'])<80 and r['exact']!=r['result']:print('  Exact  '+r['exact'])
        if self.args.bounds:self.details(False)
        return r
    def details(self,why):
        if self.failed:
            print("  The last request failed. No bounds were produced for it.")
            return
        if self.records and self.records[-1].get("route")=="lab":
            print("  Lab result · "+self.records[-1]["expression"]+" · export full for complete data")
            return lab.display(self.records[-1])
        r=self.last
        if not r:raise ValueError('Calculate something first or use replay 1.')
        if 'sha256' in r:
            print(' ',r['verification'],r['sha256']);return
        if why:
            print('  SAMcalc evaluated',r['expression'],'using',r['trits'],'working trits.')
            if r['exact'] is not None:print('  The exact value is',r['exact'])
            if 'sqrt(' in r['expression']:print('  sqrt chooses the nonnegative number whose square is the input.')
            if 'sin(' in r['expression'] or 'cos(' in r['expression']:print('  A full turn is 2π radians. Degrees are multiplied by π/180.')
            print('  The endpoints round outward. Digits shared by both bounds give a quick precision check.')
        def readable(x):
            if len(x)<160:return x
            from decimal import Decimal
            val=Decimal(x)
            if not val:return '0'
            if val==val.to_integral_value():return str(int(val))
            # Remove redundant zeros without rounding either bound.
            return format(val,'e').replace('E','e') if val.adjusted() < -10 else x
        print('  Lower  '+readable(r['lower'])+'\n  Upper  '+readable(r['upper']))
    def command(self,q,interactive):
        s=q.strip()
        if not s:return
        if len(s)>700 or not s.isprintable(): raise ValueError('Use one short line.')
        s=re.sub(r'^duck(?:\s*›)?\s+', '', s,flags=re.I).strip()
        if not s:return
        if s.lower() in ('--help','-h'):s='help'
        if s.lower() in ('--version','version'):print(VERSION);return
        t=s.lower().strip(' ?!')
        if t=='guess' or t.startswith('guess '):
            import guess
            signal.alarm(0)
            try:return guess.play(t)
            except EOFError:
                print('  Game ended.')
                return
        if t in ('lab','help lab'):return lab.menu()
        if t=='export last' and self.failed:raise ValueError('The last request failed. Use history to select an earlier result.')
        if t=='export full':return extras.export(self.records,full=True)
        if s.strip():
            item=lab.receipt(s.lower(),self.d)
            if item:
                self.record(item,s,scalar=False)
                return lab.display(item)
        last=self.last['expression'] if self.last else ''
        if t=='guide' or t.startswith('guide '):return extras.guide(t)
        if t=='export' or t.startswith('export '):
            records=self.records
            if t in ('export','export last'):
                if not records and not interactive and not self.args.private:records=load()[-1:]
                if t=='export last':records=records[-1:]
            else:
                i=int(t[7:])
                saved=load()
                if not 1<=i<=len(saved):raise ValueError('Choose an ID from history.')
                records=[saved[i-1]]
            return extras.export(records)
        if t in ('quit','exit','q'):return 'quit'
        if t in ('help','examples','?',''):print(HELP);return
        if t in ('bounds','explain','why','explain that','how do i know the answer is correct'):return self.details(t!='bounds')
        if t=='history':
            records=load()
            for i,r in list(enumerate(records,1))[-15:]:print(f"  {i:3}  {r['expression'][:58]} → {r['result'][:54]}")
            if not records:print('  No saved calculations.')
            return
        if t.startswith('replay '):
            i=int(t.split()[1]); rows=load()
            if not 1<=i<=len(rows):raise ValueError('Choose an ID from history.')
            r=rows[i-1]
            if r.get('route')=='lab':
                item=lab.receipt(r['expression'],r['digits'])
                if not item or item['result']!=r['result']:raise ArithmeticError('Result changed.')
                self.record(item,r['expression'],scalar=False)
                lab.display(item)
                print('  Result reproduced.');return
            if r.get('route') in ('balanced ternary','fixed scale','bracketed cubic'):
                start=len(self.records)
                if not extras.special(self,r['question']):raise ValueError('Could not reconstruct request.')
                if not any(x['expression']==r['expression'] and x['result']==r['result'] for x in self.records[start:]):raise ArithmeticError('Result changed.')
                print('  Result reproduced.');return
            if 'sha256' in r:
                m=re.fullmatch(r'sqrt\((\d+)\)',r['expression'])
                if not m:raise ValueError('Invalid saved square root.')
                fresh=self.show(r['expression'],r['digits'],r['places'],q,'compare' if r.get('route')=='compare' else 'replay')
                print('  Checksum reproduced.' if fresh['sha256']==r['sha256'] else '  Checksum differs.')
                return
            fresh=self.show(r['expression'],r['digits'],r['places'],q,'compare' if r.get('route')=='compare' else 'replay')
            print('  Bounds reproduced.' if all(r[k]==fresh[k] for k in ('lower','upper')) else '  Bounds differ from stored record.')
            return
        if t.startswith('digits '):
            d=int(t.split()[1])
            if not 1<=d<=10000:raise ValueError('Choose 1–10,000 digits.')
            self.d=d;print('  Default precision set to',d,'significant digits.');return
        if t=='search' or t.startswith('search '):
            exchange.search(ROOT/'catalog',exchange.load_catalog(ROOT/'catalog'),t[6:].strip(),12);return
        if t.startswith('read '):
            uid='DRX-%06d'%int(t.split()[1]); cat=ROOT/'catalog'
            if uid not in exchange.load_catalog(cat):raise ValueError('Try search to list local studies.')
            print((cat/'studies'/uid/'SUMMARY.md').read_text());return
        if t.startswith('research '):
            folder=STATE/'drafts'/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
            folder.mkdir(parents=True)
            (folder/'target.md').write_text(s[9:].strip()+'\n')
            if self.records:(folder/'calculation.json').write_text(json.dumps(self.records[-1],indent=2))
            print('  Local research draft saved in',folder);return
        if extras.special(self,s):return
        if t in ('fifths','twelve perfect fifths','12 perfect fifths','what happens when i stack twelve perfect fifths'):
            print('  Twelve pure fifths compared with seven octaves')
            self.show('(3/2)^12 / 2^7'.replace('^','**'),self.d,False,q)
            print('  Difference in cents (the Pythagorean comma)')
            self.show('1200*log((3/2)**12/2**7)/log(2)',self.d,False,q);return
        if t=='rounding' or (t.startswith(('why','explain','show me why')) and '0.1+0.2' in t.replace(' ','')):
            print('  Binary64 approximates both decimals. Their stored sum displays as',repr(0.1+0.2))
            print('  SAMcalc reads the original decimal strings and encloses their sum.')
            self.show('0.1+0.2',self.d,False,q,'rounding example')
            print('  Exact fraction check    1/10 + 2/10 = 3/10')
            return
        if t in ('chaos','show me an example of chaos'):
            from fractions import Fraction
            print('  Logistic map   x → 4x(1−x)     starting 0.000001 apart')
            x,y=Fraction('0.2'),Fraction('0.200001')
            for i in range(26):
                if i%5==0:print(f'  {i:2}      {float(x):.10f}    {float(y):.10f}')
                def step(a):
                    r=calculate(f'4*({a})*(1-({a}))',28)
                    return Fraction(r['result'])
                x,y=step(x),step(y)
            print('  Values rounded to 28 significant digits after each step.');return
        if t.startswith(('plot ','graph ')) and t not in ('graph it','plot it','graph that','plot that'):
            m=re.fullmatch(r'(?:plot|graph) (.+?)(?: from ('+NUM+') to ('+NUM+'))?',normalize(s))
            if not m:raise ValueError('Try plot x^2 from -3 to 3')
            self.previous_plot=(re.sub(r'(?<=[0-9)])(?=x\b)', '*',m[1]),m[2] or '-5',m[3] or '5')
            return graph(*self.previous_plot)
        if t.startswith('solve '):
            for expr in roots(s[6:]):self.show(expr,self.d,False,q,'solve')
            return
        if t.startswith('compare '):
            a,b=re.split(r' (?:and|vs|with) ',t[8:],maxsplit=1)
            a,b=[parse(v,self.d,last)[0] for v in (a,b)]
            r=self.show('('+a+')-('+b+')',self.d,False,q,'compare')
            from decimal import Decimal
            print('  First is larger.' if Decimal(r['lower'])>0 else '  Second is larger.' if Decimal(r['upper'])<0 else '  Equal.' if r['exact']=='0' else '  Difference encloses zero. Equality is unresolved.');return
        if t in ('graph it','plot it','graph that','plot that'):
            if not getattr(self,'previous_plot',None): raise ValueError('Specify a function, for example plot sin(x) from -7 to 7.')
            return graph(*self.previous_plot)
        s=re.sub(r'\\(pi|ln|sin|cos|log|sqrt)\b',r'\1',s.replace('$',''))
        s=re.sub(r'\bln\(', 'log(',s)
        s=re.sub(r'sqrt\{([^{}]+)\}',r'sqrt(\1)',s)
        s=re.sub(r'√\s*(\d+)',r'sqrt(\1)',s)
        s=re.sub(r'\b(\d+) (million|thousand)\b',lambda m:str(int(m[1])*(1000000 if m[2]=='million' else 1000)),s,flags=re.I)
        s=re.sub(r'\b(\d+)([kKmM])(?=\s+(?:digits|decimal places)\b)',lambda m:str(int(m[1])*(1000 if m[2].lower()=='k' else 1000000)),s)
        force=t.startswith('ask ')
        expr,d,places=parse(s[4:] if force else s,self.d,last)
        try:
            if force: raise ValueError
            validate(expr)
        except (ValueError,SyntaxError):
            if not force and (not re.search(r'[a-z]{3,} ',t) or not sys.stdin.isatty()):
                raise ValueError("Try help, or use duck ask followed by a calculation question.")
            if self.args.no_ai:raise ValueError('Local model disabled. Try help.')
            if not MODEL.is_file() or not EXE.is_file():raise ValueError('Local DI needs Qwen3-8B and llama-completion. See the README for setup or use guide.')
            from assistant_local import propose
            print('  Translating locally with Qwen3-8B …',flush=True)
            expr=propose(s[4:] if force else s)
            if not expr or expr=='UNKNOWN':raise ValueError('I could not translate that request. Try a smaller step, or type guide for supported inputs.')
            try: validate(expr)
            except (ValueError,SyntaxError):raise ValueError('Local proposal was invalid. Try a simpler question.')
            print('  Suggested expression  '+expr)
            if not sys.stdin.isatty():print('  Review the expression and enter it directly to calculate.');return
            signal.alarm(0)
            if input('  Calculate this? [y/N] ').strip().lower() not in ('y','yes'):print('  Skipped.');return
            signal.alarm(90)
            self.show(expr,d,places,q,'Qwen3-8B suggestion approved');return
        self.show(expr,d,places,q)

def timeout(*_):raise TimeoutError('Time limit reached. Try fewer digits or a simpler expression.')
def main():
    parser=argparse.ArgumentParser(prog='duck',description=VERSION,epilog=HELP,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('-d','--digits',type=int,default=24,help='significant digits (default 24)')
    parser.add_argument('--bounds',action='store_true',help='show the SAMcalc enclosure')
    parser.add_argument('--private',action='store_true',help='skip automatic calculation history')
    parser.add_argument('--no-ai',action='store_true',help='disable local Qwen suggestions')
    parser.add_argument('--version',action='version',version=VERSION)
    modes=parser.add_mutually_exclusive_group()
    for kind in ('file','display','both'):
        modes.add_argument('--'+kind,action='store_const',dest='mode',const=kind,help='scalar output · '+kind)
    parser.add_argument('question',nargs='*')
    args=parser.parse_args()
    if not 1<=args.digits<=10000000 or args.digits>10000 and not args.question:parser.error('For large roots, specify the calculation and up to 10,000,000 digits.')
    resource.setrlimit(resource.RLIMIT_AS,(min(16<<30,resource.getrlimit(resource.RLIMIT_AS)[0] if resource.getrlimit(resource.RLIMIT_AS)[0]>0 else 16<<30),resource.getrlimit(resource.RLIMIT_AS)[1]))
    signal.signal(signal.SIGALRM,timeout)
    desk=Desk(args)
    single=' '.join(args.question)
    if not single:
        import readline
        print('\n  Duck Essentials 1.3.0   /   duck\n  SAMcalc 4.3.0  ·  '+('Local DI available' if MODEL.exists() and EXE.exists() and not args.no_ai else 'Calculator mode')+'  ·  Offline\n')
        print('  help  Calculator     lab  Experiments     guide save  ChatGPT kit     quit  Exit')
        print('  guess  Play One Lie     guess levels  Choose 3–30 questions')
        if not args.private:print('  History saved locally. Start with --private to skip saving.')
        print()
    while True:
        try:
            q=single or input('  duck › ')
            signal.alarm(120)
            if desk.command(q,not single)=='quit':return 0
            if single:return 0
        except EOFError:return 0
        except KeyboardInterrupt:
            desk.failed=True
            print('\n  Cancelled.')
            if single:return 130
        except (ValueError,SyntaxError,ArithmeticError,RuntimeError,MemoryError,OSError,subprocess.SubprocessError,IndexError) as e:
            desk.failed=True
            print('  '+(str(e) or 'The calculation could not be resolved.'),file=sys.stderr)
            if single:return 1
        finally:signal.alarm(0)
if __name__=='__main__':sys.exit(main())
