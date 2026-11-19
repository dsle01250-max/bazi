#!/usr/bin/env python3
"""P78: CBETA T1308 Jupiter station-to-retro-end spans in Yano 1986 Ch coordinates.
stdlib only. Run with optional pinned T21n1308.xml; without file uses frozen
15-row notes and reports that the original TEI was NOT independently rechecked.
Source commit 8ebac86d00719479db5777dc6cd77ba111c3067a,
Git blob SHA 9f2662b004d4c7b0f00876cd05632f2dc03fb7de.
NOT an absolute civil-date ephemeris, nor a verdict on the manuscript original.
"""
import re
import sys
import hashlib
from pathlib import Path
from collections import Counter

NAMES = "奎婁胃昴畢觜參井鬼柳星張翼軫角亢氐房心尾箕斗牛女虛危室壁"
WIDTHS = [17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10]
STARTS = {s: sum(WIDTHS[:i]) for i,s in enumerate(NAMES)}
DIG = dict(zip("一二三四五六七八九", range(1,10)))
NUMBER = "初一二三四五六七八九十廿卅"
FIRST = re.compile("留([" + NAMES + "])([" + NUMBER + "]+)")
SECOND = re.compile("退([" + NAMES + "])([" + NUMBER + "]+)留")
BLOB_SHA = "9f2662b004d4c7b0f00876cd05632f2dc03fb7de"
# Frozen from 2026-11-19 authoritative CBETA TEI; day/month columns not reconstructed.
FROZEN = {
 5:("六日留斗十二","二十四退斗一留"),
 15:("七日留氐七","二十五退亢四留"),
 16:("八日留尾十一","二十五退亢四留"),
 19:("二十三留壁一","十四日退室七留"),
 20:("二十五留婁十二","十七退婁一留"),
 22:("八日留井二十七","二十六退井六留"),
 30:("二十日留危四","八日退虛四留"),
 33:("十日留畢十四","二十八退畢十三留"),
 51:("二十二日留房二","八日退氐七留"),
 54:("二十九日留危十四","十七退危三留"),
 66:("三日留室二","二十退危九留"),
 68:("十八留昴五","十八日退胃九留"),
 77:("四留女九","二十四日退斗六留"),
 78:("十日留室七","二十六日退危十五留"),
 80:("二十四日留昴十一","十日退昴初留")
}

def parse_num(s):
    if s == "初": return 0
    if s.startswith("廿"): return 20 + DIG.get(s[1:],0)
    if s.startswith("卅"): return 30 + DIG.get(s[1:],0)
    if s == "十": return 10
    if s.startswith("十"): return 10 + DIG.get(s[1:],0)
    if "十" in s:
        a,b=s.split("十")
        return DIG[a]*10 + DIG.get(b,0)
    return DIG[s]

def pair(notes):
    first = None
    for j in range(1,len(notes)):
        m=FIRST.search(notes[j])
        if m:
            first=(j,notes[j],m.group(1),parse_num(m.group(2)))
            break
    if first is None: return None
    second = None
    for j in range(first[0]+1,len(notes)):
        m=SECOND.search(notes[j])
        if m:
            second=(j,notes[j],m.group(1),parse_num(m.group(2)))
            break
    if second is None: return None
    a=STARTS[first[2]]+first[3]
    b=STARTS[second[2]]+second[3]
    delta=(b-a+182.5)%365-182.5
    return (first[1],second[1],a,b,delta)

def read_source(path):
    raw=Path(path).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    assert sha==BLOB_SHA, ("SOURCE_BLOB_SHA_MISMATCH",sha)
    xml=raw.decode("utf-8")
    section=xml.split("歲星，",1)[1].split("營惑，",1)[0]
    paras=[m for m in re.finditer(r'<p xml:id="([^"]+)">([\s\S]*?)</p>',section)
           if '<note place="inline">' in m.group(2)]
    assert len(paras)==83
    rows={}
    for i,m in enumerate(paras,1):
        notes=[re.sub(r"<[^>]+>","",v) for v in
               re.findall(r'<note place="inline">([\s\S]*?)</note>',m.group(2))]
        r=pair(notes)
        if r: rows[i]=r
    assert len(rows)==15 and set(rows)==set(FROZEN)
    for y,r in rows.items(): assert r[:2]==FROZEN[y], (y,r)
    row16=paras[15].group(2)
    for anchor in ["beg0430001","beg0430002","beg0430003"]:
        assert f'xml:id="{anchor}"' in row16
    assert "beg0430004" in paras[16].group(2)
    assert "beg0432001" in paras[60].group(2)
    return rows

def main():
    assert sum(WIDTHS)==365 and STARTS["亢"]==206 and STARTS["心"]==236
    if len(sys.argv)>1:
        rows=read_source(sys.argv[1])
        print("PINNED_FULL_TEI_VERIFIED 83 rows; 15 deterministic pairs")
    else:
        rows={y:pair(["year label",a,b]) for y,(a,b) in FROZEN.items()}
        print("FROZEN_EXCERPTS_ONLY; to recheck source pass pinned TEI path")
    vals={y:r[4] for y,r in rows.items()}
    assert vals[16]==-42 and vals[15]==-12 and vals[54]==-11
    alt=pair(["year label","八日留尾十一","二十六退心五留"])
    assert alt[4]==-11 and alt[3]-rows[16][3]==31
    assert FROZEN[15][1]==FROZEN[16][1]
    assert Counter(vals.values())[-11]==7
    assert sum(abs(v)>21 for v in vals.values())==2
    assert sum(abs(v)>21 for y,v in vals.items() if y!=16)+int(abs(alt[4])>21)==1
    for y in sorted(rows):
        print(y,"stationCh",rows[y][2],"retroEndCh",rows[y][3],"delta",rows[y][4])
    print("P78 TARGET year16 Taisho -42 / variant -11 Ch; delta +31 Ch")
    print("P78 YEAR16 25->26 solar-month-day candidate; isolated day origin remains OPEN")
    print("P78 YEAR17 14->11 plus 退->留; year61 角角亢->軫 is slot sequence, not a single degree")
    print("ASSERTIONS_PASS; 77 year remains -34 and manuscript graphic columns remain UNVERIFIED")

if __name__ == "__main__":
    main()
