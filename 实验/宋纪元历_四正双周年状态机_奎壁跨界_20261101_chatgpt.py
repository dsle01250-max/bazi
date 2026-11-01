"""历法推理34测试。"""
from fractions import Fraction as F
import song34_core_chatgpt as c
for y in (1100,1104,1105,1106,1107,1200):assert c.err(y,c.P,c.Q)==0
assert c.sol(1105,4)==c.winter(1106)
assert c.winter(1105)-c.winter(1106)==c.s
for j,name in enumerate('冬至 春分 夏至 秋分 次冬至'.split()):
    x=c.sol(1105,j);h=c.host(x)
    assert h[0]=='斗 奎 井 轸 斗'.split()[j]
    print(name,round(float(x),12),h[0],round(float(h[1]),12))
a,b=c.host(c.sol(1105,1)),c.host(c.sol(1106,1))
assert a[0]=='奎' and 0<a[1]<F('.01')
assert b[0]=='壁' and 0<b[2]<F('.01')
assert c.sol(1105,1)-c.sol(1106,1)==c.s
print('春分奎/壁距界',float(a[1]),float(b[2]))
checks=((c.P,c.Q,F(0)),(c.pp,c.Q,c.P-c.pp),
        (c.P,c.qp,4*(c.qp-c.Q)),
        (c.pp,c.qp,c.P-c.pp+4*(c.qp-c.Q)),(c.P,c.P/4,c.s))
for p,q,want in checks:
    assert c.err(1105,p,q)==want
    print('四正残差',format(float(want),'.12f'))
try:c.host((c.P+c.pp)/2)
except ValueError:pass
else:raise AssertionError('精度缺口未检出')
print('PASS 6年闭合+奎壁跨界+5种对照')
