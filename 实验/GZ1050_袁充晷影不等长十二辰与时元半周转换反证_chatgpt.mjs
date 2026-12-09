function experiment(){
const B=[..."子丑寅卯辰巳午未申酉戌亥"],tables={winter:[2,2,6,13,14,10,8,10,14,13,6,2],equinox:[4,7,9,14,9,7,4,7,9,14,9,7],summer:[8,10,14,13,6,2,2,2,6,13,14,10]},mod=(x,n)=>(x%n+n)%n;
let checks=0;const ck=(x,m)=>{if(!x)throw Error(m);checks++};
function cuts(w){let x=-w[0]*3;return w.map((n,h)=>{let a=x;x+=n*6;return {h,b:B[h],start:a,end:x}})}
function at(c,t){let u=t>=c.at(-1).end?t-600:t;return c.find(r=>u>=r.start&&u<r.end).h}
const equal=Array.from({length:12},(_,h)=>({h,b:B[h],start:50*h-25,end:50*h+25}));
const out={};
for(const [name,w] of Object.entries(tables)){
const c=cuts(w);ck(w.reduce((a,b)=>a+b,0)===100,"day sum");ck(w.every((n,h)=>n===w[mod(-h,12)]),"symmetry");
const rows=Array.from({length:600},(_,k)=>{let t=k+.5,h=at(c,t),e=at(equal,t);return {k,h,e,diff:mod(h-e,12)}});
const hist={};for(const r of rows)hist[r.diff]=(hist[r.diff]??0)+1;
const byBranch=B.map((b,h)=>({b,variable:rows.filter(r=>r.h===h).length,equal:50,same:rows.filter(r=>r.h===h&&r.e===h).length,start:c[h].start,end:c[h].end}));
const maxShift=Math.max(...c.map((r,h)=>Math.abs(r.start-equal[h].start)));
const phaseMatches=rows.filter(r=>r.h===r.e).length;
const hStemMatches=rows.filter(r=>mod(r.h-r.e,10)===0).length;
ck(byBranch.every((r,i)=>r.variable===w[i]*6),"durations");ck(rows.length===600,"coverage");ck(c[6].start+c[6].end===600,"noon midpoint"); 
out[name]={w,c,rows,hist,byBranch,phaseMatches,hStemMatches,maxShift};
}
ck(tables.summer.every((n,h)=>n===tables.winter[(h+6)%12]),"solstice half-turn");
ck(out.winter.rows.every(r=>out.summer.rows[(r.k+300)%600].h===mod(r.h+6,12)),"half-turn address");
ck(out.winter.phaseMatches===out.summer.phaseMatches,"match invariance");
const solsticePair=out.winter.rows.filter(r=>r.h===out.summer.rows[r.k].h).length;
return {scope:"Conditional centered-zi reconstruction from Sui Shu 19 Yuan Chong widths; 600 equal ticks per 100-ke day, midpoint samples; equal model 12 x 50 ticks; not historical observations or modern time-zone hours. HStemMatches assumes same fixed day stem and uses branch index modulo 10, not observed hours.",ticksPerDay:600,ticksPerKe:6,equal,out,solsticePair,checks};
}
console.log(JSON.stringify(experiment(),null,2));
