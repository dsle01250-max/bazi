// 在仓库根目录运行 node 工具/gfta_roles_23_chatgpt.cjs
// 原书、复算、跨书反例分列。每月首次到达和按月查段不可合并。
'use strict';
const assert = require('node:assert/strict');
const db = require('../研究整理/GFTA_技术图谱_chatgpt.json');
const audit = (db,assert)=>{
  const b=db.核对资料,x=b.专题23,k=x.旧例,v=x.新例,j=x.九分;
  const sum=a=>a.reduce((s,t)=>s+t,0), mod=(a,m)=>(a%m+m)%m;
  const eq=(a,c,where)=>assert(JSON.stringify(a)===JSON.stringify(c),where);
  const s60=a=>a.reduce((n,i)=>n*60+i,0);
  const pack=s=>[Math.floor(s/3600),Math.floor(mod(s,3600)/60),mod(s,60)];
  const lon=([z,...u])=>108000*z+s60(u);
  const parts=n=>[Math.floor(n/108000),...pack(n%108000)];
  const pad=n=>String(n).padStart(2,'0'), clock=t=>pack(t).map(pad).join(':');
  const dms=n=>{const [d,m,s]=pack(Math.round(n));return d+'°'+pad(m)+'′'+pad(s)+'″'};
  const step=(z,n)=>1+mod(z-1+n,12),who=z=>b.十二落区主管[z-1];
  // 旧例。术语相同的三个量分开。日从1起，1日合3600小份。
  const target=lon(k.月目标),mean=lon(k.初值)+lon(k.月差);
  const diff=k.两处试值.map(a=>target-lon(a));
  const without=mean-lon(k.中心差),combined=sum(k.三项);
  eq([parts(mean),parts(without),diff,combined],[[3,22,11,26],[3,20,56,3],[8615,6815],-60],'两读与三项');
  const rebuilt=without+k.列合,bySum=without+combined;
  eq([target-without,target-rebuilt,target-bySum,lon(k.年目标)+108000-bySum],[6749,6827,6809,6815],'不得由末项反改前文');
  const period=n=>n*3600/k.日行,shift=sum(k.异法时差);
  const when=(p,adj=0)=>{
    const [days,g,q]=pack(s60(k.岁首)+p+adj);
    return [mod(sum(k.日数)+days-1,7)+1,g,q];
  };
  const print=k.列商.map(s60),rounded=k.列差.map(n=>Math.round(period(n)));
  const times=[when(print[0]),when(print[1],shift),when(rounded[0]),when(rounded[1],shift),when(Math.round(period(diff[0])))];
  eq(times,[k.列结果,k.列结果,k.列结果,[2,23,48],[2,55,15]],'书列商与复算商');
  const speeds=k.列差.map((n,i)=>[n*3600/(print[i]+0.5),n*3600/(print[i]-0.5)]);
  assert(speeds[0][0]>speeds[1][1],'同一精确日行与最近取整不足以复原两商');
  const old={两处角差:diff,印本商:print,重算商:k.列差.map(period),查时:times,速度区间:speeds,
    按列合:parts(rebuilt),按三项:parts(bySum),候选差:[target-rebuilt,target-bySum,lon(k.年目标)+108000-bySum]};
  // 周日加时分秒。按最近星期定位日期，保存偏移供审查。
  const add=([w,h,m,s])=>w*86400+s60([h,m,s]);
  function translate([m,d,...a]){
    const y=v.首年+Number(m<8),base=Date.UTC(y+v.满年,m-1,d);
    eq(new Date(Date.UTC(y,m-1,d)).getUTCDay(),a[0],'原表星期 '+m);
    const t=add(a)+add(v.年增),w=mod(Math.floor(t/86400),7);
    const n=mod(w-new Date(base).getUTCDay()+3,7)-3;
    const day=new Date(base+n*86400000);
    eq(day.getUTCDay(),w,'目标星期');
    return [day.toISOString().slice(0,10),clock(t%86400),n,t%86400];
  }
  const all=v.首年表.map(translate),ch=all[v.月序-1],ad=translate(v.五月异读);
  eq([all[0].slice(0,2),ch.slice(0,2),ad.slice(0,2)],[['1990-08-21','02:12:27'],['1991-05-19','06:11:12'],['1991-05-19','06:03:12']],'两书先各自复原');
  const [lo,hi]=v.日表.map(s60),arc=hi-lo,need=s60(v.区内目标)-lo;
  assert(need>0&&need<arc,'内插区间');
  const t0=s60(v.表时)+Math.round(86400*need/arc),gap=s60(v.区内目标)+3600-hi;
  const delta=[ad[3]-t0,ch[3]-t0,ch[3]-ad[3]];
  eq([arc,need,clock(t0),gap,delta],[3466,67,'05:57:50',201,[322,802,480]],'位置表和两书差异');
  eq(delta[2],add(v.首年表[v.月序-1].slice(2))-add(v.五月异读.slice(2)),'时差保留');
  const [z0,dd,mm]=v.原始起点,year=(step(z0,v.满年)-1)*1800+dd*60+mm;
  const movement=q=>[Math.floor(q/1800)%12+1,Math.floor(q/60)%30,q%60];
  const points=[movement(year),movement(year+150*(v.月序-1))];
  eq(points,[[3,14,36],[4,7,6]],'整年月移动点');
  // 天球几何条件反查。太阳星历只用于上面的内插。这里计算黄道平面与东方地平面的交点。
  // θ 为本地恒星时，交点满足 cosθ cosλ+(sinθ cosε+tanφ sinε)sinλ=0。
  // 只取同一日两时刻的位移，以第一条书列起点校准。不能借此推定书中采用的岁差或底表。
  const rise=(ist,lat,lon)=>{
    const DEG=Math.PI/180, {sin,cos,tan,atan2}=Math;
    const D0=(Date.UTC(1991,4,19)-Date.UTC(2000,0,1,12))/86400000;
    const H=ist/3600-5.5, D=D0+H/24, T=D/36525;
    const gmst=6.697375+0.065709824279*D0+1.0027379*H+0.0000258*T*T;
    const theta=(gmst*15+lon)*DEG, eps=(23.4393-0.0000004*D)*DEG;
    const east=atan2(cos(theta),-sin(theta)*cos(eps)-tan(lat*DEG)*sin(eps));
    return ((east/DEG+360)%360)*3600;
  };
  const site=v.所在地.map(([d,m])=>d+m/60);
  const first=s60(v.起点[0]),edge=108000/9;
  function position(t,at=site){return first+rise(t,...at)-rise(t0,...at)}
  const trip=[t0,ad[3],ch[3]];
  const start=trip.map(t=>position(t));
  const segment=n=>Math.floor(n/edge)+1;
  const fromFour=(z,q)=>step(j.四组[(z-1)%4],q-1);
  const fromThree=(z,q)=>step(z,j.三类偏移[(z-1)%3]+q-1);
  const locate=(z,n)=>{const q=segment(n),out=fromThree(z,q);return [q,out,who(out)]};
  const asc=start.map(n=>locate(2,n));
  eq(asc,[[1,10,2],[1,10,2],[2,11,2]],'先求段、再查人与去向');
  eq(v.起点.map(n=>locate(2,s60(n))),[asc[0],asc[2]],'印页204暂读仅对照段号');
  const crossings=[];
  for(let t=t0+1;t<=ch[3];t++){
    if(segment(position(t))!==segment(position(t-1)))crossings.push(t);
  }
  eq(crossings.length,1,'按整秒扫描界线');
  const sensitivity=[];
  // 检验首值按分抄读的误差与经纬各正负一分的邻点，不当作独立实测。
  for(const dx of [-1,0,1])for(const dy of [-1,0,1])for(const da of [-30,0,30]){
    const at=[site[0]+dx/60,site[1]+dy/60];
    const a=trip.map(t=>segment(position(t,at)+da));
    eq(a,[1,1,2],'邻域');sensitivity.push(a);
  }
  const month={表列平移:all.map(a=>a.slice(0,3)),弧差:[need,arc,gap],移动点:points,时差秒:delta,
    三时:trip.map(clock),条件升点:start.map(dms),原例升点:v.起点.map(a=>dms(s60(a))),九分:asc,
    首个过界整秒:clock(crossings[0]),前后距界角秒:[position(crossings[0]-1)-edge,position(crossings[0])-edge],
    邻域组:sensitivity.length,末点偏差角秒:Math.round(start[2]-s60(v.起点[1]))};
  // 九段表与开始任职分开核对。三类和四组各自给出去向。
  let same=0,zone=0,name=0;
  const rows=[];
  for(let z=1;z<=12;z++){
    const row=[];
    for(let q=1;q<=9;q++){
      const lhs=fromThree(z,q),rhs=fromFour(z,q);
      same+=Number(lhs===rhs);
      const head=fromFour(z,1);
      zone+=Number(head===rhs);name+=Number(who(head)===who(rhs));
      row.push([rhs,who(rhs)]);
    }
    rows.push(row);
  }
  eq([same,zone,name],[108,12,21],'表与起段');
  const [z,deg,min]=j.年终点,u=(deg*60+min)*60;
  eq([locate(z,0),locate(z,u),locate(z,u+60)],[[1,10,2],[7,4,7],[7,4,7]],'原例和反事实');
  const len=(j.等月[0]*86400+j.等月[1]*3600+j.等月[2]*60);
  let n=len;const lens=j.层次.map(p=>n/=p);
  eq([len*12/86400,...lens.slice(0,2)],[365.25,292200,97400],'分期');
  eq([12*5,30*12,12*150,30*5],[60,360,1800,150],'分时、移动点');
  const days=[360,365].map(d=>[d,mod(d,360),Math.floor(d*5/60),d*5%60]);
  const ninth={逐段相合:same,首段同区:zone,首段同主:name,全表:rows,起法:[locate(z,0),locate(z,u)],分段秒:lens,日步:days};
  const table=b.T22[0].map(a=>a[1]),firstMonth=b.分日表[0].map(a=>a[1]);
  eq(table,x.分日.首区,'角宽数直接用作日数');
  eq([table,firstMonth,x.分日.首月另表].map(sum),[30,30,30],'同总量');
  // 相对对齐，令第一日首段都为0，不能证明两书民用日界相同。
  let matched=0,fixed=0,same5=0,same12=0,labels=0;
  for(let day=0;day<60;day++)for(let h=0;h<12;h++){
    const pair=(d,k)=>[(2*d+k)%10,k],reg=(d,k)=>(d+k)%12;
    const [mark,slot]=pair(day,h);
    eq(String.fromCharCode(65+mark),b.递推对读.日起时[day%5][h],'日表逐格');
    labels++;
    fixed+=Number(slot===pair(day+1,h)[1]);
    matched+=Number(slot===reg(day,h));
    same5+=Number(mark===pair(day+5,h)[0]&&reg(day,h)!==reg(day+5,h));
    same12+=Number(mark!==pair(day+12,h)[0]&&reg(day,h)===reg(day+12,h));
  }
  eq([labels,fixed,matched,same5,same12],[720,720,60,720,720],'位置与配标分开');
  const counts=[db.技术.length,db.技术.length*db.字段.length,db.连接.length,db.连接.filter(e=>e.依据==='候选').length,db.比较.length];
  return {旧例:old,月入:month,九分:ninth,分日:[table,firstMonth,x.分日.首月另表],时段:{格数:labels,首日对齐后同位:matched,移五日分离:same5,移十二日分离:same12},统计:counts};
};
console.log(JSON.stringify(audit(db,assert),null,2));
