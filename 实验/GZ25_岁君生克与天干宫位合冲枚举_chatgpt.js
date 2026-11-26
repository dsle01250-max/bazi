const A="火孛木金土月水炁计罗",S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",Z="月土火木水计日月罗炁金孛",P=[2,11,3,10,1,0,4,9,5,8];
// Keep explicit non-luminary directional edges only. Do not silently equate 扶/蔽/掩 with 生/克.
const G={水:"木炁",火:"土计",木:"火罗",金:"水孛",罗:"计土",炁:"罗火",孛:"炁木",土:"金",计:"金"},K={水:"火罗",木:"土计",金:"木炁",土:"水罗",计:"孛水",炁:"计土",孛:"罗火",火:"金",罗:"金"};
const obs=[[6,"克我"],[1,"克我"],[2,"生我"],[7,"生我"],[4,"我生"],[8,"我生"],[3,"我克"]],rel=["同组","我生","我克","克我","生我"];
const result=obs.map(([i,r])=>{const p=A[i],v=rel[Math.floor(i/2)];const direct={"克我":K[p]?.includes("火"),"生我":G[p]?.includes("火"),"我生":G["火"].includes(p),"我克":K["火"].includes(p)}[r];return [S[i],p,r,!!direct,v,v===r]});
const pairs=Array.from({length:5},(_,i)=>({stem:S[i]+S[i+5],stars:A[i]+A[i+5],pal:B[P[i]]+B[P[i+5]],distance:Math.min((P[i]-P[i+5]+12)%12,(P[i+5]-P[i]+12)%12),branchHe:(P[i]+P[i+5])%12===1,branchOpp:(P[i]-P[i+5]+12)%12===6}));
const liu=[];for(let i=0;i<12;i++){let b=(1-i+12)%12;if(i<b)liu.push([B[i]+B[b],Z[i]+Z[b],(S[A.indexOf(Z[i])]??"日")+(S[A.indexOf(Z[b])]??"日")]);}
const opp=Array.from({length:6},(_,i)=>[B[i]+B[i+6],Z[i]+Z[i+6],(S[A.indexOf(Z[i])]??"日")+(S[A.indexOf(Z[i+6])]??"日")]);
let both=0,diff=0,missing=0;const exclusions=[];
for(let i=0;i<10;i++)for(let j=0;j<10;j++){let p=A[i],q=A[j],v=rel[(Math.floor(j/2)-Math.floor(i/2)+5)%5],r=[];if(G[p]?.includes(q))r.push("我生");if(K[p]?.includes(q))r.push("我克");if(G[q]?.includes(p))r.push("生我");if(K[q]?.includes(p))r.push("克我");if(r.length===1){if(r[0]===v)both++;else diff++}else{missing++;exclusions.push([p,q,r]);}}
console.log(JSON.stringify({result,positive:result.filter(r=>r[3]).length,transformed:result.filter(r=>r[5]).length,pairs,liu,opp,both,diff,missing,exclusions},null,2));
