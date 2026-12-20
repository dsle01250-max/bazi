// 专题25。先按各书输入独立复算，再做标明条件的替换。无联网与写入。
'use strict';
const db = require('../研究整理/GFTA_技术图谱_chatgpt.json');
const assert = require('node:assert/strict');
function audit25(db, assert) {
  const b=db.核对资料, p=b.专题25, g=p.九位, ids=g.次序, days=g.年日, w=g.乘数;
  const eq=(a,c,k)=>assert.deepEqual(a,c,k), sum=a=>a.reduce((x,y)=>x+y,0);
  const seq=n=>Array.from({length:n},(_,i)=>i), mod=(i,n)=>(i%n+n)%n;
  const ring=(a,start)=>a.slice(start).concat(a.slice(0,start));
  eq(ids,b.专题24.次序,'共用名单，仅核人名');
  eq([p.宿名.length,sum(days),sum(g.月日),sum(g.日份),sum(w)],[27,360,30,60,60]);
  eq(g.月日.map(d=>12*d),days); eq(g.日份.map(d=>6*d),days);
  const places=seq(27).map(i=>i+1);
  const a=places.map(j=>ids[mod(j-3,9)]), c=places.map(j=>ids[Math.floor(mod(j-6,27)/3)]);
  const cover=(begins,widths,n)=>seq(n).map(t=>begins.flatMap((s,i)=>mod(t+1-s,n)<widths[i]?[i]:[]));
  const group=z=>cover(z,z.map(()=>3),27);
  const print=group(g.英表组首), miss=places.filter(j=>!print[j-1].length), dup=places.filter(j=>print[j-1].length>1);
  eq([miss,dup],[[9,10,11],[1,2,3]]);
  eq(group(g.据颂组首).map(o=>o.map(i=>ids[i])),c.map(i=>[i]));
  for (const [j,line] of g.逐宿表.entries()) eq(line.slice().sort((x,y)=>x-y),places.filter(n=>a[n-1]===ids[j]));
  const same=(u,v)=>u.flatMap((id,i)=>id===v[i]?[i+1]:[]);
  const nd=places.map(j=>[a[j-1],c[j-1]]), hit=same(a,c);
  eq(hit,[1,14,15]); eq(nd.slice(13,16),[[1,1],[8,8],[3,8]]);
  const pers=[a,c].map(t=>[1,9].map(k=>same(t,ring(t,k)).length));
  eq(pers,[[0,27],[18,0]]);
  const checks=[1,-1].flatMap(d=>seq(27).map(j=>same(a,seq(27).map(k=>c[mod(d*k+j,27)])).length));
  eq([...new Set(checks)],[3]); // 固定两表，平移及逆向均同。重命名亦不改变相邻相等的总数。
  const [root,years,used,rem]=g.年例;
  const first=(j,t)=>ids[mod(j-3+t,9)];
  for(const j of places)for(const y of seq(9))eq(first(j,y),ids[(ids.indexOf(a[j-1])+y)%9]);
  const starters=seq(9).map(y=>first(root,y));eq(starters.slice(0,3),[7,1,8]);eq(starters[years],5);
  const v=ids.indexOf(first(root,years)), turn=ring(days,v), split=part=>turn[0]*part/(used+rem);
  eq([split(rem),...turn.slice(1),split(used)],g.年例梵);eq([sum(g.年例梵),sum(g.年例英)],[360,352]);
  // 两套比例整数化，时长按1/360日。书表为1/60日。每项独立查人，不以合计相等代替逐项核验。
  const rows=g.次期表.map(s=>s.split(' ').map(z=>z.split('/').map(Number)));
  const joins=[], detail=[];let order=0,equalLen=0;
  for(let j=0;j<9;j++){
    let x=0,y=0;
    detail.push(seq(9).map(k=>{
      const t=(j+k)%9, [who,d]=rows[k][j];
      eq([who,d],[ids[t],days[j]*w[t]]);order+=Number(who===ids[t]);
      const t1=6*d,t2=days[j]*days[t];
      x+=t1;y+=t2;equalLen+=Number(t1===t2);
      if(k<8&&x===y)joins.push([ids[j],k+1,x]); // [主段号，走完几个，累计1/360日]
      return [who,t1,t2,x,y];
    }));
    eq([x,y],[days[j]*360,days[j]*360]);
  }
  eq([order,equalLen,joins.length],[81,0,4]);eq(detail[0][1].slice(0,3),[7,864,540]);
  // 以左闭右开复算，不把切点所属写成古籍原文。
  function clip(line,cut){
    let off=0;
    return line.flatMap(([who,len])=>{off+=len;return off<=cut?[]:[[who,Math.min(len,off-cut)]];});
  }
  const whole=detail[v].map(([n,t])=>[n,t/6]); // 单位1/60日
  const partial=[39,40,41].map(n=>{const tail=clip(whole,n*60);eq(sum(tail.map(z=>z[1])),(60-n)*60);return [n,...tail[0]];});
  eq(partial,[[39,3,60],[40,2,360],[41,2,300]]);
  eq([whole[0][1],split(rem)*w[v]],[360,120]);
  // 四三分组与表后另法
  const m=p.四三, array=cover(m.组首,m.组宽,28);
  eq([sum(m.组宽),sum(m.年份额),sum(m.颂列日)],[28,21600,360]);
  assert(array.every(z=>z.length===1));eq(m.颂列日,m.年份额.map(n=>Math.round(n/60)));
  const [j,u,r]=m.年入例, i=array[j-1][0], width=m.组宽[i], len=m.年份额[i]/60;
  const inner=mod(j-m.组首[i],28), gone=len/width*(inner+u/(u+r));
  eq([m.次序[i],inner,len-gone,gone],[6,2,...m.首尾]);eq(len*r/60,16);
  // 每组各处、每宿进度0..59，共1680组刻度。以交叉乘法查等值。
  let tally=0;for(const [k,[idx]] of array.entries()) for(let f=0;f<60;f++){
    const h=mod(k+1-m.组首[idx],28);if(h*60+f===m.组宽[idx]*f)tally++;
  }
  eq(tally,20); // 每个四处组同余三次，三处组两次，末端排除。
  // 原式与校注用整数分子分母精确核，不混用两套单位。系数取至三位，再乘本人量。
  const digits=arr=>[arr.reduce((n,d)=>60n*n+BigInt(d),0n),60n**BigInt(arr.length-1)];
  const sex=(x,y,n)=>{let a=[];for(let i=0;i<=n;i++){a.push(Number(x/y));x=x%y*60n}return a};
  function recompute([total,denom,own,con,res]){
    const [a,b]=digits(total),[c,d]=digits(denom),[e,f]=digits(own),[g,h]=digits(con);
    const numerator=a*d,denominator=b*c,power=60n**3n;
    eq((2n*numerator*power+denominator)/(2n*denominator),g);
    const calc=sex(g*e,h*f,4);eq(calc.slice(0,res.length),res);
    return {原商:sex(numerator,denominator,4),取列系数再乘:calc,不经中途取近:sex(numerator*e,denominator*f,4)};
  }
  const frac=Object.values(p.层内).map(recompute);
  // 逐日释例只列十二日。下列计算不在数据库中为第十日或不足一日强填姓名。
  const aries=b.T22[0].slice(0,2).flatMap(([who,L])=>ring(ids,ids.indexOf(who)).slice(0,L));
  eq(aries,b.专题24.前十二日);
  const seq6=ring(ids,ids.indexOf(3));eq([seq6[6],aries[6]],[7,5]);
  const long=[], coincide=[[],[]];
  b.T22.forEach((line,z)=>line.forEach(([id,t],n)=>{
    if(t>9)long.push([z+1,n+1,id,t,t-9]);
    const k=ids.indexOf(id);
    if(t*w[k]===60)coincide[0].push([z+1,n+1]);
    if(t*days[k]===360)coincide[1].push([z+1,n+1]);
  }));
  eq(long,[[6,2,5,10,1],[9,1,3,12,3],[12,1,5,12,3]]);eq(coincide.map(z=>z.length),[3,4]);
  const sample=b.专题24.原例.月时段, rit=sample[0][1]*60+sample[0][2], past=sample[5][1]*60+sample[5][2];
  eq([sample[0][0],rit,past],[3,103,197]);eq(rit+past,5*60);
  const daily=seq6.slice(0,5).map(t=>[t,60]), later=clip(daily,past);
  eq(later,[[9,43],[5,60]]);
  // 阿拉伯材料。首份参与人为 null，主管仍在。两交点只有一整段。
  const ar=p.另法, allowed=ar.同管序;
  const pieces=ar.日生.map((id,j)=>{
    const idx=allowed.indexOf(id),n=ar.年数[j];
    const guests=idx<0?[null]:[null,...ring(allowed,idx).slice(1)];
    return [id,n,guests];
  });
  const pairs=pieces.flatMap(([id,,guest])=>guest.filter(Boolean).map(x=>id+'-'+x));
  eq([sum(ar.年数.slice(0,7)),sum(ar.年数),sum(pieces.map(r=>r[2].length)),new Set(pairs).size],[70,75,51,42]);
  const gPairs=detail.flatMap((line,j)=>line.filter(([id])=>id!==ids[j]).map(([id])=>ids[j]+'-'+id));
  eq([new Set(gPairs).size,gPairs.filter(k=>!pairs.includes(k)).length],[72,30]);
  eq(detail.map((line,j)=>line.filter(([n])=>n===ids[j]).length),Array(9).fill(1));
  eq(pieces.map(([,n,q])=>q.filter(x=>x===null).length),Array(9).fill(1));
  // 明干同字仅为可检验的弱条件。其他位置以出现/未出现作条件变量。
  const cn=p.中方, spring=cn.月标.flatMap((r,k)=>cn.界前后同责.map((who,j)=>[cn.年组[k],j+1,who,r[j],r[j+1],+(who===r[j]),+(who===r[j+1])]));
  eq(spring.filter(t=>t[5]!==t[6]).map(t=>t.slice(0,2)),[['EJ',1],['EJ',2]]);
  assert(spring.every(t=>t[3]!==t[4]&&!t[6]));
  eq(p.对译.length,9);for(const r of p.对译)eq(r.length,6);
  const stats={记录:db.技术.length,字段:db.技术.length*13,关系:db.连接.length,候选关系:db.连接.filter(x=>x.依据==='候选').length,已登记比较:db.比较.length};
  return {统计:stats,逐宿:nd,同主:hit,留任:pers,平移反向:checks.length,英表缺:miss,英表重:dup,起年:starters,逐段:detail,内部重合:joins,切点:partial,四三同余:tally,非整段:frac,长段:long,逐日首日偶合:coincide,先排后截:later,任期:pieces,季界:spring};
}
if(require.main===module) console.log(JSON.stringify(audit25(db,assert)));
module.exports=audit25;
