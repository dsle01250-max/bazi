import swisseph as s, math, collections, json
import numpy as np
from scipy.optimize import brentq
Y=365.25
t0=s.julday(-245,2,3,0,s.JUL_CAL)
end=t0+70*Y
def west(t):
    a=s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
    b=s.calc_ut(t,s.JUPITER,s.FLG_MOSEPH)[0][0]
    return (a-b+180)%360-180
grid=np.arange(t0-400,end+400,5)
vals=[west(t) for t in grid]
events={}
for d in [0,9,11,15]:
    events[d]=[brentq(lambda t:west(t)-d,a,b,xtol=1e-7) for a,b,x,y in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]) if x<d<=y]
def summarize():
    P=395+105/240
    R=13*Y/12
    preds={
        "reset395": [t0+(i//12)*12*Y+(i%12)*P for i in range(70)],
        "reset13_12": [t0+(i//12)*12*Y+(i%12)*R for i in range(70)],
        "continuous395": [t0+i*P for i in range(70)],
        "continuous_consistent": [t0+i*12*Y/11 for i in range(70)],
        "annual": [t0+i*Y for i in range(70)]
    }
    out={}
    for shift in [-90,0]:
        a=t0+shift
        def bin_(ts):
            res=collections.defaultdict(list)
            for t in ts:
                n=math.floor((t-a)/Y)
                if 0<=n<70: res[n].append(t)
            return res
        for d,ev in events.items():
            E=bin_(ev)
            rec={"actual_n":sum(map(len,E.values())),"empty":[246-i for i in range(70) if not E[i]],"double":[246-i for i in range(70) if len(E[i])>1],"models":{}}
            for k,pr in preds.items():
                Pbin=bin_(pr)
                keys=[i for i in range(70) if len(E[i])==len(Pbin[i])==1]
                errors=[Pbin[i][0]-E[i][0] for i in keys]
                rec["models"][k]={"count":sum(map(len,Pbin.values())),"paired":len(keys),"mae":round(float(np.mean(np.abs(errors))),3),"bias":round(float(np.mean(errors)),3)}
            out[f"{shift}:{d}"]=rec
    return out
print(json.dumps(summarize(),ensure_ascii=False,indent=2))
