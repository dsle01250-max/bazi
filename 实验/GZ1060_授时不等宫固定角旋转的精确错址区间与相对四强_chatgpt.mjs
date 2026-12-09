function run(P,variants){
 const mod=(x,n)=>(x%n+n)%n,sum=a=>a.reduce((x,y)=>x+y,0),Q=P*12;
 return variants.map(v=>{
 const widths=v.a.map(x=>x.width*12),B=[0];widths.forEach(x=>B.push(B.at(-1)+x));if(B.at(-1)!==Q)throw Error("circle");
 const idx=x=>{x=mod(x,Q);return B.findIndex((y,i)=>i<12&&x>=y&&x<B[i+1]);};
 const rows=Array.from({length:12},(_,k)=>{
 const delta=B.slice(0,12).map((x,i)=>sum(Array.from({length:k},(_,j)=>widths[(i+j)%12]))-k*P);
 const cuts=[...new Set([0,Q,...B,...B.slice(0,12).map(x=>mod(x-k*P,Q))])].sort((a,b)=>a-b);
 let mismatch=0;const pieces=[];for(let j=0;j<cuts.length-1;j++){const x=(cuts[j]+cuts[j+1])/2,i=idx(x),got=idx(x+k*P),expected=(i+k)%12;if(got!==expected){mismatch+=cuts[j+1]-cuts[j];pieces.push({from:cuts[j],to:cuts[j+1],source:v.a[i].b,expected:v.a[expected].b,actual:v.a[got].b});}}
 const theoretical=sum(delta.map(Math.abs));if(mismatch!==theoretical)throw Error("interval overlap");
 return {k,delta,mismatch,percent:mismatch/Q*100,ancientDegrees:mismatch/120000,maxBoundaryDegree:Math.max(...delta.map(Math.abs))/120000,pieces};
 });if(rows[0].mismatch!==0||rows.some((x,i)=>i>0&&x.mismatch!==rows[12-i].mismatch))throw Error("symmetry");
 return {label:v.label,P,Q,source:v.a.map(x=>({b:x.b,width:x.width})),rows};
 });
}
const variants=[{"label":"Yuan received","a":[{"b":"丑","width":286653},{"b":"子","width":307128},{"b":"亥","width":326972},{"b":"戌","width":322393},{"b":"酉","width":300249},{"b":"申","width":282989},{"b":"未","width":286586},{"b":"午","width":307026},{"b":"巳","width":326991},{"b":"辰","width":322455},{"b":"卯","width":300163},{"b":"寅","width":282970}]},{"label":"Siku Dou only","a":[{"b":"丑","width":296653},{"b":"子","width":307128},{"b":"亥","width":326972},{"b":"戌","width":322393},{"b":"酉","width":300249},{"b":"申","width":282989},{"b":"未","width":286586},{"b":"午","width":307026},{"b":"巳","width":326991},{"b":"辰","width":322455},{"b":"卯","width":300163},{"b":"寅","width":272970}]},{"label":"uncertain image Nu reading sensitivity only","a":[{"b":"丑","width":276053},{"b":"子","width":317728},{"b":"亥","width":326972},{"b":"戌","width":322393},{"b":"酉","width":300249},{"b":"申","width":282989},{"b":"未","width":286586},{"b":"午","width":307026},{"b":"巳","width":326991},{"b":"辰","width":322455},{"b":"卯","width":300163},{"b":"寅","width":282970}]}];
console.log(JSON.stringify(run(3652575,variants),null,2));
