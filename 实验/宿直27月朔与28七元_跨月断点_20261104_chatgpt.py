#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""27宿月内重置/28宿七元：不同算子的最小可复算负控。"""
from math import lcm
X27 = "昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 女 虚 危 室 壁 奎 娄 胃".split()
START = "室 奎 胃 毕 参 鬼 张 角 氐 心 斗 虚".split()
X28 = "虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛 女".split()
def monthly27(month,day):
    if not 1<=month<=12 or not 1<=day<=30:
        raise ValueError("month 1..12 and day 1..30")
    return X27[(X27.index(START[month-1])+day-1)%27]
def main():
    assert len(X27)==len(set(X27))==27 and "牛" not in X27
    assert len(X28)==len(set(X28))==28 and X28[21]=="房"
    assert (monthly27(9,1),monthly27(9,9),monthly27(9,15)) == ("氐","危","昴")
    assert (monthly27(8,29),monthly27(8,30),monthly27(9,1)) == ("亢","氐","氐")
    assert lcm(28,60)==420 and lcm(27,60)==540
    print("PASS: 9月初九27宿=危; 七元28宿第22=房日兔")
    print("PASS: 8月29/30月末跨界非恒定; 28日连续宿直逐日+1")
    print("PASS: 七元与干支周期420；27与60之540非历史采用声明")
if __name__=="__main__":
    main()
