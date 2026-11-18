#!/usr/bin/env python3
"""P59: source provenance, phase-duration impossibility, and Yuan period drift.
Uses FROZEN P58 Jupiter cycle. Stdlib only.
No numerical Jupiter longitude may be inferred without dated Sun longitude,
phase initial reference, historically verified stage tables, and lodge widths.
"""
from pathlib import Path
from decimal import Decimal as D
import importlib.util,csv,sys

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"实验"/"历推P58_木星总龟周余与分段守恒反例_chatgpt.py"
spec=importlib.util.spec_from_file_location("P58_FROZEN",SOURCE)
P58=importlib.util.module_from_spec(spec)
spec.loader.exec_module(P58)
ZONGGUI=D("398.8861")
YUAN=D("398.88")
assert P58.CYCLE==ZONGGUI
SAMPLES=(("1129_formal",171300,429,"103.8631"),
         ("930_natal_Julian_conditional",98848,247,"249.1333"),
         ("1531_anchor_Julian_conditional",318122,797,"135.7783"),
         ("1113_Japan_conditional",165428,414,"215.1546"),
         ("1268_Japan_conditional",222245,556,"390.3284"))

def yuan_period_control():
    # 元史卷55授时木星14段, truncated at hundredth-of-day precision.
    fu=D("16.86")*2
    direct=D(28)*8
    station=D(24)*2
    reverse=D("46.58")*2
    coarse=fu+direct+station+reverse
    assert coarse==YUAN
    # 元史部分逆段细尾数读46.58125; its add-up differs at
    # 0.0025 day from the tabulated 周日398.88 (rounding/grouping OPEN).
    fine=fu+direct+station+D("46.58125")*2
    assert fine==D("398.88250")
    assert ZONGGUI-YUAN==D("0.0061")
    assert (ZONGGUI-YUAN)*D(1440)==D("8.784")
    return coarse,fine

def editorial_models():
    # H_duration: interpret all rows and symmetric 夕...同上 as
    # independent durations, the minimal values already exceed period.
    assert D(2)*D(213)+D(2)*D(17)==D(460)>ZONGGUI
    q=P58.impossible_readings()
    assert q[1]==D("779.88210") and q[2]==D("979.8820")
    # H_cumulative_marker, common zero and monotone segment ends:
    # “顺213” then “留113” of 星学大成 cannot be consecutive end times;
    # 留213 of 图书集成 would give a zero-length station under this assumption.
    assert D(113)<D(213)
    assert D(213)-D(213)==D(0)
    # H_cumulative_position: 星学大成顺/留 both 17.76 old deg
    # is consistent with a station *position*, not proof of one.
    assert D("17.76")-D("17.76")==D(0)
    assert D("17.76")-D("17.16")==D("0.60")
    return True

def audit():
    yuan_period_control();editorial_models()
    data=[]
    for label,N,q_expected,r_expected in SAMPLES:
        q_z,r_z=P58.cycle(N)
        total=D(N)-D(74)
        q_y=int(total//YUAN)
        r_y=total-D(q_y)*YUAN
        assert q_z==q_y==q_expected
        assert r_z==D(r_expected)
        delta=r_y-r_z
        assert delta==D(q_z)*D("0.0061")
        data.append({
          "样本":label,"条件积日N":N,
          "总龟398_8861完整周数":q_z,"总龟周余日":str(r_z),
          "授时398_88完整周数":q_y,"仅替换周期后的周余日":str(r_y),
          "两周期周余差日":str(delta),
          "证据门禁":"同一条件N和减74，异历比较不是历史同历元实盘"
        })
    try:P58.absolute_jupiter_longitude(171300)
    except P58.HistoricalInputMissing:pass
    else:raise AssertionError("Do not return fabricated full Jupiter position")
    return data

if __name__=="__main__":
    rows=audit()
    if "--csv" in sys.argv:
        w=csv.DictWriter(sys.stdout,fieldnames=list(rows[0].keys()))
        w.writeheader();w.writerows(rows)
    else:
        print("ALL_ASSERTIONS_PASS")
        print("元史 coarse segment sum:",yuan_period_control()[0])
        print("元史 including reverse minute tails:",yuan_period_control()[1])
        for r in rows:
            print(r["样本"],"Zonggui",r["总龟周余日"],
                  "Yuan control",r["仅替换周期后的周余日"],
                  "difference",r["两周期周余差日"])
        print("SOURCE: 明万民英曰参以总龟算法; 钱如璧今本卷8无对应算段")
        print("NO fully-specified stage interpolation, initial planet phase, "
              "Sun longitude, or ancient Jupiter lodge.")
