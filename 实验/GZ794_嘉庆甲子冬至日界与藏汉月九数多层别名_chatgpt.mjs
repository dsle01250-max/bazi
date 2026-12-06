import fs from "node:fs";
function experiment(lunar){
 const mod=(n,m)=>(n%m+m)%m,a=(n,m=9)=>1+mod(n-1,m),checks=[];
 const check=(s,b)=>{if(!b)throw Error(s);checks.push(s)};
 const jd=Date.UTC(1796,11,21)/86400000+2440588;
 const anchors=[-1,0,1].map(offset=>{let day=jd+offset,r=mod(day+49,60),strict=day+60-r,inclusive=day+mod(-r,60),near=day+(r<=30?-r:60-r);return {offset,day,r,strict,inclusive,near,strictMinusNear:strict-near}});
 check("Jiazi date and strict-after discontinuity",jd===2377391&&anchors.map(x=>x.strictMinusNear).join()==="0,60,60");
 const rows=Array.from({length:180*12},(_,i)=>{let y=1864+Math.floor(i/12),m=i%12+1,z=mod(y-4,12),g=mod(y-4,60),annual=a(1865-y),cn=a([8,5,2][z%3]-(m-1)),t=a(3-12*y-m),viaYear=a(3*annual+6-m);return {y,m,z,g,annual,cn,t,viaYear}});
 check("Tsurphu month number versus Chinese month index rule",rows.every(r=>r.t===r.cn));
 check("annual nine-number projection gives month number",rows.every(r=>r.t===r.viaYear));
 const count=keys=>new Set(rows.map(r=>keys.map(k=>r[k]).join(","))).size;
 const counts=[["g","m"],["g","m","t"],["g","m","annual"],["annual","m","t"],["m","t"]].map(keys=>({keys,unique:count(keys)}));
 check("month number does not recover 180-year phase",counts.map(x=>x.unique).join()==="720,720,2160,108,36");
 const phases=Array.from({length:12},(_,k)=>{
 let n=0,animal=0,gender=0,trigram=0,animalAndNine=0,nineAndTrigram=0,all=0;
 for(const r of lunar){let A=a(r.m+2,12),A2=a(A+k,12),v=a(r.D+3*A2),t1=a(r.D+30*(A-3),8),t2=a(r.D+30*(A2-3),8);
 const N=v===r.T,B=A===A2,G=A%2===A2%2,Q=t1===t2;
 n+=N;animal+=B;gender+=G;trigram+=Q;animalAndNine+=B&&N;nineAndTrigram+=N&&Q;all+=N&&B&&G&&Q;}
 return {k,n,animal,gender,trigram,animalAndNine,nineAndTrigram,all};
 });
 check("nine-number alias only 1,4,7,10",phases.filter(r=>r.n===360).map(r=>r.k).join()==="1,4,7,10");
 check("trigram removes three aliases",phases.filter(r=>r.nineAndTrigram===360).map(r=>r.k).join()==="4");
 check("retaining animal rejects all full-label relabels",phases.every(r=>r.animalAndNine===0&&r.all===0));
 return {scope:"Nominal month labels, not same physical month boundaries; animal and trigram are conditional preserved fields, not observed in modern table. Historical Jiazi source independently records same day; no Qing almanac or actual Tsurphu calendar acquired. Strict after uses civil label not intraday astronomy.",jd,anchors,counts,rows,phases,checks};
}
const lunar=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ793_二至闰局三模型与干支九数信息损失实际输出_chatgpt.json","utf8")).lunar;
console.log(JSON.stringify(experiment(lunar),null,2));
