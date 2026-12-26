'use strict';
// 仅复核文本内部的运算和条件。宫界与中央点用六分之一角秒表示，绝不提前取整。
function audit33(db,assert){
 const K=db.核对资料,a=K.专题33,old=K.专题32,D=3600,S=30*D,H=6*S,U=12*S,M=6*U;
 const norm=(x,m=U)=>(x%m+m)%m,to=([s,d,m=0,b=0])=>(s-1)*S+d*D+m*60+b;
 const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sg=x=>Math.floor(norm(x)/S)+1,lr=x=>K.十二落区主管[x-1];
 // 一宫中央点作原点。北侧交界展开成负值。每宫的两个端点和中央点均保留。
 function build(q){
  const c=seq(12,i=>i<4?2*i*q:i<7?6*q+2*(i-3)*(H-q):i<10?6*H+2*(i-6)*q:6*(H+q)+2*(i-9)*(H-q));
  const b=c.map((x,i)=>(x+(i?c[i-1]:c[11]-M))/2);
  return [b,c];
 }
 // Balabhadra 1.9 独立按六分步和移座次序列写。
 function alt(q){
  let x=[0,q,2*q,3*q,4*q,5*q,6*q];
  for(let i=1;i<6;i++)x.push(x[6-i]+i*S*6);
  return x.concat(x.map(v=>v+6*H))
 }
 function locate(b,x){
  const X=norm(x-b[0],M)+b[0];let i=11;
  while(i&&X<b[i])i--;
  return X===b[i]?0:i+1
 }
 const P=a.宫表.map(r=>r.map(to)),A=P[0][1],Q=norm(P[9][1]+H-A),[b,c]=build(Q),abs=x=>norm(A+x/6);
 const mid=c.map(abs),edge=b.map(abs),z=P.map(r=>r[1]),edge2=z.map((m,i)=>norm(m-norm(m-z[(i+11)%12])/2));
 const diff=(u,v)=>u.flatMap((w,i)=>w===v[i]?[]:[[i+1,v[i]-w]]);
 assert.deepEqual(diff(edge,P.map(r=>r[0])),[]);assert.deepEqual(diff(mid,z),[[12,D]]);assert.deepEqual(diff(edge,edge2),[[1,1800],[12,1800]]);
 const houses=seq(12,i=>{const ref=1+(sg(A)-1+i)%12,act=sg(mid[i]);return [ref,lr(ref),act,lr(act),edge[i],mid[i],z[i],edge2[i]]});
 const lords=houses.filter(v=>v[1]!==v[3]).length,signs=houses.filter(v=>v[0]!==v[2]).length;
 const other=edge2.map(x=>norm(x-A+(S),U)*6-S*6);
 const stars=a.双图.map(([id,v,h])=>{let from=1+norm(v[0]-sg(A),12);if(v.length===1)return [id,from,h,null,null];let x=6*(to(v)-A),p=locate(b,x),r=locate(other,x);assert.equal(p,h);assert.equal(r,h);return [id,from,h,p,r]});
 // 各宫、座的公共细分。按开区间长度累计。独立的格点评估用于防止混入正界。
 const cuts=[...new Set([0,U,...seq(12,i=>i*S),...edge,...edge2])].sort((x,y)=>x-y),tr=seq(12,()=>Array(12).fill(0)),gates=[0,0,0,0],alter=[];
 const see=h=>old.同位.includes(1+norm(1-h,12));
 for(let j=1;j<cuts.length;j++){
  let x=cuts[j-1],y=cuts[j],w=(y-x),t=(x+y)/2,p=1+norm(sg(t)-sg(A),12),r=locate(b,6*(t-A)),r2=locate(other,6*(t-A));
  assert(r&&r2);tr[p-1][r-1]+=w;gates[+see(p)*2+Number(see(r))]+=w;if(r!==r2)alter.push([x,y,r,r2])
 }
 assert.equal(alter.reduce((s,[x,y])=>s+y-x,0),D);
 let cross=0,at=0,altDiff=0;
 for(let x=0;x<U;x++){
  let j=locate(b,6*(x-A)),k=locate(other,6*(x-A));
  if(!j)at++;else if(j!==1+norm(sg(x)-sg(A),12))cross++;
  if(j&&k&&j!==k)altDiff++
 }
 assert.equal(at,12);assert.equal(altDiff,3598);
 const [anchor,mc,...limits]=a.行经例.map(to),[gb,gc]=build(norm(mc+H-anchor));assert.deepEqual([gb[5],gc[5],gb[6]].map(x=>norm(anchor+x/6)),limits);
 // 年例反演。p138 为位置约束，p141 中的宫主另测。年升、星位沿用书列到分。
 const asc=to(old.升[3]),loc={...old.位置[3],...a.年例增补},pts=Object.entries(loc).map(([n,v])=>[+n,6*(to(v)-asc)]);
 const runs=[],counts=[0,0,0,0],possible={};let twin=0;
 for(let q=1;q<H;q++){
  let [bb,cc]=build(q),test=alt(q);
  for(let j=0;j<12;j++)if(test[2*j]!==cc[j]||test[2*j+1]!==bb[(j+1)%12]+(j===11?M:0))throw Error('1.9 '+q);
  twin++;
  if(locate(bb,6*(to(loc[1])-asc))!==4)continue;
  counts[0]++;
  let owner=h=>lr(sg(asc+cc[h-1]/6)),o=owner(4);possible[o]=(possible[o]||0)+1;
  if(locate(bb,6*(to(loc[8])-asc))!==7||locate(bb,6*(to(loc[2])-asc))!==1)continue;
  counts[1]++;if(owner(1)!==2||owner(2)!==2)continue;counts[2]++;
  if(owner(5)!==5||owner(10)!==5)continue;counts[3]++;
  let xs=pts.map(([n,w])=>locate(bb,w)),key=xs.join('/'),p=runs.at(-1);
  if(p&&p[1]===q-1&&key===p[2].join('/'))p[1]=q;else runs.push([q,q,xs]);
 }
 assert.deepEqual(counts,[129599,129599,129599,89855]);assert.equal(twin,647999);assert.deepEqual(runs.map(([s,f,r])=>[s,f,r[5]]),[[266545,313679,6],[313680,313680,0],[313681,356399,5]]);
 // 表四表五逐格核验。分类记录有无相关字，不从同字推出取格。
 const g=a.干序,h=a.支序,sy=K.递推对读,abc='ABCDEFGHIJ',f=(i,j,t)=>g[abc.indexOf(sy[t][i%5][j])],yr=i=>f(i,0,'年起月'),hr=(i,j)=>f(i,j,'日起时');
 const cnt=[0,0,0,0],rows=seq(10,i=>seq(12,j=>{let m=yr(i),t=hr(7,j),s=g[i]+m+t;assert.equal(m,g[(2*i+2)%10]);assert.equal(t,g[(14+j)%10]);let k=+s.includes('甲')*2+Number(s.includes('丙'));cnt[k]++;return [g[i],m,t,h[j],k]}));
 let pair=a.两造.map(([y,m,d,t,l,v])=>{assert.equal(yr(g.indexOf(y[0])),m[0]);assert.equal(hr(g.indexOf(d[0]),h.indexOf(t[1])),t[0]);return [seq(60,i=>g[i%10]+h[i%12]).indexOf(d)+1,(y[0]+m[0]+t[0]).includes(v),(y[0]+m[0]+d[0]+t[0]).includes(v)]});
 assert.deepEqual(pair,[[5,false,true],[15,true,true]]);assert.deepEqual([K.月份清单[0],K.分日表[0]],['ACE',[['X',5],['C',5],['A',20]]]);
 assert.equal(rows[5].filter(r=>r[4]===3).length,1);assert(rows[0].every(r=>r[4]===3));
 // 先保留等宽，只改起点与中央点。再保留中央点，改用原图四角。此为辨别试验。
 const three=a.双图.filter(([,p])=>p.length>1).map(([n,p,h])=>{
   const x=norm(to(p)-A);assert(x%S&&((x+S/2)%S));return [n,1+Math.floor(x/S),1+Math.floor(norm(x+S/2)/S),h]
 });
 assert.deepEqual(three.filter(r=>r[2]!==r[3]).map(r=>r[0]),[1,4]);
 assert.equal(three.filter(r=>r[1]===r[3]).length,0);
 assert.deepEqual(cnt,[50,27,27,16]);assert.deepEqual([signs,lords],[10,9]);
 assert.deepEqual(rows.flat().filter(r=>r[4]===3).reduce((s,r)=>(s[r[0]]=(s[r[0]]||0)+1,s),{}),{'甲':12,'丙':1,'戊':1,'己':1,'癸':1});
 return {宫表:houses,原图:stars,三种分宫:three,改座数:signs,改主数:lords,转宫弧秒:tr,在界:at,异宫整秒:cross,两法异宫整秒:altDiff,改界:alter,照位试换:gates,六分同值:twin,年例累积:counts,只限火四的四宫主:possible,年例星序:pts.map(r=>r[0]),年例区间:runs,寅月:rows,寅月四类:cnt,两造:pair}
}
module.exports=audit33;
if(require.main===module)console.log(JSON.stringify(audit33(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
