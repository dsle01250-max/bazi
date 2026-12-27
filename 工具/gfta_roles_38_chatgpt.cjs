'use strict';
// 专题 38。先抄原判，再检查字段之间能否替代。空值不表示明弃。
function audit38(db,A){
 const K=db.核对资料,P=K.专题38,Q=K.专题36,R=K.递推对读;
 const eq=(a,b)=>A.deepEqual(a,b),seq=n=>Array.from({length:n},(_,j)=>j);
 const g=Q.干,z=Q.支,el=c=>Math.floor(g.indexOf(c)/2),row=c=>g.indexOf(c)%5;
 const decode=c=>g[c.charCodeAt(0)-65],hid=b=>[...K.月份清单[(z.indexOf(b)+10)%12]].map(decode).join('');
 const cycle=Q.甲子表.join('').match(/../gu),month=(a,b)=>decode(R.年起月[row(a)][(z.indexOf(b)+10)%12]),hour=(a,b)=>decode(R.日起时[row(a)][z.indexOf(b)]);
 const count=(a,f)=>a.filter(f).length,loc=(s,v,kind=false,day=true)=>v==null?null:seq(4).filter(j=>(day||j!==2)&&(kind?el(s[j])===el(v):s[j]===v)).map(j=>'年月日时'[j]).join('');
 eq(new Set(cycle).size,60);eq(cycle,seq(60).map(i=>g[i%10]+z[i%12]));
 const cases=P.例.map(([篇,raw,进度,令,取,作用,根助,界限,号],i)=>{
  const 柱=raw.match(/../gu),干=柱.map(t=>t[0]).join(''),支=柱.map(t=>t[1]).join(''),藏=[...支].map(hid);
  eq(柱.every(t=>cycle.includes(t)),true);eq(month(干[0],支[1]),干[1]);eq(hour(干[2],支[3]),干[3]);
  if(i<2)eq([...柱,i===0?6:15,令],K.专题37.两造[i].map((a,u)=>u===5?decode(a):a));
  const 月藏=藏[1],月见=[...月藏].filter(t=>loc(干,t,false,false)).join('');
  const at=(v,kind=false)=>v==null?null:seq(4).filter(j=>[...藏[j]].some(c=>kind?el(v)===el(c):v===c)).map(j=>支[j]).join('');
  return {篇,柱,进度,令,取,作用,根助,界限,号,干,支,藏,月藏,月见,令位:loc(干,令),令类:loc(干,令,true),取位:loc(干,取),取类:loc(干,取,true),藏取:at(取),藏类:at(取,true),取在月:取==null?null:月藏.includes(取)}
 });
 eq(cases.length,12);eq(cases.slice(0,6).map(t=>t.令位),['日','年','','','',null]);
 eq(cases.slice(2,4).map(t=>[t.月见,t.取位,t.藏取,t.藏类]),[['戊','时','','酉戌'],['戊','年','','戌丑']]);
 eq(cases[5].取类,'时');eq(cases[5].取位,'');eq(cases[6].月藏.includes('己'),true);
 eq(cases[7].取位,'月时');eq(cases[8].干,cases[9].干);eq(cases[8].月见,cases[9].月见);
 const pick=cases.filter(t=>t.取!=null),both=pick.filter(t=>t.令!=null);
 const tests={明取:pick.length,令取皆明:both.length,令取相同:count(both,t=>t.令===t.取),取在月:count(pick,t=>t.取在月),取见干:count(pick,t=>!!t.取位),月见含取:count(pick,t=>t.月见.includes(t.取)),月见独取:count(pick,t=>t.月见===t.取),令见取异:count(both,t=>t.令!==t.取&&t.令位),按位置:pick.map(t=>[cases.indexOf(t)+1,t.取在月,+!!t.取位,t.月见])};
 const grid=[[0,0],[0,0]];
 for(const t of pick)grid[+t.取在月][+!!t.取位]++;
 eq(grid,[[0,3],[2,2]]);eq([tests.明取,tests.令取皆明,tests.令取相同,tests.令见取异,tests.月见含取,tests.月见独取],[7,4,2,0,2,0]);
 eq(cases.slice(2,5).map(t=>[t.月见,t.取]),[['戊','庚'],['戊','庚'],['戊','丙']]);
 // 固定寅月、外给甲令。生成符合两种起干表的符号组合，不对日期或出现概率作估计。
 const scan={总数:0,同干:0,同类:0,仅同类:0,仅日甲:0,按支复原差:0,戊寅水日:0,合例形:0,年庚:0,时庚:0,年时双庚:0,四支无庚:0,仅乙:0};
 let seen=0;
 for(const y of cycle)for(const d of cycle)for(const b of z){
  const m=month(y[0],'寅'),h=hour(d[0],b),s=y[0]+m+h,bs=y[1]+'寅'+b;
  const exact=s.includes('甲'),group=exact||s.includes('乙');
  scan.总数++;scan.同干+=Number(exact);scan.同类+=Number(group);scan.仅同类+=Number(!exact&&group);scan.仅日甲+=Number(!exact&&d[0]==='甲');
  const restore=[...s].map((a,i)=>g[2*el(a)+z.indexOf(bs[i])%2]).join('');
  scan.按支复原差+=Number(s!==restore);
  if(m!=='戊'||!'壬癸'.includes(d[0]))continue;
  scan.戊寅水日++;
  const branches=y[1]+'寅'+d[1]+b;
  if(exact||!s.includes('庚')||!/[辰戌丑未]/u.test(branches))continue;
  scan.合例形++;scan.年庚+=Number(y[0]==='庚');scan.时庚+=Number(h==='庚');scan.年时双庚+=Number(y[0]==='庚'&&h==='庚');
  scan.四支无庚+=Number(![...branches].map(hid).join('').includes('庚'));scan.仅乙+=Number(group);
  if(P.例.slice(2,4).some(r=>r[1]===y+m+'寅'+d+h+b))seen++;
 }
 eq(seen,2);eq(scan.年庚+scan.时庚-scan.年时双庚,scan.合例形);
 eq([scan.总数,scan.同干,scan.同类,scan.仅同类,scan.仅日甲,scan.按支复原差],[43200,15984,22464,6480,2520,0]);
 eq([scan.戊寅水日,scan.合例形,scan.年庚,scan.时庚,scan.年时双庚,scan.四支无庚,scan.仅乙],[1728,628,552,152,76,392,116]);
 // 推进试验。只借用 T19 的一套界表。相遇清单人为指定，不从实际天象反算。
 const astro=P.推运度.map(deg=>{
  const table=K.T19[7+Math.floor(deg/30)];let end=0;
  const 主界=table.find(([,w])=>(end+=w)>deg%30)[0];
  const [上遇,相遇者]=P.相遇试设.filter(([u])=>u<=deg).slice(-1)[0];
  return {度:deg,主界,上遇,相遇者,人数:new Set([主界,相遇者]).size}
 });
 eq(astro.map(a=>[a.主界,a.相遇者]),[[3,4],[2,4],[2,4],[2,5],[3,5],[3,3]]);
 // 两段引文分别运行，已经给定初选为月。未完成阶段不擅自套用完成条。
 const M=P.月主试设,annual=[];
 for(const tr of [false,true])for(const r of [0,1,2])for(const self of [false,true]){
  const host=self?M.原任:M.他区主,first=r===0?M.对方:r===1?host:null,second=tr?M.原任:r===1?host:M.对方;
  annual.push({三分主:tr,关系:M.关系[r],居本区:self,甲读:first,乙读:second,甲借评法:r===1&&self,明分:first!==null&&first!==second})
 }
 eq([annual.length,count(annual,t=>t.明分),count(annual,t=>t.甲读===null)],[12,3,4]);
 // 《魏书》卷一〇七下。冬至给到小余，按微分归一，始终用整数运算。
 const T=P.土王,[B,H,J]=T.进位,U=H*J,D=B*U,pack=([d,b,h,j])=>((d*B+b)*H+h)*J+j;
 const [q,a,w,season]=[T.次气,T.倒减,T.冬加,T.次季].map(pack);
 eq([D,q,a,w,season],[2023200,30790085,36948092,55422153,184740510]);
 eq(season,6*q);eq(5*w,9*q);eq(3*q-a-w,10);eq(24*q-20*a,200);
 eq(24*q,(360*B+T.余数)*U);
 const remainders=seq(B).map(j=>j*T.余数%B);
 eq(new Set(remainders).size,B);
 const clocks=T.四立.map((名,k)=>{
  const anchor=(3+6*k)*q,back=anchor-a,forward=w+season*k,cut=Math.floor(anchor/U)*U-a;
  const row={名,前余:back%U,后余:forward%U,全差:back-forward,去小分差:cut-forward,换日:0,截后换日:0,整十八换日:0,例:[]};
  for(const [j,b] of remainders.entries()){
   const day=t=>Math.floor((b*U+t)/D);
   row.换日+=Number(day(back)!==day(forward));row.整十八换日+=Number(day(anchor-18*D)!==day(forward));
   if(day(cut)!==day(forward)){
    row.截后换日++;
    row.例.push({冬至小余:b,入纪年序:j+1,顺加日偏移:day(forward),截后日偏移:day(cut),顺加日内:(b*U+forward)%D,保留日内:(b*U+back)%D,截后日内:(b*U+cut)%D})
   }
  }
  return row
 });
 eq(clocks.map(t=>[t.全差,t.换日,t.去小分差,t.截后换日]),[[10,0,-5,0],[10,0,-35,0],[10,0,-65,0],[10,0,-95,1]]);
 eq(clocks[3].例[0].冬至小余,11356);eq(clocks[3].例[0].入纪年序,16229);
 eq(clocks.map(t=>t.整十八换日),[4421,4421,4421,4420]);
 // 候用三进一，卦用五进一。比较时整体再乘三。同卷未直言土王取三卦长。
 const gua=pack(T.次卦),[dd,bb,hh,mm]=T.次候,hou3=pack([dd,bb,hh,0])*T.候进位+J*mm;
 eq(T.候进位,3);eq([gua,hou3],[12316034,30790085]);eq(hou3,q);
 eq(5*gua,2*q);eq(15*gua,season);eq(3*gua-a,10);eq(2*w,9*gua);
 const months=T.月列.map(t=>t.split(' ')),names=months.flat();
 eq(months.every(u=>u.length===5),true);eq(new Set([...names,...T.四正]).size,64);
 const first=names.indexOf('中孚'),rotate=(a,k)=>a.map((v,j)=>a[(j+k)%a.length]),run=rotate(names,first);
 eq(first,3);eq(run.slice(0,6),['中孚','復','屯','謙','睽','升']);
 const offices=run.map((v,i)=>i%5),planet=K.T19.flatMap(u=>u.map(([id])=>id)),element=cycle.map(v=>el(v[0]));
 function profile(a){
  const lag=n=>count(seq(60),i=>a[i]===a[(i+n)%60]);
  eq(a.length,60);eq([...new Set(a)].map(t=>count(a,u=>u===t)),[12,12,12,12,12]);
  return {五步相同:lag(5),最短复现:seq(60).map(i=>1+i).find(i=>lag(i)===60),相邻相同:lag(1)}
 }
 const profiles=[offices,planet,element].map(profile);
 eq(profiles.map(v=>v.最短复现),[5,60,10]);
 const order={一卦:gua,一候三倍:hou3,月首至末:rotate(T.五职,2),四正同起试推:[0,15,30,45].map(j=>run[j]),序列:profiles};
 return {卦候:order,土王:{日:D,一步:q,倒减:a,顺加:w,一季:season,时点:clocks},原例:cases,检验:tests,交表:grid,枚举:scan,推进:astro,年主:annual}
}
module.exports=audit38;
if(require.main===module)console.log(JSON.stringify(audit38(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
