"use strict";
// 专题 19｜node 工具/gfta_roles_19_chatgpt.cjs
// 不访问网络或改写数据。原始规则、取值及研究者的对照设计见专题 19。
// 圆周主管表编号 1..7 为火、土、木、水、金、日、月。抽象选任实验另以 0..6 编号。
// U 移动点，G 分组，L 昼夜，B 出生起点，Y M D 年月日起点，W Q E 年月日当选者。
function investigate(B) {
  "use strict";
  const t=B["专题19"], eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const assert=(ok,why)=>{if(!ok)throw new Error(why)};
  const indices=n=>Array.from({length:n},(_,i)=>i), total=a=>a.reduce((x,y)=>x+y,0);
  const sorted=a=>a.slice().sort();
  const gap=(a,b)=>a.filter(x=>!b.includes(x));
  assert(eq(sorted(t.日短),sorted([...t.月六,'D'])),"短列与月列");
  assert(eq(gap(t.日短,t.日长),['B'])&&eq(gap(t.日长,t.日短),['W']),"换职");
  const pairs=t.年度两例.map((row,i)=>{
    const src=B.选任示例[i];
    assert(src.数据.find(q=>q[0]===src.任职)[1]===row.W,"年任");
    for(const [,id,n] of src.数据)assert(Object.keys(row).filter(k=>k!=='W'&&row[k]===id).length===n,"原职数");
    return [row.B,row.W,row.Y,row.U];
  });
  // 固定 B=0, W=1 互异，对共同六职的任职者穷举，允许兼任。
  const changed=[0,0,0,0];
  for(let n=0;n<7**6;n++){
    let x=n,bits=0;
    for(let j=0;j<6;j++,x=Math.floor(x/7)){let z=x%7;if(z<2)bits|=1<<z}
    changed[bits]++;
  }
  assert(eq(changed,[5**6,6**6-5**6,6**6-5**6,7**6-2*6**6+5**6]),"兼任分类");
  const witness={U:2,G:3,L:4,Y:5,M:6,D:2,B:0,W:1,Q:4};
  const call=(list,w)=>list.map(k=>w[k]), test=list=>{
    const a=call(list,witness).filter(x=>x===0||x===1);
    assert(a.length===1,"唯一");return [a[0],call(t.合看,{...witness,E:a[0]})]
  };
  const fixed={...witness,E:2};
  const perturb=["B","W","M","Q"].map(k=>[k,...[t.日短,t.日长,t.合看].map(list=>
    !eq(call(list,fixed),call(list,{...fixed,[k]:3})))]);
  // 位置从1计。第 j 个整度开段在配对区内反向为第 29-j 个，j 从0计。
  const Z=indices(12), D=indices(30);
  const grid=table=>table.map(row=>row.flatMap(([id,w])=>Array(w).fill(id)));
  const widths=table=>indices(5).map(i=>total(table.flat().map(([p,w])=>p===i+1?w:0)));
  function rotated(night){
    const gr=t.四组轮换.map(q=>night?q.slice().reverse():q);
    return Z.map(z=>gr.slice(z%4).concat(gr.slice(0,z%4)).flat().map((p,i)=>[p,t.位置定宽[i]]))
  }
  const chd=rotated(false),chn=rotated(true);
  assert(eq(widths(chd),[69,78,72,66,75])&&eq(widths(chn),[69,66,72,78,75]),"四组总度");
  const tableP=t.另表, variants=[0,4].map(i=>{
    const a=JSON.parse(JSON.stringify(tableP));a[6][i][0]=1;
    assert(eq(widths(a),t.另表总数),"总度对照");return a;
  });
  const alt = Z.map(z=>z%2 ? B.T13.slice().reverse() : B.T13);
  const lookup={奇偶反排:alt,T19:B.T19,T22:B.T22,序固定等宽:B.T19.map(r=>r.map(([p])=>[p,6])),
    次固定等宽:B.T22.map(r=>r.map(([p])=>[p,6])),四组昼:chd,四组夜:chn,
    另表所见:tableP,另表首改:variants[0],另表末改:variants[1]};
  function measure(a){
    const u=grid(a);assert(u.length===12&&u.every(r=>r.length===30),"总长");
    const matrix=Z.map(z=>Z.map(y=>total(D.map(j=>+(u[z][j]===u[y][29-j])))));
    const byAxis=Z.map(c=>total(Z.map(z=>matrix[z][(c-z+22)%12])));
    assert(byAxis.every(Number.isInteger),"反射下标");const peak=Math.max(...byAxis), best=Z.filter(c=>byAxis[c]===peak);
    const lines=[[1,8],[2,7],[3,6],[4,5],[9,12],[10,11]];
    const pieces=lines.map(([z,y])=>2*matrix[z-1][y-1]);
    assert(total(pieces)===byAxis[9],"分解");
    return {matrix,report:{按余数:byAxis,最高:best,峰值:peak,余九贡献:pieces}};
  }
  const results=Object.fromEntries(Object.entries(lookup).map(([k,a])=>[k,measure(a)]));
  const review=Object.fromEntries(Object.entries(results).map(([k,x])=>[k,x.report]));
  assert(review.T19.按余数[9]===88&&review.T22.按余数[9]===76,"前期复算");
  // 只调整第三或第九行。
  const swaps=[[],[3],[9],[3,9]].map(z=>measure(B.T19.map((r,i)=>z.includes(i+1)?B.T22[i]:r)).report.按余数[9]);
  // 在不重复的六对中计算。每对先计一侧再乘二。
  const m1=results.T19.matrix,m2=results.T22.matrix;
  const scopes=Array.from({length:3},()=>({配法:0,甲达标:0,乙达标:0,同时达标:0,甲最高:0,乙最高:0}));
  function visit(rest,a,b,cross,fixed){
    if(!rest.length){
      for(let k=0;k<3;k++)if(k===0||k===1&&cross||k===2&&cross&&fixed){
        let r=scopes[k];r.配法++;r.甲达标+=+(a>=88);r.乙达标+=+(b>=76);
        r.同时达标+=+(a>=88&&b>=76);
        r.甲最高=Math.max(r.甲最高,a);r.乙最高=Math.max(r.乙最高,b);
      }
      return;
    }
    const [x,...remain]=rest;
    for(const y of remain)visit(remain.filter(v=>v!==y),a+2*m1[x][y],b+2*m2[x][y],
      cross&&(x+y)%2===1,fixed||(x===3&&y===4));
  }
  visit(Z,0,0,true,false);
  assert(eq(scopes.map(s=>s.配法),[10395,720,120]),"配对数");
  // 固定配对和切点。对每对第二行的五位主管置换标签，甲乙两表使用同一替换。
  function perms(arr){return !arr.length?[[]]:arr.flatMap(x=>perms(arr.filter(y=>y!==x)).map(a=>[x,...a]))}
  const pm=perms(indices(5)), lines=[[1,8],[2,7],[3,6],[4,5],[9,12],[10,11]];
  const tables=[grid(B.T19),grid(B.T22)];
  let counter=new Map([[0,1]]);
  for(const [z,y] of lines){
    const ways=new Map(), step=new Map();
    for(const per of pm){
      const [a,b]=tables.map(u=>2*total(D.map(j=>+(u[z-1][j]===per[u[y-1][29-j]-1]+1))));
      const v=a*1000+b;
      ways.set(v,(ways.get(v)||0)+1);
    }
    for(const [k,n] of counter)for(const [v,q] of ways)step.set(k+v,(step.get(k+v)||0)+n*q);
    counter=step;
  }
  const dist={总数:0,甲:0,乙:0,同时:0};
  for(const [key,n] of counter){
     const a=Math.floor(key/1000)>=88,b=key%1000>=76;
     dist.总数+=n;if(a)dist.甲+=n;if(b)dist.乙+=n;if(a&&b)dist.同时+=n;
  }
  assert(dist.总数===120**6,"逐对置换总数");
  // 统一改变段次，保留主管顺序只换宽度，或只换次序保留各位置宽度。按排列计，含同值。
  const controls=[0,1].map(what=>{
    const r={各表达标:[0,0],两表达标:0,余九均居首:0,余九均独占首位:0};
    for(const p of pm){
      const two=[B.T19,B.T22].map(table=>measure(table.map(row=>row.map(([id,w],i)=>
        what===0?[id,row[p[i]][1]]:[row[p[i]][0],w]))).report);
      const pass=two.map((u,i)=>u.按余数[9]>=[88,76][i]);
      pass.forEach((flag,i)=>r.各表达标[i]+=+flag);
      r.两表达标+=+pass.every(Boolean);
      r.余九均居首+=+two.every(u=>u.最高.includes(9));
      r.余九均独占首位+=+two.every(u=>eq(u.最高,[9]));
    }
    return r
  });
  assert(eq(swaps,[88,76,88,76]),"第三与第九区");
  assert(eq(scopes.map(s=>s.同时达标),[575,63,18]),"不同配对限制");
  assert(eq(controls.map(x=>x.余九均独占首位),[4,8]),"宽度与次序");
  assert(eq(review.四组昼,review.四组夜),"换名后曲线");
  assert(dist.同时===748118122457,"逐对换名");
  assert(eq(perturb,[["B",true,false,false],["W",false,true,true],["M",true,true,false],["Q",false,false,true]]),"直接读取");
  assert(eq([test(t.日短)[0],test(t.日长)[0]],[0,1]),"异选反例");
  // 同一位置直接比较，独立于反向配对检验。
  const direct = Z.map(z=>total(D.map(j=>+(tables[0][z][j]===tables[1][z][j]))));
  assert(eq(B.T19.map(r=>r.map(p=>p[1])),B.T22.map(r=>r.map(p=>p[1]))),"逐段的宽度");
  assert(total(direct)===340&&direct[2]===19&&direct[8]===21,"逐度比较");
  assert(eq(review.奇偶反排.最高,[1,3,5,7,9,11])&&review.奇偶反排.峰值===360,"奇偶反排只辨奇偶");
  // 固定两个年度案例给出的六个值，假设日层沿用其身份，另填月、日起点。
  // 这是名单辨识度的条件实验，非对真实日盘的重建。
  const counts = t.年度两例.map(row=>{
    const out={去重相同:0,保留次数相同:0,总数:0};
    for (let M=1;M<=7;M++) for (let D=1;D<=7;D++){
      const assigned={...row,M,D};
      const [x,y]=[t.日短,t.日长].map(list=>sorted(call(list,assigned)));
      out.总数++;out.去重相同+=+eq([...new Set(x)],[...new Set(y)]);
      out.保留次数相同+=+eq(x,y);
    }
    return out;
  });
  assert(eq(counts.map(r=>[r.去重相同,r.保留次数相同]),[[49,49],[13,0]]),"双例条件检验");
  return {两例条件推演:counts,两表同位同主:direct,逐对换名:dist,全表只换宽和只换序:controls,两例出生年任年初移动:pairs,兼任分类:changed,唯一联系者示例:[test(t.日短),test(t.日长)],直接调用:perturb,各表:review,换行:swaps,另表总宽:widths(tableP),六对对照:scopes}
}

if (require.main === module) {
  const db = require("../研究整理/GFTA_技术图谱_chatgpt.json");
  console.log(JSON.stringify(investigate(db.核对资料), null, 2));
}
module.exports = { investigate };
