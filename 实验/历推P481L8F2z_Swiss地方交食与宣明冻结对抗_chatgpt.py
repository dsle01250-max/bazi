# P481L8F2z. Integrated replay; Python+V8 cores executed separately, this entry NOT independently run.
# Usage: python script.py frozen-F2x.js frozen-F2y.js
import json, re, subprocess, sys
import swisseph as swe
from pathlib import Path
assert swe.version == "2.10.03"
x=json.loads(subprocess.check_output(["node",sys.argv[1]],text=True))["X"]
raw=Path(sys.argv[2]).read_text(encoding="utf-8")
dates=json.loads(re.search(r'const dates=("(?:[^"\\]|\\.)*");',raw).group(1))
D=[(int(y),int(d[:2]),int(d[2:])) for line in dates.splitlines() for y,*ds in [line.split()] for d in ds]
J={d:swe.julday(*d,0,swe.JUL_CAL) for d in D}
assert len(J)==156
start=swe.julday(822,1,1,0,swe.JUL_CAL)
end=swe.julday(893,1,1,0,swe.JUL_CAL)
def loc(lon,lat):
    t=start; rows=[]
    while True:
        f,ts,a=swe.sol_eclipse_when_loc(t,(lon,lat,0),swe.FLG_MOSEPH)
        if ts[0]>=end: break
        d=min(J,key=lambda d:abs(J[d]+.5-ts[0]))
        assert abs(J[d]+.5-ts[0])<1.5
        rows.append(dict(date=d,flags=f,times=ts[:7],attributes=a[:11]))
        t=ts[0]+3
    return rows
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
A=loc(113+8/60+44/3600,34+23/60+52/3600); C=loc(108.94,34.27)
def match(d):
    j=int(J[tuple(d)]+.5)
    e=min(x["events"],key=lambda e:abs(e["jdn"]-j))
    assert e["jdn"]==j
    return e["k"]
def tally(rows, pred):
    actual={match(r["date"]) for r in rows}
    counts=dict(tp=0,fp=0,fn=0,tn=0)
    for e in x["events"]:
        p=pred(e); g=e["k"] in actual
        counts["tp" if p and g else "fp" if p else "fn" if g else "tn"]+=1
    return counts
b="anchor/-1/peak/all"
out={}
for label,rows in [("yangcheng",A),("changan",C)]:
    out[label]={"rows":rows,"near":tally(rows,lambda e:e["near"]),"positive":tally(rows,lambda e:e["branches"][b]["M"]>0),"onset":tally(rows,lambda e:e["branches"][b]["onset"]),"overlap":tally(rows,lambda e:e["branches"][b]["overlap"])}
assert len(A)==26 and len(C)==27
assert out["yangcheng"]["overlap"]==dict(tp=24,fp=11,fn=2,tn=841)
assert out["changan"]["overlap"]==dict(tp=25,fp=10,fn=2,tn=841)
print(json.dumps(out,ensure_ascii=False,indent=2))
