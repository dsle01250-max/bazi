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


def read_positions(gate, positions, origin, order):
    """按已有位置回答一项盘面问题。缺少必要资料时不借用其他读法。"""
    schema = gate["语义记录"]
    if order == "原列":
        columns = {key: value + site for key, value, site in positions}
        if len(positions) != 4 or set(columns) != set("年月日时"):
            raise ValueError("缺少或重复原列")
        return [columns[key] for key in "年月日时"]
    if not origin or not all(origin):
        raise ValueError("缺少当前参照")
    if any(origin[0] == k and origin[1] != site for k, _, site in positions):
        raise ValueError("参照位置与原记录不符")
    if order == "座序":
        sites = schema["座序"]
        names = list(range(1, 13))
    elif order in ("斗数", "星命"):
        sites = schema["支序"][::-1]
        names = gate["还原宫序" if order == "斗数" else "星命宫序"]
    else:
        raise ValueError("缺少宫序")
    first = sites.index(origin[1])
    ordered = sites[first:] + sites[:first]
    return [names[ordered.index(site)] for _, _, site in positions]


def verify_readback(gate):
    rows = gate["语义记录"]["对读"]
    if [r["例"] for r in rows] != [i for i in range(6) for _ in range(2)]:
        raise ValueError("对读记录缺失")
    for r in rows:
        answer = read_positions(gate, r["位置"], r["起点"], r["读法"])
        if answer != r["核对"]:
            raise ValueError((r["条件"], answer, r["核对"]))
        print(gate["共用表"][r["例"]][0], r["条件"], *answer)
    for j, (_, pillars, obj, date, lunar, asc, site, name) in enumerate(gate["还原组"]):
        sample = rows[j+2]
        other = gate["还原组"][j ^ 1]
        if (sample["位置"] != [[obj, obj, site]] or sample["起点"] != ["命宫", asc]
                or sample["条件"] != date + "　" + lunar or sample["核对"] != [name]
                or pillars != other[1] or (lunar.split("月")[0] == other[4].split("月")[0]) != (j >= 2)):
            raise ValueError("历日对照与原记录不一致 " + date)
    for k in (0, 2, 4, 6, 8, 10):
        first, second = rows[k:k+2]
        def project(r):
            if k == 0:
                return sorted((v, s) for _, v, s in r["位置"])
            if k == 4:
                return r["起点"], r["读法"]
            return read_positions(gate, r["位置"], r["起点"], r["读法"]) if k == 6 else r["位置"]
        if project(first) != project(second) or (first["核对"] == second["核对"]) != (k == 6):
            raise ValueError("对照条件不成立 " + first["条件"])
    for r in (rows[0], rows[2], rows[8], rows[10]):
        try:
            read_positions(gate, [(None, v, s) for _, v, s in r["位置"]], None, r["读法"])
        except ValueError:
            continue
        raise ValueError("资料缺失仍给出答案")
    same = [["同支", "同支", "戌"]]
    if [read_positions(gate, same, ["命宫", "亥"], k)[0] for k in ("斗数", "星命")] != ["兄弟", "财帛"]:
        raise ValueError("同支异宫未分开")
    print("五家六例、六组成对记录及同支异宫核对通过。限已给位置与所列读法。")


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
    import sys
    if "--readback" in sys.argv[1:]:
        verify_readback(frame["本命盘生成"])
