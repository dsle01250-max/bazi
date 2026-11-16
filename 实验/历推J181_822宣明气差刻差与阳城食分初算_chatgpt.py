#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J181: conditional reconstruction of the 822-04-25 宣明 solar-eclipse algorithm.
No external dependencies for the arithmetic. Optional pyswisseph checks local geometry.
All source-table and locality approximations are explicitly exposed.
"""
from fractions import Fraction as F

U,A,M,R,N=8400,3068055,248057,91371,7070138
P=F(2285826512,10000); H=P/2; G=F(M)-P
FRONT=12*U+F(37541512,10000)
REAR=U+F(13371744,10000)
LEAP=(N%M)*R%M
X0=F(N*A-LEAP)%P
assert LEAP==160264 and X0==F(1276956384,10000)
assert FRONT+REAR==H and M-P==G

# Frozen J177 solar term intervals and solar朓朒 accumulation,统法=8400.
SOL=(0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,
     -449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0)
TERMS=((14,4235,5),(14,5235,5),(14,6235,5),(14,7235,5),
(15,35,5),(15,1235,5),(15,2435,5),(15,3635,5),
(15,4835,5),(15,5835,5),(15,6835,5),(15,7835,5),
(15,7835,5),(15,6835,5),(15,5835,5),(15,4835,5),
(15,3635,5),(15,2435,5),(15,1235,5),(15,35,5),
(14,7235,5),(14,6235,5),(14,5235,5),(14,4235,5))
INTERVALS=tuple(F(d)+(F(m)+F(s,8))/U for d,m,s in TERMS)
Y=F(A,U)
assert sum(INTERVALS,F(0))==Y

def solar_anomaly(k):
    """Frozen J177 quadratic interpolation of New Tang seasonal table."""
    t=(-F(LEAP,U)+k*F(M,U))%Y
    start=F(0)
    for i,d1 in enumerate(INTERVALS):
        if t<d1:
            d2=INTERVALS[(i+1)%24]
            dv1=F(SOL[i+1]-SOL[i])
            dv2=F(SOL[i+2]-SOL[i+1]) if i<23 else F(SOL[1]-SOL[0])
            return F(SOL[i])+t*dv1/d1+(dv1/d1-dv2/d2)*(d1-t)/(d1+d2)
        t-=d1
        start+=d1
    raise AssertionError

ANOM=F(23145819,100)/U
MM=F(M,U)
LUNAR0=(F(N*A-LEAP)%(ANOM*U))/U
ADV=(0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646)
RET=(0,820,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)

def lunar_anomaly(k):
    """J181 day-14 special case: 初损646 over 6529; exact source branch."""
    p=(LUNAR0+k*(MM-ANOM))%ANOM
    first=p<=ANOM/2
    t=p if first else p-ANOM/2
    i=int(t); table=ADV if first else RET
    if i<13:
        value=F(table[i])+(table[i+1]-table[i])*(t-i)
    elif i==13:
        value=F(646)-F(646)*(t-13)*U/6529
    else:
        raise ValueError((i,t))
    return value if first else -value

k=5 # 822-04-25 is the fifth朔 after 821-11-28
raw_x=(X0+k*G)%P
sun=solar_anomaly(k)
moon=lunar_anomaly(k)
moon_to_node=moon*F(202,2573)
adjusted_x=(raw_x+sun+moon_to_node)%P
halfphase=adjusted_x%H
assert halfphase>=FRONT
node_distance=H-halfphase #阴历交前
node_correction=node_distance*F(11,7303) # optional reading of 11/7303 parameter

# New Tang step 1: mean经朔小余 and solar/lunar朓朒.
mean_small=(5726+k*4457)%U
fixed_new_moon=F(mean_small)+sun+moon
assert mean_small==2811 and fixed_new_moon>U/2
末率=fixed_new_moon-F(U,2)

# Yangcheng reference table (New Tang L291-292): 谷雨19.75刻, 立夏18.74刻.
# J177 fixed mean solar-term phase: 822 Apr 25 is 0.575806... through 谷雨→立夏.
term_fraction=F(200896,348895)
night_half=(F(19)+F(75,84))+((F(18)+F(74,84))-(F(19)+F(75,84)))*term_fraction
daylight_100=100-(2*night_half+5) # New Tang L884
halfday_84=daylight_100*F(84,200) # convert half of 100-ke day to 84-ke system
time_difference=halfday_84/147 # New Tang L127
time_correction=2*末率*time_difference/84
eclipse_small=fixed_new_moon+time_correction
assert eclipse_small>U/2
eclipse_delta=(eclipse_small-F(U,2))/100 # 84-ke from 午正

# 气差: spring equinox initial day (Julian 822-03-16) to 04-25 = 40 days.
gas=F(26*40)
gas_fixed=gas*(1-eclipse_delta/halfday_84) # 朔日气差 minus linear noon-distance fraction
# 刻差 plateau at 94.50; winter-solstice-after, eclipse after noon, 阴历加.
ke_rate=F(945,10)
ke_fixed=ke_rate*eclipse_delta/84

D_without_11=node_distance+gas_fixed+ke_fixed
D_with_11=D_without_11+node_correction
def yin_magnitude(D):
    # Yin eclipse branch: subtract Yang eclipse limit, divide by Yin定法, then subtract from 15.
    return F(15)-(D-2640)/404
mag0=yin_magnitude(D_without_11)
mag1=yin_magnitude(D_with_11)

print("k",k)
print("mean_new_moon_small",mean_small)
print("solar_anomaly",float(sun))
print("lunar_anomaly",float(moon))
print("lunar_node_adjustment",float(moon_to_node))
print("raw_entry_days",float(raw_x/U))
print("adjusted_entry_days",float(adjusted_x/U))
print("halfphase_days",float(halfphase/U))
print("node_distance_units",float(node_distance))
print("node_11_over_7303_optional",float(node_correction))
print("定朔小余",float(fixed_new_moon))
print("阳城_night_half_100刻",float(night_half))
print("阳城_daylight_100刻",float(daylight_100))
print("阳城_halfday_84刻",float(halfday_84))
print("时差",float(time_difference))
print("食甚小余",float(eclipse_small))
print("食甚距午正_84刻",float(eclipse_delta))
print("气差",float(gas),"气差定数",float(gas_fixed))
print("刻差率",float(ke_rate),"刻差定数",float(ke_fixed))
print("去交定分_without_11",float(D_without_11))
print("去交定分_with_11",float(D_with_11))
print("食分_without_11",float(mag0),"of15",float(mag0/15))
print("食分_with_11",float(mag1),"of15",float(mag1/15))

# Stable expected values; linear interpolation of Yangcheng day-length table is provisional.
assert abs(float(node_distance)-2256.3026613191)<1e-8
assert abs(float(fixed_new_moon)-4458.4589937542)<1e-7
assert abs(float(mag1/15)-0.9094604758)<1e-8

try:
    import swisseph as swe
except ImportError:
    print("Optional modern local-geometry check skipped: install pyswisseph.")
else:
    swe.set_delta_t_userdef(2760.5/86400)
    start=swe.julday(822,4,22,0,swe.JUL_CAL)
    geo=(112.9,34.8,0.4) # approximate Yangcheng, not an asserted historical longitude
    flag,tret,attr=swe.sol_eclipse_when_loc(start,geo,swe.FLG_MOSEPH)
    max_local=swe.revjul(tret[0],swe.JUL_CAL)
    lmt=max_local[3]+geo[0]/15
    print("Moshier_Yangcheng_local_max_Julian",max_local)
    print("Moshier_Yangcheng_local_mean_time_hours",lmt)
    print("Moshier_Yangcheng_diameter_magnitude",attr[0])
    print("Moshier_Yangcheng_obscured_area_fraction",attr[2])
    print("Moshier_Yangcheng_sun_altitude_deg",attr[5])
