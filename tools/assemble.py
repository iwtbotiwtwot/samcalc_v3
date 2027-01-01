from pathlib import Path
import json,hashlib,re
base=Path(__file__).resolve().parents[1]
p=base/'SAMcalc'
src=p/'samcalc_v4_1.py'
db=json.loads((p/'lm12.json').read_text())
s=src.read_text().replace('samcalc_v4_1','samcalc_v4_3').replace('4.1.0','4.3.0').replace('samcalc 4.1','samcalc 4.3').replace('Calculator v4.1','Calculator v4.3')
s=s.replace('lean_catalog.json','lm12.json')
s=re.sub('_CATALOG_HASH = "[a-f0-9]+"','_CATALOG_HASH = "'+hashlib.sha256((p/'lm12.json').read_bytes()).hexdigest()+'"',s)
parts='\n'.join(f.read_text() for f in sorted((base/'tools/stages').glob('*.py')))
s=s.replace('EXPERIMENTS = {**OBS_EXAMPLES',parts+'\nEXPERIMENTS = {**LAB42, **OBS_EXAMPLES').replace('    if op in OBS_EXAMPLES:return','    if op in LAB42:return _run42(op," ".join(args))\n    if op in OBS_EXAMPLES:return')
s=s.replace('    if args[:1]==["pi-job"]:', '    if args[:1] in (["--bundle"],["--verify-bundle"]):return _bundle_cli42(args)\n    if args[:1]==["pi-job"]:')
s=s.replace('    if args[:1] in (["--bundle"]', '    if args[:1]==["disk-mul"]:return _diskcli43(args[1:])\n    if args[:1] in (["--bundle"]')
from pi43 import patch
s=patch(s)
(p/'samcalc_v4_3.py').write_text(s)
