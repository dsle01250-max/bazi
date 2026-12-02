# GZ548: equivalent of actually executed Python blocks. Consolidated file not separately run.
import numpy as np
from scipy.optimize import least_squares
from fractions import Fraction as F
C=F("365.2564");Ch=F("365.2578")
z=[F(x)/28 for x in "374.1501 1176.6832 2036.5072 2952.0456 3854.8188 4695.4040 5487.7396 6290.2728 7150.0968 8065.6352 8968.4080 9808.9963".split()]
names=list("丑子亥戌酉申未午巳辰卯寅")
width=[(z[(i+1)%12]-z[i])%C for i in range(12)]
print("bounds",list(map(float,z)),"widths",list(map(float,width)))
print("half",[float(z[i+6]-z[i]-C/2) for i in range(6)])
print("width deviation",float(sum(abs(x-C/12) for x in width)/12))
assert Ch/12==F("30.43815")
a=F("5.3608")+F("25.2")+F("7.2")+F("2.130925")
assert F("11.35")+6-Ch/24==F("2.130925")
b=a+Ch/12
q=F("91.31055")
a1=37+(a-F("39.2377"))/F("1.0177")
b1=68+(b-F("69.648"))/F(".945")
third=F("9.7605")+F(".497475")*F("1.0812")
print("source",a,b,a1,b1,third,float(a1-F("37.6427")),float(b1-F("68.7216")),float(third-F("10.2987")))
print("third input",a+2*Ch/12-q,"corrected conditional",float(F("9.7605")+(a+2*Ch/12-q-9)*F("1.0812")))
print("source difference",float(b1-a1),F("68.7216")-F("37.6427")-F("31.0785"))
print("same source vs Datong",float(F("4.638")+F("37.6427")-z[1]),float(F("4.638")+F("68.7216")-z[2]))
assert 4*q==2*(F("88.90915")+F("93.71195"))
assert 4*F("91.31085")==Ch+F("4.6236")-F("4.638")
print("annual",4*q,4*F("91.31085"))
c=float(C);ch=float(Ch)
ra=(270+float(a)*360/ch+30*(np.arange(12)-1))%360
actual=np.array(z,dtype=float)*360/c
obs=np.array(width,dtype=float)*360/c
def proj(a,e):
    a=np.deg2rad(a);return np.rad2deg(np.arctan2(np.sin(a)/np.cos(np.deg2rad(e)),np.cos(a)))%360
def inv(a,e):
    a=np.deg2rad(a);return np.rad2deg(np.arctan2(np.sin(a)*np.cos(np.deg2rad(e)),np.cos(a)))%360
def wrap(a):return (a+180)%360-180
for e in [0,23.5,23.8,24*360/ch]:
    l=proj(ra,e);pred=(l-l[1]+actual[1])%360;err=wrap(pred-actual)
    print("fixed",e,np.mean(abs(err)),max(abs(err)),np.mean(abs((np.roll(l,-1)-l)%360-obs)))
    gap=(np.roll(inv((actual-actual[1]+l[1])%360,e),-1)-inv((actual-actual[1]+l[1])%360,e))%360
    print("inverse",np.mean(abs(gap-30)),max(abs(gap-30)))
def model_width(a,e):
    l=proj(a+np.arange(12)*30,e);return (np.roll(l,-1)-l)%360
for subset in [np.arange(6),np.arange(3),np.array([0,2,4])]:
    r=least_squares(lambda v:(model_width(*v)-obs)[subset],[ra[0],23.5],bounds=([ra[0]-30,0],[ra[0]+30,45]))
    pred=model_width(*r.x);test=np.setdiff1d(np.arange(6),subset)
    print("fit",subset,r.x,np.mean(abs((pred-obs)[subset])),np.mean(abs((pred-obs)[test])) if len(test) else None,np.mean(abs(pred-obs)),pred[:6]-obs[:6])
bounds=np.array(z,dtype=float)
X=(np.array([1,1,-1,-1])*np.array([4904.5708,2180.2664,2339.3454,5736.067])/np.array([28,8.848492,18.59910776,18.59910776]))%c
for x in X:
    i=(np.searchsorted(bounds,x,side="right")-1)%12
    print("conditional example",x,names[i],(x-bounds[i])%c,(bounds[(i+1)%12]-x)%c)
# Fixed source phase borrowed across historical table only as explicit geometry diagnostic.
# Width fit not historical obliquity; opposite half widths not independent held-out data.
# GZ546 old palace table used for candidate sample only; not claimed same-year palace table.
