# -*- coding: utf-8 -*-
"""历法推理10：地球公转月建/自转时支双时钟，对太阳月将及东方上升点的反向工程。
这里的 B 是现代定气回归黄经的月建：立春315°开始寅；
这里的 h 是当地真太阳时的两小时区间：卯时05:00-07:00中心06:00。
算法是物理映射与传统标签约定的结合；不把古代天文学视作日心说。
断言检验的是条件数学，不是汉代十二次宿界、历史传承或占星效力。
运行: python 地球双时钟_公转月建_自转时支_太阳月将_20261031_chatgpt.py
"""
from math import floor, pi, sin, cos, atan2, radians, degrees
BRANCHES = tuple("子丑寅卯辰巳午未申酉戌亥")
EPS = radians(23.7)

def earth_longitude(sun_longitude):
    """地球日心黄经≈太阳地心黄经+180°；忽略地月质心小修正。"""
    return (sun_longitude + 180) % 360

def B_from_sun(sun_longitude):
    """节气月建：太阳回归黄经315°对应寅月初。"""
    return (2 + floor(((sun_longitude - 315) % 360) / 30)) % 12

def B_from_earth(earth_ecliptic_longitude):
    """同一季节月建用地球本体日心黄经重新表达；偏移135°为标签零点。"""
    return (2 + floor(((earth_ecliptic_longitude - 135) % 360) / 30)) % 12

def G_sun(sun_longitude):
    """西式回归宫传统中国对应标签：白羊=戌，金牛=酉，...双鱼=亥。"""
    return (10 - floor((sun_longitude % 360) / 30)) % 12

def fixed_liuhe_month_general(B):
    return (1 - B) % 12

def H_from_true_solar_time(t_hour):
    """太阳地方时角，午时中心太阳过上中天为零；返回0..360°。"""
    return (15 * (t_hour - 12)) % 360

def h_from_hour_angle(H):
    """(子=0，丑=1，...亥=11)，自转相位均分30°并固定午时居中。"""
    return floor(((H + 195) % 360) / 30)

def solar_ra(sun_longitude):
    l = radians(sun_longitude)
    return degrees(atan2(cos(EPS) * sin(l), cos(l))) % 360

def ascendant(sun_longitude, apparent_solar_hour, latitude_deg):
    """由地方恒星时θ=αsun+H、纬度、黄赤交角求黄道东方升起交点。"""
    phi = radians(latitude_deg)
    theta = radians((solar_ra(sun_longitude) +
                     15 * (apparent_solar_hour - 12)) % 360)
    A = cos(phi) * cos(theta)
    B = sin(phi) * sin(EPS) + cos(phi) * cos(EPS) * sin(theta)
    l = atan2(-A, B)
    rate_sign = cos(phi) * (-sin(theta) * cos(l) +
                             cos(EPS) * cos(theta) * sin(l))
    if rate_sign < 0:
        l += pi
    return degrees(l) % 360

def run():
    m = o = 0
    for i in range(7200):
        lam = (i + .5) / 20  # 0.05°黄经网格中点，防边界相等的误判
        E = earth_longitude(lam)
        b_sun = B_from_sun(lam)
        b_earth = B_from_earth(E)
        assert b_sun == b_earth, (lam, b_sun, b_earth)
        solar = G_sun(lam)
        # 地球与太阳在同一黄道宫支标签下180°相冲，而不是六合
        assert G_sun(E) == (solar + 6) % 12
        diff = (solar - fixed_liuhe_month_general(b_sun)) % 12
        assert diff in (0, 1), (lam, diff)
        if diff == 0: m += 1
        else: o += 1
    assert (m, o) == (3600, 3600)
    for h in range(12):
        assert h_from_hour_angle(H_from_true_solar_time(2*h)) == h
    print("全部7200黄经采样月建地球/太阳两种表达一致")
    print(f"固定六合与回归太阳宫：{m}个同宫，{o}个差一支。")
    print("每两个小时太阳地方时角约前进30°；相对恒星地球自转约30.08°。")
    print("北纬35°真太阳时06→08：")
    for solar, name in [(0, "春分"), (90, "夏至"), (270, "冬至")]:
        a = ascendant(solar, 6, 35)
        b = ascendant(solar, 8, 35)
        print(f" {name}: 黄道上升点 {a:.2f}°→{b:.2f}°，"
              f"实际前进 {(b-a)%360:.2f}°（非恒等30°）")
    print("PASS：年/月建与时支可作两个地球运动相位计数器，"
          "但既非同一坐标轴，也非二者宫支标签的物理同一。")

if __name__ == "__main__":
    run()
