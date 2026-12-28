import ast, re, sys
from decimal import Decimal, localcontext
from fractions import Fraction
import samcalc_v3_1 as sc
sys.set_int_max_str_digits(100000)
NUM=r'[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:e[+-]?[0-9]+)?'
FUN='sqrt sin cos log exp abs log1p expm1 cosm1'.split()
WORDS='zero one two three four five six seven eight nine ten eleven twelve'.split()

def normalize(q):
    q=q.strip().lower().rstrip('?!').strip().replace('π','pi').replace('×','*').replace('÷','/').replace('−','-').replace('²','**2').replace('³','**3').replace('^','**')
    return re.sub(r'(?<=\d),(?=\d{3}\b)','',q)

def parse(q,digits,last):
    s=normalize(q)
    match=re.search(r'\s+(?:to|with|at) (\d+) (decimal places?|decimals?|digits?|places?)$',s)
    places=False
    if match:
        digits=int(match[1])
        places='digit' not in match[2]
        s=s[:match.start()]
        if s in ('again','that','it','show it','show that','now','give me that','do that',''):
            s='ans'
    if not 1<=digits<=10000000: raise ValueError("Choose up to 10,000,000 digits for integer square roots.")
    s=re.sub(r'^(?:please )?(?:can you |could you )?(?:(?:what is|what\x27s|how much is|calculate|compute|evaluate|find|give me|show me|calc|tell me) )?(?:the )?', '',s)
    s=re.sub(r'\b(?:'+'|'.join(WORDS)+r')\b',lambda m:str(WORDS.index(m[0])),s)
    if s.startswith('now '):s=s[4:]
    s={'square it':'ans**2','square that':'ans**2','cube it':'ans**3','double it':'ans*2','double that':'ans*2','halve it':'ans/2','half of that':'ans/2','take the square root':'sqrt(ans)'}.get(s,s)
    m=re.fullmatch(r'(multiply|divide) (?:it|that|ans) by (.+)',s)
    if m:s='ans'+('*' if m[1]=='multiply' else '/')+'('+m[2]+')'
    for word,op in [('to the power of','**'),('raised to','**'),('multiplied by','*'),('divided by','/'),('times','*'),('plus','+'),('minus','-'),('over','/'),('squared','**2'),('cubed','**3')]:
        s=re.sub(r'\b'+word+r'\b',op,s)
    for name,fn in [('square root','sqrt'),('sqrt','sqrt'),('absolute value','abs'),('natural log(?:arithm)?','log'),('sine','sin'),('cosine','cos'),('log','log'),('sin','sin'),('cos','cos')]:
        m=re.fullmatch(name+r' (?:of )?(.+)',s)
        if m:
            arg=m[1]
            if fn in ('cos','sin') and arg.endswith(' degrees'): arg='('+arg[:-8]+')*pi/180'
            s=fn+'('+arg+')'
            break
    m=re.fullmatch('('+NUM+r')\s*(?:%|percent) of (.+)',s)
    if m: s='('+m[1]+')/100*('+m[2]+')'
    m=re.fullmatch(r'(?:add|sum of|multiply|product of) ('+NUM+r') (?:and|by) ('+NUM+')',s)
    if m: s=m[1]+('+' if s.startswith(('add','sum')) else '*')+m[2]
    if re.match(r'^[+*/]',s) and last:s='ans '+s
    if s in ('it','that'):s='ans'
    if re.search(r'\b(?:ans|it|that)\b',s):
        if not last: raise ValueError("There is no previous calculation yet.")
        s=re.sub(r'\b(?:ans|it|that)\b','('+last+')',s)
    if digits>10000 and not re.fullmatch(r'sqrt\(\s*\d+\s*\)',s):
        raise ValueError('Above 10,000 digits use sqrt of a nonnegative integer.')
    return s,digits,places

def validate(s,x=False):
    if len(s)>700 or not re.fullmatch('[0-9a-z. +*/()\\-]+',s) or '//' in s:
        raise ValueError("Use a single arithmetic expression.")
    if re.search(r'\d\s+\d',s): raise ValueError("Missing operator.")
    tree=ast.parse(s,mode='eval')
    if len(list(ast.walk(tree)))>140: raise ValueError('Please split this calculation.')
    for a in ast.walk(tree):
        if isinstance(a,ast.Call):
            if not isinstance(a.func,ast.Name) or a.func.id not in FUN or len(a.args)!=1 or a.keywords:raise ValueError('Unknown function or argument.')
        elif isinstance(a,ast.Name):
            if a.id not in FUN+['pi']+(['x'] if x else []):raise ValueError("Unknown name.")
        elif isinstance(a,ast.Constant):
            if not re.fullmatch(NUM,ast.get_source_segment(s,a)):raise ValueError('Use decimal numbers.')
        elif isinstance(a,ast.Pow):pass
        elif not isinstance(a,(ast.Expression,ast.Load,ast.BinOp,ast.UnaryOp,ast.Add,ast.Sub,ast.Mult,ast.Div,ast.UAdd,ast.USub)):raise ValueError('Unsupported operator.')
        if isinstance(a,ast.BinOp) and isinstance(a.op,ast.Pow):
            power=ast.get_source_segment(s,a.right)
            if not re.fullmatch('[+-]?[0-9]+',power) or abs(int(power))>100000:raise ValueError("Use integer powers up to 100000.")
    if any(abs(int(v))>100000 for v in re.findall(r'e([+-]?\d+)',s)):raise ValueError('Exponent too large.')
    return tree.body

