def polynomial_input(s):
    import ast,re
    if 'x' not in s:return _poly42(s.split())
    def parse(t):
        if isinstance(t,ast.Name) and t.id=='x':return [0,1]
        if isinstance(t,ast.Constant) and type(t.value)==int:return [t.value]
        if isinstance(t,ast.UnaryOp) and isinstance(t.op,ast.USub):return [-x for x in parse(t.operand)]
        _need42(isinstance(t,ast.BinOp),'Use x, integers, + - * and ^')
        a,b=parse(t.left),parse(t.right)
        _need42(max(abs(x) for x in a+b)<(1<<8192) and len(a)+len(b)<=514)
        if isinstance(t.op,ast.Pow):
            _need42(isinstance(t.right,ast.Constant) and 0<=b[0]<=128 and (len(a)-1)*b[0]<=256)
            p=[1]
            for _ in range(b[0]):p=_pmul42(p,a)
            return p
        if isinstance(t.op,ast.Mult):return _pmul42(a,b)
        _need42(isinstance(t.op,(ast.Add,ast.Sub)))
        c=[0]*max(len(a),len(b))
        for i,v in enumerate(a):c[i]+=v
        for i,v in enumerate(b):c[i]+=v if isinstance(t.op,ast.Add) else -v
        return _poly42(c)
    return parse(ast.parse(re.sub(r'(?<=[x0-9)])(?=[(x])','*',s.replace('^','**')),mode='eval').body)

LAB42=dict(contactdemo='1024',ring7='0 0 0 0 0 0 0 0',workercheck='3 1 0 | 1 0 1 ; 0 1 0',nextcontact='01001101 1 0 joint | 27 3',bundle='smith 2 4 ; 6 8 :: roots x^2*(x-1)*(x+2)',ledger='20 10 2 5',
 lcmindex='54 | 1 10 100',variance='01001101 8',fftread='01001101',twoscan='01001101 joint',
 contacts='1024 1 0 joint',prices='2 3 | 1 2 | 1',onefault='00 01 10 11',workers='5 1 2',
 charpoly='1 2 ; 0 1',tracemono='2 | 2 2',solvebounds='1 2 ; 0 1 | 3 1 | 1/10 1/20',
 smith='2 4 ; 6 8',intsolve='2 4 ; 6 8 | 1 0',modsolve='2 4 ; 6 8 | 2 6 | 8',
 roots='x^2*(x-1)*(x+2)',polydiv='-1 0 1 | -1 1',polygcd='-1 0 1 | -1 1',squarefree='0 0 -2 1 1',
 resultant='-1 1 | -2 1',discriminant='-2 0 1',series='revert 6 | 0 1 1',
 obsrank='0 -1 0 ; 1 0 0 ; 0 0 1 | 1 0 1 | 2 0',memory='1 2 2 1 | 0 1 1 0',clockread='44 20',
 higher='1 0 1 | 1 | 3',pcurvature='1 0 1 | 1 | 31',findcurve='3 2 ; 5 0 ; 7 2 | 2',
 monodromy='0 1 | 1/2 | 0',linmax='1 1 ; 1 0 | 4 2 | 3 2')

def _run42(op,raw):
    try:return _json42(_dispatch42(op,raw))
    except (IndexError,KeyError,TypeError,AssertionError,SyntaxError,StopIteration,ArithmeticError) as exc:
        raise ValueError('Check inputs. Example '+op+' '+LAB42[op]) from exc

