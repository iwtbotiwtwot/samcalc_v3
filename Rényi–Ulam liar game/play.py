"""Play a certified strategy with only the Python standard library."""
import argparse
from pathlib import Path
ROOT = Path(__file__).resolve().parent


def play(rounds):
    caps = dict(tuple(map(int, row.split())) for row in
                (ROOT / "b325908.txt").read_text().splitlines())
    with (ROOT / "win.txt").open() as f:
        table = {(r,a,n,c):t for r,a,n,c,t in (map(int, row.split()) for row in f)}
    size = caps[rounds]
    print(f"Choose a secret integer from 1 through {size:,}. You may lie at most once.")
    replies = []
    # Each interval has the same number of disagreements throughout.
    pieces = [(1,size,0)]
    for r in range(rounds,0,-1):
        a=n=c=0
        for lo,hi,used in pieces:
            if not used:
                n += hi-lo+1
            elif n:
                c += hi-lo+1
            else:
                a += hi-lo+1
        if a+n+c<=1:
            break
        rank = table[r,a,n,c] if n else min(1<<(r-1),a+c-1)
        for lo,hi,_ in pieces:
            if rank<=hi-lo+1:
                cut=lo+rank-1
                break
            rank-=hi-lo+1
        while True:
            answer=input(f"{len(replies)+1}/{rounds}  Is it at most {cut:,}? [y/n/q] ").lower().strip()
            if answer in ("quit","q"):
                return
            if answer in ("y","yes","n","no"):
                break
        yes=answer.startswith("y")
        replies.append((cut,yes))
        updated=[]
        for lo,hi,used in pieces:
            for x,y,truth in [(lo,min(hi,cut),True),(max(lo,cut+1),hi,False)]:
                count=used+(truth!=yes)
                if x<=y and count<=1:
                    updated.append((x,y,count))
        pieces=updated
    if len(pieces)!=1 or pieces[0][0]!=pieces[0][1]:
        raise ValueError("No unique answer under the stated rules.")
    x=pieces[0][0]
    lies=[i for i,(cut,yes) in enumerate(replies,1) if (x<=cut)!=yes]
    print(f"Number {x:,}.",f"Lie on question {lies[0]}." if lies else "No lie.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("questions",nargs="?",default=8,type=int,choices=range(3,31))
    play(parser.parse_args().questions)
