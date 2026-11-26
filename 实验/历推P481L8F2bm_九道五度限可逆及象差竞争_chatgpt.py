# F2bm — exact Fraction core executed in Python; assembled CLI not separately run.
from fractions import Fraction as F
import json
r=list(range(12,3,-1)); a=[F(0)]
for k in r:a.append(a[-1]+F(5*k,240))
Z=F(920446199,2520000); Jdeg=F(5093,14); D=F(817,864); old=F(51059,27000)
def nodes(q):
    g=q-90
    pts=[(F(0),F(0))]
    for i,k in enumerate(r,1):pts.append((F(5*i),a[i]))
    if g>0:pts.append((45+g,a[-1]))
    for i,k in enumerate(r[::-1],1):pts.append((45+g+5*i,a[-1]-sum(F(5*n,240) for n in r[::-1][:i])))
    return pts
def piece(x,pts):
    for (l,u),(h,v) in zip(pts,pts[1:]):
        if l<=x<=h:return u+(v-u)*(x-l)/(h-l)
    raise ValueError(x)
def inv(x,pts):return piece(x,[(y,z) for z,y in pts])
tests=[]
for q in [F(90),Z/4,Jdeg/4,90+D]:
    n=nodes(q)
    for k in [F(0),F(1),F(2),F(-1),F(-2)]:
        mapped=[(x,x+k*y) for x,y in n]
        slopes=[(b[1]-a[1])/(b[0]-a[0]) for a,b in zip(mapped,mapped[1:])]
        assert min(slopes)>0
        ts=sorted(set([x for x,y in n]+[(a[0]+b[0])/2 for a,b in zip(n,n[1:])]))
        assert all(inv(piece(t,mapped),mapped)==t for t in ts)
        tests.append([str(q),str(k),len(ts),str(min(slopes)),str(max(slopes)),str(max(abs(k*y) for x,y in n))])
def fold(t,widths):
    pos=t%sum(widths);i=0
    while pos>=widths[i]:pos-=widths[i];i+=1
    v=90*pos/widths[i]
    return v if i%2==0 else 90-v
layouts={"equal":[Jdeg/4]*4,"4D":[90+D]*4,"small2D":[90+2*D,F(90)]*2,"smallD":[90+D,F(90)]*2,"old_small":[90+old,F(90)]*2}
def normwidth(w):return [x*Jdeg/sum(w) for x in w]
wn={k:normwidth(v) for k,v in layouts.items()}
def bounds(w):return [sum(w[:i]) for i in range(5)]
points=sorted(set(x for w in wn.values() for x in bounds(w)))
layout_result={k:dict(total=str(sum(layouts[k])),residual=str(sum(layouts[k])-Jdeg),normalized_peak=str(w[0]),max_fold_diff=str(max(abs(fold(t,w)-fold(t,wn["equal"])) for t in points))) for k,w in wn.items()}
literal=[F(n%36,18) for n in range(72)]
near=[F(min(n%36,36-n%36),18) for n in range(72)]
print(json.dumps(dict(r=r,acc=list(map(str,a)),inverse_tests=tests,n=sum(x[2] for x in tests),layout_result=layout_result,seasonal=[str(max(literal)),str(max(near)),str(max(abs(x-y)*F(3,2) for x,y in zip(literal,near)))],remainder_units=["1/10","1/12","1/20"]),indent=2))
