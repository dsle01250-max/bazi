# P481L8F2ac Python core, run with JS audit result JSON. Core actually executed; saved CLI NOT_RUN.
import sys,json,math,statistics
import swisseph as swe
assert swe.version=="2.10.03"
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
geo=(113+8/60+44/3600,34+23/60+52/3600,0)
data=json.load(open(sys.argv[1],encoding="utf-8"))["inputs"]
out=[]
for j,m,rr,u,L in data:
    f,t,a=swe.sol_eclipse_when_loc(j-1.5,geo,swe.FLG_MOSEPH)
    assert abs(t[0]-(j-.5))<1.5
    assert t[1]>0 and t[4]>t[1]
    full=(t[4]-t[1])*1440
    start=max(t[1],t[5]) if t[5]>0 else t[1]
    end=min(t[4],t[6]) if t[6]>0 else t[4]
    assert end>=start
    vis=(end-start)*1440
    T=18*m/15*(1+rr/8400)
    out.append(dict(jdn=j,flags=f,maximumUT=t[0],contact1=t[1],contact4=t[4],sunrise=t[5],sunset=t[6],magIMCCE=a[0],magNASA=a[8],alt=a[5],full=full,visible=vis,linear=T*14.4,circle=18*math.sqrt(2*m/15-(m/15)**2)*(1+rr/8400)*14.4,linearVisible=max(0,min(u+T/2,L)-max(u-T/2,-L))*14.4))
metrics=[]
for sel in [out,[r for r in out if r["linear"]>0]]:
    for p,t in [("linear","full"),("circle","full"),("linearVisible","visible")]:
        err=[r[p]-r[t] for r in sel]
        metrics.append([len(sel),p,t,statistics.mean(map(abs,err)),statistics.mean(err),max(map(abs,err))])
print(json.dumps(dict(rows=out,metrics=metrics),ensure_ascii=False,indent=2))
