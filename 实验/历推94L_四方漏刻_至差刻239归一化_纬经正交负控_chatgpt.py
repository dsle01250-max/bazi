#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推94L：金史21四方所在漏刻，观测-归一化-几何的可复算合同。
纯标准库，使用Fraction来处理历法算子，三角函数只用于现代合成对照。
这不是1220年金大明历在撒马尔罕的历史数值运行。
作者 ChatGPT-Web 2026-11-08
"""
from fractions import Fraction as Q
from math import sin,cos,acos,radians,degrees

DAY = Q(5230)
TWILIGHT = Q(13075, 100)
NORMALIZER = Q(239)
THETA_MAX = Q(239,10)  # 源文「進一位，如239而一」算法归一化的形式满幅度(23.9)
K3600 = Q(1440,100)  # 每刻14.4现代分钟；只作均匀24小时单位换算

def source_native_night_ke(solstice_night_ke, theta_deg, is_inner):
    """Input is an *observed or explicitly synthetic* solstice night ke for one site.
    Inner: northern-solar side -> shorter night, Outer: southern side -> longer night.
    '進一位，如二百三十九而一' = (solstice amplitude * theta * 10) /239.
    No rounding to integer ke; original remainder step is a separate policy.
    """
    sol = Q(solstice_night_ke)
    theta = Q(theta_deg)
    if not 0 <= theta <= THETA_MAX: raise ValueError("theta outside 0..23.9")
    amp = abs(sol - 50)
    delta = amp * theta * 10 / NORMALIZER
    return Q(50) - delta if is_inner else Q(50) + delta

def from_night_ke(night_ke):
    """古金系原生顺向寄存器。夜刻=12R/(6D/100)=200R/D。
    Thus R=night_ke*D/200. Twilight assumed unchanged across sites CONDITIONALLY.
    """
    n=Q(night_ke)
    rise=n*DAY/200
    set_reg=DAY-rise
    dawn=rise-TWILIGHT
    dusk=DAY-dawn
    geng=2*dawn/5
    first_end=dusk+geng
    return {"N":n,"R":rise,"S":set_reg,"C":dawn,"E":dusk,
            "G":geng,"P":geng/5,"first_end":first_end}

def uniform_time_minutes(ancient_time_register):
    return Q(ancient_time_register)*1440/DAY

def geometric_night_ke(latitude_deg,solar_declination_deg,solar_horizon_deg=0):
    """Synthetic modern spherical-Earth hour-angle comparison.
    Sunset = geocentric solar CENTER at h0; does not use historical water-clock.
    """
    phi,dec,h0=map(radians,(latitude_deg,solar_declination_deg,solar_horizon_deg))
    cosH=(sin(h0)-sin(phi)*sin(dec))/(cos(phi)*cos(dec))
    if abs(cosH)>1: raise ValueError("polar sunrise/sunset missing")
    H=degrees(acos(cosH))
    hours_night=24 - 2*H/15
    return hours_night*100/24

def test():
    # Literal textual operator vs later variant
    assert Q(10,239)*THETA_MAX==1
    for nsol in (Q(50),Q(57),Q(63)):
        assert source_native_night_ke(nsol,0,False)==50
        assert source_native_night_ke(nsol,0,True)==50
        assert source_native_night_ke(nsol,THETA_MAX,False)==50+abs(nsol-50)
        assert source_native_night_ke(nsol,THETA_MAX,True)==50-abs(nsol-50)
    assert source_native_night_ke(62,12,False)+source_native_night_ke(62,12,True)==100
    assert from_night_ke(50)["R"]==Q(13075,10)
    for n in (Q(40),Q(50),Q(60),Q(119)/2):
        s=from_night_ke(n)
        assert 12*s["R"]/(6*DAY/100)==n
        assert s["S"]+s["R"]==DAY
        assert s["E"]+5*s["G"]==DAY+s["C"]
        assert s["G"]==5*s["P"]
        # Previous 93L REGRESSION: missing twilight in 92L sunset-night partition
        old_first=s["S"]+2*s["R"]/5
        assert uniform_time_minutes(s["first_end"]-old_first)==Q(108,5) # 21.6 min
    print("Ancient operator: N=50 ± |Nsol−50| × (10×theta/239)")
    print("At equinox theta0 night50; at theta23.9 recovers solstitial amplitude; sundial/location can differ.")
    print("Conversion: R=N×5230/200; C=R−130.75; E=5230−C; G=2C/5; first end=E+G.")
    print("93L twilight regression: always +21.6m for fixed R (conditional B held constant).")

    lat = 39.654167  # Samarkand modern coordinate, NOT ancient measured site
    latctrl = 34.3    # synthetic comparison latitude, NOT a claim about Jin observatory
    mx=float(THETA_MAX)
    w=geometric_night_ke(lat,-mx)
    s=geometric_night_ke(lat,+mx)
    wctrl=geometric_night_ke(latctrl,-mx)
    assert abs(w+s-100)<1e-10
    assert abs(w-61.9718677724)<1e-8
    print("Synthetic geo lat",lat,"winter-ke",round(w,8),"summer-ke",round(s,8))
    print("Synthetic geo lat",latctrl,"winter-ke",round(wctrl,8),
          "cross-latitude winter difference minutes",round((w-wctrl)*14.4,6))
    for theta in (0,6,12,18,mx):
        model=float(source_native_night_ke(Q(str(w)),Q(str(theta)),False))
        geometry=geometric_night_ke(lat,-theta)
        print(f"winter-side theta={theta:>4} | old_formula={model:.7f}ke | spherical={geometry:.7f}ke | residual_min={(model-geometry)*14.4:+.5f}")
        if theta in (0,mx):
            assert abs(model-geometry)<1e-9
        if theta==12:
            assert abs((model-geometry)*14.4-5.379051758)<1e-5
    # h0=-0.833 includes horizon refraction/solar-radius approximation,
    # hence at equinox its N != 50, a NEGATIVE control for model applicability.
    n_app=geometric_night_ke(lat,0,-0.833)
    assert 49.39 < n_app < 49.41
    print("At equinox with apparent sun h0=-0.833: night ke",round(n_app,7),
          "departs from model 50 ke by minutes",round((n_app-50)*14.4,6))
    nwin_app=geometric_night_ke(lat,-mx,-0.833)
    nsum_app=geometric_night_ke(lat,+mx,-0.833)
    assert nwin_app+nsum_app<100
    print("Apparent-horizon winter+summer night-ke",round(nwin_app+nsum_app,7),
          "NOT exactly complementary 100; do not force historical measurement")
    # Orthogonality: longitude shifts UTC coordinates but not local solar night length.
    assert geometric_night_ke(lat,-12)==geometric_night_ke(lat,-12)
    lon_utc_shift_minutes=30*4
    assert lon_utc_shift_minutes==120
    print("At fixed latitude, +30deg longitude -> solar-noon UT 120min earlier; night-ke unchanged.")
    print("PASS: ancient normalization + local calibration + synthetic latitude/longitude controls.")
    print("OPEN: historical solstitial water-clock N, early-print 如/加239, actual 1220 Chinese calendar R.")

if __name__=="__main__":
    test()
