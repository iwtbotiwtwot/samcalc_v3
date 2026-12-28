import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app/src/main/python'))
import mobile as m

class Mobile(unittest.TestCase):
    def test_examples(self):
        for k,(example,*_) in m.COMMANDS.items():
            cmd=k+' '+example
            self.assertIn(cmd,m.guide('Research'))
            self.assertIn(cmd,m.guide('Complete'))
            self.assertNotIn(cmd,m.guide('Scientific'))
            self.assertIn('\n= ',m.evaluate(cmd,32))
        for cmd in m.SCIENCE.split('Examples\n')[1].splitlines():
            self.assertIn('Upper  ',m.evaluate(cmd,32))
    def test_review(self):
        text=m.batch('```text\nsqrt(2)\nforecast UUDU\n```')
        self.assertEqual(text,'sqrt(2)\nforecast UUDU')
        for digits in m.PRECISIONS:
            r=m.evaluate(text,digits)
            self.assertIn('1.41421356237',r)
            self.assertIn('35/54',r)
    def test_reject(self):
        for cmd in ['','ls -a','import os','sqrt(2)\nquit','open("x")','2^1001','capacity 50','1\n'*7,'2^2^3','(2^500)^500','https://example.org']:
            with self.subTest(cmd=cmd),self.assertRaises(ValueError):m.batch(cmd)