def _dispatch42(op,raw):
    if op in ("realball","complexball","vecmul"):return _dispatch43(op,raw)
    p=[s.strip() for s in raw.split('|')];a=p[0].split()
    def vec(i,t=_F42):return list(map(t,p[i].split()))
    def mat(i=0,t=_F42):return [list(map(t,r.split())) for r in p[i].split(';')]
    if op=='contactdemo':return contact_demo(int(raw))
    if op=='ring7':return ring_candidates(vec(0,int),int(p[1]) if len(p)>1 else 0)
    if op=='workercheck':return worker_history(*vec(0,int),mat(1,int))
    if op=='nextcontact':
        _need42(len(a)==4 and a[3] in ('joint','wheel'))
        ans=[]
        if len(p)>1:
            for v in p[1].split(';'):
                ans.append(None if v.strip()=='?' else list(map(int,v.split())) if a[3]=='joint' else int(v))
        return next_contact(list(map(int,a[0])),ans,int(a[1]),int(a[2]),a[3]=='joint')
    if op=='bundle':
        cmds=[s.strip() for s in raw.split('::')]
        _need42(all(c and c.split()[0]!='bundle' for c in cmds))
        return experiment_bundle(cmds)
    if op=='ledger':return work_ledger(*vec(0,int))
    if op=='lcmindex':return dict(indices=lcm_indices(vec(1,int),int(p[0])))
    if op=='variance':return dict(profile=variance_profile(list(map(int,a[0])),*a[1:]))
    if op=='fftread':
        _need42(len(p)==2 or len(p)==len(a)==1)
        z=noisy_pilot(variance_profile(list(map(int,a[0])),'8') if len(p)==1 else vec(0),p[1] if len(p)>1 else 0)
        return {k:v for k,v in z.items() if not k.endswith('_seconds')}
    if op=='twoscan':
        _need42((len(p)==1 and (len(a)==1 or len(a)==2 and a[1] in ("joint","wheel"))) or len(p)==2 or len(p)==3 and p[2] in ("joint","wheel"))
        if len(p)>1:return two_scan(vec(0),vec(1),len(p)<3 or p[2]=='joint')
        w=list(map(int,a[0]));return two_scan(variance_profile(w),variance_profile(w,'marker'),a[1:]!=['wheel'])
    if op=='contacts':
        _need42(len(a)==4 and a[3] in ('joint','wheel'))
        return contact_budget(*map(int,a[:3]),a[3]=='joint',True)
    if op=='prices':return product_price(vec(0,int),vec(1,int),int(p[2]),mat(3,int) if len(p)>3 else ())
    if op=='onefault':
        z=fast_policy([list(map(int,r)) for r in a]);z['policy']=[(k,v) for k,v in z['policy'].items()];return z
    if op=='workers':return worker_plan(*vec(0,int))
    if op=='charpoly':return trace_profile(mat())
    if op=='tracemono':return dict(descending=monic_from_traces(int(p[0]),vec(1)))
    if op=='solvebounds':return solve_readings(mat(),vec(1),vec(2))
    if op=='smith':return smith(mat(t=int))
    if op in ('intsolve','modsolve'):return integer_solve(mat(t=int),vec(1,int),int(p[2]) if op=='modsolve' else None)
    if op=='roots':return dict(roots=real_roots(polynomial_input(p[0]),int(p[1]) if len(p)>1 else 12))
    if op in ('polydiv','polygcd','squarefree','discriminant','resultant'):
        f=dict(polydiv=poly_divide,polygcd=poly_gcd,squarefree=square_free,discriminant=discriminant,resultant=resultant)[op]
        return dict(result=f(*(vec(i) for i in range(len(p)))))
    if op=='series':return dict(coefficients=series(a[0],int(a[1]),vec(1),vec(2) if len(p)>2 else ()))
    if op=='obsrank':return observability(mat(),mat(1),*(vec(2,int) if len(p)>2 else []))
    if op=='memory':return finite_memory(vec(0,int),vec(1,int) if len(p)>1 else None)
    if op=='clockread':return receiver_archive(*vec(0,int))
    if op=='higher':return dict(coefficients=higher(vec(0),vec(1),int(p[2])))
    if op=='pcurvature':return curvature_scan(vec(0),vec(1),int(p[2]))
    if op=='findcurve':return inverse_signature(dict(mat(t=int)),int(p[1]))
    if op=='monodromy':return local_monodromy(vec(0),vec(1),_F42(p[2]),int(p[3]) if len(p)>3 else 1)
    if op=='linmax':return linear_max(mat(),vec(1),vec(2))
    raise ValueError('Unknown experiment')

def _bundle_cli42(args):
    from pathlib import Path
    if args[0]=='--verify-bundle':
        ok=verify_bundle(json.loads(Path(args[1]).read_text()))
        print('Replay matched' if ok else 'Mismatch')
        return int(not ok)
    commands=Path(args[1]).read_text().splitlines()
    operands={p:Path(p).read_bytes() for p in args[3:]}
    b=experiment_bundle([c for c in commands if c.strip()],inputs=operands)
    with Path(args[2]).open('x') as f:json.dump(b,f,indent=2)
    print(b['sha256'])
    return 0
