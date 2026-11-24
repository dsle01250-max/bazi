from fractions import Fraction as F
ROWS=[
("木",[773,721,630,500,331,123],[773,1494,2124,2624,2955,3078]),
("火",[1237,1143,991,781,513,187],[1237,2380,3371,4152,4665,4852]),
("土",[1684,1544,1330,1042,680,244],[1684,3228,4558,5600,6280,6524]),
("金",[255,231,198,156,105,45],[255,486,684,840,945,990]),
("水",[643,585,501,391,255,93],[643,1228,1729,2120,2375,2468])]
H=F(137,9)
for name,r,acc in ROWS:
    a,b,c=r[0],r[0]-r[1],2*r[1]-r[0]-r[2]
    assert [a-b*i-c*i*(i-1)//2 for i in range(6)]==r
    assert [a*n-b*n*(n-1)//2-c*n*(n-1)*(n-2)//6 for n in range(1,7)]==acc
    B=[F(0)]*7
    for i in range(1,5):
        B[i]=F(r[i-1]+r[i],2)+F(c,4)
    B[0]=2*r[0]-B[1]
    B[5]=2*r[4]-B[4] # research candidate, not independently historical
    B[6]=2*r[5]-B[5]
    assert [(B[i]+B[i+1])/2 for i in range(6)]==r
    s=F(r[4]+r[5],2)+F(abs(2*r[5]-(r[4]-r[5])),4)
    u=F(r[4]+r[5],2)+F(abs(r[4]-r[5]),4)
    print(name,a,b,c,B, (B[4]+s)/2-r[4], (B[4]+u)/2-r[4])
    if name=="火":
        x=F(15,2)/H
        delta=B[2]*x+(B[3]-B[2])*x*x/2-r[2]*x
        print("conditional minutes",float(delta*F(127,30*760)*1440))
