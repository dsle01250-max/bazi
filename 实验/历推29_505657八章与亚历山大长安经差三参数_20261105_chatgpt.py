#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推29：505→657八个19年章的平均历元桥，与古印度经差的三参数负控。
依史料建立明确候选输入；不声称真实657定朔/文献经线与起算时刻已经校定。
"""
def julian_jdn(y,m,d):
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def main():
    years=657-505
    assert years==8*19
    months=(years//19)*235
    assert months==1880
    period=29+373/703
    days=months*period
    calendar_days=julian_jdn(657,3,20)-julian_jdn(505,3,20)
    assert calendar_days==55518
    assert abs(days-55517.49644381223)<1e-7
    assert abs((calendar_days-days)*24-12.0853485064)<1e-8
    sunset_derived_hour=18+(days-calendar_days)*24
    next_morning_derived_hour=6+24+(days-calendar_days)*24
    assert 5.91<sunset_derived_hour<5.92
    assert 17.91<next_morning_derived_hour<17.92
    tropical_drift=years*(365.25-365.24219)
    assert abs(tropical_drift-1.18712)<1e-8

    alexandria=29.9187
    ujjain=75+50/60
    changan=108.958
    real_minutes=(changan-alexandria)*4
    ancient_minutes=7*24+20*24/60
    ujjain_real=(ujjain-alexandria)*4
    residual=ujjain_real-ancient_minutes
    dt=(changan-alexandria)/360
    assert abs(real_minutes-316.1572)<1e-7
    assert ancient_minutes==176
    assert 7.65<residual<7.67
    rates={"sun":360/365.24219,"moon":13.176396,"apogee":0.1114040803}
    shifts={name:rate*dt for name,rate in rates.items()}
    assert abs(shifts["sun"]-.2164024369692888)<1e-8
    assert abs(shifts["moon"]-2.89292532323)<1e-8
    assert abs(shifts["apogee"]-.0244591681223772)<1e-8
    assert 18.43<(9/703)*24*60<18.44

    print("PASS 505/657: 8×19章，1880月，历日差55518，平月偏差12h05m")
    print("PASS 假设505日落→657约05:55；替代505次晨→657约17:55")
    print("PASS 亚历山大→长安约5h16m，古保利沙7:20至乌阇衍那有7.66min偏差")
    print("PASS 三轨物理角度尺度:",shifts)
    print("HOLD: 古代初余、完整三参数表、日界及真实新月仍未校验")
if __name__=="__main__":
    main()
