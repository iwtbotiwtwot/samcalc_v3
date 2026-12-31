import unittest,json,lab,experiments36 as e
def get(cmd):
    return json.loads(lab.receipt(cmd,24)['result'])
class Optimal(unittest.TestCase):
    def test_receipt(self):
        r=get('certify 1 | 00 10 01 11 | 0 1 1 0 | 1 2')
        self.assertEqual(e.sc.PriceCertificate.loads(r['certificate JSON']).cost,7)
        self.assertEqual(get('certify 2')['minimum worst-case cost'],6)
    def test_play(self):
        self.assertEqual(get('controller 10^100')['upper'],2*10**100+2)
        for i in range(4):
            q='controller 2'
            for k in range(7):
                r=get(q)
                if 'identity' in r:break
                a=r['reply by identity'][i]
                q+=(' | ' if not k else ' ')+str(a)
            self.assertEqual(r['identity'],i)
    def test_bounds(self):
        for cmd in ('certify 6','certify 1 | 00 0 | 0 1 | 1','controller 1 | 1','cube 010','resonance 0 1'):
            with self.assertRaises(ValueError):get(cmd)
        self.assertEqual(get('resonance 1 100 0')['rounds'],101)
        self.assertEqual(get('cube 0110')['components'],4)
        self.assertEqual(get('lemmas')['matches'],334)
