import numpy as np, swisseph as swe
from fractions import Fraction as F
B=1577917828; offset=714402296627; A=1811945
R={'Sun':4320000,'Mars':2296832,'Mercury':17937060,'Jupiter':364220,'Venus':7022376,'Saturn':146568}
aps={'Sun':387,'Mars':204,'Mercury':368,'Jupiter':900,'Venus':535,'Saturn':39}
params={'Mercury':((30,28),(133,132),True,swe.MERCURY),'Venus':((12,11),(262,260),True,swe.VENUS),'Mars':((75,72),(235,232),False,swe.MARS),'Jupiter':((33,32),(70,72),False,swe.JUPITER),'Saturn':((49,48),(39,40),False,swe.SATURN)}
T=np.array([0,225,449,671,890,1105,1315,1520,1719,1910,2093,2267,2431,2585,2728,2859,2978,3084,3177,3256,3321,3372,3409,3431,3438]); X=np.arange(25)*225; rad=3438
q=lambda x:np.floor(x+.5)
def sinT(x):
    x=np.mod(x,21600); sign=np.where(x<=10800,1,-1); x=x%10800; x=np.minimum(x,10800-x)
    return sign*np.interp(x,X,T)
def inv(x):return np.sign(x)*np.interp(np.abs(x),T,X)
def eq(x,u,p,kind):
    k=(u-x)%21600;b=q(sinT(k));c=q(sinT(k+5400));per=q(60*p[0]+60*(p[1]-p[0])*np.abs(b)/rad)/60
    bb=q(b*per/360);cc=q(c*per/360);H=q(np.hypot(rad+cc,bb))
    return q(inv(q(rad*bb/H) if kind=='s' else bb))
def four(m,u,v,mp,sp):
    x=m+eq(m,u,sp,'s')/2;y=x+eq(x,v,mp,'m')/2;z=m+eq(y,v,mp,'m');return z+eq(z,u,sp,'s')
jdK=swe.julday(1860,1,1,0,swe.GREG_CAL)-(5*3600+3*60+8)/86400-A
wins=[(724,762),(763,779),(780,799),(800,819),(820,839)]
def angle(d,r,den=B):return np.array([float((21600*x*r/den)%21600) for x in d])
def ayana(x):
    ph=(360*600*x/B)%360;return -F(3,10)*(ph if ph<=90 else 180-ph if ph<=270 else ph-360)
def wrap(x):return (x+180)%360-180
def main():
    m=8*1800+18*60+13+13/60; a=2*1800+17*60+17+24/60
    print('example',m,a,(a-m)%21600,q(sinT(a-m)),eq(m,a,(14,13+2/3),'m'),q(m+eq(m,a,(14,13+2/3),'m')))
    out=[]
    for lo,hi in wins:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        d=[F(j-jdK)+offset for j in grid];s=angle(d,R['Sun']);a=angle(d,aps['Sun'],1000*B);e=eq(s,a,(14,13+2/3),'m');S=(s+e)/60;ay=np.array([float(ayana(x-offset)) for x in d]);st=np.array([swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH|swe.FLG_NONUT)[0][0] for j in grid])
        se=np.stack([wrap(s/60+ay-st),wrap(S+ay-st),wrap((s-e)/60+ay-st)],1)
        print(lo,len(grid),'solar',np.abs(se).mean(0),'bias',se[:,1].mean(),'range',e.min(),e.max())
        for p,(mp,sp,inner,planet) in params.items():
            body=angle(d,R[p]);ap=angle(d,aps[p],1000*B);m,u=(s,body) if inner else (body,s);L=four(m,u,ap,mp,sp)/60
            pt=np.array([swe.calc_ut(j,planet,swe.FLG_MOSEPH|swe.FLG_NONUT)[0][0] for j in grid]);truth=wrap(pt-st); pred=wrap(L-S);errs=np.stack([wrap(L-s/60-truth),wrap(pred-truth),wrap(L-(s-e)/60-truth)],1)
            invmax=np.max(np.abs(wrap(pred-wrap((L+ay)-(S+ay)))))
            assert invmax<1e-10
            print(lo,p,*np.abs(errs).mean(0), 'abs',np.abs(wrap(L+ay-pt)).mean())
            out.append((lo,p,len(grid),np.abs(errs).sum(0),np.abs(se).sum(0),invmax))
    for group in [out[:20],out[20:]]:
        print('GROUP')
        for p in params:
            rows=[r for r in group if r[1]==p];n=sum(r[2] for r in rows);print(p,n,sum(r[3] for r in rows)/n)
        n=sum(r[2] for r in group); print('all',n,sum(r[3] for r in group)/n,'solar',sum(r[4] for r in group)/n,'inv',max(r[5] for r in group))
if __name__=='__main__':main()
