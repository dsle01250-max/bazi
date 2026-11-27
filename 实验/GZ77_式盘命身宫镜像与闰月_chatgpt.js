// GZ77; run: node <this file>. All arithmetic in Z/12Z.
const mod=x=>((x%12)+12)%12;
const counts={six:0,A:0,B:0,C:0,parity:0,inverse:0};const pairs=new Map();
for(let m=0;m<12;m++)for(let h=0;h<12;h++){
 const z=mod(2+m-h),b=mod(2+m+h),a=mod(14-m-h),bb=mod(15-m-h),s=mod(11-m),c=mod(s+3-h);
 counts.A+=+(mod(a+b)===4);counts.B+=+(mod(bb+b)===5);counts.C+=+(mod(c+b)===4);counts.parity+=+(mod(z-b)%2===0);
 const k=z+","+b;pairs.set(k,(pairs.get(k)||0)+1);
 for(let x=0;x<12;x++){const t=mod(x+s-h);counts.six+=+(mod(t-s+h)===x);counts.inverse+=+(mod(t-x+3)===c)}
}
const cases=[{year:2023,n:1,cut:15},{year:2020,n:3,cut:14}];
const leap=cases.map(({year,n,cut})=>{
 const hist={};for(const rule of ["raw","next","split15","split16"])hist[rule]={A:{},C:{}};
 for(let day=1;day<=29;day++){if(day===cut)continue;const j=n+(day>cut?1:0),q=n;
 for(let h=0;h<12;h++)for(const [rule,nn] of Object.entries({raw:n,next:n+1,split15:n+(day>=15?1:0),split16:n+(day>=16?1:0)})){
 const p=mod(2+nn+h),a=mod(14-j-h),c=mod(14-q-h);
 for(const [k,v] of Object.entries({A:mod(a+p),C:mod(c+p)}))hist[rule][k][v]=(hist[rule][k][v]||0)+1;
 }}
 return {year,hist};
});
console.log(JSON.stringify({counts,distinctPairs:pairs.size,multiplicity:[...new Set(pairs.values())],leap},null,2));
