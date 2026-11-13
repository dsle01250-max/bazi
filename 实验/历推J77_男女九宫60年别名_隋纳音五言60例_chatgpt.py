#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J77 standard-library tests: S612 9-palace phase and scribal-copy gates;
Sui Xiao Ji 五行大义 "纳音数" direct generated values for all 60 ganzhi.
Depends on unmodified sibling J76 raw E2 transcription arrays.
NO "PASS" should be claimed from remote CI unless actually checked.
"""
import json
import runpy
from pathlib import Path
from math import lcm
PREV="历推J76_S612全60年九宫纳音_924并行反例_清三元负控_chatgpt.py"
SUI_TARGET={"子":"庚","午":"庚","丑":"辛","未":"辛",
            "寅":"戊","申":"戊","卯":"己","酉":"己",
            "辰":"丙","戌":"丙","巳":"丁","亥":"丁"}
SUI_TONE={1:"土",3:"火",5:"水",7:"金",9:"木"}

def sui_nayin(st,br,stems):
    target=SUI_TARGET[br]
    index=(stems.index(target)-stems.index(st))%10+1
    assert index in SUI_TONE,(st,br,index)
    return index,SUI_TONE[index]

def audit(prev):
    M,F,E=prev["M"],prev["F"],prev["E"]
    stems,branches=prev["STEMS"],prev["BRANCHES"]
    modeled,ganzhi,nayin_ref=prev["modeled"],prev["ganzhi"],prev["nayin_ref"]
    assert len(M)==len(F)==len(E)==60
    defects=[]; conservation_failures=[]
    for age in range(1,61):
        year=979-age; m,f=M[age-1],F[age-1]
        if (m,f)!=modeled(year):
            defects.append((age,year,m,f,*modeled(year)))
        if (m+f)%9!=3:
            conservation_failures.append((age,year,m,f))
    assert [i[0] for i in defects]==[11,20,30]
    assert [i[0] for i in conservation_failures]==[11,20]
    assert M[10]==M[9]==2 # age11 male copied age10
    assert F[19]==F[18]==1 # age20 female copied age19
    assert (M[29],F[29])==(M[30],F[30])==(5,7) # age30 copied age31
    # Age30 also repeats reign name 乾祐元年 of age31 (historical text, not coded).
    assert (M[14],F[14])==modeled(964)==(7,5)
    assert (M[15],F[15])==modeled(963)==(8,4)
    old_924=modeled(924); current_924=(5,7)
    assert old_924==(2,1) and current_924==(5,7)
    assert ((5-old_924[0])%9,(7-old_924[1])%9)==(3,6)
    assert (sum(current_924)%9)==(sum(old_924)%9)==3
    assert ganzhi(924)==ganzhi(984)=="甲申"
    assert modeled(984)==current_924
    assert all(modeled(y+180)==modeled(y) for y in range(900,1100))
    assert lcm(60,9)==180
    # A model that switches the phase of the whole 904-963 block cannot match
    # S612 retrospectively tabulated 919-963 records: all 45 rows differ.
    assert sum((M[age-1],F[age-1])!=modeled((979-age)+60)
               for age in range(16,61))==45
    generated=[]; mismatches=[]
    for i in range(60):
        st=stems[i%10]; br=branches[i%12]
        steps,elem=sui_nayin(st,br,stems)
        assert elem==prev["REF30"][i//2]==nayin_ref(1984+i)
        generated.append({"ganzhi":st+br,"words":steps,"element":elem})
    for age,transcribed in enumerate(E,1):
        y=979-age; key=ganzhi(y)
        steps,computed=sui_nayin(key[0],key[1],stems)
        if transcribed!=computed:
            mismatches.append({"age":age,"year":y,"ganzhi":key,
                               "transcribed":transcribed,"sui_generated":computed,
                               "sui_word_count":steps})
    assert [(x["year"],x["ganzhi"]) for x in mismatches]==[(925,"乙酉"),(924,"甲申")]
    assert E[53:57]==["木"]*4  # 925/924/water-pair, then 923/922/wood-pair
    assert all(ganzhi(y)==("甲申" if y%60==804%60 else "乙酉")
               for y in (804,805,864,865))
    return {
       "status":"PASS: local arithmetic and source-encoded values (E2, not manuscript E3)",
       "s612_pair_sum_conservation_rows":58,
       "s612_nonconserving_rows":conservation_failures,
       "s612_annual_cycle_anomalies":defects,
       "copy_adjacent_row_gates":3,
       "cross_manuscript_924": {"S2404_contemporary":current_924,
                                 "S612_retrospective":old_924,
                                 "offset_male_female_mod9":[3,6],
                                 "S612_model_984":modeled(984)},
       "S612_904_963_shifted_phase_model_failed_rows":45,
       "sui_generated_60_nayin_matches_reference":len(generated),
       "sui_jiashen":generated[20],"sui_yiyou":generated[21],
       "s612_nayin_disagreements":mismatches,
       "877_early_physical_control_years":[804,805,864,865],
       "limits":["S612/S2404 are scholarly edited transcripts; E3 original ink not autopsied",
                 "Late printed Sui-authored 五行大义 is a transmitted historical text, not a Sui manuscript",
                 "924 equals 984 in one scalar palace phase only; NOT a historical mistaken year claim",
                 "4 consecutive 木 may be pairwise copying; historical alternate variant is still open",
                 "877 almanac contains 784-877 year coverage, but specific 4 cells not verified",
                 "No direct E4 transmission or single E5 world ancestor established"]
    }

def main():
    previous=runpy.run_path(str(Path(__file__).resolve().with_name(PREV)))
    print(json.dumps(audit(previous),ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
