#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推90L 千里/万里一时的纯有理数判别，Python标准库，无外部依赖。
输出的是元史56现存系数的数值指纹，不是史料异文归属判断。
"""
from fractions import Fraction

D = 5230
K = Fraction(4359, 100000)
ONE_SHICHEN = Fraction(D, 12)
SI_SECONDS_PER_OLD_MINUTE = Fraction(86400, D)

def minutes_for_li(L):
    return K * L

def si_seconds_for_li(L):
    return minutes_for_li(L) * SI_SECONDS_PER_OLD_MINUTE

def main():
    ten_thousand = minutes_for_li(10000)
    one_thousand = minutes_for_li(1000)
    err_seconds = (ten_thousand - ONE_SHICHEN) * SI_SECONDS_PER_OLD_MINUTE
    ratio = ONE_SHICHEN / one_thousand
    exact_li = ONE_SHICHEN / K
    assert ten_thousand == Fraction(4359, 10)
    assert one_thousand == Fraction(4359, 100)
    assert ten_thousand - ONE_SHICHEN == Fraction(1, 15)
    assert err_seconds == Fraction(576, 523)
    assert abs(float(ratio)-10) < 0.003
    assert abs(float(si_seconds_for_li(1000)/60)-12.001835564053538) < 1e-10
    print('D=', D, 'K=', K)
    print('一时辰古分=',ONE_SHICHEN, '10000里古分=',ten_thousand)
    print('万里超一时辰SI秒=', err_seconds, float(err_seconds))
    print('千里SI分钟=', float(si_seconds_for_li(1000)/60))
    print('千里一时所需/真实系数比=', float(ratio))
    print('一时辰所需里数=', exact_li, float(exact_li))
    print('PASS: 数学检验通过；未验证古刊异文/历史归属')

if __name__ == '__main__':
    main()
