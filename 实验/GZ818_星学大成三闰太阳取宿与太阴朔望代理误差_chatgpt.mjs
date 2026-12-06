import {readFileSync} from 'node:fs';
function study(a,b,c){
const mod=(x,n=360)=>((x%n)+n)%n,wrap=x=>mod(x+180)-180,addr=l=>mod(10-Math.floor(mod(l)/30),12),time=x=>x.jdn+x.sec/86400,br="子丑寅卯辰巳午未申酉戌亥";
const tables={back:"室奎胃觜鬼星翼亢房尾斗虛",toward:"危壁婁畢井柳張角亢心斗女",during:"虛危奎胃參鬼星翼軫房箕斗",moonSong:"危奎胃畢井柳張翼角房箕牛"};
const mansion="角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫",coarse=[4,4,3,3,3,2,2,1,1,0,0,0,11,11,10,10,9,9,9,8,8,7,7,6,6,6,5,5];
const tabRows=Array.from({length:12},(_,i)=>({m:i+1,entries:Object.fromEntries(Object.entries(tables).map(([k,v])=>[k,{x:v[i],coarse:br[coarse[mansion.indexOf(v[i])]]}])),distinct:new Set(Object.values(tables).map(v=>v[i])).size}));
const names=["zeroPhase","calendar12","calendar12Scaled","calendarFiveDays","civil13Old","elapsed13Old","civilPhase","elapsedPhase","civilNormalized","elapsedNormalized"],stats=Object.fromEntries(names.map(k=>[k,{n:0,hit:0,sumAbs:0,sumSq:0,max:0,first:0,fifteenth:0,firstN:0,fifteenthN:0}]));
const rows=[],raw=[...a.rows,...b.rows],speed=13*360/365.25;
for(let r of raw){let [i,day,h,L,U,J,K]=r,mo=c.moons[i],next=c.moons[i+1],jdn=mo.daily.jdn+day-1,t=jdn+h/12,start=time(mo.native),end=time(next.native),span=end-start,age=t-start,cal=day-1+h/12,days=next.daily.jdn-mo.daily.jdn,anchor=mod(mo.state.s.real+270);
const preds=[L,L+12*(day-1),L+12*cal,L+12*Math.floor((day-1)/2.5)*2.5,anchor+speed*cal,anchor+speed*age,L+360*(day-1)/29.530588,L+360*age/29.530588,L+360*cal/days,L+360*age/span];
let values=preds.map((v,k)=>{let e=wrap(v-U),s=stats[names[k]],hit=addr(v)===K;s.n++;s.hit+=+hit;s.sumAbs+=Math.abs(e);s.sumSq+=e*e;s.max=Math.max(s.max,Math.abs(e));if(day===1){s.firstN++;s.first+=+hit}if(day===15){s.fifteenthN++;s.fifteenth+=+hit}return [e,+hit]});rows.push([i,day,h,...values.flat()]);}
const report=Object.fromEntries(names.map(k=>{let {sumAbs,sumSq,...s}=stats[k];return [k,{...s,mae:sumAbs/s.n,rmse:Math.sqrt(sumSq/s.n)}]}));
const phaseEndpoints=[1,15,29,30].map(day=>{let subset=raw.filter(r=>r[1]===day);return {day,n:subset.length,same:subset.filter(r=>r[5]===r[6]).length,opp:subset.filter(r=>mod(r[5]-r[6],12)===6).length,phaseMin:Math.min(...subset.map(r=>Math.abs(wrap(r[4]-r[3])))),phaseMax:Math.max(...subset.map(r=>Math.abs(wrap(r[4]-r[3]))))}});
const exactAnchor=Array.from({length:144},(_,i)=>{let J=Math.floor(i/12),h=i%12;return [J,h,mod(J+2-h,12),mod(J+3-h,12),mod(J+4-h,12)]});
const rejectedExpectation={claim:"elapsed13Old MAE < civil13Old MAE",pass:report.elapsed13Old.mae<report.civil13Old.mae,actual:[report.elapsed13Old.mae,report.civil13Old.mae]};
const checks=[raw.length===2496,rows.length===2496,report.zeroPhase.hit===349,tabRows.length===12,tabRows.every(x=>x.distinct>=2),exactAnchor.every(x=>mod(x[2]-x[3],12)===11&&mod(x[4]-x[3],12)===1),phaseEndpoints[0].n===84,phaseEndpoints[1].n===84,report.elapsedNormalized.mae<report.zeroPhase.mae,rejectedExpectation.pass===false,report.elapsedPhase.hit===2129,report.elapsed13Old.first===84,report.elapsedPhase.mae<report.elapsedNormalized.mae];
if(!checks.every(Boolean))throw Error(JSON.stringify(checks));return {scope:"Fixed nominal time samples, conditional proxies, not original formulas; coarse labels not exact boundaries. No new ephemeris.",speed,tabRows,report,phaseEndpoints,exactAnchor,rejectedExpectation,checks,columns:["i","day","h",...names.flatMap(k=>[k+"_error",k+"_hit"])],rows};
}
const p=["原始证据/GZ817_星平日月双输入与紫微历月压缩条件及太阴反例_i11至14实际输出_chatgpt.json","原始证据/GZ817_星平日月双输入与紫微历月压缩条件及太阴反例_i15至17实际输出_chatgpt.json","原始证据/GZ812_后编两冬至朔气全链与嘉庆祭祀月序反证实际输出_chatgpt.json"];console.log(JSON.stringify(study(...p.map(x=>JSON.parse(readFileSync(new URL('../'+x,import.meta.url),'utf8')))),null,2));
