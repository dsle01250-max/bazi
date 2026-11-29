function run(){
const mod=(x,n)=>((x%n)+n)%n,gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b,scale=63,T=360*scale;
const bounds=n=>Array.from({length:n},(_,i)=>T/n*i),union=(...arrays)=>[...new Set(arrays.flat())].sort((a,b)=>a-b);
const A=830*21,B=2528*7,C=280*63;
const p27=bounds(27),p28=bounds(28),p36=bounds(36),p108=bounds(108);
const inserted=union(p27.filter(x=>x!==C),[A,B]),overlay=union(p27,[A,B]);
const measure=(a,b)=>{let u=union(a,b,[T]),sets=a.map(()=>new Set()),rev=b.map(()=>new Set());let idx=(arr,x)=>arr.findLastIndex(y=>y<=x);for(let i=0;i<u.length-1;i++){let x=(u[i]+u[i+1])/2,j=idx(a,x),k=idx(b,x);sets[j].add(k);rev[k].add(j);}return {joint:u.length-1,ambiguousA:sets.map((s,i)=>[i,[...s]]).filter(x=>x[1].length>1),ambiguousB:rev.map((s,i)=>[i,[...s]]).filter(x=>x[1].length>1)}};
const branches=[..."子丑寅卯辰巳午未申酉戌亥"], zodiac=[..."鼠牛虎兔龙蛇马羊猴鸡狗猪"];
// Base Wang Jian reading as rendered by Kyoto, normalize glyphs; no variant harmonization beyond aliases.
const animals=[["燕","鼠","伏翼"],["牛","蟹","鳖"],["狸","豹","虎"],["猬","兔","貉"],["龙","蛟","鱼"],["鳝","蚯蚓","鱼蛇"],["鹿","马","獐"],["羊","鹰","雁"],["狖","猿","猴"],["雉","鸡","焉"],["狗","狼","豺"],["豕","玃","猪"]];
const rows=branches.map((b,i)=>({b,season:["仲","季","孟"][i%3],phase:mod(1-i,3),picked:animals[i][mod(1-i,3)],expected:zodiac[i],exact:animals[i][mod(1-i,3)]===zodiac[i],semantic:animals[i][mod(1-i,3)]===zodiac[i]||i===5&&animals[i][mod(1-i,3)]==="鱼蛇"}));
const selectors=[...Array(3)].map((_,a)=>[...Array(3)].map((_,b)=>({a,b,hits:rows.filter((r,i)=>mod(a*i+b,3)===r.phase).length}))).flat();
const counts=Array(36).fill(0);let correct=0;for(let n=0;n<756;n++){let a=n%27,b=n%28;let x=mod(28*(a%9)+9*(b%4),36);counts[x]++;correct+=+(x===n%36)}
const faces=Array.from({length:36},(_,i)=>i%7);const day28=Array.from({length:28},(_,i)=>i%7);
const out={unitsPerDegree:scale,selector:{rows,exact:rows.filter(r=>r.exact).length,semantic:rows.filter(r=>r.semantic).length,affine:selectors,constant:selectors.filter(x=>x.a===0)},geometry:{common27_36:p27.filter(x=>p36.includes(x)).length,joint27_36:union(p27,p36).length,joint27_28equal_36:union(p27,p28,p36).length,insert:{startUnits:A,endUnits:B,widthUnits:B-A,percent:(B-A)/T*100,overlayCount:overlay.length,replacementCount:inserted.length,compare27:measure(p27,inserted),compareEqual28:measure(p27,p28),joint27_insert_36:union(p27,inserted,p36).length,joint108_insert:union(p108,inserted).length},fine108:{n27:measure(p108,p27),n36:measure(p108,p36)}},sameTick:{period27_28:lcm(27,28),period27_28_36:lcm(lcm(27,28),36),periodWith60:lcm(lcm(27,28),60),crtHits:correct,total:756,per36:counts,formula:"28*(n mod 9)+9*(n mod 4) mod36"},cyclicSeven:{faceCounts:Array.from({length:7},(_,i)=>faces.filter(v=>v===i).length),day28Counts:Array.from({length:7},(_,i)=>day28.filter(v=>v===i).length),faceWrapContinues:36%7===0,day28WrapContinues:28%7===0,continuousFacePeriod:lcm(36,7)},E5:"OPEN",CI:"NOT_RUN"};
if(out.selector.exact!==11||out.selector.semantic!==12||out.geometry.joint27_36!==54||out.geometry.joint27_28equal_36!==78||out.sameTick.crtHits!==756||inserted.length!==28||out.geometry.insert.joint108_insert!==109)throw Error("regression");return out;
}
console.log(JSON.stringify(run(),null,2));
