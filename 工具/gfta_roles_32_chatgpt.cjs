'use strict';
// 专题32。Node.js 18+。位置、原表和文内称呼分列。未将各书接成一套原法。
// 两端座号从1起。分子除以108000得照分。计算只用整角秒，乘除比较在整数上完成。
function a32(p,a,b){
 const deg=x=>x[1]*3600+x[2]*60+x[3],unit=108000,k=(b[0]-a[0]+12)%12,raw=deg(b)-deg(a),t=(k*unit+raw+12*unit)%(12*unit),q=Math.floor(t/unit),r=t%unit;
 const lin=w=>w[q]*(unit-r)+w[(q+1)%12]*r,cut=w=>w[q]*(unit-r),place=p.同位.includes(k+1),v=cut(p.限法),V=cut(p.限法.map((x,i)=>i===2?40:i===10?10:x));
 const vals=[lin(p.端点),lin(p.简法),v,V,p.限法[k]*(unit-Math.abs(raw))];
 return {位:k+1,借:raw<0,差秒:t,余座:q,余秒:r,有照:place,分子:vals}
}

function proof32(db,assert) {
 const p=db.核对资料.专题32,C=db.核对资料.专题21,eq=(a,b)=>assert.deepStrictEqual(a,b),set=a=>[...new Set(a)],order=a=>a.slice().sort((x,y)=>x-y);
 const a=(x,y)=>a32(p,x,y),int=n=>Array.from({length:n},(_,i)=>i),plus=r=>r.reduce((a,x)=>a+x,0),scale=108000;
 const D=Array.from({length:360},()=>[0,0]),E=int(5).map(()=>[0,0]),原例=[a(...p.原例),a(...p.同差)];
 eq(原例.map(r=>[r.差秒,r.位,r.有照,r.分子[1]/scale]),[[576000,6,false,20],[576000,7,true,20]]);
 eq(原例[0].分子.slice(0,4),原例[1].分子.slice(0,4));
 let exact=0;
 // 把发方所在座固定为白羊。共同旋转两端只改座名，不会改结果。再做全圈交叉验证。
 for(let x=0;x<30;x++)for(let y=0;y<360;y++){
   let q=a([1,x,0,0],[1+Math.floor(y/30),y%30,0,0]),truth=+q.有照;
   const i=(y-x+360)%360;eq(q.差秒,3600*i);eq(q.有照,!C.无照位.includes(q.位));
   eq((q.余座+Number(q.借))%12+1,q.位);
   D[i][truth]++;exact+=truth;
   q.分子.forEach((v,j)=>{if(Number(v>0)!==truth)E[j][truth]++})
 }
 const full=int(360).map(()=>[0,0]);
 for(let x=0;x<360;x++)for(let y=0;y<360;y++){
   let k=(Math.floor(y/30)+12-Math.floor(x/30))%12;
   full[(y+360-x)%360][+p.同位.includes(k+1)]++;
 }
 eq(full,D.map(pair=>pair.map(n=>12*n)));
 const 歧义=D.filter(v=>Math.min(...v)>0).length,下限=plus(D.map(v=>Math.min(...v)));
 eq([exact,歧义,下限],[7200,232,1800]);eq(E,[[3480,0],[3480,0],[1740,1740],[1740,1740],[0,0]]);
 const degree=int(360).map(i=>{let r=i%30,lo=Math.floor(i/30),fn=j=>p.同位.includes(1+j%12);
   let expected=(fn(lo)?30-r:0)+(fn(lo+1)?r:0);eq(D[i][1],expected);
   return [i,...D[i],Math.min(...D[i])]});
 // 对照原表里的入围人员，不用日后当选者替代。前3年提名顺序见专题21，1962年依Iyer原序。
 const m=p.新例;
 eq(m.提名[2],db.核对资料.十二落区主管[(m.本命起座-1+m.年序-1)%12]);
 eq(plus(m.五项百分位),5950);eq(m.喜力.map(plus),[10,15]);
 const 年盘=p.位置.map((g,i)=>{
   const t=C.三年[i],roles=i<3?t.五项:m.提名,want=order(i<3?t.有照:m.入围);
   const win=i<3?t.表选:m.原取,body=i<3?t.文用:m.偏取;
   const rows=set(roles).map(id=>{
    if(t){eq(g[id][0],t.落区[id]);eq(p.升[i][0],t.起点)}
    let strength=t?t.分[id]*4:id===1?plus(m.五项百分位):id===2?m.土星折分*400:null;
    let joy=t?db.核对资料.专题31.喜力[t.年][id]??null:id===1?plus(m.喜力[0]):id===2?plus(m.喜力[1]):null;
    return {id,职:roles.filter(n=>n===id).length,力400:strength,喜:joy,...a(g[id],p.升[i])}
   });
   const pick=r=>order(r.map(t=>t.id)),r=rows.filter(t=>t.有照);
   eq(pick(r),want);assert(r.every(v=>Number.isInteger(v.力400)&&Number.isInteger(v.喜)));
   const lead=score=>pick(r.filter(x=>score(x)===Math.max(...r.map(score))));
   const best=lead(v=>v.力400);eq(best,[win]);
   const counts=lead(x=>x.职),multi=lead(x=>x.职*x.力400),combo=lead(x=>x.力400+400*x.喜);
   let cmax=Math.max(...r.map(x=>x.职)),tie=lead(x=>x.职===cmax?x.力400:-1);
   return {年:p.盘年[i],五职:roles,逐人:rows,入围:want,首选:win,另见:body,各法:[best,tie,multi,combo,...int(5).map(j=>lead(v=>v.分子[j]))],只看职:counts,改门:int(5).map(j=>pick(rows.filter(x=>x.分子[j]>0)))}
 });
 const bad=int(5).map(j=>plus(年盘.map(y=>y.逐人.filter(r=>r.有照!==(r.分子[j]>0)).length)));
 const 各法=int(9).map(j=>年盘.map(y=>y.各法[j][0]));
 const 交点=年盘.slice(1).map(y=>{
   let [x,z]=y.逐人.filter(v=>v.有照).sort((x,z)=>z.力400-x.力400);
   return x.分子.map((v,j)=>{
    let num=(x.力400-z.力400)*(scale/400),den=z.分子[j]-v;
    if(den<=0)return null;
    let gcd=(a,b)=>b?gcd(b,a%b):a,h=gcd(num,den);
    return [num/h,den/h]
   })
 });
 eq(bad,[8,8,4,4,0]);
 eq(各法,[[7,5,7,1],[7,2,7,1],[7,2,7,1],[7,2,7,2],[7,2,5,2],[7,2,5,2],[7,2,7,2],[7,2,7,2],[7,2,5,2]]);
 eq(交点[0][1],[8964,40621]);eq(交点[1][1],[53,45]);eq(交点[2][1],[345,2638]);
 // 年表实入围不动。若要1955取土、1962取火，则下界大于上界。即使把1962火取整数15也无解。
 for(let j=0;j<5;j++){
   const [l,h]=交点[0][j],[u,v]=交点[2][j];
   assert(l*v>u*h && 23*l*v>24*u*h);
 }
 // 不将资格、数值和解同分混成一个返回值。平手对照均为控制数据。
 const 平手=[[6,6,true,false],[6,6,false,true],[6,6,true,true],[6,6,false,false],[7,6,false,true]].map(([x,y,u,v])=>{
   let 首轮=x===y?['甲','乙']:[x>y?'甲':'乙'];
   let 只解同分=x===y&&u!==v?[u?'甲':'乙']:首轮;
   let 先筛=!(u||v)?[]:u&&v?首轮:[u?'甲':'乙'];
   return {分:[x,y],有照:[u,v],首轮,只解同分,先筛};
 });
 eq(平手.map(t=>t.只解同分.join('')),['甲','乙','甲乙','甲乙','甲']);eq(平手.at(-1).先筛,['乙']);
 return {平手,原例,整度:{格:10800,有照:exact,歧义,下限,差错:E,逐差:degree},年盘,误数:bad,各法,交点}
}

