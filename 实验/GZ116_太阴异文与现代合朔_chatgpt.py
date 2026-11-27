# GZ116 source variants, discrete mansion/palace, modern new-moon negative control
import swisseph as swe
import numpy as np
from scipy.optimize import brentq
A=np.array([11,14,16,18,24,23,25,26,0,3,6,8]); B=A.copy(); B[4]=21
names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
g=[(4,"角亢"),(3,"氐房心"),(2,"尾箕"),(1,"斗牛"),(0,"女虚危"),(11,"室壁"),(10,"奎娄"),(9,"胃昴毕"),(8,"觜参"),(7,"井鬼"),(6,"柳星张"),(5,"翼轸")]
p={x:k for k,s in g for x in s}
pairs=["虚危","壁奎","娄胃","昴毕","参井","井柳","星张","张翼","轸角","氐房","尾箕","斗牛"]
S=(-np.arange(12))%12
for a in [A,B]:
    delta=(np.roll(a,-1)-a+14)%28-14
    print(delta.tolist(),np.sqrt(np.mean((delta-2.263770855)**2)),[i+1 for i,(x,y) in enumerate(zip(a,S)) if p[names[x]]==y])
print([(i+1,int(S[i]),[p[x] for x in pair]) for i,pair in enumerate(pairs)])
dates=[(2025,1,29,1,False),(2025,2,28,2,False),(2025,3,29,3,False),(2025,4,28,4,False),(2025,5,27,5,False),(2025,6,25,6,False),(2025,7,25,6,True),(2025,8,23,7,False),(2025,9,22,8,False),(2025,10,21,9,False),(2025,11,20,10,False),(2025,12,20,11,False),(2026,1,19,12,False),(2026,2,17,1,False),(2026,3,19,2,False),(2026,4,17,3,False),(2026,5,17,4,False),(2026,6,15,5,False),(2026,7,14,6,False),(2026,8,13,7,False),(2026,9,11,8,False),(2026,10,10,9,False),(2026,11,9,10,False),(2026,12,9,11,False)]
def lon(j,body): return swe.calc_ut(j,body,swe.FLG_MOSEPH)[0][0]
def dif(j): return (lon(j,swe.MOON)-lon(j,swe.SUN)+180)%360-180
def pal(l): return (10-int(l//30))%12
rows=[]
for y,m,d,l,leap in dates:
    j=swe.julday(y,m,d,-8)
    root=brentq(dif,j-0.2,j+1.2)
    lam=lon(root,swe.SUN); mo=lon(root,swe.MOON)
    rows.append(dict(date=f"{y}-{m:02}-{d:02}",m=l,leap=leap,h=(root-j)*24,lam=lam,moon=mo,pal=pal(lam),approx=(1-l)%12,moonA=p[names[A[l-1]]],moonB=p[names[B[l-1]]],pair=[p[x] for x in pairs[l-1]]))
print(swe.version,rows)
print({k:sum(r[k]==r['pal'] for r in rows) for k in ['approx','moonA','moonB']})
print("pair",sum(r['pal'] in r['pair'] for r in rows))
print("crossyear",rows[13]['lam']-rows[0]['lam'],rows[6]['lam']-rows[5]['lam'])
assert all(0<=r['h']<24 for r in rows)
