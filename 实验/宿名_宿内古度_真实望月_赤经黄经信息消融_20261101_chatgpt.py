# -*- coding: utf-8 -*-
"""历法推理17：历史非等宽赤道28宿的信息量消融（现代真实望月负控制）。

依赖：pyswisseph 2.10.x（Python模块名swisseph），Python3标准库。
运行：python 实验/宿名_宿内古度_真实望月_赤经黄经信息消融_20261101_chatgpt.py
读取：../数据/唐宋二十八宿宿度_原始转录与来源_20261101_chatgpt.json

重要限制：
- 历史宋崇宁/元至元宿度，经过各自周天总度归一成360°赤道角；
  为了实验只比较“分箱损失”，人为将角宿起点锚到现代每一日
  Spica(角宿一)的赤经，不声称唐宋每宿恒星真实边界至2026仍然准确！
- 只有一个标定锚，未逐宿以历史距星ID/实测历元重新推导完整宿界。
  此实验给的是在指定边界的“编码量化损失”，不是历史绝对星位误差。
- 宿名中点、宿内1古度、宿内四分之一古度的“测得精度”皆是假设；
  真实古仪器是否测到需独立文献或器具证据。
- 直接给模型精确月亮赤纬/黄赤交角与精确望月时刻，是乐观上限；
  真正的赤经单独并不足以恢复月球黄经。
- 望月定义取地心月日回归黄经差180°，时刻由现代星历筛选，
  这不是独立肉眼精确知道望月时刻的证据。
- 公转太阳月建采用现代回归节气立春315°起寅月，而不是农历生月。
"""
from __future__ import annotations
import json, math
from pathlib import Path
from statistics import mean
import swisseph as swe

FLAGS=swe.FLG_MOSEPH
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"数据"/"唐宋二十八宿宿度_原始转录与来源_20261101_chatgpt.json"
ORDER="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"
REGRESSION_COUNT=87


def signed(x:float)->float:
    return (x+180.)%360.-180.


def longitude(jd:float,body:int)->float:
    vals,flags=swe.calc_ut(jd,body,FLAGS)
    assert flags&swe.FLG_MOSEPH,flags
    return vals[0]


def moon_data(jd:float)->tuple[float,float,float,float,float]:
    ecl=longitude(jd,swe.MOON)
    eq,flags=swe.calc_ut(jd,swe.MOON,FLAGS|swe.FLG_EQUATORIAL)
    assert flags&swe.FLG_EQUATORIAL
    eps=swe.calc_ut(jd,swe.ECL_NUT,FLAGS)[0][0]
    spica,star_name,flags=swe.fixstar_ut("Spica",jd,FLAGS|swe.FLG_EQUATORIAL)
    assert flags&swe.FLG_EQUATORIAL
    return ecl,eq[0],eq[1],eps,spica[0]


def ra_dec_to_lon(ra:float,dec:float,eps:float)->float:
    a,d,e=map(math.radians,(ra,dec,eps))
    return math.degrees(math.atan2(
        math.sin(a)*math.cos(e)+math.tan(d)*math.sin(e),
        math.cos(a)))%360.


def ra_only_wrong_lon(ra:float,eps:float)->float:
    """故意强行假定月球黄纬=0；仅作负控制。"""
    a,e=map(math.radians,(ra,eps))
    return math.degrees(math.atan2(math.sin(a)/math.cos(e),math.cos(a)))%360.


def exact_full_moons()->list[float]:
    start=swe.julday(2020,1,1,0.)
    end=swe.julday(2027,1,1,0.)
    def err(t:float)->float:
        return signed(longitude(t,swe.MOON)-longitude(t,swe.SUN)-180.)
    jd,old=start,err(start)
    out=[]
    while jd<end:
        nxt=min(jd+.5,end)
        cur=err(nxt)
        if old<0<=cur and cur-old<20:
            lo,hi=jd,nxt
            for _ in range(45):
                mid=(lo+hi)/2
                if err(mid)>0:hi=mid
                else:lo=mid
            out.append((lo+hi)/2)
        jd,old=nxt,cur
    assert len(out)==REGRESSION_COUNT,len(out)
    return out


