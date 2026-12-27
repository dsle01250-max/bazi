'use strict';
// 专题 39。录文、位置查询和反事实分别保存。空值不作为无根。
function audit39(db,A){
 const K=db.核对资料,P=K.专题39,Q=K.专题36,R=K.递推对读,G=Q.干,Z=Q.支,lit='年月日时';
 const eq=(a,b)=>A.deepEqual(a,b),seq=n=>Array.from({length:n},(_,j)=>j),uniq=a=>[...new Set(a)],count=(s,f)=>s.filter(f).length;
 const dec=c=>G[c.charCodeAt(0)-65],root=b=>[...K.月份清单[(Z.indexOf(b)+10)%12]].map(dec).join(''),kind=c=>Math.floor(G.indexOf(c)/2);
 const all=Q.甲子表.join('').match(/../gu),ix=v=>G.indexOf(v)%5;
 const data=P.造.map(([篇,raw,labels,工作,条件,界限,号],i)=>{
  const 柱=raw.match(/../gu),干=柱.map(v=>v[0]).join(''),支=柱.map(v=>v[1]).join(''),藏=[...支].map(root);
  eq(柱.every(t=>all.includes(t)),true);eq(干[1],dec(R.年起月[ix(干[0])][(Z.indexOf(支[1])+10)%12]));eq(干[3],dec(R.日起时[ix(干[2])][Z.indexOf(支[3])]));
  const 冲=seq(4).flatMap(j=>seq(j).filter(k=>Math.abs(Z.indexOf(支[j])-Z.indexOf(支[k]))===6).map(k=>[k,j]));
  const 问=labels.map(([字,列,判,级])=>{
   const at=seq(4).filter(j=>干[j]===字);eq(at.map(j=>lit[j]).join(''),列);
   const 型=seq(2).map(m=>{
    const 位=seq(4).filter(j=>[...藏[j]].some(c=>m?kind(c)===kind(字):c===字));
    const 余位=位.filter(j=>!冲.some(pair=>pair.includes(j)));
    const offsets=ys=>uniq(ys.flatMap(y=>at.map(x=>y-x))).sort((a,b)=>a-b);
    return {位,余位,差:offsets(位),余差:offsets(余位)}
   });
   return {例:i+1,字,列,判,级,型}
  });
  return {篇,柱,干,支,藏,冲,问,工作,条件,界限,号}
 });
 eq(data.length,25);eq(data[0].柱.join(''),K.专题38.例[6][1]);
 eq(data.slice(14,16).map(t=>t.柱.join('')),K.专题38.例.slice(8,10).map(t=>t[1]));
 const rows=data.flatMap(t=>t.问).filter(t=>t.判!==null),narrow=rows.filter(t=>t.级==='明');
 const who=t=>t.例+t.字,mask=ns=>ns.reduce((a,b)=>a|(1<<(b+3)),0);
 const run=(rs,m,d,x)=>{
  const yes=t=>!!(mask(t.型[m][d?'余差':'差'])&x);
  const fp=rs.filter(t=>!t.判&&yes(t)).map(who),fn=rs.filter(t=>t.判&&!yes(t)).map(who);
  return {错:fp.length+fn.length,多报:fp,漏报:fn}
 };
 const check=rs=>{
  const examples=[[0,0,127],[1,0,127],[1,0,8],[1,0,28],[1,1,127]].map(t=>run(rs,...t));
  const fits=[0,1].flatMap(m=>[0,1].map(d=>{
   const options=seq(127).map(j=>run(rs,m,d,j+1)),lo=Math.min(...options.map(t=>t.错)),best=options.flatMap((t,i)=>t.错===lo?[i+1]:[]);
   return {同类:m,删冲:d,最少错:lo,最优数:best.length,全对数:count(options,t=>!t.错),最优集合:best}
  }));
  return {项:rs.length,明有:count(rs,t=>t.判===1),明无:count(rs,t=>t.判===0),例法:examples,遍历:fits}
 };
 const extended=rows.filter(t=>t.级==='续'),joint=rows.filter(t=>t.级!=='联');
 const judge=[check(narrow),check(rows.filter(t=>t.级!=='续')),check(extended),check(joint),check(rows)];
 const transferred=judge[0].遍历[2].最优集合.map(mask=>({mask,...run(extended,1,0,mask)}));
 eq([narrow.length,extended.length,rows.length],[10,9,23]);
 eq(judge[0].遍历[2].最优集合,[56,60,120,124]);
 eq(transferred.every(t=>t.多报.includes('17己')),true);
 eq(judge[3].遍历.every(t=>!t.全对数),true);
 eq(seq(8).filter(i=>P.造[24][1][i]!==P.造[16][1][i]),[6,7]);
 const changed=seq(8).filter(i=>P.造[7][1][i]!==P.造[8][1][i]);
 eq(changed,[1]);eq(data[7].问[0].型[0].位,[]);eq(data[8].问[0].型[0].位,[]);
 eq(data[7].问[0].型[1].位,[0,3]);eq(data[8].问[0].型[1].位,[3]);
 const stemPairs=P.墓余.flatMap(([s,b,c])=>[b,c].flatMap(x=>[...s].map(y=>[y,x,+root(x).includes(y),+([...root(x)].some(z=>kind(z)===kind(y)))])));
 eq([stemPairs.length,count(stemPairs,t=>t[2]),count(stemPairs,t=>t[3])],[16,8,16]);
 const name=k=>data[k-1].问[0].型[0].位;
 eq([name(1),name(3),name(4),name(5)],[[1],[],[1],[0]]);
 // 单根、双根和受助是不同问题。
 eq(P.逆行.length,7);
 eq(judge[3].例法.map(q=>[q.多报.length,q.漏报.length]),[[2,4],[2,0],[0,5],[0,1],[2,2]]);
 const positions=rows.map(t=>[who(t),t.判,t.型[0].差,t.型[1].差]);
 eq([11,17,18].map(i=>data[i-1].问[0].型[0].差),[[2],[2],[2]]);
 eq([11,17].map(i=>data[i-1].问[0].型[1].差),[[2],[2]]);
 eq(judge.map(t=>Math.min(...t.遍历.map(q=>q.最少错))),[0,3,0,1,3]);
 // 按魏书月列走。把稽览图两段原有次序分别转成月、日与节气坐标。
 const t=K.专题38.土王,names=t.月列.flatMap(s=>s.split(' ')),start=names.indexOf('中孚'),terms=P.节气.split(' '),given=P.卦表.split(' ');
 const comp=seq(60).map(i=>{
  const mo=(Math.floor(i/5)+10)%12+1,seat=i%5;
  const raw=P.稽览月[(mo-1)%2][seat].split(' ')[Math.floor((mo-1)/2)];
  return {月:mo,序:seat+1,魏:names[i],纬:raw,试读:P.对字[raw]||raw,职:t.五职[(i+2)%5]}
 });
 eq([count(comp,q=>q.魏===q.纬),count(comp,q=>q.魏===q.试读)],[56,60]);
 const chart=(h,dir)=>seq(24).map(j=>{
  const half=(h+dir*5*j+120)%120,ix=Math.floor(half/2);
  return [names[ix],half%2,ix]
 });
 const pairs=seq(120).flatMap(h=>[1,-1].map(dir=>{
  const z=chart(h,dir),total=count(seq(24),j=>z[j][0]===given[j]);
  return [h,dir,total]
 }));
 const exact=pairs.filter(t=>t[2]===24),z=chart(2*start,1);
 eq(exact,[[6,1,24]]);eq(pairs.filter(t=>t[0]===8&&t[1]===1)[0][2],0);
 const read=seq(24).map(j=>({节:terms[j],表:given[j],位:z[j][2],半:z[j][1],取后:names[(z[j][2]+z[j][1])%60],自复:names[(z[j][2]+1)%60]}));
 eq(count(read,u=>u.表===u.取后),12);eq(read.filter((_,i)=>!(i%6)).map(u=>u.表),['中孚','解','咸','賁']);
 // 360 是名义爻位数。以一爻为起点再查一轮，不把日数移入历法。
 const fine=seq(360).flatMap(h=>[1,-1].map(dir=>[h,dir,count(seq(24),j=>names[Math.floor(((h+j*dir*15+360)%360)/6)]===given[j])]));
 eq(fine.filter(t=>t[2]===24),[[18,1,24],[19,1,24],[20,1,24]]);
 const startChecks=fine.filter(u=>u[2]===24).map(([h])=>({起点:h,中孚爻:h%6+1,屯爻:(h+15)%6+1}));
 eq(startChecks.filter(t=>t.屯爻===4).map(t=>t.起点),[18]);
 const days=seq(30).map(i=>{
  const a=P.日列.findIndex(u=>u.includes(i+1)),r=P.日列[a].indexOf(i+1);
  eq([a,r],[i%5,Math.floor(i/5)]);
  return {日:i+1,轮:[a,r],连:[Math.floor(i/6),i%6],节起:[Math.floor((i+3)/6),(i+3)%6]}
 });
 const match=(s,k)=>count(days,t=>t.轮.slice(0,k).join()===t[s].slice(0,k).join());
 eq([match('连',1),match('连',2)],[10,2]);
 const counts={按卦:match('连',1),连同爻:match('连',2),从四爻按卦:match('节起',1),从四爻连爻:match('节起',2)};
 // 四立端点。以小余下的 120 微分为一格，保留四立小分与舍去它分开。
 const pack=([a,b,c,d])=>((a*16860+b)*24+c)*5+d,D=16860*120,Q0=pack(t.次气),B=pack(t.冬加),C=pack(t.次季),E=pack(t.倒减);
 eq(5*pack(t.次卦),2*Q0);
 const compare=t.四立.map((名,k)=>{
  const full=(3+6*k)*Q0,cut=Math.floor(full/120)*120,ref=B+k*C;
  const test=a=>seq(16860).filter(b=>Math.floor((b*120+a-E)/D)!==Math.floor((b*120+ref)/D));
  return {名,舍去:full-cut,原差:full-E-ref,截差:cut-E-ref,原异:test(full),截异:test(cut)}
 });
 eq(compare.map(q=>[q.舍去,q.原差,q.截差,q.原异.length,q.截异]),[[15,10,-5,0,[]],[45,10,-35,0,[]],[75,10,-65,0,[]],[105,10,-95,0,[11356]]]);
 eq([counts.从四爻按卦,counts.从四爻连爻],[5,1]);
 const calendar={小寒再分:startChecks,月列:comp,节位:read,半位全合:exact,爻位全合:fine.filter(t=>t[2]===24),日位:days,日数:counts,四立:compare};
 return {历:calendar,原例:data,根查:judge,异干:stemPairs,位置:positions,再试:transferred}
}
module.exports=audit39;
if(require.main===module)console.log(JSON.stringify(audit39(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
