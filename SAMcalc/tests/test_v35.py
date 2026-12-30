import unittest
from fractions import Fraction as F
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import samcalc_v3_5 as s


class Information(unittest.TestCase):
    def test_profiles(self):
        engines=[]
        for q in (2,3,5):
            e=s.ProjectionRank([(a,b,(a+b)%q) for a,b in product(range(q),repeat=2)],q)
            engines.append(e)
            self.assertEqual(e.profile,(0,1,1,2,1,2,2,2))
            r=e.solve([0,1],[2],[1,2],expand=True)
            self.assertTrue(r['strategy'].verify())
            self.assertEqual(r['cost'],7)
            self.assertEqual(r['strategy'].table.adaptive(faults=1)['cost'],7)
            self.assertIsNone(e.solve([1],[2])['cost'])
            self.assertEqual(e.solve([],[])['cost'],0)
        self.assertEqual(engines[0].solve(),engines[-1].solve())
        with self.assertRaises(ValueError):
            s.ProjectionRank([(0,0),(0,1),(1,0)],2)
        with self.assertRaises(RuntimeError):
            engines[0].solve(max_states=1)
        with self.assertRaises(ValueError):
            engines[0].solve([1,1])
        with self.assertRaises(ValueError):
            engines[0].solve(costs=[0,1,2])

    def test_graph(self):
        edges=[(0,1),(1,2),(2,0),(1,3),(2,3)]
        for m in range(1,6):
            rows=[tuple(x[i]^x[j] for i,j in edges[:m]) for x in product(range(2),repeat=4)]
            a=s.ProjectionRank.graph(edges[:m]).solve()
            self.assertEqual(a,s.ProjectionRank(rows,2).solve())
            self.assertEqual(a['cost'],s.ObservationPlan(list(set(rows))).adaptive(1)['cost'])
        with self.assertRaises(ValueError):
            s.cactus_price(edges)
        with self.assertRaises(ValueError):
            s.cactus_blocks([(0,1),(2,3)])

    def test_cycles(self):
        edges=[(0,1),(1,2),(2,0),(0,3),(3,4),(4,5),(5,0)]
        a=s.cactus_price(edges)
        self.assertEqual(a['cost'],27)
        p=a['phase']
        self.assertEqual(p.replay([(0,'debit'),(0,'tie')]).blocks[0],(-1,1,2))
        self.assertEqual(p.lives,6)
        self.assertEqual(p.plan()['cost']+5,27)
        with self.assertRaises(RuntimeError):
            p.plan(max_states=3)
        with self.assertRaises(ValueError):
            p.next(0,'tie')
        self.assertEqual(s.CyclePhase.start([3],0).active(),())

    def test_completion(self):
        # Six evaluations of quadratics mod 7. Any three determine the word.
        rows=[tuple((a+b*x+c*x*x)%7 for x in range(6)) for a,b,c in product(range(7),repeat=3)]
        price=s.CompletionPrice.validate(rows)
        self.assertEqual(price.J,3)
        self.assertEqual([price.cost(i) for i in range(6)],[3,5,8,11,14,17])
        self.assertEqual(price.cost(10**20),3*(10**20+1)-1)
        with self.assertRaises(ValueError):
            s.CompletionPrice.validate(rows[:-1]+[rows[0]])

    def test_quarter(self):
        r=s.quarter_recover(['1/2','5/8','9/16'])
        self.assertEqual(r['gain'],12)
        self.assertEqual(r['heights_status'],'nonnegative')
        self.assertEqual(len(s.quarter_schedule(1024)),1023)
        self.assertEqual(s.quarter_recover([0])['heights_status'],'incompatible')
        with self.assertRaises(ValueError):
            s.quarter_recover([2])
        for i,b in enumerate(r['solution']):
            x,y=b.to_fraction_bounds()
            self.assertTrue(x<=F(2*i+1,4)<=y)

    def test_carry(self):
        g=s.carry_observations()
        self.assertEqual((len(g['states']),len(g['common'])),(21,241))
        for (i,j),moves in g['common'].items():
            for a,b,p,q,mask in moves:
                self.assertIn((b,a,q,p,mask),g['common'][j,i])

    def test_law(self):
        t=s.event_partition([('1/2',0),('1/4',1),('1/4',1)])
        self.assertEqual(t['law'],{frozenset():F(1,2),frozenset([0]):F(1,2)})
        a,b=t['entropy_bits'].to_fraction_bounds()
        self.assertTrue(a<=1<=b and b-a<F(1,10**25))
        self.assertEqual(s.jump_convolution([1,-1],4),[0,1,F(-1,2),F(-5,6),F(-1,3)])

    def test_catalog(self):
        self.assertEqual(len(s.lean_catalog()),273)
        self.assertIn('Measure.map',s.lean_catalog('Grid.sufficient')[0]['statement'])

if __name__ == "__main__":
    unittest.main()
