#!/usr/bin/env python3
# coding: utf-8
"""J56 core falsifiers: old Julian weekday, Sanskrit/Chinese/Japanese cycle phase, day-boundary model.
All inputs are transcribed historical dates or hypothetical branch parameters; do not claim ancient true ephemeris.
Run: python 实验/历推J56_840土曜儒略公历换算_27宿28宿错位_1113双日界负控_chatgpt.py
"""
import json

def jdn(y, m, d, calendar="julian"):
    a = (14-m)//12
    yy = y + 4800 - a
    mm = m + 12*a - 3
    base = d+(153*mm+2)//5+365*yy+yy//4 -32083
    if calendar == "julian":
        return base
    if calendar == "gregorian":
        return base -yy//100+yy//400+38
    raise ValueError(calendar)

WEEK=["月","火","水","木","金","土","日"]
WEEK_OLD = ["土","日","月","火","水","木","金","土"]
CH28="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split()
CH27=[name for name in CH28 if name!="牛"]
def label(seed, day, arr):
    return arr[(arr.index(seed)+day-1)%len(arr)]

def test():
    jd=jdn(840,2,7,"julian")
    assert jd==2027905
    assert jdn(840,2,11,"gregorian")==jd
    assert jd%7==5 and WEEK[jd%7]=="土"
    assert jdn(840,2,7,"gregorian")==2027901
    assert WEEK[jdn(840,2,7,"gregorian")%7]=="火" # proleptic Gregorian wrong date
    assert [WEEK[(jd+i)%7] for i in range(8)]==WEEK_OLD
    aligned={d:(label("室",d,CH27),label("室",d,CH28)) for d in range(1,31)}
    same=sum(a==b for a,b in aligned.values())
    first=next(d for d,(a,b) in aligned.items() if a!=b)
    assert same==24 and first==25 and aligned[25]==("女","牛")
    assert [aligned[d] for d in (28,29,30)]==[("室","危"),("壁","室"),("奎","壁")]
    assert [(d,label("虚",d,CH28)) for d in (1,2,27,28,29,30)]==[
        (1,"虚"),(2,"危"),(27,"牛"),(28,"女"),(29,"虚"),(30,"危")]
    assert [label("室",d,CH27) for d in (1,2,25,27,28,29,30)]==[
        "室","壁","女","危","室","壁","奎"]
    old=jdn(1113,1,14)
    new=jdn(1113,1,15)
    assert (old,new)==(2127595,2127596)
    assert (WEEK[old%7],WEEK[new%7])==("火","水")
    # Conditional 1113-01-15 02:00 Kyoto LMT, before hypothetical dawn:
    cases={
       "ganzhi_midnight_week_midnight":"己酉/水",
       "ganzhi_dawn_week_dawn":"戊申/火",
       "ganzhi_dawn_week_midnight":"戊申/水",
       "ganzhi_midnight_week_dawn":"己酉/火"
    }
    assert [k for k,v in cases.items() if v=="戊申/水"]==["ganzhi_dawn_week_midnight"]
    print(json.dumps({
       "model_type":"CONDITIONAL_E1_not_independent_840_manuscript",
       "840_julian":"0840-02-07",
       "840_gregorian":"0840-02-11",
       "JDN":jd,
       "weekday_sat":"土",
       "eight_days":[WEEK[(jd+i)%7] for i in range(8)],
       "wrong_unchanged_date_gregorian_weekday":"火",
       "same_seed_first_27_vs_28_mismatch_day":first,
       "same_seed_30_day_matched":same,
       "same_seed_day25_27_vs28":aligned[25],
       "same_seed_28_to30":{str(d):aligned[d] for d in [28,29,30]},
       "mainland_T1299_first_month":{str(d):label("虚",d,CH28) for d in [1,2,27,28,29,30]},
       "modern_Japan_27_model_first_month":{str(d):label("室",d,CH27) for d in [1,2,27,28,29,30]},
       "1113_julian_old_JDN":old,
       "1113_julian_next_JDN":new,
       "1113_conditional_cases":cases,
       "caveats":["1340s/1360s compilation is not dated 840 original manuscript",
                  "1113 02:00 local clock is explicit sensitivity assumption",
                  "the Japanese popular lunar-date table is modern not 1236 manuscript",
                  "a civil lunar date is not necessarily equal to astronomical tithi or physical lunar position"]
    },ensure_ascii=False,indent=2))
if __name__=="__main__":
    test()
