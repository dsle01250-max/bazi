import math,json,bisect
from math import sin,cos,tan,asin,atan2,radians,degrees
EQ=[278,299,323,323,299,278]*2
G=[0,224,480,785,1126,1468,1800,2132,2474,2815,3120,3376,3600]
K=[0,228,487,793,1133,1472,1800,2128,2467,2807,3113,3372,3600]
def durations(shadow):
    a,b,c=[round(shadow*x) for x in (10,8,10/3)]
    return [x+y for x,y in zip(EQ,[-a,-b,-c,c,b,a,a,b,c,-c,-b,-a])]
def cum(d):return [sum(d[:i]) for i in range(13)]
def forward(l,d):
    i=int((l%360)//30);return sum(d[:i])+d[i]*(l%30)/30
def inverse(t,d):
    t=t%3600;c=cum(d);i=bisect.bisect_right(c,t)-1;return i*30+30*(t-c[i])/d[i]
def exact(l,phi):
    l=radians(l);e=radians(24);p=radians(phi)
    a=atan2(cos(e)*sin(l),cos(l));delta=asin(sin(e)*sin(l));return (degrees(a-asin(tan(p)*tan(delta)))%360)*10
def einv(t,phi):
    t=t%3600;a=0;b=360
    for _ in range(48):
        m=(a+b)/2
        if exact(m,phi)<t:a=m
        else:b=m
    return (a+b)/2
def diff(a,b):return (a-b+180)%360-180
def sign(l):return int((l%360)//30)+1
R=lambda x:round(x,6)
# First Gujarat interval fixes shadow 5.4; independent of all other intervals only conditionally.
# Karanakesari scholarly reconstruction gives shadow 5, not an independently observed input.
tables={}
for name,obs,h in [('Gujarat',G,5.4),('Karanakesari',K,5)]:
    d=durations(h); pred=cum(d); tables[name]={'shadow':h,'durations':d,'boundary_errors_vi':[a-b for a,b in zip(pred,obs)],'interior_hits':sum(a==b for a,b in zip(pred[1:-1],obs[1:-1]))}
# Same declared historical sidereal solar values, common ayana and elapsed rotation;
# phi=0, Poona, inferred Gujarat latitude, 40 deg synthetic latitude.
# No modern ephemeris or independent historical clock input.
ayan=(1816-444)/60
anchors=[149.4525,163+10/60+7/3600] # second corrected below: 5s 13d
anchors[1]=150+13+10/60+7/3600
rows=[]
for phi in [0,18.52,math.degrees(math.atan(5.4/12)),40]:
    d=durations(12*tan(radians(phi)))
    for s in anchors:
        l=(s+ayan)%360;data=[]
        for t in range(0,3600,10):
            x=(inverse(forward(l,d)+t,d)-ayan)%360;y=(einv(exact(l,phi)+t,phi)-ayan)%360;u=(s+t/10)%360
            data.append((t,x,y,u))
        mismatch=lambda j,k:sum(sign(v[j])!=sign(v[k]) for v in data)
        error=lambda j,k:R(max(abs(diff(v[j],v[k])) for v in data))
        rows.append({'phi':R(phi),'sun':R(s),'shortest_longest_vi':[min(d),max(d)],'n':len(data),'native_exact_sign_diff':mismatch(1,2),'uniform_exact_sign_diff':mismatch(3,2),'fixed_sun_exact_sign_diff':sum(sign(s)!=sign(v[2]) for v in data),'native_exact_max_deg':error(1,2),'uniform_exact_max_deg':error(3,2),'native_roundtrip_max_deg':R(max(abs(diff(inverse(forward(i/2,d),d),i/2)) for i in range(720))),'half_turn':{'native':R(diff(data[180][1],s+180)),'exact':R(diff(data[180][2],s+180))},'at_0_6_12_18_sidereal_hours':[[v[0],*[R(z) for z in v[1:]]] for v in data[::90]]})
print(json.dumps({'tables':tables,'ayan':ayan,'rows':rows},ensure_ascii=False,separators=(',',':')))
