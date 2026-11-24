# P340 compiled from Python core actually executed; saved script not separately executed.
import numpy as np
import swisseph as swe
from scipy.optimize import brentq
C=365.2575; Y=365.2425; N=18*Y
S=398.88; A=117.9726; B=1899.9481; L=4331.2964865; R=11.8582
p=S-(N+A)%S; q=(N+B+p)%L/R
seg=np.array([(16.86,3.86,2.93),(28,6.11,4.64),(28,5.51,4.19),(28,4.31,3.28),(28,1.91,1.45),(24,0,0),(46.58,-4.88125,.32875)])
full=np.concatenate((seg,seg[::-1]))
xyz=np.vstack(([p,p,q],np.cumsum(full,axis=0)+[p,p,q]))
def E(q):
    u=np.asarray(q)%C
    z=np.minimum(u%(C/2),C/2-u%(C/2))
    return np.where(u<C/2,1,-1)*z*(10897000-25912*z-236*z*z)/1e8
e=E(xyz[:,2]); date=xyz[:,0]+e; pos=xyz[:,1]+e
phase=(date+55.06+N)%60
v=np.array([.23,.22,.21,.18,.12,0,0,-.16,0,0,.12,.18,.21,.22,.23])
anchor=np.where(date>=Y,8.9579,8.9718)
add=pos+anchor; mid=add-v*(phase%1)
refxyz=np.array([[88.6224,88.6224,356.8534],[105.4824,92.4824,359.7834],[133.4824,98.5924,364.4234],[161.4824,104.1024,368.6134],[189.4824,108.4124,371.8934],[217.4824,110.3224,373.3434],[241.4824,110.3224,373.3434],[288.0624,105.4412,373.6722],[334.6424,100.5599,374.0009],[358.6424,100.5599,374.0009],[386.6424,102.4699,375.4509],[414.6424,106.7799,378.7309],[442.6424,112.2899,382.9209],[470.6424,118.3999,387.5609],[487.5024,122.2599,390.4909]])
refe=np.array([-.8961,-.5884,-.0907,.3627,.7110,.8629,.8629,.8972,.9314,.9314,1.0814,1.4154,1.8309,2.2753,2.5468])
refdate=np.array([87.7263,104.8940,133.3917,161.8451,190.1934,218.3453,242.3453,288.9596,335.5738,359.5738,22.4813,50.8153,79.2308,107.6752,124.8067])
refphase=np.array([57.1513,14.3190,42.8167,11.2701,39.6184,7.7703,31.7703,18.3846,4.9988,28.9988,57.1488,25.4828,53.8983,22.3427,39.4742])
refpos=np.array([87.7263,91.8940,98.5017,104.4651,109.1234,111.1853,111.1853,106.3383,101.4913,101.4913,103.5513,108.1953,114.1208,120.6752,124.8067])
refadd=np.array([96.6981,100.8658,107.4735,113.4369,118.0952,120.1571,120.1571,115.3101,110.4631,110.4631,112.5092,117.1532,123.0787,129.6331,133.7646])
ref=np.array([96.6633,100.7956,107.3020,113.3883,118.0210,120.1571,120.1571,115.3717,110.4631,110.4631,112.4913,117.0663,122.8901,129.5577,133.6555])
print('mean fields max',np.max(abs(xyz-refxyz),axis=0))
for name,err in [('E',e-refe),('定积',date%Y-refdate),('定日',phase-refphase),('定星',pos-refpos),('加时',add-refadd),('夜半',mid-ref)]:
    print(name,np.mean(abs(err)),np.max(abs(err)),sum(abs(err)<=.0001+1e-10))
J=2188925.56+N
jmid=np.floor(J+date-.5)+.5
print('Julian dates',[swe.revjul(j,swe.JUL_CAL)[:3] for j in jmid])
n=np.diff(jmid).astype(int); m=np.diff(mid)/n
def daily(sign):
    g=np.zeros(len(n))
    for i in range(1,len(n)-1):g[i]=sign*(m[i-1]-m[i+1])/5
    g[[5,8]]=0; g[6]=-.6*m[6]; g[7]=.6*m[7]
    def ends(i):return m[i]+g[i],m[i]-g[i],-2*g[i]/(n[i]-1)
    a,b,d=ends(1); g[0]=m[0]-(a+d/2)
    a,b,d=ends(12);g[13]=b+d/2-m[13]
    a,b,d=ends(3);g[4]=b-2*d-m[4]
    a,b,d=ends(10);g[9]=m[9]-(a-2*d)
    print('closure',max(abs(np.array([sum(m[i]+g[i]-2*g[i]*np.arange(n[i])/(n[i]-1)) for i in range(len(n))])-np.diff(mid))))
    print('sign crossings',sum((m+g)*(m-g)<0))
    arr=[];arrlin=[];jj=[]
    for i in range(len(n)):
        k=np.arange(n[i]);arr.extend(mid[i]+k*(m[i]+g[i])-k*(k-1)*g[i]/(n[i]-1));arrlin.extend(mid[i]+k*m[i]);jj.extend(jmid[i]+k)
    modern=np.array([swe.calc_ut(j-116.4/360,swe.JUPITER,swe.FLG_MOSEPH)[0][0] for j in jj])
    for label,a in [('linear',arrlin),('quadratic',arr)]:
        x=((np.array(a)-8.9718)*360/C+270-modern+180)%360-180
        print(sign,label,len(x),np.mean(abs(x)),np.sqrt(np.mean(x*x)),max(abs(x)))
daily(1);daily(-1)
records=[]
for k in range(20,40):
    D=k*Y; t=S-(D+A)%S
    if t>=Y:continue
    qk=(D+B+t)%L/R; tg=t+float(E(qk))
    j0=2188925.56+D-116.4/360
    jm=np.floor(2188925.56+D+tg-.5)+.5-116.4/360
    sun=swe.calc_ut(jm,swe.SUN,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
    mean=(270+(jm-j0)*360/C)%360
    es=((sun[0]-mean+180)%360-180)*C/360
    td=tg-es/(sun[3]*C/360-.23)
    def f(x):
        a=swe.calc_ut(x,swe.JUPITER,swe.FLG_MOSEPH)[0][0]
        b=swe.calc_ut(x,swe.SUN,swe.FLG_MOSEPH)[0][0]
        return np.sin(np.deg2rad(a-b))
    root=brentq(f,j0+t-25,j0+t+25)-j0
    records.append([k+1281,t,tg,td,root,es])
rr=np.array(records)
print(rr)
for i in [1,2,3]:
    e2=rr[:,i]-rr[:,4]
    print(i,len(e2),np.mean(abs(e2)),max(abs(e2)),np.mean(e2))
