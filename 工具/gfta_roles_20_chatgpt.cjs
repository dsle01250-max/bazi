"use strict";
// 专题20，命令 node 工具/gfta_roles_20_chatgpt.cjs 。仅读同目录上层的研究图谱。
// 取差、投放、查区、查主管分开。控制试验不作实历、应验或史源证据。
function audit20(B) {
  const d=B.专题20, owners=B.十二落区主管;
  const eq=(a,b,k)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw new Error(k+" "+JSON.stringify(a))};
  const mod=(a,n=360)=>(a%n+n)%n, zone=x=>1+Math.floor(mod(x)/30), own=x=>owners[zone(x)-1];
  function project(o,from,to) {
    const delta=mod(to-from), gap=mod(o-from);
    if(!delta||!gap||o===to) throw Error("不纳入三点重合的边界");
    const extra=gap>delta?30:0, end=mod(o+delta+extra);
    return {弧:delta,增:extra,点:end,区:zone(end),主:own(end)};
  }
  const p=d.分任原例;
  eq(mod(p.固定端-p.起点主管),p.原差,"普通昼式");
  eq(p.原差,35,"原差");
  for(const [o,a,b,q] of d.投影原例) eq(Math.round(60*project(o,a,b).点),60*q,"投放原算例");
  const contrasts=d.条件对照.map(([o,m,j])=>[project(o,m,j),project(o,j,m)]);
  eq(contrasts.map(row=>row.map(x=>x.点)),[[75,335],[205,205],[26,24],[165,65]],"分离与相合");
  // 全部整数度，三点两两不同。换向后只有一个方向补30°，故两点和为2O+30（模360）。
  // 独立复核：固定O及差u，弧内可放O的起端数是u-1，弧外是359-u。
  const classify=(x,y)=>x===y?0:zone(x)===zone(y)?1:own(x)===own(y)?2:3;
  let raw=[0,0,0,0], formula=[0,0,0,0], proofs=Array(4).fill(null), phases=[new Set(),new Set()];
  for(const z of d.兼任窗口) for(let o=30*(z-1);o<30*z;o++){
    eq(own(o),1,"仅取固定端兼任的起点");
    for(let u=1;u<360;u++){
      formula[classify(mod(o+u),mod(o-u+30))]+=u-1;
      formula[classify(mod(o+u+30),mod(o-u))]+=359-u;
    }
    for(let m=0;m<360;m++)if(m!==o)for(let j=0;j<360;j++)if(j!==o&&m!==j){
      const a=project(o,m,j),b=project(o,j,m);
      if(a.增+b.增!==30||mod(a.点+b.点-2*o)!==30)throw Error("换向互补");
      const k=classify(a.点,b.点);
      raw[k]++;
      if(!k)phases[a.增===0?0:1].add(a.弧);
      if(!proofs[k]&&o===10&&j%5===0&&m>0&&j>m&&a.点%30&&b.点%30)proofs[k]=[o,m,j,a.点,b.点,a.主,b.主];
    }
  }
  eq(raw,formula,"起端枚举与按差加权不符");
  eq(raw.reduce((a,b)=>a+b),60*359*358,"全域");
  eq(phases.map(x=>[...x].sort((a,b)=>a-b)),[[15,195],[165,345]],"同点充分必要条件");
  eq(raw,[24960,349440,0,7336920],"固定端兼任的两区");
  // 放宽到全十二区，按每个有向差加权。只有4、10区能换区同主。此处不假定存在另一本反向规则。
  const zones=[];
  for(let z=1;z<=12;z++){
    const bin=[0,0,0,0];
    for(let o=30*z-30;o<30*z;o++)for(let u=1;u<360;u++){
      bin[classify(mod(o+u),mod(o-u+30))]+=u-1;
      bin[classify(mod(o+u+30),mod(o-u))]+=359-u;
    }
    eq(bin.reduce((a,b)=>a+b),30*359*358,"单区全域");
    zones.push(bin);
  }
  eq(zones.map(v=>v[2]),[0,0,0,1746000,0,0,0,0,0,1573260,0,0],"跨区同主");
  eq(zones[0].map((n,i)=>n+zones[7][i]),raw,"限制后返回原域");
  const paired=[];
  owners.forEach((x,i)=>owners.forEach((y,j)=>{if(i<j&&x===y)paired.push([i+1,j+1])}));
  eq(paired,[[1,8],[2,7],[3,6],[9,12],[10,11]],"五种双辖配对");
  const axes=[];
  for(let o=0;o<360;o++)if(mod(2*o+30)===240){
    axes.push(o);
    for(let x=.5;x<360;x++){
      const y=mod(2*o+30-x);
      eq((zone(x)+zone(y))%12,9,"回查专题19配对");
      eq(x%30+y%30,30,"对应区内互补");
    }
  }
  eq(axes,[105,285],"余九精确反射的起点");
  const q=d.图一, c=q.区内分, eligible=[];
  for(let i=0;i<2;i++){
    const five=[owners[q.移动区-1],owners[q.出生区-1],owners[q.年区-1],q.分组主管[i],owners[q.光体所在[i]-1]];
    const list=[...new Set(five)];
    const links=list.filter(id=>{const h=q.所在区[id];if(!h)throw Error("缺区");return !q.无照相对位.includes(1+mod(q.年区-h,12))});
    eligible.push([five,links,list.includes(q.现职)]);
  }
  eq(eligible,[[[7,7,1,1,1],[7],false],[[7,7,1,5,4],[7,4],true]],"图一条件对照");
  const amin=(z,m)=>1800*(z-1)+m;
  const o=amin(q.年区,c.起点),sun=amin(q.所在区[6],c.第一光体),sat=amin(q.所在区[2],c.第二主管);
  const uncorrected=mod(o+sun-sat,21600);
  const corrected=uncorrected+(mod(o-sat,21600)>mod(sun-sat,21600)?1800:0);
  eq([uncorrected,corrected],[111*60+54,141*60+54],"夜式复算");
  eq([own(uncorrected/60),own(corrected/60)],[q.正文主管,q.表列主管],"两处各合一读");
  // 两路各可为空或取3种对象。只验合并和缺位，不假造强度或权数。
  let roles=[0,0,0,0];for(const x of d.两路取人)for(const y of d.两路取人){
    roles[x===null&&y===null?0:x===null||y===null?1:x===y?2:3]++;
  }
  eq(roles,[1,6,3,6],"双路状态");
  eq(new Set(B.专题19.日短).size,7,"短释职类");
  eq([B.专题19.日短[2],B.专题19.日长[3]],["B","W"],"图193与长读");
  return {两路全空单路同人异人:roles,普通昼式:p.原差,两个方向:contrasts,同点同区异点异区同主异主:raw,
    各类例_起点原端替端两落点两主管:proofs,分区对照:zones,余九起点:axes,核验方法:"逐点与按差加权一致",图一跨书借表_五项联系名单中:eligible,夜式两读角分:[uncorrected,corrected]};
}
if(typeof module!=="undefined"){
  module.exports=audit20;
  if(require.main===module){
    const file=require("node:path").join(__dirname,"..","研究整理","GFTA_技术图谱_chatgpt.json");
    console.log(JSON.stringify(audit20(require(file).核对资料),null,2));
  }
}
