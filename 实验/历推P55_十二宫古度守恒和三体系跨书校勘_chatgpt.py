#!/usr/bin/env python3
"""P55: equal old-degree palace division, three printed boundary songs and
1594 cross-epoch mismatch. stdlib only; imports FROZEN prior P48/P51.
No claim that web OCR is a verified scan of the original text.
"""
from pathlib import Path
import importlib.util, csv, sys
from decimal import Decimal as D

ROOT=Path(__file__).resolve().parents[1]
def load(path, name):
    spec=importlib.util.spec_from_file_location(name,path)
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj
P48=load(ROOT/"实验"/"历推P48_万历甲午十二次黄道区间复原.py","P48_FROZEN")
P51=load(ROOT/"实验"/"历推P51_古籍宿度宫界与等宫最小异判审计_chatgpt.py","P51_FROZEN")

# Source: 《三才图会·天文三》黄道宫次图, web E2/OCR transcription
SANCAI = dict(zip(
    ["星纪","玄枵","娵訾","降娄","大梁","实沈",
     "鹑首","鹑火","鹑尾","寿星","大火","析木"],
    [4,2,13,2,4,7,9,4,14,10,2,3],
))
def parse():
    b={name:(lodge,D(str(offset))) for name,lodge,offset in P48.BOUNDARIES}
    assert list(SANCAI)==list(P51.ZHANG)==list(b)
    rows=[]
    for name in SANCAI:
        branch,zl,zhang=P51.ZHANG[name]
        sb,sl,xing=P51.XING[name]
        lodge,wanli=b[name]
        assert branch==sb and zl==sl==lodge
        s=SANCAI[name]
        rows.append({
            "十二次":name,"宫支":branch,"过宫起点宿":zl,
            "三才图会整数宿内度":s,
            "张果星宗整数宿内度":zhang,
            "星学大成整数宿内度":xing,
            "1594黄道宿内古度":str(wanli),
            "三才与1594绝对差古度":str(abs(D(s)-wanli)),
            "三才张果是否同":int(s==zhang),
            "三才星学是否同":int(s==xing),
            "证据门禁":"三才网页E2转录；1594 P48冻结；非同历元"
        })
    assert len(rows)==12
    mae=sum(D(r["三才与1594绝对差古度"]) for r in rows)/D(12)
    assert abs(mae-D("0.3636833333333"))<D("0.0000001")
    assert sum(r["三才张果是否同"] for r in rows)==4
    assert sum(r["三才星学是否同"] for r in rows)==2
    return rows,mae

def historical_units():
    # 100分/古度；100秒/分（centesimal unit)
    target=D("365.2550")
    high=D("30.4380")
    low=D("30.4379")
    good=D(2)*high+D(10)*low
    corrupt=D(2)*high+D(10)*D("30.4979")
    assert good==target
    assert corrupt==D("365.8550") and corrupt-target==D("0.6000")
    assert D(12)*D("30")!=target
    assert target/D(12)==D("30.43791666666666666666666667")
    # Separate later 《古今律历考》 constant; never merge epochs
    assert D("365.2578")/D(12)==D("30.43815")
    # Some copies of 《星学大成》 OCR read 365.2050;
    # source reported as variant, algebraically NOT compatible.
    assert target-D("365.2050")==D("0.0500")
    return target,high,low,good,corrupt

def dates():
    # Gregorian calendar labels only. Do not treat conversion as
    # independent ancient Japanese lunar calendar verification.
    from datetime import date,timedelta
    assumed_gregorian_1113=date(1113,1,15)
    naive_epoch=assumed_gregorian_1113-timedelta(days=165428)
    assert naive_epoch==date(660,2,11)
    assert 222245-165428==56817
    # Sexagenary year names in the sixth lunar month:
    # 1984 甲子, 1268 戊辰, 1269 己巳.
    assert (1268-1984)%60==4
    assert (1269-1984)%60==5
    # 1268 = 文永五年; 1269 = 文永六年 (if correctly quoted).
    return naive_epoch

if __name__=="__main__":
    historical_units()
    naive=dates()
    rows,mae=parse()
    if "--csv" in sys.argv:
        writer=csv.DictWriter(sys.stdout,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    else:
        print("ALL_ASSERTIONS_PASS: 12 boundaries; 365.2550 closure; source variants")
        print("EQUAL_PALACE: 2*30.4380+10*30.4379 = 365.2550")
        print("OCR_49FEN: sum 365.8550 -> discrepancy +0.6000 ancient degrees")
        print("OTHER_RED_GRID: 365.2578/12 = 30.43815 old degrees")
        print("SANCAI MAE vs Wanli 1594 =",mae)
        print("SANCAI vs ZHANG 4/12; SANCAI vs XING 2/12")
        print("JAPAN 1113 Gregorian conditional epoch =",naive,
              "NOT an original calendrical convention proof")
        print("TWO_JAPAN_INTERVALS: 222245 - 165428 = 56817 days")
        print("CAVEAT: original engraved images not visually verified;")
        print("CAVEAT: 1268 戊辰 vs 文永六(1269) is an unresolved source-year conflict.")
