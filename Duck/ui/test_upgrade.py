import unittest,contextlib,io,re,os,json,tempfile,sys
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
import desk as duck,extras,large

class Upgrade(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home=Path(tmp.name)
        env=patch.dict(os.environ,HOME=str(self.home))
        env.start();self.addCleanup(env.stop)
        self.d=duck.Desk(SimpleNamespace(no_ai=True,mode=None,bounds=False,private=True,digits=24))
    def invoke(self,s):
        with contextlib.redirect_stdout(io.StringIO()) as out:self.d.command(s,True)
        return out.getvalue()
    def test_guides(self):
        self.invoke('guide save')
        for p in extras.GUIDES.glob('*.md'):
            self.assertEqual(p.read_bytes(),(self.home/'Duck/Guides'/p.name).read_bytes())
            s=p.read_text()
            for block in re.findall('~~~text\n(.*?)\n~~~',s.replace(chr(96)*3,'~~~'),re.S):
                for line in block.splitlines():self.invoke(line)
        self.invoke('export')
        data=next((self.home/'Duck/Exports').glob('*')).read_text()
        self.assertNotIn(str(self.home),data)
        self.assertNotIn('"question"',data)
        self.assertIn('"contains_one": true',data)
        self.assertIn('23.460010',data)
    def test_language(self):
        cases=[
            ('Convert the integer 1000 to balanced ternary trits and convert it back to verify equality.','++0+00+'),
            (r'Compute $\sin(1)$ and $\cos(1)$ at scale 64 and verify $\sin^2(1) + \cos^2(1)$ encloses 1.','YES'),
            (r'Evaluate $\pi$ and $\ln(2)$ at scale 128 and print their decimal bounds to 30 places.','0.693147180559945309417232121459'),
            ('Compute the square root of 2 at scale 96 and return outward decimal bounds to 20 places.','1.41421356237309504881'),
            ('solve x^3 - 2 = 0','1.259921'),
            ('plot x^3 - 3x from -3 to 3','61 samples'),
            ('What is the compound interest on 1000 at 5 percent for 30 years?','3321.94'),
            ('What is the difference between 1/7 and its 6-digit repeating decimal?','1/7000000')]
        for q,needle in cases:
            with self.subTest(q=q):self.assertIn(needle,self.invoke(q))
    def test_precision(self):
        with patch.object(sys.stdin,'isatty',return_value=True),patch('builtins.input',return_value='') as ask:
            class Screen(io.StringIO):
                def isatty(self):return True
            with contextlib.redirect_stdout(Screen()) as out:
                self.d.command('sqrt(2) to 100K decimal places',True)
                ask.assert_called_once()
                self.assertIn('100,000',out.getvalue())
        data=next((self.home/'Duck/Results').glob('*')).read_text().strip()
        self.assertEqual(len(data),100002)
        import hashlib
        self.assertEqual(hashlib.sha256((data+'\n').encode()).hexdigest(),self.d.last['sha256'])
        self.assertLess(len(json.dumps(self.d.last)),1100)
        self.assertEqual(large.allocated,[])
        self.assertIn('0.000',self.invoke('sqrt(0) to 10001 decimal places'))
        self.assertIn('3.000',self.invoke('sqrt(9) to 10001 digits'))
        with self.assertRaises(ValueError):self.invoke('pi to 100000 digits')
if __name__=='__main__':unittest.main()
