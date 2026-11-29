function experiment(){
 const mod=(a,n)=>((a%n)+n)%n;
 function j(y,m,d){let a=Math.floor((14-m)/12);return d+Math.floor((153*(m+12*a-3)+2)/5)+365*(y+4800-a)+Math.floor((y+4800-a)/4)-32083}
 const rows=[[876,1,30,5,27,1],[922,1,31,5,29,3],[945,2,15,null,null,6],[956,2,15,6,11,4],[959,2,11,6,9,5],[986,2,12,6,10,5]];
 const out=rows.map(([y,m,d,mm,dd,w])=>{let J=j(y,m,d),a=mod(J+1,7),b=mm?mod(j(y,mm,dd+4)+1,7):null;return {y,J,a,b,w,delta:mod(w-a+3,7)-3,mayDelta:b===null?null:mod(w-b+3,7)-3}});
 const models=[];for(let k=0;k<7;k++)for(let p=0;p<7;p++){let hits=rows.filter(([y,m,d,mm,dd,w])=>mod(p+k*(y-876),7)===w).length;models.push({k,p,hits})}
 let best=Math.max(...models.map(b=>b.hits)),exact=out.filter(x=>x.delta===0).length,within1=out.filter(x=>Math.abs(x.delta)<=1).length,may=out.filter(x=>x.b!==null),anchor3=rows.map(([y,m,d,mm,dd,w])=>mod(1+3*(y-876),7)),j986=j(986,2,12),june=2081386,span=june-j986;
 let spanCandidates=Array.from({length:6},(_,i)=>147+i).filter(x=>x%60===29);
 const r={out,best,bestModels:models.filter(x=>x.hits===best),exact,within1,mayN:may.length,mayExact:may.filter(x=>x.mayDelta===0).length,mayWithin2:may.filter(x=>Math.abs(x.mayDelta)<=2).length,anchor3,anchor3Hits:anchor3.filter((x,i)=>x===rows[i][5]).length,j986,june,span,spanCandidates,juneWeekday:mod(june+1,7)};
 if(exact!==4||within1!==6||best!==2||r.mayWithin2!==0||span!==149||spanCandidates[0]!==149||r.juneWeekday!==0||r.anchor3Hits!==2)throw Error("regression");return r;
}
console.log(JSON.stringify(experiment(),null,2));
