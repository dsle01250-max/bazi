# GZ125 ChatGPT-Web 2026-11-28; executed core from Python kernel.
import swisseph as swe, numpy as np, collections, json
from collections import defaultdict
planets=[swe.SUN,swe.MOON,swe.MERCURY,swe.VENUS,swe.MARS,swe.JUPITER,swe.SATURN]
def run(y):
    counts=defaultdict(list)
    equal=np.zeros(3,dtype=int)
    max_states=defaultdict(int)
    example=None
    total=0
    for m in range(1,13):
        start=swe.julday(y,m,15,1-8)
        for h_idx in range(12):
            h=(h_idx+1)%12
            rec=[]
            for i in range(60):
                t=start+(120*h_idx+2*i+1)/1440
                l=[swe.calc_ut(t,p,swe.FLG_MOSEPH)[0][0] for p in planets]
                a=swe.houses_ex(t,35,110,b'P')[1][0]
                signs=tuple(int(x//30) for x in l)
                S=(10-signs[0])%12; M=(10-signs[1])%12
                C=(S+3-h)%12
                B0=M; B1=(M+9-h)%12; B2=(C+6)%12
                equal+=np.array([B0==B1,B0==B2,B1==B2],int)
                rec.append((C,B0,B1,B2, int(l[1]/(360/27)),int(l[1]),int(a//30),int(a),signs))
            models={
             'base': lambda r: (),
             'C':lambda r:(r[0],),
             'CB0':lambda r:(r[0],r[1]),
             'CB1':lambda r:(r[0],r[2]),
             'CB2':lambda r:(r[0],r[3]),
             'CB0_moon27':lambda r:(r[0],r[1],r[4]),
             'CB0_moon1deg':lambda r:(r[0],r[1],r[5]),
             'CB0_ASCsign':lambda r:(r[0],r[1],r[6]),
             'CB0_ASC1deg':lambda r:(r[0],r[1],r[7]),
             'seven':lambda r:r[8],
             'seven_ASCsign':lambda r:(r[8],r[6]),
             'seven_ASC1deg':lambda r:(r[8],r[7]),
            }
            for k,f in models.items():
                freq=collections.Counter(map(f,rec))
                counts[k].extend([2*freq[f(r)] for r in rec])
                max_states[k]=max(max_states[k],len(freq))
            assert [models['CB0'](r)[1] for r in rec]==[(models['CB1'](r)[1]-9+h)%12 for r in rec]
            if example is None and len(set((r[0],r[1]) for r in rec))==1 and len(set(r[7] for r in rec))>30:
                example=(y,m,h,rec[0],rec[-1])
            total+=len(rec)
    result={k:dict(mean=float(np.mean(v)),median=float(np.median(v)),p90=float(np.percentile(v,90)),max=int(max(v)),unique2min=sum(i==2 for i in v),statesmax=max_states[k]) for k,v in counts.items()}
    return dict(year=y,total=total,equal=equal.tolist(),result=result,example=example)
if __name__=='__main__':
    print(swe.version)
    print(json.dumps([run(1602),run(2024)],ensure_ascii=False,indent=1))
