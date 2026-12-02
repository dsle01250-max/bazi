# GZ546: equivalent of actually executed Fraction/NumPy Python blocks.
# No ephemeris or fitted modern data. This consolidated file not independently rerun.
from fractions import Fraction as F
from itertools import accumulate
from bisect import bisect_right
names=list("箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾")
w=list(map(F,"9.59 23.47 6.90 11.12 9.0075 15.95 18.32 9.34 17.87 12.36 15.81 11.08 16.50 .05 10.28 31.03 2.11 13 6.31 17.79 20.09 18.75 12.87 9.56 16.40 5.84 6.27 17.95".split()))
R=list(map(F,["28","8.848492","18.59910776","18.59910776"]))
P=list(map(F,["10227.1792","3231.9684","6793.4432","6793.4432"]))
I=F("116147.0196"); O=list(map(F,["1256.5224","2384.1092","1680.8602","5077.5818"]))
ref=list(map(F,["4964.8592","2281.9058","2445.2247","5843.4007"]))
obs=list(map(F,["4904.5708","2180.2664","2339.3454","5736.0670"]))
T=F("42.0796");leap=F("23.402331");month=F("29.530593")
printed=list(map(F,["42.368","23.719","27.9589","29.4133"]))
Oming=list(map(F,["8194.9623","1220.4659","5333.6217","1936.9001"]))
Y=F("365.2425")
for i in range(4):
    d=ref[i]-obs[i]
    assert (I+O[i])%P[i]==obs[i] and (T+d)%60==printed[i]
    print("example",i,obs[i],d,printed[i],d+leap,int((d+leap)//month),(d+leap)%month)
for a in [103,104]:
    print("epoch",a,[float((O[i]+a*Y)%P[i]-Oming[i]) for i in range(4)])
assert all((O[i]+103*Y)%P[i]==Oming[i] for i in range(4))
print("year-label conflict",1575-1281,float(I/Y))
w1=w.copy();w1[25]=F("5.48")
# Void width derived from purple 毕 endpoint alone: NOT source edit.
wc=w1.copy();wc[4]+=ref[0]/R[0]-sum(wc[:13])
for name,h in [("raw",w),("房5.48",w1),("房5.48+虚 inferred",wc)]:
    b=[F(0)]+list(accumulate(h));H=sum(h);print(name,H)
    for i,n in enumerate(["毕","张","星","虚"]):
        j=names.index(n);arc=b[j+1] if i<2 else H-b[j]
        print(n,float(arc*R[i]-ref[i]))
b=[F(0)]+list(accumulate(wc));C=sum(wc)
def wrap(x):return (x+C/2)%C-C/2
for i in range(4):
    x=((1 if i<2 else -1)*obs[i]/R[i])%C;j=bisect_right(b,x)-1
    print("winter",i,names[j],float(x-b[j]))
pn=list("斗女危奎胃毕井柳张轸氐尾")
zp=list(map(F,"374.1501 1176.6832 2036.5072 2952.0456 3854.8188 4695.4040 5487.7396 6290.2728 7150.0968 8065.6352 8968.4080 9808.9963".split()))
mp=list(map(F,"118.2380 371.8526 643.5721 932.8983 1210.1905 1483.8302 1734.2222 1987.8368 2259.5563 2548.8825 2834.1747 3099.8144".split()))
rp=list(map(F,"6011.8268 5440.6854 4832.5355 4232.8649 3674.5030 3148.1910 2615.1052 2043.9638 1435.8139 836.1433 277.7814 6544.9126".split()))
merr=[];rerr=[];direct=[]
for i,n in enumerate(pn):
    z=zp[i]/R[0];m=mp[i]/R[1];r=(C-rp[(i-1)%12]/R[2])%C
    merr.append(abs(m-z));rerr.append(abs(wrap(r-z)));direct.append(abs(wrap(C-rp[i]/R[2]-z)))
    print("palace",n,float(z),float(m-z),float(wrap(r-z)),float(z-b[names.index(n)]))
print("MAE",float(sum(merr)/12),float(sum(merr[i] for i in range(12) if i!=4)/11),float(sum(rerr)/12),float(sum(direct)/12))
n=0
for i in range(4):
    for j,x0 in enumerate(b[:-1]):
        for f in [F(0),F(1,3),F(2,3)]:
            x=x0+wc[j]*f;sg=1 if i<2 else -1
            t=sg*x/C*P[i]%P[i];back=sg*t/P[i]*C%C
            assert back==x and bisect_right(b,back)-1==j
            n+=1
print("roundtrip",n)
# P/C normalization here is constructive, distinct from rounded native R.
# Full source scanned table not independently obtained; preserve all electronic raw readings.
# Reverse same label refers to the palace entered; alignment by previous forward label.
