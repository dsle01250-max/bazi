// GFTA 专题27。node 工具/gfta_roles_27_chatgpt.cjs。只核原例与显式条件，不作应验检验。
'use strict';
const assert=require('node:assert/strict');
const db=require('../研究整理/GFTA_技术图谱_chatgpt.json');
function audit27(db,assert){
 const k=db.核对资料,x=k.专题27,p=k.专题26,eq=(a,b)=>assert.deepEqual(a,b);
 const ABC='ABCDEFGHIJ',rep=n=>Array.from({length:n},(_,i)=>i+1);
 const plus=(starts,u,i)=>ABC[(ABC.indexOf(starts[ABC.indexOf(u)%5])+i)%10];
 const month=(year,m)=>plus(p.年起月,year,m-1),hour=(day,h)=>plus(p.日起时,day,h-1);
 // 从表四、五的整行另查。m=1 为寅，h=1 为子。盘内支号一律从子起算。
 const HKO=['CDEFGHIJABCD','EFGHIJABCDEF','GHIJABCDEFGH','IJABCDEFGHIJ','ABCDEFGHIJAB'];
 for(let j=0;j<10;j++)for(let n of rep(12)){
   eq(month(ABC[j],n),HKO[j%5][n-1]);eq(hour(ABC[j],n),HKO[(j+4)%5][n-1]);
 }
 const charts=[...p.原盘,...x.原盘].map(([y,m,d,h])=>{
   const got=[month(y[0],(m[1]+9)%12+1),hour(d[0],h[1])];
   eq(got,[m[0],h[0]]);return got.join('');
 });
 eq(charts,['AB','CF','EJ','CC','AE','BB']);
 const all=[...ABC].flatMap(y=>rep(12).flatMap(m=>rep(12).map(h=>[y+month(y,m)+hour('A',h),m,h])));
 const one=all.filter(([s])=>s==='CHH'),two=all.filter(([s])=>[...s].sort().join('')==='CGH');
 const pair=all.filter(([s,m])=>m===2&&s.includes('C')&&s.includes('H'));
 const a=one.filter(t=>t[1]<=2),b=two.filter(t=>t[1]===2);
 eq([all.length,one.length,two.length,pair.length],[1440,2,9,13]);
 eq(a,[['CHH',2,8]]);eq(b,[['CHG',2,7]]);
 const permutations=['CGH','CHG','GCH','GHC','HCG','HGC'].map(s=>{
   const hit=two.filter(t=>t[0]===s);
   return [s,month(s[0],2),hit.map(t=>[t[1],t[2]]),hit.some(t=>t[1]===2)];
 });
 eq(permutations.map(t=>t[3]),[false,true,false,false,false,false]);
 const cases=[...b,...a].map(([s,m,h])=>{
   const linked=p.配合.includes(s.slice(0,2));assert(linked);
   return [s,m,h,s[2],s[2]==='G'?'K':'O'];
 });
 eq(cases.map(t=>t[3]),['G','H']);
 // 徐注同盘反向解释。避免把第一读也擅自补成又克又合。
 const base=x.原盘[0].slice(0,4).map(t=>t[0]),[first,other]=x.异读;
 eq(base,['I','E','C','J']);eq(first.slice(0,2),other.slice(0,2));assert(p.配合.includes(first[0]+first[1]));
 eq(first[2],null);eq(first[3],base[0]);eq(other[2],base[0]);eq(other[3],base[3]);
 const replay26=require('./gfta_roles_26_chatgpt.cjs')(db,assert);
 const old=replay26.去留.find(t=>t[0]===base[2]&&t[1]===other[3]);
 eq(old.slice(0,7),['C','J','I','E','E','O',false]); // 专题26形式推演，本次找到徐注明确举造，仍非卷五原有六式。
 eq(x.原位,[[1,2,1],[2,4,1],[3,1,0]]);
 // 只核这些实例的区间关系与已载事实。成功与否来自原句，不能用本表估算概率。
 const step=(a,b)=>Math.min(Math.abs(a-b),12-Math.abs(a-b));
 const aspect=(a,b)=>[0,2,3,4,6].includes(step(a[1],b[1]));
 const diff=(a,b)=>Math.abs(a[2]-b[2]);
 const audit=x.同题.map(([id,loc,rising,u,v,w,contact,ok])=>{
   const gap=diff(u,v),look=aspect(u,v);
   if(!contact){if(look)assert(gap>Math.max(x.限度[u[0]-1],x.限度[v[0]-1]));
     assert(aspect(u,w)&&aspect(v,w)&&diff(u,w)+diff(v,w)===gap);
     assert(w[2]!==u[2]&&w[2]!==v[2]);
   }else {assert(look);assert(gap<=Math.min(x.限度[u[0]-1],x.限度[v[0]-1]))}
   return [id,rising,step(u[1],v[1]),gap,+look,contact,ok];
 });
 eq(audit.map(t=>t.slice(2)),[[5,2,0,0,1],[6,10,1,0,1],[6,7,1,1,0],[6,7,1,1,0],[6,2,1,1,1]]);
 eq(x.同题.slice(0,1).concat(x.同题.slice(2,4)).map(r=>[r[2],r[3][0],r[4][0]]),Array(3).fill([6,4,3]));
 const inside=(u,v,w)=>Math.min(u,v)<w&&w<Math.max(u,v);
 const intr=x.阻断.map(([a,b,c,j])=>{
   assert(Math.abs(c-a)<=x.限度[j-1]);return [a,b,c,c-a,+inside(a,b,c)];
 });
 eq(intr.map(t=>t[4]),[1,0,1,0,0]);
 assert(x.插光.every(r=>inside(...r.slice(3))));eq(x.插光.map(t=>t[5]),[12,12,18]);
 eq(x.分离.map(([a,b,r])=>[b-a,r]),[[1,0],[12,1]]);
 // 限区内度数次序，既不声称实际星历可达，也不把排序扩成全部原书条件。
 const [moon,jupiter,venus]=x.转交;
 assert(!aspect(moon,venus)&&aspect(moon,jupiter)&&aspect(venus,jupiter));
 eq([diff(moon,jupiter),diff(venus,jupiter)],[4,6]);
 const arrows=(a,b,c)=>[+inside(a,c,b),+(a<b&&c<b)];
 eq(arrows(moon[2],jupiter[2],venus[2]),[1,0]);
 const degree=id=>x.承接图.find(t=>t[0]===id)[1];
 eq(arrows(degree(1),degree(3),degree(5)),[0,1]); // 图中按火金木登记，木为承接者，故把木传入第二个参数
 const orders=[];
 for(let a of [8,10,12])for(let b of [8,10,12])for(let c of [8,10,12]){
   if(new Set([a,b,c]).size!==3)continue;
   orders.push([a,b,c,...arrows(a,b,c)]);
 }
 const count=(xs,test)=>xs.filter(test).length;
 eq([count(orders,t=>t[3]),count(orders,t=>t[4]),count(orders,t=>t[3]&&t[4])],[2,2,0]);
 // 两方不直接相照、共同指向慢者等其余前提给定。五项只指文本上的条件开关，非实际星盘频数。
 const cases32=Array.from({length:32},(_,n)=>{
   const bits=[4,3,2,1,0].map(i=>n>>i&1),[g,a,m,u,v]=bits;
   return [...bits,+(g||a||m),+(u&&v)];
 });
 const both=[3,2,1,0].map(j=>count(cases32,t=>2*t[5]+t[6]===j));
 eq(both,[7,21,1,3]);
 const exclusive=cases32.filter(t=>!(t[1]&&t[2]));
 const restricted=[3,2,1,0].map(j=>count(exclusive,t=>2*t[5]+t[6]===j));
 eq(restricted,[5,15,1,3]);
 // 主两方有无趋近，月亮同前、后两端的联系。另种会合一律先置无，其他前提固定。
 const readings=Array.from({length:8},(_,n)=>{
   let u=n>>2&1,v=n>>1&1,w=n&1;
   return [u,v,w,+(u&&!v&&!w),+(!u&&!v&&!w)];
 });
 eq(x.月联.map(t=>readings.find(r=>r.slice(0,3).join('')===t.slice(-3).join('')).slice(-2)),[[0,0],[1,0]]);
 eq(x.月联[1][3],[7,6,null]); // “末度”不补精确时刻
 eq(x.早晚.map(([p,loc,n,q,pos,m,a,b])=>[p,n,q,m,loc%3,pos%3,a,b]),[[1,10,3,10,0,1,0,1],[1,10,3,10,1,0,1,0]]);
 // T211 不预设三位的排列。先按全部配标过滤，再按年干穷举，看两种方法是否一致。
 eq(month('D',8),'F');eq(hour('B',3),'E');
 const sort3=s=>[...s].sort().join('');
 const compare=x.相神.map(([day,letters])=>{
   const found=[];
   for(const y of ABC)for(const h of rep(12)){
     const seq=y+month(y,8)+hour(day,h);
     if(sort3(seq)===sort3(letters))found.push([seq,h]);
   }
   const allowed=[...letters].filter(y=>letters.replace(y,'').includes(month(y,8))).sort();
   eq([...new Set(found.map(t=>t[0][0]))].sort(),allowed);
   return found;
 });
 eq(compare,[[],[],[['AJF',10],['FJA',5]]]);
 eq(x.对译.length,14);
 for(const [ids,...r] of x.对译){eq(r.length,5);assert(r.every(Boolean));assert(ids.split(' ').every(id=>db.技术.some(t=>t.编号===id)))}
 const stats={记录:db.技术.length,字段:db.技术.length*13,关系:db.连接.length,候选关系:count(db.连接,t=>t.依据==='候选'),已登记比较:db.比较.length};
 return {统计:stats,相神:compare,造例:charts,配标:[all.length,one.length,two.length,pair.length],排列:permutations,相邻:cases,前推:old,两问:audit,介入:intr,三方:orders,五条件:cases32,分组:both,排除双占:restricted,两读:readings};
}
if(require.main===module) console.log(JSON.stringify(audit27(db,assert)));
module.exports=audit27;
