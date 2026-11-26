# P481L8F2bf — Fraction core executed in Python; assembled entry not independently run.
from fractions import Fraction as F
import json
E=[60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]
H=[F(3068055,8400*24)-F(100*e,8400) for e in E]
Q=[-v for v in [65,225,365,485,585,665,665,585,485,365,225,65]]+[65,225,365,485,585,665,665,585,485,365,225,65]
special=[5,11,17,23]
def rates(V):
    r=[F(v)/h for v,h in zip(V,H)]
    d=[H[i]*(r[i]-r[(i+1)%24])/(H[i]+H[(i+1)%24]) for i in range(24)]
    s=[-2*d[i]/H[i] for i in range(24)]
    v=[r[i]+d[i] for i in range(24)]
    for i in special:
        j=i-1
        v[i]=v[j]+s[j]*H[j];s[i]=s[j]
    residual=[v[i]*H[i]+s[i]*H[i]**2/2-V[i] for i in range(24)]
    middev=[abs(s[i])*H[i]**2/8 for i in range(24)]
    jumps=[v[(i+1)%24]-v[i]-s[i]*H[i] for i in range(24)]
    crossings=[];partial=[]
    for i in range(24):
        if v[i]*(v[i]+s[i]*H[i])<0:
            t=-v[i]/s[i];f=v[i]*t+s[i]*t*t/2
            crossings.append([i,float(t),float(H[i]),float(f),float(f-V[i]),float(v[i]),float(v[i]+s[i]*H[i])])
        n=H[i]//1;f=H[i]-n
        a=sum(v[i]+s[i]*(F(j)+F(1,2)) for j in range(n))
        good=a+f*(v[i]+s[i]*(n+f/2))
        assert good==V[i]
        partial.append(a+f*(v[i]+s[i]*(n+F(1,2)))-V[i])
    assert all(x==0 for x in residual)
    return dict(ordinary=sum(residual[i]==0 for i in range(24) if i not in special),special=sum(residual[i]==0 for i in special),max_nonlinear=float(max(middev)),max_jump=float(max(map(abs,jumps))),crossings=crossings,wrong_partial_max=float(max(map(abs,partial))),wrong_partial_exact=sum(x==0 for x in partial))
# Actual 24 rows as transcribed, not mirrored.
pole=[(115,17),(114,36),(112,25),(108,55),(103,67),(97,80),(91,25),(84,55),(78,67),(73,80),(70,25),(68,4),(67,34),(68,4),(70,25),(73,80),(78,67),(84,55),(91,25),(97,80),(103,67),(108,55),(112,25),(114,46)]
leak=[(27,40),(27,29),(26,74),(26,10),(25,9),(23,74),(22,42),(22,10),(19,75),(18,74),(18,10),(17,55),(17,44),(17,55),(18,10),(18,74),(19,75),(21,10),(22,42),(23,74),(25,9),(26,10),(26,74),(27,29)]
mid=[(82,22),(82,64),(84,40),(87,21),(90,79),(95,33),(100,38),(105,43),(109,81),(113,55),(116,36),(118,12),(118,54),(118,12),(116,36),(113,55),(109,81),(105,43),(100,38),(95,33),(90,79),(87,21),(84,40),(82,64)]
def tm(table,factor,q=Q):
    vals=[84*a+b for a,b in table];vals+=[vals[0]]
    pred=[factor*v for v in q]
    err=[F(vals[i+1]-vals[i])-pred[i] for i in range(24)]
    cum=[sum(err[:i]) for i in range(25)]
    return dict(within=sum(abs(e)<=1 for e in err),exact=sum(e==0 for e in err),max=float(max(map(abs,err))),cummax=float(max(map(abs,cum))),bad=[(i,float(e)) for i,e in enumerate(err) if abs(e)>1],err=[float(e) for e in err],year=float(sum(err)))
polefix=pole.copy();polefix[1]=(114,46)
leakfix=leak.copy();leakfix[7]=(21,10)
KQ=Q.copy();KQ[2]=-265
kp=polefix.copy();kp[0]=(115,0);kp[14]=(72,25)
kl=leakfix.copy();kl[1]=(21,29);kl[2]=(27,74);kl[8]=(90,75)
km=mid.copy();km[2]=(84,39);km[9]=(113,54);km[10]=(116,26);km[12]=(18,54);km[22]=(84,39);km[23]=(82,0)
c=F(21,25)*F(12386,16277)
out=dict(E=rates(E),Q=rates(Q),tables={name:tm(tab,k,q) for name,tab,k,q in [('leak',leak,F(7,40),Q),('leakfix',leakfix,F(7,40),Q),('pole',pole,F(21,25),Q),('polefix',polefix,F(21,25),Q),('mid',mid,-c,Q),('leak_literal',leak,-F(7,40),Q),('mid_literal',mid,c,Q),('K_leak',kl,F(7,40),KQ),('K_pole',kp,F(21,25),KQ),('K_mid',km,-c,KQ)]})
print(json.dumps(out,indent=2))
