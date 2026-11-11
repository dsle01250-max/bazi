#!/usr/bin/env python3
"""J32: fixed 930 P.4071 28-lodge phase vs independent 1862 Ise calendar.
All 1862 dates are MODERN GREGORIAN conversions of Japanese lunisolar dates,
not an assertion that Japan used the Gregorian calendar in 1862.
The 1862 original text has TWO fields: 月值宿 and 朔日宿+曜日.
"""
LODGES=tuple("角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split())
WEEKDAYS=("月","火","水","木","金","土","日")  # JDN % 7
# Source: 埼玉県立文書館寄託 小室家4031, 山口右兵衛 文久二年伊勢暦
# Transcription: https://komonjyo.net/isegoyomi10.html
MONTHS=(
    (1,(1862,1,30),"参","奎","木",20), # 甲申 0-based 60
    (2,(1862,3,1), "井","胃","土",50), # 甲寅
    (3,(1862,3,30),"鬼","昴","日",19), # 癸未
)
def jdn_julian(y,m,d):
    a=(14-m)//12; Y=y+4800-a; M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083
def jdn_gregorian(y,m,d):
    a=(14-m)//12; Y=y+4800-a; M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-Y//100+Y//400-32045
def day_lodge(J,base,shift=0):
    return LODGES[(LODGES.index("房")+J-base+shift)%28]
def test():
    anchor=jdn_julian(930,10,3)
    assert anchor==2061016 and anchor%7==6
    assert (anchor+49)%60==5
    expected=(2401171,2401201,2401230)
    jdns=[]
    for (month, western, monthly, solstice_day, weekday, day_gz), J in zip(MONTHS,expected):
        jj=jdn_gregorian(*western);jdns.append(jj)
        assert jj==J,(month,jj,J)
        assert day_lodge(jj,anchor)==solstice_day
        assert WEEKDAYS[jj%7]==weekday
        assert (jj+49)%60==day_gz
        print(month,western,jj,monthly,solstice_day,day_lodge(jj,anchor),weekday)
    assert [jdns[1]-jdns[0],jdns[2]-jdns[1]]==[30,29]
    assert [x[2] for x in MONTHS]==["参","井","鬼"]
    assert [LODGES.index(x[2]) for x in MONTHS]==[20,21,22]
    assert [x[3] for x in MONTHS]==["奎","胃","昴"]
    assert all(m!=d for _,_,m,d,_,_ in MONTHS)
    scores=[sum(day_lodge(j,anchor,k)==row[3] for j,row in zip(jdns,MONTHS))
            for k in range(28)]
    assert scores.count(3)==1 and scores.count(0)==27
    # Calendar-convention and one-day negative controls (not historical counter-witnesses).
    assert all(day_lodge(j+delta,anchor)!=row[3]
               for delta in (-1,1) for j,row in zip(jdns,MONTHS))
    assert [day_lodge(jdn_julian(*row[1]),anchor) for row in MONTHS]==["翼","角","亢"]
    assert all(day_lodge(jdn_julian(*row[1]),anchor)!=row[3] for row in MONTHS)
    print("PASS J32: THREE Japanese new-moon day lodges and weekdays match fixed 930 phase (3/3).")
    print("PASS J32: MONTH值宿=参→井→鬼 (+1 per lunar month), DAY朔宿=奎→胃→昴 (+30,+29 modulo 28).")
    print("PASS J32: phase sweep only one 3/3; ±1-day and Julian-label calendar-swap give 0/3.")
    print("LIMIT: 3 rows belong to ONE source; moon-month lodge is not same field as day-lodge.")
if __name__=="__main__":
    test()
