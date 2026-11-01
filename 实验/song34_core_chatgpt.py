"""宋史79双周年与赤道宿界；历史古度，非现代360度。"""
from fractions import Fraction as F
M,T,S,D,N=213018017,2662626,7937,7290,28613466
P,Q,s=F(M,80*D),F(T,4*D),F(S,80*D)
pp,qp=F('365.2572'),F('91.3109')
ns='斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕'
ws=list(map(F,'25 7.25 11.25 9.2572 15.5 17 8.75 16.5 12 15 11.25 17.25 .5 10.5 33.25 2.5 13.75 6.75 17.25 18.75 17 12 9.25 16 5.75 6.25 19.25 10.5'.split()))
assert M-80*T==S and P-4*Q==s and sum(ws)==pp

def winter(y,p=P):return (F('50.5')+F(M-((N+y-1105)*S)%M,80*D))%p
def sol(y,j,p=P,q=Q):return (winter(y,p)+j*q)%p
def host(x):
    z=x%P
    for n,w in zip(ns,ws):
        if z<w:return n,z,w-z
        z-=w
    raise ValueError('公布宿宽与精密周天之间的精度缺口')
def err(y,p,q):
    a,b=winter(y+1,p),sol(y,4,p,q)
    return ((b-a+p/2)%p)-p/2
