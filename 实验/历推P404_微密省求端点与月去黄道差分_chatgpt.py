"""P404 conditional diagnostics, NOT a verified historical micro-interpolation."""
from fractions import Fraction as F
H=F(137,9)
ROWS=[
("木",[773,721,630,500,331,123],F(350,281)),
("火",[1237,1143,991,781,513,187],F(127,30)),
("土",[1684,1544,1330,1042,680,244],F(12,11)),
("金",[255,231,198,156,105,45],F(1594,209)),
("水",[643,585,501,391,255,93],F(286,287))]
def boundaries(r):
    c=2*r[1]-r[0]-r[2]
    B=[F(0)]*7
    for i in range(1,5):
        B[i]=F(r[i-1]+r[i],2)+F(c,4)
    B[0]=2*r[0]-B[1]
    B[5]=2*r[4]-B[4] # conditional P403 conservation, not independent historical rule
    B[6]=2*r[5]-B[5]
    assert [(B[i]+B[i+1])/2 for i in range(6)]==r
    return B
def main():
    for name,r,k in ROWS:
        B=boundaries(r)
        D=max(abs(B[i+1]-B[i])/H**2 for i in range(6))
        conv=k*86400/760
        errors=[]
        for n in range(761):
            f=F(n,760) # endpoint n=760 is a limit test, not a valid remainder
            g=-D*(f*f-f)/2
            loss=D*(f*f-f)/2
            literal_g=D*(f*f-f)/2
            literal_l=D*f*f/2
            errors.append((abs(g),abs(g-literal_g),abs(loss-literal_l)))
        assert [max(x[i] for x in errors) for i in range(3)]==[D/8,D/4,D/2]
        print(name,[float(max(x[i] for x in errors)*conv) for i in range(3)])
    lunar=[187,171,147,115,75,27]
    assert [187-16*i-4*i*(i-1) for i in range(6)]==lunar
    acc=[sum(lunar[:i]) for i in range(1,7)]
    assert [divmod(x,120) for x in acc]==[(1,67),(2,118),(4,25),(5,20),(5,95),(6,2)]
    B=boundaries(lunar)
    assert B==[193,181,161,133,97,53,1]
    print("lunar",acc,B)
if __name__=="__main__":
    main()
