# GZ536 consolidated equivalent of actual Python blocks. Not separately CLI-run after upload.
import swisseph as s, numpy as np
from fractions import Fraction as F
from scipy.optimize import brentq
U=10100;Y=F(3688970,U);Q=Y/4;C=F("3689088.99")/U;I=F(24543,U);J=F(1836,U)
a=F("897699.50")/U;b=F("946785.50")/U
assert a==Q-I and b==Q+I and C-Y==F("118.99")/U
bounds=[F(0),a,a+b,a+2*b,2*(a+b)]
def W(y):
    A=716497+y-1001;w=F(A*3688970,U)%60
    ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==int(w)]
    return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-114.35/360+float(w%1) if len(ds)==1 else None
def lon(t):return s.calc_ut(t,s.SUN,s.FLG_MOSEPH|s.FLG_NONUT)[0][0]
def wrap(x):return (x+180)%360-180
def root(t,angle):return brentq(lambda q:wrap(lon(q)-angle),t-10,t+10)
def SF(t):
    q=t%Y
    if q<a:return I*(2*q/a-(q/a)**2)
    if q<a+b:return I*(1-((q-a)/b)**2)
    if q<a+2*b:
        u=(q-a-b)/b;return -I*(2*u-u*u)
    u=(q-a-2*b)/a;return -I*(1-u*u)
def S0(t):
    a0,b0,i=map(float,(a,b,I));x=t%float(Y)
    if x<a0:return i*(2*x/a0-(x/a0)**2)
    if x<a0+b0:return i*(1-((x-a0)/b0)**2)
    if x<a0+2*b0:
        u=(x-a0-b0)/b0;return -i*(2*u-u*u)
    u=(x-a0-2*b0)/a0;return -i*(1-u*u)
def integral(t,L,rising,index=F(1,2)):
    slope=2*I/L**2
    v0=(0 if rising else 2*I/L)+(1 if rising else -1)*slope*index
    st=(1 if rising else -1)*slope
    n=t//1;f=t-n
    return n*v0+st*n*(n-1)/2+f*(v0+n*st)
signed=[1,-1,-1,1];rising=[False,True,False,True]
ints=[signed[j]*integral(bounds[j+1]-bounds[j],bounds[j+1]-bounds[j],rising[j]) for j in range(4)]
sums=[sum(ints[:j],F(0)) for j in range(5)]
def Sdisc(t,reset=False):
    q=F(t)%Y;j=next(i for i in range(4) if bounds[i]<=q<bounds[i+1])
    off=[0,I,0,-I][j] if reset else sums[j]
    return float(off+signed[j]*integral(q-bounds[j],bounds[j+1]-bounds[j],rising[j]))
years=list(range(1001,1024))+list(range(900,1001))+list(range(1024,1126))
def test(ys):
    w=np.array([W(y) for y in ys]);t=w[:,None]+float(Q)*np.arange(4)
    truth=np.array([[root(v,(270+90*k)%360) for k,v in enumerate(row)] for row in t])
    for label,amp in [('mean',0),('I',float(I)),('J',float(J))]:
        e=t+np.array([0,-amp,0,amp])-truth
        print(label,len(ys),np.mean(abs(e),0),np.mean(e,0),np.max(abs(e),0))
    return t,truth
if __name__=="__main__":
    print(s.version,Y,Q,C,I,J,J/I,100*I,a,b)
    for j,tq in enumerate(bounds):
        assert tq+SF(tq)==j*Q
        print("cardinal",j,tq,SF(tq),float(sums[j]-[0,I,0,-I,0][j]))
    test(years[:23]);test(years[23:])
    for y in [900,1001,1007,1023,1125]:
        w=W(y);wt=root(w,270);g=np.arange(366);g=g[g<float(Y)]
        x=np.array([S0(float(k)) for k in g]);d=np.array([Sdisc(int(k)) for k in g]);dr=np.array([Sdisc(int(k),True) for k in g])
        modes=[g*360/float(Y),(g+x)*360/float(Y),(g+d)*360/float(Y),(g+dr)*360/float(Y)]
        true=np.array([wrap(lon(w+int(k))-270) for k in g]);rel=np.array([wrap(lon(wt+int(k))-270) for k in g])
        print("daily",y,len(g),w-wt,[np.mean(abs(wrap(z-true))) for z in modes],[np.mean(abs(wrap(z-rel))) for z in modes],np.max(abs(modes[1]-modes[2])))
    E=[]
    for y in years:
        f=F((716497+y-1001)*3688970,U)%1
        for j,t0 in enumerate(bounds[:4]):
            fr=(f+t0)%1;pos=j*Q;v=[1+2*I/a,F(1),1-2*I/b,F(1)][j]
            back=t0-fr;true=back+SF(back)
            E.append([j,float(pos-fr-true),float(pos-fr*v-true)])
    en=np.array(E)
    for j in range(4):
        ar=en[en[:,0]==j,1:];print("midnight",j,len(ar),np.mean(abs(ar),0),np.max(abs(ar),0))
    print("all midnight",len(en),np.mean(abs(en[:,1:]),0),np.max(abs(en[:,1:]),0))
# Same-time solar angle uses seasonal 360/Y normalization, NOT independently calibrated absolute host longitude.
# Midnight target is analytic candidate itself; not observational validation.
# 1836/U is explicitly a tested provisional interpretation, not a claim about historical meaning.
