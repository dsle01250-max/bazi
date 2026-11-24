"""P406: frozen P405 baseline, solar interpolation proxies and year-origin invariant.
No claim of native daily solar interpolation or historical horoscope verification."""
from pathlib import Path
import runpy
from bisect import bisect_right
from statistics import mean
from math import sqrt
p=runpy.run_path(str(Path(__file__).with_name("历推P405_大衍火星历元异文与现代会合对抗_chatgpt.py")))
F,swe,U,S,C,R,d,N0,T,calc,progress,jul,elong,root=[p[k] for k in ("F","swe","U","S","C","R","d","N0","T","calc","progress","jul","elong","root")]
Y=F(S,U)
A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0]
mean_knots=[i*Y/24 for i in range(25)]
true_knots=[z+F(a,U) for z,a in zip(mean_knots,A)]
def solar(x,knots):
    x=x%float(Y)
    j=bisect_right(knots,x)-1
    f=(x-float(knots[j]))/float(knots[j+1]-knots[j])
    return (A[j]+f*(A[j+1]-A[j]))/U
def stats(a):
    return mean(abs(x) for x in a),sqrt(mean(x*x for x in a))
def main():
    a,end=jul(723,12,1),jul(763,12,31)
    roots=[];fa=elong(a)
    while a<end:
        b=a+5;fb=elong(b)
        if fa*fb<=0 and abs(fa-fb)<180:roots.append(root(elong,a,b))
        a,fa=b,fb
    K=F(127,30*760)
    jd0=jul(723,12,18)-108.95/360
    D0=calc(N0)[0];rows=[]
    for N in range(N0,N0+39):
        D,P,O=calc(N)
        if P>=calc(N+1)[0]-D:continue
        t0=jd0+D-D0+float(P)
        t=min(roots,key=lambda t:abs(t-t0))
        c=float(progress(P-O)*K)
        tc=t0+c
        n=N
        while tc<jd0+float(F(n*S,U)-D0):n-=1
        while tc>=jd0+float(F((n+1)*S,U)-D0):n+=1
        x=tc-(jd0+float(F(n*S,U)-D0))
        ea,eb=solar(x,mean_knots),solar(x,true_knots)
        Dp,Pp,Op=calc(N-1)
        assert Dp+Pp==D+P
        f,fp=F(N*S%U,U),F((N-1)*S%U,U)
        assert P-O-(Pp-Op)+T==f-fp
        assert (P-O-f)%T==(Pp-Op-fp)%T
        cp=float(progress(Pp-Op)*K)
        rows.append((t,t0-t,tc-t,tc+ea-t,tc+eb-t,tc-eb-t,ea,eb,cp-c))
    assert len(rows)==len(set(z[0] for z in rows))==18
    for i in range(1,6):print(i,stats([z[i] for z in rows]))
    print("improved",sum(abs(z[4])<abs(z[2]) for z in rows))
    print("solar axes max diff minutes",max(abs(z[6]-z[7]) for z in rows)*1440)
    print("year origin max hours",max(abs(z[8]) for z in rows)*24)
    print("bounded oracle MAE",mean(max(0,abs(z[2])-float(F(7366,U))) for z in rows))
if __name__=="__main__":main()
