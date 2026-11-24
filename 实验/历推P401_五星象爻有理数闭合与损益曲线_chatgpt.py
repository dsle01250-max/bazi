"""P401: E1诊断；非古代正弦生成式，非历史星历外验。"""
from fractions import Fraction as F
from math import sin, pi, sqrt
ROWS = [
("木", (91,105,18,0), (15,73,46,32), [341,318,277,221,146,54]),
("火", (91,106,28,54), (15,73,54,73), [545,504,437,344,227,82]),
("土", (91,104,86,66), (15,73,31,11), [742,681,586,459,300,108]),
("金", (91,107,35,72), (15,73,72,60), [112,102,88,68,47,19]),
("水", (91,107,42,78), (15,73,73,77), [283,258,221,172,113,41]),
]
def q(d,r,s,m):
    return F(d)+(F(r)+F(s,100)+F(m,9600))/335
def main():
    count=0
    for name,Q,L,a in ROWS:
        Q,L=q(*Q),q(*L)
        count+=int(6*L==Q)
        x=[i/6 for i in range(7)]
        y=[sum(a[:i])/sum(a) for i in range(7)]
        errors=[sqrt(sum((v-f(t))**2 for t,v in zip(x,y))/7) for f in (lambda t:t,lambda t:2*t-t*t,lambda t:sin(pi*t/2))]
        assert errors[2]<errors[1]<errors[0]
        print(name, float(4*Q),float(24*L),float(6*L-Q),sum(a),errors)
    assert count==4
    assert sum(ROWS[2][3])==2876
if __name__=="__main__":
    main()
