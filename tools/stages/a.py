# 4.2 portable experiments. Only literal operands are replayed.
from fractions import Fraction as _F42
import math as _m42
def _need42(condition, message='Invalid operands'):
    if not condition: raise ValueError(message)

def _json42(x):
    return json.loads(json.dumps(x,default=str,allow_nan=False))

def _hash42(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def decode_bits(data, count, order='msb', signs=(1,-1)):
    _need42(order in ('msb','lsb') and 0<=count<=8*len(data) and len(signs)==2)
    return [signs[(data[i//8]>>(7-i%8 if order=='msb' else i%8))&1] for i in range(count)]

def experiment_bundle(commands, *, digits=50, inputs=None, conventions=None, checks=(), corrections=()):
    """Single portable JSON document, with literal command order and comparison pairs."""
    _need42(isinstance(commands,(list,tuple)) and commands)
    records=[]
    for cmd in commands:
        try: records.append(experiment_receipt(cmd,digits))
        except (ValueError,ArithmeticError,IndexError,TypeError) as err:
            records.append(dict(error=type(err).__name__,detail=str(err),command=cmd))
    conventions=dict(dict(bit_order='msb',signs=[1,-1],matrix='rows',polynomial='ascending except charpoly and traces',index_origin=0),**(conventions or {}))
    data={}
    for name,raw in (inputs or {}).items():
        data[name]=dict(hex=raw.hex(),sha256=hashlib.sha256(raw).hexdigest(),
            decoded_digest=_hash42(decode_bits(raw, len(raw)*8,conventions['bit_order'],conventions['signs'])))
    tests=[]
    for i,j in checks:
        _need42(0<=i<len(records) and 0<=j<len(records))
        tests.append(dict(pair=[i,j],equal='record' in records[i] and 'record' in records[j] and records[i]['record']['result']==records[j]['record']['result']))
    body=_json42(dict(schema='duck-bundle-1',version=__version__,digits=digits,operands=data,
        conventions=conventions,commands=commands,receipts=records,checks=tests,corrections=corrections))
    return dict(body=body,sha256=_hash42(body))

def verify_bundle(bundle):
    b=bundle['body']
    if _hash42(b)!=bundle['sha256']:return False
    return bundle==experiment_bundle(b['commands'],digits=b['digits'],inputs={k:bytes.fromhex(v['hex']) for k,v in b['operands'].items()},
        conventions=b['conventions'],checks=[c['pair'] for c in b['checks']],corrections=b['corrections'])

def work_ledger(discovery, ordinary, specialized, repetitions=1):
    d,a,b=map(_F42,(discovery,ordinary,specialized))
    _need42(min(d,a,b)>=0 and type(repetitions)==int and repetitions>=0)
    return dict(ordinary=a*repetitions,specialized=d+b*repetitions,break_even=_m42.ceil(d/(a-b)) if a>b else (0 if not d else None))
