// 在仓库根目录运行 node 工具/gfta_roles_22_chatgpt.cjs
// 原表、编者示例、项目反事实分开。回放检验信息留存，不能代替独立盲译。
'use strict';
const assert = require('node:assert/strict');
const db = require('../研究整理/GFTA_技术图谱_chatgpt.json');
const data = db.核对资料, prev = data.专题21, x = data.专题22, k = x.原表;
const own = data.十二落区主管;
const eq = assert.deepEqual, mod = (a, n) => (a % n + n) % n;
const step = (s,n) => 1 + mod(s-1+n,12), ruler = z => own[z-1];
const sum = a=>a.reduce((u,v)=>u+v,0);
const [Y54,Y55] = k.年度;
const year = prev.三年.find(r=>r.年===1955);
eq([year.表选,year.文用,year.五项[2]],[5,2,2]);
const cases = new Set(db.技术.map(r=>r.编号));
for(const [ids,...rr] of x.对译){
  assert(ids.split(' ').every(t=>cases.has(t)));
  assert(rr.length===5 && rr.every(v=>v.trim()));
}
// 一、保留年位、年职和到达度。两侧分别用逐步计数和绝对度数回绕。
// 同一起点且已换算为相同位移后，才比较区与主管。未比较起算历法。
function signs(z,n){
  while(n-->0) z = z===12 ? 1 : z+1;
  return [z,ruler(z)];
}
function degrees(z,degree,n){
  const point = mod((z-1)*30+degree+n*30,360), at = 1+Math.floor(point/30);
  return [at,ruler(at),point%30];
}
let same=0, lost=0;
for(let z=1;z<=12;z++) for(let n=0;n<12;n++){
  const left=signs(z,n);
  const paths=[...Array(30).keys()].map(d=>degrees(z,d,n));
  for(const p of paths) eq(p.slice(0,2),left);
  same++;
  if(new Set(paths.map(p=>p[2])).size>1) lost++;
}
eq([same,lost],[144,144]);
const ar=x.阿文例;
const replay=ar.原例.map(([z,d,t,r],i)=>{
  const [end,owner,deg]=degrees(z,d,ar.整岁);
  eq([end,deg],[t,r]); if(i===0) eq(owner,ar.主);
  return [z,d,end,deg,i===0?owner:null];
});
eq(prev.起点年例,[replay[0][0],replay[0][1],ar.整岁]);
const [z0,d0,n0,z1,d1]=ar.编者例;
function time(d) {
  const [at,o,v]=degrees(z0,d,n0), gap=mod((z1-at)*30+d1-v,360);
  if(gap<=0 || gap>=30) throw Error('这里只对读段内，不裁决端点');
  return {到达:[at,v],查表主管:o,度差:gap,正文分钟:gap*73*240,编者分钟:gap*487*36};
}
const e=time(d0), f=time(d0+1);
eq([e.到达,e.度差,e.正文分钟,e.编者分钟],[[12,8],7,122640,122724]);
eq([f.到达,f.度差,f.正文分钟,f.编者分钟],[[12,9],6,105120,105192]);
eq(e.查表主管,f.查表主管);
assert.throws(()=>time(d1));
const result={年位:{同区同主:same,无法还原度数:lost,原例:replay,编者例:e,起点加一度:f,两率相差分钟:e.编者分钟-e.正文分钟}};
// 二、从原例表值重建年内各段。公历跨度不等于名义长度，绝不把相邻两表自动接合。
const date = a => Date.parse(a+'T00:00:00Z')/86400000;
const stamp = t=>new Date(t*60000).toISOString().slice(0,16).replace('T',' ');
const dur = id => k.名义日数[k.轮序.indexOf(id)];
const schedules = k.年度.map(a=>{
  const first=mod(k.序位+a.整岁-3,9);
  eq(k.轮序[first],a.首);
  const spans = a.起讫.slice(1).map((s,i)=>[a.起讫[i],s,k.轮序[(first+i)%9]]);
  assert(spans.every(([p,q])=>p<q));
  eq(sum(spans.map(r=>dur(r[2]))),360);
  return spans;
});
const [s54,s55]=schedules;
eq(s54.map(r=>r[2]),[1,8,3,2,4,9,5,6,7]);
eq(s55.map(r=>r[2]),[8,3,2,4,9,5,6,7,1]);
const rows=schedules.flat(), overlap=(table,a,b)=>table.filter(([p,q])=>p<b && q>a);
const lookup=(table,a,b)=>overlap(table,a,b).map(r=>r[2]);
const checks=k.事件列.map(([a,b,stated])=>{
  const matches=overlap(rows,a,b);
  const covered=sum(matches.map(([p,q])=>Math.min(date(q),date(b))-Math.max(date(p),date(a))));
  const all=matches.map(r=>r[2]);
  return {起:a,止前:b,列:stated,可见:all,表外日数:date(b)-date(a)-covered,可相容:all.includes(stated)};
});
eq(checks.map(r=>r.可见),[[4],[9,5],[6,7,8],[8,3],[6],[1]]);
eq(checks.map(r=>r.表外日数),[0,0,1,0,0,20]);
eq(checks.filter(r=>!r.可相容).map(r=>r.起),['1955-08-01']);
const borders=k.年度.map(a=>date(a.起讫.at(-1))-date(a.起讫[0]));
eq(borders,[365,366]);
result.主段={首项:[Y54.首,Y55.首],名义:360,表列跨度:borders,表间空日:date(s55[0][0])-date(s54.at(-1)[1]),逐行:checks};
// 子段累计表和独立时长比例相核。表只写起日，00:00 仅用于示意。
function sub(id) {
  const a=s55.find(p=>p[2]===id), origin=date(a[0])*1440;
  let pos=origin;
  const out=k.子表[id].map(([who,d,h,m],i)=>{
    eq(who,k.轮序[(k.轮序.indexOf(id)+i)%9]);
    const end=origin+1440*d+60*h+m;
    eq(end-pos,dur(who)*dur(id)*4);
    const row=[pos,end,who];pos=end;return row;
  });
  eq(pos-origin,1440*dur(id));return out;
}
const mercury=sub(3).find(r=>r[2]===4);
eq(mercury.slice(0,2).map(stamp),['1955-08-19 00:00','1955-08-25 19:12']);
const april=date('1956-04-07')*1440;
// 事件时刻与起时均可在当日任意分钟，不把日期当精确钟时。
const possibleApril=lookup(sub(6),april-1440,april+1440);
eq(possibleApril,[8]);eq(checks[4].列,6);
const rahuSpring=sub(6).find(r=>r[2]===8);
eq(rahuSpring.slice(0,2).map(stamp),['1956-04-05 10:48','1956-04-08 03:36']);
result.子段={八月子段示意:mercury.slice(0,2).map(stamp),四月子段示意:rahuSpring.slice(0,2).map(stamp),四月七日:possibleApril};
// 另一表的相邻差、身份次序和日期列分开核。禁止用一行巧合更换整列来源。
const series=k.度分.map(([id,d,m])=>[id,d*60+m]).sort((a,b)=>a[1]-b[1]);
const diffs=series.map(([id,q],i)=>[id,q-(series[i-1]?.[1]||0)]);
eq(diffs.map(r=>r[1]),[219,20,138,645,324,58,53,96]);
const denom=sum(diffs.map(t=>t[1]));eq(denom,1553);
const alternate=k.末表.map(([id,dd,until],i)=>{
  eq(dd,diffs.find(v=>v[0]===id)[1]);
  return [k.末表[i-1]?.[2]||'1955-06-11',until,id];
});
const changes=diffs.map(([id],i)=>k.末表[i][0]===id?0:i+1).filter(Boolean);
eq(changes,[6,7]);
const altAug=lookup(alternate,...k.事件列[3].slice(0,2));
const altApr=lookup(alternate,...k.事件列[4].slice(0,2));
eq([altAug,altApr],[[4,3],[2]]);
result.异表={原差:diffs,按分值分日:diffs.map(t=>+(t[1]*365/denom).toFixed(4)),次序有异:changes,八月:altAug,四月七日:altApr};
// 三、同一人再次出现的理由。原始三数计算不读取年主。
const [a1,a2,a3]=k.年点.map(([d,m])=>d*60+m);
assert(a2<a3 && a3<a1+21600);
const point=mod(a1-a2+a3,21600), place=1+Math.floor(point/1800);
const role=k.年点角色, distance=1+mod(place-year.落区[role.起点主管],12);
eq([point,place,ruler(place),distance],[5206,3,role.所求点主管,9]);
eq(role.起点主管,year.五项[2]);eq(role.本命第七,2);
eq([k.另例.年职,k.另例.关系组.length,k.另例.关系组.flat().length],[6,4,5]);
const starts=prev.三起点, fourth=starts.map(q=>step(q,3));
eq(fourth,[9,6,12]);eq(fourth.map(ruler),[3,4,3]);
result.理由={点:[Math.floor(point/60),point%60],主管:ruler(place),关系位:distance,另例:k.另例,三处第四位:fourth,各主:fourth.map(ruler)};
// 四、跨书条件试验，只测输入依赖。未假定任何一组是实盘或已满足当日有力、联系条件。
const roles=x.提名;
eq(roles.日长引.filter(r=>!roles.日印注.includes(r)),['年职']);
eq(roles.日印注.filter(r=>!roles.日长引.includes(r)),['出生']);
const need=Object.fromEntries(Object.entries(roles).map(([n,v])=>[n,['年职','年起点','月职','月起点'].map(t=>v.includes(t))]));
eq(Object.values(need).map(t=>t.map(Number).join('')),['0101','0101','1101','0101','1010']);
const total=7**5, fixed=year.五项[2], others=['移动','分组','昼夜','月起点','日起点'];
const setKey=items=>[...new Set(items)].sort().join('');
const stats={总数:total,长引人名集合变化:0,长引只变兼任:0,印注人名集合变化:0,两支角色值变化:0};
for(let i=0;i<total;i++){
  const context={'年起点':fixed,'出生':year.五项[1]};
  others.forEach((r,j)=>{context[r]=1+Math.floor(i/(7**j))%7;});
  const read=(list,person)=>list.map(r=>r==='年职'?person:context[r]);
  const branches=list=>[year.表选,year.文用].map(o=>read(list,o));
  const [a,b]=branches(roles.日长引),[c,d]=branches(roles.日印注);
  if(a.join('')!==b.join('')) stats.两支角色值变化++;
  if(setKey(a)!==setKey(b)) stats.长引人名集合变化++; else stats.长引只变兼任++;
  if(setKey(c)!==setKey(d)) stats.印注人名集合变化++;
}
eq([stats.两支角色值变化,stats.长引人名集合变化,stats.长引只变兼任,stats.印注人名集合变化],[total,6**5,total-6**5,0]);
result.角色={次序:['年职','年起点','月职','月起点'],需求:need,条件试验:stats};
// 五、显出与成组同达一类用途，但仅存“已起作用”无法回译原出处。
const later=x.后到;
eq(later.显出,[[[3,6],'E'],[[5,6],'D']]);eq(later.成组,[5,[1,9]]);
eq(Object.keys(later.原位),['年','日','时']);
eq(new Set(Object.values(later.原位)).size,3);
result.来源层次=later.原位;
console.log(JSON.stringify(result,null,2));
