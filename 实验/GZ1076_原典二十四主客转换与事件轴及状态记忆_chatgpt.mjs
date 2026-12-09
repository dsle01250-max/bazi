function run(){
 const rows=[],bits=["F","I"],sections=[92,94,97,98,95,96,99,100],simple=[88,90,89,91];
 for(const [a,axis] of ["B","P"].entries())for(const [i,old] of bits.entries())for(const [j,now] of bits.entries()){
  rows.push({id:1+4*a+2*i+j,axis,old,now,section:simple[2*i+j],mode:"isolated"});
  for(const [k,stay] of bits.entries()){const prev=axis==="B"?old+stay:stay+old,post=axis==="B"?now+stay:stay+now;rows.push({id:9+8*a+4*i+2*j+k,axis,old,now,stay,prev,post,section:sections[4*i+2*j+k],mode:"joint"})}
 }
 rows.sort((a,b)=>a.id-b.id);const joint=rows.filter(z=>z.mode==="joint");
 function project(f){let m={};for(const z of joint)(m[f(z)]??=[]).push(z);return {keys:Object.keys(m).length,best:Object.values(m).reduce((s,a)=>{let n={};for(const z of a)n[z.section]=(n[z.section]||0)+1;return s+Math.max(...Object.values(n))},0),conflicts:Object.entries(m).filter(([k,a])=>new Set(a.map(z=>z.section)).size>1).map(([k,a])=>({k,ids:a.map(z=>z.id),sections:a.map(z=>z.section)}))}}
 const projections={current:project(z=>z.post),currentAxis:project(z=>z.post+z.axis),history:project(z=>z.prev+">"+z.post),full:project(z=>z.prev+">"+z.post+z.axis),symmetry:project(z=>z.old+z.now+z.stay)};
 const example=[{section:25,b:"Venus",p:null},{section:29,b:"Mercury",p:null},{section:31,b:"Mercury",p:"Saturn"},{section:35,b:"Mercury",p:"Moon"},{section:37,b:"Jupiter",p:"Moon"},{section:41,b:"Jupiter",p:"Mars"},{section:43,b:"Saturn",p:"Mars"},{section:45,b:"Saturn",p:"Jupiter"}];
 const carried=example.filter((z,i)=>i>0&&z.b!==example[i-1].b&&z.p!==null&&z.p===example[i-1].p);
 const checks={ids:rows.map(z=>z.id).join()===Array.from({length:24},(_,i)=>i+1).join(),twelveClasses:new Set(rows.map(z=>z.section)).size===12,allPaired:[...new Set(rows.map(z=>z.section))].every(s=>rows.filter(z=>z.section===s).length===2),current:projections.current.keys===4&&projections.current.best===6,currentAxis:projections.currentAxis.keys===8&&projections.currentAxis.best===8,history:projections.history.keys===12&&projections.history.best===14,full:projections.full.keys===16&&projections.full.best===16,symmetry:projections.symmetry.keys===8&&projections.symmetry.best===16,carry:carried.map(z=>z.section).join()==="37,43",absent:example[0].p===null};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,projections}));return {checks,rows,projections,example,carried};
}
console.log(JSON.stringify(run(),null,2));
