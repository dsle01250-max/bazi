// GZ936 conditional independent research, node GZ936_五鼠遁与转角选择器及月令门控_chatgpt.mjs from repo root
import {readFileSync} from 'node:fs';
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ935_正化进退化有向位移与月建月将坐标门控实际输出_chatgpt.json',import.meta.url),'utf8'));
function solve(old){
 const g="甲乙丙丁戊己庚辛壬癸",b="子丑寅卯辰巳午未申酉戌亥",mod=(n,m)=>(n%m+m)%m, col=n=>g[n%10]+b[n%12],corner=h=>h%3===2;
 const all=Array.from({length:60},(_,x)=>[25,35].map(q=>{const y=(x+q)%60,d=x%12,h=y%12;return{x,y,q,p:col(x)+col(y),d,h,valid:mod(2*(x%5)+h,10)===y%10};})).flat();
 const legal=all.filter(z=>z.valid), select={normal:legal.filter(z=>!corner(z.h)),forward:legal.filter(z=>z.q===25&&(corner(z.d)||corner(z.h))),backward:legal.filter(z=>z.q===35&&(corner(z.d)||corner(z.h)))};
 const sets=Object.fromEntries(Object.entries(select).map(([k,rows])=>[k,rows.map(z=>z.p).sort()]));
 const observed=Object.fromEntries(Object.entries(old.rows).map(([k,rows])=>[k,rows.map(z=>z.p).sort()]));
 const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const union=new Set(Object.values(sets).flat());
 const perHour=Array.from({length:12},(_,h)=>({branch:b[h],stem:g[mod(-h,10)],stage:h%3,pairs:legal.filter(z=>z.h===h).map(z=>z.p)}));
 const membership=Object.fromEntries(Object.entries(select).map(([k,v])=>[k,v.length]));
 const gate=["辰戌丑未亥","巳酉丑申","申子辰亥","亥卯未寅","寅午戌巳"];
 const months=Object.fromEntries(Object.entries(select).map(([k,v])=>[k,{all:v.length*12,branchProxyPass:v.reduce((sum,z)=>sum+gate[z.x%5].length,0)}]));
 const examples=old.examples.map(e=>{const [yr,mo,day,hour]=e.ps;const x=g.indexOf(day[0]);return {pillars:e.ps,branch:mo[1],strictMonthProxy:gate[x%5].includes(mo[1]),allowedMonthBranches:gate[x%5],pair:day+hour};});
 const reflections=[1,2].map(c=>{const f=x=>mod(c-x,12);return {c,phaseMap:[0,1,2].map(x=>f(x)%3),normalTargetMembershipPreserved:legal.filter(z=>corner(z.h)===corner(f(z.h))).length,cornerEdgeMembershipPreserved:legal.filter(z=>(corner(z.d)||corner(z.h))===(corner(f(z.d))||corner(f(z.h)))).length,cornerPositiveBefore:legal.filter(z=>corner(z.d)||corner(z.h)).length,cornerPositiveBoth:legal.filter(z=>(corner(z.d)||corner(z.h))&&(corner(f(z.d))||corner(f(z.h)))).length};});
 const checks={legal24:legal.length===24,directions12:legal.filter(z=>z.q===25).length===12&&legal.filter(z=>z.q===35).length===12,uniqueTargetStem:perHour.every(z=>z.pairs.length===2&&z.pairs.every(p=>p[2]===z.stem)),allThreeExact:Object.keys(sets).every(k=>equal(sets[k],observed[k])),union24:union.size===24,coverage:legal.every(z=>union.has(z.p)),noStrictMonthForExamples:examples.every(z=>!z.strictMonthProxy),r1Preserves:reflections[0].cornerEdgeMembershipPreserved===24,r2NotPreserves:reflections[1].cornerEdgeMembershipPreserved<24};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {scope:"GZ935 frozen rows reused; new day-hour compatibility and corner selector, branch-level month proxy only; synthetic coordinate stress, not historical day/hour conversion",allCount:all.length,legalCount:legal.length,membership,sets,observed,perHour,legal,months,examples,reflections,checks};
}
console.log(JSON.stringify(solve(old),null,2));
