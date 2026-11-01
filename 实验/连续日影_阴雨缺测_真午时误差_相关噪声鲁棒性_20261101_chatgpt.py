# -*- coding: utf-8 -*-
"""历法推理12／第三阶段：连续正午日影定至点在阴雨、相关误差和正午钟差下能否工作。

作者: ChatGPT-Web | 分支: chatgpt/astrology-lineage
运行: python 连续日影_阴雨缺测_真午时误差_相关噪声鲁棒性_20261101_chatgpt.py
依赖: Python 3 标准库，固定独立随机种子，4000次/场景。
严守技术定位：此代码逆向研究物理观测到年度回归黄经/节令月建的可实现性；
不声称古代历官采用二次拟合或达到本误差精度，不涉及具体命盘解释。

固定模型：北纬35°；黄赤交角23.7°；太阳黄经匀速360/365.2422度/日；
真实夏至t=0但估计器不知道真峰日；历法初猜t=+7日。
每日观测：正午太阳视高度/竖杆水平影长(表高=1)，可有测时偏移。
估算器仍错误假设所测影长发生在真正正午：delta_hat=phi-atan(L)。
天气采用二状态一阶Markov链，长期晴天占比p与持续系数rho：
Pr(晴|晴)=p+(1-p)*rho，Pr(晴|阴)=p*(1-rho)；rho=0为独立晴雨。
阴天不留任何影长数据；所有未成功找到峰值的试次计入失败分母。
每个场景的比例误差e_t可有AR(1)相关：e_t=rho_e*e_(t-1)+sqrt(1-rho_e^2)*sigma*z_t。
假设天气遮光与测量误差独立、冬夏至近似曲线平滑，且日影测量误差
是在生成真实影长后附加。误差标准差不是历史仪器实测精度。
"""

import math
import random

PHI = math.radians(35.0)
EPS = math.radians(23.7)
OMEGA = 2*math.pi/365.2422
TRIALS = 4000
CENTER_DAY = 7


def shadow_length(day, noon_error_minutes):
    """指定日相对真夏至的日数与距离真太阳正午的分钟；返回影长/表高。"""
    decl = math.asin(math.sin(EPS)*math.cos(OMEGA*day))
    H = math.pi*noon_error_minutes/720.0
    up = (math.sin(PHI)*math.sin(decl)
          + math.cos(PHI)*math.cos(decl)*math.cos(H))
    if not 0 < up < 1:
        return None
    return math.sqrt(1-up*up)/up


def invert_three_by_three(aug):
    """对拟合正规方程做三元带部分选主元Gauss-Jordan，防止只有稀疏同日的欠定。"""
    a = [row[:] for row in aug]
    for i in range(3):
        k = max(range(i,3), key=lambda j:abs(a[j][i]))
        if abs(a[k][i]) < 1.e-10:
            return None
        a[i],a[k] = a[k],a[i]
        pivot = a[i][i]
        for z in range(i,4):
            a[i][z] /= pivot
        for j in range(3):
            if j == i:
                continue
            multiplier = a[j][i]
            for z in range(i,4):
                a[j][z] -= multiplier*a[i][z]
    return [a[i][3] for i in range(3)]


def solstice_day_from_observations(observations, center_day=CENTER_DAY):
    """二次曲线 y=a+b*x+c*x² 拟合太阳赤纬（单位度）。
    输入列表[(x=日期相对历法预报中心,delta_observed),...]。
    不知道真至点位置。只认凹形曲线，顶点必须落在*已观测*时间范围内。
    """
    if len(observations) < 6:
        return None
    aug = [[0.,0.,0.,0.] for _ in range(3)]
    min_x = min(x for x,_ in observations)
    max_x = max(x for x,_ in observations)
    for x,decl in observations:
        v = (1.,x,x*x)
        for i in range(3):
            for j in range(3):
                aug[i][j] += v[i]*v[j]
            aug[i][3] += v[i]*decl
    abc = invert_three_by_three(aug)
    if abc is None:
        return None
    _,b,c = abc
    if c >= 0:
        return None
    x_vertex = -b/(2*c)
    if not min_x <= x_vertex <= max_x:
        return None
    return center_day + x_vertex


