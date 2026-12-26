'use strict';
// GFTA 31　Node.js 18+ 仅用标准库。转录值、派别读法、反事实和模拟逆推分列。
function proof31(db,assert){
 const eq=(a,b)=>assert.deepStrictEqual(a,b), C=db.核对资料, p=C.专题31, D=C.十二落区主管;
 const ints=n=>Array.from({length:n},(_,i)=>i), sum=v=>v.reduce((s,x)=>s+x,0), uniq=a=>Array.from(new Set(a));
 const gcd=(u,v)=>v?gcd(v,u%v):u, same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const W=p.主权,B=p.异权,N=[...W.slice(0,4),0],U=[1,1,1,1,1];
 const score=(row,w)=>{const out={};row.forEach((x,i)=>{if(x)out[x]=(out[x]||0)+w[i]});return out};
 const top=m=>{let ids=Object.keys(m).map(Number),n=Math.max(...Object.values(m));return ids.filter(k=>m[k]===n)};
 const won=(x,w)=>top(score(x,w)), single=a=>a.length===1;
 // 给定一处，只给当班的第一三分主计分。埃及界、十度面按左闭右开分列。
 const grid=[];
 for(const j of ints(12)){
   const bounds=C.T19[j].flatMap(([n,d])=>Array(d).fill(n));eq(bounds.length,30);
   for(const night of [0,1])for(const d of ints(30)){
     const roles=[D[j],p.擢升[j],C.专题29.多式[j%4][night][0],bounds[d],p.面序[(j*3+Math.floor(d/10))%7]];
     const [a,b,f,c]=[W,B,N,U].map(w=>won(roles,w));
     grid.push({at:[j+1,night,d],roles,a,b,f,c});
   }
 }
 const at=([s,n,d])=>grid[((s-1)*2+n)*30+d];
 const ar=at([1,0,4]);eq(ar.roles,p.白羊五);eq(score(ar.roles,W),p.原分);eq(ar.b,[1,6]);eq(ar.c,[1,6]);
 // 合并连续且五职均相同的度段。长度合计须保留，不能逐段等权。
 let runs=[];for(let row of grid){
   let prev=runs.at(-1);
   if(!prev||row.at[2]===0||!same(row.roles,prev.roles))runs.push({...row,end:row.at[2]+1});
   else prev.end++;
 }
 eq(runs.reduce((n,r)=>n+r.end-r.at[2],0),720);
 const count=k=>[1,2,3,4,5].map(n=>grid.filter(t=>t[k].length===n).length);
 const loss=k=>{
   const t=grid.filter(v=>!same(v.a,v[k]));
   return [t.length,t.filter(v=>single(v.a)&&!single(v[k])).length,t.filter(v=>!single(v.a)&&single(v[k])).length,t.filter(v=>single(v.a)&&single(v[k])).length,t.filter(v=>!single(v.a)&&!single(v[k])).length];
 };
 eq(count('a'),[610,100,10,0,0]);eq(count('b'),[630,80,10,0,0]);eq(loss('b'),[48,14,34,0,0]);
 eq(loss('f'),[79,25,44,0,10]);eq(loss('c'),[328,163,66,89,10]);
 const exceptions=grid.filter(t=>single(t.a)&&!t.roles.slice(0,2).includes(t.a[0]));
 eq(exceptions.map(t=>t.at),[...ints(3).map(i=>[4,0,7+i]),...ints(8).map(i=>[12,1,20+i])]);
 for(const t of exceptions){eq(uniq(t.roles.slice(2)).length,1);eq(t.f.length,2)}
 // 把实际遇到的五职归属方式与所有抽象分配分开。0 为无擢升主，首职非空。
 function pattern(a){let names=uniq(a.filter(Boolean));return a.map(i=>i?names.indexOf(i)+1:0).join('')}
 let all=new Map();
 function visit(a,num){
   if(a.length===5){all.set(pattern(a),a);return}
   if(a.length===1)visit([...a,0],num);
   for(let i=1;i<=num+1;i++)visit([...a,i],Math.max(num,i));
 }
 visit([1],1);
 const actual=uniq(grid.map(t=>pattern(t.roles))),flips=[];
 for(const [k,x] of all){let a=won(x,W),b=won(x,B);if(single(a)&&single(b)&&a[0]!==b[0])flips.push(k)}
 eq([actual.length,all.size],[44,67]);eq(flips.slice().sort(),['12122','12212']);
 assert(flips.every(k=>!actual.includes(k)));
 // 逆向实验。保留完整并列集合。只要求拟合独胜格时仍要求独胜。
 let obs=actual.map(key=>{let r=all.get(key);return {r,y:won(r,W)}});
 const singles=obs.filter(v=>v.y.length===1),ties=obs.filter(v=>v.y.length!==1);
 const probes=p.逆推格.map(t=>at(t));
 const rows=probes.flatMap(({a,roles})=>a.slice(1).map(k=>roles.map(v=>Number(v===a[0])-Number(v===k))));
 function rank(matrix){
   let m=matrix.map(a=>a.slice()),q=0;
   for(let j=0;j<5;j++){
     let k=m.findIndex((a,i)=>i>=q&&a[j]!==0);if(k<0)continue;
     [m[k],m[q]]=[m[q],m[k]];
     for(let i=q+1;i<m.length;i++){let u=m[i][j],v=m[q][j];m[i]=m[i].map((x,l)=>v*x-u*m[q][l])}q++;
   }
   return q;
 }
 eq(rank(rows),4);assert(rows.every(row=>sum(row.map((x,i)=>x*W[i]))===0));
 function fits(obs,w){
   return obs.every(({r,y})=>{
     let s=[0,0,0,0,0,0];for(let j=0;j<5;j++)s[r[j]]+=w[j];
     let v=s[y[0]];for(let j=1;j<=5;j++)if(s[j]>v||((s[j]===v)!==y.includes(j)))return false;
     return true;
   });
 }
 const sols=[[],[],[]], limits=10;
 for(let code=0;code<limits**5;code++){
   let w=ints(5).map(j=>1+Math.floor(code/limits**j)%limits);
   if(fits(singles,w)){sols[0].push(w);if(fits(ties,w))sols[1].push(w)}
   if(rows.every(r=>r.reduce((n,x,i)=>n+x*w[i],0)===0))sols[2].push(w);
 }
 const reduced=l=>uniq(l.map(w=>w.map(x=>x/w.reduce(gcd)).join(':')));
 eq(reduced(sols[1]),[W.join(':')]);eq(sols[2],sols[1]);assert(sols[0].length>sols[1].length);
 const inverse={矩阵:rows,秩:rank(rows),范围上限:limits,穷举:limits**5,解数:sols.map(a=>a.length),比例数:sols.map(a=>reduced(a).length),全解:sols[1],只看独胜另解:sols[0].find(a=>!fits(ties,a))};
 return {段:runs,首位:[count('a'),count('b'),count('f'),count('c')],变化:[loss('b'),loss('f'),loss('c')],例外:exceptions.length,实有:actual.length,抽象:all.size,互换:flips,逆推:inverse};
}

