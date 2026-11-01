# -*- coding: utf-8 -*-
"""历法推理14：真实太阳—月球星历，月亮能否解除至点前后的太阳黄经二值性？

依赖: pip install pyswisseph numpy
运行: python 真实星历_日影月宿月日角距_至点二值解_20261101_chatgpt.py

方法：
- 2020—2026年夏至(太阳回归黄经90°)/冬至(270°)，各取-14,-7,-3,-1,+1,+3,+7,+14日，共112个真实天文条件；
- Swiss Ephemeris 2.10.03或兼容版，强制SEFLG_MOSEPH，无外部星历数据文件；太阳/月亮均为地心、日期黄道坐标，不是地表所见月球宿度；
- 只给估计器太阳赤纬及“是哪个至点”的季度定义，不给真实太阳黄经/至点日期/正负标记；
- 由delta=asin(sin(eps)*sin(lambda_sun))得到两个候选太阳回归黄经；
- 月相只有相对月日角时，在无月球绝对位置/历元的条件下存在共同旋转不变性，不能消掉二义性；
- 另假定独立测得月亮回归黄经及精确月日黄经差(注意：此角距是有条件的仪器测量假设，非肉眼月面亮度!)；
- 使用加噪月亮绝对黄经-加噪月日角距估计太阳黄经，选择更近的候选。
- ±1/3/7/14d的左右正负均衡，基线无任何额外侧别信息为50%；
- 月相45°粗分箱只是信息损失控制，不能等同于真实28宿不等宽宫界。
所有百分比都是依赖指定噪声、观测可得性条件的蒙特卡洛成功率，不能证明古人拥有这些测角精度。
"""
import math
import numpy as np
import swisseph as swe

FLAGS = swe.FLG_MOSEPH
YEARS = range(2020,2027)
SOLS = (90.0,270.0)
OFFSETS = (1,3,7,14)
TRIALS = 2500
RANDOM_SEED = 123

def signed_angle(x):
    return (x+180.)%360.-180.

def separation(a,b):
    return np.abs((np.asarray(a)-np.asarray(b)+180.)%360.-180.)

def longitude(jd, body):
    coords,ret = swe.calc_ut(jd,body,FLAGS)
    if not ret & swe.FLG_MOSEPH:
        raise RuntimeError("Moshier mode not confirmed: "+str(ret))
    return coords

def equinox_obliquity(jd):
    return swe.calc_ut(jd,swe.ECL_NUT,FLAGS)[0][0]

def root_solstice(year,target):
    center=swe.julday(year,6 if target==90 else 12,21,0)
    l,r=center-4,center+4
    y1=signed_angle(longitude(l,swe.SUN)[0]-target)
    y2=signed_angle(longitude(r,swe.SUN)[0]-target)
    assert y1<0<y2,(year,target,y1,y2)
    for _ in range(55):
        mid=(l+r)/2
        if signed_angle(longitude(mid,swe.SUN)[0]-target)<0:l=mid
        else:r=mid
    return (l+r)/2

