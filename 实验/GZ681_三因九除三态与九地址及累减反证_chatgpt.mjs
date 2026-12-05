// GZ681; node this-file.mjs <GZ680 actual JSON>
import fs from 'node:fs';
function experiment(input){
 let checks=0; const ok=(v)=>{if(!v)throw Error("check "+(checks+1));checks++}; const mod=(n,m)=>((n%m)+m)%m;const hist=(a,n)=>Array.from({length:n},(_,i)=>a.filter(x=>x===i).length);
 const F=input.F.flat();const directions=[4,1,1,6,3,3,7,5,5,8,2,2];const paper=[4,1,1,6,2,2,7,3,3,8,5,5];
 const branches=directions.map((v,i)=>({branch:"子丑寅卯辰巳午未申酉戌亥"[i],F:v,paper:paper[i],same:v===paper[i]})); const branchHist=hist(directions,10);ok(branches.filter(x=>x.same).length===6);ok(branchHist[9]===0);ok(branchHist.slice(1).reduce((a,b)=>a+b,0)===12);
 const data=input.rows.map(x=>({...x,q:mod(Math.floor(3*x.s/9),9),pair:Math.floor(3*x.s/9)*3+mod(x.s,3),late:mod(x.s*3,9)}));const hq=hist(data.map(x=>x.q),9),hr=hist(data.map(x=>x.late),9);ok(data.length===360);ok(hr.filter(x=>x>0).length===3);ok(JSON.stringify(hq)==='[2,0,0,0,8,62,134,116,38]');ok(data.every(x=>x.pair===x.s));ok(data.every(x=>x.late===x.r3));
 const triangular=n=>{let r=n,k=0;while(k<9&&r>=k+1)r-=++k;return {r,k}};const sun=Array.from({length:60},(_,i)=>{let n=i+1,t=triangular(n);return {n,...t,mod9:n%9,triParity:t.r%2,modParity:(n%9)%2,add19Parity:(n+19)%2,cycle45:triangular(n%45).r}});const sample=[{name:"Sunzi",n:49+9-29},{name:"Panzhu1",n:49+3-28},{name:"Panzhu2",n:49+7-21}].map(x=>({...x,...triangular(x.n),mod9:x.n%9,plus19:x.n+19}));ok(sample[0].n===29&&sample[0].r===1&&sample[0].k===7);ok(sample[0].mod9===2);ok(sample[1].plus19===43&&sample[2].plus19===54);ok(sample[2].r===7);
 const lateExamples=[58,418,40+12+6].map(n=>({n,product:3*n,remainder:mod(3*n,9)}));ok(lateExamples.every(x=>x.remainder===3));ok(lateExamples[0].product===174&&lateExamples[1].product===1254);
 const budget={equalBranch360:branchHist.map(x=>x*30),uniformNine360:40,uniformThree360:120,centerTarget:72,centerProbability:72/360};ok(budget.equalBranch360[9]===0);ok(budget.equalBranch360.reduce((a,b)=>a+b,0)===360);
 return {scope:"Conditional algorithm comparisons; no medical or sex prediction validity; historical numerator not recovered. Paper branch correspondence is scholarly hypothesis, F direction convention from GZ680; equal weights diagnostic.",checks,branches,branchHist,budget,hq,hr,data,sun,sample,lateExamples,parityMismatch:sun.filter(x=>x.triParity!==x.modParity).length,add19Mismatch:sun.filter(x=>x.triParity!==x.add19Parity).length};
}
console.log(JSON.stringify(experiment(JSON.parse(fs.readFileSync(process.argv[2],'utf8')))));
