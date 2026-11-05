#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《宿曜经》27宿望宿逆推与日本朔宿表12/12；禁止视作历史独立验证或真实月球黄经。"""
X28 = list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
X27 = [s for s in X28 if s != "牛"]
FULL_MOON_15 = "翼 角 氐 心 箕 女 室 娄 昴 觜 鬼 星".split()
JAPAN_START = "室 奎 胃 毕 参 鬼 张 角 氐 心 斗 虚".split()
TANG_START = "虚 室 奎 胃 毕 参 鬼 星 翼 角 氐 心".split()
def by_full_moon(month, day):
    assert 1 <= month <= 12 and 1 <= day <= 30
    return X27[(X27.index(FULL_MOON_15[month-1])+day-15)%27]
def by_japan_start(month, day):
    return X27[(X27.index(JAPAN_START[month-1])+day-1)%27]
def tang_28(month,day):
    return X28[(X28.index(TANG_START[month-1])+day-1)%28]
def main():
    assert len(X27)==27 and len(X28)==28
    for m in range(1,13):
        assert by_full_moon(m,1)==JAPAN_START[m-1], (m,by_full_moon(m,1))
        for d in range(1,31):
            assert by_full_moon(m,d)==by_japan_start(m,d)
    assert (by_full_moon(9,1),by_full_moon(9,9),by_full_moon(9,15))==("氐","危","昴")
    assert (tang_28(9,1),tang_28(9,9),tang_28(9,15))==("翼","箕","室")
    assert 27*4==12*9==108 and 28*4==112
    print("PASS: 大陆卷下望宿锚点 -> 日本27宿月首12/12; 12*30=360查表状态无差")
    print("PASS: 九月15望宿昴、九月初九危；大陆28月建图初九箕")
    print("PASS: 27宿四足=十二宫九足108；机械加牛多四足")
    print("注：27月内第d天是算法标签，印度tithi并不自动等于中国民历d日")
if __name__=="__main__":
    main()
