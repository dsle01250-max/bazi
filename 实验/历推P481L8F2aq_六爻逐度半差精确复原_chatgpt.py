# P481L8F2aq: exact reconstruction of the lunar six-yao interpolation.
# Core executed in Python notebook; saved entry point not independently run.
from fractions import Fraction as F
import math, statistics, json

R=[187,171,147,115,75,27]
assert [187-12*n-4*n*n for n in range(6)]==R
# Four ordinary interior boundaries of small and old quadrants, plus reflection.
def internal(r,i):
    return F(r[i]+r[i+1],2)+F(abs((r[i]-r[i+1])-(r[i+1]-r[i+2])),4)
small=[internal(R,i) for i in range(4)]
old=[internal(R[::-1],i) for i in range(4)]
B=[2*R[0]-small[0],*small,old[0],2*R[-1]-old[0]]
assert B==[193,181,161,133,97,53,1]

def rates(b,shift=F(1,2)):
    return [F(b[i],15)+F(b[i+1]-b[i],225)*(k+shift)
            for i in range(6) for k in range(15)]
def accum(v):
    s=[F(0)]
    for x in v:s.append(s[-1]+x)
    return s
def edges(v):
    return [str(accum(v)[15*i]) for i in range(7)]
def sums(v):
    return [str(sum(v[i*15:(i+1)*15])) for i in range(6)]
v=rates(B);cum=accum(v)
assert sums(v)==list(map(str,R)) and cum[-1]==722
full=accum(v+[-x for x in v[::-1]]+[-x for x in v]+v[::-1])
assert [full[k] for k in [0,90,180,270,360]]==[0,722,0,-722,0]
assert all(full[k+180]==-full[k] for k in range(181))
rounding={}
for name,fn in [('floor',math.floor),('nearest',lambda x:math.floor(x+F(1,2))),('ceil',math.ceil)]:
    a=[fn(x) for x in v]
    rounding[name]=dict(edges=edges(a),sums=sums(a),max_error=str(max(abs(x-y) for x,y in zip(accum(a),cum))))
rc=[math.floor(x+F(1,2)) for x in cum]
rounding['cumulative_nearest']=dict(edges=[rc[i*15] for i in range(7)],max_error=str(max(abs(x-y) for x,y in zip(rc,cum))))
cross={}
for name,b5 in [('unsigned',F(63)),('signed',F(105,2)),('reflected',F(53))]:
    b=B[:];b[5]=b5;b[6]=54-b5
    a=rates(b)
    cross[name]=dict(B=list(map(str,b)),residuals=[str(sum(a[i*15:(i+1)*15])-R[i]) for i in range(6)],peak=str(sum(a)),min_rate=str(min(a)))
zero=[F(0)]*7
for i in range(5,-1,-1):zero[i]=2*R[i]-zero[i+1]
def shape(x):
    i=min(int(x//15),5);t=x-i*15
    return float(cum[i*15])+float(B[i])*t/15+float(B[i+1]-B[i])*t*t/450
Q=365+F(2153*300+299,8400*300)
amp=float(F(722,120)*360/Q)
grid=[i/100 for i in range(9001)]
ref=[5.145*math.sin(math.radians(x)) for x in grid]
def lin(x):
    i=min(int(x//15),5);return (float(cum[i*15])+R[i]*(x-15*i)/15)*5.145/722
shape_metrics={}
for name,pred in [('normalized',[5.145*shape(x)/722 for x in grid]),('native',[amp*shape(x)/722 for x in grid]),('linear',[lin(x) for x in grid])]:
    err=[abs(a-b) for a,b in zip(pred,ref)]
    shape_metrics[name]=dict(mae=statistics.mean(err),max=max(err))
out=dict(R=R,B=list(map(str,B)),midpoint_edges=edges(v),left_edges=edges(rates(B,F(0))),right_edges=edges(rates(B,F(1))),rounding=rounding,cross=cross,zero_peak=list(map(str,zero)),quarter_vertices=[str(full[k]) for k in [0,90,180,270,360]],peak_derivative_jump=str(F(2*B[-1],15)),native_amp=amp,shape_metrics=shape_metrics,one_degree_increments=list(map(str,v)),one_degree_accum=list(map(str,cum)))
print(json.dumps(out,ensure_ascii=False,indent=2))
