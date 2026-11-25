"""P427: Surya Siddhanta I.29-58 mean motion, apsis and node.
Burgess 1860 uncorrected constants; no bija. Modern Moshier only scores sign.
The mean-node diagnostic is NOT the completed II.43-57 latitude algorithm.
"""
from fractions import Fraction as F
import numpy as np
import swisseph as swe
B=1577917828
Y=F(B,4320000)
K=1955880000
offset=K*Y
A=1811945
assert offset==714402296627==714404108572-A
R={"Sun":4320000,"Moon":57753336,"Mars":2296832,"Mercury":17937060,"Jupiter":364220,"Venus":7022376,"Saturn":146568,"Moon apsis":488203,"Moon node":-232238}
aps={"Sun":387,"Mars":204,"Mercury":368,"Jupiter":900,"Venus":535,"Saturn":39}
nodes={"Mars":-214,"Mercury":-488,"Jupiter":-174,"Venus":-903,"Saturn":-662}
def angle(d,r,den=B):return (360*d*r/den)%360
target={"Sun":(8,17,48,7),"Moon":(11,15,23,24),"Mars":(5,24,17,36),"Mercury":(4,15,13,8),"Jupiter":(2,26,0,7),"Venus":(10,21,8,59),"Saturn":(3,20,11,12),"Moon apsis":(10,9,42,26),"Moon node":(9,24,26,4)}
pp={"Mars":swe.MARS,"Mercury":swe.MERCURY,"Jupiter":swe.JUPITER,"Venus":swe.VENUS,"Saturn":swe.SATURN}
china={"Mars":F(237100386,304000),"Mercury":F(35227972,304000),"Jupiter":F(121257906,304000),"Venus":F(177503012,304000),"Saturn":F(114939998,304000)}
wins=[(724,762),(763,779),(780,799),(800,819)]
def main():
    print(swe.version,Y,offset)
    lm=R["Moon"]-R["Sun"];sm=12*R["Sun"]
    assert (lm,sm,lm-sm,30*lm,30*lm-B,B+R["Sun"])==(53433336,51840000,1593336,1603000080,25082252,1582237828)
    for p,(s,d,m,sec) in target.items():
        x=angle(offset+A,R[p]);diff=x*3600-(s*108000+d*3600+m*60+sec)
        print("1860",p,float(x),float(diff))
        assert abs(diff)<F(11,10)
    for p in aps:
        print("apsis and node",p,angle(offset,aps[p],1000*B),angle(offset,nodes.get(p,0),1000*B),float(angle(offset+A,aps[p],1000*B)),float(angle(offset+A,nodes.get(p,0),1000*B)))
    print("Kali lunar",angle(offset,R["Moon apsis"]),angle(offset,R["Moon node"]))
    # Printed rounded illustration of II.56-57: the fourth longitude
    # correction cancels for outer planets; the third apsis correction
    # can be applied oppositely to the inner planet node.
    jnode=79+F(40,60);jbody=91+F(6,60);q=3+F(5,60)
    assert jbody-jnode==jbody+q-(jnode+q)==F(343,30)
    mnode=20+F(41,60);mbody=136+F(57,60);q=-2-F(2,60)
    assert mbody+q-mnode==mbody-(mnode-q)==F(3427,30)
    jdref=swe.julday(1860,1,1,0,swe.GREG_CAL)-(5*3600+3*60+8)/86400
    jdK=jdref-A
    print("conditional epoch",jdK,swe.revjul(jdK,swe.JUL_CAL))
    res={}
    for lo,hi in wins:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        for p,sp in pp.items():
            d=[F(j-jdK)+offset for j in grid]
            body=np.array([float(angle(x,R[p])) for x in d])
            sun=np.array([float(angle(x,R["Sun"])) for x in d])
            node=np.array([float(angle(x,nodes[p],1000*B)) for x in d])
            ap=np.array([float(angle(x,aps[p],1000*B)) for x in d])
            sign=lambda a:np.sign(np.sin(np.deg2rad(a)))
            truth=np.array([np.sign(swe.calc_ut(j,sp,swe.FLG_MOSEPH)[0][1]) for j in grid])
            s=[sign(body-node),sign(sun-node),sign(body-ap)]
            res[lo,p]=(len(grid),*[int(sum(v==truth)) for v in s],int(sum(truth>0)))
    for p in pp:
        P=F(B,abs(R[p]-R["Sun"]))
        print(p,"period",float(P),"difference D",float(P-china[p]),"body period",float(F(B,R[p])))
        print([res[lo,p] for lo,hi in wins],np.sum([res[lo,p] for lo,hi in wins],axis=0))
if __name__=="__main__":main()
