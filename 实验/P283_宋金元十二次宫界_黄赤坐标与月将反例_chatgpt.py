#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P283: Song/Jin/Yuan 12 mansion-local boundaries and typed zodiac counterexample.
Source E2 ancient text; P273 single-anchor held-out E1, P281 conditional 1281.
No dependencies except standard library. No claims of direct astrological origin.
"""
import csv,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(path):
    with (ROOT/path).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))
def mod12(a):return a%12
def sky(branch,m,h):return (branch+m-h)%12
def main():
    table=read("原证/P283_宋金元十二次同宿_版本与宿内度数_chatgpt.csv")
    widths=read("原证/P273_元史十二次_单锚11留出与版本差_chatgpt.csv")
    terms=read("原证/P276_元史四正盈缩_十二次相对历元条件日_chatgpt.csv")
    star=read("原证/P281_十二次双象限离散入宫_反方向负控_chatgpt.csv")
    assert len(table)==len(widths)==len(terms)==len(star)==12
    for r in table:
        s=float(r["Song_Guantian_WuZe_supplement_yellow_old"])
        j=float(r["Jin_Jinshi_yellow_old"])
        y=float(r["Yuan_Yuanshi_yellow_old"])
        assert s>j>y
        assert r["Song_provenance_witness"]=="Song77_WuZe_added_WuShiju_ChengXi_ZhangWenjin_absent"
        assert r["epoch_normalized_to_common_sky"]=="0"
    angles=[float(r["source_width_360deg"]) for r in widths]
    assert abs(sum(angles)-360)<1e-4
    assert 27.88<min(angles)<27.90 and 32.22<max(angles)<32.24
    e=[float(r["heldout_angle_error_360deg"]) for r in widths[1:]]
    rmse=math.sqrt(sum(x*x for x in e)/len(e))
    assert abs(rmse-.0085832325210)<1e-8
    assert max(map(abs,e))<.018
    cSong=4394034.57/12030
    ySong=4393880/12030
    cJin=1910293.053/5230
    yJin=1910224/5230
    cYuan,yYuan=365.2575,365.2425
    assert abs(cSong-365.25640648379)<1e-8
    assert abs(cJin-365.25679789675)<1e-8
    assert abs(cYuan-yYuan-.015)<1e-8
    lags=[]
    for t,st in zip(terms,star):
        assert t["palace"]==st["palace"]
        lag=float(st["A_elapsed_from_solstice_days"])-float(t["term_elapsed_solstice_days"])
        lags.append(lag)
    assert 2.26<min(lags)<2.28 and 6.80<max(lags)<6.83
    idx=next(i for i,x in enumerate(terms) if x["palace"]=="娵訾")
    assert float(terms[idx]["term_elapsed_solstice_days"])<60
    assert float(star[idx]["A_elapsed_from_solstice_days"])>60
    # During this conditional window the term-based general is 亥, fixed mansion general is 子.
    # At 午 hour on earthly 午: different first celestial positions by one branch.
    assert sky(6,11,6)==11 and sky(6,0,6)==0
    assert all(sky(k,11,6)==(sky(k,0,6)-1)%12 for k in range(12))
    print("P283 E1 PASS: 12/12 monotonic dynasty within-star changes")
    print("Song/Jin/Yuan C Y",[(cSong,ySong),(cJin,yJin),(cYuan,yYuan)])
    print("11 held-out RMSE modern degrees",rmse,"yellow widths",min(angles),max(angles))
    print("conditional 1281 star-vs-middle-qi lags days",min(lags),max(lags))
    print("六壬 rainy water example term general 亥(11) / mansion solar general 子(0)")
    print("all historical direct chart E4/E5 gates OPEN; late versions not retrojected")
if __name__=="__main__":main()
