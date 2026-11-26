// GZ05: numerical core run in two V8 calls; saved CLI not separately run.
const mod=(x,m)=>(x%m+m)%m;
const lab=["命","荣","衰","安","危","成","坏","友","亲"],birth=["命","业","胎"];
let exact=0,raw=0,reciprocity=0,relCounts={},pairCounts={},absolute=0;
const classes=new Map();
for(let n=0;n<27;n++)for(let j=0;j<27;j++){
 const d=mod(j-n,27),r=d%9;
 const tang=r===0?birth[Math.floor(d/9)]:lab[r],ind=lab[r];
 exact+=+((birth.includes(tang)?"命":tang)===ind);raw+=+(tang===ind);
 relCounts[tang]=(relCounts[tang]||0)+1;
 const rev=mod(n-j,27)%9;reciprocity+=+(r===rev);
 const k=r+":"+rev;pairCounts[k]=(pairCounts[k]||0)+1;
 absolute+=+(mod(n%9+r,9)===j%9);
 const key=n%9+":"+r;classes.set(key,(classes.get(key)||0)+1);
}
const Y=[7,20,6,10,7,18,16,19,17],S=[..."计金日月火罗木土水"];
let boundaryMatches=[],max=0;
for(let n=0;n<9;n++){let t=0,ds=[];for(let k=0;k<9;k++){ds.push(t);t+=Y[(n+k)%9]}
 let v=[];for(let shift=0;shift<10;shift++)v.push(ds.filter(x=>x%10===shift).length);
 boundaryMatches.push({star:S[n],boundaries:ds,byShift:v,max:Math.max(...v)});max=Math.max(max,...v)}
let repeat={};for(let y=1;y<=600;y++){if(y%10===0){let k=y/10;for(let p of [10,12,60])if(k%p===0&&!repeat[p])repeat[p]=y}}
let same={};for(let q=0;q<60;q++)for(let dir of [-1,1]){let s=Array.from({length:12},(_,i)=>mod(q+dir*(i+1),60));let d=[new Set(s.map(x=>x%10)).size,new Set(s.map(x=>x%12)).size,new Set(s).size].join("/");same[d]=(same[d]||0)+1}
let quarter=Y.map((v,i)=>({star:S[i],y:v,balance:[0,1,2,3,4].map(q=>v*(4-q)/4)}));
let ant=Y.map((v,i)=>{let arr=Y.map(y=>v*y/120);return {star:S[i],min:Math.min(...arr),max:Math.max(...arr),sum:arr.reduce((a,b)=>a+b,0)}});
let joint=[];for(let t=0;t<600;t++)if(t%120===0){let k=t/10;joint.push({t,stem:k%10,branch:k%12,pillar:k%60})}
console.log(JSON.stringify({exact,raw,relCounts,reciprocity,pairCounts,absolute,classes:classes.size,multiplicity:[...new Set(classes.values())],boundaryMatches,max,repeat,same,quarter,ant,joint},null,2));
