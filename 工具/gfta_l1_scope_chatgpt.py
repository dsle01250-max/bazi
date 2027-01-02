"""GFTA 研究接续检查。只读，语义判断须另行对照原文。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "研究整理"


def check(frame, docs):
    gate = frame["本命盘生成"]
    rows = gate["任务"]
    if gate["阶段"] != "L1" or [r[0] for r in rows] != [f"L1-{i:02}" for i in range(1,13)]:
        raise ValueError("检查阶段、任务编号和十二项覆盖")
    if any(len(r) != 4 or not all(r) for r in rows):
        raise ValueError("缺少任务、现状或缺口")
    ids = {r[0] for r in rows}
    current = gate["优先"]
    if current not in ids or not gate["本轮"] or not set(gate["本轮"]) <= ids:
        raise ValueError("任务超出本命盘阶段")
    start = "下一步　" + current + "　"
    if not frame["接续"].startswith(start) or [r[0] for r in rows if r[2]=="优先补齐"] != [current]:
        raise ValueError("优先缺口和接续不一致")
    for name, text in docs.items():
        if "阶段锁定　L1" not in text or text.count(start) != 1:
            raise ValueError("阶段或下一项不一致 " + name)
        if any(line.lstrip("*").startswith("下一步　") and start not in line for line in text.splitlines()):
            raise ValueError("有冲突的接续指令 " + name)
    return rows


if __name__ == "__main__":
    chart = json.loads((R / "GFTA_技术图谱_chatgpt.json").read_text("utf-8"))["整盘研究"]
    frame = chart["整体框架"]
    docs = {n:(R / n).read_text("utf-8") for n in (
        "ACTIVE_RESEARCH_STATE_chatgpt.md",
        "全球占星机制语义结构_项目规范_chatgpt.md",
        "全球占星机制语义结构_跨文明整盘总图_chatgpt.md")}
    print(chart["研究目标"])
    print(frame["本命盘生成"]["阶段"], frame["主旨"])
    for row in check(frame, docs):
        print("　".join(row))
    print(frame["接续"])
