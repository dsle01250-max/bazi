# P352 Python core executed in notebook; consolidated script not independently rerun.
import swisseph as s
import numpy as np
from scipy.optimize import brentq
from collections import Counter
rows=[(1984,10,11,23,29),(1987,6,7,26,29),(1990,5,6,23,29),(1993,3,4,22,29),(1995,8,9,25,29),(1998,5,6,24,29),(2001,4,5,23,29),(2004,2,3,21,29),(2006,7,8,24,29),(2009,5,6,23,29),(2012,4,5,21,29),(2014,9,10,24,29),(2017,6,7,23,30),(2020,4,5,23,29),(2023,2,3,22,29),(2025,6,7,25,29)]
def sun(j):return s.calc_ut(j,s.SUN,s.FLG_MOSEPH)[0][0]
def wrapmonth(x):return (x-1)%12+1
def msolar(l,anchor):return int((l-anchor)%360//30)+1
records=[]
for y,m,mo,d,n in rows:
    j0=s.julday(y,mo,d,0)-8/24
    arr=[]
    for k in range(n):
        for h in range(12):
            j=j0+k+2*h/24
            l=sun(j)
            mm=[m,wrapmonth(m+1),wrapmonth(m+(k>=15)),msolar(l,315),msolar(l,330)]
            arr.append((k,h,mm,l))
    a=np.array([r[2] for r in arr])
    print(y,m,n,[(a[:,i]!=a[:,3]).sum() for i in range(3)],[(a[:,i]!=a[:,4]).sum() for i in range(3)])
    records.append((y,m,n,j0,a))
for sample in [records,[r for r in records if r[0]!=1987]]:
    A=np.concatenate([r[4] for r in sample])
    print(len(A),np.array([[np.sum(A[:,i]!=A[:,j]) for j in range(5)] for i in range(5)]))
pairs=Counter();fails=0;invariant=0
for m in range(1,13):
    for h in range(12):
        M=(m+1-h)%12; S=(m+1+h)%12; B=(4-m-h)%12
        pairs[M,S]+=1
        fails+=(B+S)%12!=5
        invariant+=((m+2+h)%12-(m+2-h)%12)%12!=(S-M)%12
print('algebra',fails,invariant,len(pairs),Counter(pairs.values()))
for y,m,n,j0,a in records:
    if y in (1987,2004,2006,2014,2017,2023):
        target=(315+30*m)%360
        j=brentq(lambda j:(sun(j)-target+180)%360-180,j0,j0+n)
        print(y,s.revjul(j+8/24),j-j0+1,(j-(j0+15))*24)
