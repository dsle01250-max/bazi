"""Conditional textual reconstruction, not an empirical prediction model.
Sources: 筮篋理數日抄13/15, 造命宗鏡集2, 陳子性藏書3,
三台便覽通書正宗17, 周易參同契考異. See companion research note.
"""
import json
import swisseph as swe
B='子丑寅卯辰巳午未申酉戌亥'
C='甲辛丙乙庚丁'
PAIR=dict(zip(C,'庚乙丙辛甲丁'))
E=dict(zip(B,'水土木木土火火土金金土水'))
# 造命宗鏡集2: 乾 from 亥, 坎 from 丑; lines 1..6 bottom to top.
LAYOUT={'乾':('亥',['甲子','甲寅','甲辰','壬午','壬申','壬戌']),
        '坎':('丑',['戊寅','戊辰','戊午','戊申','戊戌','戊子'])}

def seat(start,year):return (B.index(year)-B.index(start))%6+1

def gold(a,t,d=-1,initial='甲'):return C[(C.index(initial)+d*(t-a))%6]

def flower(g,day):
    assert 1<=day<=30
    return C[(C.index(PAIR[g])+(day-1)//5)%6]

# Annual source examples; 巽 and 乙 use explicitly stated seat, not generated seats.
annual=[('宗鏡乾寅',seat('亥','寅'),6,'庚'),('筮篋乾丑',seat('亥','丑'),6,'乙'),
        ('陳氏巽丑初爻',4,1,'乙'),('陳氏巽丑上爻',4,6,'庚'),
        ('陳氏乙山寅年',4,1,'乙'),('三台艮巳',3,6,'乙'),('三台巳山巳年',2,6,'丙')]
annual_rows=[dict(example=n,seat=a,target=t,text=v,reverse=gold(a,t),forward=gold(a,t,1)) for n,a,t,v in annual]
assert all(r['reverse']==r['text'] for r in annual_rows)
# Chen's six 5-day windows explicitly enumerated. Two full rows are development, not blind tests.
monthly=[('陳氏子山子年','辛','乙庚丁甲辛丙'),('陳氏午山例年字不清','丙','丙乙庚丁甲辛')]
month_rows=[dict(example=n,annual=g,text=v,predicted=''.join(flower(g,d) for d in range(1,31,5))) for n,g,v in monthly]
assert all(r['text']==r['predicted'] for r in month_rows)
# Apply to 乾 from independent annual anchor, both named examples in the same compilation.
qian=[]
for year,day,text in [('丑',13,'乙'),('亥',8,'庚')]:
    a=seat('亥',year); g=gold(a,6)
    qian.append(dict(year=year,seat=a,najia=LAYOUT['乾'][1][a-1],gold=g,month_head=PAIR[g],day=day,flower=flower(g,day),text=text,
                     no_pair=C[(C.index(g)+(day-1)//5)%6],half_turn=C[(C.index(g)+3+(day-1)//5)%6]))
assert all(r['flower']==r['text'] for r in qian)
# Distinguish the other text's independently stated year->month->day address pipeline.
a=seat('亥','寅'); m=(a-1+7)%6+1
z={'year_seat':a,'month_seat':m,'month_mountain':gold(m,6),'month_hole':gold(m,3,1),
   'day28_mountain':gold(m,6,initial='乙'),'day28_hole':gold(m,3,initial='乙')}
assert z=={'year_seat':4,'month_seat':5,'month_mountain':'丁','month_hole':'庚','day28_mountain':'丙','day28_hole':'丁'}
# Same year and date, different mountain -> different local annual element.
local={}
for name,(start,lines) in LAYOUT.items():
    a=seat(start,'丑'); p=lines[a-1]; local[name]={'seat':a,'najia':p,'element':E[p[1]]}
# 土 longsheng versions: 武家 text uses fire/earth; 宗鏡 yellow-earth uses water/earth.
stages='長生 沐浴 冠帶 臨官 帝旺 衰 病 死 墓 絕 胎 養'.split()
life=lambda start,b:stages[(B.index(b)-B.index(start))%12]
life_rows={label:[life(start,b) for b in '丑丑寅寅'] for label,start in [('fire_earth','寅'),('water_earth','申')]}
assert life_rows['fire_earth']==['養','養','長生','長生']
# Nominal lunar phase labels from 參同契: same cycle, different phase origin.
fixed='庚丁甲辛丙乙'
assert fixed==C[4:]+C[:4]
# Modern physical comparison only; same instant for all labels, date frozen by IR135.
j=swe.julday(1517,12,25,4-8,swe.JUL_CAL)
sun=swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0]; moon=swe.calc_ut(j,swe.MOON,swe.FLG_MOSEPH)[0][0]
elong=(moon-sun)%360
out={'annual':annual_rows,'annual_scores':{d:sum(r[d]==r['text'] for r in annual_rows) for d in ('reverse','forward')},
     'monthly':month_rows,'qian':qian,'qian_scores':{d:sum(r[d]==r['text'] for r in qian) for d in ('flower','no_pair','half_turn')},
     'zongjing_other_pipeline':z,'same_year_local_elements':local,'life_stages':life_rows,'text_weight_sum':4*64,
     'fixed_phase_sequence':fixed,'wujia_nominal_fixed_label':fixed[2], 'wujia_rotated_label':qian[0]['flower'],
     'modern_elongation_deg':round(elong,6),'modern_comparison_UT_JD':j,'scope':'Electronic readings and related text examples; no historical blind test, no efficacy claim. Month label algorithm conditional on school/version.'}
print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
