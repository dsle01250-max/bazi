function run(){
const mod=(n,k)=>(n%k+k)%k;
const table="室 壁 娄 毕 井 柳 张 轸 亢 心 斗 女".split(" ");
const theory="室 壁 胃 毕 井 柳 张 轸 亢 心 斗 虚".split(" ");
const solar=[13,15,17,19,22,24,26,28,3,5,8,10],wxz=[13,14,16,19,22,24,26,28,2,5,8,10];
const rows=Array.from({length:70},(_,n)=>({bce:246-n,phase:n%12,table:table[n%12],theory:theory[n%12]}));
const ql=[[7],[4],[1],[9],[15],[10],[8],[2,5],[3,4],[1],[12],[9]], qs=[[21],[19],[16],[25],[25],[20],[22],[18,19],[16,17],[14],[22],[25]];
const stems="甲乙丙丁戊己庚辛壬癸",br="子丑寅卯辰巳午未申酉戌亥";
const tiger=(a,b)=>mod(2*(a%5)+2+mod(b-2,12),10),mouse=(a,b)=>mod(2*(a%5)+b,10);
const inputs="甲乙乙丁丙丁庚辛辛癸壬癸".split("").map(x=>stems.indexOf(x));
const gen=inputs.map((a,i)=>({month:i+1,stem:stems[a],tiger:Array.from(br,(b,j)=>({b,s:stems[tiger(a,j)]})).filter(x=>"庚辛".includes(x.s)),mouse:Array.from(br,(b,j)=>({b,s:stems[mouse(a,j)]})).filter(x=>"丙丁".includes(x.s))}));
function path(start,end,w={}){let b=br.indexOf(start),e=br.indexOf(end);return Array.from({length:mod(e-b,12)+1},(_,i)=>br[mod(b+i,12)]).reduce((v,x)=>v+(w[x]??1),0)}
const L=[path("寅","午",{卯:3}),path("卯","辰",{卯:3}),path("辰","辰"),path("巳","戌",{巳:4}),path("午","子",{午:9}),path("未","戌",{酉:7}),path("申","酉",{酉:7}),path("酉","酉",{酉:7}),[path("戌","子"),path("戌","丑")],path("亥","亥"),path("子","亥",{子:1}),path("丑","酉")].map(v=>Array.isArray(v)?v:[v]);
const rawS=[path("寅","寅",{寅:8}),path("卯","戌",{卯:3}),path("辰","子",{巳:4}),path("巳","巳",{巳:4}),path("午","申",{申:2}),path("午","午",{午:9}),path("申","丑",{申:2}),[path("酉","申",{酉:7}),path("酉","酉",{酉:7})+12],[path("戌","申"),path("戌","酉")],path("亥","巳",{亥:6}),path("子","午"),path("丑","辰")].map(v=>Array.isArray(v)?v:[v]);
const Q=rawS.map((v,i)=>v.map(x=>i===7?x:29-x).sort((a,b)=>a-b));
const exact=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const old=[12,11,17,7,11,9,10,22,9,10,14,9,20,15,11,15,11,15,15,6,9,29,5,18,13,13,13,16],nw=[12,9,15,5,5,18,11.25,26,8,12,10,17,16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17];
const degree=[["old",old],["new",nw]].map(([label,a])=>{const b=a.slice(12).concat(a.slice(0,12)),sum=a.reduce((s,x)=>s+x,0);const get=(z)=>{let d=mod(z,sum),i=0;while(d>=b[i]){d-=b[i++]}return ((i+12)%28)+1};const r=Array.from({length:12},(_,n)=>get(5+n*365.25/12));return {label,sum,r,matches:r.filter((v,i)=>v===wxz[i]).length}});
return {rows,tableTheory12:table.filter((x,i)=>x===theory[i]).length,tableTheory70:rows.filter(x=>x.table===x.theory).length,solarSame:wxz.filter((v,i)=>v===solar[i]).length,gen,L,Q,rawS,ql,qs,longExact:L.filter((v,i)=>exact(v,ql[i])).length,shortExact:Q.filter((v,i)=>exact(v,qs[i])).length,longSplitSum:L[7][0]===ql[7].reduce((a,b)=>a+b),P395:395+105/240,consistent:12*365.25/11,resetInterval:12*365.25-11*(395+105/240),degree};
}
console.log(JSON.stringify(run(),null,2));
