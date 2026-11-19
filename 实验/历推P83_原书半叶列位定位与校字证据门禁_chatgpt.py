#!/usr/bin/env python3
"""P83 historical manuscript leaf locator, not OCR or manuscript transcription.
Only the 1280px Commons page-layout has been seen. GLYPHS remain UNREAD.
Optional pinned CBETA T21n1308.xml validates a DIFFERENT electronic witness.
"""
import sys,hashlib,re
from pathlib import Path
SHA="9f2662b004d4c7b0f00876cd05632f2dc03fb7de"
RANGES=[(11,"right",15,24),(11,"left",25,34),(14,"right",74,83)]
TARGETS={22:(11,"right",8,.621,.597,.647,"井二十七","井十七"),
         33:(11,"left",9,.078,.053,.104,"畢十三","畢三"),
         77:(14,"right",4,.825,.801,.850,"斗六","牛六")}
GLYPHS={year:"GLYPH_UNRESOLVED_1280" for year in TARGETS}
QUOTES={22:("八日留井二十七","二十六退井六留"),
        33:("十日留畢十四","二十八退畢十三留"),
        77:("四留女九","二十四日退斗六留")}
def locate(year):
    matches=[(p,leaf,year-lo+1) for p,leaf,lo,hi in RANGES if lo<=year<=hi]
    if len(matches)!=1:raise ValueError("not P83 photographed leaf")
    return matches[0]
def verify_cbeta(path):
    raw=Path(path).read_bytes()
    digest=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    assert digest==SHA,digest
    part=raw.decode("utf8").split("歲星，",1)[1].split("營惑，",1)[0]
    rows=[m.group(2) for m in re.finditer(r'<p xml:id="([^"]+)">([\s\S]*?)</p>',part)
          if '<note place="inline">' in m.group(2)]
    assert len(rows)==83
    for y,qs in QUOTES.items():
        text=re.sub(r"\s+","",re.sub(r"<[^>]+>","",rows[y-1]))
        for quote in qs:assert quote in text,(y,quote)
        assert 'xml:id="beg' not in rows[y-1]
    print("OFFICIAL_TEI_ELECTRONIC_TEXT_VERIFIED",digest)
def main():
    if len(sys.argv)>1:verify_cbeta(sys.argv[1])
    else:print("FROZEN_QUOTES_ONLY_NO_LOCAL_TEI")
    for year,(page,leaf,col,x,xmin,xmax,txt,candidate) in TARGETS.items():
        assert locate(year)==(page,leaf,col)
        assert 0<=xmin<=x<=xmax<=1
        assert GLYPHS[year]=="GLYPH_UNRESOLVED_1280"
        print("YEAR",year,"PDF",page,"LEAF",leaf,"COL_FROM_RIGHT",col,
              "COARSE_X_PX",round(xmin*1280),round(xmax*1280),
              "CBETA_ONLY",txt,"MATH_ONLY",candidate,
              "SHANGHAI_GLYPH",GLYPHS[year])
    assert all(v=="GLYPH_UNRESOLVED_1280" for v in GLYPHS.values())
    print("LOCATOR_ASSERTIONS_PASS; GLYPH_VERIFICATION_NOT_CLAIMED")
if __name__=="__main__":main()
