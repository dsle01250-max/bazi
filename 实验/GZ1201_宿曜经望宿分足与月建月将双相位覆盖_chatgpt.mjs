import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
function audit(x,y,g){
const groups=[["娄4","胃4","昴1"],["昴3","毕4","觜2"],["觜2","参4","井3"],["井1","鬼4","柳4"],["星4","张4","翼1"],["翼3","轸4","角2"],["角2","亢4","氐3"],["氐1","房4","心4"],["尾4","箕4","斗1"],["斗3","女4","虚2"],["虚2","危4","室3"],["室1","壁4","奎4"]];
const names=[..."翼角氐心箕女室娄昴觜鬼星"],upper=[..."星翼角氐心箕牛虚室奎胃毕"],mod=n=>(n%12+12)%12;
const fit=(s,m)=>Number(groups[m].find(v=>v[0]===s)?.[1]??0);
const rows=names.map((n,i)=>{const b=mod(i+2),r1=x.rows.find(r=>r.i===b&&r.c===1),r2=x.rows.find(r=>r.i===b&&r.c===2),sun1=mod(10-r1.j),sun2=mod(10-r2.j),m1=mod(sun1+6),m2=mod(sun2+6);return{month:i+1,b,name:n,upper:upper[i],sun1,sun2,m1,m2,name1:fit(n,m1),name2:fit(n,m2),upper1:fit(upper[i],m1),upper2:fit(upper[i],m2),nameSet:groups.flatMap((v,j)=>v.some(w=>w[0]===n)?[j]:[])}});
const stats=Object.fromEntries(["name1","name2","upper1","upper2"].map(k=>[k,{hit:rows.filter(r=>r[k]>0).length,feet:rows.reduce((s,r)=>s+r[k],0)}]));
const categories={both:rows.filter(r=>r.name1&&r.name2).map(r=>r.month),only1:rows.filter(r=>r.name1&&!r.name2).map(r=>r.month),only2:rows.filter(r=>!r.name1&&r.name2).map(r=>r.month),neither:rows.filter(r=>!r.name1&&!r.name2).map(r=>r.month)};
const totals={};for(const f of groups.flat())totals[f[0]]=(totals[f[0]]||0)+Number(f[1]);
const checks={prior360:g.m28===360&&g.match15===0,sourceNames:y.months.every(r=>names[r.t1299Month-1]===r.expected),palaces12:groups.length===12&&groups.every(v=>v.reduce((s,f)=>s+Number(f[1]),0)===9),mansion27:Object.keys(totals).length===27&&Object.values(totals).every(v=>v===4),full108:Object.values(totals).reduce((a,b)=>a+b,0)===108,phase9and9:stats.name1.hit===9&&stats.name2.hit===9,union12:categories.neither.length===0,threeEach:categories.only1.length===3&&categories.only2.length===3&&categories.both.length===6,allNamedFeet:rows.every(r=>r.name1+r.name2===4),upperNegative:stats.upper1.hit===0&&stats.upper2.hit===4,anchorNotSame:rows.every(r=>r.name!==r.upper)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return{scope:"textual pada allocation and ideal month-general sun-sign proxy plus opposition, not actual full moon, tropical/sidereal equality, or historical phase selector; reuse old 360-table result",groups,rows,stats,categories,checks};}

const sources=[{"path":"原始证据/GZ1200_日月双主管与月建月将相位分层实际输出_chatgpt.json","blob":"bee12206bfb7f3cb90743a4e14b9ff44dd8aa13d"},{"path":"原始证据/GZ867_藏汉十二望宿与二十八宿分组跨层判别实际输出_chatgpt.json","blob":"9f9a6fff87bef184c95f4f1a1d8ed575e22f91a6"},{"blob":"467bd93b07139ebc990200b2aa406e5f3d8cd30a"}];
const a=JSON.parse(readFileSync(process.argv[2]||sources[0].path,'utf8')),b=JSON.parse(readFileSync(process.argv[3]||sources[1].path,'utf8')),g=JSON.parse(process.argv[4]?readFileSync(process.argv[4],'utf8'):execFileSync('git',['cat-file','blob',sources[2].blob],{encoding:'utf8'}));
console.log(JSON.stringify({sources,...audit(a,b,g)},null,2));
