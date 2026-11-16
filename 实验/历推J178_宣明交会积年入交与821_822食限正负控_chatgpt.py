#!/usr/bin/env python3
# coding: utf-8
"""J178: exact Xuanming eclipse-entry test, no Shoushi epoch, no free node phase.

Inputs from Xin Tang Shu 30A and Goryeosa 50 (Xuanming chapter 6).
Table maximum correction yields a conditional robust geometric first gate.
A YES gate is not proof of local eclipse visibility or official prediction.
"""
from fractions import Fraction as F

U=8400
A=3068055
M=248057
R=91371
N=7070138
P=F(2285826512,10000)
H=P/2
REAR=F(U)+F(13371744,10000)
FRONT=12*U+F(37541512,10000)
FRONT_KORYO=12*U+F(45541512,10000)
FRONT_KORYO_ANNOT=12*U+F(37541744,10000)
G=2*U+F(26743488,10000)
WANG=14*U+F(64285000,10000)
DELTA_MAX=F(1526)+F(3218)*F(202,2573)

assert P==F(2285826512,10000)
assert F(M)-P==G
assert F(M)/2==WANG
assert FRONT+REAR==H
assert FRONT_KORYO+REAR-H==800
assert FRONT_KORYO_ANNOT+REAR-H==F(232,10000)

leap=(N%M)*R%M
assert leap==160264
PHASE0=F(N*A-leap)%P
assert PHASE0==F(1276956384,10000)

def raw_phase(month_offset,year=N):
    leap_year=(year%M)*R%M
    return (F(year*A-leap_year)%P + month_offset*G)%P

def gate(x,front=FRONT):
    reduced=x%H
    return reduced<=REAR or reduced>=front

cases={
  -1:(F(1082212896,10000),True,"821-10-29 partial solar eclipse in NASA global catalog"),
   0:(F(1276956384,10000),False,"821-11-28 no global solar eclipse"),
   5:(F(2250673824,10000),True,"822-04-25 total solar eclipse in NASA global catalog"),
}
for k,(expected,expected_gate,description) in cases.items():
    phase=raw_phase(k)
    assert phase==expected, (k,phase,expected)
    assert gate(phase)==expected_gate
    assert gate(phase,FRONT_KORYO)==expected_gate
    reduced=phase%H
    if reduced>=FRONT:
        nearest_margin=reduced-FRONT
    elif reduced<=REAR:
        nearest_margin=REAR-reduced
    else:
        nearest_margin=min(reduced-REAR,FRONT-reduced)
    assert nearest_margin>DELTA_MAX, (k,nearest_margin,DELTA_MAX)
    assert min(reduced,H-reduced)>DELTA_MAX # no half-boundary switch
    print(k,description,
          "raw_entry_days",float(phase/U),
          "half_reduced_days",float(reduced/U),
          "gate",expected_gate,
          "nearest_margin_units",float(nearest_margin),
          "margin_after_max_correction_units",float(nearest_margin-DELTA_MAX))
assert DELTA_MAX==F(4576434,2573)

# Previously frozen J177 solar and J174/176 lunar values; historical
# branch interpretation remains conditional.
solar821=F(-57448540875,100000000)
r=F(327401,100)
moon_simple=F(2162)+F(471)*r/U
through=F(404)
diff=F(134)
first_rate=through+(diff*(U-r)/U+diff)/2
q=first_rate*r/U
r2=r+q/2
second_rate=through+diff*(U-r2)/U
moon_long=F(2162)+q+q*second_rate/U
for name,moon in (("ordinary_simple",moon_simple),
                  ("long_textual_candidate",moon_long)):
    z=(PHASE0+solar821+moon*F(202,2573))%P
    assert not gate(z)
    assert z>H
    print("821",name,"corrected_entry_days",float(z/U),
          "relative_to_behind_node_days",float((z-H)/U),
          "above_rear_gate_days",float((z-H-REAR)/U))

# 1018 previously studied month; not independent blind test.
n1018=N+(1018-822)
phase1018=raw_phase(12,n1018)
assert abs(float(phase1018/U)-2.6211744761904763)<1e-12
solar1018=F(-96685834049256,10**11)
LUNAR_PERIOD=F(23145819,100)
leap1018=(n1018%M)*R%M
lunar_phase=((F(n1018*A-leap1018)%LUNAR_PERIOD+
              12*(F(M)-LUNAR_PERIOD))%LUNAR_PERIOD)/U
elapsed=lunar_phase-LUNAR_PERIOD/(2*U)
assert 8<elapsed<9
x=elapsed-8
lunar1018=(F(3106)+x*(3*F(-225)-F(-366))/2
           -x*x*(F(-225)-F(-366))/2)
phase1018_corrected=(phase1018+solar1018-lunar1018*F(202,2573))%P
assert not gate(phase1018_corrected)
print("1018_k12", "mean_entry_days",float(phase1018/U),
      "corrected_entry_days",float(phase1018_corrected/U),
      "first_gate",gate(phase1018_corrected))
print("Evidence level: E1/E2 post-hoc 821/822 NASA control, E3 blind not claimed")
print("OPEN: original Goryeosa manuscript collation, local eclipse visibility, official eclipse-report calculus, remote CI")
