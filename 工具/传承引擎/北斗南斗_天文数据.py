#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
中国南斗/北斗 真实天文数据 (v0.1, 2026-06-03)
==============================================
紫微化生成器(ziwei_gen)的14主星借**北斗七星+南斗六星**之名作**虚星**(安于农历12宫，与真位脱钩，
已证伪"紫微星=真月亮"N=4000)。本模块给出这两组星的**真实天文数据**，坐实 T6 判别器：
  ★北斗=拱极(circumpolar)授时星组(中国本土天文核心，斗柄指向定季)，**非黄道**；
  ★南斗=黄道**斗宿**(28宿之一，七政四余已纳)，近黄道、有升落；
  → 紫微"借黄道12宫架构 × 填本土拱极北斗虚星"=架构(外来黄道)与填充物(本土拱极)天文性质错配。

研究定位(守§1/§2)：真实恒星天文数据 + 拱极/黄纬计算，非命运解读。
坐标=J2000赤道(RA°,Dec°)，亮星实测值。依赖 ephem。
"""
import ephem, math

# 北斗七星(大熊座 Ursa Major)：传统名/现代名/J2000 RA°/Dec°/星等
BEIDOU = [
 ('天枢','αUMa Dubhe',   165.932,  61.751, 1.79),
 ('天璇','βUMa Merak',   165.460,  56.383, 2.37),
 ('天玑','γUMa Phecda',  178.458,  53.695, 2.44),
 ('天权','δUMa Megrez',  183.857,  57.033, 3.31),
 ('玉衡','εUMa Alioth',  193.507,  55.960, 1.77),
 ('开阳','ζUMa Mizar',   200.981,  54.925, 2.27),
 ('摇光','ηUMa Alkaid',  206.885,  49.313, 1.86),
]
# 南斗六星(人马座 Sagittarius = 斗宿)：传统名/现代名/J2000 RA°/Dec°/星等
NANDOU = [
 ('斗一','μSgr',         273.441, -21.059, 3.85),
 ('斗二','λSgr KausBor', 276.993, -25.421, 2.82),
 ('斗三','φSgr',         281.414, -26.991, 3.17),
 ('斗四','σSgr Nunki',   283.816, -26.297, 2.05),
 ('斗五','τSgr',         286.741, -27.671, 3.32),
 ('斗六','ζSgr Ascella', 285.653, -29.880, 2.60),
]

def ecl_lat_lon(ra, dec):                 # J2000赤道→黄道(黄纬,黄经)
    b = ephem.FixedBody(); b._ra=math.radians(ra); b._dec=math.radians(dec); b._epoch=ephem.J2000
    b.compute(ephem.J2000); e = ephem.Ecliptic(b)
    return math.degrees(e.lat), math.degrees(e.lon)%360

def circumpolar(dec, lat):                # 在纬度lat是否拱极(永不落):dec > 90-lat
    return dec > (90 - lat)

def report(lat=35.0):                      # lat=中原约35°N(洛阳/长安)
    out = [f"=== 中国南斗/北斗 真实天文数据 (J2000; 拱极判定@纬度{lat}°N) ==="]
    out.append("北斗七星(大熊座)——拱极授时星组：")
    out.append(f"  {'星':<3}{'现代名':<14}{'赤纬°':>7}{'黄纬°':>7}  拱极@%g°N"%lat)
    for nm, mod, ra, dec, mag in BEIDOU:
        lat_e, lon_e = ecl_lat_lon(ra, dec)
        out.append(f"  {nm:<3}{mod:<14}{dec:>7.1f}{lat_e:>7.1f}  {'✓拱极' if circumpolar(dec,lat) else '近拱极'}")
    out.append("南斗六星(人马座=斗宿)——黄道宿：")
    out.append(f"  {'星':<3}{'现代名':<14}{'赤纬°':>7}{'黄纬°':>7}  黄道宿?")
    for nm, mod, ra, dec, mag in NANDOU:
        lat_e, lon_e = ecl_lat_lon(ra, dec)
        out.append(f"  {nm:<3}{mod:<14}{dec:>7.1f}{lat_e:>7.1f}  {'黄道带' if abs(lat_e)<10 else '近黄道'}(斗宿)")
    # 关键对照
    bd_dec = sum(s[3] for s in BEIDOU)/7; nd_dec = sum(s[3] for s in NANDOU)/6
    bd_eclat = sum(abs(ecl_lat_lon(s[2],s[3])[0]) for s in BEIDOU)/7
    nd_eclat = sum(abs(ecl_lat_lon(s[2],s[3])[0]) for s in NANDOU)/6
    out.append(f"\n★对照：北斗 平均赤纬{bd_dec:+.0f}°(高纬·拱极) 平均|黄纬|{bd_eclat:.0f}°(远黄道) ‖ "
               f"南斗 平均赤纬{nd_dec:+.0f}°(南天) 平均|黄纬|{nd_eclat:.0f}°(贴黄道=斗宿)")
    out.append("  → 北斗=拱极授时(本土核心,斗柄定季,非黄道) ; 南斗=黄道斗宿(28宿,七政四余已纳)。")
    out.append("  → 紫微14主星借此二组之名作【虚星】安于农历12宫=借黄道宫架构×填本土拱极北斗(T6错配判别器)。")
    return "\n".join(out)

if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    print(report(35.0))
    print(f"\n[斗宿距星核对] 南斗φSgr黄经={ecl_lat_lon(281.414,-26.991)[1]:.2f}° (应≈qizheng斗距星280.18°,黄纬{ecl_lat_lon(281.414,-26.991)[0]:.1f}°)")
