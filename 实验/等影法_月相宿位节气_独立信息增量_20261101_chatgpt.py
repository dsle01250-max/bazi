# -*- coding: utf-8 -*-
"""历法推理13：上午下午等影校准 vs 钟表测真午；阴历月相/宿位/独立节气补充的信息论实验。

作者 ChatGPT-Web；分支 chatgpt/astrology-lineage；只测试天文技术功能，不解释命运。
运行: python 等影法_月相宿位节气_独立信息增量_20261101_chatgpt.py
仅Python 3标准库；随机固定种子。结果为条件模拟，非某代实际技术精度。

日影层：
纬φ35°、黄赤交角23.7°、太阳黄经均速360/365.2422°/日。
真实至点日t=0仅生成真值；观测窗口以预测日+7为中心，前后各21日。
天气Markov p晴=.5，ρ=.75；每次试验沿用同一晴天掩码。
A: 钟表每天取正午，但每天真太阳时误差σ20min。
B: 同一天上午下午各在±90min附近读到等影时刻，钟表共同偏移相消；
   两次过等影点的时刻误差来自竖表相对影长读数误差（用dL/dt换算）。
C: 在B外再随机丢弃35%不能同时完成早晚读数的晴天。
三者正午影长测量噪声使用同一组随机数；拟合失败计入全部试验分母。
注意：B是在短时太阳赤纬变化可忽略、表杆始终竖直、上午下午等影几何对称的
近似仪器，真实精测需改正赤纬一日内变化（equation of noon）；脚本不是实物性能证明。

阴历/节气层：
月相Δλ=(λMoon−λSun)mod360是相对量；对二者同时+任意常数Δ不变。
只有额外测得月亮的固定星座黄经，才能连同月日黄经差独立估算太阳黄经。
为测试信息增量，采用独立正态角测误差：月亮宿位σ3°、月日黄经差σ5°；
设太阳影子单独至点估计σ2.8天、独立测得节气时刻σ2天；
这几个σ全是预先设定的示例，不是古代仪器误差的实测值。
若节气直接由被检验的太阳模型计算，不允许当作额外独立证据融合。
"""
import math
import random

PHI=math.radians(35.)
EPS=math.radians(23.7)
W=2*math.pi/365.2422
N_TRIAL=2500


def gnomon(day, minutes_from_true_noon):
    decl=math.asin(math.sin(EPS)*math.cos(W*(day+minutes_from_true_noon/1440)))
    h=math.pi*minutes_from_true_noon/720.
    up=math.sin(PHI)*math.sin(decl)+math.cos(PHI)*math.cos(decl)*math.cos(h)
    return math.sqrt(1-up*up)/up


def vertex(obs):
    if len(obs)<6: return None
    xx=[x for x,_ in obs]
    if max(xx)-min(xx)<10: return None
    matrix=[[0.]*4 for _ in range(3)]
    for x,y in obs:
        p=[1.,x,x*x]
        for i in range(3):
            for j in range(3):matrix[i][j]+=p[i]*p[j]
            matrix[i][3]+=p[i]*y
    for i in range(3):
        q=max(range(i,3),key=lambda j:abs(matrix[j][i]))
        if abs(matrix[q][i])<1.e-10:return None
        matrix[i],matrix[q]=matrix[q],matrix[i]
        v=matrix[i][i]
        for c in range(i,4):matrix[i][c]/=v
        for r in range(3):
            if r!=i:
                v=matrix[r][i]
                for c in range(i,4):matrix[r][c]-=v*matrix[i][c]
    b,c=matrix[1][3],matrix[2][3]
    if c>=0:return None
    xstar=-b/(2*c)
    if not min(xx)<=xstar<=max(xx):return None
    return 7+xstar


