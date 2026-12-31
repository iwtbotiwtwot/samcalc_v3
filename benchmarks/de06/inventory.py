"""Exercise the other products' own operation menus. No competitive timings."""
from bench import *
import inspect
def inventory():
    y={}
    for name in ['sqrt:2','phi','e','pi','log:2','lemniscate','apery','catalan','gamma','brent']:
        with tempfile.TemporaryDirectory() as d:
            cmd=[yc,'skip-warnings','custom',name,'-dec:100','-hex:0','-compress:0','-verify:1','-mode:ram']
            p=subprocess.run(cmd,cwd=d,stdin=subprocess.DEVNULL,capture_output=True,timeout=30)
            files=list(Path(d).glob('* - Dec - *.txt'))
            y[name]=dict(code=p.returncode,output={f.name:f.read_text().strip() for f in files})
    with g.context(precision=280):
        values={k:str(getattr(g,k)(*args)) for k,args in {
          'atan2':(1,-1),'fib':(100,),'lucas':(100,),'bincoef':(100,40),'fac':(60,),
          'gcdext':(21,55),'iroot':(513,3),'is_square':(81,), 'hamdist':(123,456),
          'popcount':(1023,), 'erf':(1,), 'erfc':(1,), 'gamma':(g.mpfr('1.5'),),
          'const_catalan':(), 'const_euler':(), 'zeta':(3,), 'j0':(1,), 'y0':(1,),
          'log1p':(g.mpfr('1e-90'),),'expm1':(g.mpfr('1e-90'),),'sin_cos':(1,)
        }.items()}
    Path('other.json').write_text(json.dumps(dict(gmpy2=values,ycruncher=y),indent=1))
if __name__=='__main__':inventory()
