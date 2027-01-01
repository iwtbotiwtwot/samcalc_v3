from pathlib import Path
import subprocess,tempfile,time,sys,os,hashlib
root=Path(__file__).resolve().parents[1]
deps=root.parent/'SAMcalc_Benchmark/de6-deps'
sys.path.append(str(deps/'py'))
import gmpy2 as g
env=dict(os.environ,DUCK_GMP=str(deps/'py'),SAM_VECTOR43=str(root/'dist/vector43.so'))
yc=next((deps/'yc').glob('*/y-cruncher'))
def run(cmd,d):
 t=time.perf_counter()
 a=subprocess.run(cmd,cwd=d,env=env,stdin=subprocess.DEVNULL,capture_output=True,timeout=240,check=True)
 return time.perf_counter()-t,a.stdout
for n in (100000,1000000,10000000):
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)
  for backend in (['native','gmp'] if n==100000 else ['gmp']):
   out=p/backend
   cmd=[sys.executable,'-IB',root/'SAMcalc/samcalc_v4_3.py','pi-job',str(n),'--workers','2','--backend',backend,'--dir',out]
   if n==100000:cmd+=['--cache-merges']
   dt,_=run(cmd,d)
   val=next(out.glob('*/pi.txt')).read_bytes().strip().replace(b'.',b'')
   assert len(val)==n+1
   with g.context(precision=4*n+128):
    ref=g.mpz(g.rint(g.const_pi()*g.mpz(10)**n))
    assert g.mpz(val)==ref
   print(backend,n,dt,'MPFR PASS',hashlib.sha256(val).hexdigest(),flush=True)
   if n==100000:
    next(out.glob('*/merge-0-16.json')).write_text('corrupt')
    _,log=run(cmd,d)
    assert b'reused 2 written 1' in log and next(out.glob('*/pi.txt')).read_bytes().strip().replace(b'.',b'')==val
    print('damaged merge repaired from two cached children')
  dt,_=run([yc,'skip-warnings','custom','pi',f'-dec:{n+20}','-hex:0','-algorithm:0','-compress:0','-verify:1','-mode:ram','-TD:2'],d)
  s=next(p.glob('* - Dec - *.txt')).read_bytes().strip().replace(b'.',b'')
  assert len(s)>=n+2 and g.mpz(s[:n+1])+int(s[n+1]>=53)==ref
  print('y-cruncher',n,dt,'match',flush=True)
