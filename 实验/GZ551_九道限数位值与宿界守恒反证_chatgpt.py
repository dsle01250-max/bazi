# GZ551: actual executed Fraction and NumPy calculation blocks consolidated.
# This file is a candidate test, not a native nine-track implementation.
from fractions import Fraction as F
from itertools import accumulate
import numpy as np, math
C=F("3689088.99")/10100;H=F("365.25")
names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
red=list(map(F,[12,9,15,5,5,18,11,26,8,12,10,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17]))
red[10]+=F("2588.99")/10100
old=list(map(F,"13 9.5 15.5 5 4.75 17 10 23.5 7.5 11.5 10.5 17.75 16.75 10 17.5 12.75 14.75 11 16.25 1 9.25 30 2.75 14.25 6.75 18.75 19.25 18.75".split()))
raw=old.copy()
for k,v in [(10,10+F("63.99")/10100),(13,F("9.75")),(15,F(13)),(26,F(19))]:raw[k]=v
print("sums",float(C),float(sum(red)),float(sum(raw)),float(sum(old)),float(C-sum(raw)),float(C-360),float(C/4-90))
print("rate endpoints",list(range(107,26,-10)),list(range(117,26,-10)))
def rate_nodes(c,phase,mode):
    cell=c/72;vals=[]
    for i in range(72):
        j=i//9;k=i%9
        sign=1 if j in (0,3,4,7) else -1
        a,b=(117-10*k,107-10*k) if j%2==0 else (27+10*k,37+10*k)
        val={"left":F(a),"right":F(b),"trap":F(a+b,2)}[mode]
        vals.append(sign*val)
    return cell,vals
def primitive(x,c,phase,mode):
    cell,vals=rate_nodes(c,phase,mode)
    u=(x-phase)%c;i=int(u//cell)
    return cell*sum(vals[:i])+vals[i]*(u-i*cell)
def rate(x,c,phase,mode):
    cell,vals=rate_nodes(c,phase,mode)
    return vals[int(((x-phase)%c)//cell)]
scales=[F(90,101*10**p) for p in (2,3,4)]
b=[F(0)]+list(accumulate(old))
roundq=lambda x:F((4*x+F(1,2))//1,4)
for sc in scales:
    for mode in ["left","right","trap"]:
        a=[];direct=[];minw=[];quant=[];qb=[]
        for ph in [H*i/72 for i in range(72)]:
            corr=[sc*(primitive(x,H,ph,mode)-primitive(F(0),H,ph,mode)) for x in b]
            ws=[old[i]+corr[i+1]-corr[i] for i in range(28)]
            w2=[w*(1+sc*rate((b[i]+b[i+1])/2,H,ph,mode)) for i,w in enumerate(old)]
            assert sum(ws)==H
            a.append(max(abs(x) for x in corr))
            direct.append(sum(w2)-H);minw.append(min(ws))
            quant.append(sum(map(roundq,ws))-H)
            bb=[roundq(x+y) for x,y in zip(b,corr)]
            qb.append(sum(bb[i+1]-bb[i] for i in range(28))-H)
        print("sc",float(sc),mode,"max correction",float(max(a)),"min width",float(min(minw)),"direct nonzero",sum(x!=0 for x in direct),"direct max",float(max(map(abs,direct))),"ind round nonzero",sum(x!=0 for x in quant),"round max",float(max(map(abs,quant))),"boundary round",sum(x!=0 for x in qb))
# geometric comparator: ideal equatorial-meridian intersections, not observed mansion boundaries.
r=np.array([0]+list(accumulate(red)),float);B=np.array(b,float)
Y=F(3688970,10100);rwin=float((F(123)+(716497+1007-1001)*Y)%C)
aa=np.radians(270+(r-rwin)*360/float(C))
eps=math.radians(24*360/float(C));inc=math.radians(6*360/float(C))
def widths_plane(n):
    om=math.atan2(n[0],-n[1]);incl=math.acos(n[2])
    u=np.unwrap(np.arctan2(np.sin(aa-om)/math.cos(incl),np.cos(aa-om)))
    return np.diff(u)*float(H)/(2*np.pi)
sun=widths_plane(np.array([0,-math.sin(eps),math.cos(eps)]))
print("rwin",rwin,"sun geometry old H width MAE",np.mean(abs(sun-np.array(old,float))))
rows=[];base=[]
for omdeg in range(0,360,45):
    om=math.radians(omdeg)
    n0=np.array([math.sin(inc)*math.sin(om),-math.sin(inc)*math.cos(om),math.cos(inc)])
    n=np.array([n0[0],math.cos(eps)*n0[1]-math.sin(eps)*n0[2],math.sin(eps)*n0[1]+math.cos(eps)*n0[2]])
    dw=widths_plane(n)-sun
    nodeRA=math.degrees(math.atan2(math.cos(eps)*math.sin(om),math.cos(om)))%360
    nodeR=((nodeRA-270)*float(C)/360+rwin)%float(C)
    # same red-host label and linear fraction to old H; explicit proxy only.
    ph=F(str(np.interp(nodeR,r,B)));c=[]
    for sc in scales:
        p=np.array([float(sc*primitive(x,H,ph,"trap")) for x in b]);d=np.diff(p)
        c.extend([np.mean(abs(d-dw)),np.mean(abs(-d-dw))])
    rows.append(c);base.append(np.mean(abs(dw)))
    print(omdeg,"minmax",dw.min(),dw.max(),"baseline",base[-1],"mae +/-",c)
print("pooled baseline",np.mean(base),"pooled geometry",np.mean(rows,axis=0))
# No modern ephemeris or fitted parameters. All phase/scale candidates are designed controls.
# 72 equal cells are normalized H/72, not original five-degree limits. No repair of raw ring.
# Source 90/101 and inverse-looking 90 divisor apply to different operands; not identified as inverses.
