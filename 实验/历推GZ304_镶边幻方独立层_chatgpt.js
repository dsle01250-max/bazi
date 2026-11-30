// GZ304: transcribed published reconstructions, independent D4 per shell.
function experiment(){
const A=[[7,18,9,16,15],[22,2,23,14,4],[5,25,13,1,21],[20,12,3,24,6],[11,8,17,10,19]];
const B=[[16,33,18,31,20,29,28],[39,7,42,9,40,27,11],[12,46,2,47,26,4,38],[37,5,49,25,1,45,13],[14,44,24,3,48,6,36],[35,23,8,41,10,43,15],[22,17,32,19,30,21,34]];
const C=[[6,43,8,41,10,39,28],[49,15,34,17,32,27,1],[2,38,20,29,26,12,48],[47,13,31,25,19,37,3],[4,36,24,21,30,14,46],[45,23,16,33,18,35,5],[22,7,42,9,40,11,44]];
const sum=a=>a.reduce((s,x)=>s+x,0);
const crop=(a,d)=>a.slice(d,a.length-d).map(r=>r.slice(d,a.length-d));
const line=a=>[...a.map(sum),...a.map((_,j)=>sum(a.map(r=>r[j]))),sum(a.map((r,i)=>r[i])),sum(a.map((r,i)=>r[a.length-1-i]))];
const depth=(i,j,n)=>Math.min(i,j,n-1-i,n-1-j);
const mod=(v,n)=>(v%n+n)%n;
function analyze(a){
 const n=a.length,K=n*n+1,dmax=(n-1)/2;
 const layers=Array.from({length:dmax+1},(_,d)=>{
 let b=crop(a,d),k=b.length,vals=[];for(let i=0;i<k;i++)for(let j=0;j<k;j++)if(depth(i,j,k)===0)vals.push(b[i][j]);
 let pair=[];if(k>1){pair.push(b[0][0]+b[k-1][k-1],b[0][k-1]+b[k-1][0]);for(let j=1;j<k-1;j++)pair.push(b[0][j]+b[k-1][j],b[j][0]+b[j][k-1]);}
 const sorted=vals.slice().sort((a,b)=>a-b);return {d,k,vals:sorted,sum:sum(vals),line:line(b),magic:line(b).every(x=>x===k*K/2),complement:pair.every(x=>x===K),pairCount:pair.length,contiguous:sorted.every((v,i)=>!i||v===sorted[i-1]+1),innerContiguous:b.flat().sort((a,b)=>a-b).every((v,i,arr)=>!i||v===arr[i-1]+1)};
 });
 function transformed(ts){return a.map((r,i)=>r.map((_,j)=>{let d=depth(i,j,n),t=ts[d]||0,x=i,y=j;if(t&1)[x,y]=[y,x];if(t&2)x=n-1-x;if(t&4)y=n-1-y;return a[x][y]}));}
 let count=0,valid=0,unique=new Set(),readout=a.map(r=>r.map(()=>new Set()));for(let t=0;t<8**dmax;t++){let ts=Array.from({length:dmax},(_,d)=>Math.floor(t/8**d)%8),b=transformed(ts);count++;unique.add(b.flat().join());if(layers.every(({d,k})=>line(crop(b,d)).every(x=>x===k*K/2)))valid++;b.forEach((r,i)=>r.forEach((v,j)=>readout[i][j].add(v)));}
 let hist={};readout.flat().forEach(s=>hist[s.size]=(hist[s.size]||0)+1);
 let information={};for(let m of [7,9,12,28,60]){let h={};readout.flat().forEach(s=>{let k=new Set([...s].map(v=>mod(v,m))).size;h[k]=(h[k]||0)+1;});information[m]=h;}
 return {n,uniqueDigits:new Set(a.flat()).size,layers,count,valid,unique:unique.size,readoutHistogram:hist,residueHistogram:information,topLeft:[...readout[0][0]].sort((a,b)=>a-b)};
}
return {arrays:{A,B,C},reports:{A:analyze(A),B:analyze(B),C:analyze(C)}};
}
console.log(JSON.stringify(experiment(),null,2));
