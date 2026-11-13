#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J115 - frozen P100 Xuanming 1287 March source quick-lunar and
published quadratic Qingming solar diagnostic.
Historical-source strata (1281 promulgation vs later reform) cannot
be tested by arithmetic and are in the companion evidence ledger.

Source: Goryeosa 50 "求朔弦望入曆朓朒定數" simplified method.
Qingming daily rates -6.125355 / -0.363372 derive from modern
Mitsuru Soma's Japanese published table, NOT verified Tang/Goryeo
original daily rounding. Day-index uses MEAN qi; this is not exact
clerkly 定氣 / 53 fine lunar / 暮明小餘, and thus no E3 proof.
Dependencies: committed J114; standard-library fractions only.
"""
import importlib.util
from fractions import Fraction as F
from pathlib import Path
import json
P=Path(__file__).resolve().parent/"历推J114_宣明近点月百秒母周差闭合与三月负控_chatgpt.py"
spec=importlib.util.spec_from_file_location("j114_xuanming",str(P))
j=importlib.util.module_from_spec(spec)
spec.loader.exec_module(j)

def run():
    prior=j.run()
    assert prior["test"]=="J114_SOURCE_CLOSURE_AND_SEVEN_HISTORIC_CASES_PASS"
    year,k,den=1287,5,100
    a=j.model(year,k,den)
    assert a["date"]==(1287,4,14) and a["ganzhi"]=="辛卯"
    n=j.ORIGIN_822+year-822
    winter=j.W0+(year-1287)*j.Y
    runraw=((n%248057)*91371)%248057
    mean=winter-F(runraw,j.T)+k*j.M
    p=F(27)+(F(4658)+F(19,den))/j.T
    phase=((F(n*3068055-runraw)%(p*j.T))/j.T+k*(j.M-p))%p
    assert phase>p/2
    retreat=phase-p/2
    assert retreat//1 == 11  # 12th day after perigee
    x=retreat-11
    # Goryeosa 50 source: 退 十二日 朓積2014 損628;
    # simplistic "入曆餘乘損益率" matches linear interpolation EXACTLY.
    moon=-(F(2014)-F(628)*x)/j.T
    q=((mean-winter)%j.Y)/(j.Y/24)
    assert q//1==7  # Qingming solar term
    linear_solar=j.intr(j.SUN,q)/j.T
    old=mean+moon+linear_solar
    assert old//1==j.jdn(1287,4,14)
    assert abs(float(old%1)-a["fraction"])<1e-12
    assert abs(float(moon)-a["lunar_days"])<1e-12
    # Modern Japanese daily-table reconstruction; values in ancient
    # time-divisions/8400, NOT rates independently seen on an 822 scroll.
    duration=(q-7)*j.Y/24
    rate0=F(-6125355,10**6)
    accel=F(-363372,10**6)
    quadratic_solar=(F(1481)+rate0*duration
       +accel*duration*(duration-1)/2)/j.T
    improved=mean+moon+quadratic_solar
    # Compare two nuisance estimates, without claiming historical proof.
    # J114's table-based leak sensitivity gets D~.024326;
    # daily 定衰、昏明、early manuscripts remain OPEN.
    apr=F(j.jdn(1287,4,14))+(old%1)
    t7=winter+j.Y*7/24;t8=winter+j.Y*8/24
    qpos=(apr-t7)/(t8-t7)
    assert 0<qpos<1
    leak=F(2210,100)+(F(1975,100)-F(2210,100))*qpos
    D=(F(2242,100)-leak)/100
    T_K=F(3,4)-D/3
    T_T=F(3,4)-D/5
    assert improved//1 == j.jdn(1287,4,14)
    assert old%1 < improved%1 < T_K < T_T
    shift=(quadratic_solar-linear_solar)*1440
    gap=(T_K-(improved%1))*1440
    assert F(1)<shift<F(103,100)
    assert F(15)<gap<F(16)
    # No static code here proves actual 1287 civil month, which may
    # involve Yuan Shoushi promulgation (1281), Xuanming eclipse usage,
    # or another local calendar protocol.
    return {
      "test":"J115_FROZEN_MARCH_SIMPLE_SOURCE_AND_SOLAR_QUADRATIC_PASS",
      "source_status":"Goryeosa 50 simplified lunar source operation exactly matches J114 linear interpolation at this phase",
      "date_model":"1287-04-14 (Julian); historical Goryeosa March 壬辰 Apr15 remains not reproduced",
      "lunar_sector":"退/脁; 12th day; 朓積2014 and 損628",
      "phase_days":float(phase),"retreat_day_fraction":float(x),
      "mean_new_moon_fraction":float(mean%1),"lunar_correction_days":float(moon),
      "solar_linear_days":float(linear_solar),
      "solar_daily_quadratic_days":float(quadratic_solar),
      "solar_quadratic_minus_linear_minutes":float(shift),
      "new_raw_new_moon_fraction":float(improved%1),
      "interpolated_leak_D":float(D),
      "goryeo_advance_threshold":float(T_K),
      "tang_advance_threshold":float(T_T),
      "minutes_below_goryeo_threshold":float(gap),
      "historical_program_completed":False,
      "original_53_fine_method":"NOT_IMPLEMENTED",
      "daily_leak_corrected":"NOT_IMPLEMENTED",
      "Goryeo_1281_Shoushi_delivery":"documentary evidence separate from arithmetic",
      "eclipse_prediction_1287_applied_algorithm":"UNDECIDED",
      "modern_Soma_pdf_screenshot":"FAILED_404; electronic extracted text and 2019 open-access paper only",
      "E3_early_facsimile":"NOT_VERIFIED","remote_CI":"NOT_RUN"
    }
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
