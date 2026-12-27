'use strict';
// 专题 37。先转写各表，再比较。表内日序从一计，实际时间从交节瞬间起算。
function audit37(db,A){
 const K=db.核对资料,P=K.专题37;
 const range=n=>Array.from({length:n},(_,i)=>i),months=range(12),days=range(360);
 const eq=(a,b)=>A.deepEqual(a,b),same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const count=(a,f)=>a.filter(f).length,sum=a=>a.reduce((v,x)=>v+x,0),cum=a=>a.map((_,j)=>sum(a.slice(0,j+1)));
 const perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(b=>[x,...b])):[[]];
 const unpack=lines=>lines.map(line=>line.split(' ').map(t=>[t[0],Number(t.slice(1))]));
 const kind=s=>['AB','CD','EFTVWXYZ','GH','IJ'].findIndex(g=>g.includes(s));
 const norm=s=>kind(s)===2?'T':s,order=r=>r.map(([s])=>norm(s)).join(''),lens=r=>r.map(([s,n])=>n);
 const bag=s=>[...new Set(s)].sort().join(''),lengths=m=>m.map(r=>sum(lens(r)));
 const expand=m=>m.flat().flatMap(([s,n])=>Array(n).fill(norm(s)));
 const term=K.分日表,xu=unpack(P.徐注),post=unpack(K.专题24.另表);
 const quarters=['AB','CD','GH','IJ'];
 eq(quarters.map(t=>t[0]),P.四季主序);eq(P.醉醒子,[36,36,18]);
 const season=quarters.flatMap(([a,b])=>[[[a,30]],[[a,6],[b,24]],[[b,12],['T',18]]]);
 // 与前次的预测式逐行对读。只将土合类，不用附表改写预测。
 const prediction=months.map(m=>{
  const i=Math.floor(m/3),[a,b]=quarters[i],u=quarters[(i+1)%4][0],p=quarters[(i+3)%4][0];
  return ['T'+u+a,a+b,b+p+'T'][m%3]
 });
 eq(term.map(order),prediction);
 const change=months.filter(m=>prediction[m]!==order(xu[m]));
 eq(change,[2,4,5,8,11]);eq(months.filter(m=>same(lens(term[m]),lens(xu[m]))),[]);
 const end=[2,5,8,11];
 eq(end.map(i=>order(xu[i])[1]),P.渊海季月邻干);
 eq(end.map(i=>K.月份清单[i].includes(order(xu[i])[1])),[true,true,true,true]);
 const sig=m=>m.map(row=>bag(order(row))),hidden=K.月份清单.map(r=>bag([...r].map(norm)));
 const restore=m=>m.map((r,i)=>{
   // 同一支同类多次出现时，只保留最后一干。此处保留土类，不替戊己作选择。
   const t=order(r);
   return bag([...t].filter((c,j)=>[...t.slice(j+1)].every(v=>kind(c)!==kind(v))))
 });
 const residual=m=>months.filter(i=>restore(m)[i]!==hidden[i]);
 const residuals=[term,xu].map(residual);
 eq(residuals,[[2,4,5,8,9,11],[9]]);
 eq(restore(xu).map((s,i)=>i===9?s.replace('T',''):s),hidden);
 const cmp={预测:prediction,首段:sig(term),附表:sig(xu),后列:sig(post),藏干:hidden,同序:12-change.length,同日数组:0,首段留末:restore(term),附表留末:restore(xu),留末未合:residuals};
 // 对“再考玉井”后列不假定先后。四个季末月按相同的顺序约束逐步筛选。
 eq(lengths(post),[30,30,30,30,30,30,30,32,30,30,26,30]);
 const postOptions=end.map((i,q)=>{
  const all=perm(post[i]),earth=all.filter(r=>norm(r[2][0])==='T'&&r[2][1]===18);
  const ahead=earth.filter(r=>r[0][0]===quarters[q][1]);
  eq(ahead.length,1);eq(order(ahead[0]),order(xu[i]));
  return [all.length,earth.length,ahead.length,order(ahead[0]),lens(ahead[0])]
 });
 const posts={各月:lengths(post),逐月合:sum(lengths(post)),总说:8*35+2*50,文称:360,季月选项:postOptions,四月合计:range(3).map(j=>postOptions.reduce((z,a)=>z*a[j],1))};
 eq([posts.逐月合,posts.总说,posts.四月合计],[358,380,[1296,16,1]]);
 const tables=[term,xu,season],grid=tables.map(expand);
 tables.forEach(m=>eq(lengths(m),months.map(()=>30)));
 for(let m of tables)for(let j of end){
  eq(cum(lens(m[j])).at(-2),12);eq(norm(m[j].at(-1)[0]),'T');eq(m[j].at(-1)[1],18)
 }
 const unique=a=>new Set(a).size;
 function compare(f){
  const data=grid.map(g=>g.map(f)),u=days.map(i=>unique(data.map(g=>g[i])));
  return {一二三种答案:[1,2,3].map(k=>count(u,x=>x===k)),两两同日:[[0,1],[0,2],[1,2]].map(([a,b])=>count(days,i=>data[a][i]===data[b][i])),三异:days.filter(i=>u[i]===3).map(i=>[Math.floor(i/30)+1,i%30+1])}
 }
 const compareDay={留阴阳:compare(s=>s),并五行:compare(kind)};
 eq(compareDay.留阴阳.一二三种答案,[262,75,23]);eq(compareDay.并五行.一二三种答案,[278,71,11]);
 const runs=months.map(m=>{
  let o=[];
  for(let d=1;d<=30;d++){
   const a=grid.map(g=>g[m*30+d-1]).join('');
   if(o.length&&o.at(-1)[2]===a)o.at(-1)[1]=d;else o.push([d,d,a])
  }
  return o
 });
 // 取原文两例。第六日及满六天两读并试，十五日后只测日序16至30。
 const witness=[5,6,15,29].map(i=>grid.map(g=>g[i]).join(''));
 eq(witness,['CTA','CTA','AAA','AAA']);eq(P.两造.map(t=>norm(t.at(-1))),['T','A']);
 eq(range(15).every(i=>grid.every(g=>g[15+i]==='A')),true);
 const study={...compareDay,分月:runs,寅月实录对照:witness};
 // 每季的前72天按本季、土、下一季、上一季分组，末18天另记。
 const qtype=[0,1,3,4],budget=g=>range(5).map(c=>count(g,s=>kind(s)===c));
 function ledger(g){
   const coords=days.map(i=>{
    const q=Math.floor(i/90),own=qtype[q],val=kind(g[i]);
    const tag=i%90>=72?4:[own,2,qtype[(q+1)%4],qtype[(q+3)%4]].indexOf(val);
    if(tag===4)eq(val,2);if(tag<0)throw Error('unknown role');
    return [q,own,val,tag]
   });
   const byQ=range(4).map(q=>range(5).map(t=>count(coords,a=>a[0]===q&&a[3]===t)));
   const tests=range(8).map(mask=>{
    const sums=range(5).map(()=>0);
    for(let [q,own,v,t] of coords)sums[t>0&&t<4&&(mask&(1<<(t-1)))?own:v]++;
    return sums
   });
   eq(tests[0],budget(g));
   return {逐季:byQ,原合:tests[0],按位改记:tests,均分可行:range(8).filter(i=>tests[i].every(t=>t===72))}
 }
 const books=grid.map(ledger);
 eq(books.map(t=>t.原合),[[67,65,94,67,67],[63,56,110,68,63],[72,72,72,72,72]]);
 eq(books.slice(0,2).map(t=>t.均分可行),[[1,3,5,7],[3,7]]);
 eq(books[1].按位改记[1],[70,70,72,78,70]);
 // 名义30日对应的实际时距。统一香港标准时间，以秒数为共同精度。
 const times=P.香港时刻.map(t=>Date.parse(t+':00+08:00')/1000);
 const local=t=>new Date((t+28800)*1000).toISOString().slice(0,19).replace('T',' ');
 const D=86400,span=months.map(i=>times[i+1]-times[i]),gaps=span.map(t=>(t-30*D)/60);
 eq(gaps,[-363,281,1029,1679,2049,2026,1618,948,203,-419,-763,-744]);
 // 固定前十二日，比例取12/30，固定在下一个节之前十八日。另列季首加七十二日供核。
 const align=end.map(i=>{
  const starts=[times[i]+12*D,times[i]+span[i]*12/30,times[i+1]-18*D,times[i-2]+72*D];
  eq(starts[2]-starts[0],gaps[i]*60);
  return {支:P.地支[i],秒差:starts.map(v=>v-starts[0]),时刻:starts.map(local)}
 });
 const clocks={月差分钟:gaps,起讫分钟:sum(span)/60,短月:count(gaps,t=>t<0),长月:count(gaps,t=>t>0),正差:sum(gaps.filter(v=>v>0)),负差:sum(gaps.filter(v=>v<0)),季末:align};
 eq(clocks.起讫分钟,365*1440+344);eq(align[0].时刻.slice(0,3),['2026-04-17 02:40:00','2026-04-17 09:31:36','2026-04-17 19:49:00']);
 // 每个季末有四个不同的起点。取三个相邻开区间，检查是否进入末18日。
 const bits=(arr,t)=>arr.map(r=>Number(t>=r)).join('');
 const windows=align.flatMap(a=>{
  const sorted=a.秒差.slice().sort((u,v)=>u-v);eq(unique(sorted),4);
  return range(3).map(j=>bits(a.秒差,(sorted[j]+sorted[j+1])/2))
 });
 const fixed=[0,0,0,0],total=[0,0,0,0];
 for(let subset=1;subset<1<<windows.length;subset++){
  const chosen=windows.filter((_,i)=>subset>>i&1);
  if(chosen.length>3)continue;
  total[chosen.length]++;
  if(unique(range(4).map(i=>chosen.map(b=>b[i]).join('')))===4)fixed[chosen.length]++
 }
 eq(total,[0,12,66,220]);eq(fixed,[0,0,0,76]);
 // 适应式读例，先取春季一次，再按答复择夏季中一个时点。测试时刻不是历史事件。
 const queries=[[0,'2026-04-17T07:00'],[1,'2026-07-18T12:00'],[1,'2026-07-20T08:00']];
 const obs=queries.map(([i,t])=>bits(align[i].秒差,Date.parse(t+'+08:00')/1000-times[end[i]]-12*D));
 eq(obs,['1001','0001','1101']);
 const adaptive=range(4).map(i=>obs[0][i]+obs[obs[0][i]==='1'?1:2][i]);
 eq(adaptive,['10','01','00','11']);
 clocks.区间辨识={各窗口:windows,预选总数:total,可分:fixed,例时:queries,读数:obs,分支答案:adaptive};
 // 月界期按月长分配的条件例。原例只有名义日，取合成月长29、30、31日。
 const month60=K.专题24.原例.月时段.map(([,n,f])=>n*60+f);
 eq(sum(month60),1800);
 const mTest=[29,30,31].map(d=>{
   const t=month60.map(n=>n*d*D/1800);eq(sum(t),d*D);return [d,t[0],sum(t)]
 });
 const [base,div,corr,one,two,target]=P.土星换算;
 const unit=t=>[Math.floor(t/3600),Math.floor(t%3600/60),t%60];
 const first=Math.floor(base*3600/div),double=2*first,bump=Math.floor(base/corr);
 eq(unit(first),one);eq(unit(double),two);eq(unit(base*3600+double+bump),target);
 const unrounded=base*3600+2*base*3600/div+base/corr;
 const indian={月例:month60,试月长秒:mTest,先取整:unit(base*3600+double+bump),末尾截取:unit(Math.floor(unrounded)),末尾四舍五入:unit(Math.round(unrounded))};
 eq(indian.末尾截取,[85,13,37]);
 const g=P.多罗例,val=([a,b])=>a*60+b,diff=a=>(val(a)-val(g.起值)+360*60)%(360*60);
 const greek={差分:g.目标.map(diff),异值差分:diff(g.异值)};
 const minuteFrac=([a,...rest])=>a*60+sum(range(rest.length/2).map(j=>rest[2*j]*60/rest[2*j+1]));
 eq(greek.差分,g.原分数.map(minuteFrac));eq(greek.差分,[258,1602,1791,2574]);eq(greek.异值差分,1782);
 return {季序:cmp,后列:posts,辨日:study,记日:books,节气:clocks,年占:indian,上升:greek}
}
module.exports=audit37;
if(require.main===module)console.log(JSON.stringify(audit37(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
