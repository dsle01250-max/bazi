# IR060 replay recipe; executed this round: four Python CLI and five V8 scripts separately, not this full recipe.
from pathlib import Path
import subprocess,hashlib,json,sys
root=Path(__file__).resolve().parent.parent
names=['IR051_gh81_clock','IR052_gh137_solar','IR053_gh137_axes','IR054_yunus','IR055_watch','IR056_jingchu','IR057_jingchu_eclipse','IR058_jingchu_clock','IR059_yuanjia']
def blob(b):
 return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
rows=[]
for n in names:
 ext='.py' if n.startswith(('IR054','IR055','IR056','IR057')) else '.mjs'
 path=root/'实验'/(n+ext)
 cmd=[sys.executable if ext=='.py' else 'node',str(path)]
 p=subprocess.run(cmd,capture_output=True)
 expected=(root/'原始结果'/(n+'.json')).read_bytes()
 rows.append(dict(name=n,source=blob(path.read_bytes()),expected=blob(expected),stdout=blob(p.stdout),exit=p.returncode,byte_equal=p.stdout==expected,stderr=p.stderr.decode(errors='replace')))
print(json.dumps(rows,ensure_ascii=False,indent=2))
raise SystemExit(0 if all(x['byte_equal'] and x['exit']==0 for x in rows) else 1)
