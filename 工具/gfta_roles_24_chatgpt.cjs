// 专题24。node 工具/gfta_roles_24_chatgpt.cjs。仅使用同库输入，史例与条件试验分开。
'use strict';
const assert=require('node:assert/strict');
const db=require('../研究整理/GFTA_技术图谱_chatgpt.json');
function audit24(db,assert){
  const b=db.核对资料,x=b.专题24,z=x.原例,s=x.次序,ref=b.T22;
  const eq=(a,b,msg)=>assert(JSON.stringify(a)===JSON.stringify(b),msg+' '+JSON.stringify(a));
  const sum=a=>a.reduce((n,v)=>n+v,0), parts=u=>[Math.floor(u/60),u%60];
  const table=k=>x.表格[k].map(row=>row.split(' ').map(cell=>cell.split('/').map(Number)));
  const norms={年:12,月:1,日:2}, tables={};
  for(const [k,m] of Object.entries(norms)){
    const a=table('梵'+k),e=table('英'+k),d=[];
    eq([a.length,e.length],[12,12],k+'行');
    a.forEach((row,i)=>{
      eq(row,ref[i].map(([p,n])=>[p,n*m]),k+'与第2章');
      eq(e[i].map(v=>v[1]),row.map(v=>v[1]),k+'量');
      row.forEach(([p,n],j)=>{if(e[i][j][0]!==p)d.push([i+1,j+1,p,e[i][j][0],n]);});
    });
    assert(d.every(t=>t[2]===3&&t[3]===5),'仅3转5');
    tables[k]={段数:a.flat().length,异名:d,异名时长:sum(d.map(t=>t[4]))};
  }
  eq(Object.values(tables).map(t=>[t.段数,t.异名.length,t.异名时长]),[[60,0,0],[60,12,78],[60,10,120]],'校表');
  // 输入落在行内。用角秒分割，不把已过部分当下个区的首段。
  function split(row,pos){
    assert(pos>=0&&pos<108000,'区内角秒');
    let i=0;
    while(pos>=row[i][1]*3600){pos-=row[i][1]*3600;i++;}
    const [p,n]=row[i],out=[[p,n*3600-pos]];
    for(let j=1;j<row.length;j++){const [q,w]=row[(i+j)%row.length];out.push([q,w*3600])}
    if(pos)out.push([p,pos]);
    return out;
  }
  let checks=0;
  for(const row of ref){
    let bounds=[],at=0;
    for(const [p,w] of row){for(let n=0;n<w*60;n++)bounds.push(p);at+=w}
    eq(at,30,'行长');
    for(let u=0;u<1800;u++){
      const cut=split(row,u*60);
      eq(sum(cut.map(v=>v[1])),108000,'总量');
      eq(cut[0][0],bounds[u],'起任');
      eq(cut.at(-1)[0],bounds[(u+1799)%1800],'末任');
      for(const [p,w] of row)eq(sum(cut.filter(t=>t[0]===p).map(t=>t[1])),w*3600,'个人时长');
      checks++;
    }
  }
  eq(checks,21600,'整角分');
  const cases={};
  for(const [k,m] of Object.entries(norms)){
    const [i,v,w,f=0]=z[k],r=split(ref[i-1],3600*v+60*w+f);
    const ans=r.map(([p,n])=>[p,...parts(n*m/60)]);
    eq(ans,z[k+'时段'],k+'原例');
    eq(sum(ans.map(([,a,b])=>60*a+b)),30*m*60,k+'总长');
    cases[k]=ans;
  }
  // 反查日例中两种乘数。第三位为六十进制的再下一位。
  const raw=[4*60+17,1*60+43];
  const daily=[72,60].map(f=>raw.map(n=>{const u=n*f*2;return [Math.floor(u/3600),...parts(u%3600)]}));
  eq(daily,[[[10,16,48],[4,7,12]],[[8,34,0],[3,26,0]]],'72与60');
  const start=z.月时段[0],units=60*start[1]+start[2];
  const scaled=[29,30,31].map(L=>{
    const n=units*L*86400/1800;
    return [L,n,Math.floor(n/86400),Math.floor(n%86400/3600),...parts(n%3600)];
  });
  eq(scaled.map(v=>v[1]),[143376,148320,153264],'相邻月入条件试验');
  // 完整第一段起算。仅在当段前九日赋次序，不私自决定第十日是否绕回。
  eq(new Set(s).size,9,'九位');
  const lanes=ref.map(row=>row.flatMap(([who,n],j)=>Array.from({length:n},(_,d)=>
    [who,d<s.length?s[(s.indexOf(who)+d)%s.length]:null,j+1,d+1,n-d])));
  eq(lanes[0].slice(0,12).map(t=>t[1]),x.前十二日,'首区原例');
  eq(lanes.flat().filter(t=>t[1]===null).length,7,'超过首轮');
  const seqStart=s.indexOf(lanes[0][0][0]);
  eq([s[(seqStart+6)%9],lanes[0][6][1]],[7,5],'连续取与每段重起');
  const [aa,bb]=x.异区.map(i=>lanes[i-1]);
  const ab=aa.flatMap((t,i)=>t[0]===bb[i][0]?[[i+1,t[0],t[1],bb[i][1]]]:[]);
  eq(ab.map(t=>t[0]),[8,14,20,21,22,27],'异区同主');
  assert(ab.every(t=>t[2]!==t[3]),'二级六处全异');
  const pair=t=>t.slice(0,2);
  eq(lanes[0].slice(6,12).map(pair),lanes[2].slice(6,12).map(pair),'六天同任');
  eq([pair(lanes[0][12]),pair(lanes[2][12])],[[4,4],[3,3]],'第十三天');
  // 不计同区，不将反向重复计数。末日不假定次月交接。
  const c=Array(9).fill(0),witness=[];
  for(let a=0;a<12;a++)for(let b=a+1;b<12;b++)for(let d=0;d<30;d++){
    const [p,q,,,r]=lanes[a][d],[u,v,,,t]=lanes[b][d];
    c[0]++;c[1]+=Number(p===u);
    if(q===null||v===null)continue;
    c[2]++;c[3]+=Number(p===u);c[4]+=Number(q===v);
    if(p!==u||q!==v)continue;
    c[5]++;c[6]+=Number(r!==t);
    if(d===29)continue;
    c[7]++;
    if(lanes[a][d+1][0]!==lanes[b][d+1][0]){c[8]++;witness.push([a+1,b+1,d+1])}
  }
  eq(c,[1980,596,1906,572,260,165,97,161,22],'66对同日');
  const alt=x.另表.map(row=>row.split(' ').map(k=>[k[0],Number(k.slice(1))]));
  const lengths=t=>t.map(row=>sum(row.map(([p,n])=>n)));
  const totals=t=>[...t.flat()].reduce((o,[p,n])=>{o[p]=(o[p]||0)+n;return o},{});
  const ta=lengths(b.分日表),tb=lengths(alt);
  eq(ta,Array(12).fill(30),'前列');eq(tb,[30,30,30,30,30,30,30,32,30,30,26,30],'后列');
  const sums=[sum(ta),sum(tb),sum(x.文列总数),4*(36+36+18)];
  eq(sums,[360,358,380,360],'四种计数');
  const show=row=>row.flatMap(([p,n])=>Array(n).fill(p));
  const sample=[6,11,16].map(d=>[d,show(b.分日表[0])[d-1],show(alt[0])[d-1]]);
  eq(sample,[[6,'C','W'],[11,'A','C'],[16,'A','A']],'首月分离');
  eq([x.对译.length,x.对译.every(t=>t.length===6&&t[0].split(' ').every(id=>db.技术.some(r=>r.编号===id)))],[7,true],'对译索引');
  return {校表:tables,原例:cases,整角分:checks,日例两法:daily,月长试验:scaled,异区同主:ab,
    分日:lanes,区对列名:['全部','同大段主','两方次任可判','其中同大段主','其中同次任','两级同','同任余长异','同任可比明日','明日大段主异'],
    区对:c,翌日分离:witness,另表:{每月:tb,总量:sums,前列:totals(b.分日表),后列:totals(alt),顺读:sample},
    统计:[db.技术.length,db.技术.length*db.字段.length,db.连接.length,db.连接.filter(e=>e.依据==='候选').length,db.比较.length]};
}
if(require.main===module)console.log(JSON.stringify(audit24(db,assert),null,2));
module.exports=audit24;