def compare_equal_shadows(sigma_shadow, seed):
    rng=random.Random(seed)
    sums={m:[0,0,0,0] for m in ('clock','equal','equal_extra_cloud')}
    for trial in range(N_TRIAL):
        weather=rng.random()<.5
        obs={m:[] for m in sums}
        for x in range(-21,22):
            day=7+x
            if x!=-21:
                p=.875 if weather else .125
                weather=rng.random()<p
            clockerror=rng.gauss(0,20)
            L90=gnomon(day,90.)
            slope=(gnomon(day,90.2)-gnomon(day,89.8))/.4
            crossingSD=sigma_shadow*L90/slope
            # Both crossings use one clock on the same date; common offset cancels:
            equal_error=(rng.gauss(0,crossingSD)+rng.gauss(0,crossingSD))/2.
            own_noon_shadow_error=rng.gauss(0,sigma_shadow)
            availability=rng.random()<.65
            if weather:
                for method,offset,usable in [
                    ('clock',clockerror,True),
                    ('equal',equal_error,True),
                    ('equal_extra_cloud',equal_error,availability)]:
                    if not usable:continue
                    measured=max(1.e-10,gnomon(day,offset)*(1+own_noon_shadow_error))
                    estimated_decl=math.degrees(PHI-math.atan(measured))
                    obs[method].append((x,estimated_decl))
        for method in sums:
            est=vertex(obs[method])
            sums[method][0]+=len(obs[method])
            if est is not None:
                sums[method][1]+=1
                sums[method][2]+=abs(est)<=3
                sums[method][3]+=abs(est)
    print("shadow_sigma",sigma_shadow,"N",N_TRIAL)
    for method,v in sums.items():
        print(method,{"mean_records":round(v[0]/N_TRIAL,2),
                      "valid_pct":round(100*v[1]/N_TRIAL,2),
                      "success_pm3_pct":round(100*v[2]/N_TRIAL,2),
                      "conditional_MAE_days":round(v[3]/v[1],2) if v[1] else None})


def fusion():
    rng=random.Random(20261102)
    n=100000
    omega_deg=360/365.2422
    solar_sd=2.8
    lunar_sd=math.hypot(3.,5.)/omega_deg
    term_sd=2.0
    sums={key:[0.,0.,0.] for key in
          ("shadow","phase_only","shadow_plus_lunar_star","shadow_plus_independent_term",
           "all_independent")}
    for _ in range(n):
        solar=rng.gauss(0,solar_sd)
        moon=rng.gauss(0,lunar_sd)
        term=rng.gauss(0,term_sd)
        estimates={
           "shadow":solar,
           "phase_only":solar,  # invariance, no absolute solar longitude from phase alone
           "shadow_plus_lunar_star":
              (solar/solar_sd**2+moon/lunar_sd**2)/(1/solar_sd**2+1/lunar_sd**2),
           "shadow_plus_independent_term":
              (solar/solar_sd**2+term/term_sd**2)/(1/solar_sd**2+1/term_sd**2),
           "all_independent":
              (solar/solar_sd**2+moon/lunar_sd**2+term/term_sd**2)/
              (1/solar_sd**2+1/lunar_sd**2+1/term_sd**2)
        }
        for name,e in estimates.items():
            s=sums[name]
            s[0]+=abs(e)
            s[1]+=abs(e)<=3
            s[2]+=e*e
    print("lunar_star_plus_elongation_sigma_days",round(lunar_sd,3),
          "synodic_year_drift_days",
          round(365.2422-12*29.53059,5))
    for name,s in sums.items():
        print(name,{"MAE_days":round(s[0]/n,3),
                    "within_3days_pct":round(100*s[1]/n,2),
                    "RMSE_days":round(math.sqrt(s[2]/n),3)})
    print("MOON PHASE ONLY: simultaneous shift of sun and moon longitude leaves phase unchanged.")
    print("TERM OBSERVATIONS: must be independently observed, not calculated from shadow estimate.")


if __name__=="__main__":
    for level in (.01,.05):
        compare_equal_shadows(level,20261101+round(level*10000))
    fusion()
    print("PASS: hypotheses are conditional and need historic calibration / real ephemerides.")
