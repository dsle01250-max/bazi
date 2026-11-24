from fractions import Fraction as F
from math import sqrt
S,U=489428,1340
a=[[773,721,630,500,331,123],[1237,1143,991,781,513,187],[1684,1544,1330,1042,680,244],[255,231,198,156,105,45],[643,585,501,391,255,93]]
b=[[341,318,277,221,146,54],[545,504,437,344,227,82],[742,681,586,459,300,108],[112,102,88,68,47,19],[283,258,221,172,113,41]]
d=[1488,3257,987,4972,5085]
Q=[(91,105,18,0),(91,106,28,54),(91,104,86,66),(91,107,35,72),(91,107,42,78)]
L=[(15,73,46,32),(15,73,54,73),(15,73,31,11),(15,73,72,60),(15,73,73,77)]
def q(v):
    n,r,s,m=v
    return n+(F(r)+F(s,100)+F(m,9600))/335
T=[(S+F(x,100))/U for x in d]
assert all(4*q(v)==t for v,t in zip(Q,T))
assert sum(24*q(v)==t for v,t in zip(L,T))==4
assert 24*q((15,73,36,32))==T[0]
k=F(335,760)
err=[y-k*x for ar,br in zip(a,b) for x,y in zip(ar,br)]
assert all(abs(x)<1 for x in err)
def nearest(x): return int(x+F(1,2))
assert sum(nearest(k*x)==y for ar,br in zip(a,b) for x,y in zip(ar,br))==22
assert sum(nearest(k*sum(ar[:j]))==sum(br[:j]) for ar,br in zip(a,b) for j in range(1,7))==29
print("rate RMSE",sqrt(sum(float(e*e) for e in err)/30))
N=269978
R=F(104508883,100)
W=(N*S//U)*U
P=(R-W%R)/U
O=(N*F(3257,100)%F(48944270,100))/U
print("conditional",P,O,P-O,(P-O)%T[1])
print("peak days",float(F(4852*127,30*760)),float(F(2139*127,30*335)))