function k31(db,assert){
 const eq=(x,y)=>assert.deepStrictEqual(x,y),c=db.核对资料,p=c.专题31,z=c.专题21;
 const uniq=a=>Array.from(new Set(a)),sum=a=>a.reduce((x,y)=>x+y,0);
 const 余差=[],年表=z.三年.map((t,i)=>{
   const a=p.原表百分位[i];eq(a.length,7);assert(a.every(r=>r.length===7));
   const rec={};
   for(let [col,id] of p.表列.entries()){
     const rows=a.map(r=>r[col]),s=rows.slice(0,5),total=sum(s);
     eq(total,rows[5]);assert(s.every((x,j)=>x>=0&&x<=p.上限[j]*100));
     for(const j of [0,2,3,4])assert([25,50,75,100].includes(s[j]/p.上限[j]));
     const v=rows[6];if(id in t.分)eq(v,t.分[id]);
     if(Math.abs(4*v-total)>3)余差.push([t.年,id,total,v,4*v-total]);
     rec[id]={分项:s,总:total,折:v,职:t.五项.filter(k=>k===id).length};
   }
   const names=uniq(t.五项),elig=names.filter(k=>!z.无照位.includes(1+(t.落区[k]-t.起点+12)%12));
   eq(elig,t.有照);
   for(const k of elig){
     let sign=t.落区[k],place=1+(sign-t.起点+12)%12,male=p.阳类.includes(k);
     const flags=[place===p.第一处[k],c.十二落区主管[sign-1]===k||p.擢升[sign-1]===k,p.阴位.includes(place)!==male,t.昼===male];
     rec[k].喜项=flags.map(v=>v?5:0);rec[k].喜=sum(rec[k].喜项);eq(rec[k].喜,p.喜力[t.年][k]);
   }
   const rules=[r=>r.折,r=>r.总,r=>r.折*r.职,r=>r.职,r=>r.折+100*r.喜,r=>r.总+100*r.喜,r=>r.总+400*r.喜];
   function run(f){const max=Math.max(...elig.map(k=>f(rec[k])));return elig.filter(k=>f(rec[k])===max)}
   const 各法=rules.map(run);eq(各法[0],[t.表选]);eq(各法[1],[t.表选]);
   const 多职优先=各法[3].filter(k=>rec[k].折===Math.max(...各法[3].map(q=>rec[q].折)));eq(多职优先,[t.文用]);
   return {多职优先,年:t.年,表选:t.表选,文用:t.文用,有照:elig,名单:names,逐人:rec,各法};
 });
 eq(余差,[[1955,6,3990,989,-34]]);
 eq(年表.map(r=>r.各法),[[[7],[7],[7],[7],[7],[7],[7]],[[5],[5],[2],[2],[2],[5],[2]],[[7],[7],[7],[7,5],[7],[7],[7]]]);
 const a=年表[1].逐人;
 eq([a[5].总-a[2].总,a[5].折-a[2].折,a[2].喜-a[5].喜],[1995,498,5]);
 eq([a[5].折+a[5].喜*100,a[2].折+a[2].喜*100],[2710,2712]);
 eq([a[5].总+a[5].喜*400,a[2].总+a[2].喜*400],[10843,10848]);
 // 构造例，用以区分三种都能给出土星的解释。所列三人同样有照。第五项另属无照者。同职时再按原分。
 const 反例=[[1500,1,0],[600,2,0],[1000,1,10]];
 const winners=[r=>r[1],r=>r[0]*r[1],r=>r[0]+r[2]*100].map(f=>{
   const s=反例.map(f);return s.indexOf(Math.max(...s))
 });
 // 15、12、10，乘职数时甲15最高，加喜力后丙20最高，按职数乙2最高。
 eq(winners,[1,0,2]);
 return {年表,余差,反例,winners};
}

