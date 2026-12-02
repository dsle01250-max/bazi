# GZ554: consolidates actually executed Python blocks. Not independently CLI-run.
import swisseph as s
import numpy as np
from fractions import Fraction as F
flags=s.FLG_MOSEPH|s.FLG_NONUT
jd=lambda y,m,d:s.julday(y,m,d,0,s.JUL_CAL)
tB=jd(930,10,3);tD=jd(975,1,25);tF=jd(660,2,18);tS=jd(1129,2,12);tM=jd(1531,2,4)
sp=lambda t:s.fixstar2_ut("Spica",t,flags)[0][0]
print(s.version,"dates",tB,tD,tD-tB,tF,tS,tS-tF,tB-tF,tS-171300)
print("acc differences",22073-15873,(22073-15873)/225,tD-tB-15873,6200-225*float(F("278301.0165")/10100))
for p in [10228,10227.1792,28*365.2425,29*365.2425]:
 a=(284.58+360*(tB-tM)/p)%360
 b=(a+sp(tB)-sp(tM))%360
 print("period",p,a,b)
for t in [tB,tD,tS,tM]:
 I=F(int(t-tS)+171300);rem=(I-1288)%10228
 print("native",t,I,rem,float(rem/28),float(rem*360/10228))
for k in [20,21,22]:
 for anchor in [284.58,284.58+sp(tB)-sp(tM)]:
  print("allowed",k,anchor,360*(tM-tB)/(anchor-130.63+360*k),360*(tM-tB)/(anchor-139.64+360*k))
print("greg mix",[(d,(284.58+360*(tB-tM+d)/10228)%360) for d in [-10,-5,0,5,10]])
intervals={'Moon':(157.21,174.10),'Mars':(174.10,187.14),'Sat':(263.44,287.34),'Mer':(174.10,187.14),'Rahu':(78.56,109.03),'apo':(316.67,336.82),'zi':(130.63,139.64)}
def dist_arc(x,lo,hi):
 x=np.asarray(x);wrap=lambda y:(y+180)%360-180
 return np.where((x>=lo)&(x<=hi),0,np.minimum(abs(wrap(x-lo)),abs(wrap(x-hi))))
for day in [tB,tD]:
 ts=np.linspace(day+8/24,day+10/24,121)
 for key,p,shift in [('Moon',s.MOON,0),('Mars',s.MARS,0),('Sat',s.SATURN,0),('Mer',s.MERCURY,0),('Rahu',s.MEAN_NODE,180),('apo',s.MEAN_APOG,0),('zi',s.MEAN_APOG,180)]:
  x=np.array([(s.calc_ut(t,p,flags)[0][0]+shift)%360 for t in ts]);ds=dist_arc(x,*intervals[key])
  print(day,key,x.min(),x.max(),sum(ds==0),ds.min(),ds.max())
 asc=np.array([s.houses_ex(t,40.14,94.66,b'P')[1][0] for t in ts])
 print("asc",asc.min(),asc.max(),np.unique((asc//30).astype(int),return_counts=True))
t=tB+9/24
print("points",s.calc_ut(t,s.SUN,flags)[0][0]-194.11,s.calc_ut(t,s.JUPITER,flags)[0][0]-320.03,s.calc_ut(t,s.VENUS,flags)[0][0]-197.79,s.calc_ut(t,s.MEAN_NODE,flags)[0][0]-289.29)
print("daycodes",int(tB+.5),(int(tB+.5)+49)%60,int(tB+.5)%7,(int(tB+.5)-int(tF+.5))%28)
print("daily rate",float(F(1,28)*10000),float(F(1,29)*10000),float(F(10228,28)))
# 2017 paper's approximate intervals used unchanged; not newly measured ancient boundaries.
# 975 clock window same as 930 only for negative control, NOT actual scribal hour.
# 1531 anchor from Niu 2015 electronic transcription, not original image.
# 660 and 1129 epoch proposals intentionally separate; no native Ziqi absolute zero established.
