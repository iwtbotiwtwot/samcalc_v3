import unittest, json, itertools
from unittest.mock import patch
import samcalc_v3_6 as s
from demo_optimal import four

class Certificates(unittest.TestCase):
    def test_prices(self):
        t=four()
        cert=t.certify(2)
        with patch.object(s.ObservationPlan,'_plan36',side_effect=AssertionError):
            self.assertEqual(s.PriceCertificate.loads(cert.dumps()).cost,6)
        root=cert.strategy.plan['root']
        cert.lower[root][1].pop(0)
        self.assertFalse(cert.verify())
        with self.assertRaises(ValueError):cert.dumps()
        z=t.certify(1)
        z.strategy.plan['cost']-=1
        self.assertFalse(z.verify())

    def test_history(self):
        t=s.ObservationPlan([(0,0),(1,0)],costs=[3,1])
        for b in range(4):
            self.assertEqual(t.certify(b).cost,3*(2*b+1))
        self.assertEqual(t.certify(1,[(0,0)]).cost,6)
        self.assertEqual(s.PriceCertificate.loads(t.residual([1,0]).certify(1).dumps()).cost,6)
        self.assertEqual(t.certify(0,[(0,0)]).cost,0)
        with self.assertRaises(ValueError):s.ObservationPlan([(0,),(0,)]).certify()
        with self.assertRaises(s.SearchLimit):t.certify(1,max_states=1)

    def test_controller(self):
        t=four()
        self.assertIsNone(t.safety_policy(0))
        with self.assertRaises(s.SearchLimit):t.safety_policy(1,max_states=1)
        machine=s.SafetyPolicy.loads(t.safety_policy(1).dumps())
        self.assertTrue(machine.price_bounds(10**100)['optimal_for_all_budgets'])
        self.assertEqual(machine.price_bounds(10**100)['lower'],2*10**100+2)
        for b in range(3):
            def visit(path,live):
                r=machine.replay(b,path)
                self.assertLessEqual(r['paid'],2*b+2)
                if 'target' in r:
                    self.assertEqual(set(live),{r['target']})
                    return
                j=r['column']
                for a in set(row[j] for row in t.rows):
                    nxt={i:k+int(t.rows[i][j]!=a) for i,k in live.items()}
                    nxt={i:k for i,k in nxt.items() if k<=b}
                    if nxt:visit(path+[a],nxt)
            visit([],{i:0 for i in range(4)})
        machine.moves[machine.start][1].clear()
        self.assertFalse(machine.verify())

    def test_small_tables(self):
        # Exhaustive 3-row binary observations. A separate budget game uses lists of lives.
        from functools import lru_cache
        for cols in itertools.product(range(1,4),repeat=2):
            rows=[tuple((c>>i)&1 for c in cols) for i in range(3)]
            for labels in [(0,1,1),(0,1,2)]:
                t=s.ObservationPlan(rows,labels,[1,2])
                if t.witness() is not None:continue
                @lru_cache(None)
                def can(x,B):
                    if len({a for a,r in zip(labels,x) if r>0})<=1:return True
                    return any(c<=B and all(can(tuple(max(0,r-int(row[j]!=a))
                        for row,r in zip(rows,x)),B-c) for a in (0,1)) for j,c in enumerate((1,2)))
                for b in range(3):
                    v=t.certify(b).cost
                    self.assertTrue(can((b+1,)*3,v))
                    self.assertFalse(can((b+1,)*3,v-1))

    def test_components_and_feedback(self):
        self.assertEqual(s.cube_labels([0,1,1,0]),(0,1,2,3))
        self.assertEqual(s.cube_labels([0,0,0,1]),(0,0,0,3))
        for b,c in itertools.product(range(1,9),range(1,4)):
            for slack in range(2*b*c+2):
                k=adv=0
                while k<b-slack//c:
                    k+=1+slack//(2*c)
                    adv+=1
                r=s.resonant_rounds(c,b,slack)
                self.assertEqual(r['advances'],adv)
                self.assertEqual(r['rounds'],1 if slack>=2*b*c else max(2,adv+1))
        self.assertEqual(len(s.lean_catalog('LM09.Table.critical')),1)
