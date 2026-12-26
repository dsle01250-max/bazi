'use strict';
// 所录步骤与条件重算分开。序位从一计，表内起点包含当位，反推只计可见的字段。
function audit35(db,A){
 const K=db.核对资料,X=K.专题35,Q=K.专题34,M=K.专题25,D=K.专题26.附文,N=X.附文;
 const R=(n,f)=>Array.from({length:n},(_,i)=>f(i)),mod=(i,n)=>(i%n+n)%n;
 const rot=(z,i)=>z.slice(i).concat(z.slice(0,i)),at=(z,v)=>{A(z.includes(v));return rot(z,z.indexOf(v))};
 const sum=x=>x.reduce((a,b)=>a+b,0),diff=(a,b)=>a.filter((u,i)=>u!==b[i]).length;
 function perms(x){return !x.length?[[]]:x.flatMap((v,i)=>perms(x.filter((_,j)=>i!==j)).map(z=>[v,...z]))}
 const zone=Q.七序,sign=K.十二落区主管,rank=X.年数表,years=v=>1+rank.indexOf(v);
 const degree=(s,n)=>at(zone,sign[s-1])[(n-1)%7];
 const [s,d,fire,span]=X.月例;
 A.equal(degree(s,d),fire);A.equal(years(fire),span);
 const rings=first=>perms(rank.filter(v=>v!==first)).map(z=>[first,...z]);
 const trial=rings(fire),next=rank.filter(n=>n!==fire).map(n=>[n,trial.filter(a=>a[1]===n).length]);
 A.equal(trial.length,720);A(next.every(v=>v[1]===120));A(trial.every(z=>sum(z.map(years))===28));
 const at497=Q.原盘497.slice(0,7).map(([obj,s,u,m],i)=>[[6,7,2,3,1,5,4][i],1800*(s-1)+60*u+m]).sort((a,b)=>a[1]-b[1]);
 const moon=Q.原盘497[1],lord=degree(moon[1],moon[2]+Number(moon[3]>0));A.equal(lord,moon[7]);
 const order=at(at497.map(t=>t[0]),lord);
 function periods(z){let acc=0;return z.map(n=>[n,years(n),acc+=years(n)])}
 const paths=[order,at(zone,lord),at(rank,lord)].map(periods);
 A.deepEqual(order,[3,6,4,5,2,7,1]);A.deepEqual(paths.map(a=>a[1][0]),[6,1,2]);
 A(paths.every(a=>a.at(-1)[2]===28));
 // 附文7P的两个明示次序。年、月、日、小时分开。末一份归正在用尽的段。
 const len=v=>D.分配[D.月后.indexOf(v)],seq=N.所给顺序;
 A.equal(sum(seq.map(len)),129);A.deepEqual(at(D.月后,7),at(zone,7));A.notDeepEqual(seq,at(zone,6));
 function take(z,w){
   A(w>0);let count=Math.floor((w-1)/129),r=w-count*129,out=[];
   for(let k of z){let value=Math.min(r,len(k));out.push([k,value]);r-=value;if(!r)break}
   return [count,w-count*129,out,out.at(-1)[0],len(out.at(-1)[0])-out.at(-1)[1]]
 }
 const [year,month,day]=N.时点,months=year*12+month,major=Math.floor(months/129),rest=months%129;
 const ma=seq[major],mo=take(at(seq,ma),rest+1)[3],days=take(at(seq,mo),N.月内天数),dm=days[3],h=days[2].at(-1)[1]*24;
 const hours=take(at(seq,dm),h),full=take(at(seq,dm),24*len(dm));
 A.deepEqual([major,rest,day,h],[4,33,25,72]);A.deepEqual([ma,mo,dm,hours[3]],N.明列);
 A.deepEqual(hours[2].map(v=>v[1]),N.小时分配);
 A.deepEqual([days[0],days[1],days[4],full[0],full[1],full[2].at(-1)],[3,33,16,3,69,[4,10]]);
 const offsets=R(7,i=>{let n=N.月已过*30+N.余日+i,r=take(at(seq,mo),n);return [i,n,r[1],r[3],r[2].at(-1)[1]]});
 A.deepEqual(offsets.map(u=>u[3]),[2,2,2,6,6,6,6]);
 // 仅用第5段、所见的两个整月段及土星段内进度。屏蔽时层中间名次，二解由同一总长产生。
 const tries=rings(6),a1=tries.filter(t=>t[major]===ma);
 const a2=a1.filter(t=>{let a=at(t,ma);return sum(a.slice(0,a.indexOf(mo)).map(len))===rest-N.月已过});
 const a3=a2.filter(t=>take(at(t,mo),N.月内天数)[3]===dm);
 const a4=a3.filter(t=>take(at(t,dm),h)[3]===hours[3]);
 const trace=a4.map(t=>R(h,i=>take(t,i+1)[3]));
 const probes=R(h,i=>i+1).filter(i=>trace[0][i-1]!==trace[1][i-1]);
 const a5=a4.filter(t=>take(t,probes[0])[3]===7);
 const counts=[tries,a1,a2,a3,a4,a5].map(x=>x.length);
 A.deepEqual(counts,[720,120,6,6,2,1]);A.deepEqual(a5,[seq]);A.equal(probes.length,30);A.equal(probes[0],20);
 A.deepEqual(probes,R(15,i=>i+20).concat(R(15,i=>i+45)));
 // 界表复核。每行从本行任一段入、行尾回本行，作为统一测试。希腊表只借位置和段宽。
 const T=K.专题24.表格;
 const rows=(k,f=1)=>T[k].map(x=>x.split(' ').map(v=>{let [n,m]=v.split('/').map(Number);return [n,m/f]}));
 const ind=rows('梵月'),egy=K.T19,alt=rows('英月');
 for(let [k,f]of [['梵年',12],['梵日',2],['英年',12]])A.deepEqual(rows(k,f),ind);
 const cells=z=>z.flatMap((r,s)=>r.map((v,j)=>[s+1,j+1,rot(r,j)]));
 const related=cells(ind).filter(([s,j,r])=>r[0][0]!==egy[s-1][j-1][0]).map(([s,j])=>[s,j]);
 A.deepEqual(related,[[3,2],[3,3],[9,4],[9,5]]);A.deepEqual(ind.flat().map(a=>a[1]),egy.flat().map(a=>a[1]));
 const groups=(list,select)=>{let m=new Map;for(let [s,j,r] of list){let k=JSON.stringify(select(r));if(!m.has(k))m.set(k,[]);m.get(k).push([s,j])}return [...m.values()]};
 const modes=[(r,n)=>r.slice(0,n).map(v=>v[0]),(r,n)=>r.slice(0,n).map(v=>v[1]),(r,n)=>r.slice(0,n),(r,n)=>r.slice(0,n).map(([a,b],i)=>i?[a,b]:[a])];
 function assay(tab){
   let list=cells(tab),summary=modes.map(fn=>R(5,k=>groups(list,r=>fn(r,k+1)).length));
   let remain=groups(list,r=>r.slice(0,2)).filter(u=>u.length>1);
   let masks=[];for(let mask=1;mask<64;mask++){
    const k=groups(list,r=>r.slice(0,3).flat().filter((v,j)=>mask>>j&1)).length;
    if(k===60&&!masks.some(m=>(mask&m)===m))masks.push(mask)
   }
   return {summary,remain,masks}
 }
 const comparison=[ind,egy,alt].map(assay);
 A.deepEqual(comparison.map(c=>c.summary[3]),[[5,45,60,60,60],[5,46,60,60,60],[4,40,60,60,60]]);
 A.deepEqual(comparison.slice(0,2).map(c=>c.masks),[[30,39,46,61],[31,55,61]]);
 const mix=R(5,i=>{let q=groups(cells(ind).concat(cells(egy)),r=>modes[3](r,i+1));return [q.length,q.filter(g=>new Set(g.map(a=>a.join())).size===1).length]});
 A.deepEqual(mix[2],[68,68]);A.equal(mix[4][0],70);
 const expected=X.双子月例,row=ind[expected[0]-1],inpos=expected[1]*60+expected[2];
 const i0=row[0][1]*60+row[1][1]*60,used=inpos-i0,rotated=rot(row,2).map(([a,b])=>[a,b*60]);
 rotated[0][1]-=used;rotated.push([rotated[0][0],used]);A.deepEqual(rotated,expected[3]);A.equal(sum(rotated.map(u=>u[1])),1800);
 const maskrows=cells(ind).filter(([s,j,r])=>r[0][0]===3).map(([s,j,r])=>[s,j,r[0][1],r[1][0],r[1][1],r[2][0],r[2][1]]);
 A.deepEqual(maskrows.filter(t=>t[3]===1).map(t=>t[0]),[3,6,11]);
 // 宿期先在年际换开头，年内把首尾分开。本例保留太阳段的两种读数。
 const H=M.九位,[birth,age,past,left]=H.年例;
 const j0=H.逐宿表.findIndex(z=>z.includes(birth)),start=R(10,i=>H.次序[(j0+i)%9]);
 const star=at(H.次序,start[age]),dur=H.年日; // 从原表行号读时长，不用时长反查人名
 const cut=rot(dur,H.次序.indexOf(start[age])),w0=cut[0];
 cut[0]=w0*left/(past+left);cut.push(w0-cut[0]);A.deepEqual(cut,H.年例梵);
 const ys=star.concat(star[0]),inside=[H.年例梵,H.年例英].map(u=>u.flatMap((w,i)=>Array(w).fill(ys[i])));
 A.deepEqual(inside.map(a=>a.length),[360,352]);A.deepEqual(inside.map(a=>a[30]),[6,7]);
 const mis=diff(inside[1],inside[0]);A.equal(start[8],6);
 const F=M.另法,majorSeq=F.日生,weights=F.年数;
 const fir=majorSeq.map((q,j)=>[q,weights[j],sum(weights.slice(0,j+1)),j<7?at(F.同管序,q).map((r,k)=>[q,k?r:0]):[]]);
 A.equal(fir[6][2],70);A.equal(fir[8][2],75);
 A.deepEqual(fir[5].at(-1).slice(0,3),[[3,0],[3,1],[3,6]]);A.deepEqual(majorSeq.slice(5,8),[3,1,8]);
 A.deepEqual(ys.slice(5,8),[3,2,4]);
 // 柱表只用已明示的年月日时。四个普通例及补核的夜子表，逐行核两套起干与八个运位。
 const G=K.专题33.干序,Z=K.专题33.支序,Y=K.递推对读,ABC='ABCDEFGHIJ';
 const sex=R(60,i=>G[i%10]+Z[i%12]);function step(z,k){A(sex.includes(z));return sex[mod(sex.indexOf(z)+k,60)]}
 const first=(kind,v,z)=>G[ABC.indexOf(Y[kind][G.indexOf(v)%5][z])];
 const yuan=X.排运.map(([lab,cols,age,shift,u,inDays,inParts],i)=>{
   let [y,m,d,t]=cols.split(' '),t0=i===4?step(d,1)[0]:d[0];
   A.equal(first('年起月',y[0],mod(Z.indexOf(m[1])-2,12)),m[0]);
   A.equal(first('日起时',t0,Z.indexOf(t[1])),t[0]);
   let dir=G.indexOf(y[0])%2===Number(lab.endsWith('女'))?1:-1;
   let names=R(8,k=>step(m,(k+1)*dir)),raw=(inDays*12+inParts)*10,net=age*360+shift,labels=R(8,k=>age+10*k);
   A.deepEqual(names,u.split(' '));A.equal(step(names[0],-dir),m);
   return [dir,names,labels,raw,net,(net-inParts*10)/120]
 });
 A.deepEqual(yuan.map(z=>z[3]===z[4]),[false,true,true,true,true]);A.deepEqual(yuan[0].slice(3),[1170,3570,30]);
 A.deepEqual(yuan[2][1].slice(1),yuan[3][1].slice(0,7));
 const paths60=sex.flatMap(m=>[1,-1].map(v=>[m,v,step(m,v),step(m,2*v)]));
 const seen=R(2,i=>new Set(paths60.map(q=>q.slice(2,3+i).join())).size);
 A.deepEqual(seen,[60,120]);A(paths60.every(([m,v,q,r])=>q!==m&&step(q,v)===r));
 const small=X.小运;
 A.deepEqual([step(small[0],1),step(small[0],2)],small.slice(1));
 const alt1=sex.filter(z=>step(z,1)==='丙寅');A.deepEqual(alt1,['乙丑']);
 return {火后:next,起年:paths,盘序:at497,层次:[months,major+1,rest,ma,mo,days,hours,full],日数试验:offsets,
   筛选:counts,候选:a4,逐时:trace,判别:probes,分表:comparison,表间:mix,异格:related,双子月:rotated,木后:maskrows,
   宿序:[start,ys,cut,mis],大期:fir,运表:yuan,反推:seen,小运同起:alt1};
}
module.exports=audit35;
if(require.main===module)console.log(JSON.stringify(audit35(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
