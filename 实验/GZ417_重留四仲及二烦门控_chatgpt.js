function run(){
 const N="室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危".split(" "),B="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n;
 const starts={heart:"室 奎 胃 毕 参 鬼 张 角 氐 心 斗 虚".split(" "),tail:"室 奎 胃 毕 参 鬼 张 角 氐 尾 斗 虚".split(" "),song:"室 奎 胃 毕 参 鬼 张 角 氐 心 牛 虚".split(" "),dragon:"室 奎 胃 毕 井 柳 张 角 氐 心 斗 女".split(" ")};
 const R={none:[],five:"奎井张翼氐".split(""),six:"奎井张翼氐斗".split("")};
 const groups=["女虚危","斗牛","尾箕","氐房心","角亢","翼轸","柳星张","井鬼","觜参","胃昴毕","奎娄","室壁"];
 const branch=n=>groups.findIndex(x=>x.includes(n));
 const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
 const obs={午:[range(14,16),range(12,14),range(9,11),range(7,9),range(5,7),range(2,4),[1,2],range(26,28),range(25,27),range(22,24),range(19,21),range(15,17)],酉:[range(6,8),range(4,6),range(1,3),[1],[29,30],range(26,28),range(23,25),range(18,20),range(26,28),range(14,16),range(11,13),range(8,10)],子:[[30],range(28,30),range(26,28),range(24,26),range(19,21),[23,24],range(26,28),range(11,13),[9,10],range(6,8),range(3,5),[1,2]],卯:[range(22,24),range(21,23),range(18,21),range(16,18),range(14,17),range(11,14),range(8,11),range(3,6),range(1,4),[1,30],range(27,29),range(24,27)]};
 function pred(start,repeat,mode="first"){
  const seq=N.flatMap(n=>repeat.includes(n)?[n,n]:[n]);let p=mode==="last"?seq.lastIndexOf(start):seq.indexOf(start);
  return Array.from({length:30},(_,i)=>seq[mod(p+i,seq.length)]);
 }
 const examples=[[1,14,"柳"],[1,15,"星"],[6,2,"柳"]];
 const models=[];
 for(const [s,a] of Object.entries(starts))for(const [r,re] of Object.entries(R))for(const mode of ["first","last"]){
  const days=a.map(n=>pred(n,re,mode));let stats={};for(const [b,months] of Object.entries(obs)){const rs=months.map((o,i)=>{let p=days[i].map((n,d)=>branch(n)===B.indexOf(b)?d+1:null).filter(Boolean);return {m:i+1,obs:o,pred:p,hit:o.filter(d=>p.includes(d)).length,extra:p.filter(d=>!o.includes(d)),missing:o.filter(d=>!p.includes(d))}});stats[b]={n:months.flat().length,hit:rs.reduce((s,x)=>s+x.hit,0),extra:rs.reduce((s,x)=>s+x.extra.length,0),full:rs.filter(x=>!x.extra.length&&!x.missing.length).length,rs}}
  const ex=examples.map(([m,d,target])=>({m,d,target,pred:days[m-1][d-1]}));
  const more=[[9,3,"卯"],[3,15,"卯"],[1,22,"卯"]].map(([m,d,target])=>({m,d,target,pred:days[m-1][d-1],palace:B[branch(days[m-1][d-1])]}));
  models.push({s,r,mode,stats,ex,more,hit:Object.values(stats).reduce((s,x)=>s+x.hit,0),extra:Object.values(stats).reduce((s,x)=>s+x.extra,0),n:Object.values(stats).reduce((s,x)=>s+x.n,0),full:Object.values(stats).reduce((s,x)=>s+x.full,0)})
 }
 const widths={han:[16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17,12,9,15,5,5,18,11,26,8,12,10,17],gan:[20,15,12,15,11,15,15,6,9,29,5,18,13,13,13,16,12,9,17,7,12,9,10,22,9,10,14,9],ruyin:[20,15,11,15,11,15,15,6,9,29,5,18,13,13,13,16,12,11,17,7,11,9,10,22,9,10,14,9]};
 const widthStats=Object.fromEntries(Object.entries(widths).map(([key,w])=>{const L=w.reduce((s,x)=>s+x,0),avg=L/27.32166;let a=N.map((n,i)=>({n,w:w[i],expected:w[i]/avg,repeat:R.six.includes(n)}));return [key,{L,avg,repeat:a.filter(x=>x.repeat),widerNotRepeated:a.filter(x=>!x.repeat&&x.w>=Math.min(...a.filter(x=>x.repeat).map(x=>x.w))),thresholds:[...new Set([...w,Math.max(...w)+1])].map(t=>({t,hit:a.filter(x=>x.repeat===(x.w>=t)).length,repeatPred:a.filter(x=>x.w>=t).length}))}]}));
 const gate=[];for(let j=0;j<12;j++)for(let h=0;h<12;h++){const shift=mod(h-j,12),dou=mod(4+shift,12),valid=dou===1||dou===7;for(let moon=0;moon<12;moon++){let sun=mod(j+shift,12),l=mod(moon+shift,12);gate.push({j,h,moon,shift,dou,valid,t:valid&&sun%3===0,d:valid&&l%3===0})}}
 const stats={all:gate.length,gate:gate.filter(x=>x.valid).length,heaven:gate.filter(x=>x.t).length,earth:gate.filter(x=>x.d).length,both:gate.filter(x=>x.t&&x.d).length,shifts:[...new Set(gate.filter(x=>x.valid).map(x=>x.shift))],invariant:gate.filter(x=>x.valid).every(x=>x.t===(x.j%3===0)&&x.d===(x.moon%3===0))};
 const cases=[["六月初二",6,3,6],["九月初三",3,6,3],["三月十五",9,0,3]].map(([name,j,h,moon])=>({name,...gate.find(x=>x.j===j&&x.h===h&&x.moon===moon)}));
 const rawSong="室壁奎奎娄昴胃昴毕觜参井井鬼柳星张张翼翼轸角亢氐氐房心尾箕斗牛女虚危".split("");
 return {starts,R,groups,obs,models,widthStats,stats,cases,rawSong,rawSongLength:rawSong.length,periods:[28,33,34].map(days=>({days,siderealDifference:days-27.32166,synodicDifference:days-29.53059,meanDegPerDay:360/days}))};
}
console.log(JSON.stringify(run(),null,2));
