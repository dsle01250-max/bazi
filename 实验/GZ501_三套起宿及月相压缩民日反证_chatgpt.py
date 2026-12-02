# GZ501 actual Python calculations, Swiss Ephemeris 2.10.03.
# Illustrative interpolation models, NOT a reconstruction of unspecified ancient daily interpolation.
import swisseph as s, numpy as np, math
from scipy.optimize import brentq
wrap=lambda a:(a+180)%360-180
flag=s.FLG_MOSEPH
off=116.4/360
def sun(t):return s.calc_ut(t,s.SUN,flag)[0][0]
def moon(t):return s.calc_ut(t,s.MOON,flag)[0][0]
def elong(t):return wrap(moon(t)-sun(t))
def newmoons(a,b):
    roots=[]
    for j in np.arange(a-35,b+35,1.):
        if elong(j)<0<=elong(j+1):
            roots.append(brentq(elong,j,j+1,xtol=1e-8))
    return roots
def run(years):
    rows=[]
    for y in years:
        a=s.julday(y,1,1,0,s.JUL_CAL);b=s.julday(y+1,1,1,0,s.JUL_CAL)
        ns=newmoons(a,b)
        for j in np.arange(a,b,1.):
            t=j+.5-off
            k=max(i for i,n in enumerate(ns) if math.floor(n+off+.5)<=math.floor(j+.5))
            n,nx=ns[k:k+2]
            d=math.floor(j+.5)-math.floor(n+off+.5)+1
            length=math.floor(nx+off+.5)-math.floor(n+off+.5)
            su,mo=sun(t),moon(t)
            phases=[12*(d-1),360*(d-1)/29.530594,360*(d-.5)/29.530594,360*(d-1)/length,360*(t-n)/29.530594,360*(t-n)/(nx-n)]
            pred=[(su+p)%360 for p in phases]
            rows.append([y,d,length,t,n,su,mo,*[wrap(p-mo) for p in pred],*[int(p//30==mo//30) for p in pred],int(su//30==mo//30),int(((su+180)%360)//30==mo//30)])
    return np.array(rows)
a=run(range(1564,1574));b=run([1450,1500,1600,1650])
for q in [a,b]:
    print(len(q),np.mean(abs(q[:,7:13]),axis=0),np.sum(q[:,13:19],axis=0),np.max(abs(q[:,7:13]),axis=0))
    for tag,mask,col,phase in [('initial',q[:,1]==1,19,0),('15th',q[:,1]==15,20,180),('last',q[:,1]==q[:,2],19,0)]:
        print(tag,mask.sum(),q[mask,col].sum(),np.mean(abs(wrap(q[mask,6]-q[mask,5]-phase))))
order=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
widths=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.005,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
starts=dict(zip(order,np.r_[0,np.cumsum(widths)[:-1]]));tot=sum(widths)
tables=[list("室奎胃觜鬼星翼亢房尾斗虚"),list("危壁娄毕井柳张角亢心斗女"),list("虚危奎胃参鬼星翼轸房箕斗")]
xs=np.array([[starts[x] for x in table] for table in tables]);delta=lambda a,b:(a-b+tot/2)%tot-tot/2
print("A-B",delta(xs[0],xs[1]),"A-C",delta(xs[0],xs[2]),"B-C",delta(xs[1],xs[2]))
print("C002 solar residual ancient deg",delta(xs[:,10]+16,starts["斗"]+3))
print("C002 phase errors",wrap(360*16/29.530594-((129-280.7)%360)),wrap(12*16-((129-280.7)%360)))
# Actual MAE 3653: 5.99048494,5.49730866,7.46621106,5.41716778,4.517286,4.76361891; matches2931/2981/2753/3012/3112/3064.
# 1462: 5.80427005,5.37670344,7.57092708,5.19220601,4.51881888,4.7658781; matches1174/1198/1095/1203/1254/1235.
# civil initial/15th/last exact house conditions 113/124,79/123,78/124; extra45/50,31/49,28/49.
# C002 solar A/B/C +13,+13,+3.41 ancient deg, phase errors -13.2480481/-16.3 modern deg. Not fitted or historical reproduction.
