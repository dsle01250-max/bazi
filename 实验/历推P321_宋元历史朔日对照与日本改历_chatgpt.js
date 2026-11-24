// P321 V8 historical labels vs modern calendar model
console.log(JSON.stringify((function run(){
const mod=(x,n)=>(x%n+n)%n,f=new Intl.DateTimeFormat("en-u-ca-chinese",{timeZone:"Asia/Shanghai",year:"numeric",month:"numeric",day:"numeric"}),stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥",gz=i=>stems[i%10]+branches[i%12],D=J=>gz(mod(J+49,60));
const yuan=[[1334,4,"戊午"],[1336,8,"甲戌"],[1337,2,"壬申"],[1343,4,"丙申"],[1344,9,"丁亥"],[1350,11,"壬子"],[1353,9,"乙丑"],[1354,3,"癸亥"],[1358,6,"戊辰"],[1358,12,"乙丑"],[1361,4,"辛巳"],[1366,7,"辛巳"],[1367,12,"癸卯"]];
const song=[[960,5,"己亥"],[961,4,"癸巳"],[965,2,"壬寅"],[967,6,"戊午"],[968,12,"己酉"],[970,4,"辛酉"],[971,10,"癸亥"],[972,9,"丁巳"],[974,2,"庚辰"],[975,7,"辛未"],[977,11,"丁亥"],[981,9,"乙未"],[982,3,"癸巳"],[983,2,"戊子"],[985,12,"庚子"],[986,6,"戊戌"]];
function months(y){let a=[];for(let t=Date.UTC(y,0,1,4);t<Date.UTC(y+1,2,1,4);t+=86400000){let p=Object.fromEntries(f.formatToParts(new Date(t)).map(x=>[x.type,x.value]));if(+p.relatedYear===y&&p.day==="1"){let J=Math.floor(t/86400000)+2440588;a.push({m:p.month,date:new Date(t).toISOString().slice(0,10),J,D:D(J)})}}return a}
function compare([y,m,record]){let a=months(y),r=a.find(x=>x.m===String(m)),i=Array.from({length:60},(_,i)=>gz(i)).indexOf(record);if(!r||i<0)throw Error("record");return {y,m,record,...r,delta:mod(i-mod(r.J+49,60)+30,60)-30}}
function julian(y,m,d){let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083}
const japan=[[983,3,18,"戊子",983,3,17,"丁亥"],[1050,12,17,"甲寅",1050,12,16,"癸丑"],[1069,12,17,"甲午",1069,12,16,"癸巳"]].map(r=>{let j0=julian(...r.slice(0,3)),j1=julian(...r.slice(4,7));if(D(j0)!==r[3]||D(j1)!==r[7])throw Error("Japan");return {year:r[0],J0:j0,J1:j1,D0:D(j0),D1:D(j1),greg0:new Date((j0-2440588)*86400000).toISOString().slice(0,10),greg1:new Date((j1-2440588)*86400000).toISOString().slice(0,10),model:months(r[0]).filter(x=>Math.abs(x.J-j0)<=2)}});
const s=song.map(compare),v=yuan.map(compare);if(s.filter(x=>x.delta===0).length!==13||v.filter(x=>x.delta===0).length!==13)throw Error("counts");
const yearBoundary=[1925,1985].map(y=>{let c=months(y)[0].date,l=y+"-02-04";return {y,c,l,dayGap:Math.abs(Date.parse(c)-Date.parse(l))/86400000,wholeDayInterior:Math.abs(Date.parse(c)-Date.parse(l))/86400000-1}});
return {song:s,yuan:v,exceptions:{961:months(961),970:months(970),983:months(983)},japan,yearBoundary};
})(),null,2));
