#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J136 frozen J134 original-format predictions. NOT observations.
Takesako 2020 p19 supplies reconstructed 28 mansion origins.
No tuning. J135 first-month length=29, day30 is NOT a first-month day.
"""
from fractions import Fraction as Q
from decimal import Decimal,ROUND_HALF_UP
from pathlib import Path
import importlib.util,json

SEAL="历推J134_预注册1497正月16至30午夜黄经预测_J135不得调参_chatgpt.py"
MASK="历推J135_1497正月小月29天_封存预测有效样本掩码_chatgpt.py"
CIRCLE=Q("365.25")
BASE={
"斗":"272.94","牛":"296.94","女":"304.44","虚":"315.44",
"危":"325.69","室":"343.69","壁":"360.69","奎":"5.44",
"婁":"22.94","胃":"35.94","昴":"50.44","畢":"61.44",
"觜":"77.44","参":"78.44","井":"87.44","鬼":"117.44",
"柳":"120.44","星":"134.44","張":"141.44","翼":"160.44",
"軫":"179.44","角":"197.94","亢":"210.94","氐":"219.94",
"房":"235.94","心":"240.94","尾":"245.94","箕":"262.94"}
TRAIN={
1:("危","332.0368","6.3468"),2:("室","345.5629","1.8729"),
3:("室","358.8943","15.2043"),4:("奎","6.7443","1.3043"),
5:("奎","19.6129","14.1729"),6:("婁","32.2500","9.3100"),
7:("胃","44.6557","8.7157"),8:("昴","56.8300","6.3900"),
9:("畢","68.7729","7.3329"),10:("参","80.6243","2.1843"),
11:("井","92.6957","5.2557"),12:("井","104.9985","17.5585"),
13:("鬼","117.5327","0.0927"),14:("柳","130.2981","9.8581"),
15:("張","143.2957","1.8557")}
EXPECTED={
16:("張","15.0843"),17:("翼","9.5443"),18:("軫","4.2358"),
19:("軫","18.1586"),20:("亢","0.8129"),21:("氐","6.1986"),
22:("房","4.8158"),23:("尾","9.6643"),24:("箕","7.5129"),
25:("斗","12.1300"),26:("牛","2.5158"),27:("女","9.1700"),
28:("危","1.8429"),29:("危","15.5343")}
def load(name,file):
    path=Path(__file__).resolve().parent/file
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None:raise FileNotFoundError(path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
def recover(raw):
    a=Q(str(raw))%CIRCLE
    starts=sorted((Q(s),name) for name,s in BASE.items())
    precede=[(s,n) for s,n in starts if s<=a]
    if precede:origin,name=precede[-1]
    else:
        origin,name=starts[-1]
        origin-=CIRCLE
    return name,a-origin
def formatted(offset):
    v=Decimal(offset.numerator)/Decimal(offset.denominator)
    rounded=v.quantize(Decimal(".0001"),rounding=ROUND_HALF_UP)
    whole=int(rounded)
    minute,second=divmod(int((rounded-whole)*10000),100)
    return f"{rounded:.4f}",f"{whole}度{minute:02d}分{second:02d}秒"
def run():
    assert len(BASE)==28 and len(TRAIN)==15 and len(EXPECTED)==14
    for i,(name,lon,internal) in TRAIN.items():
        computed=recover(lon)
        assert computed==(name,Q(internal)),(i,computed)
    seal=load("j136_seal",SEAL)
    mask=load("j136_mask",MASK)
    registered=seal.run()["data"]
    assert mask.run()["valid_first_month_rows"]==14
    assert len(registered)==15 and registered[-1]["lunar_day"]==30
    results=[]
    for row in registered:
        day=row["lunar_day"]
        name,offset=recover(row["rounded_6dp_str"])
        frac,display=formatted(offset)
        if day<=29:assert (name,frac)==EXPECTED[day],(day,name,frac)
        results.append({
           "day_in_untouched_J134_seal":day,
           "corrected_civil_date":"正月"+str(day) if day<=29 else "二月初一",
           "eligible_for_first_month":day<=29,
           "sealed_chinese_longitude":row["rounded_6dp_str"],
           "predicted_mansion_from_modern_base":name,
           "predicted_within_mansion_4dp":frac,
           "predicted_degree_minute_second_base100":display,
           "observed_1497_manuscript_degree":None,
           "original_image_ref":None,"residual":None})
    assert sum(r["eligible_for_first_month"] for r in results)==14
    assert (results[2]["predicted_mansion_from_modern_base"],
            results[3]["predicted_mansion_from_modern_base"])==("軫","軫")
    assert (results[12]["predicted_mansion_from_modern_base"],
            results[13]["predicted_mansion_from_modern_base"])==("危","危")
    assert [results[i-16]["predicted_mansion_from_modern_base"] for i in (19,20)]==["軫","亢"]
    assert Q("197.94")>Q(registered[3]["rounded_6dp_str"])
    assert Q("210.94")<Q(registered[4]["rounded_6dp_str"])
    assert Q("240.94")-Q(registered[6]["rounded_6dp_str"])==Q("0.184243")
    return {"id":"J136_SEALED_PREDICTION_TO_MANUSCRIPT_FORMAT",
            "trained_format_regression_rows":len(TRAIN),
            "eligible_second_half_predictive_rows":len(EXPECTED),
            "actual_ancient_samples_read":0,
            "mansion_bases":"2020 scholarly reconstruction NOT original ink",
            "not_a_blind_historical_pass":True,
            "same_mansion_days":[[18,19],[28,29]],
            "days_19_to_20_midnight_mansion":"軫 to 亢 skipping 角",
            "day22_to_心_boundary_chinese_deg":0.184243,
            "J134_seal_modified":False,
            "remote_CI":"NOT_RUN",
            "predictions":results}
if __name__=="__main__":print(json.dumps(run(),ensure_ascii=False,indent=2))
