function run(){
const mod=(x,m)=>((x%m)+m)%m, B="子丑寅卯辰巳午未申酉戌亥", S="甲乙丙丁戊己庚辛壬癸";
const fixed=(s,a)=>s===0?2+a-1:8-(a-1);
const xun=(n,s,a)=>10*Math.floor(n/10)+fixed(s,a);
const birth=(n,s,a)=>s===0?2+n+a-1:8-(n-30)-(a-1);
const idx=(n,s,a)=>[fixed(s,a),xun(n,s,a),birth(n,s,a)].map(v=>mod(v,12));
const pairs=[[0,1],[0,2],[1,2]];
const stats=[0,1].map(s=>({sex:s===0?"M":"F",pairs:pairs.map(([i,j])=>({i,j,matchingBirthYears:Array.from({length:60},(_,n)=>n).filter(n=>idx(n,s,1)[i]===idx(n,s,1)[j]),count60ages:Array.from({length:60},(_,n)=>Array.from({length:60},(_,a)=>idx(n,s,a+1)[i]===idx(n,s,a+1)[j]?1:0).reduce((a,b)=>a+b,0)).reduce((a,b)=>a+b,0)}))}));
const cases=[{s:0,a:17,ground:"午",sky:"未",delta:1},{s:1,a:16,ground:"巳",sky:"午",delta:1},{s:0,a:19,ground:"申",sky:"巳",delta:-3},{s:1,a:18,ground:"卯",sky:"子",delta:-3}].map(x=>({...x,predGround:B[mod(fixed(x.s,x.a),12)],predSky:B[mod(fixed(x.s,x.a)+x.delta,12)]}));
const fiber=[0,1].map(s=>[0,1,2].map(i=>{let a=Array(12).fill(0);for(let n=0;n<60;n++)a[idx(n,s,1)[i]]++;return a}));
const counter={birthYears:[0,10,1].map(n=>({n,pillar:S[n%10]+B[n%12],M:idx(n,0,1).map(i=>B[i]),F:idx(n,1,1).map(i=>B[i])}))};
let checks=[cases.every(x=>x.predGround===x.ground),cases.every(x=>x.predSky===x.sky),stats.every(x=>x.pairs.every(p=>p.count60ages===p.matchingBirthYears.length*60)),stats[0].pairs[0].count60ages===600,stats[1].pairs[0].count60ages===600,fiber.every(f=>f[0].filter(Boolean).length===1&&f[1].filter(Boolean).length===6&&f[2].every(v=>v===5))];if(!checks.every(Boolean))throw Error(JSON.stringify({checks,stats,fiber}));return {domain:"synthetic n=0..59, age=1..60, sex M/F; branch only for cross-variant comparisons",modelOrder:["fixed","xun","birth"],stats,cases,fiber,counter,checks};
}
console.log(JSON.stringify(run(),null,2));
