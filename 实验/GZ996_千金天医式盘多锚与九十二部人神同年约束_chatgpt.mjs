function run(){
const z="子丑寅卯辰巳午未申酉戌亥",mod=(x,n=12)=>(x%n+n)%n;
const raw=Array.from("卯寅丑子亥戌酉申未巳午辰").map(x=>z.indexOf(x)),wing=Array.from("卯寅丑子亥戌酉申未午巳辰").map(x=>z.indexOf(x));
const rows=Array.from({length:12},(_,i)=>{const m=i+1,B=mod(i+2),J=mod(1-B),A=m%2?1:7;return {m,B,J,A,raw:raw[i],wing:wing[i],monthly:mod(B+8-A),ghost:mod(B+2-A),avoid:mod(B+11-7),qing:mod(B+8),year:mod(B+5-8)}});
const matches=(a,b)=>rows.filter(x=>x[a]===x[b]).length;
const a9="脐 心 肘 咽 口 头 脊 膝 足".split(" "),a12="心 喉 头 眉 背 腰 腹 项 足 膝 阴 股".split(" ");
const age=Array.from({length:36},(_,i)=>({age:i+1,i:i%9,j:i%12,p:a9[i%9],q:a12[i%12],branch:mod(4-i)}));
const officer=[];for(let B=0;B<12;B++)for(let D=0;D<12;D++){let O=mod(D-B),H=mod(O+8);officer.push({B,D,O,H,relative:mod(H-D)});}
const tests={rawSwap:rows.filter(x=>x.raw!==x.wing).map(x=>x.m).join()==="10,11",reflection:rows.every(x=>x.wing===mod(x.J+4)),raw10:rows.filter(x=>x.raw===mod(x.J+4)).length===10,monthlyUnique:new Set(rows.map(x=>x.monthly)).size===12,opposition:rows.every(x=>mod(x.monthly-x.ghost)===6),alternation:rows.every(x=>mod(x.monthly-x.B)===(x.m%2?7:1)),notSame:matches("monthly","wing")===0&&matches("monthly","qing")===0&&matches("wing","qing")===0,agePairs:new Set(age.map(x=>x.i+":"+x.j)).size===36,ageConstraint:age.every(x=>x.i%3===x.j%3),literal:age.filter(x=>x.p===x.q).map(x=>x.age).join()==="9,15",officer:officer.every(x=>x.relative===mod(8-x.B)),offsets:rows.every(x=>mod(x.avoid-x.B)===4&&mod(x.year-x.B)===9)};
for(let [k,v] of Object.entries(tests))if(!v)throw Error(k);
return {rows,age,officer,comparisons:{monthlyWing:matches("monthly","wing"),monthlyQing:matches("monthly","qing"),wingQing:matches("wing","qing"),rawWing:matches("raw","wing"),rawMonthly:matches("raw","monthly"),rawQing:matches("raw","qing")},tests};
}
console.log(JSON.stringify(run(),null,2));
