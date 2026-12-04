import {readFileSync} from 'node:fs';
function run(old,prior){
 const Y=3068055,D=8400,den=D*360;
 const labels=["寅","甲","乙","卯","辰","巳","丙","午","丁","未","申","庚","酉","辛","戌","亥","壬","子","癸","丑"],elements=["木","火","金","水"];
 const inc=(o,k)=>o[k]=(o[k]||0)+1;
 const hist={year:{},omitted:{},soilCivil:{},soilGap:{},nineCivil:{},yearSoilCivil:{},oldMiddleOverlap:{},qiCivil:{},stemAgreement:{},omittedOnSoil:{},gapsByRank:{},perSeason:{},allFiveRanks:{},labelCounts:{}};
 const sample=[],phaseRows=[];
 for(let p=0;p<D;p++){
  const T=r=>Math.floor((p*360+r*Y)/den);
  const valid=Array.from({length:360},(_,r)=>T(r));
  const end=T(360),set=new Set(valid),omitted=Array.from({length:end},(_,d)=>d).filter(d=>!set.has(d));
  const soil=valid.filter((_,r)=>old.days[r].old),middle=valid.filter((_,r)=>old.days[r].middle),midSet=new Set(middle);
  const overlap=soil.filter(d=>midSet.has(d)).length;
  const seasons=Array.from({length:4},(_,s)=>{const a=s*90+72,b=a+9,c=a+18;const start=T(a),split=T(b),end=T(c);return {s,start,split,end,first:split-start,second:end-split,span:end-start,missing:omitted.filter(d=>d>=start&&d<end)}});
  const counts={},lc={};for(let r=0;r<360;r++){const s=Math.floor(r/90);inc(counts,old.days[r].old?"土":elements[s]);inc(lc,labels[Math.floor(r/18)]);}
  const same=valid.filter((d,r)=>(d-r)%10===0).length,soilOmitted=seasons.reduce((n,s)=>n+s.missing.length,0),soilCivil=seasons.reduce((n,s)=>n+s.span,0);
  inc(hist.year,end);inc(hist.omitted,omitted.length);inc(hist.yearSoilCivil,soilCivil);inc(hist.oldMiddleOverlap,overlap);inc(hist.stemAgreement,same);inc(hist.omittedOnSoil,soilOmitted);
  for(const s of seasons){inc(hist.soilCivil,s.span);inc(hist.soilGap,s.missing.length);inc(hist.nineCivil,s.first);inc(hist.nineCivil,s.second);inc(hist.perSeason,`${s.s}:${s.span}`);}
  for(let i=0;i<24;i++)inc(hist.qiCivil,T((i+1)*15)-T(i*15));
  for(let r=0;r<360;r++)if(T(r+1)-T(r)>1)inc(hist.gapsByRank,r);
  inc(hist.allFiveRanks,JSON.stringify(counts));inc(hist.labelCounts,JSON.stringify(lc));
  // compact lossless for the selected outputs; p implicit row index
  phaseRows.push([end,omitted,soilCivil,soilOmitted,same,overlap,seasons.flatMap(s=>[s.start,s.split,s.end])]);
  if([0,2100,4200,6300,8399].includes(p))sample.push({p,valid,omitted,seasons,rows:valid.map((d,r)=>[r,d,r%10,d%10,r%60,d%60,labels[Math.floor(r/18)],old.days[r].old?1:0])});
 }
 const assertions={yearBoth:Object.keys(hist.year).join(",")==="365,366",omittedBoth:Object.keys(hist.omitted).join(",")==="5,6",phaseAll:phaseRows.length===8400,soilCount:phaseRows.every(x=>x[2]-x[3]===72),soil18or19:Object.keys(hist.soilCivil).join(",")==="18,19",nine9or10:Object.keys(hist.nineCivil).join(",")==="9,10",qi15or16:Object.keys(hist.qiCivil).join(",")==="15,16",labels:Object.keys(hist.labelCounts).length===1&&Object.values(JSON.parse(Object.keys(hist.labelCounts)[0])).every(x=>x===18),fiveEqual:Object.keys(hist.allFiveRanks).length===1&&Object.values(JSON.parse(Object.keys(hist.allFiveRanks)[0])).every(x=>x===72),overlapPreserved:Object.keys(hist.oldMiddleOverlap).join(",")==="48",priorJiyuan:prior.nativeCounts.soil["18"]===177&&prior.nativeCounts.soil["19"]===63,chenExact:Y*8/30===12*D*8+1468*8+4};
 return {scope:"Exact conditional uniform embedding with Xuanming solar-year constant; not recovered native omitted-day epoch or actual calendar. Lichun rank zero; civil day zero shared; stem indices symbolic.",constants:{Y,D,day:Y/D,excess:Y/D-360,meanOmissionSpacing:Y/(Y-360*D),soil:Y/D/20,nine:Y/D/40,chen:Y/D/30},labels,hist,sampleColumns:["rank","civil","rankStem","civilStem","rankPillar","civilPillar","label","soil"],sample,phaseColumns:["end","omitted","soilCivil","soilOmitted","stemSame","overlap","seasonStartSplitEnd"],phaseRows,assertions};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const out=run(read('../原始证据/GZ620_中气双九与季末土旺实际输出_chatgpt.json'),read('../原始证据/GZ623_纪元常气半卦与双九实际输出_chatgpt.json'));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out));
