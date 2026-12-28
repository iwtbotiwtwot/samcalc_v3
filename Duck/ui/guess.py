"""One lie, inclusive ordered comparisons. DRX-000116 THREE-34/38."""
import gzip
from pathlib import Path
from functools import lru_cache

CAPACITY=tuple(int(line.split()[1]) for line in
               Path(__file__).with_name('guess_capacity.txt').read_text().splitlines())

@lru_cache(1)
def _cuts():
    # Pack four counts into a single dictionary key. No population-size arrays.
    with gzip.open(Path(__file__).with_name('guess.gz'),'rt') as f:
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

def levels():
    print('  Questions     Pick from       Possibilities')
    for r in range(3,31):
        print(f'      {r:2}        0 to {CAPACITY[r]-1:>10,}         {CAPACITY[r]:>10,}')

def play(command):
    option=command[5:].strip()
    if option in ('levels','help'):
        levels()
        print('  guess starts with 8 questions. Try guess 30 for the largest range.')
        return
    if option in ('explain','why'):
        print("""  Each number starts with one lie available. An answer that disagrees
  with it spends that lie. A second disagreement rules the number out.
  Duck chooses each threshold so either reply leaves a solvable game.
  With 8 questions it can distinguish 22 numbers, even with one lie.
  A repeated question can test whether a previous answer was the lie.""")
        return
    if option and (not option.isdecimal() or not 3<=int(option)<=30):
        raise ValueError('Try guess, guess 3 through guess 30, guess levels or guess explain.')
    limit=int(option or 8)
    size=CAPACITY[limit]
    print(f"""
  ONE LIE   /   {limit} questions   ·   {size:,} possible numbers

  Think of a whole number from 0 to {size-1:,}. Keep it secret.
  Answer yes or no. You may lie once, or tell the truth throughout.
  Use back to fix a typo or quit to leave the game.
""")
    fresh,spent=range(size),()
    history=[]
    while len(fresh)+sum(map(len,spent))>1:
        r=limit-len(history)
        if r<=0:raise ArithmeticError('Incomplete decision table.')
        cut=threshold(r,fresh,spent)
        reply=input(f'  {len(history)+1}/{limit}  Is your number less than or equal to {cut:,}?  [y/n] › ').strip().lower()
        if reply in ('q','quit','exit','stop'):
            print('  Game ended.')
            return
        if reply in ('back','undo'):
            if history:
                fresh,spent,_,_=history.pop()
            else:print('  This is the first question.')
            continue
        if reply not in ('yes','no','y','n'):
            print('  Enter yes, no, back or quit.')
            continue
        yes=reply in ('y','yes')
        history.append((fresh,spent,cut,yes))
        fresh,spent=advance(fresh,spent,cut,yes)
    if not fresh and not spent:
        print('  No number fits those answers with at most one lie.')
        return
    answer=fresh[0] if fresh else spent[0][0]
    print(f'\n  Your number is {answer:,}!   ·   {len(history)} questions')
    for i,(_,_,cut,yes) in enumerate(history,1):
        if (answer<=cut)!=yes:
            print(f'  The lie was on question {i}. You said {"yes" if yes else "no"} to “{answer:,} ≤ {cut:,}?”')
            break
    else:
        print('  You told the truth every time.')
    print('  Play again with guess, choose a level with guess levels, or try guess explain.\n')
