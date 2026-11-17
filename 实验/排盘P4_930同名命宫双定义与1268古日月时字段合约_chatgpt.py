#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P4: section-aware historical horoscope operator contract.

T1299 received text (Amoghavajra 759 / Yang Jingfeng 764) supplies 27*4
pada-to-12*9-sign mapping and an OTHER 28-lodge lunar-month/day lookup.
This standalone crosschecks existing J54 and Nov05 scripts, not a novel
rediscovery of those ancient tables. Niu (2015) supplies 930/1113/1268
transcriptions; source witnesses are NOT directly facsimile-verified.
This DOES NOT assert that a Tang lodge 'degree' used exactly 360/108 units.
"""
import json
from math import floor

# Transliterated canonical sign labels, T1299 original signs arranged Leo-first.
ROWS=[
 ('狮子',[('星',4),('张',4),('翼',1)]),
 ('室女',[('翼',3),('轸',4),('角',2)]),
 ('天秤',[('角',2),('亢',4),('氐',3)]),
 ('天蝎',[('氐',1),('房',4),('心',4)]),
 ('人马',[('尾',4),('箕',4),('斗',1)]),
 ('摩羯',[('斗',3),('女',4),('虚',2)]),
 ('宝瓶',[('虚',2),('危',4),('室',3)]),
 ('双鱼',[('室',1),('壁',4),('奎',4)]),
 ('白羊',[('娄',4),('胃',4),('昴',1)]),
 ('金牛',[('昴',3),('毕',4),('觜',2)]),
 ('双子',[('觜',2),('参',4),('井',3)]),
 ('巨蟹',[('井',1),('鬼',4),('柳',4)])]
X28=list('虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女')
STEMS='甲乙丙丁戊己庚辛壬癸'
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
SIGNS=[sign for sign,_ in ROWS[8:]]+[sign for sign,_ in ROWS[:8]]

def quarter_grid():
    return [(sign,lodge) for sign,members in ROWS[8:]+ROWS[:8]
            for lodge,part in members for _ in range(part)]
def lodge_to_signs(lodge):
    return list(dict.fromkeys(sign for sign,star in quarter_grid() if star==lodge))
def candidate_sign_from_lodge_degree(lodge,local_deg):
    # HYPOTHESIS ONLY: one 27-lodge unit uniformly occupies 13deg20m.
    assert 0<=local_deg<40/3
    q=floor(local_deg/(10/3))
    matches=[sign for sign,star in quarter_grid() if star==lodge]
    assert len(matches)==4
    return matches[q]
def tang_month_table(month,day):
    assert 1<=month<=12 and 1<=day<=30
    # T1299 months each reset; includes 牛: 28-slot cycle.
    return X28[(2*(month-1)+(day-1))%28]
def gan_zhi_day(jdn):
    ix=(jdn+49)%60
    return STEMS[ix%10]+BRANCHES[ix%12]
def jdn_julian(y,m,d):
    a=(14-m)//12
    Y=y+4800-a; M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def wuxu_month(year_stem,month):
    first=((year_stem%5)*2+2)%10
    return STEMS[(first+month-1)%10]+BRANCHES[(month+1)%12]
def wushu_hour(day_stem,hour_branch):
    idx=BRANCHES.index(hour_branch)
    return STEMS[(2*(day_stem%5)+idx)%10]+hour_branch

def test():
    grid=quarter_grid()
    assert len(ROWS)==12 and len(grid)==108
    assert all(sum(parts for _,parts in b)==9 for _,b in ROWS)
    from collections import Counter
    cnt=Counter(star for _,star in grid)
    assert len(cnt)==27 and set(cnt.values())=={4} and '牛' not in cnt
    assert len(X28)==len(set(X28))==28 and '牛' in X28
    assert lodge_to_signs('角')==['室女','天秤']
    assert candidate_sign_from_lodge_degree('角',6)=='室女'
    assert candidate_sign_from_lodge_degree('角',8)=='天秤'
    assert lodge_to_signs('房')==['天蝎']
    assert lodge_to_signs('尾')==['人马']
    assert lodge_to_signs('氐')==['天秤','天蝎']
    assert tang_month_table(9,9)=='箕'
    assert tang_month_table(12,25)=='角'
    assert tang_month_table(9,29)=='翼'
    assert [tang_month_table(1,d) for d in (1,2,28,29,30)]==['虚','危','女','虚','危']
    assert gan_zhi_day(jdn_julian(930,10,3))=='己巳'
    assert gan_zhi_day(jdn_julian(1113,1,14))=='戊申'
    assert gan_zhi_day(jdn_julian(1113,1,15))=='己酉'
    assert (jdn_julian(1268,8,6),gan_zhi_day(jdn_julian(1268,8,6)))==(2184413,'丙午')
    assert wuxu_month(4,6)=='己未' # 戊辰年，六月
    assert wushu_hour(2,'亥')=='己亥' # 仅后世五鼠遁候选；非1268抄录时干
    records=[
      {'witness':'P.Ch.4071','section':'§2 推五星行度宫宿善恶','target':'命宮',
       'input':'太阳在角八度', 'operator':'27×4宿足->12×9宫，角内8度均分候选',
       'predicted':'天秤','attested_by_Niu2015':'水星生后三日入命宫; 太阳角八度',
       'status':'conditional; original lodge-degree scheme unverified'},
      {'witness':'P.Ch.4071','section':'§4 命宮日','target':'命宮日',
       'input':'氐房宿中生者；房日兔','operator':'房宿->蝎宫',
       'predicted':'天蝎','attested_by_Niu2015':'氐房宿中生者，是天蝎宮',
       'status':'text label mapping, natal input generator unknown'},
      {'witness':'Japan 1113','section':'本命宿/本主宮','target':'本主宮',
       'input':'尾宿','operator':'尾宿->人马宫',
       'predicted':'人马','attested_by_Kotyk2018':'本命宿尾，本主宫人马',
       'status':'same-object internal match, not a new E3 holdout'},
      {'witness':'Japan 1268','section':'birth preface','target':'月柱/日柱/时支',
       'input':'戊辰年六月己未、廿六日丙午、时亥',
       'operator':'five-tiger+Julian JDN+five-rat CONDITIONAL',
       'predicted':'己未月/丙午日/己亥时候选',
       'attested_by_Niu2015':'己未月、丙午日、亥时；无己亥时干原墨',
       'status':'year number 六/五 conflict; five-rat historic usage not established'}
    ]
    assert records[0]['predicted']!=records[1]['predicted']
    report={
      'grid':'27 lodges x4=12 signs x9=108, excludes 牛',
      'lodge_house':{n:lodge_to_signs(n) for n in ['角','氐','房','尾']},
      'T1299_lunarmonth_day_28_cycle':{'9/9':tang_month_table(9,9),'12/25':tang_month_table(12,25)},
      'historical_counterlabels':{'930_9/9':'房日兔','1113_12/25':'尾宿'},
      'P4071_two_命宮_subsections':records[:2],
      'two_Japanese_witnesses':records[2:],
      'historical_day_gz':{'930-10-03':'己巳','1113-01-14':'戊申',
                          '1113-01-15':'己酉','1268-08-06':'丙午'},
      'limits':['received T1299 not autograph 759 manuscript',
                'Tang four-foot equal grid is a candidate for 角八度, not a proven historic angular scale',
                '28-table is not necessarily source for 930/1113 birth labels',
                'same-source field concordance not E3 blind validation',
                '1268 natal-palace original glyph and birthplace remain unverified']}
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':test()
