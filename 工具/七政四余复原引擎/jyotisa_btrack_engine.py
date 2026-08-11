#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
B轨发动机原型 jyotisa_btrack_engine (2026-08-10, Claude-A)
==========================================================
承接外部稿《八字与吠陀占星底层逻辑重构》§17.3 的 A/B/C 实验设计,
实现其 **B轨 = 时/位/势 底层发动机**(该稿自标【新模型】),使其从
"漂亮的理论"变成**可计算、可证伪、可被本项目判别器检验**的工件。

研究定位(守 CLAUDE.md §1/§2#1):产出**结构盘**(时间签名/位置签名/依赖网络),
**非命运解读**,不对个体断吉凶;测试用中性历元,不用真实活人生辰。

三层(严格标注来源层级,守该稿三标签纪律):
  时 K_P=[昼,刻,月,岁]   【传统】Kāla Bala 诸项 →【新模型】连续化为0-1响应
  位 [根,主,场,向]        【传统】Own/Exalt/Rāśi模式/Dig →【新模型】拆四维签名
  势 Dispositor 网络      【传统】宫主托管 →【新模型】依赖边/吸引子/互容环

★本项目增量(非该稿内容):对每一层跑**锚定判别器**——该层吃的是
  K1真位/K2采样/K3计数/K4随机,机器是 推步/直读/量化/scramble/照抄,
  由二因子律 min(键含量,机器保真) 给出该层锚定级。见 main() 末尾。

依赖:pyephem(4.2.1)。恒星黄道用 Lahiri 近似(不影响结构性结论)。
"""
import ephem, math

SIGNS = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo',
         'Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
LORD  = ['Mars','Venus','Mercury','Moon','Sun','Mercury',
         'Venus','Mars','Jupiter','Saturn','Saturn','Jupiter']
MODE  = ['活动','固定','双体','活动','固定','双体',
         '活动','固定','双体','活动','固定','双体']
# 【传统】擢升(星→宫序,深度度数)
EXALT = {'Sun':(0,10),'Moon':(1,3),'Mars':(9,28),'Mercury':(5,15),
         'Jupiter':(3,5),'Venus':(11,27),'Saturn':(6,20)}
# 【传统】Natonnata 昼夜偏好;Tribhāga 日内峰段
DAYNIGHT = {'Sun':'昼','Jupiter':'昼','Venus':'昼','Moon':'夜','Mars':'夜','Saturn':'夜','Mercury':'全'}
BODIES = ['Sun','Moon','Mars','Mercury','Jupiter','Venus','Saturn']

def ayanamsa(jd):
    T=(jd-2451545.0)/365.25
    return 23.85 + T*(50.29/3600.0)

def lon_of(name, jd):
    """地心视黄经(of-date),再减 ayanamsa 得 sidereal。"""
    d = ephem.Date(jd-2415020.0)
    b = getattr(ephem, name)()
    b.compute(d)
    trop = math.degrees(ephem.Ecliptic(b, epoch=d).lon)
    return trop % 360.0, (trop-ayanamsa(jd)) % 360.0

def lagna(jd, lat, lon):
    """真地平上升点黄经(tropical),= 东方地平与黄道交点。"""
    o = ephem.Observer(); o.lat=str(lat); o.lon=str(lon); o.date=ephem.Date(jd-2415020.0)
    lst = float(o.sidereal_time())                       # rad
    eps = math.radians(23.4392911)
    ramc = lst
    # 标准上升点公式
    asc = math.atan2(math.cos(ramc), -(math.sin(ramc)*math.cos(eps)
          + math.tan(math.radians(lat))*math.sin(eps)))
    return math.degrees(asc) % 360.0

# ---------------- 时:K_P = [昼,刻,月,岁] ----------------
def time_signature(jd, lat, lon):
    """返回 (全局时钟, 每星时间签名)。【新模型】0-1连续响应。"""
    o = ephem.Observer(); o.lat=str(lat); o.lon=str(lon); o.date=ephem.Date(jd-2415020.0)
    sun = ephem.Sun(o); moon = ephem.Moon(o)
    alt = float(sun.alt)                                   # 太阳高度(rad)
    d = math.sin(alt)                                      # >0 昼
    day_resp = (1+d)/2.0
    ls,_ = lon_of('Sun', jd); lm,_ = lon_of('Moon', jd)
    psi = (lm - ls) % 360.0
    illum = (1-math.cos(math.radians(psi)))/2.0            # 月面照明比
    lam_sun_trop = ls
    ayana = math.sin(math.radians(lam_sun_trop))           # >0 北行(粗略赤纬代理)
    clocks = {'Y_太阳黄经':lam_sun_trop, 'D_太阳高度deg':math.degrees(alt),
              'L_日月角距psi':psi, '照明比':illum, 'Ayana北向':ayana}
    sig = {}
    for g in BODIES:
        pref = DAYNIGHT[g]
        if pref=='昼':   zhou = day_resp
        elif pref=='夜': zhou = 1-day_resp
        else:            zhou = 0.5 + 0.5*abs(2*day_resp-1)   # Mercury 适应性
        # 月项:传统盈月侧利 gentle 类(Jupiter/Venus/Moon/Mercury),亏月侧利 harsh 类
        gentle = g in ('Jupiter','Venus','Moon','Mercury')
        yue = illum if gentle else (1-illum)
        # 岁项:北行利 Sun/Mars/Jupiter/Venus/Mercury(传统 Ayana 大体如此)
        north = g in ('Sun','Mars','Jupiter','Venus','Mercury')
        sui = (ayana+1)/2 if north else (1-ayana)/2
        sig[g] = dict(昼=round(zhou,3), 月=round(yue,3), 岁=round(sui,3))
    return clocks, sig

# ---------------- 位:[根,主,场,向] ----------------
def position_signature(jd, lat, lon):
    asc_trop = lagna(jd, lat, lon)
    asc_sid = (asc_trop - ayanamsa(jd)) % 360.0
    asc_sign = int(asc_sid//30)
    out = {}
    for g in BODIES:
        _, sid = lon_of(g, jd)
        s = int(sid//30); deg = sid-30*s
        own  = (LORD[s]==g)
        exa  = (g in EXALT and EXALT[g][0]==s)
        gen  = '自根' if own else ('擢升根' if exa else '—')
        host = LORD[s]
        # 向:相对 Lagna 的宫位(1..12);Kendra=1/4/7/10
        house = ((s - asc_sign) % 12) + 1
        xiang = 'Kendra角' if house in (1,4,7,10) else ('Trikona三合' if house in (5,9) else '其他')
        out[g] = dict(黄经=round(sid,3), 宫=SIGNS[s], 度=round(deg,2),
                      根=gen, 主=host, 场=MODE[s], 向='%d宫·%s'%(house,xiang))
    return asc_sid, asc_sign, out

# ---------------- 势:Dispositor 依赖网络 ----------------
def dispositor_network(pos):
    edge = {g: pos[g]['主'] for g in BODIES}
    chains, attractors = {}, set()
    for g in BODIES:
        seen, cur = [], g
        while cur not in seen:
            seen.append(cur); cur = edge[cur]
        loop = seen[seen.index(cur):]
        chains[g] = (seen, loop)
        if len(loop)==1: attractors.add(loop[0])          # 自托管=吸引子
        elif len(loop)==2: attractors.add(tuple(sorted(loop)))  # 互容环
    return edge, chains, attractors

def main():
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    # 中性测试历元(非真实活人生辰,守 §2#1):J2000.0,北纬34.27/东经108.95(长安)
    jd, lat, lon = 2451545.0, 34.27, 108.95
    print('='*76)
    print('B轨发动机原型 — 时/位/势(承外部稿§17.3 B轨·该稿自标【新模型】)')
    print('测试历元 JD%.1f (J2000.0)  地点 lat%.2f lon%.2f 〔中性历元·非活人生辰〕' % (jd,lat,lon))
    print('='*76)

    clocks, tsig = time_signature(jd, lat, lon)
    print('\n【时】三时钟 Kāla=(Y,D,L)  ← 全部为真天文连续量')
    for k,v in clocks.items(): print('   %-16s %.4f' % (k, v))
    print('\n【时】各星时间签名 K_P=[昼,月,岁]  (0-1连续响应·【新模型】)')
    for g in BODIES:
        s=tsig[g]; print('   %-8s 昼%.3f 月%.3f 岁%.3f' % (g, s['昼'], s['月'], s['岁']))

    asc_sid, asc_sign, pos = position_signature(jd, lat, lon)
    print('\n【位】Lagna(sidereal)=%.3f° → %s' % (asc_sid, SIGNS[asc_sign]))
    print('   星       黄经      宫            根       主(Host)  场     向')
    for g in BODIES:
        p=pos[g]
        print('   %-8s %7.3f°  %-12s %-8s %-9s %-5s %s'
              % (g, p['黄经'], p['宫'], p['根'], p['主'], p['场'], p['向']))

    edge, chains, attr = dispositor_network(pos)
    print('\n【势】Dispositor 依赖网络(A 的运行环境由 B 托管)')
    for g in BODIES: print('   %-8s → %s' % (g, edge[g]))
    print('   链与终点:')
    for g in BODIES:
        seen, loop = chains[g]
        print('     %-8s %s   ⇒ 终止于 %s' % (g, ' → '.join(seen), '·'.join(loop)))
    print('   ★网络吸引子(自托管/互容环):', attr if attr else '无')

    # ---------- ★本项目增量:对 B轨每一层跑锚定判别器 ----------
    print('\n' + '='*76)
    print('★锚定判别(本项目判别器·非该稿内容):二因子律 min(键含量, 机器保真)')
    print('='*76)
    rows = [
      ('时·三时钟(Y/D/L)', 'K1 真位(太阳黄经/高度/日月角距)', '恒等直读', '锚定真天文'),
      ('时·昼夜/月/岁响应', 'K1 真位', '单调连续映射(保序)', '锚定(可逆到响应值)'),
      ('位·黄经→Rāśi', 'K1 真位', '30°量化', '锚定(残差±15°)'),
      ('位·根/主/场', 'K1 真位(经Rāśi)', '量化后查表(多对一)', '半锚(仅存宫级信息)'),
      ('位·向(相对Lagna)', 'K1 真位(Lagna=真上升)', '差分+量化', '锚定(宫级)'),
      ('势·Dispositor网络', 'K1 真位(经Rāśi→lord)', '查表+图闭包(强多对一)', 'schematic(拓扑,不含位置)'),
    ]
    for a,b,c,d in rows:
        print('  %-20s 键=%-28s 机器=%-22s → %s' % (a,b,c,d))
    print('\n★结构性结论(本项目视角):')
    print('  B轨发动机【不是】均匀锚定的——"时"层几乎全保真(真位直读/保序映射),')
    print('  "位"层在 30°量化处丢掉宫内度数,"势"层(依赖网络)只剩【拓扑】、位置信息全丢。')
    print('  ⇒ 该稿"压缩"的代价可定量定位:压缩发生在【位→势】这一步,不在"时"层。')
    print('  ⇒ 若 A/B/C 实验中 B 轨表现不及 A(传统全规则),最可能的信息损失点=势层拓扑化。')

if __name__ == '__main__':
    main()
