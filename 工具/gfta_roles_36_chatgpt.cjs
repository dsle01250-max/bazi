'use strict';
// 专题 36。原例、同一起点换接法、改名穷举分别计算。内部位置从 0 起，报告给读者的行、格从 1 起。
function audit36(db,A){
 const K=db.核对资料,X=K.专题36,E=K.T19,{年起月:Y,日起时:H}=K.递推对读;
 const range=n=>Array.from({length:n},(_,i)=>i),U=range(60),R=range(12),Q=range(5);
 const eq=(a,b)=>A.deepEqual(a,b),same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const size=x=>new Set(x).size,count=(a,fn)=>a.filter(fn).length;
 const read=(arr,m)=>arr.map(row=>row.split(' ').map(w=>{let [p,n]=w.split('/').map(Number);return [p,n/m]}));
 const I=read(X.英年,12);
 eq(I,read(K.专题24.表格.梵月,1));eq(I,read(K.专题24.表格.梵年,12));
 const sum=a=>a.reduce((x,y)=>x+y,0),cum=a=>a.map((_,i)=>sum(a.slice(0,i+1)));
 function cycles(next){
  const todo=new Set(next.map((_,i)=>i)),lengths=[];
  eq(size(next),next.length);
  while(todo.size){
   let n=0,v=todo.values().next().value,t=v;
   while(todo.delete(t)){n++;t=next[t]}
   eq(t,v);lengths.push(n);
  }
  return lengths.sort((x,y)=>y-x)
 }
 // 找到起点所属段并切分。自左端算入，抵右端即转入下一段。
 const D=X.多罗修斯,L=X.狮子年例;
 const sc=E[D.行-1],sa=E[D.下行-1];
 const ends=cum(sc.map(t=>t[1])),dr=ends.map((v,i)=>v-(i?ends[i-1]:D.起度)).concat(sa[0][1]);
 const rulers=sc.map(t=>t[0]).concat(sa[0][0]),partner=[sc[ends.findIndex(v=>v>D.参管度)][0],D.参管星];
 eq(D.下行,D.行+1);eq(rulers,[1,5,4,3,2,3]);eq(dr,[1,4,8,5,6,12]);eq(partner,[2,5]);eq(cum(dr),[1,5,13,18,24,36]);
 const leo=I[L.行-1],pos=L.度分秒.reduce((v,k)=>v*60+k,0);
 const ls=cum(leo.map(a=>a[1]*3600)),loc=ls.findIndex(v=>v>pos);
 const spans=[ls[loc]-pos,...range(4).map(j=>leo[(j+loc+1)%5][1]*3600),pos-(ls[loc-1]||0)];
 const lords=range(6).map(j=>leo[(j+loc)%5][0]),units=spans.map(t=>t*12/60);
 const parts=t=>[Math.floor(t/60),t%60];
 eq(lords,L.主管);eq(units.map(parts),L.各段日及六十分之一日);
 eq(sum(units),360*60);eq(cum(units)[3],253*60+22);eq(cum(units)[4],325*60+22);
 eq([E[4],E[7]],[I[4],I[7]]);
 const examples={天蝎:{星:rulers,度:dr,距起度:cum(dr),参管:partner,回本行:sc[0]},狮子:{星:lords,分日:units.map(parts),累计:cum(units).map(parts),改跨座:I[5][0]}};
 // 先核实干支原表，再用支与干五行复原每格及其前后关系。
 const G=X.甲子表.join('').match(/../gu),B=n=>n%12,F=n=>Math.floor(n%10/2);
 const at=(b,e)=>b+12*((e+5-Math.floor(b/2))%5);
 eq(G.length,60);eq(size(G),60);
 for(let n of U){
  let b=B(n),e=F(n);
  eq(G[n],X.干[2*e+b%2]+X.支[b]);eq(at(b,e),n);
  eq(at((b+1)%12,(e+b%2)%5),(n+1)%60);eq(at(b,(e+1)%5),(n+12)%60)
 }
 const parent=(row,j,monthly)=>(12*row+j+(monthly?2:0))%60;
 const expand=(mat,monthly)=>mat.flatMap((r,p)=>R.map(j=>{
  let n=parent(p,j,monthly);
  eq(X.干[r.charCodeAt(j)-65]+X.支[B(n)],G[n]);
  return n
 }));
 const y=expand(Y,true),h=expand(H,false);
 eq([size(y),size(h)],[60,60]);
 const eqs=[],shifted=[];
 for(let p of range(10))for(let b of R){
  let m=y[12*(p%5)+(b+10)%12],t=h[12*(p%5)+b],t2=h[12*((p+Number(b<2))%5)+b];
  eq(m,t2);eq(m===t,b>=2);
  if(p<5)(m===t?eqs:shifted).push([p,b,m,t])
 }
 const aligns=[1,-1].flatMap(d=>U.filter(q=>U.every(n=>y[n]===h[(60+q+n*d)%60])).map(q=>[d,q]));
 eq(aligns,[[1,2]]);eq([eqs.length,shifted.length],[50,10]);
 const next=(rows,cols,s)=>U.map(n=>n%cols<cols-1?n+1:cols*((Math.floor(n/cols)+s)%rows));
 const add=j=>U.map(n=>(n+j)%60);
 eq(cycles(next(5,12,0)),Q.map(()=>12));eq(next(5,12,1),add(1));
 eq(cycles(add(12)),R.map(()=>5));eq(count(U,n=>F(n)===F(n+1)),30);
 const chinese={配对:size(U.map(n=>[B(n),F(n)].join())),相位:aligns,同行同支:eqs.length,跨行:shifted,留元素:30,移十二步:cycles(add(12))};
 // 排列只控制末格指向哪一行。按包含第一个行号的环长递推计数，无需构造十二阶乘张表。
 const cache=[[1]];
 function dist(n){
  if(!cache[n]){
   let t=range(n+1).map(()=>0),ways=1;
   for(let j=1;j<=n;j++){
    dist(n-j).forEach((k,m)=>t[m+1]+=ways*k);ways*=n-j
   }
   cache[n]=t
  }
  return cache[n]
 }
 const ring=dist(12),jumps=R.filter(s=>cycles(next(12,5,s)).length===1);
 eq([sum(ring),ring[1],jumps],[479001600,39916800,[1,5,7,11]]);
 eq(next(12,5,1),add(1));eq(cycles(next(12,5,0)),R.map(()=>5));
 // 固定支每次前进十二格得到木火土金水五环。轮转仅改起名。遍历全部有向五环，包括逆向。
 const perm=a=>a.length?a.flatMap(x=>perm(a.filter(t=>t!==x)).map(q=>[x,...q])):[[]];
 const orders=perm([2,3,4,5]).map(a=>[1,...a]),trial=X.试配;
 eq(orders.length,24);eq(trial,[3,1,2,5,4]);
 const rot=(l,i)=>l.slice(i).concat(l.slice(0,i)),canon=l=>rot(l,l.indexOf(1)).join('');
 function compare(table){
  for(let row of table){
   eq(row.map(t=>t[0]).sort(),[1,2,3,4,5]);eq(sum(row.map(t=>t[1])),30)
  }
  const rows=table.map(l=>l.map(t=>t[0])),all=rows.flat(),flat=table.flat();
  const seams=R.map(i=>{
   const a=table[i],b=table[(i+1)%12],j=Q.findIndex(v=>!same(a[v],b[v]));
   return [i+1,a[4],a[0],b[0],j+1,a[j],b[j]]
  });
  eq(seams.filter(s=>s[4]>1).map(t=>t[0]),[10]);
  eq(seams.filter(s=>s[1][0]===s[3][0]).map(t=>t[0]),[6,7]);
  const strides=R.map(i=>Q.map(j=>all[i+12*j]));
  const hits=(row,o)=>count(Q,j=>row[(j+1)%5]===o[(o.indexOf(row[j])+1)%5]);
  function score(o1,o2=o1){
   const a=rows.map((r,i)=>hits(r,i%2?o2:o1));
   return [count(a,x=>x===5),sum(a)]
  }
  const best=a=>[0,1].map(j=>Math.max(...a.map(v=>v[j])));
  const one=orders.map(a=>score(a)),two=orders.flatMap(a=>orders.map(b=>score(a,b)));
  const parts=rows.map(canon);
  const singles=R.filter(i=>size(strides[i])===5).map(i=>i+1);
  const sameOwner=count(U,n=>all[n]===all[(n+1)%60]);
  const track=Q.map(j=>count(U,n=>Math.floor(n/5)!==Math.floor(next(12,5,j)[n]/5)));
  eq(track,[0,12,12,12,12]);eq(sameOwner,2);eq(flat.length,60);
  return {行末:seams,续任:sameOwner,轮转类数:size(parts),逐行:parts,试配:score(trial),统一上限:best(one),奇偶上限:best(two),隔十二:singles,隔十二各组: strides.map(v=>size(v))}
 }
 const egypt=compare(E),india=compare(I);
 // 只换表。三种查询分别固定格号、固定下一格、固定原主管。末项要重新查格。
 function swap(s){
  const go=next(12,5,s);
  const aft=(table,i,x)=>{
   const from=5*i+table[i].findIndex(a=>a[0]===x);
   return table.flat()[go[from]][0]
  };
  const diff=fn=>U.filter(n=>fn(n)).map(n=>[1+Math.floor(n/5),1+n%5]);
  const byOwner=R.flatMap(i=>[1,2,3,4,5].flatMap(x=>aft(E,i,x)!==aft(I,i,x)?[[1+i,x,aft(E,i,x),aft(I,i,x)]]:[]));
  return {按格看下一位:diff(n=>E.flat()[go[n]][0]!==I.flat()[go[n]][0]),按座和主管看下一位:byOwner}
 }
 const delta={本格:U.filter(n=>E.flat()[n][0]!==I.flat()[n][0]).map(n=>[1+Math.floor(n/5),1+n%5]),回行:swap(0),跨行:swap(1)};
 eq(E.flat().map(x=>x[1]),I.flat().map(x=>x[1]));
 eq(delta.本格,[[3,2],[3,3],[9,4],[9,5]]);
 for(let [r,want] of [[egypt,[8,[0,20],[3,25],[5,34],[12]]],[india,[7,[0,21],[3,23],[5,33],[8]]]]){
  eq([r.轮转类数,r.试配,r.统一上限,r.奇偶上限,r.隔十二],want)
 }
 for(let r of [delta.回行,delta.跨行]){
  eq(r.按格看下一位,[[3,1],[3,2],[9,3],[9,4]]);eq(r.按座和主管看下一位.length,6)
 }
 // 月支按寅起重排。分日表 X、Y、Z 仅可投到土，不代填天干。
 const kind=v=>K.索引.成员五类.findIndex(row=>row.includes(v));
 const Z=R.map(i=>{
  const b=(i+2)%12,stems=Q.map(e=>String.fromCharCode(65+e*2+b%2));
  const members=[...K.月份清单[i]],duties=K.分日表[i].map(t=>t[0]);
  const hand=duties.slice(1).map((v,j)=>[duties[j],v]);
  const lost=hand.filter(([x,y])=>kind(x)===kind(y));
  return [X.支[b],stems.join(''),members.join(''),duties.join(''),count(members,t=>stems.includes(t)),count(duties,t=>stems.includes(t)),count(duties,t=>t>'J'),size(duties.map(kind)),lost.length]
 });
 const cross=[2,3,4,5,6,7,8].map(k=>sum(Z.map(r=>k<4?r[k].length:r[k])));
 eq(Z[1],['卯','BDFHJ','B','AB',1,1,0,1,1]);
 eq(cross,[28,32,16,14,4,28,4]);
 // 只问本支有哪些五行。后三列按类别去重，取消名次、阴阳和日数。
 const cls=s=>[...new Set([...s].map(v=>v==='W'?2:kind(v)))].sort().join('');
 const other=K.专题24.另表.map(l=>l.split(' ').map(t=>t[0]).join(''));
 const a=Z.map(r=>cls(r[2])),u=Z.map(r=>cls(r[3])),c=other.map(cls);
 const compareSets=b=>{
  const misses=R.filter(i=>a[i]!==b[i]).map(i=>[Z[i][0],a[i],b[i]]);
  const total=sum(b.map(t=>t.length));
  const common=sum(R.map(i=>count([...b[i]],v=>a[i].includes(v))));
  const variants=[];
  for(let step of [1,-1])for(let start of R)for(let label of perm(Q)){
   const m=R.map(i=>[...b[(start+step*i+12)%12]].map(t=>label[t]).sort().join(''));
   variants.push([count(R,i=>a[i]===m[i]),sum(R.map(i=>count([...m[i]],t=>a[i].includes(t)))),step,start,label.join('')])
  }
  const best=Math.max(...variants.map(v=>v[0]));
  const peak=Math.max(...variants.map(v=>v[1]));
  const win=variants.filter(v=>v[0]===best&&v[1]===peak);
  return {行差:misses,项数:total,共有:common,试数:variants.length,最多同支:best,最多同项:peak,同达两项:win}
 };
 const sets={清单:a,首段:u,后列:c,原比:compareSets(u),换列:compareSets(c)};
 // 轮换木、火、金、水四季。只将土项合为一类，不填缺字。
 const seasons=['AB','CD','GH','IJ'],normalize=s=>s.replace(/[EFWXYZ]/g,'土');
 const lift=(s,n)=>[...normalize(s)].map(c=>{
  if(c==='土')return c;
  let p=seasons.findIndex(pair=>pair.includes(c));A.deepEqual(p>=0,true);
  return seasons[(p+n+4)%4][seasons[p].indexOf(c)]
 }).join('');
 const duty=Z.map(v=>v[3]),hidden=Z.map(v=>v[2]),sort=s=>[...s].sort().join('');
 const pattern=(s,j)=>{
  let [yang,yin]=seasons[s],prev=seasons[(s+3)%4],next=seasons[(s+1)%4];
  return ['土'+next[0]+yang,yang+yin,yin+prev[0]+'土'][j]
 };
 const inferred=R.map(i=>pattern(Math.floor(i/3),i%3));
 eq(inferred,duty.map(normalize));
 // 一季为样，轮到其余三季，不看那些季的原字和日数。
 const train=range(4).map(s=>{
  const ids=R.filter(i=>Math.floor(i/3)!==s);
  const matches=(i,take)=>lift(take[3*s+i%3],Math.floor(i/3)-s);
  return [count(ids,i=>matches(i,duty)===normalize(duty[i])),
    count(ids,i=>sort(matches(i,hidden))===sort(normalize(hidden[i]))),
    count(ids,i=>same(K.分日表[3*s+i%3].map(a=>a[1]),K.分日表[i].map(a=>a[1])))]
 });
 const rewrite=inferred.map((t,i)=>{
  const [x,y,z]=t;
  // 仅在本例以戊己明确指定清单的土。只复原集合，次序另查。
  if(i%3===0)return y+z+(i===9?'':'E');
  if(i%3===1)return y+(i===4?'F':'');
  const old=seasons.find(a=>a[0]===y);
  return x+old[1]+(i%2?'F':'E')
 });
 eq(rewrite.map(sort),hidden.map(sort));
 const periods=K.分日表.map(r=>r.map(v=>v[1]));
 const budgets=Q.map(e=>sum(K.分日表.flat().filter(([v])=>kind(v)===e).map(v=>v[1])));
 eq(budgets,[67,65,94,67,67]);
 const annual=R.map(i=>K.分日表[i].reduce((a,v)=>a+v[1],0));eq(annual,R.map(()=>30));
 eq(sets.原比.行差,[['午','12','1'],['亥','04','024']]);eq(sets.换列.项数,32);
 eq([sets.原比,sets.换列].map(t=>[t.共有,t.最多同支,t.最多同项,t.同达两项.length]),[[27,10,27,8],[27,7,27,8]]);
 eq(R.map(i=>[...u[i]].every(v=>c[i].includes(v))),R.map(()=>true));
 const seasonsAudit={逐行:inferred,重写:rewrite,日数:periods,五行日合:budgets,各季作样:train};
 return {同支三读:{每行:Z,总数:cross,按五行:sets,四季:seasonsAudit},原例:examples,干支:chinese,接法:{环数分布:ring,匀步成环:jumps},埃及:egypt,印度:india,换表:delta}
}
module.exports=audit36;
if(require.main===module)console.log(JSON.stringify(audit36(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
