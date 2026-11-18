#!/usr/bin/env python3
"""P60: Jupiter stage conservation and structural comparison.
Stdlib only. This does NOT reconstruct absolute Jupiter longitude.
"""
from decimal import Decimal as D

P=D("398.8861")
F=D("17")
R=D("46.94105")
TT_DIRECT_DEG=D("17.76")
TT_FU_DEG=D("4")
TT_RETRO_DEG=D("4.91855")

SH_P=D("398.88")
SH_F=D("16.86")
SH_DIRECT_DAYS=D(28)*4
SH_DIRECT_DEG=sum(map(D,("6.11","5.51","4.31","1.91")))
SH_L=D("24")
SH_R=D("46.58")
SH_FU_DEG=D("3.86")
SH_RETRO_DEG=D("4.88125")

def conservation():
    sl=P/D(2)-F-R
    assert sl==D("135.50200")
    assert D(213)>sl
    # Literal transplant of Shoushi 112+24 must be rejected.
    transplanted=D(2)*(F+D(112)+D(24)+R)
    assert transplanted==D("399.88210")
    assert transplanted-P==D("0.99600")
    # Merely possible solutions, not textual emendations.
    assert D(113)+D("22.502")==sl
    assert D(112)+D("23.502")==sl
    return sl,transplanted

def structural_control():
    assert SH_DIRECT_DAYS==D(112)
    assert SH_DIRECT_DEG==D("17.84")
    assert TT_DIRECT_DEG-SH_DIRECT_DEG==D("-0.08")
    assert P-SH_P==D("0.0061")
    assert F-SH_F==D("0.14")
    assert TT_FU_DEG-SH_FU_DEG==D("0.14")
    assert R-SH_R==D("0.36105")
    assert TT_RETRO_DEG-SH_RETRO_DEG==D("0.03730")
    return True

if __name__=="__main__":
    sl,t=conservation()
    structural_control()
    print("ALL_ASSERTIONS_PASS")
    print("TT required S+L =",sl)
    print("literal Shoushi 112+24 transplant =",t,"excess",t-P)
    print("Shoushi direct block =",SH_DIRECT_DAYS,"days",SH_DIRECT_DEG,"deg")
    print("TT direct degree minus Shoushi =",TT_DIRECT_DEG-SH_DIRECT_DEG)
    print("NO_ABSOLUTE_JUPITER_LONGITUDE")
