#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理10：太阳宫/时支安命的真正黄道上升点几何反证。

功能是反向检验天文原型，不是命运断语，不是传世紫微全法精度测评。
统一前提：回归黄道、固定黄赤交角23.7度、太阳真时、理想几何地平线、
太阳黄经均匀采样（不是真实太阳年按日期分布）、每个时辰仅取中心。
严禁把十四主星的“农历月份”真实输入偷换为本脚本的太阳月序结果。
"""

import math
from statistics import mean

EPS_DEG = 23.7
EPS = math.radians(EPS_DEG)
BRANCHES = ("子", "丑", "寅", "卯", "辰", "巳",
            "午", "未", "申", "酉", "戌", "亥")
LATITUDES = (0, 20, 30, 35.144, 40, 50)
N_LONGITUDE = 720  # 太阳黄经每0.5°中点取一次
N_HOUR = 12  # 太阳真时0,2,...22；各支中心


def mod_angle(v):
    return v % 360.0


def solar_ra(lambda_deg):
    """太阳黄经 -> 地心太阳赤经；倾角固定。"""
    lam = math.radians(lambda_deg)
    return mod_angle(math.degrees(
        math.atan2(math.cos(EPS) * math.sin(lam), math.cos(lam))))


def ascendant(lambda_sun, true_solar_hour, latitude_deg):
    """东方黄道/地平交点，真正上升点而非西方下降点。
    theta≈alpha_sun+15*(地方真太阳时-12)；忽略太阳一日内RA微小变化。
    A cos(lambda)+ B sin(lambda)=0；取随LST增加而高度增加的交点。
    适用本试验的纬度范围，不涵盖极圈或特殊地平折射。
    """
    phi = math.radians(latitude_deg)
    theta = math.radians(mod_angle(solar_ra(lambda_sun)
                                   + 15 * (true_solar_hour - 12)))
    A = math.cos(phi) * math.cos(theta)
    B = math.sin(phi) * math.sin(EPS) + (
        math.cos(phi) * math.cos(EPS) * math.sin(theta))
    lam = math.atan2(-A, B)
    rising_derivative = math.cos(phi) * (
        -math.sin(theta) * math.cos(lam)
        + math.cos(EPS) * math.cos(theta) * math.sin(lam))
    if rising_derivative < 0:
        lam += math.pi
    return mod_angle(math.degrees(lam))


def branch_of_sun_or_asc(lambda_deg):
    """白羊0°戌10、金牛30°酉9、...双鱼330°亥11。"""
    return (10 - int((lambda_deg % 360) // 30)) % 12


def branch_center(branch):
    """给任意支宫一个30°宫中心黄经；不允许事后拟合自由相位。"""
    return mod_angle(315 - 30 * branch)


def solar_month(lambda_deg):
    """仅实验代理输入！立春315°的节气月序1..12，绝非农历真月序。"""
    return 1 + int(((lambda_deg - 315) % 360) // 30)


def short_angle(a, b):
    return abs(((a - b + 180) % 360) - 180)


def hour_branch(true_solar_hour):
    """子时23:00..01:00, 丑时01:00..03:00等。"""
    return int(((true_solar_hour + 1) % 24) // 2)


def sunrise_time(lambda_sun, latitude_deg):
    """太阳中心几何日出，忽略折射、太阳视半径和地形。"""
    lam = math.radians(lambda_sun)
    dec = math.asin(math.sin(EPS) * math.sin(lam))
    H = math.acos(-math.tan(math.radians(latitude_deg)) * math.tan(dec))
    return 12 - math.degrees(H) / 15


def run():
    # 春秋分太阳黄经0°，赤道/中纬度的地方真时06:00，
    # 太阳应恰好在黄道东方地平（本脚本验证上升点选择没有反向）。
    for phi in LATITUDES:
        for lam in (0, 90, 180, 270):
            t = sunrise_time(lam, phi)
            assert short_angle(ascendant(lam, t, phi), lam) < 1e-9

    results = []
    for phi in LATITUDES:
        ang_cont, ang_exact, ang_month, ang_ziwei = [], [], [], []
        hit_exact, hit_month, hit_ziwei = [], [], []
        for i in range(N_LONGITUDE):
            lam = (i + 0.5) * 360.0 / N_LONGITUDE
            P = branch_of_sun_or_asc(lam)
            m = solar_month(lam)  # 注意不是紫微真正所需的农历月
            for h in range(N_HOUR):
                t = h * 2.0
                asc = ascendant(lam, t, phi)
                true_b = branch_of_sun_or_asc(asc)
                q_exact = (P + 3 - h) % 12
                q_month = (4 - m - h) % 12
                q_ziwei_proxy = (m + 1 - h) % 12

                # 物理连续近似：平均天球转速15°/小时，黄道匀速。
                cont = mod_angle(lam + (t - 6) * 15)
                ang_cont.append(short_angle(cont, asc))
                ang_exact.append(short_angle(branch_center(q_exact), asc))
                ang_month.append(short_angle(branch_center(q_month), asc))
                ang_ziwei.append(short_angle(branch_center(q_ziwei_proxy), asc))
                hit_exact.append(int(true_b == q_exact))
                hit_month.append(int(true_b == q_month))
                hit_ziwei.append(int(true_b == q_ziwei_proxy))
        results.append({
            "lat": phi,
            "n": N_LONGITUDE * N_HOUR,
            "continuous_MAE": mean(ang_cont),
            "actual_sun_sign_MAE": mean(ang_exact),
            "monthly_approx_MAE": mean(ang_month),
            "ziwei_solar_month_PROXY_MAE": mean(ang_ziwei),
            "actual_sun_sign_hit_pct": 100 * mean(hit_exact),
            "monthly_approx_hit_pct": 100 * mean(hit_month),
            "ziwei_solar_month_PROXY_hit_pct": 100 * mean(hit_ziwei),
        })
    return results




def dawn_test():
    """各黄经按真实几何日出，而不是所有日期强设06:00。
    在日出时真Asc应恰等于太阳黄经；检查只因h=时支的离散化错宫。
    """
    rows = []
    for phi in LATITUDES:
        hit_exact = hit_month = hit_ziwei = 0
        branch_counts = {}
        for i in range(N_LONGITUDE):
            lam = (i + 0.5) * 360.0 / N_LONGITUDE
            t = sunrise_time(lam, phi)
            h = hour_branch(t)
            branch_counts[BRANCHES[h]] = branch_counts.get(BRANCHES[h], 0) + 1
            P = branch_of_sun_or_asc(lam)
            m = solar_month(lam)
            true_b = branch_of_sun_or_asc(ascendant(lam, t, phi))
            assert true_b == P
            hit_exact += ((P + 3 - h) % 12 == true_b)
            hit_month += ((4 - m - h) % 12 == true_b)
            hit_ziwei += ((m + 1 - h) % 12 == true_b)
        rows.append((phi, 100 * hit_exact / N_LONGITUDE,
                     100 * hit_month / N_LONGITUDE,
                     100 * hit_ziwei / N_LONGITUDE, branch_counts))
    return rows




def shifted_sunrise_anchor_control():
    """两个连续角度模型对照，检查改成每天日出锚是否能恢复全天ASC。
    固定06:00锚: λ_pred=λ_sun+15(t−6)
    日出锚: λ_pred=λ_sun+15(t−t_rise(λ,φ))
    两者都错误假设上升点沿黄道恒定15°/小时。
    """
    result = []
    for phi in LATITUDES:
        base_err, shifted_err = [], []
        for i in range(N_LONGITUDE):
            lam = (i + .5) * 360 / N_LONGITUDE
            rise = sunrise_time(lam, phi)
            for h in range(N_HOUR):
                t = h * 2.0
                actual = ascendant(lam, t, phi)
                base_err.append(short_angle(lam + 15 * (t - 6), actual))
                shifted_err.append(short_angle(lam + 15 * (t - rise), actual))
        result.append((phi, mean(base_err), mean(shifted_err)))
    return result


def main():
    print("条件：太阳真时；固定黄赤交角23.7°；地平无折射；")
    print("每个纬度720个黄经位置×12个时辰中心=8640样本。")
    print("IMPORTANT: 十四主星仅为强行用太阳月份代替农历月份的负控制。")
    print("纬度 | 连续几何近似MAE | 实太阳宫MAE | 月约法MAE | 14主星代理MAE | 实太阳宫命中% | 月约法命中% | 14代理命中%")
    for r in run():
        print(
            f"{r['lat']:6.3f} | {r['continuous_MAE']:8.3f} | "
            f"{r['actual_sun_sign_MAE']:8.3f} | "
            f"{r['monthly_approx_MAE']:8.3f} | "
            f"{r['ziwei_solar_month_PROXY_MAE']:8.3f} | "
            f"{r['actual_sun_sign_hit_pct']:7.2f} | "
            f"{r['monthly_approx_hit_pct']:7.2f} | "
            f"{r['ziwei_solar_month_PROXY_hit_pct']:7.2f}"
        )
    print("日出检验（35.144°N）：")
    for lam, season in ((90, "夏至"), (0, "春分"),
                        (270, "冬至")):
        t = sunrise_time(lam, 35.144)
        h = hour_branch(t)
        P = branch_of_sun_or_asc(lam)
        Q = (P + 3 - h) % 12
        print(f"{season}: 太阳黄经={lam:3d}°, 日出真太阳时={t:5.2f}h, "
              f"时支={BRANCHES[h]}, 真实上升太阳支={BRANCHES[P]}, "
              f"实太阳宫时支公式={BRANCHES[Q]}")
    print("逐日真实日出（各纬度720样本）：")
    print("纬度 | 实太阳宫命中率% | 月约法命中率% | 紫微太阳月代理命中率% | 日出时支计数")
    for phi, exact, month, proxy, counts in dawn_test():
        print(f"{phi:6.3f} | {exact:6.2f} | {month:6.2f} | {proxy:6.2f} | {counts}")
    print("连续15°/时模型：固定06:00锚 vs 每天真实日出锚（单位：角度MAE）")
    for phi, e0, e1 in shifted_sunrise_anchor_control():
        print(f"纬度{phi:.3f}°: 固定06时锚 {e0:.3f}°, 日出锚 {e1:.3f}°")
    print("PASS: 此几何模拟尚非历史太阳历算，也不能证明任何术数谱系。")


if __name__ == "__main__":
    main()
