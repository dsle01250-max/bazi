#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J74: pre-fixed 657 Jiuzhi epoch versus independent Dunhuang weekday+ganzhi.
Gregorian and Julian historical conversions NEVER silently merged.
Pure stdlib; E2 scholarly transcripts, not E3 firsthand manuscript glyphs.
"""
import json
from math import gcd
EPOCH_JDN=1961106
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
DAY_LORDS="月火水木金土日"
CASES=[
    ("BL S.1439v", "858年九月初六",2034731,"甲子","日","Kalinowski 1996 p65"),
    ("BnF P.3403","986年正月初一",2081237,"庚午","金","Deng Wenkuan 2025; lunar New Year JDN from Song calendar"),
    ("BnF P.3403","986年四月廿六",2081351,"甲子","日","Kalinowski 1996 p65"),
    ("BnF P.3403","986年六月初三",2081386,"己亥","日","Huang Yilong, Dunhuangben juzhu liri xintan; JDN inferred"),
    ("BnF P.2705","989年十月十六",2082611,"甲子","日","Kalinowski 1996 p65")]
def jdn(y,m,d,style):
    a=(14-m)//12;yy=y+4800-a;mm=m+12*a-3
    z=d+(153*mm+2)//5+365*yy+yy//4
    if style=="G":return z-yy//100+yy//400-32045
    if style=="J":return z-32083
    raise ValueError(style)
def inv(j,style):
    if style=="G":
        a=j+32044;b=(4*a+3)//146097;c=a-146097*b//4
        d=(4*c+3)//1461;e=c-1461*d//4;m=(5*e+2)//153
        year=100*b+d-4800+m//10
    elif style=="J":
        c=j+32082;d=(4*c+3)//1461;e=c-1461*d//4
        m=(5*e+2)//153;year=d-4800+m//10
    else:raise ValueError(style)
    month=m+3-12*(m//10)
    day=e-(153*m+2)//5+1
    return (year,month,day)
def gz(i):
    return STEMS[i%10]+BRANCHES[i%12]
def main():
    assert jdn(657,3,20,"J")==jdn(657,3,23,"G")==EPOCH_JDN
    out=[]
    for ms,dt,j,g,w,source in CASES:
        n=j-EPOCH_JDN;pred_g=gz((55+n)%60);pred_w=DAY_LORDS[n%7]
        assert pred_g==g and pred_w==w,(ms,dt,pred_g,pred_w,g,w)
        assert jdn(*inv(j,"G"),"G")==j and jdn(*inv(j,"J"),"J")==j
        assert (j+1)%7==0 if w=="日" else (j+1)%7!=0
        out.append({"manuscript":ms,"lunar_date":dt,"jdn":j,
            "julian":f"{inv(j,'J')[0]:04d}-{inv(j,'J')[1]:02d}-{inv(j,'J')[2]:02d}",
            "proleptic_gregorian":f"{inv(j,'G')[0]:04d}-{inv(j,'G')[1]:02d}-{inv(j,'G')[2]:02d}",
            "days_since_657":n,"mod60":n%60,"mod7":n%7,
            "mod420":n%420,"transcript_gz":g,"pred_gz":pred_g,
            "transcript_planet":w,"pred_planet":pred_w,"source":source})
    assert len(out)==5 and len(set(c[0] for c in CASES))==3
    # Three manuscripts' Sun-day jiazi records exactly align to a 420-day cycle.
    jz=[2034731,2081351,2082611]
    assert all((x-EPOCH_JDN)%420==125 for x in jz)
    assert (2081351-2034731)==420*111
    assert (2082611-2081351)==420*3
    # Within P.3403, a 35-day lag changes 甲子→己亥 while weekday remains Sunday.
    assert 2081386-2081351==35 and gz((0+35)%60)=="己亥"
    assert 2081351-2081237==114 and gz((6+114)%60)=="甲子"
    # P.3403 local sixth lunar month starts one civil day before Song court table.
    local_june1=2081386-2
    song_june1=local_june1+1
    assert gz((55+local_june1-EPOCH_JDN)%60)=="丁酉"
    assert gz((55+song_june1-EPOCH_JDN)%60)=="戊戌"
    assert inv(song_june1,"J")==(986,7,10)
    # 1996 printed table calls its dates Gregorian; their JDNs are actually JULIAN.
    false_gregorian_labels=[(858,10,16,2034731,4),
        (986,6,6,2081351,5),(989,11,17,2082611,5)]
    for y,m,d,j,offset in false_gregorian_labels:
        assert jdn(y,m,d,"J")==j
        assert jdn(y,m,d,"G")==j-offset
        assert (j-offset)%7 != 6 # not Sunday
    # 420=LCM(60,28): Song seven epochs, plus 28-xiu weekday alias.
    cycle=60*28//gcd(60,28)
    assert cycle==420
    xiu_names=["虚","奎","毕","鬼","翼","氐","箕"]
    week_lords=["日","木","月","金","火","土","水"]
    xiu_idxs=[11,15,19,23,27,3,7]
    assert all((11+60*k-1)%28+1==xiu_idxs[k] for k in range(7))
    assert [DAY_LORDS[(6+60*k)%7] for k in range(7)]==week_lords
    # Per Kalinowski's 12-row normalized new-moon comparison: 9/12 match, 3 near.
    longshou=["室","奎","胃","毕","井","柳","张","角","氐","心","斗","女"]
    xiuyao_newmoon=["室","奎","胃","毕","参","鬼","张","角","氐","心","斗","虚"]
    mismatch=[i+1 for i,(a,b) in enumerate(zip(longshou,xiuyao_newmoon)) if a!=b]
    assert mismatch==[5,6,12]
    print(json.dumps({"status":"PASS: no weekday/ganzhi phase fitted",
     "657_epoch_JDN":EPOCH_JDN,"five_transcribed_dated_records":out,
     "independent_manuscripts":3,"period_420_days":cycle,
     "jiazi_sunday_differences":[46620,1260],
     "P3403_lunar_june1_local_JDN":local_june1,
     "Song_lunar_june1_JDN":song_june1,
     "Kalinowski_1996_calendar_labels":"858/986/989 given as Gregorian, their JDN aligns with Julian",
     "lateSong_7_epochs":[{"k":k+1,"jiazi_weekday":week_lords[k],
                           "xiu":xiu_names[k]} for k in range(7)],
     "Longshou_vs_Xiuyao_normalized_12_month_exact_matches":9,
     "differences_months":mismatch,
     "limits":["The samples were selected by published scholarship; not a statistically blind random sample.",
      "Five dated rows come from only three physically separate manuscripts.",
      "P3403 June JDN partly reconstructed using its local lunar/cyclical date; manuscript page not autopsied.",
      "1996 scholarly PDF text accessible, page image screenshot blocked (403); BnF P3403 Gallica blocked (403).",
      "Song continuous 28-host weekdays, Xiuyao wangxiu, Longshou shuoxiu are different functions.",
      "Observed regional weekday use does not prove a direct Jiuzhi657→P3403 transmission or unique global invention.",
      "No remote GitHub Actions CI pass claimed."]},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
