"""Offline controller integration tests. No Codex inference or native engine."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

RUNNER = Path(__file__).resolve().parents[1]/'duck'
STUB = r'''#!/usr/bin/env python3
import datetime,json,os,sys,time,uuid
from pathlib import Path
def emit(**data):
    print(json.dumps(data),flush=True)
tid=sys.argv[3] if sys.argv[1]=='exec' and sys.argv[2]=='resume' else str(uuid.uuid4())
prompt=sys.stdin.read()
name=Path.cwd().name
mode=os.environ['TEST_MODE']
emit(type='thread.started',thread_id=tid)
emit(type='turn.started')
if '===== READING =====' in prompt:
    reply='READY'
    tokens=10
elif 'The window has closed' in prompt:
    Path("REPORT.md").write_text("deadline report")
    reply="DONE"
    tokens=80
else:
    assert 'The window is open' in prompt
    assert ('Use the whole window' in prompt)==(mode=='discovery')
    if mode!='missing':
        Path('REPORT.md').write_text(name+' initial')
    if mode=='meter':
        f=Path(os.environ['CODEX_HOME'])/'sessions'/datetime.date.today().strftime('%Y/%m/%d')/('rollout-test-'+tid+'.jsonl')
        f.parent.mkdir(parents=True,exist_ok=True)
        with f.open('w') as w:
            for count in [30,30,51]:
                w.write(json.dumps(dict(type='event_msg',payload=dict(type='token_count',info=dict(total_token_usage=dict(output_tokens=count)))))+'\n')
                w.flush()
                time.sleep(.6)
        time.sleep(45)
    if mode in ('deadline','discovery'):
        time.sleep(45)
    if name=='TWO':
        time.sleep(2)
    if mode!='missing':
        Path('REPORT.md').write_text(name+' finished')
    tokens=30
    reply="review complete"
Path(sys.argv[sys.argv.index('-o')+1]).write_text(reply)
emit(type='turn.completed',usage={'input_tokens':123,'output_tokens':tokens})
'''

class Review(unittest.TestCase):
    def trial(self,mode,folder='Run_117R',extra=(),seconds=5000,peers=1,code=0):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            d=base/folder
            d.mkdir()
            (d/'target.md').write_text('Check the assigned evidence.')
            fake=base/'standin'
            fake.write_text(STUB)
            fake.chmod(0o700)
            env=dict(os.environ,DUCK_CODEX=str(fake),TEST_MODE=mode,CODEX_HOME=tmp,DUCK_SKILLS=tmp+'/absent')
            proc=subprocess.run([RUNNER,'--menu','none','-a','none','-t','target.md','-p',str(peers),
                    '-s',str(seconds),'--grace','5','-y',*extra],cwd=d,env=env,
                    stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=22)
            self.assertEqual(proc.returncode,code,proc.stdout)
            directory=next(d.glob('duck_run_*'))
            report=json.loads((directory/'run.json').read_text())
            self.assertIn('window_closed',(directory/'log.jsonl').read_text())
            return report,next(d.glob('DUCK_REPORT*')).read_text()
    def test_staggered(self):
        r,text=self.trial('normal',peers=4)
        self.assertEqual(r['end_reason'],'all_reviews_returned')
        self.assertLess(r['window_seconds_used'],12)
        for name,p in r['peers'].items():
            self.assertEqual(p['turns'],2)
            self.assertEqual(p['finish_reason'],'review_returned')
            self.assertIn(name+' finished',text)
        self.assertEqual(r['usage_total']['output_tokens'],120)
    def test_no_accidental_review(self):
        import runpy
        select=runpy.run_path(str(RUNNER))['select_mode']
        self.assertEqual(select('auto','/tmp/Run_117R/target.md','/tmp'),'review')
        self.assertEqual(select('auto','/tmp/Run_94r/target.md','/tmp'),'discovery')
        self.assertEqual(select('auto','/tmp/Run_118/target.md','/tmp'),'discovery')
    def test_manual(self):
        r,_=self.trial('normal','other',('--mode','review'))
        self.assertEqual(r['mode'],'review')
    def test_missing(self):
        r,_=self.trial('missing','DRX-000117R',code=4)
        self.assertEqual(r['peers']['ONE']['finish_reason'],'missing_report')
    def test_budget(self):
        r,text=self.trial('meter',extra=('--peer-output-limit','50'),code=4)
        p=r['peers']['ONE']
        self.assertEqual(p['meter_latest']['output_tokens'],51)
        self.assertEqual(r['output_tokens_observed'],51)
        self.assertEqual(p['finish_reason'],'output_limit')
        self.assertEqual(p['turns'],2)
        self.assertIn('ONE initial',text)
    def test_deadline(self):
        r,text=self.trial('deadline',seconds=10)
        self.assertEqual(r['end_reason'],'deadline')
        self.assertEqual(r['peers']['ONE']['turns'],3)
        self.assertIn('deadline report',text)
    def test_override(self):
        r,_=self.trial('discovery',extra=('--mode','discovery'),seconds=10)
        self.assertEqual(r['mode'],'discovery')
        self.assertEqual(r['end_reason'],'deadline')

if __name__=='__main__':
    unittest.main()
