# -*- coding: utf-8 -*-
"""★事后对照臂（未预注册，明确标注）：
P4「消融 relative_house 派生项后互异数下降」几乎是构造性必然——去掉一个 12 值
字段本来就会减少元组互异数。真正该问的是：

    relative_house 的【内容】有贡献，还是只有它的【基数(12)】有贡献？

对照：把 process 换成一个与盘面无关的随机 12 值标签（同基数），再数互异数。
  · 若随机标签 ≈ 真实值 ⇒ 贡献全部来自基数，relative_house 的内容不携带信息；
  · 若随机标签 ≫ 真实值 ⇒ 真实值是有结构的（真实值把不同盘映到同一类，随机不会）。
"""
import importlib.util
import json
import random
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(r"C:\claude\研究_完整仓库\研究\凭证\jyotisha_event_network_v3_7_claude")
spec = importlib.util.spec_from_file_location("dc", HERE / "derived_claim_v3_7_claude.py")
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)

charts = dc.neutral_charts()
grahas = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
pairs = [(m, a) for m in grahas for a in grahas]
PROCESSES = list(dc.v37.PROCESS_BY_RELATIVE_HOUSE.values())

real = set()
ablated = set()
for ch in charts:
    for m, a in pairs:
        real.add(dc.key(dc.derived_claim(ch, m, a)))
        ablated.add(dc.key(dc.derived_claim(ch, m, a, ablate=("process", "risk_prior"))))

print("真实算子互异数 = %d ; 消融 relative_house 派生项 = %d" % (len(real), len(ablated)))
print()
print("★事后对照臂：把 process 换成随机 12 值标签（同基数、与盘面无关），10 次重复")
counts = []
for trial in range(10):
    rng = random.Random(1000 + trial)
    s = set()
    for ch in charts:
        for m, a in pairs:
            c = dc.derived_claim(ch, m, a, ablate=("process", "risk_prior"))
            if not c.get("determinate"):
                s.add("<indet>")
                continue
            cl = dict(c["claim"])
            cl["process"] = rng.choice(PROCESSES)
            cl["risk_prior"] = rng.choice(["elevated", "baseline"])
            s.add(json.dumps(cl, sort_keys=True, default=str))
    counts.append(len(s))
print("   随机标签互异数 10 次 =", counts)
print("   均值 = %.1f ; 真实 = %d" % (sum(counts) / len(counts), len(real)))
print()
mean = sum(counts) / len(counts)
if len(real) < min(counts):
    print("⇒ ★真实值互异数 **低于** 随机标签的最小值 ⇒ relative_house 的内容是**有结构的**：")
    print("   它把不同的盘系统性地映到同一过程类，随机标签做不到。**内容有贡献，不只是基数。**")
elif len(real) > max(counts):
    print("⇒ 真实值 **高于** 随机标签 ⇒ 真实值比随机更能分辨（少见但可能）。")
else:
    print("⇒ ★真实值落在随机标签的范围内 ⇒ **贡献全部来自基数(12)，内容不携带额外信息**。")
    print("   那么『relative_house 是包里唯一有分辨率的算子』要改口为")
    print("   『它只贡献了一个 12 值的分类基数，换成随机 12 值标签效果相同』。")
