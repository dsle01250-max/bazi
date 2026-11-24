# P337 core reproduced in Python; saved script not separately executed.
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_DOWN
names="箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾".split()
w=list(map(D,"9.59 23.47 6.90 11.12 9.0075 15.95 18.32 9.34 17.87 12.36 15.81 11.08 16.50 .05 10.28 31.03 2.11 13 6.31 17.79 20.09 18.75 12.87 9.56 16.40 5.48 6.27 17.95".split()))
A=list(map(D,"1256.5224 2384.1092 1680.8602 5077.5818".split()))
T=list(map(D,"10227.1792 3231.9684 6793.4432 6793.4432".split()))
R=list(map(D,"28 8.848492 18.59910776 18.59910776".split()))
N=D("116147.0196")
p=[(a+N)%t for a,t in zip(A,T)]
assert p==list(map(D,"4904.5708 2180.2664 2339.3454 5736.0670".split()))
B=list(map(D,"4964.8592 2281.9058 2445.2247 5843.4007".split()))
for a,b in zip(p,B):
    z=b-a
    m=z+D("23.402331")
    print(z,(z+D("42.0796"))%60,m//D("29.530593"),m%D("29.530593"))
orders=[list(range(28))]*2+[list(range(27,-1,-1))]*2
goals=["觜","翼","柳","女"]
paths=[o[:o.index(names.index(g))] for o,g in zip(orders,goals)]
ww=w.copy();ww[4]-=D(".0011")
u=[x*D("365.2564")/D("365.2575") for x in w]
for v in [w,ww,u]:
    print("C",sum(v))
    for r,path,b in zip(R,paths,B):
        seq=[v[i] for i in path]
        print(sum(seq)*r-b,sum((x*r).quantize(D(".0001"),rounding=ROUND_HALF_UP) for x in seq)-b,sum((x*r).quantize(D(".0001"),rounding=ROUND_DOWN) for x in seq)-b)
print([names[i] for i in sorted((set(paths[0])&set(paths[1])&set(paths[3]))-set(paths[2]))])
for g,c in zip("危 奎 胃 毕 井 柳 张 轸 氐 尾 斗 女".split(),map(D,"12.6491 1.7363 3.7456 6.8805 8.3494 3.8680 15.2606 10.0797 1.1452 3.0115 3.7685 2.0638".split())):
    x=sum(ww[:names.index(g)])+c
    print(g,x,x*R[0],x*R[1],(sum(ww)-x)*R[2])
