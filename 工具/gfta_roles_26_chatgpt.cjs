// 专题26，按书分读。node 工具/gfta_roles_26_chatgpt.cjs；仅读同库图谱。
'use strict';
const db=require('../研究整理/GFTA_技术图谱_chatgpt.json');
const assert=require('node:assert/strict');
function audit26(db,assert){
  const b=db.核对资料,x=b.专题26,{序:ids,表:cls}=x.另引,eq=(a,b,s)=>assert.deepEqual(a,b,s);
  const seq=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((u,v)=>u+v,0);
  const unique=t=>[...new Set(t)], base=t=>unique(t).sort((a,b)=>a-b), roll=(a,n)=>a.slice(n).concat(a.slice(0,n));
  eq(ids,[6,7,1,4,3,5,2]);eq([x.希腊.length,x.印度.length,cls.length],[7,7,7]);
  const ar=b.专题25.另法.同管序,first=[],pairs=[],arab=[];
  for(const [k,p] of ids.entries()){
    // 三张表先独立核验。第三张的首位为空，绝不写成p。
    eq(x.希腊[k].length,7);eq(base(x.希腊[k]),base(ids));
    eq(x.印度[k],ids.filter(j=>j!==p));eq(unique(cls[k]).length,cls[k].length);
    assert(cls[k].every(h=>ids.includes(h)));
    const guest=[null,...roll(ar,ar.indexOf(p)).slice(1)];
    eq(base(guest.slice(1)),base(x.印度[k]));arab.push(guest);
    first.push([p,x.希腊[k].indexOf(p)+1,x.印度[k].includes(p),guest[0]]);
    for(const q of ids)pairs.push([p,q,x.希腊[k].indexOf(q)+1,x.印度[k].indexOf(q)+1,guest.indexOf(q)+1]);
  }
  eq(first.map(t=>t[1]),[7,1,1,1,1,1,1]);eq(arab[0].slice(0,2),[null,5]);
  const count=(ii)=>pairs.filter(row=>row[ii]!==0).length;
  const cover=[count(2),count(3),count(4),arab.flat().filter(n=>n===null).length];eq(cover,[49,42,42,7]);
  eq(pairs.filter(([p,q,u,v,w])=>p!==q&&u>0&&v>0&&w>0).length,42);
  // Vāmana 独立二类表。布尔值仅代表名单有无。
  const inRow=(p,q)=>+cls[ids.indexOf(p)].includes(q);
  const diag=ids.filter(p=>inRow(p,p)),two=pairs.filter(([p,q])=>p<q);
  const flips=two.filter(([p,q])=>inRow(p,q)!==inRow(q,p)).map(([p,q])=>inRow(p,q)?[p,q]:[q,p]);
  const mutual=two.filter(([p,q])=>inRow(p,q)&&inRow(q,p)).length;
  eq([sum(cls.map(r=>r.length)),diag,flips.length,mutual,two.length-flips.length-mutual],[20,[4],5,7,9]);
  const trip=ids.flatMap(p=>ids.flatMap(q=>ids.map(r=>[p,q,r,inRow(p,q),inRow(q,r),inRow(p,r)])));
  const diff=trip.filter(z=>z[4]!==z[5]),cases=[1,2,3].map(n=>diff.filter(z=>unique(z.slice(0,3)).length===n).length);
  eq([trip.length,diff.length,cases],[343,148,[0,38,110]]);
  eq(trip.find(z=>z[0]===6&&z[1]===7&&z[2]===4),[6,7,4,1,1,0]);
  // 用每个下项被多少行列出，独立核对比较结果。
  const col=ids.map(q=>ids.filter(p=>inRow(p,q)).length);
  eq(sum(col.map(c=>2*c*(7-c))),diff.length);
  // 从九列乘数表读取一格，文字另按译注登记，不能靠计算补文。
  const g=b.专题25.九位,i=g.次序.indexOf(8),rows=g.次期表.map(z=>z.split(' ')[i].split('/').map(Number));
  let pos=rows.findIndex(z=>z[0]===9),before=sum(rows.slice(0,pos).map(z=>z[1]));
  const missing=[pos+1,before,rows[pos][1],before+rows[pos][1]];
  eq(missing,[5,1728,270,1998]);eq(x.省名[1].注,15);
  const march=b.专题24.前十二日.map((p,i)=>[i+1,i<6?3:5,p]);
  eq(march.filter(([d,a,b])=>a===b).map(z=>z[0]),[1,7]);
  const empty=b.T22.flatMap((line,i)=>line.flatMap(([who,n],j)=>seq(Math.max(n-9,0)).map(k=>[i+1,j+1,k+10])));
  eq(empty.length,7);
  // 末附五世纪材料。只用作者列的天数，不反算回历。轮尾取尚未分完的一份。
  const f=x.附文,round=sum(f.分配);eq(round,129);
  function tail(lead,amount,order=f.月后){
    const seq0=roll(order,order.indexOf(lead)),remain=amount%round;let left=remain;const part=[];
    for(const p of seq0){
      if(!left)break;
      const len=f.分配[f.月后.indexOf(p)],used=Math.min(left,len);
      part.push([p,used,len-used]);left-=used;
    }
    eq(left,0);eq(sum(part.map(z=>z[1])),remain);
    return [Math.floor(amount/round),remain,part];
  }
  const periods=f.原例.map(([p,n,m,r])=>{const [loops,rest,line]=tail(p,n);eq([loops,rest],[m,r]);return [p,n,m,r,...line.at(-1)]});
  eq(periods.map(t=>t.slice(4,6)),[[2,7],[2,8],[7,6]]);
  const [a,d,q,h,owner,u,v]=f.已过;
  // 另一例的实盘次序明确在土星后接太阳，不能偷用上一例的土星后接木星。
  eq([Math.floor(d/round),d%round,h-f.分配[f.月后.indexOf(a)],f.分配[f.月后.indexOf(owner)]-u],[q,h,u,v]);
  eq([sum(f.时长),19+25+15+13],[72,72]);eq(f.三日,[6,7,1,4]);
  eq(x.同处.map(z=>z[3]),[2,1]);
  // 日干参照，A到J。先独立判受制者的身份，再求执行者的配对对象。
  const stems='ABCDEFGHIJ',get=n=>stems[(n+10)%10],mate=u=>x.配合.find(r=>r.includes(u)).replace(u,'');
  const show=[];
  for(const [j,self] of [...stems].entries()){
    const k=j-j%2, targets=[get(k+6),get(k+7)];
    for(const n of [0,1]){
      const drop=targets[n],keep=targets[1-n],actor=get(k+2+n),join=mate(keep);
      const type=stems.indexOf(keep)%2===j%2?'K':'O';
      const key=[self,keep,drop,actor,join,type];
      const seen=x.去留.some(row=>row.join('')===key.join(''));
      show.push([...key,seen,join===actor,join===self]);
      eq(mate(join),keep);eq(actor===join,n===0);
      eq(join===self,n===1&&j%2===1);
    }
  }
  eq([show.length,show.filter(r=>r[6]).length,show.filter(r=>r[7]).length,show.filter(r=>r[8]).length],[20,6,10,5]);
  for(const r of x.去留)eq(show.find(row=>row[0]===r[0]&&row[1]===r[1]).slice(0,6),r);
  eq(unique(show.map(r=>r.slice(1,5).join(''))).length,10);
  for(let j=0;j<20;j+=4)for(const n of [0,1]){
    eq(show[j+n].slice(1,5),show[j+2+n].slice(1,5));assert(show[j+n][5]!==show[j+2+n][5]);
  }
  // 原造的干支配标校验。非排历，非确定藏干个数，非赋权。
  const natal=x.原盘.map(([yr,mo,dy,hr])=>{
    const mk=(src,m,s)=>get(stems.indexOf(src[stems.indexOf(m)%5])+s);
    const a=mk(x.年起月,yr[0],(mo[1]-3+12)%12),t=mk(x.日起时,dy[0],hr[1]-1);
    eq([a,t],[mo[0],hr[0]]);return [a,t];
  });
  eq(natal,[['A','B'],['C','F']]);
  eq(x.原盘[0].slice(0,4).filter(z=>z[1]===9).length,2);
  for(const r of x.对译)eq(r.length,6);
  const stats={记录:db.技术.length,字段:db.技术.length*13,关系:db.连接.length,候选关系:db.连接.filter(z=>z.依据==='候选').length,已登记比较:db.比较.length};
  return {统计:stats,取文:cover,七人:pairs,独管:arab,有向差:flips,入列次数:col,三层:[trip.length,diff.length,...cases],缺说:missing,待核:empty,轮尾:periods,去留:show,两造:natal};
}
if(require.main===module)console.log(JSON.stringify(audit26(db,assert)));
module.exports=audit26;
