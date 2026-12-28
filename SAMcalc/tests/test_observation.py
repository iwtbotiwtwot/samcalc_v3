"""Run with python3 -B SAMcalc/tests/test_observation.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import samcalc_v3_2 as sc


class Observations(unittest.TestCase):
    def test_forecast_against_permutations(self):
        for n in range(3,9):
            trials, turns = Counter(), Counter()
            for seq in permutations(range(n)):
                signs=''.join('U' if x<y else 'D' for x,y in zip(seq,seq[1:]))
                trials[signs[:-1]]+=1
                turns[signs[:-1]]+=signs[-1]!=signs[-2]
            for word,count in trials.items():
                p=F(turns[word],count)
                self.assertEqual(sc.turn_probability(word),p)
                self.assertIn(word,sc.turn_history(p))

    def test_sampling(self):
        for q in range(2,9):
            for x in product((0,1),repeat=q):
                sizes=range(1,q//2+1)
                obs=sc.sampling_error(x,sizes)['by_size']
                y=[v['mse'] for v in obs.values()]
                j=[v-x[i-1] for i,v in enumerate(x)]
                expected=tuple(sum(v*j[i-d] for i,v in enumerate(j)) for d in sizes)
                self.assertEqual(sc.jump_correlations(q,y)['correlations'],expected)

    def test_rates(self):
        p=[F(1,2),F(5,8),F(9,16)]
        masses=tuple(F(i,16) for i in (1,3,5,7))
        self.assertEqual(sc.clock_rates(p)['masses'],masses)
        e=F(1,1000)
        for signs in product((-1,1),repeat=3):
            data=sc.clock_rates([x+e*s for x,s in zip(p,signs)],e)
            self.assertTrue(all(lo<=m<=hi for m,(lo,hi) in zip(masses,data['bounds'])))

    def test_schedules(self):
        self.assertEqual(sc.schedule_ambiguity("0"*10),3)
        self.assertEqual(sc.schedule_ambiguity("01"*5),2049)
        self.assertEqual(sc.sensor_capacity([1]*14),54)
        self.assertEqual(sc.sensor_capacity([1]+[0]*6+[1]),24)
        u=3**4096
        self.assertEqual(sc.sensor_capacity([3*u,2*u,0,0,u,0,0,u,0,u,0,0,0,u]),56*u+12)

    def test_game(self):
        path=Path(__file__).resolve().parents[2]/'Rényi–Ulam liar game/b325908.txt'
        if path.exists():
            for line in path.read_text().splitlines():
                q,n=map(int,line.split())
                self.assertEqual(sc.one_lie_capacity(q),n)
        self.assertEqual(sc.one_lie_capacity(49),10755932877130)
        with self.assertRaises(ValueError):sc.one_lie_capacity(50)

    def test_invalid(self):
        for fn,args in [(sc.turn_probability,('X',)),(sc.turn_history,('35/54',3)),
                        (sc.clock_rates,([2],)),(sc.jump_correlations,(4,[1])),
                        (sc.sensor_capacity,([-1],)),(sc.schedule_ambiguity,('',))]:
            with self.assertRaises(ValueError):fn(*args)


if __name__=='__main__':
    unittest.main()
