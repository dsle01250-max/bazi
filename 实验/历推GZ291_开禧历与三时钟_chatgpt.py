from fractions import Fraction
from scipy.optimize import brentq
import swisseph as s
from math import floor
from collections import Counter,defaultdict
from bisect import bisect_right
Y=Fraction(6172608,16900)
def jd(y,m,d):return s.julday(y,m,d,0,s.JUL_CAL)
def ds(j):return (int(j+.5)+49)%60
def date(j):return s.revjul(j,s.JUL_CAL)[:3]
def root(y,m,d,target):
 j=jd(y,m,d)
 return brentq(lambda x:(s.calc_ut(x,s.SUN,s.FLG_MOSEPH)[0][0]-target+180)%360-180,j-7,j+7)
def phase(y,k):return ((7848183+y-1207)*Y+k*Y/24)%60
def flat0(y):
 p=phase(y,0);approx=root(y-1,12,15,270)+8/24;d=int(approx+.5)
 a=min([j for j in range(d-31,d+32) if (j+49)%60==floor(p)],key=lambda j:abs(j-.5+float(p%1)-approx))
 return a-.5+float(p%1)
for y,k,m,d,t in [(1246,9,4,30,45),(1247,7,3,29,15),(1247,15,8,1,135)]:
 a=flat0(y)+float(k*Y/24);b=root(y,m,d,t)+8/24
 print(y,k,phase(y,k),s.revjul(a,s.JUL_CAL),ds(a),s.revjul(b,s.JUL_CAL),ds(b))
A=[floor(flat0(1246)+float(k*Y/24)+.5) for k in range(49)]
anchor=int(jd(1246,4,22)+.5)
for rule in ('current','next'):
 for h in (8,9,10,11,12):
  a=anchor;leaps=[];pred={}
  for k in range(9,40):
   pred[k]=a;diff=A[k]-a if rule=='current' else A[k+1]-(a+15)
   if k%12==11 and diff>=h:leaps.append((k,diff,date(a-.5)));a+=15
   a+=15
  print(rule,h,leaps,[(k,date(pred[k]-.5),A[k]-pred[k]) for k in (9,31,39)])
B=[1,2,3,8,9,1,3,4,5,4,5,6,9,8,7,2,1,9,7,6,5,6,5,4]
def q(t,u):
 t%=24
 return (t//12,(B[t]-1+(-3 if t<12 else 3)*u)%9+1)
def mb(t):return (2+(t-3)//2)%12
def mj(t):return (1-t//2)%12
start=anchor;rows=[];leaps=[]
for k in range(9,48):
 n=30 if k%12==11 and A[k+1]-(start+15)>=9 else 15
 if n==30:leaps.append(k)
 for j in range(start,start+n):
  if not A[0]<=j<A[-1]:continue
  e=bisect_right(A,j)-1
  lon=s.calc_ut(j-.5-8/24,s.SUN,s.FLG_MOSEPH)[0][0]
  z=int(((lon-270)%360)//15);u=(j-start)%15//5
  rows.append((j,k,e,z,u,(z-e+12)%24-12))
 start+=n
print(len(rows),leaps,Counter(e-k for j,k,e,z,u,delta in rows),Counter(delta for j,k,e,z,u,delta in rows))
print(sum(mb(k)!=mb(e) for j,k,e,z,u,delta in rows),sum(mj(z)!=mj(e) for j,k,e,z,u,delta in rows))
for mode in range(4):
 def key(row):
  j,k,e,z,u,delta=row
  return (mb(e),*q(k,u))+((mj(z),) if mode in (1,3) else ())+((int(mb(e)!=mb(k)),) if mode in (2,3) else ())
 g=defaultdict(set)
 for row in rows:g[key(row)].add((row[1]%24,row[4]))
 print(mode,len(g),Counter(map(len,g.values())),sum(len(g[key(row)])>1 for row in rows))
