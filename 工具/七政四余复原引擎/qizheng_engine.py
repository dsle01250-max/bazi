#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
当代七政四余 天文复原引擎 (v0.2.2, 2026-06-23)
=================================================
用途：用现代星历，把"七政四余"的【天文层】复原为可计算的盘——
      实测七政(日月五星)+四余(罗计孛)位置 + 宫 + 庙旺(dignity) + 宿 + 命宫(真实上升)。
研究定位：演示"七政四余的天文骨架可用现代天文修复"(凭证10 / 备忘_七政四余历法基准)。
          ★ 这是【天文/历法复原】，非命运解读(守 CLAUDE.md §1/§2#1)：只输出天文事实(位置/宫/庙旺/宿)。

依赖：pip install ephem   (中文历可选 lunardate)
数据来源(全部源典/实测，无编造星坐标)：
  - 七政/命宫/四余位置：ephem 实测星历
  - 庙旺(本宫/旺/陷/落)：希腊化-巴比伦值，已四源重建(短文_七政四余庙旺同源；BPHS/Dorotheus/Ptolemy/Al-Biruni)
  - 宿(28宿)：张果星宗ch003"太阳行度"24节气→太阳宿度表 + 岁差校正(真实距星Spica校准≈4°)
  - 四余：罗睺/计都=月交点(降/升)、月孛=月远地点(mean elements)；紫炁=古义含混无对应天体→缺
已知限/待完善：
  - [已解决 v0.2] 宿"度级"：改用真实28距星黄道经直接定宿界，给"宿+入宿度"(替代旧段级节气表)
  - [已解决 v0.2] 岁差：距星黄经由 ephem 实算到盘历元，岁差自动精确(替代旧固定4°Spica初校)
  - [部分 v0.2] 紫炁：仍无对应天体(研究A级)。已补源典平均行度(张果ch003:29年一周天/顺/木之余)，
                但缺立成历元锚→默认仍标"缺"，按约定虚点计算需 ziqi_epoch 参数(见下方"紫炁"节注释)
  - 罗=Ketu/计=Rahu 标注依项目A级判定；此处计都=升交点、罗睺=降交点(位置)
  - 黄经为tropical(回归)；七政四余本以宿度(恒星)为骨，故另给宿列
"""
import ephem, math, datetime

SIGNS=['白羊','金牛','双子','巨蟹','狮子','室女','天秤','天蝎','人马','摩羯','宝瓶','双鱼']
ZHI=['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']
# 希腊化 dignity (已重建): 本宫domicile / 旺exaltation, 陷=本宫冲, 落=旺冲
DOM={'日':[4],'月':[3],'水':[2,5],'金':[1,6],'火':[0,7],'木':[8,11],'土':[9,10]}
EXA={'日':0,'月':1,'水':5,'金':11,'火':9,'木':3,'土':6}
# 28宿距星(真实恒星)：宿"度级"+岁差精确版。
# 距星现代认证=标准距星表(潘鼐《中国恒星观测史》/Needham SCC III/《仪象考成》系)；
# 坐标=各距星 J2000 赤道(RA°,Dec°)，运行时 ephem 实算到盘历元黄经(岁差自动精确)。
# 校验：角/氐/心/室/毕/星 六距星黄经复现研究已验证值(203.84/225.08/249.76/353.49/69.79/147.28)。
# 旧"张果太阳行度tropical表+固定4°岁差"为段级近似，已被本表取代(见 research-log/备忘_七政四余)。
DISTAR=[('角','αVir',201.298,-11.161),('亢','κVir',213.225,-10.274),
 ('氐','α²Lib',222.720,-16.042),('房','πSco',239.713,-26.114),
 ('心','αSco',247.352,-26.432),('尾','μ¹Sco',252.967,-38.048),
 ('箕','γ²Sgr',271.452,-30.424),('斗','φSgr',281.414,-26.991),
 ('牛','βCap',305.253,-14.781),('女','εAqr',311.918,-9.496),
 ('虚','βAqr',322.890,-5.571),('危','αAqr',331.446,-0.320),
 ('室','αPeg',346.190,15.205),('壁','γPeg',3.309,15.184),
 ('奎','ζAnd',11.835,24.267),('娄','βAri',28.660,20.808),
 ('胃','35Ari',40.864,27.707),('昴','17Tau',56.219,24.113),
 ('毕','αTau',68.980,16.509),('觜','λOri',83.784,9.934),
 ('参','ζOri',85.190,-1.943),('井','μGem',95.740,22.514),
 ('鬼','θCnc',127.897,18.094),('柳','δHya',129.413,5.704),
 ('星','αHya',141.896,-8.659),('张','υ¹Hya',147.867,-14.847),
 ('翼','αCrt',164.944,-18.299),('轸','γCrv',183.952,-17.542)]

def sgn(x): return int(x%360//30)
def zhi(s): return ZHI[(10-s)%12]
def dignity(p,s):
    if s in DOM[p]: return '庙'
    if s==EXA[p]: return '旺'
    if s in [(x+6)%12 for x in DOM[p]]: return '陷'
    if s==(EXA[p]+6)%12: return '落'
    return '平'
def distar_lons(ut):  # 28距星 of-date黄经(=J2000黄经+累积岁差),按黄经升序
    # 注:ephem.Ecliptic(body)默认返【J2000框架】黄经,不进动——对FixedBody和七政(ephem.Sun等)皆然
    #   (七政的RA/Dec是of-date,但Ecliptic转换默认落J2000)。距星这里手动加累积岁差ψ(IAU2006近似)
    #   放到of-date;七政侧在 chart() 的 L(b) 用 epoch=ut 取of-date,两者同框,宿指派才对任意历元正确。
    T=(ephem.julian_date(ut)-2451545.0)/36525.0      # 儒略世纪(自J2000)
    psi=(5028.796195*T+1.1054348*T*T)/3600.0          # 累积赤经岁差ψ(°),J2000→盘历元
    r=[]
    for nm,star,ra,dec in DISTAR:
        b=ephem.FixedBody(); b._ra=math.radians(ra); b._dec=math.radians(dec); b._epoch=ephem.J2000
        b.compute(ephem.J2000)                         # J2000黄经(固定)
        r.append((nm,(math.degrees(ephem.Ecliptic(b).lon)+psi)%360))
    return sorted(r,key=lambda t:t[1])
def xiu(lam,dl):  # 度级宿:返回"宿+入宿度",dl=distar_lons(ut)
    n=len(dl)
    for i in range(n):
        lo=dl[i][1]; hi=dl[(i+1)%n][1]; hi=hi if hi>lo else hi+360
        x=lam if lam>=lo else lam+360
        if lo<=x<hi: return f'{dl[i][0]}{x-lo:.1f}°入'
    return '?'

# ── 紫炁(四余之一)──────────────────────────────────────────────
# 研究A级结论：紫炁无对应天体。源典仅给"约定行度"，非物理星。
# 行度(一手)：张果星宗ch003"紫气二十九日行一度…二十九年一周天"(顺行)；
#             星命总括ch004/星学大成vol024"紫气=续木之余气,同木取断,一名景星"。
# 历元锚：本仓库12部OCR源典(张果星宗/星学大成等)经检索未见可用的紫炁立成
#         (某日↔紫炁宫度)；五星积日法(ch013)亦不含四余。故绝对黄经在本语料内
#         不可源典复原。→ 默认仍标"缺"；若日后得清晰立成锚,传 ziqi_epoch=(基准JD,该日紫炁黄经°)即按约定虚点算出,并标注来源。
ZIQI_RATE=1.0/29.0   # °/日, 顺行(张果ch003: 29日行一度)
def ziqi(ut, epoch):  # epoch=(jd0, lon0°) 或 None
    if not epoch: return None
    jd0,lon0=epoch
    return (lon0 + ZIQI_RATE*(ephem.julian_date(ut)-jd0))%360

def chart(Y,Mo,D,h,mi,lat,lon,tz,ziqi_epoch=None):
    ut=datetime.datetime(Y,Mo,D,h,mi)-datetime.timedelta(hours=tz)
    dl=distar_lons(ut)   # 28距星盘历元黄经(岁差精确),供度级定宿
    def L(b): return math.degrees(ephem.Ecliptic(b(ut), epoch=ut).lon)%360  # epoch=ut取of-date(回归)黄经:默认ephem.Ecliptic落J2000框架,古代历元差累积岁差(660≈18.7°/1094≈13°)。距星已用J2000+ψ放到of-date,故同框。
    out=[f"=== 当代七政四余复原盘(天文层) {Y}-{Mo:02d}-{D:02d} {h:02d}:{mi:02d} lat{lat} lon{lon} tz{tz:+d} ==="]
    out.append(f"{'曜':<3}{'黄经°':>8} {'宫':<5}{'地支':<3}{'庙旺':<3} 宿(度级·入宿度)")
    for p,b in [('日',ephem.Sun),('月',ephem.Moon),('水',ephem.Mercury),('金',ephem.Venus),
                ('火',ephem.Mars),('木',ephem.Jupiter),('土',ephem.Saturn)]:
        x=L(b); s=sgn(x); out.append(f"{p:<3}{x:>8.2f} {SIGNS[s]:<5}{zhi(s):<3}{dignity(p,s):<4}{xiu(x,dl)}")
    jd=ephem.julian_date(ut); d=jd-2451545.0
    node=(125.04452-0.0529537648*d)%360; ybo=((83.3532465+0.1114040803*d)+180)%360
    for nm,v in [('计都升交',node),('罗睺降交',(node+180)%360),('月孛远地',ybo)]:
        s=sgn(v); out.append(f"{nm:<8}{v:>8.2f} {SIGNS[s]:<5}{zhi(s):<3}{'':<4}{xiu(v,dl)}")
    zq=ziqi(ut,ziqi_epoch)
    if zq is None:
        out.append("紫炁: 无对应天体(研究A级); 源典行度=29年周天/顺/木之余气(张果ch003); 立成历元锚corpus未见 → 缺")
    else:
        s=sgn(zq); out.append(f"紫炁(约定虚点) {zq:7.2f} {SIGNS[s]:<5}{zhi(s):<3}{'':<4}{xiu(zq,dl)}  ※无天体,按源典行度+引用历元锚算")
    obs=ephem.Observer(); obs.lat=str(lat); obs.lon=str(lon); obs.date=ut
    lst=float(obs.sidereal_time()); eps=math.radians(23.4373); phi=math.radians(lat)
    asc=math.degrees(math.atan2(math.cos(lst),-(math.sin(lst)*math.cos(eps)+math.tan(phi)*math.sin(eps))))%360
    s=sgn(asc); out.append(f"命宫(真实上升) {asc:7.2f} {SIGNS[s]} {zhi(s)} 宿{xiu(asc,dl)}")
    return "\n".join(out)

if __name__=='__main__':
    print(chart(1990,6,15,12,0,39.9,116.4,8))

# ===== 样例输出(1990-06-15 12:00 北京, v0.2.1 度级宿) =====
# 日 83.95 双子申 平 觜0.4°入 ; 月 341.05 双鱼亥 平 危7.8°入 ; 水 65.26 双子申 庙 昴6.0°入 ;
# 金 48.52 金牛酉 庙 胃1.7°入 ; 火 10.93 白羊戌 庙 壁1.9°入 ; 木 105.95 巨蟹未 旺 井10.8°入 ;
# 土 294.18 摩羯丑 庙 斗14.1°入
# 计都升交 309.71 宝瓶子 牛5.8°入 ; 罗睺降交 129.71 狮子午 鬼4.1°入 ; 月孛远地 234.85 天蝎卯 氐9.9°入 ; 紫炁缺
# 命宫(真实上升) 171.67 室女巳 张16.1°入
# → 庙旺层全确定(火庙/木旺/土庙/金庙/水庙)；宿已升度级(入宿度)。
# ===== v0.2.1 修订(2026-06-03) =====
# [岁差框架修复] distar_lons 原用 ephem.Ecliptic(FixedBody) 返J2000固定黄经、不进动，
#   而七政(ephem.Sun等)为of-date → 错配(近2000<0.15°可忽略,古代历元全错)。
#   今改为 J2000黄经+累积岁差ψ(IAU2006)，距星与of-date七政同框，任意历元宿指派正确。
#   验证:2000冬至太阳=入尾13.8°(与律历志大衍历冬至入斗12度经岁差17.8°西移一致)；
#         1990样例入宿度较v0.2微移~0.14°(岁差),锚(J2000黄经)与庙旺不变。
# ===== v0.2.2 修订(2026-06-23) =====
# [七政of-date框架修复] L(b) 原用 ephem.Ecliptic(b(ut)) 取黄经,但ephem.Ecliptic默认返【J2000框架】
#   ——七政body的RA/Dec是of-date,Ecliptic转换却落J2000;距星(distar_lons)却已J2000+ψ放到of-date,
#   两侧错框。近2000年J2000≈of-date(1990样例<0.15°,故旧版未暴露),古代历元差累积岁差(660≈18.7°/
#   1094≈13°),宿度指派全错。今 L(b) 加 epoch=ut 取of-date,与距星同框,任意历元宿指派正确。
#   line 61 旧注"七政是of-date"误导(body是of-date但Ecliptic默认落J2000)一并订正。
#   验证:① 1990样例位移<0.15°、庙旺/宿不变(现代输出未破坏);
#         ② 660-02-15太阳of-date黄经=329.26°(符天历气首=雨水锚),与fuchanli_zhenpan.py修正lon()一致。
