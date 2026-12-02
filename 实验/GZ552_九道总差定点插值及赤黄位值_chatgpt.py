# GZ552: standalone consolidation of actual Python Fraction/NumPy blocks.
# Original prefix and unit of nine-track correction not established; candidate only.
from fractions import Fraction as F
from itertools import accumulate
import numpy as np
U=10100;C=F("3689088.99")/U;Y=F(3688970,U)
rr=list(range(117,26,-10))
def prefix(x,rates=rr):
 n=int(x//5)
 return 5*sum(rates[:n])+(x-5*n)*rates[n] if n<len(rates) else 5*sum(rates)
def vals(x,k=90):
 n=int(x);f=(x-n)*U;p=prefix(F(n));r=rr[n//5]
 T=U*p+r*f
 return T,T/(2020*U)*F(k,90)
red=list(map(F,[12,9,15,5,5,18,11,26,8,12,10,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17]))
red[10]+=F("2588.99")/U
old=list(map(F,"13 9.5 15.5 5 4.75 17 10 23.5 7.5 11.5 10.5 17.75 16.75 10 17.5 12.75 14.75 11 16.25 1 9.25 30 2.75 14.25 6.75 18.75 19.25 18.75".split()))
raw=old.copy()
for i,x in [(10,10+F("63.99")/U),(13,F("9.75")),(15,F(13)),(26,F(19))]:raw[i]=x
rb=[F(0)]+list(accumulate(red));B=np.array(rb,float);r=np.array(red,float);w=np.array(raw,float);h=np.array(old,float)
def integral_widths(y,den):
 Q=C/4;z=(123+(716497+y-1001)*Y)%C
 cuts=sorted({F(0),C}|{(z+j*Q+a)%C for j in range(4) for a in [F(0),Q/2,-Q/2]+[F(k*5) for k in range(-9,10)]})
 def rate_(x):
  u=(x-z+Q/2)%C;j=int(u//Q);dist=abs(u-j*Q-Q/2)
  return F((-1 if j%2==0 else 1)*max(27,107-10*int(dist//5)),den)
 out=[]
 for a,b in zip(rb,rb[1:]):
  ps=[a]+[k for k in cuts if a<k<b]+[b]
  out.append(b-a+sum((v-u)*rate_((u+v)/2) for u,v in zip(ps,ps[1:])))
 assert sum(out)==C
 return np.array(out,float)
if __name__=="__main__":
 print("prefix",[(i,prefix(F(i)),float(vals(F(i))[1])) for i in range(0,50,5)])
 counts=[0,0,0];maxerr=[F(0)]*3;N=0
 for n in range(46):
  for f in [0,1,50,101,1000,5050,10099]:
   if n==45 and f:continue
   x=F(n)+F(f,U)
   for k in [0,1,15,30,45,60,89,90]:
    T,d=vals(x,k);assert d==prefix(x)*F(k,90*2020)
    ref=int(d*U)
    aa=[int((T//2)//10//101)*k//90,int(T*k//(2020*90)),int(T//2020)*k//90]
    for j,v in enumerate(aa):
     counts[j]+=v!=ref;maxerr[j]=max(maxerr[j],abs(v-ref))
    N+=1
 print("rounding",N,counts,maxerr)
 for k in [1,45,90]:print("reset jumps",k,[float(F(-5*r*k,90*2020)) for r in rr[:9]])
 L=C/8
 print("tail",float(L),float(L-45),float(prefix(L)/2020),float(prefix(F(45))/2020),float(L*sum(rr[:9])/9/2020))
 for x,k in [(F("12.5"),45),(F(45),90),(F(10)+F(10099,U),89)]:
  T,d=vals(x,k);print("example",x,k,T,float(d),int(d*U),int(T//2020)*k//90)
 z=float((123+(716497+1007-1001)*Y)%C)
 print("red anchor",z,sum(red),sum(raw),sum(old))
 print("no correction",np.mean(abs(r-w)),np.mean(abs(r-h)))
 def rate(p,den):
  q=(p-z+float(C)/8)%(float(C)/4)-float(C)/8
  j=np.floor(((p-z+float(C)/8)%float(C))/(float(C)/4)).astype(int)
  return np.where(j%2==0,-1,1)*np.maximum(27,107-10*np.floor(abs(q)/5))/den
 for lab,p in [("start",B[:-1]),("mid",(B[1:]+B[:-1])/2),("end",B[1:])]:
  for d in [101,1010,10100]:
   v=r*(1+rate(p,d));q=np.floor(4*v+.5)/4
   print(lab,d,np.mean(abs(v-w)),np.mean(abs(v-h)),sum(abs(q-w)<1e-9),sum(abs(q-h)<1e-9),sum(v)-float(C))
 for d in [101,1010,10100]:
  a=np.array([integral_widths(y,d) for y in range(1001,1024)]);e=np.mean(abs(a-w),axis=1)
  v=integral_widths(1007,d)
  print("integral",d,"1007",np.mean(abs(v-w)),np.mean(abs(v-h)),"23year",e.min(),e.mean(),e.max(),np.mean(abs(a-h)),a.min())
 v=integral_widths(1007,1010);q=np.floor(4*v+.5)/4
 print("widths",list(zip("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",v,v-w)))
 print("round",sum(q==w),sum(q==h),sum(q),np.mean(abs(q-w)),np.mean(abs(q-h)))
# 23 years use one historical target table repeatedly: no independent held-out observed data.
# Red table is a scale control, not a nine-track fit. No modern ephemeris.
