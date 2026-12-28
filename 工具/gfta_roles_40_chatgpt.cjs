'use strict';
// 专题40。原例、跨表计算、试换与逆推各自返回，不用后续任职反填分数。
function audit40(db,A){
 const K=db.核对资料,P=K.专题40,C=K.专题31,D=K.专题21,G=K.专题34,Q=K.专题36,R=K.递推对读;
 const eq=(a,b)=>A.deepEqual(a,b),seq=n=>Array.from({length:n},(_,i)=>i),range=seq(7),ids=range.map(i=>i+1),sum=a=>a.reduce((x,y)=>x+y,0);
 const count=(a,f)=>a.filter(f).length,mod=(x,n)=>((x%n)+n)%n,one=(x,n)=>mod(x-1,n)+1,unq=a=>[...new Set(a)],owner=z=>K.十二落区主管[one(z,12)-1];
 const egypt=(z,d)=>{let x=0;return K.T19[z-1].find(([,len])=>d<(x+=len))[0]};
 const normal=(z,q)=>C.面序[(3*(z-1)+q)%7],trip=(z,q)=>owner(z+q*4),other=(z,q)=>owner(z-q),trans=(z,q)=>owner(z-[0,2,1][q]);
 const matrix=seq(36).map(i=>{
  const z=1+Math.floor(i/3),q=i%3,paul=+P.保罗[z-1][q],taj=+P.塔吉卡[z-1][q],arab=G.七序[(3*(z-1)+2+q)%7];
  const week=P.七日[mod(z-1+P.列加[q],7)],linear=P.七日[mod(2-2*i,7)];
  eq([arab,taj,week,linear,normal(z,q)],Array(5).fill(paul));
  return {座:z,段:q+1,七曜:paul,七日:week,本五九:trip(z,q),本十二十一:other(z,q),本十一十二:trans(z,q),段号:i}
 });
 const agree=['七曜','本五九','本十二十一','本十一十二'].map(k=>matrix.filter(t=>t[k]===t.七曜).map(t=>t.段号));
 const params=range.flatMap(a=>range.flatMap(b=>range.flatMap(c=>matrix.every(t=>P.七日[mod(a*(t.座-1)+b*(t.段-1)+c,7)]===t.七曜)?[[a,b,c]]:[])));
 eq(params,[[1,5,2]]);eq(agree.map(r=>r.length),[36,9,3,5]);
 eq(P.波菲利.map(t=>t[2]),matrix.slice(0,3).map(t=>t.七曜));
 const natal=G.原盘497.map(([人,z,d,m,埃,托,f,单],j)=>{
  let i=Math.floor(d/10);eq(normal(z,i),f);
  return {人,座:z,度:d,分:m,埃,托,面:f,单,段:i+1,段号:3*(z-1)+i,同主:埃===f,埃算:egypt(z,d+m/60),同人:j<7?['','火星','土星','木星','水星','金星','太阳','月亮'].indexOf(人)===f:null}
 });
 eq(natal.filter(t=>t.同人).map(t=>t.人),['月亮','金星']);
 const votes=(z,d,night)=>{
  let who=[owner(z),C.擢升[z-1],K.专题29.多式[(z-1)%4][night][0],egypt(z,d),normal(z,Math.floor(d/10))];
  const run=xs=>{let scores=ids.map(k=>sum(xs.map((v,i)=>who[i]===k?v:0))),best=Math.max(...scores);return {分:scores,首:ids.filter(k=>scores[k-1]===best)}};
  return {座:z,度:d,夜:night,名单:who,原:run(C.主权),去:run(C.主权.slice(0,4))}
 };
 const aries=votes(1,4.5,0);eq(aries.名单,C.白羊五);eq(aries.原.分,[6,0,2,0,0,7,0]);
 const sweep=seq(720).map(j=>votes(1+Math.floor(j/30)%12,j%30+0.5,Math.floor(j/360)));
 const scoreCases=sweep.map(t=>{let k=t.名单[4],a=t.原.首,b=t.去.首;
  return {兼界:k===t.名单[3],入首:a.includes(k),独:a.length===1&&a[0]===k,有变:a.join()!=b.join(),破同:b.length>1&&a.length===1,追平:b.length===1&&a.length>1}
 });
 const field=a=>Object.fromEntries(Object.keys(scoreCases[0]).map(k=>[k,count(a,t=>t[k])]));
 const scoreStats=[field(scoreCases),field(scoreCases.filter(t=>t.兼界))];eq(scoreStats[0].有变,79);
 // 水星例。六度异读只检验“水星界”，不补排其余四界。
 const virgo=seq(1800).map(m=>[m,egypt(6,m/60),normal(6,Math.floor(m/600)),owner(10+Math.floor(m/200))]);
 const limits=virgo[900],local=[360,420].map(end=>{
  const lens=seq(8).map(mask=>count(virgo,([m,h,f,n])=>(!(mask&1)||m<end)&&(!(mask&2)||f===4)&&(!(mask&4)||n===4)));
  return {水界上限:end,各交集:lens}
 });
 eq(limits,[900,5,5,5]);eq(local.map(o=>o.各交集[7]),[0,0]);
 const methods=[normal,trip,other,trans],annual=[D.一九五四,{...K.专题32.位置[1],...P.原例补位},D.一九五六];
 const classAt=(k,host,chart)=>{
  const n=one(chart[host][0]-chart[k][0]+1,12),g=k===host?0:1+P.序距.findIndex(a=>a.includes(n));
  eq(g===0,k===host);return [host,n,g,P.级分[g]]
 };
 const cases=annual.flatMap((chart,i)=>C.表列.map((k,j)=>{
  let [z,d,m,s]=chart[k],h=Math.floor(d/10),index=3*(z-1)+h,table=C.原表百分位[i],score=table[3][j]/100;
  let mt=methods.map(f=>classAt(k,f(z,h),chart)),[主,序距,级,复算]=mt[0],t=D.三年[i];
  eq(score,复算);eq(z,t.落区[k]);eq(sum(table.slice(0,5).map(r=>r[j])),table[5][j]);
  return {年:t.年,星:k,座:z,度:d,分:m,秒:s,段号:index,主,序距,级,原分:score,复算,四法:mt,合计:table[5][j]/100,去面:(table[5][j]-table[3][j])/100,提名:count(t.五项,u=>u===k),有照:t.有照.includes(k),表取:t.表选===k,文取:t.文用===k,可主:ids.filter(u=>classAt(k,u,chart)[3]===score)}
 }));
 const ranking=seq(3).map(i=>{
  let t=cases.slice(7*i,7*i+7),good=t.filter(r=>r.提名&&r.有照),first=(xs,f)=>xs.filter(z=>z[f]===Math.max(...xs.map(y=>y[f]))).map(z=>z.星);
  const best=first(good,'合计');eq(best,[D.三年[i].表选]);
  return {年:D.三年[i].年,单项:first(t,'原分'),入选:good.map(c=>c.星),表取:best,扣后:first(good,'去面'),文取:D.三年[i].文用}
 });
 const contrast=methods.map((f,j)=>({同主:count(cases,r=>r.四法[j][0]===r.主),同分:count(cases,r=>r.四法[j][3]===r.原分)}));
 // 逆推不读原面主，只读星位与分。固定白羊起点，假定顺排每七段七人各一次。
 const perms=[];function perm(a,b){if(!b.length)perms.push(a);else for(let k of b)perm(a.concat(k),b.filter(j=>j!==k))}
 perm([],ids);eq(perms.length,5040);
 const valid=(r,t)=>r.可主.includes(t[r.段号%7]),fits=xs=>perms.filter(t=>xs.every(r=>valid(r,t)));
 const fitCount=xs=>fits(xs).length,known=fits(cases),free=range.map(k=>ids.filter(t=>cases.filter(q=>q.段号%7===k).every(q=>q.可主.includes(t))));
 const base=matrix.map(x=>ids.filter(k=>cases.filter(r=>r.段号===x.段号).every(r=>r.可主.includes(k))));
 const leave=seq(3).map(i=>{let train=cases.filter(t=>t.年!==1954+i),test=cases.filter(t=>t.年===1954+i),methods=fits(train);
   return {年:1954+i,单年:fitCount(test),去一年:methods.length,留出全中:count(methods,t=>test.every(r=>valid(r,t))),逐项确定:count(test,r=>methods.every(t=>valid(r,t)))}
 });
 const any=domains=>domains.reduce((n,b)=>n*BigInt(b.length),1n).toString();
 const inverse={解数:known.length,示例:known.slice(0,8),按年:leave,单删:cases.map(q=>fitCount(cases.filter(r=>q!==r))),七格候选:free,允许重名:any(free),各段:base,三十六格独立:any(base),见段:count(base,a=>a.length<7),定段:count(base,a=>a.length===1),古例:fitCount(natal.map(u=>({段号:u.段号,可主:[u.面]})))};
 eq(known,[C.面序]);eq(inverse.允许重名,'6');
 // 不预给每座三段。测试每座一至三十等分，固定白羊零度，次序跨座继续。
 const byGrid=(r,n)=>(r.座-1)*n+Math.floor(((60*r.度+r.分)*60+(r.秒||0))*n/108000);
 const grids=seq(30).map(j=>{let n=j+1,u=cases.map(r=>({段号:byGrid(r,n),可主:r.可主})),v=natal.map(r=>({段号:byGrid(r,n),可主:[r.面]}));
  return [n,fitCount(u),fitCount(v),fitCount(u.concat(v))]
 });
 eq(grids.filter(t=>t[1]||t[2]),[[3,1,1,1]]);
 const holes=cases.map((r,i)=>{let alt=fits(cases.filter(q=>r!==q));return {年:r.年,星:r.星,缺项解:alt.length,可填:unq(alt.map(t=>classAt(r.星,t[r.段号%7],annual[r.年-1954])[3]))}}).filter(q=>q.缺项解>known.length);
 const terms=seq(9).map(i=>[i*200,(i+1)*200,one(10+i,12),owner(10+i)]);
 const switchWho=[5,4].map(person=>classAt(person,5,{4:[6],5:[6]}));
 const revisions=[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]].map(o=>{
  const data=cases.map(r=>({ ...r,可主:ids.filter(host=>{const g=classAt(r.星,host,annual[r.年-1954])[2];return P.级分[g===0?0:o[g-1]]===r.原分})}));
  return {序:o,全合:seq(30).map(i=>fitCount(data.map(r=>({段号:byGrid(r,i+1),可主:r.可主}))))}
 });
 // 按原文条件列出符号上可容纳的四柱。未核具体日期，也不推断原书采用的历元。
 const dec=c=>Q.干[c.charCodeAt(0)-65],ix=c=>Q.干.indexOf(c)%5,all=Q.甲子表.join('').match(/../gu);
 function generate(stem,month){
  const idx=mod(Q.支.indexOf(month)-2,12),hidden=[...K.月份清单[idx]].map(dec);
  return all.flatMap(y=>{
   const m=dec(R.年起月[ix(y[0])][idx])+month;
   return all.filter(t=>t[0]===stem).flatMap(day=>seq(12).map(h=>{
    const hour=dec(R.日起时[ix(stem)][h])+Q.支[h],visible=y[0]+m[0]+hour[0],b=y[1]+day[1]+hour[1];
    return {四柱:[y,m,day,hour].join(' '),可见:visible,月外支:b,同干:hidden.filter(u=>visible.includes(u)).join('')}
   }))
  })
 }
 const cache={},matches=P.辰例.map(([st,mo,g,b,job,note,no=''])=>{
  let key=st+mo,group=cache[key]??(cache[key]=generate(st,mo));eq(group.length,4320);
  return group.filter(r=>[...g].every(x=>r.可见.includes(x))&&[...b].every(x=>r.月外支.includes(x))&&[...no].every(x=>!r.可见.includes(x)))
 });
 const china=matches.map(ar=>({数量:ar.length,同干:unq(ar.map(z=>z.同干)),例:ar[0]?.四柱||null}));
 const trim=ar=>ar.map(z=>z.四柱.split(' ')),a=trim(matches[10]),b=trim(matches[16]);
 const pair=a.flatMap(left=>b.filter(right=>left[0]===right[0]&&left[1]===right[1]&&left[2][1]===right[2][1]&&left[3][0]===right[3][0]).map(right=>[left,right]));
 const compare={同年同月同日支同时干:pair.length,只换日干:count(pair,([a,b])=>a[3][1]===b[3][1]),对照:pair.slice(0,2)};
 const jr=cache['甲辰'],visible=seq(8).map(i=>{let t=[...'戊乙癸'].filter((x,j)=>i&(1<<j)).join('');return [t,count(jr,r=>r.同干.length===t.length&&[...t].every(k=>r.同干.includes(k)))]});
 const modes=[...'戊乙癸'].map(g=>[g,...seq(3).map(j=>count(jr,r=>r.可见[j]===g))]);
 eq(sum(visible.map(z=>z[1])),4320);eq(visible[7][1],0);eq(compare.只换日干,0);
 const subset=seq(16).map(mask=>{
  let need=[...'辛丁寅午'].filter((c,i)=>mask&(1<<i)).join(''),xs=cache['甲戌'].filter(v=>[...need].every(t=>(Q.干.includes(t)?v.可见:v.月外支).includes(t)));
  return [need,xs.length,xs[0]?.四柱||'']
 });
 const parity=[...Q.支].map((b,j)=>{
  let num=0,both=0,all3=0,counter=0,anyPair=0;
  for(let g of Q.干)for(let z of generate(g,b)){
   num++;let opp=unq([...z.可见].filter(k=>Q.干.indexOf(k)%2!==j%2)).length>=2;
   let branch=[4,8].every(k=>z.月外支.includes(Q.支[(k+j)%12]));
   let half=[4,8].some(k=>z.月外支.includes(Q.支[(k+j)%12]));
   if(opp)both++;if(branch)all3++;if(opp&&branch)counter++;if(opp&&half)anyPair++
  }
  return [b,num,both,all3,counter,anyPair]
 });
 eq(parity.map(t=>t[4]),Array(12).fill(0));eq(subset.filter(s=>!s[1]).map(t=>t[0]),['辛丁寅午']);
 eq(china.map(t=>t.数量),[1548,756,1080,270,22,72,180,42,24,144,216,0,576,61,282,24,324]);
 return {分段搜索:grids,换分:revisions,缺项:holes,九分:terms,同位试换:switchWho,戌月:subset,阴阳:parity,三十六面:matrix,同表:agree,列式:params,古盘:natal,财例:aries,昼夜统计:scoreStats,处女:limits,界限:local,三年:cases,排名:ranking,换法:contrast,反推:inverse,四柱:china,同干组合:visible,列位:modes,成对:compare}
}
module.exports=audit40;
if(require.main===module)console.log(JSON.stringify(audit40(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
