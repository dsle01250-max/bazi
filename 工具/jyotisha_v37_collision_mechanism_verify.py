# -*- coding: utf-8 -*-
"""机械验证两条候选机制(只看例子不算数)。

M1 平移不变性:claim 只依赖【差值】——(ad_sign−asc)、(own_signs−asc)、(ad_sign−md_sign)。
   ⇒ 对【无主宫】的 AD(Rahu/Ketu),同时把 asc/ad_sign/md_sign 加同一个 k,主张必不变。
   ⇒ 对【有主宫】的 AD,asc 被 lorded_houses 钉住,平移应当改变主张。
M2 集合吞并:target_houses = lorded ∪ {house} 是【无序集合】,当 house 与某个 lorded
   在两张盘上互换时,集合相同 ⇒ 碰撞。
"""
import copy
import importlib.util
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
H = Path(r"C:\claude\研究_完整仓库\研究\凭证\jyotisha_event_network_v3_7_claude")


def load(n, f):
    s = importlib.util.spec_from_file_location(n, H / f)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


dc = load("dc", "derived_claim_v3_7_claude.py")
res = load("res", "claim_resolution_prereg_v3_7_claude.py")
col = load("col", "collision_mechanism_prereg_v3_7_claude.py")

charts = res.spread_charts()
G = res.GRAHAS


def rotate_all(chart, md, ad, k):
    """同时把 asc / ad_sign / md_sign 加 k(其余不动)。"""
    c = copy.deepcopy(chart)
    ai = dc.v37.sign_index(c["asc_sign"])
    c["asc_sign"] = dc.v37.SIGNS[(ai + k) % 12]
    for n in {md, ad}:
        raw = c["planets"].get(n)
        if not raw:
            continue
        si = dc.v37.sign_index(raw.get("sign"))
        new = dc.v37.SIGNS[(si + k) % 12]
        raw["sign"] = new
        raw["house"] = ((si + k) - (ai + k)) % 12 + 1
        raw["dignity"] = "own" if new in dc.OWN_SIGNS.get(n, set()) else None
    # ★修:asc 转了 k,则 lorded_houses(=自有星座−asc)必须减 k。
    # 初版漏了这一步,产出【宫位与宫主不自洽】的盘 —— 与我今天已修两次的
    # rot_asc 同一个 bug 类。第三次了。
    for n, raw in c["planets"].items():
        raw["lorded_houses"] = [(h - 1 - k) % 12 + 1 for h in (raw.get("lorded_houses") or [])]
    return c


print("== M1 平移不变性:同时给 asc/ad_sign/md_sign 加 k,主张变不变? ==")
print("%-10s %-8s %s" % ("AD", "主宫数", "11 个非零 k 里主张【不变】的次数 / 总试验"))
for a in G:
    inv = tot = 0
    for ch in charts[:8]:
        for m in G:
            base = dc.key(dc.derived_claim(ch, m, a))
            for k in range(1, 12):
                tot += 1
                if dc.key(dc.derived_claim(rotate_all(ch, m, a, k), m, a)) == base:
                    inv += 1
    print("%-10s %-8d %d / %d  (%.1f%%)" % (a, len(dc.OWN_SIGNS.get(a, set())), inv, tot, 100.0 * inv / tot))

print()
print("== M2 真信息损失的碰撞,按 AD 是否有主宫分类 ==")
same_t = 0
diff = []
for m, a in col.PAIRS:
    seen = {}
    for i, ch in enumerate(charts):
        k = dc.key(dc.derived_claim(ch, m, a))
        if k in seen:
            j = seen[k]
            if col.triple(ch, m, a) != col.triple(charts[j], m, a):
                diff.append((m, a, j, i))
        else:
            seen[k] = i
by_lord = Counter(("无主宫" if not dc.OWN_SIGNS.get(a) else "有主宫") for _, a, _, _ in diff)
print("   真信息损失 %d 次,按 AD:%s" % (len(diff), dict(by_lord)))
print("   按 AD 明细:%s" % dict(Counter(a for _, a, _, _ in diff)))

print()
print("== M2 验:有主宫的碰撞,是否都满足『target_houses 集合相同但 (house, lorded) 不同』 ==")
ok = bad = 0
for m, a, j, i in diff:
    if not dc.OWN_SIGNS.get(a):
        continue
    t1 = dc.v37.build_natal_topology(charts[j])["nodes"][a]
    t2 = dc.v37.build_natal_topology(charts[i])["nodes"][a]
    h1, l1 = t1.get("house"), tuple(sorted(t1.get("lorded_houses") or []))
    h2, l2 = t2.get("house"), tuple(sorted(t2.get("lorded_houses") or []))
    if (h1, l1) != (h2, l2):
        ok += 1
    else:
        bad += 1
print("   有主宫的真信息损失里:(house, lorded) 确实不同的 = %d ; 完全相同的 = %d" % (ok, bad))
print("   〔前者=集合吞并;后者若>0 说明还有别的机制〕")
