#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
立成表 批量多年代生成 (lisheng_batch) v0.1
==========================================
对一组有意义的历元(太初/符天历/大衍历/宋/现代),各出一年逐旬七政四余+命宫立成。
复用 qizheng_lisheng_table.gen(DE422真值+四余平根+宿度of-date+命宫长安)。
依赖 skyfield+de422.bsp(同目录)。
"""
import sys, csv
import qizheng_lisheng_table as L
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass

EPOCHS = [(-104,'太初前104'), (660,'符天历660'), (729,'大衍历729'),
          (1094,'宋绍圣1094'), (2000,'现代2000')]
SIYU = ('计','罗','孛')

def write_csv(rows, path):
    with open(path, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f); hdr = ['JD','公历(proleptic)']
        for p,_ in L.BODIES: hdr += [f'{p}黄经', f'{p}宿']
        for p in SIYU: hdr += [f'{p}黄经', f'{p}宿']
        hdr += ['命宫黄经','命宫宿']; w.writerow(hdr)
        for jd, greg, cells in rows:
            r = [f'{jd:.0f}', greg]
            for c in cells: r += [f'{c[1]:.2f}', c[2]]
            w.writerow(r)

if __name__ == '__main__':
    print("=== 立成表批量多年代(逐旬·一年·DE422真值) ===")
    for Y, name in EPOCHS:
        jd0 = L.TS.utc(Y, 2, 1).tt           # 各历元年2月1日起(近似·立成起点)
        rows = L.gen(jd0, 365, 10)
        out = f'立成批量_{name}_逐10日_{len(rows)}行.csv'
        write_csv(rows, out)
        first = rows[0]
        qz = ' '.join(f"{c[0]}{c[2]}" for c in first[2][:7])
        print(f"  {name:<12} {first[1]} 起 {len(rows)}行 → {out}")
        print(f"     历元日七政: {qz}")
    print("→ 同一架构(DE422真位+宿度+命宫)×多年代:岁差使宿度逐代西移,可并比观进动。")
