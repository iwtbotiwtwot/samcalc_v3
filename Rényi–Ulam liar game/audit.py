"""Bottom-up checks using run lengths of lie allowances, without the solver."""
from pathlib import Path
import csv
import sys
from functools import lru_cache
ROOT = Path(__file__).resolve().parent


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def update(state, cut, yes):
    # Split each of three constant-allowance runs at cut. A mismatch
    # subtracts one allowance. Omit negative-allowance candidates.
    a,n,c = state
    out = [0,0,0]
    for start,length,allowance in [(0,a,0),(a,n,1),(a+n,c,0)]:
        prefix = max(0,min(length,cut-start))
        for count,truth in [(prefix,True),(length-prefix,False)]:
            remaining = allowance - (truth != yes)
            if remaining >= 0:
                out[1 if remaining else (2 if out[1] else 0)] += count
    return tuple(out)


def verify_side(winning, roots):
    path = ROOT/('win.txt' if winning else 'lose.txt')
    proof = {}
    for line in path.read_text().splitlines():
        r,a,n,c,t = map(int,line.split())
        key = (r,a,n,c)
        require(key not in proof and min(key)>=0 and 0<r<=30, key)
        require(int(winning)<=t<a+n+c, key)
        proof[key] = t
    certified = set()
    def known(r,state):
        a,n,c = state
        size = a+n+c
        if size+r*n > 2**r:
            return not winning
        if size<=1 or not n:
            return winning
        return (r,a,n,c) in certified
    for key in sorted(proof):
        r,a,n,c = key
        t = proof[key]
        for yes in (False,True):
            nxt = update((a,n,c),t+int(yes and not winning),yes)
            if not winning and not yes:
                nxt = nxt[::-1]
            require(known(r-1,nxt),(key,t,yes,nxt))
        certified.add(key)
    for r,n in roots:
        require(known(r,(0,n+int(not winning),0)),('root',r,n,winning))
    return proof


@lru_cache(None)
def brute(r,allowances):
    """Independent small game, no volume pruning and no monotone-cut rule."""
    if len(allowances)<=1:
        return True
    if not r:
        return False
    for cut in range(1,len(allowances)):
        for yes in (False,True):
            child = tuple(x for i,v in enumerate(allowances)
                          if (x:=v-((i<cut)!=yes))>=0)
            if not brute(r-1,child):
                break
        else:
            return True
    return False


def main():
    roots = [tuple(map(int,s.split())) for s in (ROOT/'b325908.txt').read_text().splitlines()]
    require([r for r,n in roots]==list(range(31)),'indices')
    win = verify_side(True,roots)
    lose = verify_side(False,roots)
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['questions','capacity','win_prefix','excluded_size','loss_boundary',
                     'win_checked','loss_checked','all_cut_minimax'])
    for r,n in roots:
        if r<=9:
            require(brute(r,(1,)*n) and not brute(r,(1,)*(n+1)),r)
        writer.writerow([r,n,win.get((r,0,n,0),'base'),n+1,lose.get((r,0,n+1,0),'base'),
                         'yes','yes','yes' if r<=9 else ''])

if __name__=='__main__':
    main()
