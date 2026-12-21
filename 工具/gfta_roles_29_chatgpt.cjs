'use strict';
// 只复核生成条件、位置关系与各解释的可区分性，不预测事件。
function audit29(db, assert) {
  const x=db.核对资料.专题29,q=db.核对资料.专题26,v=db.核对资料.专题27;
  const G='甲乙丙丁戊己庚辛壬癸',B='子丑寅卯辰巳午未申酉戌亥',A='ABCDEFGHIJ';
  const range=n=>Array.from({length:n},(_,i)=>i),cycle=range(60).map(i=>G[i%10]+B[i%12]);
  const pair=(f,k,j,z)=>G[(A.indexOf(f[G.indexOf(k)%5])+j)%10]+B[z];
  const match=(s,t)=>[...s].every((c,i)=>c==='?'||c===t[i]);
  function solve(s){
    assert.ok(/^(?:[甲乙丙丁戊己庚辛壬癸?][子丑寅卯辰巳午未申酉戌亥?]){4}$/.test(s));
    const [Y,M,D,H]=s.match(/../g),out=[];
    for(const y of cycle.filter(t=>match(Y,t)))for(const m of range(12)){
      const mo=pair(q.年起月,y[0],(m+10)%12,m);if(!match(M,mo))continue;
      for(const d of cycle.filter(t=>match(D,t)))for(const h of range(12)){
        const hr=pair(q.日起时,d[0],h,h);if(match(H,hr))out.push(y+mo+d+hr);
      }
    }
    return out;
  }
  const perms=a=>a.length?a.flatMap((t,i)=>perms(a.filter((_,j)=>j!==i)).map(r=>t+r)):[''];
  const order=[...new Set(perms(x.同柱[0].match(/../g)))],valid=order.filter(s=>solve(s).length);
  assert.equal(order.length,12);assert.equal(valid.length,4);
  const same=valid.filter(r=>r.slice(0,2)===x.同柱[0].slice(0,2)&&r.slice(4,6)===x.同柱[0].slice(4,6));
  assert.deepEqual(same.slice().sort(),x.同柱.slice().sort());
  const rows=x.明位.map(([s])=>solve(s)),counts=rows.map(r=>r.length);
  const offered=x.比对.map(([s])=>solve(s).length);
  const branchSets=rows.slice(4,6).map(rr=>[...new Set(rr.map(s=>s[1]))].join(''));
  const pairs=rows[4].flatMap(u=>rows[5].map(w=>[u,w]));
  assert.ok(pairs.every(([u,w])=>u.slice(2)===w.slice(2)&&u[1]!==w[1]));
  const choices=[...G].filter(c=>solve(c+x.明位[8][0].slice(1)).length);
  const count=solve('庚?乙酉乙???').length;
  const months=[...new Set(solve('丁?壬?丁???').map(s=>s[3]))];
  assert.deepEqual(counts,[36,6,6,6,6,6,6,36,0,36,36,72,36,72,72,36,36,72,36]);
  assert.equal(pairs.length,36);assert.deepEqual(choices,['丁','壬']);
  assert.ok(offered.every(n=>n===1));assert.equal(count,432);assert.deepEqual(months,['子','寅']);
  const idx=x.位置.map(([n])=>db.核对资料.专题28.原盘.find(r=>r[4]===n).slice(0,4));
  const ranks=idx.map((r,i)=>{
    const [,a,c]=x.位置[i],br=j=>r[j-1][1],gap=([j,k])=>Math.abs(br(j)-br(k));
    assert.equal(gap(c),6);
    if(i===0)assert.equal(gap(a),4);else assert.equal((br(a[0])+br(a[1]))%12,3);
    return [a[1]-a[0],c[1]-c[0]];
  });
  assert.deepEqual(ranks,[[3,1],[1,2],[1,2]]);
  const house=(a,z)=>a===null?null:(z-a+12)%12+1;
  const who=(a,h)=>a===null?null:[1,5,4,7,6,4,5,1,3,2,2,3][(a+h-2)%12];
  function pack([a,h,u,w,m]){
    return {roles:[who(a,1),who(a,h)],pos:[u,w,m].map(t=>house(a,t[1])),deg:[u[2],w[2],m[2]],gap:[w[2]-u[2],m[2]-u[2]]};
  }
  const triple=x.三星.map(t=>pack(t.slice(1))),family=x.三条例.concat(x.婚例).map(pack),joins=x.共同.map(pack);
  assert.deepEqual(x.三星[1].slice(3,6),x.三星[2].slice(3,6));
  assert.deepEqual(triple.slice(1,3).map(t=>t.roles),[[5,7],[7,5]]);
  assert.deepEqual(triple.slice(1,3).map(t=>t.pos),[[8,10,8],[11,1,11]]);
  assert.deepEqual(family.map(t=>t.roles),[[4,3],[7,2],[7,2],[4,3],[4,3],[4,3]]);
  assert.deepEqual(family.slice(4).map(t=>t.deg),v.阻断.slice(0,2).map(t=>t.slice(0,3)));
  assert.deepEqual(triple[2].deg,v.阻断[4].slice(0,3));
  const intro=joins.map(t=>t.deg[2]>Math.max(...t.deg.slice(0,2))?'在两端之后':t.deg[2]>t.deg[0]&&t.deg[2]<t.deg[1]?'居中':'另查');
  assert.deepEqual(intro,['在两端之后','居中','居中']);
  const limits=[v.限度[0],(v.限度[0]+v.限度[6])/2,v.限度[6]];
  assert.deepEqual(limits,[8,10,12]);
  const scan=range(30).map(z=>{
    const gap=Math.abs(z-10);
    return {z,gap,inner:10<15&&15<z,inside:limits.map(n=>gap<n),inclusive:limits.map(n=>gap<=n)};
  });
  assert.deepEqual(scan[20].inside,[false,false,true]);assert.deepEqual(scan[20].inclusive,[false,true,true]);
  const speed=x.追及.map(([m,f,s])=>{
    const t1=m>f?1/(m-f):null,t2=m>s?8/(m-s):null,t3=f>s?7/(f-s):null;
    const hit=t1!==null&&t2!==null&&t3!==null&&t1<t2&&t2<t3&&17+s*t2<30;
    return [t1,t2,t3,hit];
  });
  assert.deepEqual(speed.map(r=>r[3]),[false,true,false]);
  const dom=(a,c)=>[2,3,4].includes((c-a+12)%12);
  for(const [u,w] of x.方向)assert.ok(dom(u,w)&&!dom(w,u));
  const all=range(12).map(i=>i+1),loops=[],chains=[];
  for(const a of all)for(const c of all)for(const t of all)if(dom(a,c)&&dom(c,t)){
    if(dom(t,a)&&a<c&&a<t)loops.push([a,c,t]);
    if(!dom(a,t))chains.push([a,c,t]);
  }
  assert.equal(loops.length,4);assert.equal(chains.length,96);
  const groups=t=>t.map(r=>r.slice().sort((a,b)=>a-b).join('-')).sort();
  assert.deepEqual(groups(loops),groups(x.中三合));assert.deepEqual(groups(loops),groups(x.希三角));
  const aligned=[];
  for(const sign of [1,-1])for(const off of range(12)){
    const f=n=>1+(off+sign*(n-1)+12)%12;
    const tr=x.中三合.map(t=>t.map(f));
    assert.deepEqual(groups(tr),groups(x.希三角));
    aligned.push([sign,off,tr.every(r=>dom(r[0],r[1])&&dom(r[1],r[2])),tr]);
  }
  assert.equal(aligned.filter(t=>t[2]).length,12);
  const types=x.希三角.map((group,i)=>{
    const [p,n]=x.托式[i],[u,w]=x.多式[i];
    assert.deepEqual([u[1],u[0],u[2]],w);
    return {group,day:p,night:n,day3:u,night3:w,share:[p.includes(u[0]),n.includes(w[0])],sameLead:p.length===1&&n.length===1&&p[0]===u[0]&&n[0]===w[0]};
  });
  assert.deepEqual(types.map(t=>t.sameLead),[true,true,true,false]);
  assert.ok(types.every(t=>t.share.every(Boolean)));
  for(const [keys,...row] of x.对译){
    assert.ok(row.length===5&&row.every(Boolean));
    for(const id of keys.split(' '))assert.ok(db.技术.some(t=>t.编号===id));
  }
  const stats={记录:db.技术.length,字段:db.技术.length*db.字段.length,关系:db.连接.length,候选关系:db.连接.filter(t=>t.依据==='候选').length,已登记比较:db.比较.length};
  return {统计:stats,valid,same,counts,offered,branchSets,pairs:pairs.length,choices,count,months,idx,ranks,triple,family,joins,intro,limits,scan,speed,loops,nontrans:chains.length,types,aligned,swaps:x.对译.length};
}
module.exports=audit29;
if(require.main===module)console.log(JSON.stringify(audit29(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
