function run(){
const mod=(x,n)=>(x%n+n)%n,S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",G=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);
const phase=[["A",3,3],["B",2,3],["C",3,2],["D",3,2]];
const inc=[3,3,2,3,2,3,3,2],delta=inc.map(x=>180+x),cum=[0];for(let d of delta)cum.push(cum.at(-1)+d);
const idx=n=>26+Math.floor(n/8)*1461+cum[mod(n,8)];
const at=(year,season)=>G[mod(idx(2*(year-(-156))+(season==="S"?1:0)),60)];
const blocks=[
["丙子 丁酉 戊午 己卯","己卯 庚子 辛酉 壬午","辛巳 壬寅 癸亥 甲申","甲申 乙巳 丙寅 丁亥","丁亥 戊申 己巳 庚寅","己丑 庚戌 辛未 壬辰","壬辰 癸丑 甲戌 乙未","甲午 乙卯 丙子 丁酉"],
["庚子 辛酉 壬午 癸卯","癸卯 甲子 乙酉 丙午","乙巳 丙寅 丁亥 戊申","戊申 己巳 庚寅 辛亥","辛亥 壬申 癸巳 甲寅","癸丑 甲戌 乙未 丙辰","丙辰 丁丑 戊戌 己未","戊午 己卯 庚子 辛酉"],
["甲子 乙酉 丙午 丁卯","丁卯 戊子 己酉 庚午","己巳 庚寅 辛亥 壬申","壬申 癸巳 甲寅 乙亥","乙亥 丙申 丁巳 戊寅","丁丑 戊戌 己未 庚辰","庚辰 辛丑 壬戌 癸未","壬午 癸卯 甲子 乙酉"],
["戊子 己酉 庚午 辛卯","辛卯 壬子 癸酉 甲午","癸巳 甲寅 乙亥 丙申","丙申 丁巳 戊寅 己亥","己亥 庚申 辛巳 壬寅","辛丑 壬戌 癸未 甲辰","甲辰 乙丑 丙戌 丁未","丙午 丁卯 戊子 己酉"],
["壬子 癸酉 甲午 乙卯","乙卯 丙子 丁酉 戊午","丁巳 戊寅 己亥 庚申","庚申 辛巳 壬寅 癸亥","癸亥 甲申 乙巳 丙寅","乙丑 丙戌 丁未 戊辰","戊辰 己丑 庚戌 辛未","庚午 辛卯 壬子 癸酉"]];
const rows=blocks.flatMap((block,j)=>block.flatMap((line,i)=>line.split(" ").map((read,k)=>{let y=-193+16*j+Math.floor(i/2)+4*k,season=i%2?"S":"W";return {y,season,read,computed:at(y,season)}})));
const band=Y=>({Y,lo:Math.max(0,...cum.map((d,k)=>d-k*Y/2)),hi:Math.min(1,...cum.map((d,k)=>d+1-k*Y/2))});
const bands=[360,365,365.25,366,368].map(band).map(x=>({...x,fit:x.lo<x.hi}));
const cycles=Array.from({length:80},(_,i)=>i+1).filter(n=>Array.from({length:4},(_,j)=>[at(-156+j,"W"),at(-156+j,"S")].join()=== [at(-156+j+n,"W"),at(-156+j+n,"S")].join()).every(Boolean));
const silver={winter:at(-134,"W"),summer:at(-134,"S"),days:[0,46,182,228],phaseIntersection:[11/32,12/32]};
const checks=[phase.flatMap(x=>x.slice(1)).reduce((a,b)=>a+b,0)===21,cum.at(-1)===1461,rows.length===160,rows.every(r=>r.read===r.computed),bands.filter(x=>x.fit).map(x=>x.Y).join()==="365.25",bands[2].lo===.75&&bands[2].hi===.875,cycles.join()==="80",silver.winter==="丙戌"&&silver.summer==="戊子",delta.map(x=>x-180).reduce((a,b)=>a+b,0)===21,delta.map(x=>184-x).reduce((a,b)=>a+b,0)===11];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,wrong:rows.filter(r=>r.read!==r.computed).slice(0,10),silver,bands}));return {scope:"Historical BCE labels, Cheng 2016 table transcription generated from same strip rule; comparison not independent blind validation",phase,inc,delta,cum,rows,bands,cycles,silver,month180Residual:delta.map(x=>x-180),four46Residual:delta.map(x=>184-x),checks};
}
console.log(JSON.stringify(run(),null,2));
