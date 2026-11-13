#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J99: ancient lunar-period phase crossing and P.4071 competing day count
interpretations. Only frozen dates, integers and Gregorian sexagenary anchor.
E1 mathematical; source day rows are 2020 scholar's 1497 transcription and
Niu2016/Ge2025 shared P4071 ancient numerals, NOT new 1497/P4071 E3 read.
"""
import json
from fractions import Fraction
def jdn_jul(y,m,d):
    a=(14-m)//12
    Y=y+4800-a;M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083
def revjul(J):
    c=J+32082; d=(4*c+3)//1461
    e=c-(1461*d)//4; m=(5*e+2)//153
    return (d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)
def quadrant(phase):
    assert 0<=phase<248
    if phase<62:return ("疾初",phase)
    if phase<124:return ("疾末",124-phase)
    if phase<186:return ("遅初",phase-124)
    return ("遅末",248-phase)
def phase_after(n, start=50, step=9):
    return (start+step*n)%248

def run():
    first_jul=jdn_jul(1497,2,3) # 1497 old first month first day
    second_jul=jdn_jul(1497,3,4) # second month's first day
    assert second_jul-first_jul==29
    held_phase=phase_after(29)
    fail_phase=phase_after(30)
    assert held_phase==63 and quadrant(held_phase)==("疾末",61)
    assert fail_phase==72 and quadrant(fail_phase)==("疾末",52)
    assert quadrant(phase_after(1))==("疾初",59)
    birth=jdn_jul(930,10,3)
    assert birth==2061016
    num_recent=15873;num_aggregate=22073
    target_recent=revjul(birth+num_recent)
    target_aggregate=revjul(birth+num_aggregate)
    assert target_recent==(974,3,19)
    assert target_aggregate==(991,3,10)
    assert num_aggregate-num_recent==6200
    assert Fraction(225*248,9)==6200
    # Do not silently change Julian-lunar-calendar colophon year!
    true_colophon=jdn_jul(975,1,25)
    erroneous_colophon=jdn_jul(974,1,25)
    assert true_colophon==2077201
    assert true_colophon-birth==16185
    assert 16185-num_recent==312
    assert erroneous_colophon-birth==15820
    assert num_recent-15820==53
    approx_17yr=17*365.2422
    assert abs((approx_17yr-6200)-9.1174)<1e-8
    return {
        "status":"LOCAL_E1_PASS",
        "meio6_1497_old_month1_start_julian":"1497-02-03",
        "old_month2_start_julian":"1497-03-04",
        "elapsed_days_1st_to_2nd_lunation":29,
        "frozen_first_day_phase":50,"step_per_day":9,"phase_modulus":248,
        "29d_phase":held_phase,"29d_labeled":quadrant(held_phase),
        "30d_negative_control_phase":fail_phase,"30d_labeled":quadrant(fail_phase),
        "2020_author_transcribed_month2_day1":"疾末61",
        "first_two_weeks_used_for_training_avoid_claiming_fresh_blind_test":True,
        "930_birth_jdn":birth,
        "P4071_two_numbers":[num_aggregate,num_recent],
        "conditional_from_birth_15873_to":target_recent,
        "conditional_from_birth_22073_to":target_aggregate,
        "BnF_colophon_julian":"975-01-25",
        "BnF_colophon_jdn":true_colophon,
        "real_birth_to_colophon_days":true_colophon-birth,
        "real_birth_to_colophon_minus_15873":312,
        "Niu2016_974_typo_birth_to_date_days":15820,
        "Niu2016_974_typo_target_minus_date_days":53,
        "17mean_tropical_years_minus_6200_days":round(approx_17yr-6200,7),
        "two_numbers_difference":6200,
        "fraction_ancient_month_days":str(Fraction(248,9)),
        "225_cycles_exactly_6200":True,
        "Ge2025_had_already_proposed_225_anomalistic_months":True,
        "two_competing_semantics_not_resolved":True,
        "historical_transmission_E4_E5_not_proven":True,
    }

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
