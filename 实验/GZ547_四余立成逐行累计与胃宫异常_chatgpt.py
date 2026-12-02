# GZ547 exact Fraction experiment. Executed independent Python blocks, consolidated below.
from fractions import Fraction as F
from itertools import accumulate
names=list("箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾")
w=list(map(F,"9.59 23.47 6.90 11.12 9.0064 15.95 18.32 9.34 17.87 12.36 15.81 11.08 16.50 .05 10.28 31.03 2.11 13 6.31 17.79 20.09 18.75 12.87 9.56 16.40 5.48 6.27 17.95".split()))
C=sum(w);R=F("8.848492");RR=F("18.59910776")
def rows(n,t,c):
 return [(k,F(x),None if y=="-" else F(y)) for k,x,y in zip(n,t.split(),c.split())]
# Full purple and reverse, partial apogee. Electronic readings unchanged.
z=rows(names,"268.52 657.16 193.20 311.36 252.1792 446.60 512.96 261.52 510.36 346.08 442.68 310.24 462 1.40 287.84 868.84 59.08 364 176.68 498.12 562.52 525 360.36 267.68 459.20 153.44 175.56 502.60","- 925.68 1118.88 1430.24 1682.4192 2129.0192 2641.9792 2903.4992 3403.8592 3749.9392 4192.6192 4502.8592 4964.8592 4966.2592 5254.0992 6122.9392 6182.0192 6546.0192 6722.6992 7220.8192 7783.3392 8308.3392 8668.6992 8936.3792 9395.5792 9549.0192 9724.5792 10227.1792")
m=rows(list("箕斗牛女虚危室壁奎娄胃昴毕翼轸角亢氐房心尾"),"84.8570 207.6742 61.0546 98.3952 79.6931 141.1334 162.1044 82.6449 158.1225 109.3674 139.8947 98.0413 146.0001 177.7662 165.9092 113.8801 84.9516 145.1153 48.4897 55.4801 158.8304","- 292.5312 353.5858 451.9810 531.6741 672.8075 834.9119 917.5568 1075.6793 1185.0467 1324.9414 1422.9827 1568.9828 2459.6720 2625.5812 2739.4613 2824.0529 2969.1682 3017.6579 3073.1380 3231.9684")
r=rows(names[::-1],"333.8539 116.6164 101.9231 305.0253 177.8075 239.3705 348.7333 373.6561 330.8781 117.3604 241.7884 39.2441 577.1304 191.1988 .9300 306.8852 206.0781 294.0519 229.8850 332.3660 173.7157 340.7356 296.6558 167.5110 206.8221 128.3339 436.5210 178.3655","- 450.4703 552.3935 857.4188 1035.2263 1274.5968 1623.3301 1996.9862 2327.8643 2445.2247 2687.0131 2726.2572 2303.3876 3494.5864 3495.5164 3802.4016 4008.4797 4302.5316 4532.4166 4864.7826 5038.4983 5379.2339 5675.8897 5843.4007 6050.2228 6178.5567 6615.0777 6793.4432")
def diag(rows,rate,rev=False):
 order=names[::-1] if rev else names; widths=w[::-1] if rev else w
 acc=dict(zip(order,accumulate(widths)));d={k:(v,c) for k,v,c in rows}
 local=[];totalerr=[];cumerr=[]
 for i,k in enumerate(order):
  if k not in d:continue
  v,c=d[k];totalerr.append((k,v-widths[i]*rate))
  if c is not None:
   cumerr.append((k,c-acc[k]*rate))
   if i>0 and order[i-1] in d:
    pv,pc=d[order[i-1]]
    if pc is None and i==1:pc=pv
    if pc is not None:local.append((k,c-pc-v))
 print("rows",len(rows),"cum observed",len(cumerr),"adj",len(local),"exact",sum(e==0 for _,e in local),"nonzero",[(k,float(e)) for k,e in local if e])
 print("total <=.0001",sum(abs(e)<=F(".0001") for _,e in totalerr),"out",[(k,float(e)) for k,e in totalerr if abs(e)>F(".0001")])
 print("cum <=.001",sum(abs(e)<=F(".001") for _,e in cumerr),"out",[(k,float(e)) for k,e in cumerr if abs(e)>F(".001")])
 clean=[abs(e) for k,e in cumerr if abs(e)<=F(".001")]
 print("cum clean max/mean",float(max(clean)),float(sum(clean)/len(clean)))
 return local,totalerr,cumerr
dz=diag(z,F(28));dm=diag(m,R);dr=diag(r,RR,True)
# First purple row blank cumulative; first total supplies start.
zt=[c if c is not None else v for k,v,c in z]
zw=[(x-(zt[i-1] if i else 0))/28 for i,x in enumerate(zt)]
assert zw==w and sum(zw)==F("365.2564")
print("purple cumulative widths",zw,sum(zw))
print("raw totals",sum(v for k,v,c in z),sum(v for k,v,c in r))
# Moon first 13 components.
iv=list(map(F,"79.6364 203.5154 53.0910 97.3334 79.6364 132.7274 159.2729 79.6364 150.4244 106.1819 132.7274 97.3334 141.5759".split()))
fv=list(map(F,"5.2206 4.1588 7.9636 1.0618 .0567 8.4060 2.8315 3.0085 7.6981 3.1855 7.1673 .7079 4.4242".split()))
def rnd(x):return F((x*10000+F(1,2))//1,10000)
def trunc(x):return F(x*10000//1,10000)
assert all(iv[k]+fv[k]==m[k][1] for k in range(13))
for f in [rnd,trunc]:
 print("rounding",f.__name__,sum(iv[k]==f(int(w[k])*R) for k in range(13)),sum(fv[k]==f((w[k]-int(w[k]))*R) for k in range(13)))
print("rounded full and cumulative",sum(m[k][1]==rnd(w[k]*R) for k in range(13)),sum((m[k][2] if k else m[k][1])==rnd(sum(w[:k+1])*R) for k in range(13)))
# Cross-table stomach palace; reverse previous entered label.
a=F("3854.8188")/28;b=C-F("4232.8649")/RR;raw=F("1210.1905")
print("stomach",float(a),float(b),float(a-b),float(a*R),float(b*R),rnd(a*R),rnd(b*R),float(raw-a*R),float(raw-b*R),float((raw+8)/R-a))
print("candidate only",F("510.36")-10,F("84.9516")-F(".36"),F("2303.3876")+1000)
I=F("116147.0196");Y=F("365.2425")
print("year residual",I-318*Y,I-294*Y)
# No inferred rows in m. No native rounding rule claimed. All corrections conditional.
