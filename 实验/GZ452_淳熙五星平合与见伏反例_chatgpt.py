import math,json,swisseph as s
from fractions import Fraction as F
D=5640;Y=2059974;N=52421982
P=[("水",s.MERCURY,65354551),("金",s.VENUS,329317050),("火",s.MARS,439880165),("木",s.JUPITER,224971565),("土",s.SATURN,213243806)]
B="戌酉申未午巳辰卯寅丑子亥"
def diff(a,b):return (a-b+180)%360-180
def pos(j,p):return s.calc_ut(j,p,s.FLG_MOSEPH|s.FLG_NONUT)[0]
def date(j):return [*s.revjul(j+1/3,s.JUL_CAL)[:3],round(s.revjul(j+1/3,s.JUL_CAL)[3],4)]
def jd(y,m,d):return s.julday(y,m,d,0,s.JUL_CAL)-1/3
def phase(j,p):return diff(pos(j,p)[0],pos(j,s.SUN)[0])
def roots(a,b,p):
    out=[];x=a
    while x<b:
        y=min(b,x+.5);f,g=phase(x,p),phase(y,p)
        if f*g<=0 and abs(f-g)<20:
            l,r=x,y
            for _ in range(35):
                c=(l+r)/2
                if phase(l,p)*phase(c,p)<=0:r=c
                else:l=c
            z=(l+r)/2
            if not out or abs(z-out[-1])>.001:out.append(z)
        x=y
    return out
def best(l,target):
    cuts=sorted(set([0,360]+[(x-30*k)%360 for x in l for k in range(12)]))
    return max(sum(B[int((x-(a+b)/2)%360//30)]==t for x,t in zip(l,target)) for a,b in zip(cuts,cuts[1:]))
def run():
    Q=N*Y;idx=Q//D%60;near=math.floor(s.julday(1185,12,15,0,s.JUL_CAL)+.5);j=near+(idx-(near+49)%60+30)%60-30
    w=j-.5+Q%D/D-1/3
    mean=[]
    for name,p,v in P:
        per=v/(100*D);first=(-100*Q)%v/(100*D);t=w+first
        rr=roots(t-450,t+450,p)
        real=min(rr,key=lambda z:abs(z-t))
        mean.append(dict(planet=name,period=round(per,6),first=round(first,6),meanDate=date(t),realDate=date(real),delta=round(real-t,6),allRoots=[date(z) for z in rr]))
    cases=[]
    for y,m,d in [(1186,8,29),(1186,8,30),(1186,9,15)]:
        pts=[]
        for h in range(24):
            t=jd(y,m,d)+h/24
            row=[phase(t,p) for _,p,_ in P]
            limits=[(15 if row[0]>=0 else 19)*360/365.25,None,19*360/365.25,13*360/365.25,17*360/365.25]
            pts.append(dict(h=h,phase=row,hidden=[None if z is None else abs(v)<=z for v,z in zip(row,limits)]))
        cases.append(dict(date=[y,m,d],midnight=[round(x,6) for x in pts[0]["phase"]],counts=[None if k==1 else sum(v["hidden"][k] for v in pts) for k in range(5)],fourHidden=sum(all(v["hidden"][k] for k in [0,2,3,4]) for v in pts)))
    old=[]
    for label,a,b,solar in [("early lunar 12",jd(1168,1,12),jd(1168,2,11),False),("early solar chou",jd(1167,12,20),jd(1168,2,5),True)]:
        vals=[]
        for i in range(round((b-a)*24)):
            t=a+i/24
            if solar and not 285<=pos(t,s.SUN)[0]<315:continue
            l=[pos(t,p)[0] for _,p,_ in P]
            vals.append((best(l,"申酉戌亥丑"),t,l))
        v=max(vals,key=lambda x:x[0])
        old.append(dict(label=label,n=len(vals),max=v[0],date=date(v[1]),lon=[round(x,6) for x in v[2]]))
    mars=[]
    for frac in [F(65,100),F(6572,10000)]:
        p=4398801+frac;t=(-Q)%p/D
        mars.append(dict(period=float(p/D),first=float(t),meanDate=date(w+float(t))))
    count=Q*100//224971565+1
    u=F((count*18974165)%205998110,564000)
    half=F(1836224,10000);step=F(152185,10000)
    assert half<=u<half+step
    corr=-1.72*float((u-half)/step)
    return dict(version=s.version,Q=Q,winter=date(w),mean=[{k:v for k,v in x.items() if k!="allRoots"} for x in mean],visibility=cases,early1168=old,marsVariant=mars,jupiterLocal=dict(count=count,anomaly=float(u),correction=corr,residual=mean[3]["delta"]-corr))
if __name__=="__main__":print(json.dumps(run(),ensure_ascii=False,indent=2))
