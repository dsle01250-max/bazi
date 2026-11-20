#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P134 B01: typed *candidate* date/mean-solar-time/branch interface.

Not a Chinese-era calendar converter or a full historical ephemeris.
Julian/Gregorian JDN references: USNO https://aa.usno.navy.mil/data/JulianDate
Apparent-minus-mean convention: USNO https://aa.usno.navy.mil/faq/eqtime
All example dates, coordinates and EOT values are synthetic controls.
"""
from decimal import Decimal, ROUND_FLOOR
import json
import unittest

BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
DAY_SECONDS = Decimal(86400)

class UnresolvedHistoricalInput(ValueError):
    pass

def leap(year, calendar):
    if calendar not in ('julian', 'gregorian'):
        raise UnresolvedHistoricalInput('CALENDAR_TYPE_UNRESOLVED')
    if not isinstance(year, int) or year < 1:
        raise ValueError('CE years only; no silent astronomical year zero')
    return year % 4 == 0 if calendar == 'julian' else (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0))

def jdn(year, month, day, calendar):
    leap(year, calendar)
    if not isinstance(month, int) or not 1 <= month <= 12:
        raise ValueError('bad month')
    lengths = (31, 29 if leap(year, calendar) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    if not isinstance(day, int) or not 1 <= day <= lengths[month-1]:
        raise ValueError('bad day')
    a = (14 - month)//12
    y = year + 4800 - a
    m = month + 12*a - 3
    if calendar == 'gregorian':
        return day + (153*m+2)//5 + 365*y + y//4 - y//100 + y//400 - 32045
    return day + (153*m+2)//5 + 365*y + y//4 - 32083

def second_of_day(hour, minute, second=0):
    if not isinstance(hour, int) or not isinstance(minute, int) or not isinstance(second, int):
        raise ValueError('integer clock digits required')
    if not 0 <= hour < 24 or not 0 <= minute < 60 or not 0 <= second < 60:
        raise ValueError('clock out of range')
    return Decimal(hour*3600+minute*60+second)

def shift_clock(start_jdn, seconds, shift_seconds):
    total = Decimal(seconds) + Decimal(shift_seconds)
    delta = int((total/DAY_SECONDS).to_integral_value(rounding=ROUND_FLOOR))
    now = total - Decimal(delta)*DAY_SECONDS
    assert Decimal(0) <= now < DAY_SECONDS
    return {'calendar_jdn':start_jdn+delta, 'local_seconds':now, 'day_offset':delta}

def mean_solar_from_reference(year, month, day, hour, minute, second,
                              calendar, observer_longitude_east, reference_longitude_east=None,
                              clock_basis=None):
    """Reference-local-mean to observer-local-mean. Never infer a time zone.

    clock_basis: observer_local_mean or reference_local_mean.
    East longitude is positive; 1 degree = 240 mean-solar seconds.
    """
    jd = jdn(year, month, day, calendar)
    s = second_of_day(hour, minute, second)
    try:
        lon = Decimal(str(observer_longitude_east))
    except Exception as exc:
        raise ValueError('bad longitude') from exc
    if not -180 <= lon <= 180:
        raise ValueError('longitude out of range')
    if clock_basis == 'observer_local_mean':
        if reference_longitude_east is not None:
            raise ValueError('reference longitude is irrelevant to observer-local input')
        shift = Decimal(0)
    elif clock_basis == 'reference_local_mean':
        if reference_longitude_east is None:
            raise UnresolvedHistoricalInput('REFERENCE_MERIDIAN_UNRESOLVED')
        ref = Decimal(str(reference_longitude_east))
        if not -180 <= ref <= 180:
            raise ValueError('bad reference meridian')
        shift = (lon-ref)*Decimal(240)
    else:
        raise UnresolvedHistoricalInput('CLOCK_BASIS_UNRESOLVED')
    out = shift_clock(jd, s, shift)
    out.update({'basis':'observer_local_mean', 'calendar':calendar,
                'reference_meridian_east':str(reference_longitude_east) if reference_longitude_east is not None else None,
                'observer_longitude_east':str(lon), 'mean_solar_shift_seconds':str(shift)})
    return out

def apparent_from_mean(mean_solar_clock, equation_of_time_minutes=None):
    """Sign convention: apparent solar time minus mean solar time, supplied externally."""
    if equation_of_time_minutes is None:
        raise UnresolvedHistoricalInput('EQUATION_OF_TIME_UNRESOLVED')
    eot = Decimal(str(equation_of_time_minutes))
    if not -30 <= eot <= 30:
        raise ValueError('EOT must be explicitly supplied and plausibly bounded')
    out = shift_clock(mean_solar_clock['calendar_jdn'],
                      mean_solar_clock['local_seconds'],eot*Decimal(60))
    out.update({'basis':'observer_local_apparent', 'equation_of_time_apparent_minus_mean_minutes':str(eot)})
    return out

def branch_and_day(clock, day_policy, hour_scheme='uniform_double_hour', sunrise_local_seconds=None):
    """Clock must already be local mean or local apparent as selected by source."""
    if clock.get('basis') not in ('observer_local_mean','observer_local_apparent'):
        raise UnresolvedHistoricalInput('LOCAL_CLOCK_NOT_ESTABLISHED')
    if hour_scheme != 'uniform_double_hour':
        raise UnresolvedHistoricalInput('NONUNIFORM_HOUR_SCHEME_NEEDS_SOLAR_EVENTS')
    secs = clock['local_seconds']
    if not Decimal(0) <= secs < DAY_SECONDS:
        raise ValueError('invalid local clock')
    branch_idx = int(((secs + Decimal(3600)) % DAY_SECONDS)//Decimal(7200))
    calday = clock['calendar_jdn']
    if day_policy == 'zi_start_23':
        label_day = calday + (1 if secs >= 23*3600 else 0)
    elif day_policy == 'midnight_00':
        label_day = calday
    elif day_policy == 'sunrise':
        if sunrise_local_seconds is None:
            raise UnresolvedHistoricalInput('SUNRISE_EVENT_UNRESOLVED')
        sunrise = Decimal(str(sunrise_local_seconds))
        if not 0 <= sunrise < DAY_SECONDS:
            raise ValueError('sunrise invalid')
        label_day = calday - (1 if secs < sunrise else 0)
    else:
        raise UnresolvedHistoricalInput('DAY_BOUNDARY_POLICY_UNRESOLVED')
    return {'hour_branch':BRANCHES[branch_idx], 'branch_index':branch_idx,
            'calendar_jdn':calday,'day_pillar_label_jdn':label_day,
            'day_boundary_policy':day_policy,'clock_basis':clock['basis']}

def summary():
    # Purely synthetic input: an already-given reference local mean solar clock
    p=mean_solar_from_reference(1700,1,1,0,5,0,'julian','116.4','120', 'reference_local_mean')
    return {'case':'synthetic 1700-01-01 Julian at reference 120E 00:05 -> observer 116.4E',
            'observer_clock_seconds':str(p['local_seconds']),'crossed_to_prior_local_date':p['day_offset']==-1,
            'branch':branch_and_day(p,'midnight_00')['hour_branch'],
            'midnight_day_label':branch_and_day(p,'midnight_00')['day_pillar_label_jdn'],
            'zi_start_day_label':branch_and_day(p,'zi_start_23')['day_pillar_label_jdn'],
            'eot_without_ephemeris':'UNRESOLVED',
            'chinese_lunisolar_intercalation':'NOT_IMPLEMENTED',
            'historical_time_zone':'NOT_ASSUMED',
            'UT1_TT_delta_T':'NOT_IMPLEMENTED',
            'P114_P117_P120_frozen':True,
            'real_birth_and_solar_degree_E3':0,'remote_CI':'NOT_RUN'}

class TestB01(unittest.TestCase):
    def test01(self):self.assertEqual(jdn(2000,1,1,'gregorian'),2451545)
    def test02(self):self.assertEqual(jdn(1970,1,1,'gregorian'),2440588)
    def test03(self):self.assertEqual(jdn(1582,10,4,'julian'),2299160)
    def test04(self):self.assertEqual(jdn(1582,10,15,'gregorian'),2299161)
    def test05(self):self.assertEqual(jdn(1582,10,15,'gregorian')-jdn(1582,10,4,'julian'),1)
    def test06(self):self.assertTrue(leap(1600,'gregorian'))
    def test07(self):self.assertFalse(leap(1700,'gregorian'))
    def test08(self):self.assertTrue(leap(1700,'julian'))
    def test09(self):self.assertRaises(ValueError,jdn,1700,2,29,'gregorian')
    def test10(self):self.assertIsInstance(jdn(1700,2,29,'julian'),int)
    def test11(self):self.assertRaises(ValueError,jdn,1700,13,1,'julian')
    def test12(self):self.assertRaises(ValueError,jdn,1700,4,31,'julian')
    def test13(self):self.assertRaises(UnresolvedHistoricalInput,jdn,1700,1,1,'unspecified')
    def test14(self):self.assertRaises(ValueError,jdn,0,1,1,'julian')
    def test15(self):self.assertEqual(second_of_day(23,59,59),Decimal(86399))
    def test16(self):self.assertRaises(ValueError,second_of_day,24,0)
    def test17(self):self.assertRaises(ValueError,second_of_day,12,60)
    def test18(self):self.assertEqual(shift_clock(100,Decimal(60),Decimal(-120))['day_offset'],-1)
    def test19(self):self.assertEqual(shift_clock(100,Decimal(60),Decimal(-120))['local_seconds'],Decimal(86340))
    def test20(self):self.assertEqual(shift_clock(100,Decimal(86340),Decimal(120))['day_offset'],1)
    def test21(self):self.assertEqual(shift_clock(100,Decimal(86340),Decimal(120))['local_seconds'],Decimal(60))
    def test22(self):self.assertEqual(mean_solar_from_reference(1700,1,1,0,5,0,'julian','116.4','120','reference_local_mean')['mean_solar_shift_seconds'],'-864.0')
    def test23(self):self.assertEqual(mean_solar_from_reference(1700,1,1,0,5,0,'julian','116.4','120','reference_local_mean')['local_seconds'],Decimal(85836))
    def test24(self):self.assertEqual(mean_solar_from_reference(1700,1,1,0,5,0,'julian','116.4','120','reference_local_mean')['day_offset'],-1)
    def test25(self):self.assertRaises(UnresolvedHistoricalInput,mean_solar_from_reference,1700,1,1,0,0,0,'julian',116.4)
    def test26(self):self.assertRaises(UnresolvedHistoricalInput,mean_solar_from_reference,1700,1,1,0,0,0,'julian',116.4,None,'reference_local_mean')
    def test27(self):self.assertRaises(ValueError,mean_solar_from_reference,1700,1,1,0,0,0,'julian',188,None,'observer_local_mean')
    def test28(self):self.assertRaises(ValueError,mean_solar_from_reference,1700,1,1,0,0,0,'julian',116,120,'observer_local_mean')
    def test29(self):self.assertEqual(branch_and_day({'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(23*3600)},'zi_start_23')['hour_branch'],'子')
    def test30(self):self.assertEqual(branch_and_day({'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(0)},'midnight_00')['hour_branch'],'子')
    def test31(self):self.assertEqual(branch_and_day({'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(3600)},'midnight_00')['hour_branch'],'丑')
    def test32(self):self.assertEqual(branch_and_day({'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(21*3600)},'midnight_00')['hour_branch'],'亥')
    def test33(self):self.assertEqual(branch_and_day({'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(22*3600+59*60)},'midnight_00')['hour_branch'],'亥')
    def test34(self):self.assertEqual(branch_and_day({'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(23*3600)},'zi_start_23')['day_pillar_label_jdn'],11)
    def test35(self):self.assertEqual(branch_and_day({'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(23*3600)},'midnight_00')['day_pillar_label_jdn'],10)
    def test36(self):self.assertRaises(UnresolvedHistoricalInput,branch_and_day,{'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(22000)},'sunrise')
    def test37(self):self.assertEqual(branch_and_day({'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(5*3600)},'sunrise',sunrise_local_seconds=21600)['day_pillar_label_jdn'],9)
    def test38(self):self.assertRaises(UnresolvedHistoricalInput,branch_and_day,{'basis':'observer_local_mean','calendar_jdn':10,'local_seconds':Decimal(10000)},'midnight_00','unequal')
    def test39(self):self.assertRaises(UnresolvedHistoricalInput,apparent_from_mean,{'calendar_jdn':1,'local_seconds':Decimal(0),'basis':'observer_local_mean'})
    def test40(self):self.assertEqual(apparent_from_mean({'calendar_jdn':1,'local_seconds':Decimal(0),'basis':'observer_local_mean'},-7)['local_seconds'],Decimal(86400-420))
    def test41(self):self.assertEqual(apparent_from_mean({'calendar_jdn':1,'local_seconds':Decimal(0),'basis':'observer_local_mean'},-7)['day_offset'],-1)
    def test42(self):self.assertRaises(UnresolvedHistoricalInput,branch_and_day,{'calendar_jdn':10,'local_seconds':Decimal(0),'basis':'UTC'},'midnight_00')
    def test43(self):self.assertEqual(summary()['branch'],'子')
    def test44(self):self.assertTrue(summary()['crossed_to_prior_local_date'])
    def test45(self):self.assertEqual(summary()['zi_start_day_label']-summary()['midnight_day_label'],1)
    def test46(self):self.assertEqual(summary()['real_birth_and_solar_degree_E3'],0)
    def test47(self):self.assertEqual(summary()['remote_CI'],'NOT_RUN')

if __name__=='__main__':
    print(json.dumps(summary(),ensure_ascii=False,indent=2))
    unittest.main(verbosity=2)
