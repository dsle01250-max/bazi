# 增量备忘 20260623 — qizheng_engine 古代历元 J2000 框架 bug 修复

**作者**：Claude-A　**日期**：2026-06-23　**分支**：claude-a/work
**承接**：备忘_20260622_柱A深化_…精度自检抓出修正J2000框架bug（柱A `fuchanli_zhenpan.py` 自检抓出此 bug 并独立用 of-date 算法绕过+节气锚通过，同时 spawn_task flag 了 `qizheng_engine.py` 的同款潜在古代 bug 待修）。本备忘=完成该 flagged 修复。

---

## 1. bug（只在古代历元暴露的坐标系错配）

`工具/七政四余复原引擎/qizheng_engine.py` 的 `chart()`：
- 七政黄经经 `L(b) = math.degrees(ephem.Ecliptic(b(ut)).lon)%360`（line 95）取得；
- 但 `ephem.Ecliptic(body)` **默认返 J2000 框架**黄经，不进动。七政 body 的 RA/Dec 是 of-date，**Ecliptic 转换却落到 J2000**——line 61 旧注「七政(ephem.Sun等)是of-date」由此**误导**（body 是 of-date 不等于 Ecliptic 投影也是 of-date）。
- 距星侧 `distar_lons()` 早已用 **J2000 黄经 + 累积岁差 ψ(IAU2006)** 把 28 距星放到 of-date。
- 故七政（J2000 框架）与距星（of-date 框架）**错框**。近 2000 年 J2000≈of-date（位移 <0.15°，line 117 的 1990 样例无碍，旧版未暴露），但古代历元差一个累积岁差：**660 年≈18.7°、1094 年≈13°**，宿度指派全错。

## 2. 修法（与 fuchanli_zhenpan.py 修正版 lon() 同算法，使两侧同框）

`L(b)` 加 `epoch=ut` 取 of-date（回归）黄经：

```python
def L(b): return math.degrees(ephem.Ecliptic(b(ut), epoch=ut).lon)%360
```

七政改 of-date 后与「J2000+ψ 的距星」**同框**，宿度指派对任意历元正确。同步订正 line 61 误导性注释、`L(b)` 加行内注、版本号 v0.2.1→v0.2.2、补 v0.2.2 修订记录块。

## 3. 验证（三项全过）

1. **现代输出未破坏**（1990-06-15 12:00 北京，重跑 line 117）：七政全部仅位移 ~0.13–0.14°（<0.15°），庙旺/宿全不变（日觜/月危/水庙昴/金庙胃/火庙壁/木旺井/土庙斗），命宫/四余不走 `L()` 故完全不变（命宫 171.67 张16.1°）。锚（J2000 黄经）与庙旺层稳定。
2. **古代自检**：660-02-15 太阳 of-date 黄经 = **329.26°**（旧 J2000 bug 值 347.92°，偏 18.66°=660 年累积岁差），落符天历「气首=雨水(330°)」锚区，**与参考 `fuchanli_zhenpan.py` 修正 `lon()` 历元太阳值完全一致**（329.26°）。古代整盘 `chart(660,...)` 运行正常、太阳 328.92°（tz=8 时差）同落雨水锚。
3. line 61 误导注释已订正为「ephem.Ecliptic(body) 默认返 J2000 框架，对 FixedBody 和七政皆然；七政 RA/Dec 是 of-date 但 Ecliptic 转换默认落 J2000」。

## 4. 意义

这是项目新方向（柱A=历法还原/古代历元真盘）的基础设施。修前 `qizheng_engine.chart()` 喂任意古代干支 timestamp（经符天历积日→JD）会出错框真盘；修后七政与距星同框，**符天历积日→JD→qizheng 全曜出完整古代真盘**的一条龙在七政侧也正确（此前柱A的 `fuchanli_zhenpan.py` 已独立绕过，现主引擎对齐）。判：修复=A（of-date 校 + 节气锚过 + 现代样例回归不破）。

## 5. 待办（不阻塞）

- 柱A：用修后的 `qizheng_engine.chart()` 对历元/1094/1113 出完整符天历真盘，与 `fuchanli_zhenpan.py` 交叉对账（应一致）。
- DE441 绝对误差曲线（本机无 DE441，沿用 0622 待办）。
