# -*- coding: utf-8 -*-
"""历法推理12：连续正午影长如何恢复太阳至点，从而辅助消解赤纬->黄经二义性。

运行: python 连续日影_至点趋势二值消解_20261101_chatgpt.py
依赖: Python3 标准库，固定随机种子，无网络。
模型：北纬35°、黄赤交角23.7°、太阳回归黄经匀速360/365.2422°/日、
理想竖直表杆与水平地面；正午太阳在南方，影长/表高=tan(φ−δ)。
每天正午一次测量，影长加入独立零均值相对正态噪声。
拟合：对给定日期窗口的反算赤纬用无先验顶点的二次多项式最小二乘拟合，
若二次系数>=0或顶点落在观测区间外，则判不可靠，不纳入成功数。
模型峰日 t=0，但程序拟合时只见日期序号和影长，不知道真峰日。
注意“历法预测中心比真至点晚7天”是实验设置，不是对古历误差的主张。

硬性限制：
- 二次拟合仅是至点附近局部近似，不会成为精确周年黄经运动模型。
- 1%/5%为假设的影长随机误差，并非历史仪器真实精度。
- 均时差、纬度/地轴倾角误差、阴影边缘、水平方向与系统漂移均未包含在基础模型。
- 必须将多日峰值方向/先后顺序与月建历法计日结合，不能只靠δ恢复黄经。
"""
from math import asin, atan, cos, pi, radians, sin, tan, degrees
from random import Random

PHI = radians(35.0)
EPS = radians(23.7)
OMEGA = 2*pi/365.2422
TRIALS = 10000
INITIAL_SOLSTICE_OFFSET = 7  # 假设历法预测至点晚了7日


def true_declination(day_relative_solstice):
    # 夏至附近，lambda_sun=90°+OMEGA*t
    return asin(sin(EPS) * cos(OMEGA*day_relative_solstice))


def noon_shadow(day):
    # 纬35° > 最大赤纬23.7°，夏至正午始终为朝北的正影。
    return tan(PHI - true_declination(day))


def inverse_declination_from_noon_shadow(shadow_length_over_gnomon):
    # 单次正午影长可恢复太阳赤纬，但不能唯一恢复年度太阳黄经。
    return degrees(PHI - atan(shadow_length_over_gnomon))


def fit_vertex_with_observations(window_halfwidth, sigma_rel,
                                 center_offset=INITIAL_SOLSTICE_OFFSET,
                                 trials=TRIALS, drift_fraction_per_day=0.0):
    W = window_halfwidth
    xs = list(range(-W, W+1))
    days = [center_offset+x for x in xs]
    sx2 = sum(x*x for x in xs)
    meanx2 = sx2/len(xs)
    zs = [x*x-meanx2 for x in xs]
    sz2 = sum(z*z for z in zs)
    base_shadow = [noon_shadow(day) for day in days]
    rng = Random(20261101 + W*100 + round(sigma_rel*1000)
                 + center_offset)
    valid = hit1 = hit3 = 0
    abs_errors = []
    signed_positions = []
    for _ in range(trials):
        sb = sc = 0.0
        for x,z,day,shadow in zip(xs,zs,days,base_shadow):
            # 独立日误差 + 系统性、不能依赖重复观测消除的日漂移
            observed = max(1.e-6, shadow *
                           (1 + drift_fraction_per_day*day) *
                           (1 + rng.gauss(0.0, sigma_rel)))
            d_meas = inverse_declination_from_noon_shadow(observed)
            sb += x*d_meas
            sc += z*d_meas
        b = sb/sx2
        c = sc/sz2
        if c >= 0:    # 拟合未找到局部最大值
            continue
        vertex_day = center_offset - b/(2*c)
        if not (center_offset-W <= vertex_day <= center_offset+W):
            continue
        valid += 1
        signed_positions.append(vertex_day)
        e = abs(vertex_day)  # 真正夏至t=0仅用于实验评分
        abs_errors.append(e)
        hit1 += e <= 1
        hit3 += e <= 3
    abs_errors.sort()
    return {
        'n_days': 2*W+1, 'window': (center_offset-W, center_offset+W),
        'shadow_error': sigma_rel, 'drift_per_day': drift_fraction_per_day,
        'valid_pct': round(100*valid/trials,2),
        'within_1d_pct': round(100*hit1/trials,2),
        'within_3d_pct': round(100*hit3/trials,2),
        'p90_absolute_error_days': round(abs_errors[int(.9*(len(abs_errors)-1))],2)
            if abs_errors else None,
        'average_signed_peak_error_days': round(sum(signed_positions)/valid,2)
            if valid else None,
        # 假定后续依靠匀速太阳黄经约法、只把已估夏至当零点；
        # 对全年均匀太阳黄经，整体相位偏差e日使每30°月建错宫的
        # 黄经比例 min(1,|e|*(360/365.2422)/30)，不表示农历月份错误。
        'month_boundary_mismatch_pct_conditional': round(
            100*sum(min(1, abs(e)*360/(365.2422*30))
                    for e in signed_positions)/valid, 3)
            if valid else None,
    }


def two_point_counterexample():
    """夏至已过7天，但回看21天跨越至点，首末赤纬差却为正。"""
    delta_start = degrees(true_declination(-14))
    delta_end = degrees(true_declination(+7))
    assert delta_end > delta_start
    assert degrees(true_declination(+7)) < degrees(true_declination(+6))
    return delta_start, delta_end


def regression():
    assert abs(noon_shadow(0)-tan(PHI-EPS)) < 1.e-12
    assert all(noon_shadow(i)==noon_shadow(-i) for i in (1,3,7,14,21))
    a,b = two_point_counterexample()
    print('跨至点首末差分反例：',round(a,5),'→',round(b,5),
          '表面赤纬上升，而终点实际赤纬正在下降')
    for sigma in (.01,.05):
        for W in (14,21,30):
            result = fit_vertex_with_observations(W, sigma)
            print(result)
            if sigma == .01 and W == 14:
                assert result['within_3d_pct'] > 98
            if sigma == .05 and W == 21:
                assert 85 < result['within_3d_pct'] < 97
    for drift in (0.0,.001,.002,-.001,-.002):
        print('系统影长日漂移对照:',fit_vertex_with_observations(
            21,.01, trials=5000, drift_fraction_per_day=drift))
    print('PASS: 条件几何与统计模拟；不代表实际古代日晷可达到的精度。')


if __name__ == '__main__':
    regression()
