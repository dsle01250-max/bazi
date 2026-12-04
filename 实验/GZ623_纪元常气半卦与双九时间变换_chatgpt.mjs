import {readFileSync} from 'node:fs';
const read=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(old,seasons,mid){
 const D=7290n,Y=2662626n,year0=28613460n,den=120n*D,ticks=Y,mod=(x,n)=>(x%n+n)%n, div=(x,d)=> (x-mod(x,d))/d;
 const gz=i=>"甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12];
 // Each half-hex = Y/(120*D). Winter solstice starts the native year, 己卯=15, floor only after adding exact fractions.
 const civil=(t)=>Number(div(t,den)), day=(t)=>gz(Number(mod(div(t,den)+15n,60n))), fmt=t=>({day:day(t),smallRemainder:Number(mod(t,den))/120,integerPhase:Number(mod(div(t,den)+15n,60n))});
 const rows=[];
 for(let y=1100;y<1160;y++){
  const w=(year0+BigInt(y-1100))*Y*120n;
  const four=[["春",15],["夏",45],["秋",75],["冬",105]].map(([season,k])=>{
   const start=w+BigInt(k)*ticks, mid=start+25n*ticks, end=start+30n*ticks, soil=mid-ticks, A=mid-3n*ticks,B=mid+3n*ticks;
   // calendar masks relative to start, native proportional vs fixed civil dates around common qi
   const midDay=civil(mid), fA=midDay-9,fB=midDay+9;
   const overlap=Math.max(0,Math.min(civil(B),fB)-Math.max(civil(A),fA));
   return {season,start:fmt(start),mid:fmt(mid),soil:fmt(soil),end:fmt(end),soilDays:civil(end)-civil(soil),mainDays:civil(soil)-civil(start),seasonDays:civil(end)-civil(start),proportionalBefore:civil(mid)-civil(A),proportionalAfter:civil(B)-civil(mid),proportionalTotal:civil(B)-civil(A),doubleFixedOverlap:overlap,doubleFixedDiff:civil(B)-civil(A)+18-2*overlap,soilStartRelative:civil(soil)-civil(start),nativeHalfGridResidue:Number(mod(div(mid,den),9n)),nativeMidCivil:civil(mid)};
  });
  rows.push({y,winter:fmt(w),four,soilYear:four.reduce((s,x)=>s+x.soilDays,0),doubleYear:four.reduce((s,x)=>s+x.proportionalTotal,0),sameDouble:four.filter(x=>x.doubleFixedDiff===0).length});
 }
 const all=rows.flatMap(x=>x.four), freq=(a)=>Object.fromEntries([...new Set(a)].sort((x,y)=>x-y).map(v=>[v,a.filter(x=>x===v).length]));
 const scale=seasons.results.map(r=>({year:r.year,seasonDays:r.season_days,rows:r.season_days.map((v,i)=>({season:["春","夏","秋","冬"][i],length:v,half:v/30,nine:v/10,earth:v/5,main:v*4/5,earthDeviation:v/5-18,nineDeviation:v/10-9})),total:r.season_days.reduce((s,x)=>s+x/5,0)}));
 // local piecewise linear surrogate between consecutive true middle qi civil dates. This is not a true solar-angle interpolant beyond anchors.
 const local=mid.grid.map(r=>({year:r.y,intervals:r.ds.slice(1).map((d,i)=>{const delta=d-r.ds[i],h=delta/30;return {from:["谷雨","大暑","霜降"][i],to:["大暑","霜降","大寒"][i],delta,h,nine:3*h,earth:6*h,ratioFixed9:9/(3*h)};})}));
 const result={nativeCounts:{soil:freq(all.map(x=>x.soilDays)),before:freq(all.map(x=>x.proportionalBefore)),after:freq(all.map(x=>x.proportionalAfter)),double:freq(all.map(x=>x.proportionalTotal)),diff:freq(all.map(x=>x.doubleFixedDiff)),yearSoil:freq(rows.map(x=>x.soilYear)),yearDouble:freq(rows.map(x=>x.doubleYear)),same:all.filter(x=>x.doubleFixedDiff===0).length},scale,local,rows};
 const assert={exactNative:120n*Y===24n*5n*Y,sourceConstants:Math.abs(old.rows.find(x=>x.name==="纪元").S-Number(Y)/Number(den))<1e-9,cycle240:all.length===240,soil18or19:all.every(x=>[18,19].includes(x.soilDays)),half9or10:all.every(x=>[9,10].includes(x.proportionalBefore)&&[9,10].includes(x.proportionalAfter)),fixedDifference:all.some(x=>x.doubleFixedDiff>0),partition:all.every(x=>x.soilDays+x.mainDays===x.seasonDays),scaleInvariant:scale.every(r=>r.rows.every(x=>Math.abs(x.main+x.earth-x.length)<1e-9)),scaleNotFixed:scale.every(r=>r.rows.every(x=>Math.abs(x.nine-9)>1e-5)),localNotFixed:local.every(x=>x.intervals.every(i=>i.delta!==90))};
 return {scope:"Native Jiyuan common-qi relative day/stem calculations from 1100 source epoch; 1100–1159 labels are arithmetic projection, not historical promulgated calendars; winter solstice input is cumulative epoch, not externally date-anchored; next Lichun counted as season end. Uniform half-hex scale uses source exact ratio; middle-double-nine scaled and fixed civil mask are competing models. GZ249 existing seasons measured by modern ephemeris, GZ621 stored integer mid-qi addresses reused without independently recomputing them; piecewise surrogate, not native true-qi correction.",...result,assert};
}
const out=run(read('原始证据/GZ622_土王策半卦格与双九实际输出_chatgpt.json'),read('实验/GZ249_太阳季土边界实际摘要_chatgpt.json'),read('原始证据/GZ621_戊午历日与真实中气九日格实际输出_chatgpt.json'));if(!Object.values(out.assert).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
