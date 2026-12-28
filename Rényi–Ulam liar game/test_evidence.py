"""Small transcript replay and deliberate certificate corruption checks."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent

class Evidence(unittest.TestCase):
    def test_play(self):
        for n,answers,expected in [(8,"nynnnyyn","Number 18. Lie on question 2."),
                                    (30,"nnnyynynynyynynyynnnnnnyynnyyy","Number 28,547,613. Lie on question 17."),
                                    (30,"n"*30,"Number 32,207,208. No lie.")]:
            out=subprocess.check_output([sys.executable,str(ROOT/"play.py"),str(n)],
                                        input="\n".join(answers)+"\n",text=True)
            self.assertIn(expected,out)

    def test_corruption(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp)
            for f in ("b325908.txt","win.txt","lose.txt","verify.py","audit.py"):
                shutil.copyfile(ROOT/f,tmp/f)
            for name,token in [("win.txt","30 0 32207208 0 16103604"),
                               ("lose.txt","30 0 32207209 0 16103604"),
                               ("b325908.txt","30 32207208")]:
                path=tmp/name
                original=path.read_text()
                self.assertIn(token,original)
                altered=token.rsplit(" ",1)[0]+" "+str(int(token.split()[-1])+1)
                path.write_text(original.replace(token,altered))
                for script in ["verify.py","audit.py"]:
                    with self.subTest(name=name,script=script):
                        result=subprocess.run([sys.executable,str(tmp/script)],capture_output=True)
                        self.assertNotEqual(result.returncode,0)
                        self.assertIn(b'ValueError',result.stderr)
                path.write_text(original)

if __name__=="__main__":
    unittest.main()
