import {readFileSync} from 'node:fs';
function run(old){
 const raw=[
 ["应天",10002,[15,2185,24,24],[6,874,6,24],[12,1748,12,24],"节加"],
 ["乾元(2940校勘候选)",2940,[15,642.5,0,1],[6,257,0,1],[3,128.5,0,1],"中气减"],
 ["仪天",10100,[15,2207,3,36],[6,883,20,36],[3,440,5,36],"锚点未裁"],
 ["明天",39000,[15,8520,15,18],[6,3408,6,18],[3,1704,3,18],"中气减"],
 ["纪元",7290,[15,1592.75,0,1],[6,637,6,60],[3,318,33,60],"中气减"],
 ["统元",6930,[15,1514,15,180],[6,605,114,180],[3,302,147,180],"承前中气减"],
 ["乾道",30000,[15,6554.5,0,1],[6,2621,24,30],[3,2310,27,30],"承前中气减"],
 ["淳熙",5640,[15,1232,25,100],[6,492,90,100],[3,246,45,100],"承前中气减"],
 ["会元",38700,[15,8455.5,0,1],[6,3382,20,100],[3,1691,10,100],"承前中气减"]
 ];
 const v=(D,[d,f,s,m])=>d+(f+s/m)/D, round=x=>Math.round(x*1e9)/1e9;
 const rows=raw.map(([name,D,q,b,s,rule])=>{const Q=v(D,q),B=v(D,b),S=v(D,s),delta=S-(rule==="节加"?2*B:B/2);
  const midOffset=rule==="锚点未裁"?null:rule==="节加"?Q-S:S;
  const duration=midOffset===null?null:Q+midOffset;
  return {name,D,raw:{q,b,s},rule,Q:round(Q),B:round(B),S:round(S),deltaHalfOrDoubleSeconds:round(delta*86400),deltaQto2_5BSeconds:round((Q-2.5*B)*86400),midOffset:midOffset===null?null:round(midOffset),duration:duration===null?null:round(duration),normalizedDuration:duration===null?null:round(duration*15/Q),deltaTo9:midOffset===null?null:round(9-midOffset),scaledSeason:round(6*Q),scaledEarth:round(1.2*Q),scaledNonEarth:round(4.8*Q)};
 });
 const ranges=[["春","豫","訟","蠱","革","夬","旅"],["夏","鼎","豐","渙","履","遯","恆"],["秋","歸妹","無妄","明夷","困","剝","艮"],["冬","屯","謙","睽","升","臨","小過"]];
 const cells=ranges.flatMap(([season,a,b,c,d,e,f],i)=>Array.from({length:30},(_,k)=>({season,k,day:90*i+3*k,hex:k<20?null:[a,b,b,c,c,d,d,e,e,f][k-20],part:k<20?null:["外","初","末","初","末","初","末","初","末","內"][k-20],song:k>=24,double:k>=22&&k<28})));
 const diff=cells.filter(x=>x.song!==x.double);
 const detail=ranges.map(([season])=>{const x=cells.filter(t=>t.season===season);return {season,song:x.filter(t=>t.song).map(t=>t.hex+t.part),double:x.filter(t=>t.double).map(t=>t.hex+t.part),lost:x.filter(t=>t.song&&!t.double).map(t=>t.hex+t.part),added:x.filter(t=>t.double&&!t.song).map(t=>t.hex+t.part)}});
 const phase=Array.from({length:10000},(_,i)=>{const f=i/10000,Q=15+1592.75/7290,S=3+318.55/7290,soil=Math.floor(f+Q)-Math.floor(f-S);return soil;});
 const counts=Object.fromEntries([...new Set(phase)].map(n=>[n,phase.filter(x=>x===n).length]));
 const assertions={oldReuse:old.oldNew.same===312&&old.oldNew.overlap===48,full120:cells.length===120,soil24:cells.filter(x=>x.song).length===24&&cells.filter(x=>x.double).length===24,overlap16:cells.filter(x=>x.song&&x.double).length===16,diff16:diff.length===16,oldDiff48:diff.length*3===360-old.oldNew.same,exactMingJiyuanTongyuan:rows.filter(x=>["明天","纪元","统元"].includes(x.name)).every(x=>Math.abs(x.deltaHalfOrDoubleSeconds)<1e-6&&Math.abs(x.deltaQto2_5BSeconds)<1e-6),qiNotExactAll:rows.some(x=>Math.abs(x.deltaQto2_5BSeconds)>1),qianDaoVariant:Math.abs(rows.find(x=>x.name==="乾道").deltaHalfOrDoubleSeconds)>1000,dayQuantization:phase.every(x=>x===18||x===19)};
 return {scope:"Electronic source constants as read, 乾元 denominator 2940 explicit emendation candidate; no historical dated almanac generated. 儀天 anchor unresolved; later four inherit prior rule conditionally. Half-hex grid nominal 360 Lichun origin, middle-double-nine normalized length (not fixed actual 9 civil days). Quantization uses floor of both endpoints and arbitrary fractional civil-day phase, not historical occurrence frequency.",rows,cells,detail,comparison:{common:cells.filter(x=>x.song===x.double).length,overlap:cells.filter(x=>x.song&&x.double).length,diff:diff.length},civilSample:{n:phase.length,counts,continuous:rows.find(x=>x.name==="纪元").duration},assertions};
}
const out=run(JSON.parse(readFileSync(new URL('../原始证据/GZ620_中气双九与季末土旺实际输出_chatgpt.json',import.meta.url),'utf8')));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
