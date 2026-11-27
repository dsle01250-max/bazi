// GZ75. All data from T1308 vol 2, Jin shu 11, Han shu 21.
const b=[..."子丑寅卯辰巳午未申酉戌亥"],mod=(x,n)=>(x%n+n)%n;
const names=["玄枵","星纪","析木","大火","寿星","鹑尾","鹑火","鹑首","实沈","大梁","降娄","娵訾"];
// T1308 first list: normalize 己/已 to 巳, 牛 to 午; fold 折木/實況/諏訾 to name aliases.
const rawA=["子午","丑丑","寅寅","卯辰","辰申","巳亥","午未","未卯","申子","酉酉","戌戌","亥巳"];
const A=rawA.map(x=>b.indexOf(x[1]));
const fixed=A.map((v,i)=>v===i?b[i]:null).filter(Boolean);
let seen=new Set(),cycles=[];for(let i=0;i<12;i++){if(seen.has(i))continue;let c=[],j=i;while(!seen.has(j)){seen.add(j);c.push(b[j]);j=A[j]}cycles.push(c)}
const affine=[1,-1].flatMap(s=>Array.from({length:12},(_,c)=>({s,c,n:A.filter((v,i)=>v===mod(s*i+c,12)).length}))).sort((a,b)=>b.n-a.n);
const zodiac=["白羊","金牛","双子","巨蟹","狮子","处女","天秤","天蝎","射手","摩羯","水瓶","双鱼"];
const segments=Array.from({length:12},(_,m)=>{let M=mod(m+2,12),start=mod(315+30*m,360),center=mod(start+15,360),z0=Math.floor(start/30),z1=Math.floor(center/30),x0=mod(10-z0,12),x1=mod(10-z1,12);return {m:m+1,month:b[M],start,center,zodiacBefore:zodiac[z0],zodiacAfter:zodiac[z1],branchBefore:b[x0],branchAfter:b[x1],liuhe:b[mod(1-M,12)],firstHalfMatches:x0===mod(1-M,12),secondHalfMatches:x1===mod(1-M,12)}});
const lodges=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"];
// Han shu integer lodge-degree table: total 365, used only as a common proxy for all three schemes.
const W=[12,9,15,5,5,18,11,26,8,12,10,17,16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17],C=W.reduce((a,v)=>a+v,0);
const start={san:["奎5","胃7","毕12","井16","柳9","张17","轸12","氐5","尾10","斗12","女8","危16"],fei:["奎2","娄10","毕9","井12","柳5","张13","轸7","氐11","尾9","斗10","女6","危14"],cai:["奎8","胃1","毕6","井10","柳3","张12","轸6","亢8","尾4","斗6","女10","危10"],han:["奎5","胃7","毕12","井16","柳9","张18","轸12","氐5","尾10","斗12","女8","危16"]};
const co=x=>W.slice(0,lodges.indexOf(x[0])).reduce((a,v)=>a+v,0)+Number(x.slice(1))-1;
const widths=Object.fromEntries(Object.entries(start).map(([k,v])=>{let p=v.map(co),ws=p.map((x,i)=>mod(p[(i+1)%12]-x,C));return [k,{p,ws,min:Math.min(...ws),max:Math.max(...ws),sum:ws.reduce((a,v)=>a+v,0)}]}));
const out={rawA,A,cycles,fixed,bestAffine:affine.slice(0,4),segments,matchFirst:segments.filter(x=>x.firstHalfMatches).length,matchSecond:segments.filter(x=>x.secondHalfMatches).length,C,widths};
if(new Set(A).size!==12||cycles.map(c=>c.length).sort((a,b)=>a-b).join(",")!=="1,1,1,1,2,6"||out.matchFirst!==0||out.matchSecond!==12||Object.values(widths).some(x=>x.sum!==365))throw Error("GZ75 regression");
console.log(JSON.stringify(out,null,2));