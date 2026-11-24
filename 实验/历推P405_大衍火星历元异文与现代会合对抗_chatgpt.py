"""P405: historical calendar arithmetic and conditional mean/ordinary conjunction diagnostics."""
from fractions import Fraction as F
from statistics import mean
from math import sqrt
import swisseph as swe
U,S=3040,1110343
C,R,d=F(4441519,4),F(237100386,100),F(3202,100)
N0=96961740
Q=91+(F(238)+F(43,100)+F(84,9600))/760
L=15+(F(166)+F(40,100)+F(62,9600))/760
T=4*Q
assert Q==6*L and T==(S+d)/U
r=[1237,1143,991,781,513,187]
B=list(map(lambda x:F(x,2),[2539,2409,2163,1801,1323,729,19]))
def calc(N):
    D=N*S//U
    return D,(R-(D*U)%R)/U,(N*d%C)/U
def progress(x,mode="quad"):
    x=x%T
    i=int(x//Q)
    z=x-i*Q
    if i%2:z=Q-z
    j=min(5,int(z//L))
    f=(z-j*L)/L
    v=sum(r[:j])+(r[j]*f if mode=="linear" else B[j]*f+(B[j+1]-B[j])*f*f/2)
    return v*(1 if i<2 else -1)
def lam(t,p):return swe.calc_ut(t,p,swe.FLG_MOSEPH)[0][0]
def signed(a):return (a+180)%360-180
def root(fn,a,b):
    fa,fb=fn(a),fn(b)
    assert fa*fb<=0
    for _ in range(60):
        m=(a+b)/2
        if m==a or m==b:break
        if fn(m)*fa<=0:b=m
        else:a=m;fa=fn(a)
    return (a+b)/2
def jul(y,m,d):return swe.julday(y,m,d,0,swe.JUL_CAL)
def elong(t):return signed(lam(t,swe.MARS)-lam(t,swe.SUN))
def main():
    for N in [96661740,N0]:
        D,P,O=calc(N)
        print(N,D%60,N*S%U,N*S%89773,float(P),float(O))
    winter=root(lambda t:signed(lam(t,swe.SUN)-270),jul(723,12,15),jul(723,12,23))
    print("winter",winter,swe.revjul(winter,swe.JUL_CAL))
    a,end=jul(723,12,1),jul(763,12,31)
    roots=[]
    fa=elong(a)
    while a<end:
        b=a+5;fb=elong(b)
        if fa*fb<=0 and abs(fa-fb)<180:roots.append(root(elong,a,b))
        a,fa=b,fb
    K=F(127,30*760)
    for base,day in [(N0,18),(96661740,16)]:
        jd0=jul(723,12,day)-108.95/360
        D0=calc(base)[0]
        rows=[]
        for y in range(724,763):
            N=base+y-724
            D,P,O=calc(N)
            if P>=calc(N+1)[0]-D:continue
            t0=jd0+D-D0+float(P)
            t=min(roots,key=lambda t:abs(t-t0))
            corr=float(progress(P-O)*K)
            rows.append([t0-t,t0+corr-t,t0-corr-t,t0+float(progress((P-O)%(C/U))*K)-t,t0+float(progress(P-O,"linear")*K)-t,t])
        print(base,len(rows),len(set(z[-1] for z in rows)))
        for i in range(5):
            err=[z[i] for z in rows]
            print(i,mean(abs(v) for v in err),sqrt(mean(v*v for v in err)))
        if base==N0:assert len(rows)==len(set(z[-1] for z in rows))==18
if __name__=="__main__":main()
