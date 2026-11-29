function experiment(){
const mod=(x,n)=>((x%n)+n)%n;
const names="斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕".split(" ");
const starts=[-8,15,23,34,44,61,78,88,105,118,132,143,159,160,170,199,201,215,222,241,259,278,291,300,316,321,325,342,352];
const widths=names.map((h,i)=>({h,w:starts[i+1]-starts[i]}));
const raw="斗9 牛1 女8 危2 危17 室15 奎3 婁1 胃3 昴4 畢8 參6 井12 井27 柳10 張4 張19 翼16 軫12 角8 氐11 氐16 尾6 箕4".split(" ");
const predict=t=>{let i=starts.findIndex((v,i)=>i<28&&t>=v&&t<starts[i+1]);return names[i]+(t-starts[i]+1)};
const checks=raw.map((r,i)=>({i,t:i*15,raw:r,pred:predict(i*15)}));
const shifts=[0,275/83,275/83*360/365.25,275*50.29/3600];let stats=shifts.map(delta=>{let counts={};for(let i=0;i<36000;i++){let x=(i+.5)/100,b=mod(2+Math.floor(mod(x-315,360)/30),12),g=mod(11-Math.floor(mod(x-330-delta,360)/30),12),diff=mod(b+g-1,12);counts[diff]=(counts[diff]||0)+1;}return{delta,counts,analyticMismatch:(15+delta)/30}});
const day=["日木土","金月火","土水木","金火月"],night=["木日土","月金火","水土木","火金月"],observed=["火金月","木日土","月金火"],places=[1,10,11];
const triplicity=[7,8].flatMap(asc=>[day,night].map((t,i)=>{const output=places.map(p=>t[mod(asc+p-1,4)]);return {asc,sect:i?"night":"day",output,match:output.filter((v,j)=>v===observed[j]).length}}));
const result={widths,total:widths.reduce((s,x)=>s+x.w,0),checks,match:checks.filter(x=>x.raw===x.pred).length,stats,ancientRate:360/365.25*3600/83,oldGap:365.25-360,threeOffsets:[1,4,5],triplicity};
if(result.total!==360||result.match!==20||stats[0].counts[1]!==18000||triplicity[1].match!==3||triplicity[3].match!==0)throw Error("regression");
return result;
}
console.log(JSON.stringify(experiment(),null,2));
