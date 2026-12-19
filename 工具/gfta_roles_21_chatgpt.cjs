'use strict';
// 复核给定文本与盘面。选任表、后文、跨书反事实、抽象顺序试验保持分列。
// Node.js 18+，无依赖。输入仅为同一提交的 GFTA 图谱。
const fs = require('node:fs'), path = require('node:path'), assert = require('node:assert/strict');
const db = JSON.parse(fs.readFileSync(path.join(__dirname,'../研究整理/GFTA_技术图谱_chatgpt.json'),'utf8'));
const p = db.核对资料.专题21, ruler = z=>db.核对资料.十二落区主管[z-1];
const mod=(x,m)=>((x%m)+m)%m, step=(z,n)=>1+mod(z-1+n,12), rel=(origin,z)=>1+mod(z-origin,12);
const aspect=(o,z)=>!p.无照位.includes(rel(o,z));
const eq=(a,b)=>assert.deepStrictEqual(a,b), out={};
function perm(a) {
  if(!a.length) return [[]];
  return a.flatMap((v,i)=>perm(a.filter((_,j)=>j!==i)).map(b=>[v,...b]));
}
const permutations=perm(['分','职','照']);
const trace=p.三年.map(t=>{
  const z=step(p.出生区,t.整年);
  eq(t.光区,t.落区[t.昼?6:7]);
  const list=[ruler(z),ruler(p.出生区),ruler(t.起点),p.分组昼夜[t.起点-1][t.昼?0:1],ruler(t.光区)];
  eq(list,t.五项);
  const people=[...new Set(list)], candidates=people.filter(k=>aspect(t.起点,t.落区[k]));
  eq(candidates,t.有照);
  const grade=k=>({分:t.分[k],职:list.filter(q=>q===k).length,照:4-p.联系次序.findIndex(row=>row.includes(rel(t.起点,t.落区[k])))});
  const winner=order=>{
    let pool=candidates.slice();
    for(const v of order) {
      const peak=Math.max(...pool.map(k=>grade(k)[v]));
      pool=pool.filter(k=>grade(k)[v]===peak);
    }
    assert.equal(pool.length,1);
    return pool[0];
  };
  const chosen=winner(['分']);eq(chosen,t.表选);
  const tests=permutations.map(a=>[a.join(''),winner(a)]);
  return {年:t.年,移动区:z,移动主:list[0],五项:list,联系:candidates,按表:chosen,后文:t.文用,全组最高:people.reduce((a,b)=>t.分[a]>t.分[b]?a:b),六序:Object.fromEntries(tests)};
});
out.三年=trace;
eq(trace.map(t=>t.移动主),[1,5,4]);eq(trace.map(t=>t.按表),[7,5,7]);eq(trace.map(t=>t.后文),[7,2,7]);
eq(trace.map(t=>t.全组最高),[5,5,7]);
out.六序对照=['按表','后文'].map(k=>permutations.map(a=>a.join('')).filter(a=>trace.every(t=>t.六序[a]===t[k])));
eq(out.六序对照.map(v=>v.length),[2,4]);
out.移动主吻合=['按表','后文'].map(k=>trace.filter(t=>t.移动主===t[k]).length);
eq(out.移动主吻合,[1,0]);
const y=p.第二表异读; eq(y.土星分[1],4*y.土星分[0]);eq(y.金星分[1],4*y.金星分[0]+3);
eq(p.第三表异读.月金原总分百分位.map(n=>Math.round(n/4)),[1298,1192]);
eq(p.第三表异读.摘要人选.filter(k=>!trace[2].五项.includes(k)),[3]);
// 仅在三例已有条件下检查 Charak 入口，不替其他局面填规则。
const t56=p.三年[2];
assert(t56.昼 && t56.起点!==4 && trace[2].全组最高===7);
const rest=trace[2].联系.filter(k=>k!==7); eq(rest,[5]);
out.冻结名单换规则={原书:trace[2].按表,递补:rest[0],独照触发:rest.length===0};
const seconds=([z,d,m,s])=>d*3600+m*60+s;
function screen(t,loc) {
  const m=loc[7], candidates=[];
  for(let k=1;k<=6;k++) {
    const a=loc[k]; eq(a[0],t.落区[k]);
    const diff=seconds(a)-seconds(m);
    if(!aspect(m[0],a[0])||diff<=0)continue;
    const limit=1800*(p.试算半径度[k]+p.试算半径度[7]);
    assert(Number.isFinite(limit));
    if(diff<=limit)candidates.push({人:k,角秒:diff,照:aspect(t.起点,a[0]),原列:t.五项.includes(k),一度内:diff<=3600,分:t.分[k]});
  }
  return candidates.sort((a,b)=>a.角秒-b.角秒);
}
const a54=screen(p.三年[0],p.一九五四),a56=screen(t56,p.一九五六);
eq(a54.map(a=>[a.人,a.角秒,a.照]),[[4,591,false],[6,22426,true],[5,30973,false]]);
eq(a56.map(a=>[a.人,a.角秒,a.照]),[[5,7140,true]]);
out.首末关系=[a54,a56];out.水星另读秒=seconds(p.四号另读)-seconds(p.一九五四[7]);eq(out.水星另读秒,602);
function choose(a) {
  const lit=a.filter(t=>t.照), strong=x=>x.slice().sort((i,j)=>j.分-i.分)[0]?.人??null;
  return [a[0]?.人??null,strong(a),lit[0]?.人??null,strong(lit)];
}
out.首年试筛=choose(a54);eq(out.首年试筛,[4,4,6,6]);
eq(choose(a54.filter(t=>t.原列&&t.照)),[null,null,null,null]);
eq([ruler(p.一九五六[7][0]),a56[0].人,t56.文用],[4,5,7]);
const arc=([z,d,m])=>(z-1)*1800+d*60+m, circle=360*60;
function apply(o,sat,sun) {
  const len=mod(sun-sat,circle),pos=mod(o-sat,circle);
  assert(len&&pos&&pos!==len);
  const raw=mod(o+len,circle),corrected=mod(raw+(pos>len?1800:0),circle);
  return [raw,corrected,mod(raw+1800,circle)];
}
const zone=m=>1+Math.floor(m/1800);
const pretty=m=>Math.floor(m/60)+'°'+String(m%60).padStart(2,'0')+'′';
out.三图=p.三图.map(t=>{
  const [o,a,b]=[t.起点,t.土,t.日].map(arc), v=apply(o,a,b), q=apply(o,b,a);
  const fits=m=>(!t.表区||zone(m)===t.表区)&&(!t.表主||ruler(zone(m))===t.表主);
  eq(zone(v[0]),t.文区);assert(fits(v[1]));
  return {图:t.图,弧外:v[0]!==v[1],夜:v.map(pretty),昼:q.slice(0,2).map(pretty),夜区:v.map(zone),昼区:q.slice(0,2).map(zone),合表:[...v,...q.slice(0,2)].map(fits),合文:[...v,...q.slice(0,2)].map(m=>zone(m)===t.文区)};
});
out.三图各法符合=['合文','合表'].map(k=>Array.from({length:5},(_,i)=>out.三图.filter(t=>t[k][i]).length));
eq(out.三图各法符合[0].slice(0,3),[3,1,0]);eq(out.三图各法符合[1].slice(0,3),[1,3,2]);
out.已过两例=p.三图.filter(t=>t.月).map(t=>{
  const delta=arc(t.彼)%1800-arc(t.月)%1800;
  assert(aspect(t.彼[0],t.月[0])&&delta<0&&delta>-60);
  return [t.图,delta,ruler(t.月[0]),t.对方,t.取??t.暂取];
});eq(out.已过两例,[['1a',-31,4,4,4],['1c',-5,1,3,4]]);
out.重数=p.三起点.map(z=>[z,...[3,9].flatMap(i=>[step(z,i),ruler(step(z,i))])]);
eq(out.重数,[[6,9,3,3,4],[3,6,4,12,3],[9,12,3,6,4]]);
let [oz,od,n]=p.起点年例;out.直接取主=[step(oz,n),od,ruler(step(oz,n))];eq(out.直接取主,[1,17,1]);
const g=p.多路例;out.多路=g.来源.map((x,i)=>[x,step(x,g.年次-1),g.接收者[i]]);
eq(out.多路.map(x=>x[1]),g.接收区);eq(out.多路.map(x=>ruler(x[1])),[7,7,4,1]);
// 抽象顺序，非星历与独立同分布的发生率。列序为近、强、照后近、照后强。
function enumerate(n) {
  const orders=perm(Array.from({length:n},(_,i)=>i)),h=Array(n+1).fill(0);
  const grid=Array.from({length:4},()=>Array(4).fill(0));
  for(const near of orders)for(const strong of orders)for(let mask=1;mask<(1<<n);mask++) {
    const ok=i=>mask&(1<<i);
    const v=[near[0],strong[0],near.find(ok),strong.find(ok)];
    h[new Set(v).size]++;
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)grid[i][j]+=Number(v[i]!==v[j]);
  }
  return {人数:n,总计:h.reduce((a,b)=>a+b),互异数分布:h.slice(1),四异:h[4]||0,两两不同:grid};
}
out.穷举=[2,3,4].map(enumerate);eq(out.穷举.map(x=>[x.总计,x.四异]),[[12,0],[252,0],[8640,216]]);
out.区分例=choose(p.抽象区分例.map(([人,角秒,分,照])=>({人,角秒:角秒*60,分,照})).sort((a,b)=>a.角秒-b.角秒));eq(out.区分例,['A','B','C','D']);
console.log(JSON.stringify(out,null,2));