def simulate(name, W=21, p=1.0, weather_rho=0.0,
             sigma_shadow=.05, shadow_rho=0.0,
             noon_sigma_min=0.0, noon_bias_min=0.0,
             noon_drift_min_per_day=0.0, shadow_drift_per_day=0.0,
             forced_blackout_halfwidth=None, seed=20261101, ntrials=TRIALS):
    rng = random.Random(seed)
    success = valid = have_near_peak = nobs = 0
    abs_errors = []
    signed_errors = []
    for _ in range(ntrials):
        clear = rng.random() < p
        error = rng.gauss(0.,sigma_shadow)
        obs = []
        seen_near = False
        for x in range(-W,W+1):
            t = CENTER_DAY + x
            if x != -W:
                pr = p+(1-p)*weather_rho if clear else p*(1-weather_rho)
                clear = rng.random() < pr
                error = (shadow_rho*error
                         + math.sqrt(1-shadow_rho**2)
                         *sigma_shadow*rng.gauss(0.,1.))
            blackout = (forced_blackout_halfwidth is not None
                        and abs(t) <= forced_blackout_halfwidth)
            if not clear or blackout:
                continue
            noon_shift = (noon_bias_min
                          + noon_drift_min_per_day*t
                          + noon_sigma_min*rng.gauss(0.,1.))
            L = shadow_length(t,noon_shift)
            if L is None:
                continue
            measured = L*(1 + error + shadow_drift_per_day*t)
            if measured <= 0:
                continue
            # 恢复的是估计赤纬，没有以真实夏至相位作为估算器的输入。
            dec_hat = math.degrees(PHI-math.atan(measured))
            obs.append((x,dec_hat))
            seen_near |= abs(t) <= 7
        nobs += len(obs)
        have_near_peak += seen_near
        est = solstice_day_from_observations(obs)
        if est is not None:
            valid += 1
            signed_errors.append(est)
            abs_errors.append(abs(est))
            success += abs(est) <= 3
    abs_errors.sort()
    return {
        'scenario':name,'days':2*W+1,'trials':ntrials,
        'observed_days_mean':round(nobs/ntrials,2),
        'no_observations_near_solstice_pm7_pct':
            round(100*(ntrials-have_near_peak)/ntrials,2),
        'valid_fit_pct':round(100*valid/ntrials,2),
        # 成功以全部试次为分母，含无法拟合/峰值落在观测范围外的失败：
        'within_3day_success_pct':round(100*success/ntrials,2),
        'conditional_p90_abs_error_days':
            round(abs_errors[int(.9*(len(abs_errors)-1))],2)
            if abs_errors else None,
        'conditional_mean_signed_error_days':
            round(sum(signed_errors)/valid,2) if valid else None,
    }


def regression():
    # 必须正确恢复真正正午的日影，且对至点两侧同距离日数保持对称。
    assert abs(shadow_length(0,0)-math.tan(PHI-EPS)) < 1e-12
    for t in (1,3,7,14,21,30):
        assert abs(shadow_length(t,0)-shadow_length(-t,0)) < 1e-12
    # 真正没有仪器噪声时，预报中心+7，43天拟合至点应较准确。
    ideal = simulate('no_noise',W=21,sigma_shadow=0,
                     ntrials=1,seed=101)
    assert ideal['within_3day_success_pct'] == 100.0,ideal
    scen = [
      ('full_clear_5pct',dict(p=1.,sigma_shadow=.05,W=21)),
      ('iid_sun80_5pct',dict(p=.8,weather_rho=0.,sigma_shadow=.05,W=21)),
      ('iid_sun50_5pct',dict(p=.5,weather_rho=0.,sigma_shadow=.05,W=21)),
      ('weather_clumped80_5pct',dict(p=.8,weather_rho=.75,sigma_shadow=.05,W=21)),
      ('weather_clumped50_5pct',dict(p=.5,weather_rho=.75,sigma_shadow=.05,W=21)),
      ('weather_clumped50_5pct_61d',dict(p=.5,weather_rho=.75,sigma_shadow=.05,W=30)),
      ('weather_clumped50_1pct',dict(p=.5,weather_rho=.75,sigma_shadow=.01,W=21)),
      ('full_clear_correlated_meas_5pct',
          dict(p=1.,sigma_shadow=.05,shadow_rho=.8,W=21)),
      ('weather_clumped50_correlated_meas_5pct',
          dict(p=.5,weather_rho=.75,sigma_shadow=.05,shadow_rho=.8,W=21)),
      ('full_clear_15day_blackout_5pct',
          dict(p=1.,sigma_shadow=.05,forced_blackout_halfwidth=7,W=21)),
    ]
    for sd in (5,10,15,30):
        scen.append((f'clumped50_1pct_daily_noon_sigma{sd}min',
            dict(p=.5,weather_rho=.75,sigma_shadow=.01,
                 noon_sigma_min=sd,W=21)))
    scen.extend([
      ('clumped50_1pct_shadow_drift_0p1pct_daily',
          dict(p=.5,weather_rho=.75,sigma_shadow=.01,
               shadow_drift_per_day=.001,W=21)),
      ('clear_1pct_fixed_noon_60min',
          dict(p=1.,sigma_shadow=.01,noon_bias_min=60,W=21))
    ])
    results = []
    for i,(name,params) in enumerate(scen):
        row = simulate(name, seed=20261101+1009*i,**params)
        print(row)
        results.append(row)
    assert results[0]['within_3day_success_pct'] > 85
    assert results[4]['within_3day_success_pct'] < results[2]['within_3day_success_pct']
    assert results[8]['within_3day_success_pct'] < results[4]['within_3day_success_pct']
    assert results[13]['within_3day_success_pct'] < results[11]['within_3day_success_pct']
    print('PASS: 以上是可重复的假设模型，不代表古代天文观测的实际成功率。')


if __name__ == '__main__':
    regression()