def month_branch(lambda_sun:float)->int:
    return (2+int(((lambda_sun-315.)%360.)//30.))%12


def encode_ra(ra:float,origin:float,widths:list[float],step_du:float|None,
              total_du:float)->tuple[int,float]:
    """返回(宿名索引, 重建赤经)。
    step_du=None -> only label, representative midpoint;
    step_du=0 -> exact within-mansion angle;
    step_du=1 or .25 -> nearest step in historical unit, clamped to bin.
    """
    x=(ra-origin)%360.
    start=0.
    for i,w in enumerate(widths):
        if i==len(widths)-1 or x<start+w:
            within=x-start
            if step_du is None:
                estimate=w/2.
            elif step_du==0:
                estimate=within
            else:
                step=step_du*360/total_du
                estimate=min(w,max(0.,round(within/step)*step))
            return i,(origin+start+estimate)%360.
        start+=w
    raise AssertionError("mansion lookup failed")


def summarize(events:list[dict],widths_du:list[float],total_du:float,
              step:float|None,moon_declination_known:bool=True)->dict:
    widths=[w*360./total_du for w in widths_du]
    assert abs(sum(widths)-360)<1e-9
    moonerrors,raerrors,mismatch=[],[],0
    mansions=set()
    for r in events:
        idx,recra=encode_ra(r["ra"],r["origin"],widths,step,total_du)
        mansions.add(idx)
        if moon_declination_known:
            predmoon=ra_dec_to_lon(recra,r["dec"],r["eps"])
        else:
            predmoon=ra_only_wrong_lon(recra,r["eps"])
        moonerrors.append(abs(signed(predmoon-r["moon"])))
        raerrors.append(abs(signed(recra-r["ra"])))
        predsun=(predmoon-180)%360
        mismatch+=month_branch(predsun)!=month_branch(r["sun"])
    return {
        "N":len(events),"observed_mansion_categories":len(mansions),
        "moon_longitude_MAE_deg":round(mean(moonerrors),4),
        "moon_longitude_RMSE_deg":round(math.sqrt(mean(e*e for e in moonerrors)),4),
        "moon_longitude_max_error_deg":round(max(moonerrors),4),
        "moon_RA_MAE_deg":round(mean(raerrors),4),
        "solar_30deg_month_mismatch":mismatch
    }


def theory_name_only(widths_du:list[float],total:float)->dict:
    w=[x*360/total for x in widths_du]
    # If true RA uniformly covers 360°, within each bin it is uniform:
    # E|error| = sum(w_i²/4)/360; max error = max(w_i)/2.
    return {"uniform_RA_name_only_MAE_deg":round(sum(v*v for v in w)/1440,4),
            "max_midpoint_error_RA_deg":round(max(w)/2,4),
            "narrowest_modern_RA_deg":round(min(w),4),
            "widest_modern_RA_deg":round(max(w),4)}


def main()->None:
    data=json.loads(DATA.read_text(encoding="utf-8"))
    order=data["mansion_order"]
    assert len(order)==28 and ORDER=="".join(order)
    tables={
        "宋崇宁赤道":data["tables"]["song_chongning_equatorial"],
        "元至元赤道":data["tables"]["yuan_zhiyuan_equatorial"]
    }
    full=exact_full_moons()
    events=[]
    for jd in full:
        moon,ra,dec,eps,origin=moon_data(jd)
        sun=longitude(jd,swe.SUN)
        assert abs(signed(moon-sun-180))<1e-6
        assert abs(signed(ra_dec_to_lon(ra,dec,eps)-moon))<1e-8
        events.append(dict(jd=jd,moon=moon,sun=sun,ra=ra,dec=dec,
                           eps=eps,origin=origin))
    print("swisseph",swe.version,"full moons:",len(events),
          "from 2020-01-01 to 2026-12-31; MOSEPH geocentric of-date")
    for name,t in tables.items():
        du=[float(t["widths_historical_du"][n]) for n in order]
        total=float(t["circle_total_historical_du"])
        assert abs(sum(du)-total)<1e-7
        print("\n",name,"source circle total",total,
              "name-only theoretical bound",theory_name_only(du,total))
        for label,step,known in [
            ("宿名/取中点（提供真月赤纬）",None,True),
            ("宿名+宿内1古度（提供真月赤纬）",1,True),
            ("宿名+宿内四分之一古度（提供真月赤纬）",.25,True),
            ("宿内精确赤经+真月赤纬",0,True),
            ("宿内四分之一古度+假定月球黄纬=0",.25,False)]:
            r=summarize(events,du,total,step,known)
            print(label,r)
        test=summarize(events,du,total,None,True)
        assert 3 < test["moon_longitude_MAE_deg"]<5
        exact=summarize(events,du,total,0,True)
        assert exact["moon_longitude_MAE_deg"]<1e-7
        quarter=summarize(events,du,total,.25,True)
        assert quarter["moon_longitude_MAE_deg"]<.15
    print("\nNEGATIVE CONTROL: evenly split 28 is NOT a historical mansion system.")
    total=365.2572
    eq=[total/28]*28
    print("Equal-width 28 name-only:",summarize(events,eq,total,None))
    print("Note: an equal-width system can have smaller quantization loss"
          " but remains historically false; information retention is"
          " NOT a provenance test.")
    print("PASS: 87 actual full-moon event positions, astronomical transform,"
          " historical-width input and output label tests.")


if __name__=="__main__":
    main()
