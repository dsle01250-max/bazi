#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P135 B01: source-anchored Ming lunar day -> Gregorian/JDN -> sexagesimal day.

This is a *single attested month anchor* adapter, not a reconstruction of
Ming Da-tong-li new-moon astronomy or a generic Chinese leap-month engine.

Historical supporting witness: https://ytliu0.github.io/ChineseCalendar/table_period_chinese.html?period=ming
Historical year: https://www.dpm.org.cn/court/lineage/226265.html
JDN and 49 constant: https://lhttjdr.github.io/calendar/docs/calendar/dates
Modern independent sexagesimal reference: GB/T 33661-2017, 1949-10-01 甲子.
"""
from dataclasses import dataclass
import json
import unittest

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'

class UnresolvedInput(ValueError):
    pass


def jdn(year, month, day, calendar):
    if calendar not in ('gregorian', 'julian'):
        raise UnresolvedInput('WESTERN_CALENDAR_NOT_SPECIFIED')
    if not all(isinstance(x, int) and not isinstance(x, bool) for x in (year,month,day)):
        raise ValueError('YEAR_MONTH_DAY_INTEGERS_REQUIRED')
    if year < 1 or not 1 <= month <= 12:
        raise ValueError('CE_YEAR_OR_MONTH_INVALID')
    is_leap = (year % 4 == 0) if calendar == 'julian' else (year%4 == 0 and (year%100 != 0 or year%400 == 0))
    month_days = (31,29 if is_leap else 28,31,30,31,30,31,31,30,31,30,31)
    if not 1 <= day <= month_days[month-1]:
        raise ValueError('DAY_INVALID')
    a=(14-month)//12; y=year+4800-a; m=month+12*a-3
    if calendar=='gregorian':
        return day+(153*m+2)//5+365*y+y//4-y//100+y//400-32045
    return day+(153*m+2)//5+365*y+y//4-32083


def sexagesimal_day(jdn_label):
    if not isinstance(jdn_label,int) or isinstance(jdn_label,bool):
        raise ValueError('JDN_INTEGRAL_DAY_REQUIRED')
    k=(jdn_label+49)%60
    return STEMS[k%10]+BRANCHES[k%12]


@dataclass(frozen=True)
class AnchoredLunarMonth:
    native_year: str
    month_number: int
    intercalary: bool
    first_day_jdn: int
    western_calendar: str
    western_first_day: tuple
    source_id: str
    witness_grade: str
    length_days: int | None = None

    def validate(self):
        if not self.native_year or not self.source_id:
            raise UnresolvedInput('ERA_OR_SOURCE_UNRESOLVED')
        if not isinstance(self.month_number,int) or not 1<=self.month_number<=12:
            raise ValueError('MONTH_NAME_INVALID')
        if not isinstance(self.intercalary,bool):
            raise UnresolvedInput('LEAP_FLAG_UNRESOLVED')
        if self.witness_grade not in ('secondary_tabulation','original_ink_checked'):
            raise ValueError('WITNESS_GRADE_UNRESOLVED')
        if self.length_days not in (None,29,30):
            raise ValueError('LUNAR_MONTH_LENGTH_INVALID')
        if self.first_day_jdn != jdn(*self.western_first_day,self.western_calendar):
            raise ValueError('ANCHOR_JDN_MISMATCH')

    def convert(self, native_year, month_number, intercalary, lunar_day):
        self.validate()
        if not isinstance(intercalary,bool):
            raise UnresolvedInput('LEAP_FLAG_UNRESOLVED')
        if native_year!=self.native_year or month_number!=self.month_number or intercalary!=self.intercalary:
            raise UnresolvedInput('NO_SOURCE_ANCHOR_FOR_LUNAR_MONTH')
        if not isinstance(lunar_day,int) or isinstance(lunar_day,bool) or not 1<=lunar_day<=30:
            raise ValueError('LUNAR_DAY_INVALID')
        if self.length_days is None and lunar_day==30:
            raise UnresolvedInput('MONTH_LENGTH_NOT_ESTABLISHED_FOR_DAY_30')
        if self.length_days is not None and lunar_day>self.length_days:
            raise ValueError('LUNAR_DAY_EXCEEDS_MONTH_LENGTH')
        out_jdn=self.first_day_jdn+lunar_day-1
        return {'native_year':native_year,'lunar_month':month_number,'leap_month':intercalary,
                'lunar_day':lunar_day,'jdn':out_jdn,'day_ganzhi':sexagesimal_day(out_jdn),
                'witness_grade':self.witness_grade,'source_id':self.source_id,
                'hist_day_boundary':'date_label_only_no_birth_hour_given',
                'real_natal_birth_chart_verified':False}


MING_1583_FIRST_MONTH=AnchoredLunarMonth(
    native_year='明神宗萬曆十一年癸未', month_number=1, intercalary=False,
    first_day_jdn=2299262, western_calendar='gregorian',
    western_first_day=(1583,1,24),source_id='LIU_YT_MING_1583_NEW_YEAR_0124',
    witness_grade='secondary_tabulation',length_days=None)


def candidate_birth_day_label(calendar_day_jdn, seconds_after_local_midnight, day_boundary):
    if not isinstance(seconds_after_local_midnight,int) or not 0<=seconds_after_local_midnight<86400:
        raise ValueError('LOCAL_SECONDS_REQUIRED')
    if day_boundary=='midnight_00':
        return calendar_day_jdn
    if day_boundary=='zi_start_23':
        return calendar_day_jdn + int(seconds_after_local_midnight>=23*3600)
    raise UnresolvedInput('DAY_BOUNDARY_POLICY_UNRESOLVED')


def report():
    src=MING_1583_FIRST_MONTH
    lunar=src.convert('明神宗萬曆十一年癸未',1,False,14)
    return {'source_anchor_gregorian':'1583-01-24','source_anchor_jdn':src.first_day_jdn,
            'example_native_date':'萬曆十一年癸未正月十四',
            'example_gregorian':'1583-02-06','example_jdn':lunar['jdn'],
            'example_ganzhi':lunar['day_ganzhi'],'western_calendar':'gregorian',
            'calendar_source_grade':'secondary_tabulation',
            'historical_real_birth_chart_E3':0,
            'historical_chart_solar_position_not_verified':True,
            'sexagenary_reference_1949_10_01':sexagesimal_day(jdn(1949,10,1,'gregorian')),
            'day_boundary_variation_at_23_30':[
                sexagesimal_day(candidate_birth_day_label(lunar['jdn'],84600,'midnight_00')),
                sexagesimal_day(candidate_birth_day_label(lunar['jdn'],84600,'zi_start_23'))],
            'ming_new_moon_astronomy_reconstructed':False,
            'original_ming_1583_calendar_ink_checked':False,
            'remote_CI':'NOT_RUN'}


class TestP135(unittest.TestCase):
    def test01(self):self.assertEqual(jdn(1949,10,1,'gregorian'),2433191)
    def test02(self):self.assertEqual(sexagesimal_day(2433191),'甲子')
    def test03(self):self.assertEqual(sexagesimal_day(2433192),'乙丑')
    def test04(self):self.assertEqual(sexagesimal_day(2433190),'癸亥')
    def test05(self):self.assertEqual(sexagesimal_day(0),'癸丑')
    def test06(self):self.assertEqual(jdn(2000,1,1,'gregorian'),2451545)
    def test07(self):self.assertEqual(jdn(1582,10,4,'julian')+1,jdn(1582,10,15,'gregorian'))
    def test08(self):self.assertRaises(UnresolvedInput,jdn,1583,2,6,'unspecified')
    def test09(self):self.assertRaises(ValueError,jdn,1583,2,29,'gregorian')
    def test10(self):self.assertEqual(jdn(1583,1,24,'gregorian'),2299262)
    def test11(self):self.assertEqual(jdn(1583,2,6,'gregorian'),2299275)
    def test12(self):self.assertEqual(jdn(1583,2,6,'julian')-jdn(1583,2,6,'gregorian'),10)
    def test13(self):self.assertEqual(sexagesimal_day(2299262),'乙卯')
    def test14(self):self.assertEqual(sexagesimal_day(2299275),'戊辰')
    def test15(self):self.assertEqual((2299275-2299262),13)
    def test16(self):MING_1583_FIRST_MONTH.validate()
    def test17(self):self.assertEqual(MING_1583_FIRST_MONTH.convert('明神宗萬曆十一年癸未',1,False,1)['day_ganzhi'],'乙卯')
    def test18(self):self.assertEqual(MING_1583_FIRST_MONTH.convert('明神宗萬曆十一年癸未',1,False,14)['day_ganzhi'],'戊辰')
    def test19(self):self.assertEqual(MING_1583_FIRST_MONTH.convert('明神宗萬曆十一年癸未',1,False,14)['jdn'],2299275)
    def test20(self):self.assertRaises(UnresolvedInput,MING_1583_FIRST_MONTH.convert,'明神宗萬曆十一年癸未',1,True,14)
    def test21(self):self.assertRaises(UnresolvedInput,MING_1583_FIRST_MONTH.convert,'明神宗萬曆十一年癸未',2,False,1)
    def test22(self):self.assertRaises(UnresolvedInput,MING_1583_FIRST_MONTH.convert,'明神宗萬曆十年壬午',1,False,14)
    def test23(self):self.assertRaises(UnresolvedInput,MING_1583_FIRST_MONTH.convert,'明神宗萬曆十一年癸未',1,None,14)
    def test24(self):self.assertRaises(UnresolvedInput,MING_1583_FIRST_MONTH.convert,'明神宗萬曆十一年癸未',1,False,30)
    def test25(self):self.assertRaises(ValueError,MING_1583_FIRST_MONTH.convert,'明神宗萬曆十一年癸未',1,False,0)
    def test26(self):self.assertRaises(ValueError,MING_1583_FIRST_MONTH.convert,'明神宗萬曆十一年癸未',1,False,31)
    def test27(self):self.assertEqual(MING_1583_FIRST_MONTH.convert('明神宗萬曆十一年癸未',1,False,14)['witness_grade'],'secondary_tabulation')
    def test28(self):self.assertFalse(MING_1583_FIRST_MONTH.convert('明神宗萬曆十一年癸未',1,False,14)['real_natal_birth_chart_verified'])
    def test29(self):self.assertEqual(candidate_birth_day_label(2299275,0,'midnight_00'),2299275)
    def test30(self):self.assertEqual(candidate_birth_day_label(2299275,84600,'midnight_00'),2299275)
    def test31(self):self.assertEqual(candidate_birth_day_label(2299275,84600,'zi_start_23'),2299276)
    def test32(self):self.assertEqual(candidate_birth_day_label(2299275,23*3600-1,'zi_start_23'),2299275)
    def test33(self):self.assertEqual(candidate_birth_day_label(2299275,23*3600,'zi_start_23'),2299276)
    def test34(self):self.assertEqual(sexagesimal_day(2299276),'己巳')
    def test35(self):self.assertRaises(UnresolvedInput,candidate_birth_day_label,2299275,100,'unknown_policy')
    def test36(self):self.assertRaises(ValueError,candidate_birth_day_label,2299275,-1,'midnight_00')
    def test37(self):self.assertRaises(ValueError,candidate_birth_day_label,2299275,86400,'midnight_00')
    def test38(self):self.assertRaises(ValueError,sexagesimal_day,2299275.0)
    def test39(self):self.assertFalse(report()['ming_new_moon_astronomy_reconstructed'])
    def test40(self):self.assertFalse(report()['original_ming_1583_calendar_ink_checked'])
    def test41(self):self.assertEqual(report()['historical_real_birth_chart_E3'],0)
    def test42(self):self.assertTrue(report()['historical_chart_solar_position_not_verified'])
    def test43(self):self.assertEqual(report()['remote_CI'],'NOT_RUN')

if __name__=='__main__':
    print(json.dumps(report(),ensure_ascii=False,indent=2))
    unittest.main(verbosity=2)
