// GZ878 frozen GZ877 trines/phase rows, source examples; independent research.
const input={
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
  "stems": [
    {
      "s": "甲",
      "e": "木"
    },
    {
      "s": "乙",
      "e": "木"
    },
    {
      "s": "丙",
      "e": "火"
    },
    {
      "s": "丁",
      "e": "火"
    },
    {
      "s": "戊",
      "e": "土"
    },
    {
      "s": "己",
      "e": "土"
    },
    {
      "s": "庚",
      "e": "金"
    },
    {
      "s": "辛",
      "e": "金"
    },
    {
      "s": "壬",
      "e": "水"
    },
    {
      "s": "癸",
      "e": "水"
    }
  ],
  "elements": [
    "木",
    "火",
    "土",
    "金",
    "水"
  ],
  "trines": [
    {
      "e": "木",
      "t": "亥卯未"
    },
    {
      "e": "火",
      "t": "寅午戌"
    },
    {
      "e": "金",
      "t": "巳酉丑"
    },
    {
      "e": "水",
      "t": "申子辰"
    }
  ],
  "cases": [
    {
      "day": "壬",
      "t": "午丑申",
      "expected": "forwardGeneration"
    },
    {
      "day": "丙寅",
      "t": "子未寅",
      "expected": "reverseControl"
    },
    {
      "day": "丙戌",
      "t": "子未寅",
      "expected": "reverseControl"
    },
    {
      "day": "丙午",
      "t": "子未寅",
      "expected": "reverseControl"
    },
    {
      "day": "甲戌",
      "t": "子未寅",
      "expected": "endpoint"
    },
    {
      "day": "甲午",
      "t": "酉辰亥",
      "expected": "endpoint"
    },
    {
      "day": "甲寅",
      "t": "酉辰亥",
      "expected": "endpoint"
    },
    {
      "day": "丁丑",
      "t": "卯戌巳",
      "expected": "endpoint"
    },
    {
      "day": "己丑",
      "t": "卯戌巳",
      "expected": "endpoint"
    },
    {
      "day": "己亥",
      "t": "午丑申",
      "expected": "endpoint"
    }
  ],
  "dun": [
    {
      "day": "戊寅",
      "branch": "子",
      "expect": "丙"
    },
    {
      "day": "丙午",
      "branch": "子",
      "expect": "壬"
    }
  ],
  "absolute": [
    "午丑申",
    "子未寅",
    "卯戌巳",
    "酉辰亥"
  ]
};
function run(x){const {branches,branchE,stems,elements,trines,cases,dun,absolute}=x;const m=(a,n)=>((a%n)+n)%n,idx=b=>branches.indexOf(b),e=b=>branchE[idx(b)],de=s=>stems.find(z=>z.s===s).e,rel=(a,b)=>m(elements.indexOf(b)-elements.indexOf(a),5),rname=["同","生","克","被克","被生"],step=t=>[m(idx(t[1])-idx(t[0]),12),m(idx(t[2])-idx(t[1]),12)],checks=[],ck=(n,v)=>{if(!v)throw Error(n);checks.push(n)};function classify(t,s){const v=[...t].map(e),day=de(s),f=[rel(v[0],v[1]),rel(v[1],v[2]),rel(v[2],day)],r=[rel(v[2],v[1]),rel(v[1],v[0]),rel(v[0],day)],fgen=f.every(z=>z===1),rgen=r.every(z=>z===1),fcon=f.every(z=>z===2),rcon=r.every(z=>z===2);return {t,s,values:v,day,step:step(t),forward:f.map(z=>rname[z]),reverse:r.map(z=>rname[z]),forwardGeneration:fgen,reverseGeneration:rgen,forwardControl:fcon,reverseControl:rcon,endpoint:[rel(v[0],day)===1,rel(v[2],day)===1],trine:trines.find(z=>[...z.t].sort().join("")===[...t].sort().join(""))?.e??null}}const originals=cases.map(c=>({...c,...classify(c.t,c.day[0])}));function perm(t){return [...t].flatMap((a,i)=>[...t].filter((_,j)=>j!==i).map((b,j)=>a+b+[...t].find(c=>c!==a&&c!==b)))}const tri=trines.flatMap(z=>perm(z.t).flatMap(t=>stems.map(s=>({...classify(t,s.s),compositeGenerates:rel(z.e,s.e)===1,compositeControls:rel(z.e,s.e)===2}))));const abs=absolute.flatMap(t=>[t,[...t].reverse().join("")].flatMap(q=>stems.map(s=>classify(q,s.s))));const full=r=>r.forwardGeneration||r.reverseGeneration||r.forwardControl||r.reverseControl;const totals=rs=>({n:rs.length,fg:rs.filter(r=>r.forwardGeneration).length,rg:rs.filter(r=>r.reverseGeneration).length,fc:rs.filter(r=>r.forwardControl).length,rc:rs.filter(r=>r.reverseControl).length,full:rs.filter(full).length,endpoint:rs.filter(r=>r.endpoint.some(Boolean)).length});function dunStem(day,b){const s=stems.findIndex(r=>r.s===day[0]),start=m(idx(day[1])-s,12),n=m(idx(b)-start,12);return {day,branch:b,xunStart:branches[start],distance:n,stem:n<10?stems[n].s:null}}const dunRows=dun.map(r=>{const a=dunStem(r.day,r.branch);return {...r,...a,branchRelation:rname[rel(e(r.branch),de(r.day[0]))],stemRelation:rname[rel(de(a.stem),de(r.day[0]))]}});const days=Array.from({length:60},(_,i)=>stems[i%10].s+branches[i%12]);const dunControl=days.map(day=>{const r=dunStem(day,"子");return {...r,stemRelation:r.stem?rname[rel(de(r.stem),de(day[0]))]:null}});const hist=dunControl.reduce((a,r)=>(a[r.stemRelation??"空"]=(a[r.stemRelation??"空"]||0)+1,a),{});const rotating=absolute.map(t=>({t,steps:step(t),classes:[...t].map(b=>idx(b)%3),rev:[...t].reverse().join(""),revSteps:step([...t].reverse().join(""))}));const triSummary=trines.map(z=>({e:z.e,...totals(tri.filter(r=>r.trine===z.e)),compositeGen:tri.filter(r=>r.trine===z.e&&r.compositeGenerates).length,fullGenAndCompositeGen:tri.filter(r=>r.trine===z.e&&(r.forwardGeneration||r.reverseGeneration)&&r.compositeGenerates).length}));const examples=[classify("申亥寅","丙"),classify("寅亥申","丙"),classify("戌午寅","丙"),classify("寅午戌","丙")];ck("source ten rows reproduce stated chain or endpoints",originals.every(r=>r.expected==="endpoint"?r.endpoint.some(Boolean):r[r.expected]));ck("source four triples step seven",rotating.every(r=>r.steps.join()==="7,7"&&r.revSteps.join()==="5,5"));ck("source four triples cardinal grave birth",rotating.every(r=>r.classes.join()==="0,1,2"));ck("source triples no trine",abs.every(r=>r.trine===null));ck("trine permutations all step four or eight",tri.every(r=>r.step.join()==="4,4"||r.step.join()==="8,8"));ck("trine 240 unique",tri.length===240&&new Set(tri.map(r=>r.t+r.s)).size===240);ck("trine reversal preserves composite",tri.every(r=>{let q=tri.find(z=>z.s===r.s&&z.t===[...r.t].reverse().join(""));return q.compositeGenerates===r.compositeGenerates&&q.compositeControls===r.compositeControls}));ck("trine reversal exchanges direction",tri.every(r=>{let q=tri.find(z=>z.s===r.s&&z.t===[...r.t].reverse().join(""));return q.forwardGeneration===r.reverseGeneration&&q.forwardControl===r.reverseControl}));ck("dun reproduces two source examples",dunRows.every(r=>r.stem===r.expect));ck("dun distinguishes same first branch",dunRows[0].stemRelation==="生"&&dunRows[1].stemRelation==="克");ck("fixed zi xun null10",dunControl.filter(r=>!r.stem).length===10);ck("six bing source forward and reverse synthetic",examples[0].forwardGeneration&&examples[1].reverseGeneration);ck("fire trine reversal swaps birth tomb endpoints",examples[2].t[0]===examples[3].t[2]&&examples[2].trine===examples[3].trine);return {scope:"Finite conditional address and ordinary five-phase relations, four named Jue sequences plus reversals (not asserted exhaustive native Si Jue chart set). Trine permutation and fixed zi day-stem control do not assert reachability in a real chart. Source examples as text; not empirical divination.",originals,rotating,abs,tri,triSummary,absSummary:totals(abs),triTotals:totals(tri),dunRows,dunControl,hist,examples,checks}}
console.log(JSON.stringify(run(input),null,2));
