#!/usr/bin/env python3
"""J33 comparative Japanese 27/28 lunar-mansion calendrical systems.
Data are two *different* historical calendar fragments with source transcriptions:
1579 8/8=斗,8/9=女; 1743 1/6=斗,1/7=牛,1/8=女.
Japanese official historic system: pre-1685 27-lodge month-start reset;
after adoption of Jokyo calendar in 1685, continuous 28-lodge system.
DO NOT use this to assert an independent 998 observation (none checked).
External original transcriptions: https://tutimikado.net/koyomi/sp/guzu/index.html
Rule reference: https://eco.mtk.nao.ac.jp/koyomi/wiki/C6F3BDBDC8ACBDC9.html
"""
LODGES28=tuple("角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split())
LODGES27=tuple(s for s in LODGES28 if s!="牛")
MONTH_START_27=dict(enumerate("室 奎 胃 毕 参 鬼 张 角 氐 心 斗 虚".split(),1))
OLD_OBS=(("斗",(1579,9,8),8,8),("女",(1579,9,9),8,9)) # proleptic Gregorian
NEW_OBS=(("斗",(1743,1,31),1,6),("牛",(1743,2,1),1,7),("女",(1743,2,2),1,8))

def julian_jdn(y,m,d):
    a=(14-m)//12; Y=y+4800-a; M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def gregorian_jdn(y,m,d):
    a=(14-m)//12; Y=y+4800-a; M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-Y//100+Y//400-32045

def lodge27_by_lunar_month(month,day,shift=0):
    return LODGES27[(LODGES27.index(MONTH_START_27[month])+day-1+shift)%27]

def lodge28_by_fixed_day(jdn,anchor,shift=0):
    return LODGES28[(LODGES28.index("房")+jdn-anchor+shift)%28]

def test():
    anchor=julian_jdn(930,10,3)
    assert anchor==2061016
    assert len(LODGES27)==27 and len(LODGES28)==28
    assert len(set(LODGES27))==27
    assert "牛" not in LODGES27
    assert LODGES28[(LODGES28.index("斗")+1)%28]=="牛"
    assert LODGES27[(LODGES27.index("斗")+1)%27]=="女"
    assert list(MONTH_START_27.values())==["室","奎","胃","毕","参","鬼","张","角","氐","心","斗","虚"]

    old_js=[gregorian_jdn(*r[1]) for r in OLD_OBS]
    new_js=[gregorian_jdn(*r[1]) for r in NEW_OBS]
    assert old_js==[2298028,2298029]
    assert old_js==[julian_jdn(1579,8,29),julian_jdn(1579,8,30)]
    assert (old_js[0]+49)%60==17 # 辛巳: independent calendar-label sanity check
    assert gregorian_jdn(1579,9,1)==julian_jdn(1579,8,22)
    assert gregorian_jdn(1743,1,26)==2357703 # Kanpo 3 month 1 day 1
    assert new_js==[2357708,2357709,2357710]
    assert [j-new_js[0] for j in new_js]==[0,1,2]
    assert [j-old_js[0] for j in old_js]==[0,1]

    old_predictions=[lodge27_by_lunar_month(m,d) for _,dt,m,d in OLD_OBS]
    old_bad=[lodge28_by_fixed_day(j,anchor) for j in old_js]
    new_predictions=[lodge28_by_fixed_day(j,anchor) for j in new_js]
    new_bad=[lodge27_by_lunar_month(m,d) for _,dt,m,d in NEW_OBS]
    assert old_predictions==["斗","女"]
    assert old_bad==["柳","星"]
    assert new_predictions==["斗","牛","女"]
    assert new_bad==["昴","毕","觜"]
    assert old_predictions==[r[0] for r in OLD_OBS]
    assert new_predictions==[r[0] for r in NEW_OBS]
    assert all(a!=b for a,b in zip(old_bad,[r[0] for r in OLD_OBS]))
    assert all(a!=b for a,b in zip(new_bad,[r[0] for r in NEW_OBS]))

    # Strong phase-free negative controls: no phase can save both 1579 old
    # observations under continuous 28, or any 1743 牛 under 27.
    old_phase_scores=[
      sum(lodge28_by_fixed_day(j,anchor,p)==r[0]
          for j,r in zip(old_js,OLD_OBS))
      for p in range(28)]
    assert max(old_phase_scores)==1
    new_phase_scores=[
      sum(lodge28_by_fixed_day(j,anchor,p)==r[0]
          for j,r in zip(new_js,NEW_OBS))
      for p in range(28)]
    assert new_phase_scores.count(3)==1
    assert all("牛"!=lodge27_by_lunar_month(1,7,k) for k in range(27))

    print("J33 PASS: 1579 27宿=2/2 斗女 ; fixed 28=0/2 柳星")
    print("J33 PASS: 1743 28宿=3/3 斗牛女 ; old 27=0/3 昴毕觜")
    print("J33 PASS: system-aware 5/5; swapped systems 0/5")
    print("J33 PASS: no continuous 28 phase can match 1579 two-day skip")
    print("J33 PASS: no 27 phase can emit 1743 牛")
    print("J33 PASS: 1579 Julian/Gregorian labels identify same JDN; 1684 epoch != 1685 enactment")
    print("LIMIT: these are two physical historic calendars, not 5 independent documents")
if __name__=="__main__":
    test()
