// GZ895 new interval fibers and frozen GZ894 candidate controls.
const input=[
  {
    "name": "潘智昭墓志",
    "year": 748,
    "day": "癸酉",
    "label": "丙",
    "cyclic": [
      "辰"
    ],
    "source": "金石萃编89 L41–47; 景→丙"
  },
  {
    "name": "张宁石幢记",
    "year": 1056,
    "day": "戊申",
    "label": "乙",
    "cyclic": [
      "卯"
    ],
    "source": "GZ894 frozen transcription; not freshly verified"
  },
  {
    "name": "大悯忠寺观音菩萨地宫舍利函记",
    "year": 1094,
    "day": "壬辰",
    "label": "甲",
    "cyclic": [
      "辰"
    ],
    "source": "GZ894 frozen transcription; not freshly verified"
  },
  {
    "name": "张世卿墓志铭",
    "year": 1116,
    "day": "癸酉",
    "label": "甲",
    "cyclic": [
      "寅"
    ],
    "source": "GZ894 frozen transcription; not freshly verified"
  },
  {
    "name": "郑颉墓志",
    "year": null,
    "day": "己卯",
    "label": "甲",
    "explicitBranch": "寅",
    "cyclic": [
      "子",
      "戌"
    ],
    "source": "辽代碑志研究 search excerpt 已卯→己卯 conditional; year not present"
  }
];
function run(input){
 const ring="子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬".split(""),stem="甲乙丙丁戊己庚辛壬癸",b="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n;
 const micro=Array.from({length:96},(_,t)=>({t,q:mod(Math.floor((t+2)/4),24),h:mod(Math.floor((t+4)/8),12)}));
 const fiber=ring.map((label,q)=>({q,label,clockCenter:q,slots:micro.filter(x=>x.q===q).map(x=>x.t),branches:[...new Set(micro.filter(x=>x.q===q).map(x=>b[x.h]))]}));
 const rs=input.map(x=>{const d=stem.indexOf(x.day[0]),s=stem.indexOf(x.label),c=[...b].filter((_,h)=>mod(2*d+h,10)===s),f=fiber.find(a=>a.label===x.label),overlap=f.branches.filter(y=>c.includes(y));return {...x,cyclicComputed:c,directional:f.branches,overlap,intersect:overlap.length>0,explicitHourPrediction:x.explicitBranch?stem[mod(2*d+b.indexOf(x.explicitBranch),10)]:null};});
 const pan=rs[0],checks={slots96:micro.length===96,all24: fiber.every(x=>x.slots.length===4),evenSingle:fiber.filter(x=>x.q%2===0).every(x=>x.branches.length===1),oddDouble:fiber.filter(x=>x.q%2===1).every(x=>x.branches.length===2),jia:fiber[5].branches.join("")==="寅卯",bing:fiber[11].branches.join("")==="巳午",panDisjoint:!pan.intersect&&pan.cyclicComputed.join("")==="辰",zhang1056Overlap:rs.find(x=>x.year===1056).intersect,liao1094Disjoint:!rs.find(x=>x.year===1094).intersect,zhengConditional:rs.at(-1).explicitHourPrediction==="丙",cyclicReuse:rs.every(x=>x.cyclicComputed.join("")===x.cyclic.join(""))};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,rs}));
 return {scope:"96 nominal 15min slots, equal-time coordinate model; not historical hundred-ke conversion or true azimuth; early use of later interval convention is conditional",fiber,micro,rows:rs,checks};
}
console.log(JSON.stringify(run(input),null,2));
