# P386 | ChatGPT-Web | source tables in angle-first order
import numpy as np
import swisseph as s
names=list("角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫")
g=np.array([13,9,16,5,4,17,10,23,8,11,10,17,17,10,17,13,14,11,16,1,10,29,2,14,7,19,18,19],float)
tr=np.array([12,9,15,5,5,18,11,26,8,12,10,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17],float)
th=np.array([13,9.5,15.75,5,4.75,17,10.25,23.5,7.5,11.25,10,17.75,17.25,9.75,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75])
gr=tr.copy(); gr[10]=10.2564
gh=np.array([13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.2564,17.75,17.25,9.75,17.75,12.75,14.5,11.75,16,1,9.25,30,2.75,14.25,7,18.75,19.5,18.75])
jr=np.array([12,9.25,16,5.75,6.25,19.25,10.5,25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17])
jh=np.array([12.75,9.75,16.25,5.75,6,18.25,9.5,23,7,11,9.2572,16,18,9.5,18,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5])
def edges(w):return np.r_[0,np.cumsum(w)]*360/w.sum()
def overlap(a,b):
    x,y=edges(a),edges(b)
    return sum(max(0,min(x[i+1],y[i+1])-max(x[i],y[i])) for i in range(28))
for n,w in [('G',g),('TR',tr),('TH',th),('GR',gr),('GH',gh),('JR',jr),('JH',jh)]:
    print(n,w.sum(), w.reshape(4,7).sum(1), np.mean(abs(g-w*360/w.sum())),overlap(g,w),max(abs(edges(g)-edges(w))),np.mean(abs(edges(g)[:-1]-edges(w)[:-1])))
C=365.2572; U=213018017
print('C exact from units',U/583200)
def ji(year):
    Q=C/4
    N=28613460+year-1100
    winter=(sum(jr[:10])+7+((-(N*7937))%U)/583200)%C
    r=(np.r_[0,np.cumsum(jr)]-winter)%C
    q=np.floor(r/Q).astype(int); z=r%Q
    t=np.minimum(z,Q-z)
    y=r+np.where(q%2==0,-1,1)*t*(101-t)/1000
    w=np.diff(y)%C
    return winter,y[:-1],w
for year in [1100,1106,1113]:
    winter,y,w=ji(year)
    print(year,winter,w.sum(),np.mean(abs(w-jh)),np.max(abs(w-jh)),np.sum(np.round(w*4)/4==np.round(jh*4)/4))
    assert abs(w.sum()-C)<1e-8
obs=[('女',5.19),('尾',4.93),('井',21.30),('翼',.93),('室',9.32),('女',9.95),('危',4.10),('奎',1.14),('軫',9.44)]
ps=[s.SUN,s.MOON,s.JUPITER,s.MARS,s.SATURN,s.VENUS,s.MERCURY,s.MEAN_NODE,s.MEAN_APOG]
winter,y,w=ji(1113)
assert all(0<=d<w[names.index(n)] for n,d in obs)
old=(270+np.array([y[names.index(n)]+d for n,d in obs])*360/C)%360
for day in [14,15]:
    jd=s.julday(1113,1,day,2,s.JUL_CAL)-9/24
    l=np.array([s.calc_ut(jd,p,s.FLG_MOSEPH)[0][0] for p in ps])
    err=(old-l+180)%360-180
    print(day,jd,old,l,err,np.mean(abs(err)),np.mean(abs(err[:7])))
