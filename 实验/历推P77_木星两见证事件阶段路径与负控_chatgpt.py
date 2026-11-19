#!/usr/bin/env python3
"""P77: Jupiter TEI witness event grammar and 83-row negative controls.

Default: validates three frozen TEI excerpts and prints both witness scores.
Optional: pass downloaded T21n1308.xml from pinned commit
8ebac86d00719479db5777dc6cd77ba111c3067a to also verify
Git blob SHA, the exact quoted CBETA notes, all 83 rows and 32/285
nonconforming phase-pairs. No network and no third-party modules.
CAUTION: a grammar mismatch is a screening signal, not a proven scribal error.
"""
import hashlib
import re
import sys
from pathlib import Path

SOURCE_SHA = "9f2662b004d4c7b0f00876cd05632f2dc03fb7de"
ALLOWED = {"見留", "留退", "退留", "留伏", "伏見"}
FROZEN = {
    17: dict(line="pT21p0430a0201", note_idx=0, app="0430005",
             taisho="十四日退十七", yuan="十四日留十七",
             notes=["十四日退十七", "二十九退斗六留",
                    "十七伏二十二見牛二女一"], prefix=[],
             expected=(1, 0)),
    19: dict(line="pT21p0430a0401", note_idx=0, app="0430006",
             taisho="二十九伏危十七", yuan="二十九見危十七",
             notes=["二十九伏危十七", "二十三留壁一",
                    "十四日退室七留"], prefix=["二十一伏危七"],
             expected=(2, 0)),
    66: dict(line="pT21p0432a1001", note_idx=2, app="0432002",
             taisho="二十退危九留", yuan="二十退危九退",
             notes=["十一見危初", "三日留室二", "二十退危九留"],
             prefix=[], expected=(0, 1)),
}
CN = {c: i+1 for i, c in enumerate("一二三四五六七八九")}

def event_tokens(note_list):
    return [char for note in note_list for char in note if char in "見留退伏"]

def bad_pairs(events):
    return [a+b for a, b in zip(events, events[1:]) if a+b not in ALLOWED]

def score_year(year, witness):
    d = FROZEN[year]
    notes = list(d["notes"])
    notes[d["note_idx"]] = d["taisho"] if witness == "taisho" else d["yuan"]
    seq = event_tokens(d["prefix"] + notes)
    return seq, bad_pairs(seq)

def cn_number(s):
    if "十" in s:
        left, right = s.split("十")
        return (CN[left] if left else 1)*10 + (CN[right] if right else 0)
    return CN[s]

def parse_tei(raw):
    checksum = hashlib.sha1(b"blob " + str(len(raw)).encode()
                            + b"\x00" + raw).hexdigest()
    assert checksum == SOURCE_SHA, ("pinned TEI mismatch", checksum)
    xml = raw.decode("utf-8")
    jupiter = xml.split("歲星，", 1)[1].split("營惑，", 1)[0]
    paragraphs = re.findall(r'<p xml:id="([^"]+)">([\s\S]*?)</p>', jupiter)
    rows = {}
    for loc, body in paragraphs:
        matches = re.findall(r'<note place="inline">([\s\S]*?)</note>', body)
        if not matches:
            continue
        m = re.match(r'<note place="inline">[\s\S]*?</note>\s*'
                     r'([一二三四五六七八九十]+)年?\s', body)
        assert m, loc
        y = cn_number(m.group(1))
        assert y not in rows
        nt = [re.sub(r"<[^>]+>", "", s) for s in matches[1:]]
        rows[y] = (loc, body, nt)
    assert set(rows) == set(range(1,84))
    assert rows[18][2][-1] == FROZEN[19]["prefix"][0]
    for year, data in FROZEN.items():
        loc, body, nt = rows[year]
        assert loc == data["line"] and nt == data["notes"]
        ident = data["app"]
        assert f'xml:id="beg{ident}"' in body
        pat = (r'<anchor xml:id="beg' + ident
               + r'"[^>]*/>([\s\S]*?)<anchor xml:id="end'
               + ident + r'"[^>]*/>')
        found = re.search(pat, body)
        assert found
        base_char = re.sub(r"<[^>]+>", "", found.group(1))
        assert base_char == data["taisho"][len(data["taisho"])-1] if year==66 else base_char in data["taisho"]
    transitions = 0
    violations = 0
    clear = 0
    for _, _, nt in rows.values():
        tokens = event_tokens(nt)
        transitions += max(0, len(tokens)-1)
        violation_count = len(bad_pairs(tokens))
        violations += violation_count
        clear += not violation_count
    assert (transitions, violations, clear) == (285, 32, 59), (
        transitions, violations, clear)
    return len(rows), transitions, violations, clear

def main():
    for year in (17, 19, 66):
        data = FROZEN[year]
        r0 = score_year(year, "taisho")
        r1 = score_year(year, "yuan")
        assert (len(r0[1]), len(r1[1])) == data["expected"]
        print(year, "大正", "→".join(r0[0]), "bad", r0[1],
              "| 原", "→".join(r1[0]), "bad", r1[1])
    if len(sys.argv) > 1:
        result = parse_tei(Path(sys.argv[1]).read_bytes())
        print("PINNED TEI VERIFIED", result)
    else:
        print("FROZEN EXCERPTS PASS; download pinned TEI for full-source verification")

if __name__ == "__main__":
    main()
