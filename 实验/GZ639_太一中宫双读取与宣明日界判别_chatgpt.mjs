import {readFileSync} from 'node:fs';
function run(tai,soil,cal,medical){
 const mod=(a,b)=>((a%b)+b)%b,role={1:"君",3:"相",5:"吏",7:"将",9:"百姓"},element={1:"水",3:"木",5:"土",7:"金",9:"火"};
 const ideal=tai.sections.flatMap(s=>s.rows.map(r=>{let t=s.s*45+r.d,i=mod(t-45,360);return {t,i,P:r.P,cont:1+t%9,season:soil.days[i].old,middle:soil.days[i].middle,cardinal:t%90===0?s.a:null}}));
 const compare=(a,b)=>({a:a.filter(Boolean).length,b:b.filter(Boolean).length,intersection:a.filter((v,i)=>v&&b[i]).length,diff:a.filter((v,i)=>v!==b[i]).length});
 const masks={daily:ideal.map(r=>r.cont===5),section:ideal.map(r=>r.P===5),season:ideal.map(r=>r.season),middle:ideal.map(r=>r.middle)};
 const comparisons={};for(const k of ["daily","section"])for(const j of ["season","middle"])comparisons[k+"/"+j]=compare(masks[k],masks[j]);
 const events=ideal.filter(r=>r.cardinal!==null).map(r=>({t:r.t,annual:r.cardinal,day:r.cont,reset:r.P,role:role[r.cardinal],dailyRole:role[r.cont]}));
 const sourcePalaces=medical.disaster.map(r=>({year:r.year,p:r.source,e:r.element,role:role[r.source],same:element[r.source]===r.element}));
 const hist={},details=[];const add=(k,n)=>{(hist[k]??={})[n]=((hist[k]??{})[n]||0)+1};
 for(let p=0;p<cal.phaseRows.length;p++){
  const [end,omitted,soilCivil,,,,bounds]=cal.phaseRows[p],skip=new Set(omitted),valid=Array.from({length:end},(_,i)=>i).filter(i=>!skip.has(i));
  if(valid.length!==360)throw Error("prior inverse");
  const soilCivilMask=Array.from({length:end},(_,d)=>[0,1,2,3].some(q=>d>=bounds[3*q]&&d<bounds[3*q+2]));
  const rankCenter=Array.from({length:end},()=>false);for(let i=4;i<360;i+=9)rankCenter[valid[i]]=true;
  const phase=Array.from({length:9},(_,a)=>{const c=valid.filter(d=>d%9===a),all=Array.from({length:end},(_,d)=>d%9===a),centerSet=new Set(c);return [c.length,c.filter(d=>soilCivilMask[d]).length,all.filter(Boolean).length,all.filter((v,i)=>v&&soilCivilMask[i]).length,valid.filter((d,i)=>centerSet.has(d)&&i%9===4).length]});
  const e=compare(rankCenter,soilCivilMask);if(e.b!==soilCivil)throw Error("prior soil");
  const best=Math.max(...phase.map(x=>x[1])),maxCivil=Math.max(...phase.map(x=>x[3])),a4=phase[4];
  add("rankCenterSoil",e.intersection);add("civilValidBest",best);add("civilAllBest",maxCivil);add("civilPhase4VsRank",a4[4]);add("soilCivil",e.b);
  // Lossless 90-character encoding: each of the 45 nonnegative integers is two base36 digits.
  details.push([p,end,e.b,e.intersection,best,maxCivil,a4[4],phase.flat().map(x=>x.toString(36).padStart(2,"0")).join("")]);
 }
 const asserts={reuse:ideal.length===360&&cal.phaseRows.length===8400&&medical.disaster.length===30,phaseMasks:Object.values(comparisons).every(x=>x.a===40&&x.b===72&&x.intersection===8&&x.diff===96),cardinal:events.length===4&&events.every(x=>x.day===1&&x.reset===x.annual)&&events.filter(x=>x.day===x.annual).length===1,disaster:sourcePalaces.every(x=>x.same)&&sourcePalaces.filter(x=>x.p===5).length===6,rankIntersection:hist.rankCenterSoil[8]===8400,allPhase:details.every(x=>x[4]<=9&&x[5]<=9),priorCivil:JSON.stringify(hist.soilCivil)===JSON.stringify(cal.hist.yearSoilCivil),encoding:details.every(x=>x[7].length===90)};
 return {scope:"Ma Shi daily order versus Zhang Jiebin seasonal response; Zhang did not fix soil boundary, use GZ620 conditional masks. GZ624 reanchor reused. Civil comparison uses GZ627 stored inverse and Lichun origin as diagnostic, not actual historical winter anchor. No weather or medical predictions.",comparisons,events,sourcePalaces,hist,detailColumns:["p","end","soilCivil","rankIntersection","bestCivilValid","bestCivilAll","phase4IntersectionWithRank","base36 pairs, 9×5: validCenterCount,validSoilIntersection,allCenterCount,allSoilIntersection,rankCenterIntersection"],details,asserts};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const out=run(...["../原始证据/GZ624_太一奇门45日共同地址实际输出_chatgpt.json","../原始证据/GZ620_中气双九与季末土旺实际输出_chatgpt.json","../原始证据/GZ627_宣明没日有效计数与九日格实际输出_chatgpt.json","../原始证据/GZ638_六元正纪五步与灾宫实际输出_chatgpt.json"].map(read));if(!Object.values(out.asserts).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out));
