"""One lie, inclusive ordered comparisons. DRX-000116 THREE-34/38."""
import gzip
from pkgutil import get_data
from io import BytesIO
from functools import lru_cache

CAPACITY=(1, 1, 1, 2, 2, 4, 7, 12, 22, 40, 76, 142, 268, 500, 944, 1788, 3389, 6444, 12286, 23464, 44928, 86158, 165518, 318492, 613678, 1184048, 2287378, 4423992, 8565632, 16601550, 32207208)

@lru_cache(1)
def _cuts():
    # Pack four counts into a single dictionary key. No population-size arrays.
    with gzip.open(BytesIO(get_data(__name__, 'guess.gz')),'rt') as f:
        return {key(r,a,n,c):t for r,a,n,c,t in (map(int,line.split()) for line in f)}

def key(r,a,n,c):
    return (((r<<26)+a)<<52)+(n<<26)+c

def threshold(r,fresh,spent):
    n=len(fresh)
    a=sum(len(x) for x in spent if n and x.stop<=fresh.start)
    c=sum(map(len,spent))-a
    if n:
        t=_cuts()[key(r,a,n,c)]
        if a<t<=a+n:
            return fresh[t-a-1]
        if t>a+n:
            t-=n
    else:
        t=min(1<<(r-1),c-1)
    for x in spent:
        if t<=len(x):return x[t-1]
        t-=len(x)
    raise ArithmeticError('Missing ordered pivot')

def advance(fresh,spent,cut,yes):
    # Split actual numeric ranges. Empty gaps never become candidates again.
    def half(x,left):
        return (range(x.start,min(x.stop,cut+1)) if left
                else range(max(x.start,cut+1),x.stop))
    keep=half(fresh,yes)
    pieces=[half(x,yes) for x in spent]+[half(fresh,not yes)]
    return keep,tuple(sorted(filter(bool,pieces),key=lambda x:x.start))


def turn(limit, answers):
    if not 3 <= limit <= 30 or len(answers)>limit or set(answers)-set('YN'):
        raise ValueError('Choose 3–30 questions.')
    fresh, spent = range(CAPACITY[limit]), ()
    cuts = []
    for i, reply in enumerate(answers):
        if len(fresh)+sum(map(len,spent))<=1:
            raise ValueError('Game already finished.')
        cut=threshold(limit-i,fresh,spent)
        cuts.append(cut)
        fresh,spent=advance(fresh,spent,cut,reply=='Y')
    count=len(fresh)+sum(map(len,spent))
    if not count:
        raise ValueError('No number fits those answers.')
    if count==1:
        answer=fresh[0] if fresh else spent[0][0]
        lie=next((i for i,(cut,y) in enumerate(zip(cuts,answers),1)
                  if (answer<=cut)!=(y=='Y')),0)
        return count,answer,lie
    return count,threshold(limit-len(answers),fresh,spent),0

def screen(limit,answers):
    count,value,lie=turn(limit,answers)
    n=len(answers)
    if count==1:
        note=f'The lie was on question {lie}.' if lie else 'All your answers were truthful.'
        return f'Your number is {value:,}!\n\n{note}\n{n} of {limit} questions used.'
    return (f'Question {n+1} of {limit}\n{count:,} candidates · {limit-n} questions left\n\n'
            f'Is your number less than or equal to {value:,}?')
