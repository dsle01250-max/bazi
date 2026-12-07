// GZ877 frozen GZ876 pairs and Liuren Daquan text examples, conditional independent experiment.
const input={
  "stems": [
    "甲",
    "乙",
    "丙",
    "丁",
    "戊",
    "己",
    "庚",
    "辛",
    "壬",
    "癸"
  ],
  "elements": [
    "木",
    "火",
    "土",
    "金",
    "水"
  ],
  "branches": [
    "子",
    "丑",
    "寅",
    "卯",
    "辰",
    "巳",
    "午",
    "未",
    "申",
    "酉",
    "戌",
    "亥"
  ],
  "branchE": [
    "水",
    "土",
    "木",
    "木",
    "土",
    "火",
    "火",
    "土",
    "金",
    "金",
    "土",
    "水"
  ],
  "stemM": [
    "未",
    "戌",
    "戌",
    "丑",
    "戌",
    "丑",
    "丑",
    "辰",
    "辰",
    "未"
  ],
  "stemB": [
    "亥",
    "午",
    "寅",
    "酉",
    "寅",
    "酉",
    "巳",
    "子",
    "申",
    "卯"
  ],
  "groupM": [
    "未",
    "未",
    "戌",
    "戌",
    "辰",
    "辰",
    "丑",
    "丑",
    "辰",
    "辰"
  ],
  "groupB": [
    "亥",
    "亥",
    "寅",
    "寅",
    "申",
    "申",
    "巳",
    "巳",
    "申",
    "申"
  ],
  "ownM": [
    "辰",
    "辰",
    "未",
    "未",
    "丑",
    "丑",
    "戌",
    "戌",
    "丑",
    "丑"
  ],
  "trines": [
    [
      "木",
      "亥卯未"
    ],
    [
      "火",
      "寅午戌"
    ],
    [
      "金",
      "巳酉丑"
    ],
    [
      "水",
      "申子辰"
    ]
  ],
  "strict": [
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
    ],
    [
      "未",
      "亥"
    ]
  ],
  "yin": [
    {
      "stem": "乙",
      "a": "戌",
      "b": "午",
      "d": 8,
      "targetStage": "旺"
    },
    {
      "stem": "丁己",
      "a": "丑",
      "b": "酉",
      "d": 8,
      "targetStage": "旺"
    },
    {
      "stem": "辛",
      "a": "辰",
      "b": "子",
      "d": 8,
      "targetStage": "旺"
    },
    {
      "stem": "癸",
      "a": "未",
      "b": "卯",
      "d": 8,
      "targetStage": "旺"
    }
  ]
};
function run(x){const {stems,elements,branches,branchE,stemM,stemB,groupM,groupB,ownM,trines,strict,yin}=x;const m=(a,n)=>((a%n)+n)%n,idx=b=>branches.indexOf(b),shift=(top,bot)=>m(idx(top)-idx(bot),12),rel=(actor,target)=>["same","generated","controlled","controller","generator"][m(elements.indexOf(target)-elements.indexOf(actor),5)],checks=[],ck=(n,v)=>{if(!v)throw Error(n);checks.push(n)};const rows=stems.map((s,i)=>({s,e:elements[Math.floor(i/2)],direction:i%2?-1:1,dayM:stemM[i],dayB:stemB[i],phaseM:groupM[i],phaseB:groupB[i],sameM:stemM[i]===groupM[i],sameB:stemB[i]===groupB[i],dayOffset:shift(stemM[i],stemB[i]),phaseOffset:shift(groupM[i],groupB[i]),selfM:ownM[i],selfOffset:shift(ownM[i],groupB[i]),selfInverse:shift(groupB[i],ownM[i])}));const addressRows=rows.flatMap(r=>branches.map(b=>({s:r.s,b,day:b===r.dayM,phase:b===r.phaseM})));const table=rows.flatMap(r=>trines.map(([e,t])=>{const rr=[...t].map(b=>({b,e:branchE[idx(b)],relation:rel(branchE[idx(b)],r.e)}));const local=rr.some(z=>z.relation==="generated"),composite=rel(e,r.e)==="generated",support=rr.filter(z=>z.relation==="generated"),suppressed=support.filter(z=>rel(e,z.e)==="controlled");return {stem:r.s,element:r.e,trine:e,t,rr,local,composite,support,suppressed}}));const example=table.find(r=>r.stem==="辛"&&r.trine==="木");const category=table.reduce((a,r)=>{let k=Number(r.local)+"/"+Number(r.composite);a[k]=(a[k]||0)+1;return a},{});const offsets={sameMoundOverlay:strict.map(([a,b])=>shift(a,b)),sameBirthIntoMound:strict.map(([a,b])=>shift(b,a)),crossMoundOverlay:[["辰","亥"],["未","寅"],["丑","申"],["戌","巳"]].map(([a,b])=>shift(a,b)),crossBirthIntoMound:[["亥","辰"],["寅","未"],["申","丑"],["巳","戌"]].map(([a,b])=>shift(a,b)),yinMoundOverlay:yin.map(r=>shift(r.a,r.b))};const hist={};for(const r of addressRows){const k=Number(r.day)+"/"+Number(r.phase);hist[k]=(hist[k]||0)+1};ck("day phase shared only four",rows.filter(r=>r.sameM).length===4);ck("birth shared only four",rows.filter(r=>r.sameB).length===4);ck("both shared same stems",rows.every(r=>r.sameM===r.sameB));ck("day phase predicates 12 disagreements",addressRows.filter(r=>r.day!==r.phase).length===12);ck("day offset from polarity",rows.every(r=>r.dayOffset===m(8*r.direction,12)));ck("phase offset constant8",rows.every(r=>r.phaseOffset===8));ck("same and cross top-bottom distinct",Object.entries(offsets).filter(([k])=>k!=="yinMoundOverlay").map(([,v])=>[...new Set(v)].join()).join()==="8,4,5,7");ck("yin overlay same shift as yang inverse",offsets.yinMoundOverlay.every(v=>v===4));ck("four group source self offset5",rows.every(r=>r.selfOffset===5&&r.selfInverse===7));ck("40 trine stem conditional rows",table.length===40);ck("example local support and composite not support",example.local&&!example.composite&&example.support.map(z=>z.b).join()==="未");ck("example support controlled by composite",example.suppressed.map(z=>z.b).join()==="未");ck("composite and local disagree",table.some(r=>r.local!==r.composite));return {scope:"Nominal branch coordinate; phase-group examples in Liuren Daquan retained even when they differ from its day-stem rule. Traditional relation labels only. Trine table is a conditional comparison of raw branch elements vs recognized trine transformation, not a generator of actual three transmissions or empirical predictions.",rows,addressRows,hist,offsets,table,category,example,checks}}
console.log(JSON.stringify(run(input),null,2));
