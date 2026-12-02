# GZ533 standalone equivalent of executed Python blocks, not rerun after upload.
import numpy as np, swisseph as s, math
from fractions import Fraction as F
U=10100; S=3688970; Y=S/U; C=F("3689088.99"); c=float(C/U); off=114.35/360
H=np.array([13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75])
hs=np.r_[0,np.cumsum(H)];order=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
T={"木":((205,160.2563),([111,106,88,82,41,26,-26,-84,-50,-128,-81,-81],[0,1.895,3.175,5.205,6.605,7.305,7.75,7.305,5.87,5.005,1.38,1.38]),([68,127,138,120,60,30,11,7,-7,-199,-195,-179],[0,.91,2.60,4.12,6.31,7.11,7.51,7.655,7.145,7.65,4.995,2.59])),
"土":((182.6381,182.6381),([67,85,111,144,79,23,-23,-79,-144,-111,-85,-67],[0,1.02,2.31,4,6.19,7.39,7.74,7.39,6.19,4,2.31,1.02]),([198,148,130,33,-23,-13,-10,-4,-105,-111,-118,-125],[0,3.01,5.26,7.24,7.74,7.39,7.19,7.04,6.98,5.38,3.69,1.]))}
star={"木":(F("4028587.756"),F("98.95"),s.JUPITER),"土":(F("3818608.35"),F("100.11"),s.SATURN)}
Dtab={"木":([17.5,81,33.5,27,41,40.5,27,23.5,80.5,17.3701],[3.5,15,4,0,-5.75,-5.75,0,3.5,15.63,2.4956],[2.5,15,3,0,1.5,1.46,0,2.63,11,2.5258]),"土":([19,65.5,19,37,49.045,49.04,37,19,64.5,19],[2.055,6.56,.88,0,-3.07,-3.07,0,.88,6.56,1.0405],[1.10,3.65,.58,0,1.14,1.14,0,.48,3.65,1.1059])}
def wrap(x):return (x+180)%360-180
def W(y):
 a=716497+y-1001;w=F(a*S,U)%60
 ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==math.floor(w)]
 return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(w%1) if len(ds)==1 else None
def solar(d):
 a=897699.5/U;b=946785.5/U;k=24543/U;x=d%(2*(a+b))
 if x<a:return k*(2*x/a-(x/a)**2)
 if x<a+b:return k*(1-((x-a)/b)**2)
 if x<a+2*b:
  u=(x-a-b)/b;return -k*(2*u-u*u)
 u=(x-a-2*b)/a;return -k*(1-u*u)
def phase(n,y):
 p,r,pl=star[n];a=716497+y-1001;d=float((-a*S%p)/U)
 return (d,(d-float((a*r%C)/U))%c) if d<Y else None
def native_z(y):
 a=716497+y-1001;rr=(123+float(a*S%C/U))%c-75
 assert 0<=rr<26
 return hs[7]+rr*(1-.107)
def corr(n,x):
 lim=T[n][0];side=int(x>=lim[0]);u=x-side*lim[0];w=lim[side]/12;j=min(int(u/w),11);r,b=T[n][side+1]
 return (-1 if side else 1)*(b[j]+(u-j*w)*r[j]/1000)
def pts(n,y):
 d,x=phase(n,y);l=d;w=W(y);z=native_z(y);dd,dl,dx=map(list,Dtab[n])
 dl[-1]+=1
 if n=="木":dd[7]+=10;dx[4]*=-1;dx[5]*=-1
 out=[]
 for j in range(11):
  f=corr(n,x);b=d+f;q=solar(b);gate=j in (0,1,9,10)
  if n=="木":k=.2 if j==0 else (.2 if q>=0 else .25) if j==1 else (.25 if q>=0 else .2) if j==9 else .25
  else:k=(.1 if q>=0 else .13) if j==1 else (.13 if q>=0 else .1) if j==9 else .13
  out.append((w+b-(q if gate else 0),z+l+f-(k*q if gate else 0)))
  if j<10:d+=dd[j];l+=dl[j];x=(x+dx[j])%c
 return np.array(out)
