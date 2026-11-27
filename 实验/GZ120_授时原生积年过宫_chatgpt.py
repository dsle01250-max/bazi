#!/usr/bin/env python3
# GZ120 native conditional reconstruction; uses frozen P273 data only. No modern ephemeris.
from pathlib import Path
import runpy, math, bisect
p=runpy.run_path(str(Path(__file__).resolve().parent/"P273_元史黄赤道率_周应无拟合及十二次单锚_chatgpt.py"))
C,Y,A,B=365.2575,365.2425,88.909225,93.712025
names,w,to_y,to_r=p["NAMES"],p["YELLOW"],p["to_y"],p["to_r"]
def coord(n,d):return sum(w[:names.index(n)])+d
h0=(-to_y(-10))%C
bounds=[("斗",3.7685),("女",2.0638),("危",12.6491),("奎",1.7363),("胃",3.7456),("畢",6.8805),("井",8.3494),("柳",3.868),("張",15.2606),("軫",10.0797),("氐",1.1452),("尾",3.0115)]
ys=[(coord(n,d)-coord("箕",h0))%C for n,d in bounds];rs=[to_r(y) for y in ys]
D=[8,5,5,7,9,10,9,9,10,12,13,12]
def F(t):return (5133200-(31*t+24600)*t)*t/1e8
def S(t):return (4870600-(27*t+22100)*t)*t/1e8
def vF(n):return 1+F(n+1)-F(n)
def vS(n):return 1-S(n+1)+S(n)
def mid(n):return n*(Y-(n//100)*.0001)
def calc(N,model,qtype,wrong=False):
    dr=N*C-mid(N);dr1=(N+1)*C-mid(N+1)
    r0,r1=10-dr,10-dr1
    hh0,hh1=(-to_y(-r0))%C,(-to_y(-r1))%C
    delta=(r0-hh0)-(r1-hh1)
    q=(C if qtype=="A" else Y)/4+delta/4
    ends=[0,q,2*q,3*q,Y+delta];edge=[0,A,A+B,A+2*B,Y]
    day0=.06+mid(N);days=[math.floor(day0+x) for x in edge];frac=[(day0+x)%1 for x in edge]
    gaps=[b-a for a,b in zip(days,days[1:])]
    v0=[vF(0),1,vS(0),1,vF(0)]
    midnight=[v-f*r for v,f,r in zip(ends,frac,v0)]
    rates=[];acc=[midnight[0]];deltas=[]
    for k,n in enumerate(gaps):
        v=[vF(i) if k==0 else vS(i) if k==2 else (vS(i) if k==1 else vF(i)) if wrong else 1 if i==0 else vS(n-i) if k==1 else vF(n-i) for i in range(n)]
        d=(midnight[k+1]-midnight[k]-sum(v))/n;deltas.append(d)
        for x in v:
            rates.append(x+d);acc.append(acc[-1]+x+d)
    yy=[(coord(n,d)-coord("箕",hh0))%C for n,d in bounds] if model=="fixed" else [to_y(r+dr) for r in rs]
    res=[]
    for i,y in enumerate(yy):
        j=bisect.bisect_right(acc,y)-1
        res.append(j+(y-acc[j])/rates[j]-frac[0]-i*Y/12)
    err=[x-d for x,d in zip(res,D)]
    rms=lambda v:math.sqrt(sum(x*x for x in v)/len(v))
    return dict(N=N,model=model,qtype=qtype,wrong=wrong,dr=dr,hh0=hh0,frac=frac,gaps=gaps,deltas=deltas,res=res,rmse=rms(err),within=sum(abs(x)<=1 for x in err),alt6=rms([x-1 if i==1 else x for i,x in enumerate(err)]),endpointError=acc[-1]-midnight[-1])
if __name__=="__main__":
    for n in [0,19,313,318,319,329]:
        for m in ["fixed","red"]:
            for q in ["A","B"]:print(calc(n,m,q))
    print("negative",calc(319,"fixed","A",True))
