"""Inductive checker. No solver, estimate, compiler or third-party dependency."""
from pathlib import Path
from functools import lru_cache
ROOT=Path(__file__).resolve().parent

def require(ok,detail):
    if not ok:raise ValueError(detail)

def rows(name):
    for line in (ROOT/name).read_text().splitlines():
        yield tuple(map(int,line.split()))

def branch(a,n,c,t):
    # Yes retains leading spent before the cut, fresh before it, and
    # all fresh after it (now spent) or any included trailing spent.
    k=min(max(t-a,0),n)
    return min(t,a),k,n-k+max(0,t-a-n)

def verify(win,values):
    table={}
    for r,a,n,c,t in rows('win.txt' if win else 'lose.txt'):
        key=r,a,n,c
        require(key not in table,key)
        table[key]=t
    visited=set()
    @lru_cache(None)
    def check(r,a,n,c):
        key=r,a,n,c
        require(min(key)>=0,key)
        total=a+n+c
        if total+r*n>2**r:
            require(not win,key)
            return
        if total<=1 or n==0:
            require(win,key)
            return
        require(r>0 and key in table,key)
        visited.add(key)
        t=table[key]
        require(int(win)<=t<total,(key,t))
        # Reversing order turns No into Yes. In a losing certificate
        # use consecutive cuts t and t+1 to cover every possible cut.
        right=branch(c,n,a,total-t)
        check(r-1,*(right[::-1] if win else right))
        check(r-1,*branch(a,n,c,t+int(not win)))
    for r,v in values:
        check(r,0,v+int(not win),0)
    require(len(visited)==len(table),'unused entries')
    print('Winning' if win else 'Losing',len(table),'verified states')

if __name__=='__main__':
    values=list(rows('b325908.txt'))
    require([r for r,v in values]==list(range(31)),values)
    for side in [True,False]:verify(side,values)
    print('Both bounds verified for every index 0 through 30.')
