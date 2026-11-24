const mod=(x,m=12)=>((x%m)+m)%m, branches=[..."子丑寅卯辰巳午未申酉戌亥"];
const N=q=>"金火木水土"[Math.floor(mod(4*Math.floor(mod(q,30)/2),15)/3)];
const B=(y,m)=>({水:2,木:3,金:4,土:5,火:6})[N(Array.from({length:60},(_,i)=>i).find(q=>q%10===mod(2*y+2+mod(m-2),10)&&q%12===m))];
const Z=(k,d)=>{let c=Math.ceil(d/k),r=k*c-d;return mod(1+c+(r%2?-r:r))};
const names=["紫微","天机","太阳","武曲","天同","廉贞","天府","太阴","贪狼","巨门","天相","天梁","七杀","破军"];
const rows=["廉贞 破军 武曲 太阳","天机 天梁 紫微 太阴","天同 天机 文昌 廉贞","太阴 天同 天机 巨门","贪狼 太阴 右弼 天机","武曲 贪狼 天梁 文曲","太阳 武曲 太阴 天同","巨门 太阳 文曲 文昌","天梁 紫微 天府 武曲","破军 巨门 太阴 贪狼"].map(x=>x.split(" "));
const aux=(y,e,m,d,h)=>{let M=mod(m+1-h),z=Z(B(y,M),d),p=[0,-1,-3,-4,-5,-8].map(i=>mod(z+i)).concat([0,1,2,3,4,5,6,10].map(i=>mod(4-z+i))), a=Object.fromEntries(names.map((s,i)=>[s,p[i]]));let lu=[2,3,5,6,5,6,8,9,11,0][y], l=mod(m+3),r=mod(11-m);
return {...a,命宫:M,身宫:mod(m+1+h),左辅:l,右弼:r,三台:mod(l+d-1),八座:mod(r-d+1),天刑:mod(m+8),天姚:mod(m),文昌:mod(10-h),文曲:mod(4+h),地劫:mod(11+h),天空:mod(11-h),台辅:mod(6+h),封诰:mod(2+h),禄存:lu,擎羊:mod(lu+1),陀罗:mod(lu-1),天马:[2,11,8,5][e%4],龙池:mod(4+e),凤阁:mod(10-e),天哭:mod(6-e),天虚:mod(6+e),红鸾:mod(3-e),天喜:mod(9-e),斗君:mod(e-m+1+h)}};
let checks={month:0,hour:0,day:0,branch:0,doujun:0}, fixed={};
for(let m=1;m<=12;m++){let a=aux(0,0,m,1,0);if(mod(a.左辅+a.右弼)!==2)throw Error();checks.month++;for(let d=1;d<=30;d++){let a=aux(0,0,m,d,0);if(mod(a.三台+a.八座)!==2)throw Error();checks.day++;}}
for(let h=0;h<12;h++){let a=aux(0,0,1,1,h);if(mod(a.文昌+a.文曲)!==2||mod(a.天空+a.地劫)!==10)throw Error();checks.hour++}
for(let e=0;e<12;e++){let a=aux(0,e,1,1,0);if(mod(a.龙池+a.凤阁)!==2||mod(a.天哭+a.天虚)!==0||mod(a.天喜-a.红鸾)!==6)throw Error();checks.branch++;for(let m=1;m<=12;m++)for(let h=0;h<12;h++){let a=aux(0,e,m,1,h);if(mod(a.斗君+a.命宫)!==mod(e+2))throw Error();checks.doujun++;}}
for(let c of [0,2,3,4,10])fixed[c]=branches.filter((_,i)=>mod(2*i)===c);
let counts=rows[0].map((_,i)=>new Set(rows.map(r=>r[i])).size),allStars=[...new Set(rows.flat())], freq=Object.fromEntries(allStars.map(s=>[s,rows.flat().filter(x=>x===s).length]));
const groups={主星:names,月系:["左辅","右弼","天刑","天姚"],月日系:["三台","八座"],时系:["文昌","文曲","地劫","天空","台辅","封诰"],年干系:["禄存","擎羊","陀罗"],年支系:["天马","龙池","凤阁","天哭","天虚","红鸾","天喜"],斗君:["斗君"],命身:["命宫","身宫"]};
let cases=0, change={};for(let g of [...Object.keys(groups),"四化"])change[g]={abs:0,rel:0,absAny:0,relAny:0};
for(let h=0;h<12;h++)for(let d=1;d<=29;d++){let a=aux(3,3,6,d,h),b=aux(3,3,7,d,h);cases++;for(let [g,n] of [...Object.entries(groups),["四化",rows[3]]]){let x=n.filter(s=>a[s]!==b[s]).length,y=n.filter(s=>mod(a.命宫-a[s])!==mod(b.命宫-b[s])).length;change[g].abs+=x;change[g].rel+=y;change[g].absAny+=x>0;change[g].relAny+=y>0;}}
let ren={n:0,same:0};for(let m=1;m<=12;m++)for(let d=1;d<=30;d++)for(let h=0;h<12;h++){let a=aux(8,0,m,d,h);ren.n++;ren.same+=a.天府===a.左辅;}
console.log(JSON.stringify({checks,fixed,counts,distinct:allStars.length,freq,cases,change,ren,example:aux(9,0,1,1,1)},null,2));