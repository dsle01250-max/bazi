#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J96 immutable 660-02-16 first-day inclusive accumulation test.
Pure Python standard library. Source quotations and limitations are in the
J96 evidence ledger. Three historical documents are E2 scholarly copies;
this tests arithmetic, not whether they used the same original tables.
"""
import json

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

def jdn_jul(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jdn_greg(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045

def sexagenary(j):
    k=(j-jdn_greg(2000,1,1)+54)%60
    return STEMS[k%10]+BRANCHES[k%12],k

def accumulate(j,first,include_first=True):
    return j-first+(1 if include_first else 0)

def run():
    records=(
      ("Tenei1113",1113,1,15,165428,"己酉","Wed"),
      ("Engyo1240",1240,11,1,212105,"丙午","Thu"),
      ("Bunei1268",1268,8,6,222245,"丙午","Mon"),
    )
    epoch=jdn_jul(660,2,16)
    assert epoch==1962169
    assert jdn_greg(2000,1,1)==2451545
    assert sexagenary(epoch)==("壬寅",38)
    assert WEEKDAYS[epoch%7]=="Sun"
    outputs=[]
    for name,y,m,d,original,expect_gz,expect_weekday in records:
        j=jdn_jul(y,m,d)
        assert j-original==1962168, (name,j,original)
        assert accumulate(j,epoch)==original
        assert accumulate(j,epoch,False)==original-1
        gz,index=sexagenary(j)
        assert gz==expect_gz, name
        weekday=WEEKDAYS[j%7]
        assert weekday==expect_weekday
        assert (38+(original-1))%60==index
        assert (6+(original-1))%7==j%7
        outputs.append({"document":name,"jdn":j,"accumulation":original,
                        "jdn_minus_accum":j-original,
                        "mod60":original%60,"mod7":original%7,
                        "sexagenary":gz,"weekday":weekday})
    assert [o["jdn"] for o in outputs]==[2127596,2174273,2184413]
    assert outputs[1]["mod60"]==outputs[1]["mod7"]==5
    assert outputs[1]["sexagenary"]=="丙午" and outputs[1]["weekday"]=="Thu"
    assert 2174273-2127596==212105-165428==46677
    assert 2184413-2174273==222245-212105==10140
    # Ancient traditional label at 1113 02h under 03h change is Jan14 戊申.
    assert sexagenary(jdn_jul(1113,1,14))[0]=="戊申"
    assert sexagenary(jdn_jul(1113,1,15))[0]=="己酉"
    assert jdn_jul(1113,1,14)-165428==1962167  # mixed registers: false epoch
    # Alternative cutoff model 01h does NOT retain Jan14 at Jan15 02h.
    controls={"cutoff_01_matches_old_1113":2<1,"cutoff_03_matches_old_1113":2<3}
    assert controls=={"cutoff_01_matches_old_1113":False,
                      "cutoff_03_matches_old_1113":True}
    return {"status":"LOCAL_E1_PASS","epoch_JDN_first_included":epoch,
            "epoch_julian":"660-02-16","epoch_gz":"壬寅",
            "epoch_weekday":"Sunday","records":outputs,
            "ancient_1113_date_reg_differs_from_civil":True,
            "independence_limit":"E2 transcription not original manuscript E3",
            "cutoff_hypotheses":controls}

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
