"""IR134: local port of the arithmetic in lhttjdr/calendar song_dingshuo.py.
Source blob 42d340b0c08d9a6c290725c171a6dbd86985b55a.
Tables transcribed from Songshi 84 electronic edition, not facsimile.
Limited consecutive lunations; no full upstream execution or historical calendar reconstruction.
"""
from fractions import Fraction as F
import json, math
import swisseph as swe
U,S,M,N=16900,6172608,499067,7848183
Z=F('465672.5396')
H=[941,752,572,400,236,82]
A=(H+H[::-1])*2
Q=F(S,24)
# Signed daily lunar correction rates; tuples indicate split days 7,14,21,28.
R=[-1631,-1504,-1302,-1062,-784,-480,(-164,13),202,531,834,1112,1353,1555,(1327,379),1618,1466,1264,1017,721,392,(76,-25),-303,-632,-926,-1188,-1391,-1542,(-910,0)]

def solar(t):
    k=int(t//Q); q=Q/U; kk=k%12; h=k//12
    assert 0<=k<24
    sign=(1 if kk<6 else -1)*(1 if h==0 else -1)
    L=A[k]; prev=A[(k-1)%24]; nxt=A[(k+1)%24]
    if kk<6:
        d=F(L-nxt)/q if kk!=5 else F(prev-L)/q
        c=d/q; a=F(L)/q+d/2-c/2; c=-c
    else:
        d=F(nxt-L)/q if kk!=11 else F(L-prev)/q
        c=d/q; a=F(L)/q-d/2+c/2
    acc=sum((1 if i%12<6 else -1)*(1 if i//12==0 else -1)*A[i] for i in range(k))
    x=t-k*Q; day,r=divmod(x,U)
    return acc+sign*(sum(a+i*c for i in range(day))+(a+day*c)*r/U)

def rates(corrected):
    rs=R.copy()
    if corrected:rs[17],rs[23]=1011,-936
    return rs

def tot(r):return sum(r) if isinstance(r,tuple) else r

def lunar(x,corrected):
    rs=rates(corrected); i,r=divmod(x,U)
    a=sum(tot(v) for v in rs[:i]); val=rs[i]
    if not isinstance(val,tuple):return a+val*r/U
    n0=(i//7+1)*Z/4-i*U
    b,c=val
    return a+(b*r/n0 if r<=n0 else b+c*(r-n0)/(U-n0))

def sunrise(x):
    # Jiyuan proxy for southern Song sunrise, as used by upstream Li.limit.
    l=F(182*7290+4533,7290); z=l/2; m=x%(2*l)
    near=m<z or m>=3*z
    p=x%l; u=min(p,l-p)
    b=z-u-u*(z-u)/(517 if near else 400)
    dd=F(3630)*1000*b*(l-b)/(348856*239)
    return (F(3645,2)+(dd if near else -dd))/7290

def limit(j,ws):
    d=F(j)-ws # noon of the civil day
    assert 0<=d<F(S,U)
    if not 6*Q/U<=d<18*Q/U:return F(18)
    offset=solar(d*U)/U*7290*24000/(1309*10000)
    return 24*(F(3,4)-(sunrise(F(182*7290+4533,7290)/2)-sunrise(d+offset))/3)

def gz(j):
    d=(j+49)%60
    return '甲乙丙丁戊己庚辛壬癸'[d%10]+'子丑寅卯辰巳午未申酉戌亥'[d%12]

def rev(t):return swe.revjul(float(t),swe.JUL_CAL)

def run():
    n=N+17; t=S*n; rem=t%M
    near=math.floor(swe.julday(1223,12,15,12,swe.JUL_CAL)); day=(t//U)%60
    base=near+(day-49-near+30)%60-30
    ws=F(2*base-1,2)+F(t%U,U)
    models={}
    for label,corrected in [('raw',False),('upstream_18th_24th_corrected',True)]:
        rows=[]
        for k in range(4,11):
            jing=t-rem+k*M; mean=ws+F(jing-t,U); sd=solar(F(jing-t)); x=jing%Z
            md=lunar(x,corrected); delta=(sd+md)/U; ding=mean+delta; j=math.floor(ding+F(1,2)); hour=(ding+F(1,2)-j)*24; lim=limit(j,ws)
            rows.append({'k':k,'mean_julian':rev(mean),'mean_day':gz(math.floor(mean+F(1,2))),'sun_units':float(sd),'moon_units':float(md),'correction_days':float(delta),'ding_julian':rev(ding),'day':gz(j),'JDN':j,'hour':float(hour),'limit':float(lim),'normal_advance':hour>=lim,'normal_start_JDN':j+int(hour>=lim)})
        lengths=[b['normal_start_JDN']-a['normal_start_JDN'] for a,b in zip(rows,rows[1:])]
        models[label]={'table_closure':sum(tot(r) for r in rates(corrected)),'rows':rows,'normal_month_lengths':lengths}
    epoch=[{'n':v,'solar_remainder':S*v%(60*U),'lunar_remainder':S*v%M} for v in (N-3,N,n)]
    assert models['upstream_18th_24th_corrected']['table_closure']==0
    assert models['raw']['table_closure']==16
    assert all(m['rows'][4]['day']=='丙申' and not m['rows'][4]['normal_advance'] for m in models.values())
    for m in models.values():
        m['target']=m['rows'][4]
        m['neighbors']=[{key:r[key] for key in ('k','day','hour','limit','normal_advance','normal_start_JDN')} for r in m.pop('rows')]
    return {'epoch':epoch,'winter_solstice':rev(ws),'models':models,'scope':'local arithmetic port with ordinary advance threshold, not full upstream calendar; month labels depend on prior independent calendar, serial override and eclipse not applied'}
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,sort_keys=True))
