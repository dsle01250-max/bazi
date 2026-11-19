#!/usr/bin/env python3
"""P76 extract Jupiter 83-year TEI matrix from CBETA T21n1308.xml.

Reproduction:
  download pinned CBETA XML and run:
  python 历推P76_CBETA_T1308木星83年校异锚点提取_chatgpt.py T21n1308.xml

Expected Git blob SHA = 9f2662b004d4c7b0f00876cd05632f2dc03fb7de
Official pinned commit = 8ebac86d00719479db5777dc6cd77ba111c3067a
stdlib only; does not need ancient manuscripts; no retro/station emendation.
"""
import hashlib, re, csv, sys
from pathlib import Path

EXPECTED_BLOB = "9f2662b004d4c7b0f00876cd05632f2dc03fb7de"
NUMBER = {c:i+1 for i,c in enumerate("一二三四五六七八九")}
CATEGORIES = {
  "0429003": "state_to_lodge",
  "0429004": "number_to_state",
  "0429005": "lodge_omission",
  "0430001": "date_number",
  "0430002": "lodge_degree",
  "0430003": "date_number",
  "0430004": "date_number",
  "0430005": "retro_station_state",
  "0430006": "visibility_state",
  "0430007": "state_to_lodge",
  "0431001": "date_number",
  "0431a0601": "editorial_year_ganzhi",
  "0432001": "lodge_sequence",
  "0432a0701": "editorial_year_ganzhi",
  "0432002": "retro_station_state",
  "0432003": "date_number",
  "0432004": "number_omission"
}

def cn_num(s):
    s=s.replace("年","")
    if "十" in s:
        a,b=s.split("十")
        return (NUMBER[a] if a else 1)*10 + (NUMBER[b] if b else 0)
    return NUMBER[s]

def text_value(s):
    return re.sub(r"<[^>]+>","",s.replace('<space quantity="0"/>',"∅")).strip()

def extract(raw):
    checksum=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\\x00"+raw).hexdigest()
    if checksum != EXPECTED_BLOB:
        raise ValueError(f"TEI git blob mismatch: {checksum}; expected {EXPECTED_BLOB}")
    xml=raw.decode("utf-8")
    body=xml.split("歲星，",1)[1].split("營惑，",1)[0]
    matches=re.findall(r'<p xml:id="([^"]+)">([\\s\\S]*?)</p>',body)
    rows=[]
    for loc,paragraph in matches:
        if '<note place="inline">' not in paragraph: continue
        m=re.match(r'<note place="inline">[\\s\\S]*?</note>\\s*([一二三四五六七八九十]+)年?\\s',paragraph)
        if not m: raise ValueError("year label missing: "+loc)
        rows.append((cn_num(m.group(1)),loc,paragraph))
    assert len(rows)==83 and {r[0] for r in rows}==set(range(1,84))
    apparatus=xml.split("<back>",1)[1]
    variants=[]
    for ident,content in re.findall(r'<app from="#beg([^"]+)" to="#end\\1">([\\s\\S]*?)</app>',apparatus):
        matched=[r for r in rows if 'xml:id="beg'+ident+'"' in r[2]]
        if not matched: continue
        assert len(matched)==1
        y,loc,paragraph=matched[0]
        before=re.search(r'<lem[^>]*>([\\s\\S]*?)</lem>',content).group(1)
        after=re.search(r'<rdg[^>]*>([\\s\\S]*?)</rdg>',content).group(1)
        lemma=text_value(before); reading=text_value(after)
        assert ident in CATEGORIES
        # Validate the exact XML character span, not where a web footnote icon renders.
        anchor=re.search(r'<anchor xml:id="beg'+re.escape(ident)+r'"[^>]*/>([\\s\\S]*?)<anchor xml:id="end'+re.escape(ident)+r'"[^>]*/>',paragraph)
        assert anchor and text_value(anchor.group(1))==lemma, (ident,lemma)
        variants.append((y,loc,ident,lemma,reading,CATEGORIES[ident], "editorial" if 'wit="#wit.cbeta"' in content else "original_variant"))
    assert len(variants)==17
    assert sum(v[-1]=="original_variant" for v in variants)==15
    assert sum(v[-1]=="editorial" for v in variants)==2
    assert not [v for v in variants if v[0]==54]
    return rows,variants

def main():
    if len(sys.argv)<2:
        print("usage: script.py downloaded_T21n1308.xml")
        sys.exit(2)
    rows,variants=extract(Path(sys.argv[1]).read_bytes())
    for y,loc,ident,lemma,reading,category,typ in variants:
        print(f"{y:02d} {loc} {ident} {lemma}->{reading} {category} {typ}")
    print(f"PASS {len(rows)}/83 years, {len(variants)} apparatus, year54 no note")
if __name__=="__main__": main()
