function experiment(){
const raw="乙3酉1 乙2酉2 乙1酉3 乙0酉4 卯0辛0 卯4辛0 卯3辛1 卯2辛2 卯1辛3 卯0辛4 卯0戌0 甲4戌0 甲3戌1 甲4戌0 卯0戌0 卯0辛4 卯1辛3 卯2辛2 卯3辛1 卯4辛0 乙0酉0 乙1酉4 乙1酉3 乙2酉2 乙3酉1 乙4酉0 辰0酉0 辰0庚4 辰2庚3 辰0酉4 辰0酉0 乙4酉0".split(" ");
const parallel=raw.slice();for(const [i,v] of [[5,"乙0辛0"],[21,"乙0辛0"],[22,"乙0酉4"],[29,"辰1庚3"],[30,"辰0庚4"]])parallel[i-1]=v;
const result=[];for(const w of [4,5])for(const [name,data] of [["raw",raw],["parallel",parallel]]){const a={甲:-2,卯:-1,乙:0,辰:1},b={庚:-2,酉:-1,辛:0,戌:1};const rows=data.map((s,i)=>{const x=w*a[s[0]]+Number(s[1]),y=w*b[s[2]]+Number(s[3]);let n=0;for(let t=0;t<96;t++)if((t>=24+x&&t<72+y)!=(t>=24&&t<72))n++;return {i:i+1,s,x,y,sum:x+y,n}});result.push({w,name,zero:rows.filter(x=>!x.sum).length,gate:rows.reduce((a,x)=>a+x.n,0),max:Math.max(...rows.map(x=>x.n)),minDay:Math.min(...rows.map(x=>48+x.y-x.x)),maxDay:Math.max(...rows.map(x=>48+x.y-x.x)),rows})}
const diff=raw.map((v,i)=>v===parallel[i]?null:[i+1,v,parallel[i]]).filter(Boolean);
const checks={length:raw.length===32,variants:diff.length===5,rawMirror:result[0].zero===27,parallelMirror:result[1].zero===32,alternative:result[2].zero===6&&result[3].zero===6,rawGate:result[0].gate===170,parallelGate:result[1].gate===164,parallelExtremes:result[1].minDay===38&&result[1].maxDay===58};
return {result,diff,checks,scope:"conditional ordinal encoding; 96-slot sampling, not proven historical clock; half-open daylight interval; no historical chart or ephemeris"};
}
console.log(JSON.stringify(experiment(),null,2));
