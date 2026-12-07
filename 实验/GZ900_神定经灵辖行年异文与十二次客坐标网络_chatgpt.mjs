function run(){
const m=(x,k=12)=>(x%k+k)%k, S="甲乙丙丁戊己庚辛壬癸", B="子丑寅卯辰巳午未申酉戌亥", p=n=>S[m(n,10)]+B[m(n)];
const rows=[["M",1,"丙寅"],["M",11,"丙子"],["M",21,"丙戌"],["F",1,"壬申"],["F",11,"壬午"]];
const ages=rows.map(([sex,age,read])=>{let base=sex==="M"?2:8, dir=sex==="M"?1:-1;return {sex,age,read,rule:p(base+dir*(age-1)),forward:p(base+age-1),reverse:p(base-(age-1))}});
const femaleMatches=Array.from({length:60},(_,a)=>a+1).filter(a=>p(8-(a-1))==="壬午");
const edges=[["J","H"],["B","Y"],["Y","B"],["B","D"],["S","H"],["J","D"],["J","Y"],["Y","J"],["J","N"],["J","A"],["Y","N"],["Y","A"]];
const C=v=>edges.map(([x,y])=>m(v[x]-v[y]));
const residual=c=>[c[1]+c[2],c[6]+c[7],c[3]-c[5]-c[1]+c[6],c[8]-c[10]-c[6],c[9]-c[11]-c[6]].map(x=>m(x));
const invert=c=>{let J=0,H=m(-c[0]),Y=m(-c[6]),B=m(c[1]+Y),D=m(-c[5]),S=m(c[4]+H),N=m(-c[8]),A=m(-c[9]);return {J,H,Y,B,D,S,N,A}};
let histogram={},vectors=new Set(),all=0,collision={sameBirthAge:0,sameGeneralYear:0,both:0};
for(let Y=0;Y<12;Y++)for(let N=0;N<12;N++)for(let A=0;A<12;A++){let v={J:0,H:0,B:0,D:0,S:0,Y,N,A},c=C(v),q=c.slice(8),k=new Set(q).size;histogram[k]=(histogram[k]||0)+1;vectors.add(q.join());if(residual(c).every(x=>x===0)&&JSON.stringify(invert(c))===JSON.stringify({J:0,H:0,Y,B:0,D:0,S:0,N,A})){} // inverse check below uses correct object fields
if(residual(c).some(x=>x!==0)||Object.keys(v).some(x=>v[x]!==invert(c)[x]))throw Error("cycle/inverse");all++;if(N===A)collision.sameBirthAge++;if(Y===0)collision.sameGeneralYear++;if(N===A&&Y===0)collision.both++;}
const witness={J:5,H:6,B:1,Y:3,D:8,S:9,N:2,A:4},c=C(witness),v=invert(c),shifted=Object.fromEntries(Object.entries(witness).map(([k,x])=>[k,m(x-witness.J)]));
const rankTree=[0,1,4,5,6,8,9];const tests=[ages.filter(x=>x.rule===x.read).length===4,ages[4].rule==="壬戌"&&ages[4].forward==="壬午",femaleMatches.join()==="51",all===1728,vectors.size===1728,collision.sameBirthAge===144&&collision.sameGeneralYear===144&&collision.both===12,Object.keys(v).every(k=>v[k]===shifted[k]),residual(c).every(x=>x===0),rankTree.length===7];
if(!tests.every(Boolean))throw Error(JSON.stringify({tests,ages,femaleMatches,histogram}));return {ages,femaleMatches,edges,rankTree,global:{vertices:8,edges:12,rank:7,independentCycles:5,relativeStates:12**7,absolutePreimagesPerVector:12},local:{domain:1728,distinctVectors:vectors.size,histogram,collision},witness:{input:witness,rotations:c,relativeRecovered:v},tests};
}
console.log(JSON.stringify(run(),null,2));
