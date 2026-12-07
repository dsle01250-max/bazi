// Frozen GZ472 shifts, GZ875 result rows; independent research.
const input={
  "rows": [
    {
      "element": "木",
      "sheng": "亥",
      "wang": "卯",
      "mu": "未",
      "jie": "申",
      "zai": "酉",
      "sui": "戌",
      "stems": "庚辛",
      "byOpp": [
        "申",
        "酉",
        "戌"
      ],
      "byMu": [
        "申",
        "酉",
        "戌"
      ],
      "bySheng": [
        "申",
        "酉",
        "戌"
      ],
      "reverseAroundWang": [
        "戌",
        "酉",
        "申"
      ],
      "oppositeElement": "金",
      "controller": "金",
      "controlled": "土",
      "band": [
        "申",
        "庚",
        "酉",
        "辛",
        "戌"
      ],
      "killMoundOwner": "火",
      "killSeason": "金"
    },
    {
      "element": "火",
      "sheng": "寅",
      "wang": "午",
      "mu": "戌",
      "jie": "亥",
      "zai": "子",
      "sui": "丑",
      "stems": "壬癸",
      "byOpp": [
        "亥",
        "子",
        "丑"
      ],
      "byMu": [
        "亥",
        "子",
        "丑"
      ],
      "bySheng": [
        "亥",
        "子",
        "丑"
      ],
      "reverseAroundWang": [
        "丑",
        "子",
        "亥"
      ],
      "oppositeElement": "水",
      "controller": "水",
      "controlled": "金",
      "band": [
        "亥",
        "壬",
        "子",
        "癸",
        "丑"
      ],
      "killMoundOwner": "金",
      "killSeason": "水"
    },
    {
      "element": "金",
      "sheng": "巳",
      "wang": "酉",
      "mu": "丑",
      "jie": "寅",
      "zai": "卯",
      "sui": "辰",
      "stems": "甲乙",
      "byOpp": [
        "寅",
        "卯",
        "辰"
      ],
      "byMu": [
        "寅",
        "卯",
        "辰"
      ],
      "bySheng": [
        "寅",
        "卯",
        "辰"
      ],
      "reverseAroundWang": [
        "辰",
        "卯",
        "寅"
      ],
      "oppositeElement": "木",
      "controller": "火",
      "controlled": "木",
      "band": [
        "寅",
        "甲",
        "卯",
        "乙",
        "辰"
      ],
      "killMoundOwner": "水",
      "killSeason": "木"
    },
    {
      "element": "水",
      "sheng": "申",
      "wang": "子",
      "mu": "辰",
      "jie": "巳",
      "zai": "午",
      "sui": "未",
      "stems": "丙丁",
      "byOpp": [
        "巳",
        "午",
        "未"
      ],
      "byMu": [
        "巳",
        "午",
        "未"
      ],
      "bySheng": [
        "巳",
        "午",
        "未"
      ],
      "reverseAroundWang": [
        "未",
        "午",
        "巳"
      ],
      "oppositeElement": "火",
      "controller": "土",
      "controlled": "火",
      "band": [
        "巳",
        "丙",
        "午",
        "丁",
        "未"
      ],
      "killMoundOwner": "木",
      "killSeason": "火"
    }
  ],
  "ring": [
    "子",
    "癸",
    "丑",
    "艮",
    "寅",
    "甲",
    "卯",
    "乙",
    "辰",
    "巽",
    "巳",
    "丙",
    "午",
    "丁",
    "未",
    "坤",
    "申",
    "庚",
    "酉",
    "辛",
    "戌",
    "乾",
    "亥",
    "壬"
  ],
  "strict": [
    [
      "未",
      "亥"
    ],
    [
      "戌",
      "寅"
    ],
    [
      "丑",
      "巳"
    ],
    [
      "辰",
      "申"
    ]
  ],
  "yin": [
    [
      "乙",
      "戌",
      "午"
    ],
    [
      "丁己",
      "丑",
      "酉"
    ],
    [
      "辛",
      "辰",
      "子"
    ],
    [
      "癸",
      "未",
      "卯"
    ]
  ],
  "shifts": [
    1,
    7,
    13,
    19
  ]
};
function run(x){const {rows,ring,strict,yin,shifts}=x,m=(n,d)=>((n%d)+d)%d,i=b=>ring.indexOf(b),B=n=>ring[2*m(n,12)],stage=b=>rows.some(r=>r.sheng===b)?"生":rows.some(r=>r.wang===b)?"旺":"墓",owner=b=>rows.find(r=>r.sheng===b||r.wang===b||r.mu===b).element,checks=[],ck=(n,v)=>{if(!v)throw Error(n);checks.push(n)};const roles=Object.fromEntries(rows.flatMap(r=>r.band.map((b,j)=>[b,["劫","伏兵","灾","大祸","岁"][j]])));for(const b of ring.filter(b=>!(b in roles)))roles[b]="四维";const outputs=shifts.map(d=>{const rr=rows.map(r=>{const corner=m(i(r.sui)+d,24),next=B(Math.ceil(corner/2)),prev=B(Math.floor(corner/2));return {input:r.element,kill:r.sui,moundOwner:r.killMoundOwner,corner:ring[corner],next,prev,nextOwner:owner(next),prevOwner:owner(prev),nextStage:stage(next),prevStage:stage(prev),sameInput:owner(next)===r.element,sameMound:owner(next)===r.killMoundOwner,strict:strict.some(([a,b])=>a===r.sui&&b===next)}});const full=ring.map((b,j)=>({source:b,role:roles[b],dest:ring[m(j+d,24)]}));const stages=rows.flatMap(r=>[r.sheng,r.wang,r.mu].map(b=>({b,stage:stage(b),next:stage(B(Math.ceil(m(i(b)+d,24)/2))),prev:stage(B(Math.floor(m(i(b)+d,24)/2)))})));return {d,rr,full,stages,strictHits:rr.filter(r=>r.strict).length,inputHits:rr.filter(r=>r.sameInput).length,moundHits:rr.filter(r=>r.sameMound).length}});const yinShift=yin.map(([stem,a,b])=>({stem,a,b,d:m((i(b)-i(a))/2,12),targetStage:stage(b)}));const inverse=strict.map(([a,b])=>({from:b,to:a,shift:m((i(a)-i(b))/2,12)}));const classMaps=outputs.map(o=>Object.fromEntries([...new Set(Object.values(roles))].map(r=>[r,[...new Set(o.full.filter(t=>t.role===r).map(t=>m(i(t.dest),6)))]])));ck("four old shifts reused",outputs.length===4);ck("all corners",outputs.every(o=>o.rr.every(r=>["艮","巽","坤","乾"].includes(r.corner))));ck("next all births",outputs.every(o=>o.rr.every(r=>r.nextStage==="生")));ck("prev all tombs",outputs.every(o=>o.rr.every(r=>r.prevStage==="墓")));ck("strict unique d7",outputs.map(o=>o.strictHits).join()==="0,4,0,0");ck("input owner unique d1",outputs.map(o=>o.inputHits).join()==="4,0,0,0");ck("mound owner equals strict",outputs.every(o=>o.moundHits===o.strictHits));ck("each origin visits four owners",rows.every(r=>new Set(outputs.map(o=>o.rr.find(y=>y.input===r.element).nextOwner)).size===4));ck("class maps identical",classMaps.every(a=>JSON.stringify(a)===JSON.stringify(classMaps[0])));ck("all twelve next stages advance",outputs.every(o=>o.stages.every(t=>t.next===({生:"旺",旺:"墓",墓:"生"})[t.stage])));ck("all twelve prev stages unchanged",outputs.every(o=>o.stages.every(t=>t.prev===t.stage)));ck("yin explicit reverse shift",yinShift.every(r=>r.d===8&&r.targetStage==="旺"));ck("yin not four-birth gate",!outputs.some(o=>m((o.d+1)/2,12)===8));ck("strict inverse shift8",inverse.every(r=>r.shift===8));return {scope:"Conditional re-use of four GZ472 rotations, GZ875 bands. Forward projection is Qing double-mountain symbolic choice; not physical hours or actual divination. Strict same-element relation explicit in late texts. No historical transmission claim.",outputs,classMaps,yinShift,inverse,checks}}
console.log(JSON.stringify(run(input),null,2));
