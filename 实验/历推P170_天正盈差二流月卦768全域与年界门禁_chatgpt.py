#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P170 E1: T '盈差二' versus Huang '從天正起' on mod-64 month orders.
This is a *conditional* equivalence under 建子=天正, inclusive counting.
The 11th/12th month year boundary and intercalary month remain unverified.
No independently attested ancient chart is claimed.
"""
import unittest

HEXES = '乾 坤 屯 蒙 需 訟 師 比 小畜 履 泰 否 同人 大有 謙 豫 隨 蠱 臨 觀 噬嗑 賁 剝 復 無妄 大畜 頤 大過 坎 離 咸 恆 遯 大壯 晉 明夷 家人 睽 蹇 解 損 益 夬 姤 萃 升 困 井 革 鼎 震 艮 漸 歸妹 豐 旅 巽 兌 渙 節 中孚 小過 既濟 未濟'.split()
MONTHS = '寅卯辰巳午未申酉戌亥子丑'
assert len(HEXES) == 64

def mod64(n):
    return n % 64  # Formal ring; does NOT define historical 0 -> 64 output policy.

def t_month(annual, summer_month):
    if not 1 <= summer_month <= 12: raise ValueError('summer lunar month 1..12')
    return mod64(annual + 2 + summer_month)

def huang_tianzheng_continuous(annual, summer_month, *, inclusive=True):
    """Conditional Tianzheng starting at 建子 immediately before 寅正月.
    This keeps that starting point *across* all 12 Xia months, not a proven year policy.
    """
    if not 1 <= summer_month <= 12: raise ValueError('month')
    return mod64(annual + summer_month + (2 if inclusive else 1))

def huang_reset_at_later_zi(annual, summer_month):
    """Countermodel: keep annual base fixed, restart at new 建子 (month 11).
    Not an attributed historical rule; annual-year rollover is not established.
    """
    if not 1 <= summer_month <= 12: raise ValueError('month')
    count = summer_month + 2 if summer_month <= 10 else summer_month - 10
    return mod64(annual + count)

def historical_huang(annual, summer_month, *, year_boundary_policy=None, leap_policy=None):
    if year_boundary_policy not in ('KEEP_PRIOR_TIANZHENG', 'RESET_LATER_ZI'):
        raise ValueError('Huang year-boundary convention must be declared')
    if leap_policy is None:
        raise ValueError('Huang leap-month convention must be declared')
    if leap_policy not in ('REPEAT_PREVIOUS', 'COUNT_AS_NEW'):
        raise ValueError('unknown leap-month policy')
    fn = huang_tianzheng_continuous if year_boundary_policy == 'KEEP_PRIOR_TIANZHENG' else huang_reset_at_later_zi
    return fn(annual, summer_month)

def hex_name(rem):
    if rem == 0:raise ValueError('Historical zero-remainder designation unverified')
    return HEXES[rem-1]

def census():
    all_cases=[(q,m) for q in range(1,65) for m in range(1,13)]
    return dict(total=len(all_cases),
        t_equals_h_cont_inclusive=sum(t_month(q,m)==huang_tianzheng_continuous(q,m) for q,m in all_cases),
        t_equals_h_cont_exclusive=sum(t_month(q,m)==huang_tianzheng_continuous(q,m,inclusive=False) for q,m in all_cases),
        t_equals_h_reset_fixed_base=sum(t_month(q,m)==huang_reset_at_later_zi(q,m) for q,m in all_cases),
        reset_boundary_differences=sum(t_month(q,m)!=huang_reset_at_later_zi(q,m) for q,m in all_cases),
        month_ordinals=[(m,MONTHS[m-1],m+2) for m in range(1,13)])

class Cases(unittest.TestCase):
    def test_historical_tianzheng_reference_is_conditional(self):
        self.assertEqual([(MONTHS[m-1],m+2) for m in (1,2,10,11,12)],
                         [('寅',3),('卯',4),('亥',12),('子',13),('丑',14)])
    def test_768_full_equivalence_inclusive(self):
        self.assertEqual(census()['t_equals_h_cont_inclusive'],768)
    def test_768_exclusive_countermodel(self):
        self.assertEqual(census()['t_equals_h_cont_exclusive'],0)
    def test_reset_diverges_2_months_per_annual_base(self):
        self.assertEqual((census()['t_equals_h_reset_fixed_base'],census()['reset_boundary_differences']),(640,128))
    def test_t_january_february_public_T_examples(self):
        self.assertEqual((hex_name(t_month(31,1)),hex_name(t_month(31,2))),('大壯','晉'))
    def test_zi_chou_month_end_unverified_countermodel(self):
        self.assertEqual([hex_name(t_month(31,m)) for m in (10,11,12)],['夬','姤','萃'])
        self.assertEqual([hex_name(huang_reset_at_later_zi(31,m)) for m in (10,11,12)],['夬','恆','遯'])
    def test_64_zero_is_not_silently_named(self):
        with self.assertRaises(ValueError):hex_name(0)
    def test_unknown_boundary_and_leap_are_rejected(self):
        with self.assertRaises(ValueError):historical_huang(31,11)
        with self.assertRaises(ValueError):historical_huang(31,11,year_boundary_policy='RESET_LATER_ZI')
        self.assertEqual(historical_huang(31,11,year_boundary_policy='KEEP_PRIOR_TIANZHENG',leap_policy='REPEAT_PREVIOUS'),44)
    def test_month_zero_one_based(self):
        with self.assertRaises(ValueError):t_month(31,0)
        with self.assertRaises(ValueError):huang_reset_at_later_zi(31,13)

if __name__=='__main__':
    import json
    print(json.dumps(census(),ensure_ascii=False,sort_keys=True))
    unittest.main(verbosity=2)
