import datetime as dt, collections as co, math
import swisseph as swe
from scipy.optimize import brentq
starts=[(2025,1,29,1),(2025,2,28,2),(2025,3,29,3),(2025,4,28,4),(2025,5,27,5),(2025,6,25,6),(2025,7,25,6),(2025,8,23,7),(2025,9,22,8),(2025,10,21,9),(2025,11,20,10),(2025,12,20,11),(2026,1,19,12),(2026,2,17,1),(2026,3,19,2)]
starts=[(dt.date(y,m,d),l) for y,m,d,l in starts]
def sun(t): return swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
def jd(date,h=0): return swe.julday(date.year,date.month,date.day,h)-8/24
C=co.defaultdict(co.Counter)
direct=co.defaultdict(co.Counter)
boundary=[]
n=0
for j,((a,l),(b,_)) in enumerate(zip(starts,starts[1:])):
    e=5 if j<13 else 6
    for i in range((b-a).days):
        for h in range(12):
            t=jd(a+dt.timedelta(days=i),2*h); s=int(sun(t)//30); J=(10-s)%12; mY=1+int((sun(t)-300)%360//30)
            assert (1-mY)%12==J
            for k,l0 in [('same',l),('next',l+(j==6)),('half',l+(j==6 and i>=15)),('physical',j+1 if j<13 else 1)]:
                # fixed natal M=0, D=e+2, L=D+l-1
                L=(e+1+l0)%12
                if j<13:
                    C[k][(L+J)%12]+=1;direct[k][(L-J)%12]+=1
            if j<13:
                n+=1
    if j:
        t=jd(a)
        v=[(10-int(sun(t+sign/86400)//30))%12 for sign in [-1,1]]
        boundary.append((str(a),l,v))
print(swe.version,'days',(starts[13][0]-starts[0][0]).days,'n',n,'C',dict(C),'direct',dict(direct),'boundaries',boundary)
print("counts",[(k,sum(v.values()),v.most_common(3),direct[k][0]) for k,v in C.items()])
begin=jd(starts[0][0]);end=jd(starts[13][0]);roots=[]
t=begin;prev=int(sun(t)//30)
while t<end:
    nxt=min(t+1,end);new=int(sun(nxt)//30)
    if new!=prev:
        target=new*30
        root=brentq(lambda x:(sun(x)-target+180)%360-180,t,nxt,xtol=1e-9)
        y,m,d,h=swe.revjul(root+8/24)
        date=dt.date(y,m,d)
        j=max(j for j,(a,l) in enumerate(starts) if a<=date)
        a,l=starts[j]
        roots.append((target,str(date),h,l,(date-a).days+1,j,(10-prev)%12,(10-new)%12))
    t=nxt;prev=new
print(roots)
assert all(((4-m-h)%12)==((3+(1-m)-h)%12) for m in range(1,13) for h in range(12))
def bureau(y,m):
    s=(2*y+2+(m-2)%12)%10
    q=next(q for q in range(60) if q%10==s and q%12==m)
    return {'金':4,'火':6,'木':3,'水':2,'土':5}["金火木水土"[((4*((q%30)//2))%15)//3]]
stats=co.Counter()
for q in range(60):
    y,e=q%10,q%12
    for sex in (0,1):
        sign=1 if (y%2)==sex else -1
        sig=1 if sex==0 else -1
        S=[10,7,4,1][e%4]
        for M in range(12):
            k=bureau(y,M)
            for age in range(k,k+120):
                j=(age-k)//10
                a=(M+sign*j)%12;b=(M+sign*(j+1))%12
                stats["n"]+=1;stats["bigdiff"]+=a!=b
                sl=(S+sig*(age-1))%12;ta=(e+age-1)%12
                stats["small_ta_{}".format(sex)]+=sl==ta
                stats["small_n_{}".format(sex)]+=1
                assert (sl-sig*ta)%12==(S-sig*e)%12
        for k in range(2,7):
            for j in range(12):
                stats["life_n"]+=1
                stats["life_diff"]+=(sig*j)%12!=(sign*j)%12
print(stats)
for policy in ["same","next","half","physical"]:
    l=[v for a,v in starts[:14]]
    if policy=="next":l[6]=7
    if policy=="physical":l=list(range(1,14))+[1]
    vals=[((5 if i<13 else 6)+1+x)%12 for i,x in enumerate(l)]
    print(policy,co.Counter((b-a)%12 for a,b in zip(vals,vals[1:])),(vals[-1]-vals[-2])%12)