def coord(ra,dec,jd):
 T=(jd-2451545)/36525
 ze=np.radians((2306.2181*T+.30188*T*T+.017998*T**3)/3600)
 z=np.radians((2306.2181*T+1.09468*T*T+.018203*T**3)/3600)
 th=np.radians((2004.3109*T-.42665*T*T-.041833*T**3)/3600)
 a,b=np.radians([ra,dec])
 A=np.cos(b)*np.sin(a+ze);B=np.cos(th)*np.cos(b)*np.cos(a+ze)-np.sin(th)*np.sin(b);D=np.sin(th)*np.cos(b)*np.cos(a+ze)+np.cos(th)*np.sin(b)
 ar=(np.degrees(np.arctan2(A,B)+z))%360;dr=np.degrees(np.arcsin(D))
 eps=s.calc_ut(jd,s.ECL_NUT)[0][1];el=s.cotrans((ar,dr,1),eps)[0]
 return ar,dr,el,meridian(ar,eps)
def meridian(ar,eps):return np.degrees(np.arctan2(np.sin(np.radians(ar))/np.cos(np.radians(eps)),np.cos(np.radians(ar))))%360
def ra(h,m,ss):return 15*(h+m/60+ss/3600)
def dec(d,m,ss):return -(d+m/60+ss/3600)
coords={"斗":(ra(18,45,39.38954),dec(26,59,26.8175)),"牛":(ra(20,21,0.673),dec(14,46,53.06)),"虚":(ra(21,31,33.53171),dec(5,34,16.232))}
def anchors(t):
 sp=s.fixstar2_ut("Spica",t,s.FLG_MOSEPH|s.FLG_NONUT)[0][0]
 spra=s.fixstar2_ut("Spica",t,s.FLG_MOSEPH|s.FLG_NONUT|s.FLG_EQUATORIAL)[0][0]
 eps=s.calc_ut(t,s.ECL_NUT)[0][1]
 out={"角":(sp,meridian(spra,eps))}
 for host,(a,b) in coords.items():
  _,_,el,mer=coord(a,b,t);offset=hs[order.index(host)]*360/hs[-1]
  out[host]=((el-offset)%360,(mer-offset)%360)
 return out
def native(pos):
 a=pos%hs[-1];j=np.searchsorted(hs,a,side="right")-1;return order[j],a-hs[j]
if __name__=="__main__":
 t=s.julday(1007,8,3,12,s.JUL_CAL)-off
 print(s.version,t,"anchors",anchors(t))
 for y in [1007,1008]:
  pp={n:[(a,pts(n,a)) for a in range(1005,1010) if phase(n,a)] for n in star}
  ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-off,s.julday(y+1,1,1,12,s.JUL_CAL)-off)
  errors={n:[] for n in star};pair=[]
  for q in ts:
   p={};truth={}
   for n in star:
    avail=[(a,z) for a,z in pp[n] if z[0,0]<=q<=z[-1,0]]
    if not avail:continue
    a,z=avail[-1];pos=np.interp(q,z[:,0],z[:,1]);p[n]=pos
    truth[n]=s.calc_ut(q,star[n][2],s.FLG_MOSEPH|s.FLG_NONUT)[0][0]
    e=[wrap(v+pos*360/hs[-1]-truth[n]) for vv in anchors(q).values() for v in vv]
    errors[n].append(e)
    if abs(q-t)<1e-8:print("event",n,a,pos,native(pos),truth[n],e)
   if len(p)==2:pair.append(wrap((p["木"]-p["土"])*360/365.25-wrap(truth["木"]-truth["土"])))
  for n,e in errors.items():print(y,n,len(e),np.mean(abs(np.array(e)),axis=0))
  print("pair",y,len(pair),np.mean(abs(np.array(pair))),np.mean(pair),max(abs(np.array(pair))))
 print("truth only; historic predictions NULL",[(p,s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_NONUT)[0][0]) for p in [s.MARS,s.VENUS,s.MERCURY]])
# No historical data filled from modern targets; no full seven-body chart.
# Phi Sgr, beta Cap, beta Aqr: J2000 RA/Dec only, no proper motion, IAU1976 approximation.
# Spica Swiss fixed-star result is not identical mean-place pipeline to these three; not precision calibration.
