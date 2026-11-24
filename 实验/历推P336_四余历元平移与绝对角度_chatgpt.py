# ChatGPT-Web P336, compiled from core calculations actually run; this saved script not separately executed
import swisseph as s
A=[12565224,23841092,16808602,50775818]
B=[81949623,12204659,53336217,19369001]
T=[102271792,32319684,67934432,67934432]
Y=3652425
assert [(a+103*Y)%t for a,t in zip(A,T)]==B
for n in [102,104]:
    assert [(a+n*Y)%t-b for a,t,b in zip(A,T,B)]==[(n-103)*Y]*4
C=365.2575
R=[28,8.848492,18.59910776,18.59910776]
J=2188925.56-116.4/360
for n,phase in [(0,A),(103,B)]:
    jd=J+n*Y/10000
    sun,node,apo=[s.calc_ut(jd,p,s.FLG_MOSEPH)[0][0] for p in [s.SUN,s.MEAN_NODE,s.MEAN_APOG]]
    x=[(sgn*a/10000/r)%C for a,r,sgn in zip(phase,R,[1,1,-1,-1])]
    for anchor in [9.221738727896,9.221738727896-n*.015]:
        lam=[(270+(u-anchor)*360/C)%360 for u in x]
        err=[(a-b+180)%360-180 for a,b in zip(lam[1:],[apo,(node+180)%360,node])]
        print(n,jd,anchor,sun,node,apo,x,lam,err)
print(C/.03571429,10227.1792-C/.03571429)
