# GZ549: exact reproduction of the Python calculations executed in this turn.
# Source constants frozen; numerical root solves the reconstructed sagitta relation, not native digit-by-digit arithmetic.
import numpy as np, math
from scipy.optimize import brentq
from fractions import Fraction as F
from collections import Counter
D=121.75;R=D/2
def sag(x):
 return brentq(lambda v:math.sqrt(max(0,D*v-v*v))+v*v/D-x,0,R,xtol=1e-12) if x else 0.
g=R-sag(24)
def f(x):
 v=sag(x);a=x-v*v/D;b=(R-v)*g/R;c=math.hypot(a,b)
 u=R*a/c;j=R*b/c;vv=R-j
 return u+vv*vv/D
def invf(x):
 return brentq(lambda y:f(y)-x,0,91.311,xtol=1e-12)
def pred(x,j,linear):
 fun=f if j%2 else invf
 if not linear:return fun(x)
 if j%2:
  lo=math.floor(x);return f(lo)+(x-lo)*(f(lo+1)-f(lo))
 y=invf(x);lo=math.floor(y);return lo+(x-f(lo))/(f(lo+1)-f(lo))
q=91.31055;a=39.891725;step=30.43815
names=list("子亥戌酉申未午巳辰卯寅丑")
ar=a+step*np.arange(12);j=np.floor(ar/q).astype(int);local=ar-j*q
raw=local.copy();raw[2]=9.497475
# 11 yellow entries from figures 00161/00162; first from prose (00160 inaccessible).
obs=np.array([37.6427,68.7216,10.2987,42.1776,71.8499,8.7234,37.6503,68.7192,10.2631,42.1857,71.8571,8.7554])
if __name__=="__main__":
 print("sag24",sag(24),24-sag(24)**2/D,"sag44",sag(44),"red44",f(44))
 grid=np.arange(92,dtype=float);yy=np.array([f(x) for x in grid])
 print("table",list(zip(grid,yy)));print("rate range",min(np.diff(yy)),max(np.diff(yy)))
 print("three rates",f(38)-f(37),f(69)-f(68),f(10)-f(9))
 sph=np.degrees(np.arctan2(np.sin(np.radians(grid*360/365.2578)),np.cos(np.radians(24*360/365.2578))*np.cos(np.radians(grid*360/365.2578))))*365.2578/360
 print("modern geometric control",np.mean(abs(yy-sph)),max(abs(yy-sph)))
 for inp in [local,raw]:
  for linear in [False,True]:
   p=np.array([pred(x,k,linear) for x,k in zip(inp,j)])
   print("raw?",inp is raw,"linear?",linear,"MAE/max",np.mean(abs(p-obs)),max(abs(p-obs)))
   print(list(zip(names,inp,obs,p,p-obs)))
 p=np.array([pred(x,k,True) for x,k in zip(raw,j)])
 mask=np.array([n not in "巳丑戌" for n in names]);print("posthoc 9",np.mean(abs(p[mask]-obs[mask])),max(abs(p[mask]-obs[mask])))
 # Equatorial limiting case; a local true solar hour-angle bin is not an RA bin.
 # Angles divided by 30 degrees; phase origin explicitly chosen, not historical palace labels.
 fra=[F(1,10),F(1,2),F(9,10)];out=Counter();amb=0
 for m in range(12):
  for h in range(12):
   vals=[int((F(m)+u+h+v+3)//1)%12 for u in fra for v in fra]
   amb+=len(set(vals))>1;out.update((x-m-h-3)%12 for x in vals)
 print("ambiguous cells",amb,"carry",dict(out))
# Images are witnesses to table entries, not independent historical observations.
# Full historical rate table and original integer rounding were not retrieved.
