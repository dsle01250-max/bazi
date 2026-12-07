// GZ894 new recorded inscription inputs, reuse known H formula
const input=[
  {
    "name": "非觉大师塔记",
    "year": 1083,
    "monthStart": "甲辰",
    "dayNo": 17,
    "day": "庚申",
    "hour": "甲申",
    "source": "辽代碑志铭记中的纪时法研究 L150; 全辽文卷9检索线索"
  },
  {
    "name": "金山演教院千人邑记",
    "year": 1103,
    "monthStart": "丁未",
    "dayNo": 15,
    "day": "辛未",
    "hour": "乙未",
    "source": "八琼室金石补正续编识典 L28; 辽代碑志研究 L178"
  },
  {
    "name": "灵感寺释迦佛舍利塔碑铭",
    "year": 1116,
    "monthStart": "壬戌",
    "dayNo": 13,
    "day": "甲戌",
    "hour": "丙寅",
    "source": "全辽文卷11 L149（戍作戌规范化）; 塔子沟纪略电子"
  }
],controls=[
  {
    "name": "夏蕴石棺记",
    "year": 1051,
    "day": null,
    "hourStem": "乙",
    "independentBranch": null,
    "source": "全辽文13 L84"
  },
  {
    "name": "张宁石幢记",
    "year": 1056,
    "monthStart": "庚辰",
    "dayNo": 29,
    "hourStem": "乙",
    "independentBranch": null,
    "source": "全辽文13 L90"
  },
  {
    "name": "大悯忠寺观音菩萨地宫舍利函记",
    "year": 1094,
    "monthStart": "辛未",
    "dayNo": 22,
    "day": "壬辰",
    "hourStem": "甲",
    "independentBranch": null,
    "source": "光绪顺天府志 L158"
  },
  {
    "name": "张世卿墓志铭",
    "year": 1116,
    "monthStart": "甲子",
    "dayNo": 10,
    "day": "癸酉",
    "hourStem": "甲",
    "independentBranch": null,
    "source": "全辽文11 L154"
  }
];
function run(input,controls){
 const stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n;
 const cyc=Array.from({length:60},(_,i)=>stems[i%10]+branches[i%12]),H=(d,h)=>mod(2*d+h,10);
 const complete=input.map(r=>{const i=cyc.indexOf(r.monthStart),j=cyc.indexOf(r.day),k=mod(i+r.dayNo-1,60),d=j%10,h=branches.indexOf(r.hour[1]),s=stems.indexOf(r.hour[0]);return {...r,derivedDay:cyc[k],dayMatches:j===k,dayStemSame:j%10===k%10,expected:stems[H(d,h)]+branches[h],matches:H(d,h)===s,observedStem:s,h,dayStem:d,shift:mod(s-h,10),correctedPrediction:stems[H(k%10,h)]+branches[h]};});
 const incomplete=controls.map(r=>{const k=r.monthStart?mod(cyc.indexOf(r.monthStart)+r.dayNo-1,60):null;const d=r.day?stems.indexOf(r.day[0]):k===null?null:k%10;const s=stems.indexOf(r.hourStem);const possible=d===null?null:Array.from({length:12},(_,h)=>h).filter(h=>H(d,h)===s).map(h=>branches[h]);return {...r,derivedDay:k===null?null:cyc[k],possibleBranches:possible,eligible:false,conditionalAtYin:r.hourStem==="甲"&&d!==null?stems[H(d,2)]:null};});
 const checks={allPost1059:complete.every(r=>r.year>1059),allThreeMatch:complete.every(r=>r.matches),twoDayConsistent:complete.filter(r=>r.dayMatches).length===2,branchErrorNotStemError:!complete[1].dayMatches&&complete[1].dayStemSame&&complete[1].correctedPrediction===complete[1].expected,pre1059NoTriple:incomplete.filter(r=>r.year<1059).every(r=>!r.eligible),twoSingleJiaDifferent:incomplete[2].conditionalAtYin==="壬"&&incomplete[3].conditionalAtYin==="甲",distinctShifts:new Set(complete.map(r=>r.shift)).size===3,oneFixedHourMapNotExcluded:new Set(complete.map(r=>r.h)).size===complete.length};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {scope:"transmitted transcriptions not original rubbings, modulo60 month-start internal checks only, no historical month reconstruction; directional 甲=寅 is conditional on cited parallel",complete,incomplete,checks};
}
console.log(JSON.stringify(run(input,controls),null,2));
