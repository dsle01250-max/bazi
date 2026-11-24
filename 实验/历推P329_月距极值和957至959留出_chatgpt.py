# P329 exact frozen P328 interpolation + new date/physical holdout
import math, numpy as np
import swisseph as swe
from scipy.optimize import brentq
F=720000;Y=262976040;M=21262028;L=19839309;A=72698457*Y;P=A-A%M
J0=2072048;origin=J0-A//F;base=origin+P//F+P%F/F
Yq=Y/F;Mq=M/F;Lq=L/F;Lc=371986.97/13500
tp=[0,1319,2469,3447,4246,4863,5294,5480,5195,4724,4074,3234,2217,1032,-293,-1577,-2687,-3628,-4385,-4963,-5349,-5429,-5105,-4589,-3892,-3013,-1960,-737]
tn=sorted(list(enumerate(tp))+[(6+11996.75/13500,5507),(13+10493.5/13500,0),(20+8990.25/13500,-5509),(Lc,0)])
sn=[0,782,1395,1857,2185,2385,2452,2385,2185,1857,1395,782,0]
def pred(p,mode):
    s=(p-A)%Y/F;l=(p%L)/F
    u=s*24/Yq;sol=(1 if u<12 else -1)*np.interp(u%12,range(13),sn)/13500
    ph=(l+sol)%Lq
    t=np.interp(ph*Lc/Lq,*zip(*tn))/13500
    sh=np.interp(((ph+Lq/2)%Lq)*Lc/Lq,*zip(*tn))/13500
    return 24*dict(plain=0,joint=sol+t,reverse=sol-t,halfshift=sol+sh)[mode]
def jul(y,m,d):
    if m==13:y+=1;m=1
    return int(swe.julday(y,m,d,12,swe.JUL_CAL))
def sun(j):
    lam=math.radians(270+360*(j-J0+.5-A%F/F)/Yq)
    dec=math.asin(math.sin(lam)*math.sin(math.radians(23.6)))
    return 12+12*math.acos(-math.tan(math.radians(34.8))*math.tan(dec))/math.pi
data={957:"02-03 己丑,03-05 己未,04-03 戊子,05-03 戊午,06-01 丁亥,06-30 丙辰,07-30 丙戌,08-28 乙卯,09-26 甲申,10-26 甲寅,11-24 癸未,12-24 癸丑",
958:"01-23 癸未,02-22 癸丑,03-23 壬午,04-22 壬子,05-21 辛巳,06-20 辛亥,07-19 庚辰,08-18 庚戌,09-16 己卯,10-16 己酉,11-14 戊寅,12-13 丁未,13-12 丁丑",
959:"02-11 丁未,03-12 丙子,04-11 丙午,05-11 丙子,06-09 乙巳,07-09 乙亥,08-07 甲辰,09-06 甲戌,10-05 癸卯,11-04 癸酉,12-03 壬寅,13-02 壬申"}
def gz(J):
    d=(J+49)%60
    return "甲乙丙丁戊己庚辛壬癸"[d%10]+"子丑寅卯辰巳午未申酉戌亥"[d%12]
modes=['plain','joint','reverse','halfshift']
rows=[]
for y,s in data.items():
    for i,e in enumerate(s.split(',')):
        date,g=e.split();J=jul(y,*map(int,date.split('-')))
        assert gz(J)==g
        k=round((J-(origin+P//F))/Mq); p=P+k*M;j=origin+p//F;h=24*(p%F)/F
        lo=(J-1-j)*24+sun(J-1)-h;hi=(J-j)*24+sun(J)-h
        preds={mode:float(pred(p,mode)) for mode in modes}
        rows.append(dict(y=y,date=date,g=g,J=J,k=k,lo=lo,hi=hi,preds=preds))
assert len(rows)==37
for mode in modes:
    print(mode,[(y,sum(r['lo']<r['preds'][mode]<=r['hi'] for r in rows if r['y']==y)) for y in data])
assert all(r['lo']<r['preds'][m]<=r['hi'] for r in rows for m in ['reverse','halfshift'])
start=swe.julday(957,1,1,0,swe.JUL_CAL);end=swe.julday(960,1,1,0,swe.JUL_CAL)
flags=swe.FLG_MOSEPH|swe.FLG_TRUEPOS|swe.FLG_SPEED
def moon(t):return swe.calc_ut(t,swe.MOON,flags)[0]
def radial(t):return moon(t)[5]
def local(t):return t+.5+114.3/360
def phase(t):return ((P%L)/F+local(t)-base)%Lq
ext=[]
for t in np.arange(start,end,.5):
    a,b=radial(t),radial(t+.5)
    if a*b<0:
        z=brentq(radial,t,t+.5,xtol=1e-9)
        if z<end:
            ext.append(('peri' if a<0 else 'apo',z,phase(z),moon(z)[2]*149597870.7))
def circ(x,target):return (x-target+Lq/2)%Lq-Lq/2
assert len(ext)==80
for typ in ['peri','apo']:
    e=[v for v in ext if v[0]==typ]
    tar=0 if typ=='peri' else Lq/2
    er=np.array([circ(v[2],tar) for v in e])
    print(typ,len(e),min(v[3] for v in e),max(v[3] for v in e),er.min(),er.max(),np.abs(er).mean(),np.abs(er).max(),np.mean([abs(circ(v[2],(tar+Lq/2)%Lq)) for v in e]))
old_events=[('S',957,2,2),('S',957,7,29),('S',958,1,22),('S',958,6,19),('S',958,7,19),('S',958,12,13),('S',959,6,9),('S',959,12,3),('L',957,1,18),('L',957,7,14),('L',958,1,8),('L',958,7,3),('L',958,12,28),('L',959,6,23),('L',959,12,18)]
old={(round((jul(y,m,d)-base-(Mq/2 if typ=='L' else 0))/Mq),typ) for typ,y,m,d in old_events}
def meanlocal(p):return origin+p//F+(p%F)/F
def modern_root(p,typ):
    t=meanlocal(p)-.5-114.3/360
    target=0 if typ=='S' else 180
    def fun(t):
        return (swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]-target+180)%360-180
    return brentq(fun,t-1,t+1,xtol=1e-9)
sy=[]
for k in range(-60,1):
    for typ in ['S','L']:
        p=P+k*M+(M//2 if typ=='L' else 0)
        t=modern_root(p,typ)
        if start<=t<end:
            res=(local(t)-meanlocal(p))*24
            sy.append(dict(k=k,typ=typ,old=(k,typ) in old,res=res,preds={m:float(pred(p,m)) for m in modes}))
assert len(sy)==74 and sum(x['old'] for x in sy)==15
for typ in ['S','L']:
    rr=[x for x in sy if not x['old'] and x['typ']==typ]
    print(typ,len(rr))
    for mode in modes:
        e=np.array([x['preds'][mode]-x['res'] for x in rr])
        print(mode,np.abs(e).mean(),np.abs(e).max())
j=jul(961,3,20);k=round((j-(origin+P//F))/Mq);p=P+k*M
t=modern_root(p,'S');v=local(t);mp=meanlocal(p)
print('961',j,k,mp,v,(v-mp)*24,'prev sunset',sun(j-1),'local hour',(v-math.floor(v))*24,'half',pred(p,'halfshift'),'reverse',pred(p,'reverse'),'mean hour',(mp-math.floor(mp))*24)
