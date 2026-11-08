from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec=35

def stages(d):
    d=F(d)
    s=d*d
    P=F(656)-s/F(70400)
    q=s/F(24900)
    floorN=231-q.numerator//q.denominator
    nearN=231-(2*q.numerator+q.denominator)//(2*q.denominator)
    two=231-((s/F(100)).numerator//(s/F(100)).denominator)//249
    return P,F(231)-q,F(floorN),F(nearN),F(two)
for i in range(2401):
    P,N,floorN,nearN,two=stages(i)
    assert floorN>=0 and nearN>=0 and floorN==two
    assert F(0)<=floorN/P<=1 and F(0)<=nearN/P<=1
for d in (F(23957,10),F(23958,10),F(23983,10),F(23984,10)):
    print('fractional d:', float(d),'floor',int(stages(d)[2]),'nearest',int(stages(d)[3]))
assert stages(F(23957,10))[2]==stages(F(23957,10))[3]==1
assert stages(F(23958,10))[2]==1 and stages(F(23958,10))[3]==0
assert stages(F(23983,10))[2]==1 and stages(F(23983,10))[3]==0
assert stages(F(23984,10))[2]==stages(F(23984,10))[3]==0
P=stages(2396)[0]
K=F(300)/P
secs=2*K*F(86400,7290)
assert 12<secs<13
print('precise d boundaries', (Decimal(230.5)*Decimal(24900)).sqrt(), (Decimal(231)*Decimal(24900)).sqrt())
print('synthetic U=300; K',float(K),'old units, two-sided delta modern seconds',float(secs))
print('ALL TESTS PASS')
