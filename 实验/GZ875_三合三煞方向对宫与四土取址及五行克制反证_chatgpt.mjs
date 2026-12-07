// GZ875 frozen inputs from GZ749 and GZ874; standalone independent experiment.
const input={
  "addresses": [
    {
      "i": 0,
      "branch": "寅",
      "q": 0,
      "r": 0,
      "season": "木",
      "stage": "长生",
      "trine": "火",
      "t": 1,
      "inverse": 0
    },
    {
      "i": 1,
      "branch": "卯",
      "q": 0,
      "r": 1,
      "season": "木",
      "stage": "旺",
      "trine": "木",
      "t": 0,
      "inverse": 1
    },
    {
      "i": 2,
      "branch": "辰",
      "q": 0,
      "r": 2,
      "season": "木",
      "stage": "墓",
      "trine": "水",
      "t": 3,
      "inverse": 2
    },
    {
      "i": 3,
      "branch": "巳",
      "q": 1,
      "r": 0,
      "season": "火",
      "stage": "长生",
      "trine": "金",
      "t": 2,
      "inverse": 3
    },
    {
      "i": 4,
      "branch": "午",
      "q": 1,
      "r": 1,
      "season": "火",
      "stage": "旺",
      "trine": "火",
      "t": 1,
      "inverse": 4
    },
    {
      "i": 5,
      "branch": "未",
      "q": 1,
      "r": 2,
      "season": "火",
      "stage": "墓",
      "trine": "木",
      "t": 0,
      "inverse": 5
    },
    {
      "i": 6,
      "branch": "申",
      "q": 2,
      "r": 0,
      "season": "金",
      "stage": "长生",
      "trine": "水",
      "t": 3,
      "inverse": 6
    },
    {
      "i": 7,
      "branch": "酉",
      "q": 2,
      "r": 1,
      "season": "金",
      "stage": "旺",
      "trine": "金",
      "t": 2,
      "inverse": 7
    },
    {
      "i": 8,
      "branch": "戌",
      "q": 2,
      "r": 2,
      "season": "金",
      "stage": "墓",
      "trine": "火",
      "t": 1,
      "inverse": 8
    },
    {
      "i": 9,
      "branch": "亥",
      "q": 3,
      "r": 0,
      "season": "水",
      "stage": "长生",
      "trine": "木",
      "t": 0,
      "inverse": 9
    },
    {
      "i": 10,
      "branch": "子",
      "q": 3,
      "r": 1,
      "season": "水",
      "stage": "旺",
      "trine": "水",
      "t": 3,
      "inverse": 10
    },
    {
      "i": 11,
      "branch": "丑",
      "q": 3,
      "r": 2,
      "season": "水",
      "stage": "墓",
      "trine": "金",
      "t": 2,
      "inverse": 11
    }
  ],
  "planet": [
    {
      "element": "木",
      "planet": "岁星",
      "own": "甲乙",
      "controller": "金",
      "controllerStem": "庚辛",
      "yisi": 12,
      "kaiyuan": 12,
      "jingzhou": 120
    },
    {
      "element": "火",
      "planet": "荧惑",
      "own": "丙丁",
      "controller": "水",
      "controllerStem": "壬癸",
      "yisi": 40,
      "kaiyuan": 43,
      "jingzhou": 80
    },
    {
      "element": "土",
      "planet": "填星",
      "own": "戊己",
      "controller": "木",
      "controllerStem": "甲乙",
      "yisi": 28,
      "kaiyuan": 28,
      "jingzhou": 60
    },
    {
      "element": "金",
      "planet": "太白",
      "own": "庚辛",
      "controller": "火",
      "controllerStem": "丙丁",
      "yisi": 8,
      "kaiyuan": 8,
      "jingzhou": 40
    },
    {
      "element": "水",
      "planet": "辰星",
      "own": "壬癸",
      "controller": "土",
      "controllerStem": "戊己",
      "yisi": 10,
      "kaiyuan": 10,
      "jingzhou": 20
    }
  ],
  "source": [
    [
      "木",
      "申",
      "酉",
      "戌",
      "庚辛"
    ],
    [
      "火",
      "亥",
      "子",
      "丑",
      "壬癸"
    ],
    [
      "金",
      "寅",
      "卯",
      "辰",
      "甲乙"
    ],
    [
      "水",
      "巳",
      "午",
      "未",
      "丙丁"
    ]
  ],
  "ring": [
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
    "壬",
    "子",
    "癸",
    "丑",
    "艮"
  ]
};
function run(input){const {addresses,planet,source,ring}=input;const m=(n,d)=>((n%d)+d)%d;const b=i=>addresses[m(i,12)].branch;const checks=[];const check=(name,v)=>{if(!v)throw Error(name);checks.push(name)};const rows=source.map(([element,jie,zai,sui,stems])=>{const a=addresses.filter(x=>x.trine===element);const [sheng,wang,mu]=["长生","旺","墓"].map(s=>a.find(x=>x.stage===s).i);const opp=m(wang+6,12);const dir=addresses[opp].season;const controller=planet.find(x=>x.element===element).controller;const controlled=planet.find(x=>x.controller===element).element;const five=ring.slice();const k=ring.indexOf(jie);const band=Array.from({length:5},(_,i)=>five[m(k+i,24)]);return {element,sheng:b(sheng),wang:b(wang),mu:b(mu),jie,zai,sui,stems,byOpp:[b(opp-1),b(opp),b(opp+1)],byMu:[b(mu+1),b(mu+2),b(mu+3)],bySheng:[b(sheng+9),b(sheng+10),b(sheng+11)],reverseAroundWang:[b(wang-5),b(wang-6),b(wang-7)],oppositeElement:dir,controller,controlled,band,killMoundOwner:addresses.find(x=>x.branch===sui).trine,killSeason:addresses.find(x=>x.branch===sui).season}});const memberRows=addresses.map(a=>{const target=rows.find(r=>r.element===a.trine).sui;return {branch:a.branch,trine:a.trine,stage:a.stage,kill:target,delta:m(addresses.find(x=>x.branch===target).i-a.i,12)}});const shiftScores=Array.from({length:12},(_,d)=>({d,hits:memberRows.filter(x=>x.delta===d).length}));const counts=[0,0,0,0,0];for(const a of memberRows)for(const b of memberRows)for(const c of memberRows)for(const d of memberRows)counts[new Set([a.kill,b.kill,c.kill,d.kill]).size]++;const omitted=ring.filter(x=>!rows.some(r=>r.band.includes(x)));check("12 frozen branches",addresses.length===12);check("three addresses per element",rows.every(r=>memberRows.filter(x=>x.trine===r.element).length===3));check("opposition 12/12",rows.every(r=>r.byOpp.join("")===r.jie+r.zai+r.sui));check("after tomb 12/12",rows.every(r=>r.byMu.join("")===r.jie+r.zai+r.sui));check("before birth 12/12",rows.every(r=>r.bySheng.join("")===r.jie+r.zai+r.sui));check("reverse swaps edge roles",rows.every(r=>r.reverseAroundWang.join("")===r.sui+r.zai+r.jie));check("all kill soil addresses",rows.every(r=>addresses.find(x=>x.branch===r.sui).r===2));check("kill mound owner next element not self",rows.every(r=>r.killMoundOwner!==r.element));check("direction not five phase controller",rows.filter(r=>r.oppositeElement===r.controller).length===2);check("opposition also controlled",rows.filter(r=>r.oppositeElement===r.controlled).length===2);check("five consecutive directions stems match",rows.every(r=>r.band.join("")===r.jie+r.stems[0]+r.zai+r.stems[1]+r.sui));check("20 covered four corners excluded",omitted.join("")==="巽坤乾艮");check("no raw translation 12/12",Math.max(...shiftScores.map(x=>x.hits))===4);check("four-layer counts",counts.join(",")==="0,324,6804,11664,1944");return {scope:"Conditional nominal branch and 24-direction addressing; no real almanac, omen validation or historical transmission. Four independent branch layers only a combinatorial control, not chronology.",rows,memberRows,shiftScores,fourLayerUnionCounts:counts,omitted,checks}}
console.log(JSON.stringify(run(input),null,2));
