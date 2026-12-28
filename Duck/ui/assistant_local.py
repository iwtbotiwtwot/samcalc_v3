"""Read-only, CPU-only DI translation using the Run 112 model identity checks."""
import subprocess, re
from di import MODEL, EXE, RUNTIME, SHA, BIN, verify

def propose(question):
    if len(question)>420 or '<|' in question or not question.isprintable():
        raise ValueError("Use a short, single-line question.")
    for path,digest in [(EXE,BIN),(MODEL,SHA)]:
        st=path.stat()
        verify(path,(st.st_dev,st.st_ino,st.st_size,st.st_ctime_ns),digest)
    text="""Translate a single numerical question to one calculator expression. Never compute the answer. Use only numbers, + - * / ** (integer powers), pi, sqrt, log (natural), exp, abs, sin, cos (radians). If uncertain or the request is not a calculation, output UNKNOWN. No prose.
Area of a disk of radius 3 -> pi*3**2
Length of the diagonal of a 7 by 3 rectangle -> sqrt(7**2+3**2)
Question: """+question
    prompt='<|im_start|>user\n'+text+' /no_think<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'
    cmd=[str(EXE),'-m',str(MODEL),'-ngl','0','-t','3','-c','2048','-n','80','--temp','0','--no-warmup','--no-display-prompt','--no-conversation','--simple-io','--grammar',r'root ::= ("UNKNOWN" | [0-9a-z+*/(). -]+)','-p',prompt]
    proc=subprocess.run(cmd,env=dict(PATH='/usr/bin:/bin',LD_LIBRARY_PATH=str(RUNTIME),LANG='C.UTF-8'),stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=100)
    if proc.returncode: raise ValueError("Local model failed. Use a direct expression.")
    return proc.stdout.strip().removesuffix('[end of text]').strip()
