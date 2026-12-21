'use strict';
// 仅测试给定例句的输入、关系和输出。相对速度试验不重建历表。
function audit28(db, assert) {
  const x=db.核对资料.专题28, q=db.核对资料.专题26;
  const A='ABCDEFGHIJ', seq=n=>Array.from({length:n},(_,i)=>i);
  const cycle=seq(60).map(i=>[A[i%10],1+i%12]);
  const start=(a,s,n)=>A[(A.indexOf(a[A.indexOf(s)%5])+n)%10];
  const chart=(y,m,d,h)=>[y,[start(q.年起月,y[0],(m+9)%12),m],d,[start(q.日起时,d[0],h-1),h]];
  const br=r=>r.slice(0,4).map(t=>t[1]);
  const valid=t=>cycle.some(u=>u[0]===t[0]&&u[1]===t[1]);
  const charts=x.原盘.map(r=>{
    assert.ok(r.slice(0,4).every(valid),String(r));
    assert.deepEqual(chart(r[0],r[1][1],r[2],r[3][1]),r.slice(0,4),String(r[4]));
    return br(r);
  });
  function includes(b,needs) {
    const left=b.slice();
    for(const p of needs) {
      let i=left.indexOf(p);
      if(i<0)return false;
      left.splice(i,1);
    }
    return true;
  }
  const sets=x.题面.map(([s,m,w,pos,label])=>{
    const patterns=new Set();let first=null,n=0;
    for(const y of cycle)for(const d of cycle)if(d[0]===s)for(let h=1;h<=12;h++){
      const b=[y[1],m,d[1],h];
      if(!Object.entries(pos).every(([i,p])=>b[i]===p)||!includes([b[0],b[2],b[3]],w))continue;
      patterns.add(b.join('/'));n++;if(!first)first=chart(y,m,d,h);
    }
    assert.equal(n,patterns.size*5);
    return {label,n,k:patterns.size,first};
  });
  const times=x.时位.flatMap(([Y,M,D,...hh])=>hh.map(h=>{
    const rows=[];
    for(const y of cycle)if(y[1]===Y)for(const d of cycle)if(d[1]===D)rows.push(chart(y,M,d,h));
    const full=rows.filter(r=>includes(br(r),[D,...hh])).length;
    const center=D===2?10:7,accept=D===2?'GH':'CD';
    const open=rows.filter(r=>r.some(t=>accept.includes(t[0])));
    const both=rows.filter(r=>[...accept].every(a=>r.some(t=>a===t[0])));
    return {h,n:rows.length,full,center:h===center?rows.length:0,one:open.length,both:both.length,
      yes:open[0]||null,no:rows.find(r=>!open.includes(r))||null};
  }));
  const clash=(a,b)=>Math.abs(a-b)===6;
  const bind=(a,b)=>(a+b)%12===3;
  const meet=(a,b)=>a!==b&&(a-b)%4===0;
  const pair=(a,b)=>clash(a,b)?'冲':bind(a,b)?'合':meet(a,b)?'会':'其他';
  const path=x.路径.map(([i])=>{
    const [y,m,d,h]=charts[i-1];
    return pair(y,m)+pair(m,d)+pair(d,h);
  });
  assert.deepEqual(path,['冲会合','冲会冲','冲合冲']);
  for(const i of [14,15]){
    const [,m,d,h]=charts[i];
    assert.ok(clash(m,h)&&bind(d,h));
  }
  const region=(a,b)=>1+(b-a+12)%12;
  const tag=n=>['角','续','果'][(n-1)%3];
  const places=x.占位.map(([a,,b,,,c])=>[region(a,b),region(a,c)]);
  assert.deepEqual(places,[[6,12],[12,10],[4,12],[6,6]]);
  assert.deepEqual(places.slice(0,3).map(t=>t.map(tag).join('')),[1,4,5].map(i=>x.方向[i][1]));
  const dates=x.六月.map(t=>t[0]);
  assert.deepEqual(dates,[19,27,29]);
  assert.deepEqual(x.先遇[0].slice(0,2),x.先遇[1].slice(0,2));
  const [a,b,c]=x.争先;
  const races=x.试速.map(([v,w,u])=>{
    assert.ok(v>w&&w>u);
    const t=(b-a)/(v-w),z=(c-b)/(w-u);
    assert.ok(c+u*Math.min(t,z)<30);
    return [t,z,t<z?'水先':t>z?'火先':'同到'];
  });
  assert.deepEqual(races.map(t=>t[2]),['火先','水先','同到']);
  assert.equal(charts.length,18); // 17例，末一例另录异时
  assert.deepEqual(sets.map(s=>s.n),[165,165,0,0,165,60,0,20,5,60,0,30,60,60,60,60,0,30]);
  assert.deepEqual(br(sets[8].first),[4,1,11,4]);
  assert.deepEqual(times.map(t=>[t.n,t.full,t.center,t.one,t.both]),
    [[25,0,0,16,4],[25,0,25,16,4],[25,0,0,16,2],[25,0,25,16,2]]);
  // 第一类起初两对一。出现位置不可先去重。
  for(const [i,key] of [[4,7],[5,3],[6,11],[7,10]])assert.equal(charts[i].filter(b=>b===key).length,2);
  assert.equal(x.对译.length,14);
  for(const t of x.对译){
    assert.ok(t.length===6&&t.every(Boolean));
    for(const id of t[0].split(' '))assert.ok(db.技术.some(r=>r.编号===id));
  }
  const stats={记录:db.技术.length,字段:db.技术.length*db.字段.length,关系:db.连接.length,
    候选关系:db.连接.filter(t=>t.依据==='候选').length,已登记比较:db.比较.length};
  return {统计:stats,盘数:charts.length,sets,times,path,places,races,dates,试换:x.对译.length};
}
module.exports=audit28;
if(require.main===module)console.log(JSON.stringify(audit28(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
