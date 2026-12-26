'use strict';
// 只复原文献表项与条件试验。原始记载、据表复算及另设输入分开保存。
function audit34(db,A){
 const K=db.核对资料,X=K.专题34,raw=X.原盘497,seq=X.七序,sign=K.十二落区主管,T=K.T19;
 const range=(n,f)=>Array.from({length:n},(_,i)=>f(i)),mod=(x,n)=>(x%n+n)%n;
 function cycle(z,first,offset){return z[mod(z.indexOf(first)+offset,z.length)]}
 function degree(z,s,d){return cycle(z,sign[s-1],d-1)}
 function term(s,d){
   A(d>0&&d<=30);for(let [n,w]of T[s-1]){if(d<=w)return n;d-=w}throw Error(s+' '+d)
 }
 const face=(s,d)=>cycle(seq,1,3*(s-1)+Math.floor((d-1)/10));
 const inp=raw.map(([obj,s,u,m,g,t,f,k,h])=>[s,u,m,g,t,f,k,h]);
 const check=inp.map(([s,u,m,g,t,f,k,h])=>{
  let d=u+(m>0),m0=degree(seq,s,u),v=degree(seq,s,d);
  A.equal(v,k);A.equal(face(s,d),f);A.equal(term(s,u),g);
  return [d,v,m0,term(s,d),term(s,u),face(s,d),g===term(s,d)]
 });
 A.deepEqual(check.flatMap((x,i)=>x[6]?[]:[i]),[9]);
 A.equal(degree(seq,7,6),1);A.equal(degree(seq,7,7),6);
 // 每座第一度取座主，循环方向自由，固定首元素消除旋转重复。k=0 总进一度，60 总舍分。
 function perms(t){return !t.length?[[]]:t.flatMap((u,i)=>perms(t.filter((_,j)=>i!==j)).map(a=>[u,...a]))}
 let all=perms([1,3,4,5,6,7]).map(t=>[2,...t]),perfect=[],loo=Array(12).fill(0),ok=[],base=[],masks=[];
 let sweep=range(61,k=>{
  let best=0,winner=0,correct=0;
  for(let z of all){
   let mask=0,matches=0;
   for(let [i,[s,u,m,,, ,v]] of inp.entries()){
    if(degree(z,s,u+Number(m>=k))===v)matches++;else mask|=1<<i;
   }
   if(matches>best){best=matches;winner=0}if(matches===best)winner++;
   if(!mask)perfect.push([k,z]);
   if(z.join()===seq.join())correct=matches;
   if(k===1){masks.push(mask);if(!mask)ok.push(z);for(let i=0;i<12;i++)if(!(mask&~(1<<i)))loo[i]++}
  }
  return [k,correct,best,winner]
 });
 A.deepEqual(ok,[seq]);A(loo.every(x=>x===1));A.equal(all.length,720);
 // 哪些样本最少足以辨出此循环？只在已给座主、余分进一条件下问。
 let least=13,subsets=[];
 for(let bits=1;bits<4096;bits++){
  let ix=range(12,i=>i).filter(i=>bits&(1<<i));if(ix.length>least)continue;
  let score=0;for(let mask of masks)if(!(mask&bits)&&++score>1)break;
  if(score===1){if(ix.length<least)subsets=[];least=ix.length;subsets.push(ix)}
 }
 const global=seq.map(st=>inp.filter(([s,u,m,,,,v])=>cycle(seq,st,(s-1)*30+u+(m>0)-1)===v).length);
 // 再放开七曜排列和全周首项。首项不同即为不同设置。
 const free=perms(seq);
 const flatSweep=range(61,k=>{
  let best=0,count=0;
  for(let z of free){
   let hits=inp.filter(([s,u,m,,,,v])=>z[mod((s-1)*30+u+Number(m>=k)-1,7)]===v).length;
   if(hits>best){best=hits;count=0}
   if(hits===best)count++
  }
  return [k,best,count]
 });
 A.equal(flatSweep[1][1],10);A.deepEqual(perfect.map(v=>v[0]),[1,2,3,4,5,6,7]);A.equal(least,4);A.equal(subsets.length,40);
 const bridges=sign.map((a,i)=>[cycle(seq,a,30),sign[(i+1)%12]]);A.equal(bridges.filter(([a,b])=>a===b).length,2);
 // 319 年另件。用胜点逆推，不从单度主倒填木星经度。
 const mins=([s,u,m])=>(s-1)*1800+u*60+m;
 const [hor,lot,win]=X.胜点反查.map(mins),jup=mod(hor+lot-win,21600);
 A.equal(jup,mins([6,3,40]));
 const berlin=X.柏林.map(([n,s,u,m,v],i)=>[degree(seq,s,u+(m>0)),degree(seq,s,i?u+(m>0):Math.ceil(jup%1800/60)),v]);
 A.deepEqual(berlin.flatMap(([o,r,v],i)=>o===v?[]:[i]),[0,3]);A.deepEqual(berlin.flatMap(([o,r,v],i)=>r===v?[]:[i]),[3]);
 // 七项为 Jones 与 Steele 文中用来说明歧义的定向选例。缺位逐个补作条件枚举。
 let hist=Array(8).fill(0),minErr=7,maxErr=0,partners=0,termsTable=[];
 for(let s=30;s<=39;s++)for(let c=0;c<60;c++){
  let nums=X.界旁.map(([n,y,u,l,h,g],i)=>[y,u,i===0?s:i===2?c:l,g]);
  let scores=range(61,k=>nums.filter(([y,u,m,g])=>term(y,u+Number(m>=k))!==g).length);
  let err=Math.min(...scores);minErr=Math.min(err,minErr);maxErr=Math.max(err,maxErr);
  hist[err]++;partners++;if(!termsTable.length)termsTable=scores;
 }
 A.equal(partners,600);A.equal(minErr,2);A.equal(maxErr,2);
 const around=X.界旁.map(([n,y,u,l,h,g])=>[term(y,u),term(y,u+1),g]);
 // 497 年同图 12 点。线以三分之一角分为整数单位，画作首界和画作中央分别试读。
 const given=X.图线.map(mins),origin=given[0],N=21600*3,q=mod(given[3]-origin,21600);
 let anchors=[0,q,10800,10800+q,21600],a=range(12,i=>{let j=Math.floor(i/3);return 3*anchors[j]+i%3*(anchors[j+1]-anchors[j])});
 A.deepEqual(a.map(x=>mod(origin+Math.round(x/3),21600)),given);
 const b=a.map((v,i)=>(v+(i?a[i-1]:a[11]-N))/2);
 const loc=(y,t)=>{let z=mod(t-y[0],N)+y[0],i=11;while(i&&z<y[i])i--;return z===y[i]?0:i+1};
 const diagram=raw.filter(p=>p[8]).map(p=>p.slice(0,4).concat(p[8])).concat(X.另两点).map(([n,s,u,m,h])=>{
  let t=3*(mins([s,u,m])-origin),x=loc(a,t),y=loc(b,t);A.equal(h,x);return [n,h,x,y]
 });
 // 同一对角点试入1.9。仅为辨别参照点作何用。每个界点的值取两侧公式的极限。
 A.equal(diagram.filter(r=>r[1]===r[3]).length,7);
 const hr=(i,x)=>{let L=b[i],C=a[i],R=i===11?b[0]+N:b[i+1];A(L<=x&&x<=R);return x<=C?20*(x-L)/(C-L):20*(R-x)/(R-C)};
 for(let i=0;i<12;i++){A.equal(hr(i,a[i]),20);A.equal(hr(i,b[i]),0);A.equal(hr(i,i===11?b[0]+N:b[i+1]),0)}
 let sample=[-1,0,1].map(offset=>[offset,loc(a,a[9]+offset/20),loc(b,a[9]+offset/20),hr(9,a[9]+offset/20)]);
 let side=[-1,0,1].map(x=>[x,loc(b,b[9]+x/20),hr(x<0?8:9,b[9]+x/20)]);
 // 比较同一座度换读，界主与首段分列。长度单位为各行的六十分之一。
 const tables=K.专题24.表格;
 const parse=s=>s.split(' ').map(x=>x.split('/').map(Number));
 function rot(row,i,delta){let [n,w]=row[i];return [[n,w-delta],...row.slice(i+1),...row.slice(0,i),[n,delta]]}
 const clean=arr=>arr.filter(x=>x[1]>0);
 let cuts=0,seams=0,allTime=[],different=0;
 for(let [key,factor]of [['梵年',12],['梵月',1],['梵日',2]])for(let [i,line] of tables[key].entries()){
  let row=parse(line).map(([n,w])=>[n,w*60]);A.equal(row.reduce((v,r)=>v+r[1],0),1800*factor);
  for(let j=0;j<5;j++){
   let left=rot(row,j,row[j][1]),right=rot(row,(j+1)%5,0);
   A.deepEqual(clean(left),clean(right));A.equal(clean(left).length,5);if(j===4){seams++;if(row[0][0]!==parse(tables[key][(i+1)%12])[0][0])different++}else cuts++;
  }
  if(key==='梵日'&&i===7)for(let z of [1139,1140,1141,1162,1800]){
   let acc=0,j=0;while(j<4&&acc+row[j][1]<=2*z){acc+=row[j][1];j++}
   const v=clean(rot(row,j,2*z-acc));A.equal(v.reduce((s,[n,w])=>s+w,0),3600);allTime.push([z,v])
  }
 }
 A.deepEqual([cuts,seams,different],[144,36,33]);A.deepEqual(allTime[3][1],[[3,556],[2,720],[1,840],[5,480],[4,960],[3,44]]);
 // 日柱与起时所用日干分列。穷举日序换界。同柱乾坤分开验证。
 const G=K.专题33.干序,Z=K.专题33.支序,AB='ABCDEFGHIJ',Y=K.递推对读;
 const gj=(s,t,i)=>G[AB.indexOf(Y[s][G.indexOf(t)%5][i])];
 const hz=(s,i)=>gj('日起时',s,i)+Z[i],mz=(s,i)=>gj('年起月',s,i)+Z[(i+2)%12];
 const sixty=range(60,i=>G[i%10]+Z[i%12]);
 let seamless=range(60,i=>{
  let a=sixty[i][0],b=sixty[(i+1)%60][0];
  A.equal(G[(G.indexOf(hz(a,11)[0])+1)%10],hz(b,0)[0]);
  A.equal(G[(G.indexOf(mz(a,11)[0])+1)%10],mz(b,0)[0]);
  return [sixty[i],sixty[(i+1)%60],hz(a,11),hz(b,0),hz(a,0),mz(a,11),mz(b,0)]
 });
 A(seamless.every(r=>r[3]!==r[4]));
 let yz=X.夜子.map(([ix,sex,when,y,m,d,t,way,h,age,debt])=>{
  let order=sixty.indexOf(d),g=sixty[(order+Number(when.endsWith('夜子')))%60][0];
  let forward=G.indexOf(y[0])%2===Number(sex==='坤');
  A.equal(way,forward?'顺':'逆');A.equal(mz(y[0],m[1]==='丑'?11:0),m);A.equal(hz(g,Z.indexOf(t[1])),t);
  let interval=ix===1?29*24+9*2+1:ix===4?0:1;
  A.equal(h,interval);A.equal(h*5,age*360-debt);
  return [g,hz(d[0],Z.indexOf(t[1])),sixty[mod(sixty.indexOf(m)+(forward?1:-1),60)],h*5]
 });
 for(let [x,y,m]of X.交节)A.equal(mz(y[0],m[1]==='丑'?11:0),m);
 A.deepEqual(yz.map(r=>r[2]),['丁卯','乙丑','丙寅','乙丑']);
 let bucket=[0,0,0];for(let a=0;a<60;a++)for(let b=0;b<60;b++)bucket[1+Math.sign(a-b)]++;
 A.deepEqual(bucket,[1770,60,1770]);
 const jie=range(30,i=>{let acc=0;return K.分日表[0].find(([n,len])=>(acc+=len)>i)[0]});
 A.equal(jie[5],'C');A.equal(jie[15],'A');
 return {原盘分读:check,按阈值:sweep,全合:perfect,删一行:loo,最少样本:least,最少组合数:subsets.length,组合示例:subsets[0],全周枚举:flatSweep,连续七序:global,换座:bridges,复原木星:jup,柏林:berlin,七例:around,界主缺项试验:[partners,minErr,maxErr],图线三分角分:a,图内:diagram,按中央点:[sample,side],轮值:[cuts,seams,different],天蝎日表:allTime,日时接缝:seamless,四例:yz,同格:bucket,寅月:jie}
}
module.exports=audit34;
if(require.main===module)console.log(JSON.stringify(audit34(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
