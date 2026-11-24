# P331 conditional coordinate reconstruction
import math,numpy as np
Y,R,U,N,C=262976040,262984480,720000,72698457,365.25
names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split()
w=[26,8,12,10.25,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17,12,9,15,5,5,18,11]
b=np.r_[0,np.cumsum(w)]
def label(x):
    x=x%C;i=np.searchsorted(b,x,side='right')-1
    return names[i],x-b[i]
for y in range(956,964):
    x=(54+((N+y-960)*Y)%R/U)%C
    print(y,label(x),label(x+Y/U/2))
q=C/4
def primitive(z):
    z=max(0,min(45,z))
    return sum(max(0,min(5,z-5*i))*(8-i)/72 for i in range(9))
def quarter(z):
    return -primitive(z)+(primitive(45)-primitive(q-z) if z>q-45 else 0)
def D(x):
    z=x%(C/2)
    return quarter(z) if z<=q else -quarter(C/2-z)
def mapx(x):return x+D(x)
xx=np.linspace(0,C,1461);a=xx*360/C
exact=np.degrees(np.unwrap(np.arctan2(np.sin(np.radians(a))*math.cos(math.radians(23.6)),np.cos(np.radians(a)))))*C/360
err=np.array([mapx(x) for x in xx])-exact
print("MAE MAX",np.mean(abs(err)),max(abs(err)))
winter=(54+(N*Y)%R/U)%C
widths=[mapx(v+w0-winter)-mapx(v-winter) for v,w0 in zip(b,w)]
print(list(zip(names,widths)),sum(widths),sum(round(x*4)/4 for x in widths))
i=np.searchsorted(b,winter)-1
print("winter ecliptic",mapx(0)-mapx(b[i]-winter))
ra=(18+45/60+39.3895425891/3600)*15
dec=-(26+59/60+26.817522401/3600)
t=-10.4
zeta=(2306.2181*t+.30188*t*t+.017998*t**3)/3600
z=(2306.2181*t+1.09468*t*t+.018203*t**3)/3600
theta=(2004.3109*t-.42665*t*t-.041833*t**3)/3600
a,d,zz,th,zz2=map(math.radians,[ra,dec,zeta,theta,z])
aa=math.cos(d)*math.sin(a+zz)
bb=math.cos(th)*math.cos(d)*math.cos(a+zz)-math.sin(th)*math.sin(d)
cc=math.sin(th)*math.cos(d)*math.cos(a+zz)+math.cos(th)*math.sin(d)
ra960=math.degrees(math.atan2(aa,bb)+zz2)%360
print(ra960,math.degrees(math.asin(cc)),(270-ra960)*C/360,winter-(270-ra960)*C/360)
for beta in [-5,0,5]:
    eb=math.radians(23.6);be=math.radians(beta)
    alpha=math.atan2(-math.tan(be)*math.sin(eb),1)
    proj=math.degrees(math.atan2(math.sin(alpha),math.cos(alpha)*math.cos(eb)))
    print(beta,math.degrees(alpha),proj)
