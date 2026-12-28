import unittest, tempfile, io
from pathlib import Path
from contextlib import redirect_stdout
from types import SimpleNamespace
import desk as duck
from mathdesk import parse,calculate,validate

class DuckTests(unittest.TestCase):
    def test_calc(self):
        for request,expected in [('square root of two to 8 decimal places','1.41421356'),('pi to 8 decimal places','3.14159265'),('0.1 plus 0.2','0.3'),('15 percent of 240','36'),('cosine of 60 degrees','0.5'),('2^-3','0.125'),('5 times 20','100'),('square it','9')]:
            with self.subTest(q=request):
                self.assertEqual(calculate(*parse(request,24,'3'))['result'],expected)
    def test_no_execution(self):
        for expr in ("open('x')",'os.system(1)','2**(1+1)','1//2','2**999999999','1e999999'):
            with self.assertRaises((ValueError,SyntaxError)):validate(expr)
    def test_roots(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(duck.roots('2x^2-5x+2=0'),['1/2','2'])
    def test_session(self):
        with tempfile.TemporaryDirectory() as tmp,redirect_stdout(io.StringIO()) as out:
            duck.STATE=Path(tmp)
            duck.LOG=duck.STATE/'history.jsonl'
            d=duck.Desk(SimpleNamespace(digits=24,private=False,no_ai=True,bounds=False))
            for text in ['1/3','multiply it by 3','history','replay 1','plot x^2 from -2 to 2','search Fourier','read 105','research Example?']:
                d.command(text,True)
            self.assertEqual(len(duck.load()),3)
            self.assertIn('Bounds reproduced.',out.getvalue())
            self.assertTrue(list(duck.STATE.glob('drafts/*/target.md')))
            self.assertIn('DRX-000',out.getvalue())
if __name__=='__main__':unittest.main()