def rational(s,node):
    if isinstance(node,ast.Constant):return Fraction(ast.get_source_segment(s,node))
    if isinstance(node,ast.UnaryOp):return (-1 if isinstance(node.op,ast.USub) else 1)*rational(s,node.operand)
    if isinstance(node,ast.BinOp):
        a,b=rational(s,node.left),rational(s,node.right)
        if isinstance(node.op,ast.Pow):
            if abs(b)>10000 or abs(b)*max(a.numerator.bit_length(),a.denominator.bit_length())>50000:raise ValueError
            return a**int(b)
        if isinstance(node.op,ast.Add):return a+b
        if isinstance(node.op,ast.Sub):return a-b
        if isinstance(node.op,ast.Mult):return a*b
        return a/b
    raise ValueError

def calculate(expr,d,places=False,comparison=False):
    node=validate(expr)
    try: exact=rational(expr,node)
    except ValueError:exact=None
    except ZeroDivisionError: raise ValueError('Division by zero.')
    use_abs=places or exact==0 or bool(re.fullmatch(r'(?:sin\(pi\)|cos\(pi/2\)|pi-pi)',expr.replace(' ','')))
    # Give large explicit powers extra room before falling back to an absolute comparison.
    exponents=re.findall(r'(?:\*\*|e)\s*[+-]?([0-9]+)',expr)
    extra=min(12288,8*max(map(int,exponents),default=0))
    limit=3*d+512+extra
    try:
        k,v=sc.evaluate(expr,d+7,max_scale=limit,absolute=use_abs)
    except ArithmeticError as err:
        if 'accuracy unresolved' not in str(err) or use_abs:raise
        if comparison:
            use_abs=True
            k,v=sc.evaluate(expr,d+7,max_scale=max(limit,8192),absolute=True)
        else:
            k,v=sc.evaluate(expr,d+7,max_scale=max(limit,8192))
    if not use_abs and abs(v.e)>45000:raise ValueError('Magnitude outside the interactive display range.')
    lo,hi=v.to_fraction_bounds()
    if exact is not None and not lo<=exact<=hi: raise ArithmeticError("Independent fraction check disagrees.")
    if lo==hi:exact=lo
    def fmt(t):
        with localcontext() as ctx:
            ctx.prec=max(d+15,35)+max(0,(t.numerator.bit_length()-t.denominator.bit_length())//3)
            dec=Decimal(t.numerator)/Decimal(t.denominator)
            if places:return format(dec,'.%df'%d)
            return format(dec,'.%dg'%d)
    a,b=fmt(lo),fmt(hi)
    answer=a if a==b else '['+a+', '+b+']'
    if exact is not None and exact.denominator==1 and not places:answer=str(exact)
    if not places and a==b and '.' in answer and 'e' not in answer.lower():
        answer=answer.rstrip('0').rstrip('.')
    if use_abs and not places and lo<0<hi:
        answer='['+a+', '+b+']'
    size=max(1,d+4) if places else max(1,d+4-len(str(abs(lo.numerator)))+len(str(lo.denominator)))
    unit=10**size
    def endpoint(n):
        w,f=divmod(abs(n),unit)
        return ('-' if n<0 else '')+str(w)+'.'+str(f).zfill(size)
    return dict(expression=expr,digits=d,places=places,result=answer,trits=k,
        exact=str(exact) if exact is not None else None,
        lower=endpoint(lo*unit//1),upper=endpoint(-((-hi)*unit//1)))

def graph(expr,start,end):
    validate(expr,True)
    a,b=Fraction(start),Fraction(end)
    if a>=b:raise ValueError('Choose increasing x bounds.')
    points=[]
    for i in range(61):
        x=a+(b-a)*i/60
        s=re.sub(r'\bx\b','('+str(x)+')',expr)
        try:
            _,v=sc.evaluate(s,10,absolute=True,max_scale=128)
            l,h=v.to_fraction_bounds()
            points.append((l+h)/2)
        except (ArithmeticError,ValueError):points.append(None)
    ys=[v for v in points if v is not None]
    if not ys: raise ValueError('No real points in this interval.')
    low,high=min(ys),max(ys)
    rows=[[' ']*61 for _ in range(15)]
    def row(y):return 7 if high==low else round(14*(high-y)/(high-low))
    if low<=0<=high:rows[row(0)]=['─']*61
    if a<=0<=b:
        for line in rows:line[round(-60*a/(b-a))]='│'
    for i,y in enumerate(points):
        if y is not None:rows[row(y)][i]='●'
    print(f'  {expr}    x ∈ [{a}, {b}]    y ≈ [{float(low):.6g}, {float(high):.6g}]')
    print('\n'.join('  '+''.join(line) for line in rows))
    print('  61 samples · gaps indicate unresolved or undefined values')
