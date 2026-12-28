'use strict';
// 专题41。两向查表只给出位置关系。接触、交付、改任各有独立的文本条件。
function audit41(db,A){
 const K=db.核对资料,P=K.专题41,D=K.专题21,Q=K.专题36,R=K.递推对读,C=K.专题31;
 const eq=(a,b)=>A.deepEqual(a,b),seq=n=>Array.from({length:n},(_,i)=>i),one=n=>seq(n).map(i=>i+1);
 const sum=a=>a.reduce((s,v)=>s+v,0),count=(a,f)=>a.filter(f).length,pairs=a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>[x,y]));
 const sign=z=>(z+11)%12+1,owner=z=>K.十二落区主管[z-1],ex=z=>C.擢升[z-1];
 const dist=(x,y)=>Math.min(Math.abs(x-y),12-Math.abs(x-y)),aspect=d=>[2,3,4,6].includes(d);
 function bound(z,sec){let n=0;return K.T19[z-1].find(([,u])=>sec<(n+=3600*u))[0]}
 const year=[497,1954,1955,1956],raw=K.专题34.原盘497.slice(0,7);
 const four=[Object.fromEntries(raw.map(([,z,d,m],i)=>[P.古序[i],[z,d,m,0]])),D.一九五四,{...K.专题32.位置[1],...K.专题40.原例补位},D.一九五六];
 const ids=one(7),pp=pairs(ids),kk=seq(4),rows=four.map((a,i)=>ids.map(t=>{
  const [z,d,m,s]=a[t],sec=3600*d+60*m+s,k=C.面序[(3*(z-1)+Math.floor(sec/36000))%7],b=bound(z,sec);
  if(!i){let q=raw[P.古序.indexOf(t)];eq([b,k],[q[4],q[6]])}else eq(z,D.三年[i-1].落区[t]);
  return {星:t,座:z,度:d,分:m,秒:s,主:[owner(z),ex(z),b,k]};
 }));
 const all=rows.map((a,i)=>pp.map(([u,v])=>{
  const x=a[u-1],y=a[v-1],d=dist(x.座,y.座),ab=kk.filter(j=>x.主[j]===v),ba=kk.filter(j=>y.主[j]===u);
  const both=ab.filter(j=>ba.includes(j));
  return {年:year[i],甲:u,乙:v,距:d,成角:aspect(d),正:ab,反:ba,同表:both};
 }));
 const hits=all.flat().filter(t=>t.正.length&&t.反.length),stat=kk.map(j=>all.map(g=>{
  const v=g.map(t=>+t.正.includes(j)+ +t.反.includes(j));
  const c=seq(3).map(i=>count(v,n=>n===i));eq(sum(c),21);return c;
 }));
 const total=stat.map(a=>seq(3).map(i=>sum(a.map(t=>t[i]))));
 const cycle=rows.map(a=>kk.map(j=>ids.flatMap(u=>{
  let p=[u],v=a[u-1].主[j];while(v>u&&!p.includes(v)){p.push(v);v=a[v-1].主[j]}
  return v===u&&p.length>1?[p]:[];
 })));
 for(let i of kk)for(let j of kk)eq(cycle[i][j].filter(v=>v.length===2).length,stat[j][i][2]);
 const cases=P.表例.map(([题,u,x,v,y])=>[题,[owner(x),ex(x)].includes(v),[owner(y),ex(y)].includes(u)]);
 eq(cases.map(t=>t.slice(1)),[[true,true],[true,false],[true,true],[false,false]]);
 // 两颗星任选，分别给一个座，不对位置施加天文约束。
 const signs=one(12),hh=pairs(signs),kind=(x,y)=>P.换宫.findIndex(s=>s.includes(x)||s.includes(y));
 const syn=pp.flatMap(([u,v])=>signs.flatMap(x=>signs.filter(y=>owner(y)===u&&owner(x)===v).map(y=>[u,v,x,y,dist(x,y)])));
 const byGap=one(6).map(d=>count(syn,t=>t[4]===d));
 eq(syn.length,hh.filter(([x,y])=>owner(x)!==owner(y)).length);
 const chart=signs.map(r=>seq(3).map(k=>{
  const h=hh.filter(([x,y])=>kind(x,y)===k);
  const bad=h.filter(([x,y])=>owner(sign(r+x-1))===owner(sign(r+y-1)));
  let gap=h.filter(([x,y])=>owner(sign(r+x-1))!==owner(sign(r+y-1))&&aspect(y-x>6?12-y+x:y-x)).length;
  return [h.length,bad.length,h.length-bad.length,gap];
 }));
 for(let m of chart){eq(m.map(x=>x[0]),[30,8,28]);eq(sum(m.map(x=>x[1])),5);eq(sum(m.map(x=>x[3])),count(syn,t=>aspect(t[4])))}
 const swaps=hits.filter(t=>t.同表.includes(0)).map(t=>{
  const i=year.indexOf(t.年),a=rows[i],q=i?D.三年[i-1]:null;
  const zs=[a[t.甲-1].座,a[t.乙-1].座],z=signs.map(l=>zs.map(k=>sign(k-l+1))),classes=z.map(h=>kind(...h));
  return [t.年,t.甲,t.乙,t.距,seq(3).map(k=>count(classes,x=>x===k)),q?[q.起点,...z[q.起点-1],classes[q.起点-1],q.表选,q.文用]:null];
 });
 // 四柱原列。正官与本干分别查，同字与同五行也分开查。
 const H=Q.干,B=Q.支,cols=Q.甲子表.join('').match(/../gu),at=c=>H.indexOf(c[0]);
 const decode=x=>H[x.charCodeAt(0)-65],gov=[...K.双向核对.所需].map(decode).join('');
 const hidden=b=>[...K.月份清单[(B.indexOf(b)+10)%12]].map(decode).join('');
 const sub=(a,b)=>{let i=at(a),z=hidden(b[1]);return [P.本禄[i]===b[1],z.includes(a[0]),P.本禄[at(gov[i])]===b[1],z.includes(gov[i]),[...z].some(g=>(at(g)>>1)===(i>>1)),hidden(a[1]).includes(gov[i])]};
 const labels=P.查项,idx=seq(labels.length),lut=cols.map(a=>cols.map(b=>sub(a,b)));
 const detail=(a,b)=>{let x=cols.indexOf(a),y=cols.indexOf(b),u=lut[x][y],v=lut[y][x];
  return {柱:a+b,支藏:[hidden(a[1]),hidden(b[1])],本禄:[a,b].map(c=>P.本禄[at(c)]),正官:[a,b].map(c=>gov[at(c)]),双向:idx.map(j=>+u[j]+2*v[j]),时干为官:gov[at(a)]===b[0]};
 };
 const offs=(m)=>cols.flatMap(c=>[...(m?R.年起月:R.日起时)[at(c)%5]].map((h,i)=>[c,decode(h)+B[(i+(m?2:0))%12]]));
 const dh=offs(false),ym=offs(true),allp=pairs(cols),zz=P.禄元.map(s=>detail(s.slice(0,2),s.slice(2)));
 const sets=[allp,dh,ym,dh.filter(([a,b])=>a!==b),ym.filter(([a,b])=>a!==b)];
 const valid=sets.map(g=>g.map(x=>detail(...x))),num=valid.map(g=>[g.length,...idx.map(j=>count(g,z=>z.双向[j]===3))]);
 const lv=valid.map(g=>g.filter(t=>t.双向[0]===3).map(t=>t.柱));
 const common=valid[1].filter(t=>t.时干为官),extra=common.filter(t=>!P.禄元.includes(t.柱));
 const models=seq(1<<7).map(n=>idx.concat(6).filter(j=>(n>>j)&1));
 // 六个对称条件与一个有向条件。统计与四例同时相容的正条件合取式。
 const ok=(z,xs)=>xs.every(j=>j===6?z.时干为官:z.双向[j]===3);
 const survive=models.filter(xs=>zz.slice(0,4).every(z=>ok(z,xs))).map(xs=>[xs,count(valid[1],z=>ok(z,xs))]);
 const deep=cols.map((a,i)=>cols.map((b,j)=>idx.map(l=>lut[i][j][l]&&lut[j][i][l])));
 const mask=deep.map(a=>a.map(m=>m.reduce((p,v,j)=>p+(v<<j),0))),links=pairs(seq(4));
 const ct=Array(64).fill(0),per=links.map(()=>Array(64).fill(0)),pos=Array(7).fill(0),diff=Array(7).fill(0);
 const ids2=g=>g.map(p=>p.map(x=>cols.indexOf(x))),ym2=ids2(ym),dh2=ids2(dh);
 for(const [a,b] of ym2)for(const [c,d] of dh2){
  let code=0,n=0,m=0;const s=[a,b,c,d];
  for(let j=0;j<6;j++){let [x,y]=links[j],v=mask[s[x]][s[y]];code|=v;per[j][v]++;if(v&1){n++;if(s[x]!==s[y])m++}}
  pos[n]++;diff[m]++;ct[code]++;
 }
 const pack=a=>idx.map(j=>sum(a.map((x,k)=>k&(1<<j)?x:0))),allcols=pack(ct),bypair=per.map(pack);
 eq(sum(pos),518400);eq(sum(diff),sum(pos));eq(sum(pos.slice(1)),allcols[0]);
 eq(bypair[0],num[2].slice(1).map(z=>720*z));eq(bypair[5],num[1].slice(1).map(z=>720*z));
 const found=P.原造.map(s=>{let c=s.match(/../gu);return [s,ym.some(t=>t.join('')===s.slice(0,4)),dh.some(t=>t.join('')===s.slice(4)),links.map(([i,j])=>detail(c[i],c[j]).双向)]});
 const hiddenOnly=valid[0].filter(r=>r.双向[1]===3&&r.双向[0]!==3).length;
 const inter=idx.map(i=>idx.map(j=>count(valid[0],z=>z.双向[i]===3&&z.双向[j]===3)));
 eq(valid[0].filter(t=>t.双向[0]===3).every(t=>t.双向[1]===3),true);
 eq(zz.every(z=>valid[1].some(v=>v.柱===z.柱)),true);
 // 《三命通会》两造只查冲、害字面。在相同列对范围上检验两造可否同时通过。
 function mark(i,j){if(Math.abs(B.indexOf(i)-B.indexOf(j))===6)return '冲';
  return P.害对.some(t=>t===i+j||t===j+i)?'害':'';
 }
 function scan(s){let h=s.match(/../gu).map(z=>z[1]);return links.map(([a,b])=>mark(h[a],h[b]))}
 const evidence=P.原造.slice(0,2).map(scan);
 const check=(row,m)=>row.every((v,i)=>!v||!((m>>i)&1));
 const conditions=[32,56,62,41,63],raw720=ym.map(a=>scan(a.join('')+P.禄元[2]));
 const scopes=conditions.map(m=>[m,...evidence.map(a=>check(a,m)),count(raw720,t=>check(t,m))]);
 const remain=seq(64).filter(m=>evidence.every(a=>check(a,m)));
 const avail=seq(6).filter(i=>remain.some(m=>(m>>i)&1));
 const parallel=[4,5,6,7].map(j=>pp.filter(([u,v])=>raw[P.古序.indexOf(u)][j]===v&&raw[P.古序.indexOf(v)][j]===u));
 const cross=lv[0].map(s=>[s,mark(s[1],s[3]),lv[1].filter(t=>t===s||t===s.slice(2)+s.slice(0,2)).join('')]);
 const alone=seq(64).filter(m=>check(evidence[0],m)),required=remain.filter(m=>(m&32)!==0);
 eq([alone.length,required.length],[32,4]);eq(scopes.map(t=>t[3]),[720,480,320,500,280]);
 const drop=hits.filter(t=>!t.同表.length);
 const trials=seq(16).map(m=>[m,count(hits,t=>t.同表.some(j=>(m>>j)&1)),count(hits,t=>[t.正,t.反].every(a=>a.some(j=>(m>>j)&1)))]);
 eq(parallel,[[[1,2]],[[3,4]],[],[]]);eq(total,[[62,19,3],[75,9,0],[64,19,1],[60,24,0]]);
 eq([hits.length,drop.length,byGap],[10,6,[11,12,10,12,10,6]]);
 eq(num[0],[1770,11,91,10,95,378,66]);eq(num[1],[720,5,37,7,41,150,30]);
 eq(zz.map(t=>t.双向),[[0,0,3,3,0,0],[0,0,0,0,1,0],[3,3,0,0,3,3],[0,0,0,0,0,2],[3,3,0,0,3,0]]);
 eq(survive,[[[],720],[[6],72]]);eq(inter[0][3],0);eq([allcols[0],allcols[1],sum(diff.slice(1))],[20359,141445,18078]);
 eq(found.every(a=>a[1]&&a[2]),true);eq([remain.length,avail],[8,[0,4,5]]);
 return {多出日时:extra.map(t=>t.柱),单例相容:alone,两例相容:remain,必查日时:required,古盘双查:parallel,互禄带冲害:cross,范围:scopes,原见:evidence,仍容:[remain.length,avail],混用多出:drop.length,选表:trials,盘:rows,各表:stat,汇总:total,两向查得:hits,闭环:cycle,接纳例:cases,本垣:swaps,全座域:[pp.length*144,syn.length,byGap],宫对:chart,官表:gov,五例:zz,两柱:num,双禄:lv,兼中:inter,只藏:hiddenOnly,增例:[common.length,extra.length,extra[0].柱],合取:survive,四柱:allcols,列对:bypair,双禄对数:pos,异柱禄对数:diff,造:found};
}
module.exports=audit41;
if(require.main===module)console.log(JSON.stringify(audit41(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
