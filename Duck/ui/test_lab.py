import contextlib,io,json,os,subprocess,sys,tempfile,unittest
from pathlib import Path
import lab

class LabTests(unittest.TestCase):
    def cli(self,*commands):
        with tempfile.TemporaryDirectory() as d:
            p=subprocess.run([sys.executable,'-IB','desk.py','--no-ai'],cwd=Path(__file__).parent,
                input='\n'.join((*commands,'quit'))+'\n',env=dict(os.environ,HOME=d),text=True,
                capture_output=True,timeout=45,check=True)
            return p.stdout,p.stderr,[f.read_text() for f in (Path(d)/'Duck/Exports').glob('*.md')]

    def test_examples(self):
        self.assertEqual(len(lab.EXAMPLES),141)
        for op,args in lab.EXAMPLES.items():
            if op=='gln' and not (Path(os.environ.get('DUCK_GLN',Path.home()/'SAM_Research_Overflow/LeanMachine/GLnDesk'))/'catalog.sqlite').is_file():continue
            if op in lab.sc.acc_EXAMPLES:
                try:lab.sc.acc_lib()
                except ValueError:continue
            with self.subTest(op=op):
                data=lab.receipt((op+' '+args).strip(),24)
                self.assertTrue(json.loads(data['result']))

    def test_lab_accuracy(self):
        def get(t):return json.loads(lab.receipt(t,24)['result'])
        self.assertIn('3.432488659403747092',get('risk 80')['failure'])
        self.assertEqual(get('spectrum 8'),get('bands 8 1/12 1/3 -1/9 1/9'))
        self.assertEqual(get('recover 4 1 1 | 30 999 -34 36')['word'],[1,0,-1,1])
        self.assertEqual(get('recover 4 0 0 | ? ? ? ?')['feasible'],81)
        self.assertTrue(get('phase 0 3 6')['exact zero'])
        self.assertEqual(get('floorsum 10^100 2 1 0')['sum'],10**100*(10**100-2)//4)

    def test_web(self):
        out,err,files=self.cli('version','1+2','spectrum 96','replay 2','ans*2','export full')
        self.assertFalse(err)
        for x in ['1.3.0','Result reproduced','→ 6']:self.assertIn(x,out)
        self.assertNotIn('abbreviated',files[0])
        data=json.loads(files[0].split('~~~json')[2].split('~~~')[0])
        self.assertEqual(sum(data['result']['counts by misses']),3**96)

    def test_compare(self):
        out,err,_=self.cli('digits 80','compare 10^1000+1 and 10^1000',
            'compare -1/(2*(sqrt(1+10^-1000)+1)^2) and -1/8',
            'compare (10^500*(sqrt(10^1000+1)-10^500)-1/2)*10^1000 and -1/8',
            'compare sqrt(2)^2 and 2','sin(10^1000)')
        self.assertFalse(err)
        self.assertEqual(out.count('First is larger'),3)
        self.assertEqual(out.count('e-1002'),2)
        self.assertIn('Equality is unresolved',out)
        self.assertIn('0.65335979821036985',out)

    def test_failed_bounds(self):
        out,err,_=self.cli('sqrt(2)','spectrum 5','bounds','--help','duck guide')
        self.assertIn('Even length',err)
        self.assertIn('No bounds were produced',out)
        self.assertIn('Give this to your LLM',out)

    def test_large_fixed(self):
        out,err,_=self.cli('pi and log(2) at scale 4096 to 1800 places')
        self.assertFalse(err)
        self.assertGreater(len(out),7200)

    def test_invalid(self):
        for t in ['recover 4 1','moment 10 2 1 0 30 3','spectrum 1025','angle 0 0','walk 5 2 2',
                  'risk 999','probability 1/2 -2','decode 10','floorsum 5 0 1 0','phase __import__("os")']:
            with self.subTest(t=t),self.assertRaises(ValueError):lab.receipt(t,24)
