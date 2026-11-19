#!/usr/bin/env python3
"""P82: QR Jupiter 83-year column index and alternative solar-month *labels*.

The solar_angle_cell is a mathematical angle bin, NOT an ancient civil-date
to 30-day month converter; H_YANO(330) is scholar's reading of manuscript,
H_JIE(315) remains OPEN pending original table header. Shanghai Qing scan
is NOT machine-readable here; its disputed glyphs are explicitly UNREAD.
Optional command-line argument pinned CBETA TEI XML validates source SHA.
"""
import sys, hashlib, re
from pathlib import Path

CBETA_BLOB="9f2662b004d4c7b0f00876cd05632f2dc03fb7de"
EPOCH=794
PERIOD=83
PAGE_RANGES=((1,14,10),(15,34,11),(35,53,12),(54,73,13),(74,83,14))
KNOWN={794:1,930:54,1036:77,1043:1,1119:77,1126:1}
GLYPHS={
 22:{"qyrzj":"井二十七","conjecture":"井十七","shanghai":"UNREAD_ANNOTATION"},
 33:{"qyrzj":"畢十三","conjecture":"畢三","shanghai":"UNREAD_ANNOTATION"},
 77:{"qyrzj":"斗六","conjecture":"牛六","shanghai":"UNREAD_ANNOTATION"},
}

def period_year(civil_year):
    return ((civil_year-EPOCH)%PERIOD)+1

def shanghai_scan_page(index):
    for lo,hi,p in PAGE_RANGES:
        if lo <= index <= hi: return p
    raise ValueError("QR Jupiter has only 83 columns")

def solar_angle_cell(lon,zero):
    """Idealized geometric label only; not actual 30 solar civil days."""
    u=(lon-zero)%360
    m=int(u//30)+1
    d=int((u%30)//1)+1
    return m,d

def verify_source(path):
    raw=Path(path).read_bytes()
    sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    assert sha==CBETA_BLOB, ("SOURCE_NOT_PINNED",sha)
    part=raw.decode("utf8").split("歲星，",1)[1].split("營惑，",1)[0]
    rows=[m.group(2) for m in re.finditer(r'<p xml:id="([^"]+)">([\s\S]*?)</p>',part)
          if '<note place="inline">' in m.group(2)]
    assert len(rows)==83
    needs={
     1:("癸未丙午",),
     22:("井二十七","井六"),
     33:("畢十四","畢十三"),
     54:("退危三留",),
     77:("元永二年己亥長元九丙子","四留女九","退斗六留")
    }
    for year,fragments in needs.items():
        flat=re.sub(r"\s+","",re.sub(r"<[^>]+>","",rows[year-1]))
        for frag in fragments: assert frag in flat,(year,frag)
    assert "xml:id=\"beg" not in rows[76] # No CBETA apparatus for y77
    print("PINNED_83_JUPITER_ROWS_VERIFIED",sha)

def main():
    if len(sys.argv)>1: verify_source(sys.argv[1])
    else:print("FROZEN_INPUT_MODE_NO_FULL_SOURCE")
    for y,expected in KNOWN.items():
        got=period_year(y)
        assert got==expected,(y,got,expected)
        p=shanghai_scan_page(got)
        print("YEAR_INDEX",y,got,"SHANGHAI_PAGE",p)
    assert period_year(1119)==77 and period_year(1036)==77
    assert (1119-1036)==83 and (1126-1043)==83
    for yr,p in [(22,11),(33,11),(54,13),(77,14)]:
        assert shanghai_scan_page(yr)==p
    assert solar_angle_cell(196,330)==(8,17)
    assert solar_angle_cell(196,315)==(9,2)
    # Under same instant, two ZERO hypotheses give distinct *table cells*.
    # This does not make the astronomical event itself shift by 15 days.
    print("EXAMPLE_SOLAR_LONGITUDE_196",solar_angle_cell(196,330),solar_angle_cell(196,315))
    assert all(v["shanghai"]=="UNREAD_ANNOTATION" for v in GLYPHS.values())
    print("SHANGHAI_QING_PDF_97_PAGES; THREE_GLYPHS_UNREAD")
    print("MONTH_ZERO_OPEN; COSMOLOGICAL_LINEAGE_UNPROVEN; TEST_ASSERTIONS_PASS")

if __name__=="__main__":main()
