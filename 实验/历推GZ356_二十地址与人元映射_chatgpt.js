function run(){
const Q="艮 寅 甲 卯 乙 辰 巽 巳 丙 午 丁 未 坤 申 庚 酉 辛 戌 乾 亥 壬 子 癸 丑".split(" "),J="寅 甲 乙 卯 辰 巳 丙 午 丁 未 申 庚 酉 辛 戌 亥 壬 子 癸 丑".split(" "),P=Q.filter(x=>!["艮","巽","坤","乾"].includes(x)),mod=(x,m)=>(x%m+m)%m;
const dihedral=[1,-1].flatMap(e=>Array.from({length:20},(_,p)=>({e,p,match:J.filter((x,j)=>x===P[mod(e*j+p,20)]).length})));
const coords=J.map((name,j)=>({name,j,oldPoint:15*Q.indexOf(name),newStart:18*j,newCenter:18*j+9,difference:18*j+9-15*Q.indexOf(name)}));
const noSwap=P.map((name,j)=>({name,j,oldPoint:15*Q.indexOf(name),newCenter:18*j+9,difference:18*j+9-15*Q.indexOf(name)}));
const grids=[8,12,24,60,72,120].map(n=>{let a=Array.from({length:20},(_,i)=>18*i),b=Array.from({length:n},(_,i)=>360*i/n),hits=Array.from({length:360},(_,p)=>a.filter(x=>b.some(y=>mod(y+p,360)===x)).length);return {n,zero:hits[0],best:Math.max(...hits),winterAnchor:a.filter(x=>b.some(y=>mod(y-45,360)===x)).length}});
const human=[["艮土",5,"丙",5,"甲",20],["甲",7,"乙",23],["乙",7,"壬",5,"戊",18],["戊",7,"庚",5,"丙",18],["丙",7,"丁",23],["丁",7,"甲",5,"己",18],["坤土",5,"壬",5,"庚",20],["庚",7,"辛",23],["辛",7,"丙",5,"戊",18],["戊",5,"甲",5,"壬",20],["壬",7,"癸",23],["癸",7,"庚",5,"己",18]];
const E={甲:"木",乙:"木",丙:"火",丁:"火",戊:"土",己:"土",庚:"金",辛:"金",壬:"水",癸:"水",艮土:"土",坤土:"土",寅:"木",卯:"木",辰:"土",巳:"火",午:"火",未:"土",申:"金",酉:"金",戌:"土",亥:"水",子:"水",丑:"土"};
const H=human.flatMap(a=>a.flatMap((x,i)=>i%2?[]:Array(a[i+1]).fill(x)));
const B=human.flatMap((a,i)=>{let z=0,out=[];for(let k=1;k<a.length-1;k+=2){z+=a[k];out.push(30*i+z)}return out});
const phases=Array.from({length:360},(_,p)=>({p,element:H.filter((x,i)=>E[x]===E[J[Math.floor(mod(i-p,360)/18)]]).length,bound:B.filter(x=>mod(x-p,18)===0).length}));
const maps=Object.fromEntries(J.map((n,j)=>{let h={};for(let i=18*j;i<18*(j+1);i++)h[H[i]]=(h[H[i]]||0)+1;return [n,h]}));
const monthNames="寅 卯 辰 巳 午 未 申 酉 戌 亥 子 丑".split(" ");
const joint=monthNames.map((m,i)=>({month:m,overlap:J.map((n,j)=>({name:n,length:Math.max(0,Math.min(30*(i+1),18*(j+1))-Math.max(30*i,18*j))})).filter(x=>x.length>0)}));
return {Q,J,P,dihedral,bestDihedral:Math.max(...dihedral.map(x=>x.match)),coords,noSwap,grids,Hbound:B,phases,phase0:phases[0],bestElement:Math.max(...phases.map(x=>x.element)),bestBoundary:Math.max(...phases.map(x=>x.bound)),directLabel:H.filter((x,i)=>x===J[Math.floor(i/18)]).length,maps,arbitraryOneLabelPerBlockUpperBound:Object.values(maps).reduce((s,h)=>s+Math.max(...Object.values(h)),0),joint,jointSegments:joint.reduce((s,x)=>s+x.overlap.length,0),year:28489/78,scaled18:28489/1560,fixedYearGap:28489/78-360};
}
console.log(JSON.stringify(run(),null,2));
