function run(){
 const N="室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危".split(""),N27=N.filter(x=>x!=="牛"),mod=(x,n)=>(x%n+n)%n;
 const W="翼角氐心箕女室娄昴觜鬼星".split("");
 const black=["轸角亢氐房心尾箕斗牛女虚危室壁","亢氐房心尾箕斗牛女虚危室壁奎娄","房心尾箕斗牛女虚危室壁奎娄胃昴","尾箕斗牛女虚危室壁奎娄胃昴毕觜","斗 牛女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼","虚危室壁奎娄胃昴毕觜参井鬼柳星","壁奎娄胃昴毕觜参井鬼柳星张翼轸",null,"毕觜参井鬼柳星张翼轸角亢氐房心","参井鬼柳星张翼轸角亢氐房心尾箕","柳星张翼轸角亢氐房心尾箕斗牛女","张翼轸角亢氐房心尾箕斗牛女虚危"];
 const white=["奎娄胃昴毕觜参井鬼柳星张翼轸角","胃昴毕觜参井鬼柳星张翼轸角亢氐","毕觜参井鬼柳星张翼轸角亢氐房心","参井鬼柳星张翼轸角亢氐房心尾箕","柳星张翼轸角亢氐房心尾箕斗牛女","张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛女 虚 危 室","角 亢 氐 房 心 尾 箕 斗 牛女 虚 危 室 壁 奎 娄",null,"尾箕斗牛女虚危室壁奎娄胃昴毕觜","斗 牛 女虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼","虚危室壁奎娄胃昴毕觜参井鬼柳星","室壁奎娄胃昴毕觜参井鬼柳星张翼"];
 const split=s=>s===null?null:s.includes(" ")?s.split(" "):s.split("");
 const raw=black.map((b,i)=>({m:i+1,black:split(b),white:split(white[i])}));
 const seq=(n,start,len)=>Array.from({length:len},(_,i)=>n[mod(n.indexOf(start)+i,n.length)]);
 const reconstructed8=seq(N,"胃",30);
 const cycle=raw.flatMap((o,i)=>i===7?reconstructed8.map((s,j)=>({m:8,half:j<15?"black":"white",d:j%15+1,s,source:"reconstructed"})):["black","white"].flatMap(half=>o[half].map((s,j)=>({m:o.m,half,d:j+1,s,source:"explicit"}))));
 let jumps=[];for(let i=0;i<cycle.length;i++){const a=cycle[i],b=cycle[(i+1)%cycle.length];const gap=mod(N.indexOf(b.s[0])-N.indexOf(a.s.at(-1)),28);if(gap!==1)jumps.push({a,b,gap})}
 const flat=cycle.flatMap(x=>x.s.split(""));const ideal=seq(N,flat[0],flat.length);
 const wcomp=raw.map((o,i)=>({m:i+1,daji:o.white?.at(-1)??"昴",sukuyoNext:W[mod(i+1,12)],sukuyoSame:W[i]}));
 const st27=W.map(x=>N27[mod(N27.indexOf(x)-14,27)]),st28=W.map(x=>N[mod(N.indexOf(x)-14,28)]);
 const dragon="室奎胃毕井柳张角氐心斗女".split(""),heart="室奎胃毕参鬼张角氐心斗虚".split("");
 const sx=(m,d)=>N27[mod(N27.indexOf(W[m-1])+d-15,27)];
 const dx=(m,d)=>N[mod(N.indexOf(dragon[m-1])+d-1,28)];
 const heartx=(m,d)=>{const a=N.flatMap(s=>"奎井张翼氐".includes(s)?[s,s]:[s]);return a[mod(a.indexOf(heart[m-1])+d-1,a.length)]};
 const rows=[{name:"P4071",m:9,d:9,jdn:2061016,sun:194.7078454176719,moon:295.11600326162636,obs:"房",obsMoon:"翼"},{name:"Japan14",m:12,d:25,jdn:2127595,sun:300.3031498975562,moon:228.2009075202871,obs:"尾"},{name:"Japan15",m:12,d:25,jdn:2127596,sun:301.3179788269628,moon:240.87200838570564,obs:"尾"}].map(o=>{const p=mod(o.moon-o.sun,360),t=Math.floor(p/12)+1,half=t<=15?"white":"black",day=(t-1)%15+1,dm=half==="white"?mod(o.m-2,12)+1:o.m;const z=cycle.find(x=>x.m===dm&&x.half===half&&x.d===day);const v=cycle.find(x=>x.m===o.m&&x.half===(o.d<=15?"white":"black")&&x.d===(o.d-1)%15+1);return {...o,phase:p,tithi:t,half,day,dajiMonth:dm,sukuyo:sx(o.m,o.d),sukuyoTithi:sx(o.m,t),dragon:dx(o.m,o.d),heart:heartx(o.m,o.d),dajiSamePhase:v?.s,dajiCorrectPhase:z?.s,dajiRawBlack9:o.name==="P4071"?raw[8].black[8]:null,continuous28:N[mod(N.indexOf("房")+o.jdn-2061016,28)],continuous27:N27[mod(N27.indexOf("房")+o.jdn-2061016,27)],weekday:o.jdn%7,weekdayCandidates:N.filter((x,i)=>mod(i-N.indexOf("房"),7)===mod(o.jdn-2061016,7))}});
 const phases=Array.from({length:28},(_,p)=>({p,rows:rows.map(o=>N[mod(o.jdn+p,28)])})).filter(x=>x.rows[0]==="房");
 const counts={s27:st27.filter((x,i)=>x===heart[i]).length,s28:st28.filter((x,i)=>x===heart[i]).length,shift:wcomp.filter(x=>x.daji===x.sukuyoNext).length,same:wcomp.filter(x=>x.daji===x.sukuyoSame).length,explicitShift:wcomp.filter(x=>x.m!==8&&x.daji===x.sukuyoNext).length};
 return {N,N27,W,raw,cycle,flatLength:flat.length,explicitDays:cycle.filter(x=>x.source==="explicit").length,compounds:cycle.filter(x=>x.s.length>1),jumps,flatMatch:flat.filter((v,i)=>v===ideal[i]).length,wcomp,st27,st28,dragon,heart,counts,rows,phases,sourceExample:sx(2,17),periods:{continuous28:420,continuous27:3780}};
}
console.log(JSON.stringify(run(),null,2));
