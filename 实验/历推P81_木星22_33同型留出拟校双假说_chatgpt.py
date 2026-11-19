#!/usr/bin/env python3
"""P81: CBETA T1308 Jupiter y22/y33 12-year held-out controls.
"井十七" and "畢三" are conjectures, NOT attested variant readings.
No source emendation, no external astronomical ephemeris, stdlib only.
Usage: python P81.py [path/to/pinned/T21n1308.xml]
With original TEI checks Git blob SHA and exact year-row snippets.
"""
import hashlib, sys, re
from pathlib import Path

BLOB_SHA="9f2662b004d4c7b0f00876cd05632f2dc03fb7de"
NAMES="奎婁胃昴畢觜參井鬼柳星張翼軫角亢氐房心尾箕斗牛女虛危室壁"
WIDTH=[17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10]
START={n:sum(WIDTH[:i]) for i,n in enumerate(NAMES)}
# x index is (year-10)/12 for S22 or (year-9)/12 for R33.
S22=[(0,95,10,"井十三"),(1,109,22,"井二十七"),
     (2,107,34,"井二十五"),(3,109,46,"井二十七"),
     (4,113,58,"鬼一"),(5,117,70,"柳二"),
     (6,122,82,"柳七")]
R33=[(0,48,9,"昴四"),(1,54,21,"昴十"),
     (2,68,33,"畢十三"),(3,63,45,"畢八"),
     (4,66,57,"畢十一"),(5,72,69,"嘴一"),
     (6,78,81,"參六")]
SOURCE_QUOTE={
9:["畢四","十八退昴四留"],
10:["四日留井十三"],
21:["五日留畢九","二十二退昴十"],
22:["八日留井二十七","二十六退井六留"],
33:["十日留畢十四","二十八退畢十三留"],
34:["十三留井二十五"],
45:["一日畢八留"],
46:["十六留井二十七"],
57:["嘴七日畢畢十一留"],
58:["二十一留鬼一"],
69:["十日退嘴一留"],
70:["二十六日留柳二"],
81:["十五退參六"],
82:["退參六留","一日留柳七"]
}
def validate_source(path):
    raw=Path(path).read_bytes()
    digest=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
    assert digest==BLOB_SHA, ("SOURCE_SHA_NOT_PINNED",digest)
    xml=raw.decode("utf-8")
    part=xml.split("歲星，",1)[1].split("營惑，",1)[0]
    paras=[m.group(2) for m in re.finditer(r'<p xml:id="([^"]+)">([\s\S]*?)</p>',part)
           if '<note place="inline">' in m.group(2)]
    assert len(paras)==83
    for year,phrases in SOURCE_QUOTE.items():
        rawrow=paras[year-1]
        flat=re.sub(r"\s+","",re.sub(r"<[^>]+>","",rawrow))
        for phrase in phrases:assert phrase in flat,(year,phrase)
    assert 'xml:id="beg' not in paras[21] and 'xml:id="beg' not in paras[32]
    assert 'xml:id="beg0432004"' in paras[69], "Y70 annotated numeral vanished"
    assert "二【大】，〔－〕【校異-原】" in xml
    print("SOURCE_LOCKED",digest,"YEARS",len(paras))
def linear(data,test_index,omitted=()):
    train=[(x,y) for x,y,year,word in data if x!=test_index and x not in omitted]
    mx=sum(x for x,y in train)/len(train)
    my=sum(y for x,y in train)/len(train)
    slope=sum((x-mx)*(y-my) for x,y in train)/sum((x-mx)**2 for x,y in train)
    return my+slope*(test_index-mx),slope,len(train)
def approx(a,b,epsilon=1e-9):assert abs(a-b)<epsilon,(a,b)
def main():
    assert sum(WIDTH)==365
    assert (START["昴"],START["畢"],START["觜"],START["參"],START["井"],START["鬼"],START["柳"])==(44,55,71,72,82,112,115)
    if len(sys.argv)>1:validate_source(sys.argv[1])
    else:print("FROZEN_QUOTES_ONLY__NO_FULL_TEI_VERIFICATION")
    p22=linear(S22,1)[0]
    p22_without70=linear(S22,1,(5,))[0]
    p22_without70_82=linear(S22,1,(5,6))[0]
    p33=linear(R33,2)[0]
    p33_without81=linear(R33,2,(6,))[0]
    p33_without57=linear(R33,2,(4,))[0]
    for got,exp in [(p22,100.5),(p22_without70,100.5),
                    (p22_without70_82,100.42857142857143),
                    (p33,57.913043478260875),
                    (p33_without81,57.83720930232558),
                    (p33_without57,58.15384615384615)]:
        approx(got,exp)
    # Year22 initial station; two competing 11Ch patches, only one fixes recurrence.
    y22_src_first=START["井"]+27; y22_candidate_first=START["井"]+17
    y22_src_last=START["井"]+6; y22_candidate_last=START["井"]+16
    assert (y22_src_first,y22_candidate_first,y22_src_last,y22_candidate_last)==(109,99,88,98)
    assert y22_src_first-y22_src_last==21
    assert y22_candidate_first-y22_src_last==11
    assert y22_src_first-y22_candidate_last==11
    assert abs(y22_candidate_first-p22)<abs(y22_src_first-p22)
    # Year33 retrograde endpoint.
    y33_first=START["畢"]+14; y33_last=START["畢"]+13
    y33_candidate=START["畢"]+3
    assert (y33_first,y33_last,y33_candidate)==(69,68,58)
    assert (y33_first-y33_last,y33_first-y33_candidate)==(1,11)
    assert abs(y33_candidate-p33)<abs(y33_last-p33)
    assert 14<=WIDTH[NAMES.index("畢")] and 24>WIDTH[NAMES.index("畢")]
    # P78 selected 15 station-to-retro-end sample. Corrections are conditioned
    # on this very target, so the resulting 15/15 is NOT blinded validation.
    spans={5:-11,15:-12,16:-42,19:-11,20:-11,22:-21,30:-10,
           33:-1,51:-11,54:-11,66:-11,68:-10,77:-34,78:-10,80:-11}
    fit=lambda vals:sum(abs(v+11)<=1 for v in vals.values())
    assert len(spans)==15 and fit(spans)==11
    scenario=dict(spans)
    for year in [16,22,33,77]:scenario[year]=-11
    assert fit(scenario)==15
    print("Y22 heldout",p22,"exclude_Y70",p22_without70,
          "exclude_Y70_Y82",p22_without70_82)
    print("Y22 actual 109->88 (-21); candidate A 99->88 (-11),",
          "candidate B 109->98 (-11)")
    print("Y33 heldout",p33,"exclude_Y81",p33_without81,
          "exclude_Y57",p33_without57)
    print("Y33 actual 69->68 (-1); candidate 69->58 (-11)")
    print("SELECTED_15_PAIRS original",fit(spans),"post_selected_scenario",fit(scenario),
          "NOT A BLIND SUCCESS RATE")
    print("Y22 Y33 Y77 conjectures are NOT attested readings;",
          "MONTH_ZERO and historical transmission OPEN")
    print("FROZEN_NUMERICAL_ASSERTIONS_PASS")
if __name__=="__main__":main()
