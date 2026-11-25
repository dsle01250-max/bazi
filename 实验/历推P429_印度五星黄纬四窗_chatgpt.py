"""P429 independent Python port of frozen P427/P428. Modern ephemeris scores only.
Latitude amplitude comparison is a numerical proxy, not established identical coordinate definition."""
import numpy as np, swisseph as swe
from fractions import Fraction as F
B=1577917828; offset=714402296627; A=1811945
R={"Sun":4320000,"Mars":2296832,"Mercury":17937060,"Jupiter":364220,"Venus":7022376,"Saturn":146568}
aps={"Mars":204,"Mercury":368,"Jupiter":900,"Venus":535,"Saturn":39}
nodes={"Mars":-214,"Mercury":-488,"Jupiter":-174,"Venus":-903,"Saturn":-662}
params={"Mercury":((30,28),(133,132),120,True,swe.MERCURY),"Venus":((12,11),(262,260),120,True,swe.VENUS),"Mars":((75,72),(235,232),90,False,swe.MARS),"Jupiter":((33,32),(70,72),60,False,swe.JUPITER),"Saturn":((49,48),(39,40),120,False,swe.SATURN)}
T=np.array([0,225,449,671,890,1105,1315,1520,1719,1910,2093,2267,2431,2585,2728,2859,2978,3084,3177,3256,3321,3372,3409,3431,3438]); X=np.arange(25)*225; rad=3438
def sinT(x):
    x=np.mod(x,21600); sign=np.where(x<=10800,1,-1); x=x%10800; x=np.minimum(x,10800-x)
    return sign*np.interp(x,X,T)
def inv(x):
    assert np.max(np.abs(x))<=rad+1e-9
    return np.sign(x)*np.interp(np.abs(x),T,X)
def eq(x,u,p,kind,rounded):
    q=(lambda z:np.floor(z+.5)) if rounded else (lambda z:z)
    k=(u-x)%21600;b=q(sinT(k));c=q(sinT(k+5400))
    per=q(60*p[0]+60*(p[1]-p[0])*np.abs(b)/rad)/60
    bb=q(b*per/360);cc=q(c*per/360);H=q(np.hypot(rad+cc,bb))
    return q(inv(q(rad*bb/H) if kind=="s" else bb)),H
def four(m,u,v,mp,sp,rounded=True):
    e1,_=eq(m,u,sp,"s",rounded);x=m+e1/2
    e2,_=eq(x,v,mp,"m",rounded);y=x+e2/2
    e3,_=eq(y,v,mp,"m",rounded);z=m+e3
    e4,H=eq(z,u,sp,"s",rounded)
    return e3,e4,H,z+e4
jdK=swe.julday(1860,1,1,0,swe.GREG_CAL)-(5*3600+3*60+8)/86400-A
wins=[(724,762),(763,779),(780,799),(800,819)]
def angle(d,r,den=B):return np.array([float((21600*x*r/den)%21600) for x in d])
def run():
    result={}; totals={}
    for lo,hi in wins:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        d=[F(j-jdK)+offset for j in grid]; sun=angle(d,R["Sun"])
        for p,(mp,sp,I,inner,planet) in params.items():
            body=angle(d,R[p]);node=angle(d,nodes[p],1000*B);ap=angle(d,aps[p],1000*B)
            m,u=(sun,body) if inner else (body,sun)
            e3,e4,H,L=four(m,u,ap,mp,sp); e3c,e4c,Hc,Lc=four(m,u,ap,mp,sp,False)
            ph=body+e3-node; ph2=u-(node-e3) if inner else L-(node+e4)
            assert np.max(np.abs(ph-ph2))<1e-8
            truth=np.array([swe.calc_ut(j,planet,swe.FLG_MOSEPH)[0][1]*60 for j in grid])
            models=np.stack([I*sinT(body-node)/rad,I*sinT(ph)/rad,I*sinT(body-node)/H,I*sinT(ph)/H,I*sinT(body+e3c-node)/Hc,I*sinT(sun-node)/rad,I*sinT(body-ap)/rad],axis=1)
            err=models-truth[:,None]; matches=(np.sign(models)==np.sign(truth[:,None])).sum(axis=0)
            base=np.sum(np.sign(np.sin(np.deg2rad((body-node)/60)))==np.sign(truth))
            result[lo,p]=dict(n=len(grid),matches=matches.tolist(),base=int(base),mae=np.abs(err).mean(axis=0).tolist(),rmse=np.sqrt((err**2).mean(axis=0)).tolist(),H=[float(H.min()),float(H.max())],rounddiff=float(np.max(np.abs(models[:,3]-models[:,4]))),positive=int(sum(truth>0)))
    for p in params:
        rs=[result[lo,p] for lo,hi in wins]; n=sum(x['n'] for x in rs)
        totals[p]=dict(n=n,matches=np.sum([x['matches'] for x in rs],axis=0).tolist(),base=sum(x['base'] for x in rs),mae=(sum(np.array(x['mae'])*x['n'] for x in rs)/n).tolist(),rmse=np.sqrt(sum(np.array(x['rmse'])**2*x['n'] for x in rs)/n).tolist(),H=[min(x['H'][0] for x in rs),max(x['H'][1] for x in rs)],rounddiff=max(x['rounddiff'] for x in rs))
    return result,totals
if __name__=="__main__":
    import json
    result,totals=run()
    print(swe.version,jdK)
    print(json.dumps({"totals":totals,"windows":{str(k):v for k,v in result.items()}},indent=2))
