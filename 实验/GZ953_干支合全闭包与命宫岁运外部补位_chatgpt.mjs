// GZ953 isolated research; run from repo root: node 实验/GZ953_干支合全闭包与命宫岁运外部补位_chatgpt.mjs
import {readFileSync} from 'node:fs';
function research(frozen){
 const G="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",F=x=>(x+5)%10,C=x=>(13-x)%12;
 const cover=(a,f)=>[...new Set(a.flatMap(x=>[x,f(x)]))].sort((a,b)=>a-b);
 const reps=(pairs)=>Array.from({length:2**pairs.length},(_,m)=>pairs.map((p,i)=>p[(m>>i)&1]));
 const gs=reps(Array.from({length:5},(_,i)=>[i,F(i)]));
 const bp=Array.from({length:12},(_,i)=>i).filter(i=>i<C(i)).map(i=>[i,C(i)]);
 const bs=bp.flatMap((_,i)=>reps(bp.filter((_,j)=>i!==j)));
 const even=a=>a.filter(x=>x%2===0).length,fac=n=>n<2?1:n*fac(n-1);
 let compatible=0,matching=0;for(const g of gs)for(const b of bs)if(even(g)===even(b)){compatible++;matching+=fac(even(g))*fac(5-even(g));}
 const a=[0,1,2,3,4],b=[2,3,4,5,6],perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p])):[[]];
 const candidate=perms(b).filter(p=>p.every((x,i)=>x%2===a[i]%2)).map(p=>a.map((x,i)=>G[x]+B[p[i]]));
 const analyze=p=>{const row=p.map(x=>frozen.rows.find(y=>y.pillar===x)),idx=p.map(x=>[G.indexOf(x[0]),B.indexOf(x[1])]);let stemEdges=[],branchEdges=[],jointEdges=[];for(let i=0;i<idx.length;i++)for(let j=i+1;j<idx.length;j++){const se=F(idx[i][0])===idx[j][0],be=C(idx[i][1])===idx[j][1];if(se)stemEdges.push([i,j]);if(be)branchEdges.push([i,j]);if(se&&be)jointEdges.push([i,j]);}return {p,stemEdges,branchEdges,jointEdges,monthValid:(2*idx[0][0]+2+(idx[1][1]+10)%12)%10===idx[1][0],hourValid:(2*idx[2][0]+idx[3][1])%10===idx[3][0],oldPartners:row.map(x=>x?.combined??null)}};
 const partial=cover(b,C),extras=Array.from({length:12},(_,i)=>({branch:B[i],covered:cover([...b,i],C).length}));
 const cases=[analyze(["庚辰","乙酉","丙戌","辛卯"]),analyze(["庚辰","己酉","丙戌","辛卯"])];
 const marginalCounter=analyze(["甲子","己亥","乙丑","庚寅"]);
 const fiveWuxing=[0,4,6,7,8],sixOdd=[1,3,5,7,9,11];
 const out={scope:"Unordered marginal transversals; distinct stem and branch representatives, five labelled stems paired by parity, not actual natal charts; frozen double-combine rows reused, not recomputed. No date, fetal or fortune validation.",stemRepSets:gs.length,branchRepSets:bs.length,allMarginalPairs:gs.length*bs.length,compatible,matching,canonical:{stemCoverage:cover(a,F).map(x=>G[x]).join(""),branchCoverage:partial.map(x=>B[x]).join(""),missing:[...B].filter((_,i)=>!partial.includes(i)).join(""),matching:candidate.length,examples:candidate.slice(0,2),extraBranches:extras},wuxing:{stemCoverage:cover(fiveWuxing,F).length,branchCoverage:cover(sixOdd,C).length,evenStems:even(fiveWuxing),evenBranches:even(sixOdd)},cases,marginalCounter};
 const checks=[gs.length===32,bs.length===192,compatible===1512,matching===23040,candidate.length===12,partial.length===10,extras.filter(x=>x.covered===12).map(x=>x.branch).join("")==="子丑",out.wuxing.stemCoverage===10,out.wuxing.branchCoverage===12,cases[0].jointEdges.length===2,cases[1].jointEdges.length===1,cases[0].monthValid&&!cases[1].monthValid,cases.every(x=>x.hourValid),marginalCounter.stemEdges.length===2&&marginalCounter.branchEdges.length===2&&marginalCounter.jointEdges.length===0];
 if(checks.some(x=>!x))throw Error(JSON.stringify({out,checks}));return {...out,assertions:checks.length};
}
const frozen=JSON.parse(readFileSync("原始证据/GZ619_胎月日时六合与991历日实际输出_chatgpt.json",'utf8'));
console.log(JSON.stringify(research(frozen),null,2));
