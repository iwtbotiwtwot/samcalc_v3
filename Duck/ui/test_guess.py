import unittest,io
from contextlib import redirect_stdout
from unittest.mock import patch
import guess

class OneLie(unittest.TestCase):
    def check(self,answers,number,lie):
        out=io.StringIO()
        with redirect_stdout(out),patch('builtins.input',side_effect=answers):
            guess.play('guess')
        self.assertIn(f'Your number is {number}!',out.getvalue())
        self.assertIn(f'lie was on question {lie}.',out.getvalue())

    def test_games(self):
        self.check('nyyyynnn',7,1)
        self.check('nynnnyyn',17,2)
        self.check(['oops','yes','back']+list('nynnnyyn'),17,2)

    def test_exhaustive(self):
        # Independent secret-number oracle. At each answer, partition the
        # possible (number, lie position) pairs by the actual predicate.
        def visit(r,fresh,spent,possible,i):
            if len(possible)==1:
                self.assertEqual(list(fresh)+[v for span in spent for v in span],[possible[0][0]])
                self.assertEqual(bool(fresh),possible[0][1]==0)
                return 1
            if r<=0:self.fail('Too many questions')
            t=guess.threshold(r,fresh,spent)
            yes,no=[],[]
            for x,lie in possible:
                good,bad=(yes,no) if x<=t else (no,yes)
                good.append((x,lie))
                if not lie:bad.append((x,i))
            if not yes or not no:self.fail('Uninformative question')
            return sum(visit(r-1,*guess.advance(fresh,spent,t,y),pool,i+1)
                       for y,pool in ((True,yes),(False,no)))
        for r in range(3,17):
            n=guess.CAPACITY[r]
            leaves=visit(r,range(n),(),[(x,0) for x in range(n)],1)
            print(r,n,leaves)

    def test_large(self):
        import random
        rng=random.Random(325908)
        for r in range(17,31):
            size=guess.CAPACITY[r]
            for x in (0,1,size//2-1,size//2,size-2,size-1,rng.randrange(size)):
                for lie in range(r+1):
                    fresh,spent=range(size),()
                    lies=[]
                    for i in range(1,r+1):
                        if len(fresh)+sum(map(len,spent))==1:break
                        t=guess.threshold(r-i+1,fresh,spent)
                        y=(x<=t) != (i==lie)
                        lies.append((t,y))
                        fresh,spent=guess.advance(fresh,spent,t,y)
                    self.assertEqual(len(fresh)+sum(map(len,spent)),1)
                    answer=fresh[0] if fresh else spent[0][0]
                    self.assertEqual(answer,x)
                    self.assertEqual([j for j,(t,y) in enumerate(lies,1) if (answer<=t)!=y],
                                     [lie] if 1<=lie<=len(lies) else [])

    def test_all_policy_states(self):
        import gzip
        from pathlib import Path
        with gzip.open(Path(__file__).with_name('guess.gz'),'rt') as f:
            for line in f:
                r,a,n,c,t=map(int,line.split())
                # Deliberate gaps between viable intervals.
                fresh=range(a+2,a+2+n)
                spent=tuple(filter(bool,[range(a),range(a+n+4,a+n+4+c)]))
                cut=guess.threshold(r,fresh,spent)
                self.assertEqual(cut,t-1+(2 if t>a else 0)+(2 if t>a+n else 0))
                for yes in (False,True):
                    v,w=guess.advance(fresh,spent,cut,yes)
                    k=max(0,min(n,t-a))
                    self.assertEqual(len(v),k if yes else n-k)
                    self.assertEqual(sum(map(len,w)),t-k+n-k if yes else a+c-(t-k)+k)
