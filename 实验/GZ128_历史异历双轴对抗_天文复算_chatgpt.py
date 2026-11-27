# GZ128 2026-11-28. Core executed independently in V8/Python.
# Fixed civil noon UTC+8, Julian JDN; modern geocentric apparent tropical Moshier.
# No reconstruction of actual ancient mansion boundaries or local time.
import statistics as st
import swisseph as swe
C=[2081237,2081267,2081296,2081326,2081355,2081385,2081415,2081444,2081473,2081503,2081532,2081562,2081591]
L=[2081237,2081266,2081296,2081326,2081355,2081384,2081414,2081444,2081473,2081503,2081532,2081561,2081591]
X="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"
Z=X.replace("牛","")
F="翼角氐心箕女室娄昴觜鬼星"
A=[11,14,16,18,24,23,25,26,0,3,6,8]
B=[11,14,16,18,21,23,25,26,0,3,6,8]
def lab(t,S,M=None):
    i=next(i for i in range(len(S)-1) if S[i]<=t<S[i+1])
    m,leap=M[i] if M else (i+1,False)
    return m,t-S[i]+1,leap
def fx(x,p=0):
    m,d,l=x
    if l and (p==1 or (p==2 and d>=16)):m=m%12+1
    return (X[(10+2*(m-1)+d-1)%28],Z[(Z.index(F[m-1])+d-15)%27],X[(A[m-1]+d-1)%28],X[(B[m-1]+d-1)%28],(1-m)%12,m)
def countdiff(vals):
    return [sum(a[i]!=b[i] for a,b in vals) for i in range(6)]
def N(j):
    i=(j+49)%60
    return (i%10//2+(i%12//2)%3)%5
def moon(j):return swe.calc_ut(j-8/24,swe.MOON,swe.FLG_MOSEPH)[0][0]
def sun(j):return swe.calc_ut(j-8/24,swe.SUN,swe.FLG_MOSEPH)[0][0]
def wrap(x):return (x+180)%360-180
def summarize(pairs):
    dx=[wrap(moon(b)-moon(a)) for a,b in pairs]
    ds=[wrap(sun(b)-sun(a)) for a,b in pairs]
    phase=[wrap(x-y) for x,y in zip(dx,ds)]
    return dict(n=len(pairs),shifts=sorted(set(b-a for a,b in pairs)),N_same=sum(N(a)==N(b) for a,b in pairs),same_g=sum((a-b)%60==0 for a,b in pairs),same_x=sum((a-b)%28==0 for a,b in pairs),same_w=sum((a-b)%7==0 for a,b in pairs),moon_range=[min(dx),st.median(dx),max(dx)],moon_mae=st.mean(map(abs,dx)),sun_range=[min(ds),st.median(ds),max(ds)],phase_range=[min(phase),st.median(phase),max(phase)],same_moon_equal30=sum(int(moon(a)//30)==int(moon(b)//30) for a,b in pairs))
if __name__=="__main__":
    print(swe.version)
    v=[(fx(lab(t,C)),fx(lab(t,L))) for t in range(C[0],C[-1])]
    assert countdiff(v)==[120,117,120,120,4,4]
    print("986",countdiff(v))
    s=[2081089,2081119,2081148]
    for p in range(3):
        v=[(fx(lab(t,s,[(9,False),(9,True)]),p),fx(lab(t,s,[(8,True),(9,False)]),p)) for t in range(s[0],s[-1])]
        assert countdiff(v)==[[30]*6,[29]*6,[29]*6][p]
        print("985",p,countdiff(v))
    pairs986=[(C[i]+d,L[i]+d) for i in range(12) if C[i]!=L[i] for d in range(min(C[i+1]-C[i],L[i+1]-L[i]))]
    pairs985=[(2081089+d,2081119+d) for d in range(29)]
    print(summarize(pairs986),summarize(pairs985))
    print("985 day1",moon(2081089),moon(2081119),sun(2081089),sun(2081119))
