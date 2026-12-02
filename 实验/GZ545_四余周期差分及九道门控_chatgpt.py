# GZ545: consolidates actually executed Python blocks; uploaded file not independently rerun.
from fractions import Fraction as F
from collections import Counter
import numpy as np, swisseph as s
P={'紫气':F('10227.1792'),'月孛':F('3231.9684'),'罗睺':F('6793.4432'),'计都':F('6793.4432')}
R={'紫气':F(28),'月孛':F('8.848492'),'罗睺':F('18.59910776'),'计都':F('18.59910776')}
O={k:F(v,10000) for k,v in zip(P,[81949623,12204659,53336217,19369001])}
Cming=F('365.2564');Yming=F('365.2425');Mming=F('29.530593')
Y=F(3688970,10100);C=F('3689088.99')/10100;M=F(298259,10100);A=F('278301.0165')/10100;N=F('274843.2279')/10100
V=1+C/M;apo=C/(V-C/A);node=C/(C/N-V)
india_node=F(1577917828,232238);india_apo=F(1577917828,488203)
assert O['罗睺']-O['计都']==P['罗睺']/2
assert P['紫气']==28*Cming
def phase(k,y,d=F(0)):return ((y-1384)*Yming+O[k]+d)%P[k]
def ang(k,y,d=F(0)):return (1 if k in ('紫气','月孛') else -1)*phase(k,y,d)*360/P[k]%360
gates=[('冬至','青','白',0,180),('立春','黑','朱',225,45),('春分','黑','朱',270,90),('立夏','白','青',135,315),('夏至','白','青',180,0),('立秋','朱','黑',45,225),('秋分','朱','黑',90,270),('立冬','青','白',315,135)]
# yin/yang gate lookup and 9 cells per 45-degree sector: explicit constructed season partition, not native time boundary reconstruction.
states=[(h,pol,gates[h//9][1+pol],gates[h//9][3+pol]) for h in range(72) for pol in range(2)]
U=10100;S=3688970;H=365.25;off=114.35/360;flags=s.FLG_MOSEPH|s.FLG_NONUT
def W(y):
    w=F((716497+y-1001)*S,U)%60
    ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==int(w)]
    assert len(ds)==1
    return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(w%1)
def Z(y):
    aa=716497+y-1001;w=(123+float(aa*Y%C))%float(C)-75
    return 74.75+.893*w
def wrap(x):return (x+180)%360-180
def mean_apocand(t,y):
    if t>=W(y+1):y+=1
    elif t<W(y):y-=1
    aa=716497+y-1001;d=t-W(y);q=(float(aa*Y%A)+d)%float(A)
    moon=Z(y)+d+float(C/M)*((float(aa*Y%M)+d)%float(M))
    sp=s.fixstar2_ut("Spica",t,flags)[0][0]
    return (sp+moon*360/H-360*q/float(A))%360
if __name__=="__main__":
    print(s.version)
    print("Ming",[(k,float(P[k]/R[k]),float(P[k]-Cming*R[k]),float(360/P[k]),float(P[k]/Yming),float(O[k])) for k in P])
    print("periods",float(node),float(apo),float(india_node),float(india_apo))
    for n,p0,p1,p2 in [('node',node,P['罗睺'],india_node),('apo',apo,P['月孛'],india_apo)]:
        print(n,"100yr normalized unsigned frequency differences",float(100*Yming*360*(1/p0-1/p1)),float(100*Yming*360*(1/p1-1/p2)))
    L=Yming-12*Mming
    print("leap",float(28*L/Mming),float(10*Mming/L),float(19*L/Mming),float((P['紫气']-28*Yming)*360/P['紫气']))
    print("epoch relative phase",[(k,float(phase(k,1384)),float(ang(k,1384))) for k in P])
    print("axis",sum((ang('罗睺',y,d)-ang('计都',y,d))%360==180 for y in range(1384,1645) for d in map(F,[0,30,90,180,270,365])),261*6)
    print("gate",len(states),Counter(x[2] for x in states),Counter(x[3] for x in states))
    print("polarity flip",sum((gates[h//9][3+pol]-gates[h//9][3+(1-pol)])%360==180 for h in range(72) for pol in range(2)))
    print("half-year flip",sum(gates[h//9][1+pol]==gates[((h+36)%72)//9][1+(1-pol)] and gates[h//9][3+pol]==gates[((h+36)%72)//9][3+(1-pol)] for h in range(72) for pol in range(2)))
    ks=list(range(117,26,-10));print("limit endpoints",ks,len(ks),sum(ks[:-1])*5,sum(ks[1:])*5,F(sum(ks[:-1])+sum(ks[1:]),2)*5)
    for y in [850,1007,1008,1250]:
        ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-off,s.julday(y+1,1,1,12,s.JUL_CAL)-off)
        e=[]
        for t in ts:
            p=mean_apocand(t,y);tr=s.calc_ut(t,s.MEAN_APOG,flags)[0][0]
            e.append([wrap(p-tr),wrap(p+180-tr)])
        print(y,len(e),np.mean(np.abs(e),axis=0),np.mean(e,axis=0))
    t=s.julday(1007,8,3,12,s.JUL_CAL)-off
    print("example",t,mean_apocand(t,1007),s.calc_ut(t,s.MEAN_APOG,flags)[0][0])
# Ming periods/offsets separate from Song calendar. Native four-others host table omitted, no absolute anchor.
# Cming=365.2564 inferred from P_z/28 here, not independent verification of source circumference.
# No claim nine-track correction recovered, nor names fixed across historical eras.