function z32(db,assert){
 const eq=(v,w)=>assert.deepStrictEqual(v,w),range=n=>Array.from({length:n},(_,i)=>i),天='甲乙丙丁戊己庚辛壬癸',支='子丑寅卯辰巳午未申酉戌亥';
 const 月表=n=>range(12).map(k=>天[(2*n+2+k)%10]+支[(2+k)%12]),时表=n=>range(12).map(k=>天[(2*n+k)%10]+支[k]);
 const 两造=db.核对资料.专题31.原造.map(x=>{let [y,m,d,h]=x.柱;return [月表(天.indexOf(y[0])).includes(m),时表(天.indexOf(d[0])).includes(h)]});
 eq(两造,[[true,true],[true,true]]);
 // 只还原“甲用辛官、癸丁并透”的一个明干读法。甲固定日干，另三干辛、丁、癸各一，干支年与日的绝对纪日未绑定。
 const stems='辛丁癸',形=[];
 for(let y of range(10))for(let m of 月表(y))for(let h of 时表(0)){
   let v=[天[y],m[0],h[0]];
   if([...stems].every(z=>v.includes(z)))形.push([天[y],m,'甲',h]);
 }
 eq(形.length,7);eq(new Set(形.map(t=>t.map(s=>s[0]).join(''))).size,6);
 const 酉月=形.filter(v=>v[1][1]==='酉');eq(酉月,[['辛','丁酉','甲','癸酉'],['癸','辛酉','甲','丁卯']]);
 const 生效=[0,1].flatMap(印=>['无','戊','壬'].map(运=>{
   const 制丁=!!印&&运!=='戊',合丁=运==='壬',丁伤辛=!合丁&&!制丁;
   return {印,运,印可制丁:制丁,合丁,丁伤辛,辛得用:!丁伤辛,原句:(!印&&合丁)||(!!印&&运==='戊')}
 }));
 eq(生效.map(x=>+x.辛得用),[0,0,1,1,0,1]);
 return {两造,形,酉月,生效}
}

function audit32(db,assert){return {...proof32(db,assert),...z32(db,assert)}}
module.exports=audit32;
if(require.main===module)console.log(JSON.stringify(audit32(require('../研究整理/GFTA_技术图谱_chatgpt.json'),require('node:assert/strict'))));
