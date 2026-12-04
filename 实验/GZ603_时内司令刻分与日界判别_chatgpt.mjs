import {readFileSync} from 'node:fs';
const data=JSON.parse(readFileSync(new URL('../原始证据/GZ596_司令分段与坐标变换实际输出_chatgpt.json',import.meta.url),'utf8'));
function run(raw){
 // 1 tick=1/25 second; all enumerated durations are exact integers.
 const H=180000, half=90000; const ke=(N)=>2160000/N;
 const models=[];
 for(const N of [96,100,120])for(const fen of [10,60])for(const late of [3,4]){
  const first=ke(N)*(3+3/fen),second=ke(N)*(late+7/fen);
  // Rational values exactly in ticks for these denominators.
  const A=Math.round(first),B=Math.round(second);
  if(Math.abs(A-first)>1e-6||Math.abs(B-second)>1e-6)throw Error("nonintegral tick");
  models.push({N,fen,late,A,B,gap:H-A-B,cutStartMinute:A/1500,cutEndMinute:(H-B)/1500,gapMinute:(H-A-B)/1500,midnightMinusFirstMinute:(half-A)/1500});
 }
 const zi=raw[10];const fromMonth=zi[0][2]*H/30;
 const cuts=[["month7/30",fromMonth],["weight3/10",H*3/10],["month10/30",H/3],["3.3/8",H*33/80],["half",half],["3.3/7",H*33/70]];
 const cmp=cuts.map(([k,t])=>({k,minute:t/1500,against96decimalMinutes:Math.abs(t-H*33/80)/1500}));
 const core=models.filter(m=>m.N===100&&m.fen===10&&m.late===4)[0];
 const placement=[{name:"two small at end of halves; omit both",cut:core.A},{name:"two small at beginning of halves; first small included",cut:core.A+3600}].map(x=>({...x,min:x.cut/1500,midnightMinusMin:(half-x.cut)/1500})); // one small = 2.4m=3600 ticks
 const choose=(t,A,B)=>t<A?"壬":t>=H-B?"癸":null;
 const probes=[36,40,44,48,50,53,59,60,61,119].map(min=>({min,clock:`${min<60?"23":"00"}:${String(min%60).padStart(2,"0")}`,D96:choose(min*1500,H*33/80,H*47/80),D100:choose(min*1500,core.A,core.B),variant7:choose(min*1500,74250,83250),ratio30:min<36?"壬":"癸",half:min<60?"壬":"癸",month7:min<28?"壬":"癸"}));
 const Hstem=(d,h)=>(2*d+h)%10;
 const dayBoundary=Array.from({length:10},(_,d)=>({dayStem:d,lateZiPrevious:Hstem(d,0),lateZiNext:Hstem((d+1)%10,0),earlyZi:Hstem((d+1)%10,0)}));
 // The alternative "day boundary at hour entry" has a fixed two-stem difference in the late Zi hour; no alteration of human-element selector.
 const out={scope:"Conditional exact clock units, not a historical civil-time conversion or an established interpretation of fen; all cuts measured from an assumed 120-minute Zi interval; source variant3/4 independent of arithmetic. Tick=1/25s.",models,monthZi:zi,comparison:cmp,smallKePlacement:placement,probes,dayBoundary,assertions:{full96decimal8:models.find(m=>m.N===96&&m.fen===10&&m.late===4).gap===0,variant96decimal7Gap15:models.find(m=>m.N===96&&m.fen===10&&m.late===3).gap===22500,allLateStemShift2:dayBoundary.every(x=>(x.lateZiNext-x.lateZiPrevious+10)%10===2),monthZiStemOrder:zi[0][0]==="壬"&&zi[1][0]==="癸"}};
 if(Object.values(out.assertions).some(x=>!x))throw Error("assertions");
 return out
}
console.log(JSON.stringify(run(data.raw),null,2));
