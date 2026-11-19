#!/usr/bin/env python3
"""P79: audit a proposed, NOT manuscript-attested, Jupiter Y77 斗六->牛六.
Stdlib; optional path to downloaded fixed CBETA T21n1308.xml verifies Git blob SHA,
83 years, exact original snippets. No internet; no extra dependencies.
Important: 12-year recurrence is SAME table, not independent physical observations.
"""
from pathlib import Path
import sys, re, hashlib
from statistics import mean

GIT_BLOB_SHA = "9f2662b004d4c7b0f00876cd05632f2dc03fb7de"
RECORDS = [
    # year, endpoint note, observed Ch coordinate, confidence in slot linkage
    (5, "二十四退斗一留", 269, "direct"),
    (17, "二十九退斗六留", 274, "direct"),
    (29, "四日斗十留", 278, "previous-note-retro"),
    (41, "八退斗十五留", 283, "direct"),
    (53, "牛十二退斗斗二十一留", 289, "multiple-dou-cell"),
    (65, "十六退牛一", 292, "following-main-cell-liu"),
    (77, "二十四日退斗六留", 274, "unattested-emendation-target"),
]
QUOTES = {
 5:["六日留斗十二","二十四退斗一留"],
 17:["二十九退斗六留"],
 29:["十六留斗二十二","退斗","四日斗十留"],
 41:["八退斗十五留"],
 53:["二十四日留牛七","牛十二退斗斗二十一留"],
 65:["二十九留女四","十六退牛一"],
 76:["一日留斗六","斗十七退風風五留"],
 77:["四留女九","二十四日退斗六留","留牛女女虛"],
 78:["十日留室七","二十六日退危十五留"]
}

def check_source(path):
    raw = Path(path).read_bytes()
    sha = hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    assert sha == GIT_BLOB_SHA, ("PINNED_TEI_SHA_MISMATCH", sha)
    xml = raw.decode("utf-8")
    j = xml.split("歲星，",1)[1].split("營惑，",1)[0]
    ps = [(m.group(1),m.group(2)) for m in
          re.finditer(r'<p xml:id="([^"]+)">([\s\S]*?)</p>',j)
          if '<note place="inline">' in m.group(2)]
    assert len(ps)==83, len(ps)
    assert "八十二日半退十一度" in re.sub(r"<[^>]+>","",j[:1500])
    for year, snippets in QUOTES.items():
        row = re.sub(r"<[^>]+>","",ps[year-1][1])
        for snippet in snippets: assert snippet in row, (year, snippet)
    assert 'xml:id="beg' not in ps[76][1], "Y77 has apparatus unexpectedly"
    print("PINNED_TEI_VERIFIED", sha, "rows", len(ps))

def predict(coords):
    xbar=(len(coords)-1)/2
    ybar=mean(coords)
    slope=sum((i-xbar)*(v-ybar) for i,v in enumerate(coords))/sum(
          (i-xbar)**2 for i in range(len(coords)))
    return (ybar-xbar*slope) + len(coords)*slope, slope

def main():
    assert len(RECORDS)==7
    assert [v[2] for v in RECORDS[:6]] == [269,274,278,283,289,292]
    if len(sys.argv)>1:
        check_source(sys.argv[1])
    else:
        print("FROZEN_NOTES_ONLY; for full source verification provide pinned TEI")
    pos5_65=[x[2] for x in RECORDS[:6]]
    prediction, slope = predict(pos5_65)
    assert abs(prediction-297.3333333333333)<1e-9
    assert abs(slope-4.714285714285714)<1e-9
    theoretical_step=365/83
    assert abs(theoretical_step-4.397590361445783)<1e-12

    # Source domain: Ch degrees in Yano Table2; lodge starts after Kui.
    starts={"斗":268,"牛":291,"女":299}
    first77=starts["女"]+9
    current=starts["斗"]+6
    proposed=starts["牛"]+6
    assert (first77,current,proposed)==(308,274,297)
    assert (current-first77,proposed-first77)==(-34,-11)
    # Independent SOURCE-LOCAL control: year65 start 女四 => end 牛一
    first65=starts["女"]+4
    end65=starts["牛"]+1
    assert (first65,end65,first77-first65,proposed-end65)==(303,292,5,5)
    original_steps=[b-a for a,b in zip([269,274,278,283,289,292],
                                        [274,278,283,289,292,274])]
    revised_steps=original_steps[:-1]+[proposed-292]
    assert original_steps==[5,4,5,6,3,-18]
    assert revised_steps==[5,4,5,6,3,5]
    print("THEORETIC_12YEAR_STEP",theoretical_step)
    print("PRE_TARGET_LINEAR_TREND",slope, "PREDICT_Y77",prediction)
    print("ORIGINAL_Y77",current, "residual",current-prediction,
          "steps", original_steps)
    print("PROPOSED_BULL6",proposed, "residual",proposed-prediction,
          "steps", revised_steps)
    print("PAIR_Y65 303->292=-11 ; Y77 candidate 308->297=-11")
    print("H_77_BULL6: MATHEMATICALLY_PREFERRED, NOT MANUSCRIPT-VERIFIED")
    print("Y22 and Y33 remain unresolved negative controls; MONTH_ZERO OPEN")
    print("ALL_ASSERTIONS_PASS")

if __name__=="__main__":
    main()
