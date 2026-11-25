// P481L8F1 exact hang-limit comparison. Source digit audit: 八萬九千七百七十三 = 89773.
const M=89773n,S=1110343n,D=S-12n*M,G=M-D,H=12n*M-D;
const results={};for(let kind of ["exact","integer87018","integer87017","ceilPhase","nearestPhase","floorPhase"]){
 let g={n:0,wrong:0,missing:0,early:0,late:0,examples:[]};
 for(let r=0n;r<M;r++){
  let expected=-1,actual=-1;
  for(let j=0n;j<12n;j++){
   let x=12n*r+j*D;
   if(expected<0&&x+D>=12n*M)expected=Number(j+1n);
   let yes=kind==="exact"?x>=H:kind==="integer87018"?x>=12n*87018n:kind==="integer87017"?x>=12n*87017n:kind==="ceilPhase"?(x+11n)/12n>=87018n:kind==="nearestPhase"?(x+6n)/12n>=87018n:x/12n>=87018n;
   if(actual<0&&yes)actual=Number(j+1n);
  }
  if((expected>=0)!==(r>=G))throw Error("gate");
  g.n++;if(expected!==actual){g.wrong++;g.missing+=+(actual<0);g.early+=+(actual>=0&&(expected<0||actual<expected));g.late+=+(actual>=0&&expected>=0&&actual>expected);g.examples.push({r:Number(r),expected,actual});}
 }
 results[kind]=g;
}
if(results.exact.wrong)throw Error("exact");
const report={M:Number(M),D:Number(D),G:Number(G),hangExactNumerator:String(H),hangExactDenominator:12,results};

console.log(JSON.stringify(report,null,2));