def branch_solar(lambda_sun):
    """现代定气立春315°寅月；不是农历生月。"""
    return (2+int(((lambda_sun-315)%360)//30))%12

def dataset():
    rows=[]
    for year in YEARS:
        for target in SOLS:
            solstice=root_solstice(year,target)
            for side in (-1,1):
                for days in OFFSETS:
                    jd=solstice+side*days
                    sun=longitude(jd,swe.SUN)
                    moon=longitude(jd,swe.MOON)
                    eps=equinox_obliquity(jd)
                    decl=math.degrees(math.asin(
                         math.sin(math.radians(eps))*math.sin(math.radians(sun[0]))))
                    rows.append(dict(year=year,target=target,side=side,k=days,
                        jd=jd,sun=sun[0],moon=moon[0],moon_lat=moon[1],
                        eps=eps,decl=decl,elong=(moon[0]-sun[0])%360,
                        solar_month=branch_solar(sun[0])))
    assert len(rows)==112
    # 夏冬至前后14日仍然位于同一个节令月，故只用月建不能判至点前后。
    assert all(r["solar_month"]==branch_solar(r["target"]) for r in rows)
    return rows

def run(rows,decl_sigma=0,moon_sigma=3,elong_sigma=5,mode="numeric",
        n=TRIALS,seed=RANDOM_SEED,minimum_elongation=0):
    rng=np.random.default_rng(seed)
    successes={x:[] for x in OFFSETS}
    errors={x:[] for x in OFFSETS}
    observed_counts={x:0 for x in OFFSETS}
    for r in rows:
        dist=min(r["elong"],360-r["elong"])
        if dist<minimum_elongation:continue
        observed_counts[r["k"]]+=1
        if decl_sigma:
            d_obs=r["decl"]+rng.normal(0,decl_sigma,n)
        else:
            d_obs=np.full(n,r["decl"])
        x=np.clip(np.sin(np.deg2rad(d_obs))/
                  math.sin(math.radians(r["eps"])),-1,1)
        a=np.rad2deg(np.arcsin(x))
        c1=a%360
        c2=(180-a)%360
        if mode=="no_absolute_moon":
            # Δlambda only is invariant to joint shift of moon/sun; deliberately
            # no observation that breaks the symmetry. Balanced random baseline.
            ok=(rng.choice([-1,1],size=n)==r["side"])
            err=np.zeros(n)
        else:
            moon_observed=(r["moon"]+rng.normal(0,moon_sigma,n))%360
            if mode=="numeric":
                elong_observed=(r["elong"]+rng.normal(0,elong_sigma,n))%360
            elif mode=="eight_phase_bins":
                # eight 45° sections of true ecliptic elongation, bin midpoint.
                # NOT observable merely by naming visible quarter phases.
                elong_observed=(math.floor(r["elong"]/45)+.5)*45
            else:raise ValueError(mode)
            proxy=(moon_observed-elong_observed)%360
            choose_first=separation(c1,proxy)<=separation(c2,proxy)
            chosen=np.where(choose_first,c1,c2)
            pred_side=np.sign(signed_angle(chosen-r["target"]))
            tied=separation(c1,c2)<1e-6
            pred_side=np.where(tied,rng.choice([-1,1],size=n),pred_side)
            ok=pred_side==r["side"]
            err=separation(chosen,r["sun"])
        successes[r["k"]].append(np.mean(ok))
        errors[r["k"]].append(np.mean(err))
    return [(k,observed_counts[k],
         round(100*float(np.mean(successes[k])),2) if successes[k] else None,
         round(float(np.mean(errors[k])),3) if errors[k] else None)
        for k in OFFSETS]



def nearest_full_moon(solstice_jd):
    """真实星历搜索朔望定义Delta(lambdaMoon-lambdaSun)=180°的最近时刻。
    根搜索窗口±17天，避免把新月360°跳变误认为望月交点。
    """
    def phase_error(jd):
        moon=longitude(jd,swe.MOON)[0]
        sun=longitude(jd,swe.SUN)[0]
        return signed_angle((moon-sun)-180.)
    candidates=[]
    for i in range(-17,17):
        left=solstice_jd+i
        right=left+1
        a,b=phase_error(left),phase_error(right)
        if not (a<=0<=b and abs(b-a)<100):
            continue
        for _ in range(45):
            mid=(left+right)/2
            if phase_error(mid)<0:
                left=mid
            else:
                right=mid
        candidates.append((left+right)/2)
    assert candidates, "No full moon found in +/-17d"
    return min(candidates,key=lambda jd:abs(jd-solstice_jd))


def full_moon_annual_anchor_control():
    """独立月亮望月反推太阳黄经（假设精确望月瞬时和月球绝对位置）。
    用平均周年太阳速度外推至真实至点；报告模型误差而非仪器误差。
    真实至点仅用于定义对照目标，估算式无真实太阳黄经输入。
    """
    omega=360./365.2422
    rows=[]
    for year in YEARS:
        for target in SOLS:
            solstice=root_solstice(year,target)
            full=nearest_full_moon(solstice)
            moon_at_full=longitude(full,swe.MOON)[0]
            inferred_sun_at_full=(moon_at_full-180.)%360
            predicted_at_solstice=(inferred_sun_at_full+
                                   omega*(solstice-full))%360
            err=signed_angle(predicted_at_solstice-target)
            rows.append((year,int(target),round(full-solstice,3),
                         round(moon_at_full,3),round(err,3)))
    max_error=max(abs(r[-1]) for r in rows)
    mae=sum(abs(r[-1]) for r in rows)/len(rows)
    assert len(rows)==14 and max_error<.6
    print("14 solstices, closest full moon +/-days, moon longitude, annual extrapolation error:")
    for row in rows:print(row)
    print("fullmoon_model_errors",{"max_abs_deg":round(max_error,3),
          "mean_abs_deg":round(mae,3),
          "NOTE":"exact synodic opposition time and exact geocentric lunar tropical longitude assumed"})
    return rows


def main():
    print("Swiss Ephemeris:",swe.version,"flags=MOSEPH, N conditions=112, Monte Carlo N each=",TRIALS)
    data=dataset()
    for year in (2020,2026):
        for target in SOLS:
            ref=root_solstice(year,target)
            print("solstice",year,target,"UTC",swe.revjul(ref))
    params=[
      ("decl_exact+no_absolute_moon", dict(mode="no_absolute_moon")),
      ("decl_exact+moon_sigma3+elong_sigma5", dict(mode="numeric",moon_sigma=3,elong_sigma=5)),
      ("decl_exact+moon_sigma10+elong_sigma15",dict(mode="numeric",moon_sigma=10,elong_sigma=15)),
      ("decl_exact+moon_sigma3+eight_phase_bins",dict(mode="eight_phase_bins",moon_sigma=3)),
      ("decl_sigma0p1+moon_sigma3+elong_sigma5",dict(mode="numeric",decl_sigma=.1,moon_sigma=3,elong_sigma=5)),
      ("decl_sigma0p3+moon_sigma3+elong_sigma5",dict(mode="numeric",decl_sigma=.3,moon_sigma=3,elong_sigma=5)),
      ("decl_exact+moon_sigma3+elong_sigma5+elongation_min30",dict(mode="numeric",minimum_elongation=30)),
      ("decl_exact+moon_sigma3+elong_sigma5+elongation_min60",dict(mode="numeric",minimum_elongation=60)),
    ]
    for name,settings in params:
        print(name,run(data,**settings))
    full_moon_annual_anchor_control()
    assert all(branch_solar(r["sun"])==branch_solar(r["target"]) for r in data)
    print("PASS: 112 cases all same modern solar month as the corresponding solstice.")
    print("NOTE: 'moon mansion' here means a hypothetical accurately measured"
          " tropical moon longitude. Actual unequal-width 28 lodges require"
          " a separate stellar-frame transformation and independent observation.")
    print("NOTE: Both moon longitude and ecliptic elongation are model-generated"
          " observables; availability, lunar parallax, lunar latitude, and"
          " instrumental error correlations are not physically simulated.")
if __name__=="__main__":
    main()
