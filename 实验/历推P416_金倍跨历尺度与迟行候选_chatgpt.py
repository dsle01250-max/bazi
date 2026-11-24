"""P416: independent frozen-window recheck, native-day scale and Wujili controls."""
from pathlib import Path
import runpy
g=runpy.run_path(str(Path(__file__).with_name("历推P415_金水双合历元与疾行日度转移_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
def native_prog(rs,d,mode):
    T=(S+d)/U;Q=T/4;L=T/24;H=F(137,9)
    c=2*rs[1]-rs[0]-rs[2]
    B=[None]+[F(rs[i]+rs[i+1],2)+F(c,4) for i in range(4)]
    B[0]=2*rs[0]-B[1];B.append(2*rs[4]-B[4]);B.append(2*rs[5]-B[5])
    def prog(x):
        x=x%T;i=int(x//Q);z=x-i*Q
        if i%2:z=Q-z
        j=min(5,int(z//L));t=z-j*L;n=int(t);f=t-n
        q=B[j]/H;s=(B[j+1]-B[j])/H**2
        if mode=="integral":part=q*t+s*t*t/2
        else:part=q*n+s*n*n/2+f*(q+s*(n+F(1,2)))
        return (sum(rs[:j])+part)*(1 if i<2 else -1)
    return prog,B,L,H
def f(d,n=0):return F(d*760+n,760)
base=[(f(41,719),f(52,719)),(f(171),f(206)),(f(12),f(12)),(f(42),f(31)),(f(8),F(0)),(f(10),-f(5)),(f(6),-f(5))]
alt7=base.copy();alt7[-1]=(f(7),-f(5))
alt43=base.copy();alt43[3]=(f(43),f(31))
def tab(rows):
    T=[F(0)];E=[F(0)]
    for d,v in rows+rows[::-1]:T.append(T[-1]+d);E.append(E[-1]+v-d)
    return T,E
def shape(rows,rr):
    t,e=tab(rows);T=np.array(t,dtype=float);E=np.array(e,dtype=float)*360/float(C);errors={}
    for (a,s),(b,s2) in zip(rr,rr[1:]):
        if s==s2:continue
        grid=np.arange(a,b,.5);els=[elong(t,swe.VENUS) for t in grid]
        mid=len(rows);j=mid if s==1 else 0;k=len(T) if s==1 else mid+1
        rel=T[j:k]-T[j];vals=E[j:k]-E[j]
        for t,el in zip(grid,els):
            if t-a<=rel[-1]:errors[t]=np.interp(t-a,rel,vals)-el
    return errors
if __name__=="__main__":
    for name in PARS:
        for lo,hi in [(724,762),(763,779),(780,799)]:
            rr=roots(PARS[name][-1],lo,hi)
            for mode in ["mean","upper_propagate","ind_same","ind_solar_reverse","ind_reverse","ind_stage"]:
                print(name,lo,mode,stats(predict(name,mode),rr,lo,hi))
            if name=="Venus":print("no_double",stats(predict(name,"ind_same",.5),rr,lo,hi))
    for name,raw,new in [("Venus",[255,231,198,156,105,45],[112,102,88,68,47,19]),("Mercury",[643,585,501,391,255,93],[283,258,221,172,113,41])]:
        print(name,[(v,F(v*335,760),w,w-F(v*335,760)) for v,w in zip(raw,new)])
        assert all(abs(w-F(v*335,760))<1 for v,w in zip(raw,new))
        print("peaks",F(sum(raw),760),F(sum(new),335))
    print("Venus peak day",float(F(990*2*797,760*209)),float(F(436*15,335*2)))
    P5=F(78244909,100*1340);m5=292+(F(1284)+F(59,100)+F(72,9600))/1340
    d5=2*(41+F(280,335)+171+12+43+8+10+6)
    v5=2*(52+F(280,335)+206+12+31-5-5)
    print("Wujili",P5,m5,m5-P5/2,d5,v5,d5-P5)
    for name,(_,d,rs,m,k,p) in PARS.items():
        d=F(d,100);p0=make_prog(rs,d);p1,B,L,H=native_prog(rs,d,"integral");p2,*_=native_prog(rs,d,"simple");T=(S+d)/U
        diffs=[[],[]]
        for i in range(24000):
            x=T*F(i,24000);diffs[0].append(abs(float(p0(x)-p1(x))));diffs[1].append(abs(float(p1(x)-p2(x))))
        scale=F(m,760*k)*(2 if name=="Venus" else 1)
        print(name,"native seconds",float((L-H)*86400),[max(a)*float(scale)*86400 for a in diffs])
        print("boundary residual seconds",[float((B[j]/H*L+(B[j+1]-B[j])/H**2*L**2/2-rs[j])*scale*86400) for j in range(6)])
    for lo,hi in [(724,762),(763,779),(780,799)]:
        rr=roots(swe.VENUS,lo,hi);es=[shape(r,rr) for r in [base,alt7,alt43]]
        common=set.intersection(*(set(e) for e in es))
        print(lo,[len(e) for e in es],len(common),[np.mean([abs(e[t]) for t in common]) for e in es])
    for r in [base,alt7,alt43]:
        T,E=tab(r);print(T[-1],E,T[-1]-F(177503012,304000))
