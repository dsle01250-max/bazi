// P318 V8 reproducible enumeration
console.log(JSON.stringify((function run(){
const mod=(x,n=12)=>(x%n+n)%n,check=(x,s)=>{if(!x)throw Error(s)};
const z=(n,d)=>{let q=Math.ceil(d/n),r=n*q-d;return mod(1+q+(-1)**r*r)};
const rows=[];
for(let m=0;m<12;m++)for(let h=0;h<12;h++)for(let a=0;a<12;a++)for(let r=0;r<12;r++){
 let M=mod(m+1-h),B=mod(m+1+h),C=mod(10-h),Q=mod(4+h),L=mod(3+a),R=mod(11-a),T=mod(L+r-1),A=mod(R-r+1),E=mod(C+r-2),G=mod(Q+r-2);
 check(mod(G-E)===mod(2*h-6)&&mod(G+E)===mod(2*r+10)&&mod(E-C+1)===mod(T-L),'redundancy');
 rows.push({M,B,C,Q,L,R,T,A,E,G});
}
const names=Object.keys(rows[0]),minimal=[];
for(let i=0;i<names.length;i++)for(let j=i+1;j<names.length;j++)for(let k=j+1;k<names.length;k++)for(let l=k+1;l<names.length;l++){
 const keys=[names[i],names[j],names[k],names[l]],set=new Set();for(let r of rows){let key=keys.reduce((a,k)=>12*a+r[k],0);if(set.has(key))break;set.add(key);}
 if(set.size===rows.length)minimal.push(keys.join('+'));
}
const counts={};let checks=0;
for(let n=2;n<=6;n++){
 for(let start=0;start<60;start++)for(let h=0;h<12;h++)for(let len of [29,30]){
 let maps=Array.from({length:4},()=>new Map());
 for(let d=1;d<=len;d++){
  let D=mod(start+d-1,60),H=mod(2*D+h,10),base=[z(n,d),mod(d-1)];
  let ks=[base,[...base,mod(D)],[...base,mod(D,10)],[...base,H]];
  ks.forEach((k,i)=>{let key=k.join(',');maps[i].set(key,(maps[i].get(key)||0)+1)});
 }
 for(let i=0;i<4;i++)check(i>1?maps[i].size===len:maps[i].size===maps[0].size,'CRT or branch');
 checks+=len;
 }
 for(let len of [29,30]){
  const m=new Map();for(let d=1;d<=len;d++){let k=z(n,d)+','+mod(d-1);m.set(k,(m.get(k)||0)+1)}
  counts[n+'/'+len]={unique:[...m.values()].filter(x=>x===1).length,groups:m.size,withStem:len,withHourStem:len}
 }
}
check(mod(0+5-2)===3&&mod(6+5-2)===9,'Jielan example');
check(minimal.length===64,'minimal count');
return {residueDomain:rows.length,quartets:210,minimalCount:minimal.length,minimal,checks,counts};
})(),null,2));
