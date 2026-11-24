# P392 ChatGPT-Web | Python 3 standard library only
from fractions import Fraction as F
C=float(365+F(328,1340))
def wrap(x): return (x+C/2)%C-C/2
def jdn(y,m,d):
    a=(14-m)//12; Y=y+4800-a; M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083
base=jdn(806,2,15)
assert base==2015495
# Yano 1986 p30 table 2 polar longitude in ancient degrees, fixed epoch 800 proxy
starts={'奎':361.21,'娄':13.84,'胃':26.16,'翼':150.43,'轸':170.23,'角':189.00,'房':227.84,'牛':290.92,'室':334.01}
def x(n,d): return (starts[n]+d)%C
for n,rate,rev in [(18,F(58,3),1),(93,F(58,3),5),(9,F(407,10),1),(62,F(407,10),7)]:
    print('cycle',n,float(n*rate),float(n*rate-rev*360),float(n*rate-rev*C))
assert 9*F(407,10)-360==F(63,10)
assert 62*F(407,10)-7*360==F(34,10)
for y,m,d,solar,months,obs in [(1113,1,15,1112,[12,12],[('奎',1.14),('轸',9.44)]),(1268,8,6,1268,[7,6],[('房',1),('娄',10)])]:
    t=jdn(y,m,d)-base
    print(y,'days',t,'targets',[x(*i) for i in obs])
    for mode,rr,kk in [('day',1/19,1/9),('year',(19+1/3)/365.2422,40.7/365.2422),('month',1.6*12/365.2422,3.4*12/365.2422),('18/9 with C',(C-11-2/3)/(18*365.2422),(C+6.3)/(9*365.2422)),('93/62 exact',C*5/(93*365.2422),C*7/(62*365.2422))]:
        pr=x('轸',10)-t*rr; pk=x('牛',5)+t*kk
        print(mode,[round(p%C,4) for p in (pr,pk)],[round(wrap(p-x(*o)),4) for p,o in zip([pr,pk],obs)])
    for mm in months:
        qr,rr=divmod(solar-806,93); qk,rk=divmod(solar-806,62)
        print('index',mm,qr,rr+1,qk,rk+1,[(sgn,tuple(v+1 for v in divmod(rk*12+mm-1+sgn*qk,12))) for sgn in [-1,0,1]])
# Explicit source cells, not interpolated, T1308/2 L121/236/323/325/327/382/383
rows=[
(1113,'R','节/气',28,12,'奎',2,'奎',1.14),
(1113,'K','不修',59,12,'翼',17,'轸',9.44),
(1113,'K','后移',59,8,'翼',4,'轸',9.44),
(1113,'K','提前',60,4,'轸',12,'轸',9.44),
(1268,'R','节',91,7,'房',2,'房',1),
(1268,'R','气',91,6,'房',4,'房',1),
(1268,'K','节不修',29,7,'奎',12,'娄',10),
(1268,'K','气不修',29,6,'奎',9,'娄',10),
(1268,'K','节后移',28,12,'室',16,'娄',10),
(1268,'K','气后移',28,11,'室',12,'娄',10),
(1268,'K','节提前',30,2,'胃',6,'娄',10),
(1268,'K','气提前',30,1,'胃',3,'娄',10)]
for y,p,m,r,c,n,d,no,do in rows:
    print(y,p,m,r,c,n,d,round(wrap(x(n,d)-x(no,do)),4))
assert sum([17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10])==365
