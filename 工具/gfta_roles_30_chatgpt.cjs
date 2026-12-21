'use strict';
// 专题30。原表、还原与改换一职的条件试算分列。Node.js 18+，无依赖。
function audit30(db,assert) {
  const eq=(a,b)=>assert.deepStrictEqual(a,b),p=db.核对资料.专题30,q=db.核对资料.专题29,v=db.核对资料.专题21;
  const seq=Array.from({length:12},(_,i)=>i+1),vs=[0,1],add=(a,b)=>(a-1+b+24)%12+1;
  const perm=arr=>arr.length?arr.flatMap(x=>perm(arr.filter(y=>y!==x)).map(t=>[x,...t])):[[]];
  const unique=a=>[...new Set(a)];
  // 两侧独立取值。顺逆由原例决定，不用拟合结果回填方向。
  eq(add(p.后二[0],-2),p.后二[1]);eq([-1,1].map(n=>add(p.前后[0],n)),p.前后.slice(1));
  eq(q.中三合.flat().sort((a,b)=>a-b),seq);
  const 支表=seq.map(支=>{
    const 组=q.中三合.find(r=>r.includes(支)),马=p.驿马[支-1];
    const [生,将,盖]=组;
    eq([add(生,4),add(生,6),add(生,8)],[将,马,盖]);
    eq([add(马,-2),add(马,2),p.华盖[支-1]],[将,盖,盖]);
    return {支,组,马,将,盖};
  });
  const offsets=k=>seq.map(x=>x-1).filter(n=>支表.every(a=>add(a.马,n)===a[k]));
  eq(offsets('将'),[10]);eq(offsets('盖'),[2]);
  const 飞马异读=支表.filter(a=>p.四库飞马.includes(a.支));
  eq(飞马异读.length,4);
  for(const a of 飞马异读)assert(add(p.飞马,-2)!==a.将 && add(p.飞马,2)!==a.盖);
  const stems='甲乙丙丁戊己庚辛壬癸',branches='子丑寅卯辰巳午未申酉戌亥';
  const zhi=g=>branches.indexOf(g[1])+1,gan=g=>stems.indexOf(g[0]);
  const 例=p.四柱.map(t=>{
    const [y,m,d,h]=t.柱,实见=t.柱.map(zhi);
    assert(t.柱.every(g=>gan(g)>=0&&zhi(g)>0&&gan(g)%2===(zhi(g)-1)%2));
    eq(gan(m),(2*gan(y)+2+(zhi(m)+9)%12)%10);eq(gan(h),(2*gan(d)+zhi(h)-1)%10);
    const 年=支表[zhi(y)-1],日=支表[zhi(d)-1];
    eq(年.马,t.马);eq(t.马,t.禄);assert(日.马!==年.马);
    const 齐=年.组.every(x=>实见.includes(x));assert(!齐);
    return {实见,齐,年马:年.马,日马:日.马,见马:实见.includes(年.马)};
  });
  eq(例.map(t=>t.见马),[false,true]);
  for(const [a,b] of p.卯人)eq(支表[zhi(a)-1].盖,zhi(b));
  // 依四组三主的一般表。特附项不抹掉，也不强塞作第四个名次。
  eq(p.直取,v.分组昼夜);
  const 格=seq.flatMap(座=>vs.map(夜=>{
    const g=(座-1)%4,k=Math.floor((座-1)/4),序=q.多式[g][夜];
    const 直取=p.直取[座-1][夜],三职=p.当班常任[座-1];
    eq(三职,p.比鲁尼[g]);eq(序,[三职[夜],三职[1-夜],三职[2]]);
    eq(unique(序).length,3);eq(序[k],直取);
    const 二人=[三职[夜],三职[2]],可能=二人.includes(直取);
    eq(可能,k!==1);
    return {座,夜,序,次:k+1,直取,二人,可能,托:q.托式[g][夜]};
  }));
  const 排列=[];
  for(const 组 of perm([0,1,2,3]))for(const 秩 of perm([0,1,2]))for(const 倒置 of vs){
    const 符合=格.filter(t=>q.多式[组[(t.座-1)%4]][t.夜^倒置][秩[t.次-1]]===t.直取).length;
    排列.push({组,秩,倒置,符合});
  }
  const 满配=排列.filter(t=>t.符合===格.length);
  eq(满配.length,2);eq(满配.filter(t=>!t.倒置).length,1);
  eq(unique(p.直取.map(row=>row.join(','))).length,12);
  const 排除=格.filter(t=>!t.可能);eq(排除.map(t=>t.座),[5,5,6,6,7,7,8,8]);
  eq(格.filter(t=>t.直取===t.序[0]).length,8);
  const water=格.filter(t=>t.座===4),fixed=pairs=>pairs[0].filter(x=>pairs[1].includes(x));
  eq(fixed(water.map(t=>t.托)),[1]);eq(fixed(water.map(t=>t.二人)),[7]);
  eq(water[1].托.slice().sort(),water[1].二人.slice().sort());
  eq(p.例盘.map(t=>t.主管),[q.多式[0][0],q.多式[3][1]]);
  eq(p.例盘.map(t=>t.角位.filter(Boolean).length),[2,3]);
  // 反事实只改变第四项的产生办法。三年表没有平手，无人有照或同分即停止，不用猜选。
  const 年表=v.三年.map(t=>{
    const rec=格.find(r=>r.座===t.起点&&r.夜===Number(!t.昼));
    eq(rec.直取,t.五项[3]);
    const 分={...t.分,...p.增补分[t.年]};
    const select=pool=>{
      assert(pool.length>0&&pool.every(k=>Number.isInteger(分[k])));
      const high=Math.max(...pool.map(k=>分[k])),a=pool.filter(k=>分[k]===high);
      eq(a.length,1);return a[0];
    };
    const run=k=>{
      const 五项=t.五项.slice();五项[3]=k;
      const 有照=unique(五项).filter(i=>!v.无照位.includes(add(t.落区[i],1-t.起点)));
      return {五项,有照,所取:select(有照)};
    };
    const 原=run(rec.直取),改提=select(rec.二人),改=run(改提);
    eq(原.有照,t.有照);eq(原.所取,t.表选);
    assert(改提!==rec.直取);eq(改.所取,t.表选);
    return {年:t.年,座:t.起点,夜:rec.夜,直取:rec.直取,二人:rec.二人,分,改提,原,改,文用:t.文用};
  });
  eq(年表.map(t=>t.改提),[5,4,3]);eq(年表.map(t=>t.改.有照),[[7],[5,2,4],[7,3,5]]);
  eq(年表.map(t=>t.改.所取),[7,5,7]);eq(年表.map(t=>t.文用),[7,2,7]);
  return {统计:{支位核对:支表.length,复原格:格.length,排除格:排除.length,遍历:排列.length,提名变化:年表.filter(t=>t.直取!==t.改提).length,表选变化:年表.filter(t=>t.原.所取!==t.改.所取).length},支表,例,格,满配,年表};
}
module.exports=audit30;
if(require.main===module)console.log(JSON.stringify(audit30(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
