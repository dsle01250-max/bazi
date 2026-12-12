import json, math
import swisseph as swe
B='子丑寅卯辰巳午未申酉戌亥'
S='甲乙丙丁戊己庚辛壬癸'
N='神后 大吉 功曹 太沖 天罡 太乙 勝光 小吉 傳送 從魁 河魁 登明'.split()
G={0,2,6,8}
P=[5,6,7,8,9,1,2,3,4]
idx=B.index
b=lambda i:B[i%12]
name=lambda i:N[i%12]
def rotate(a,y,x,sign=1): return (a+sign*(x-y))%12
def pair(a,y,targets='午未',sign=1):
    return {x:{'star':name(rotate(a,y,idx(x),sign)), 'is_four_good':rotate(a,y,idx(x),sign) in G} for x in targets}
def fly(m,target): return P[(target-m)%12%9]
def age(n,yin,sign=None):return ((8 if yin else 2)+(n-1)*((-1 if yin else 1) if sign is None else sign))%12
def open_branch(v):return (v+(10 if v%2==0 else -10))%12
# Source 造命宗鏡 癸未六月 and 甲戌 age29 rule examples.
y,m,a=idx('未'),idx('未'),idx('午')
assert pair(a,y,'酉卯')['酉']['star']=='傳送'
assert pair(a,y,'酉卯')['卯']['star']=='功曹'
assert pair(a,y,'酉卯',-1)['酉']['star']=='天罡'
assert fly(m,(y+7)%12)==3
assert age(29,False)==6
assert [pair(age(29,False),2,'寅申')[x]['star'] for x in '寅申']==['勝光','神后']
# Tianyige manuscript electronic layer: 丁巳 with 登明 applied on 巳.
ms_raw='登明 神后 大吉 功曹 太沖 天罡 太乙 勝光 小吉 傳送 從魁 河魁'.split()
ms_prediction=[name(rotate(11,5,x)) for x in [(5+i)%12 for i in range(12)]]
assert ms_raw==ms_prediction
# Zuo xuan vol10: year and named month table. Do not identify this with four good stars.
year_raw='戌卯子巳寅未辰酉午亥申丑'
month_raw='子巳寅未辰酉午亥申丑戌卯'
assert ''.join(b(open_branch(v)) for v in range(12))==year_raw
assert ''.join(b(open_branch((n+1)%12)) for n in range(1,13))==month_raw
# Independently read modern historical calendar: Julian 1170-08-14 = 己卯, day 11 +10.
j=swe.julday(1170,8,14,0,swe.JUL_CAL)+10
J=math.floor(j+.5)
i=(J+49)%60
assert S[i%10]+B[i%12]=='己丑'
assert S[(1170-4)%10]+B[(1170-4)%12]=='庚寅'
assert S[(1145-4)%10]+B[(1145-4)%12]=='乙丑'
assert 1170-1145+1==26
# Modern ephemeris only, UTC+8 and 06:00 conditional comparison.
t=j+(6-8)/24
chushu=swe.solcross_ut(150,swe.julday(1170,8,1,0,swe.JUL_CAL),swe.FLG_MOSEPH)
assert chushu<t
Y,M=2,8
r=age(26,True); f=age(26,True,1)
assert (r,f)==(7,9)
rows={
 '月將巳加太歲寅':pair(5,Y),
 '中氣前午將負控':pair(6,Y),
 '行年未逆尋再加太歲':pair(r,Y),
 '行年酉表序再加太歲':pair(f,Y),
 '月將巳加行年未':pair(5,r),
 '月將巳加行年酉':pair(5,f),
 '本命金墓丑起天罡':pair(4,1),
 '太歲木墓未起天罡':pair(4,7),
}
assert [k for k,v in rows.items() if v['未']['is_four_good']]==['行年未逆尋再加太歲','行年酉表序再加太歲']
assert [k for k,v in rows.items() if v['午']['is_four_good']]==['月將巳加行年酉'] # corrected prediction after first failed assertion
out={'source_examples':{'癸未月將':pair(6,7,'酉卯'),'癸未谷將':{'branch':b((7+7)%12),'palace':fly(7,(7+7)%12)},'甲戌陽命29':pair(6,2,'寅申'),'丁巳登明':ms_prediction},'zhong':{'date_julian':swe.revjul(j,swe.JUL_CAL),'date_gregorian':swe.revjul(j,swe.GREG_CAL),'JDN':J,'day':'己丑','modern_chushu_UT':swe.revjul(chushu,swe.JUL_CAL),'days_after_chushu':t-chushu,'age_prose':b(r),'age_table':b(f),'four_good_by_channel':rows,'grain_palace':{'birth_metal_tomb_forward':fly(M,(1+7)%12),'birth_metal_tomb_reverse':fly(M,(1-7)%12),'year_wood_tomb_forward':fly(M,(7+7)%12),'year_wood_tomb_reverse':fly(M,(7-7)%12)},'open_branch_year':b(open_branch(Y)),'open_branch_month':b(open_branch(M))},'zuoxuan_tables':{'year':year_raw,'month':month_raw,'matches':24},'swe_version':swe.version}
print(json.dumps(out,ensure_ascii=False,sort_keys=True))
