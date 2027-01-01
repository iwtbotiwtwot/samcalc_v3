from pathlib import Path
import os,sys,tempfile,subprocess,hashlib,time
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
 cmd=[sys.executable,'-IB',root/'SAMcalc/samcalc_v4_3.py','pi-job','1000000','--workers','2','--dir',d]
 t=time.perf_counter()
 subprocess.run(cmd,env=dict(os.environ,SAM_VECTOR43=str(root/'dist/vector43.so'),DUCK_GMP='/missing'),check=True)
 print('native time',time.perf_counter()-t)
 val=next(Path(d).glob('*/pi.txt')).read_bytes().strip().replace(b'.',b'')
 assert len(val)==1000001 and hashlib.sha256(val).hexdigest()=='130203eb055a962b8441af76c22b75627ec18c672a485904e567f59251e8ee18'
 print('native million PASS')