function z31(db,assert){
 const eq=(x,y)=>assert.deepStrictEqual(x,y),C=db.核对资料,p=C.专题31,gan='甲乙丙丁戊己庚辛壬癸',zhi='寅卯辰巳午未申酉戌亥子丑';
 const 例=p.原造.map(a=>{
   let g=a.柱.map(s=>gan.indexOf(s[0])),b=a.柱.map(s=>zhi.indexOf(s[1]));
   assert(g.every((x,j)=>x>=0&&b[j]>=0&&x%2===b[j]%2));
   eq((g[0]*2+2+b[1])%10,g[1]);eq((2*g[2]+(b[3]+2)%12)%10,g[3]);
   const 藏=b.map(x=>[...C.月份清单[x]].map(v=>gan[v.charCodeAt(0)-65]).join(''));
   const 月透=g[1]===7&&藏[1].includes('辛'),同字=藏.flatMap((s,j)=>s.includes('辛')?[j]:[]),同类=藏.flatMap((s,j)=>/[庚辛]/.test(s)?[j]:[]);
   return {藏,月透,同字,同类,辛在干:g.indexOf(7),丙在干:g.indexOf(2)};
 });
 eq(例.map(t=>[t.月透,t.同字,t.同类,t.辛在干,t.丙在干]),[[true,[1],[1,2],1,3],[false,[],[],1,0]]);
 const 辰=C.分日表[2].flatMap(([who,len])=>Array(len).fill(who));
 assert(C.月份清单[2].includes('B'));
 const 分歧=辰.flatMap((v,i)=>(v==='B')!==(i<p.辰乙)?[i+1]:[]);
 eq(分歧,[8,9,10,11,12]);eq([...new Set(分歧.map(i=>辰[i-1]))],['I']);
 // 可加只是假定。把一比肩取为一，检验原文三条不等式是否强制唯一整数权重。
 const 试分=[];for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)for(let d=1;d<=6;d++){
   const r=[a,b,d];if(p.根序.every(([,x],i)=>r[i]>x))试分.push(r)
 }
 eq(试分.length,60);
 const 严序=试分.filter(([a,b,d])=>a<b&&b<d);eq(严序.length,10);
 return {例,分歧,不等式解:试分.length,另限递增:严序.length};
}

function audit31(db,assert){return {...proof31(db,assert),...k31(db,assert),...z31(db,assert)}}
module.exports=audit31;
if(require.main===module)console.log(JSON.stringify(audit31(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
