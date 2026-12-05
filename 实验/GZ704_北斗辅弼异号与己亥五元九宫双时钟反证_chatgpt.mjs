import {readFileSync} from 'node:fs';
// GZ704: conditional joint-clock and numbering tests; inputs are pinned prior outputs
function run(tai,fold,magic){
const mod=(x,m)=>(x%m+m)%m, gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a*b/gcd(a,b),S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";
let checks=0;const check=v=>{if(!v)throw Error("check "+checks);checks++};
const pillars=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]),offset=pillars.indexOf("己亥");check(offset===35);
const route=tai.route,grid=magic.counters.grid,loc=Array.from({length:9},(_,i)=>{let p=i+1;for(let y=0;y<3;y++)for(let x=0;x<3;x++)if(grid[y][x]===p)return [x-1,y-1]});
const transforms=[];for(let s of [1,-1])for(let k=0;k<4;k++){let map=loc.map(([x,y])=>{x*=s;for(let j=0;j<k;j++)[x,y]=[-y,x];return loc.findIndex(([u,v])=>u===x&&v===y)+1});check(new Set(map).size===9);transforms.push({s,k,map,match:map.filter((p,i)=>p===(i===7?9:i===8?8:i+1)).length})}
const maxD4=Math.max(...transforms.map(x=>x.match));check(maxD4===7);check(transforms.every(x=>x.map[7]!==9));check(loc[7].every(x=>Math.abs(x)===1)&&loc[8].some(x=>x===0));
const freq=(arr,n=9)=>Array.from({length:n},(_,i)=>arr.filter(x=>x===i).length);
const joint=[];for(let t=0;t<1800;t++){let u=t-offset,cycle=mod(u,300),era=Math.floor(cycle/60),y=cycle%60,continuous=mod(u,9),reset300=cycle%9,reset60=y%9,taiCycle=mod(t,360);joint.push({t,stem:t%60,era,y,taiCycle,continuous,reset300,reset60})}
const distinct=(rows,key)=>new Set(rows.map(key)).size;
const match=(rows,a,b)=>rows.filter(x=>x[a]===x[b]).length;
check(lcm(60,9)===180&&lcm(300,9)===900&&lcm(360,300)===1800&&lcm(lcm(360,300),9)===1800);
check(distinct(joint,x=>[x.era,x.y,x.continuous].join())===900);check(distinct(joint,x=>[x.taiCycle,x.era,x.y,x.continuous].join())===1800);
const eraBlocks=Array.from({length:5},(_,i)=>{let a=joint.filter(x=>x.t>=offset+i*60&&x.t<offset+(i+1)*60);return {era:i,first:a[0].continuous,last:a[a.length-1].continuous,counts:freq(a.map(x=>x.continuous)),sameReset60:match(a,"continuous","reset60")}});check(eraBlocks.map(x=>x.first).join()==="0,6,3,0,6");
let blocks=Array.from({length:6},(_,i)=>{let a=joint.filter(x=>x.t>=i*300&&x.t<(i+1)*300);return {i,sameReset300:match(a,"continuous","reset300"),sameReset60:match(a,"continuous","reset60")}});
let windows=Array.from({length:3},(_,i)=>{let v=Array.from({length:300},(_,j)=>mod(i*300+j,9));return {i,phase:v[0],counts:freq(v),sameReset:v.filter((x,j)=>x===j%9).length}});
check(windows.map(x=>x.phase).join()==="0,3,6");check(match(joint,"continuous","reset300")===600);check(match(joint,"continuous","reset60")===600);
const shiftComparison=Array.from({length:9},(_,phase)=>{let a=Array.from({length:180},(_,t)=>mod(phase-t,9));let matches=a.filter((v,t)=>v===mod(-t,9)).length;return {phase,matches}});
check(shiftComparison.filter(x=>x.matches===180).length===1);
const yearAnchors=[0,60,120,180].map(t=>({t,center:1+mod(-t,9)}));check(yearAnchors.map(x=>x.center).join()==="1,4,7,1");
const star12=fold.rows.slice(0,12).map(x=>x.n);check(star12.length===12&&star12.includes(7)&&!star12.includes(8));
let expansions=[];for(let i=0;i<12;i++)for(let j=0;j<12;j++){if(i===j)continue;let v=star12.slice();v[i]=8;v[j]=9;if(new Set(v).size!==9)continue;let counts=freq(v.map(x=>x-1));check(counts.every(x=>x>=1));check(counts.reduce((a,v)=>a+v,0)===12);
let totals=new Set;for(let mask=0;mask<512;mask++){let n=counts.reduce((a,v,k)=>a+((mask>>k&1)?v*30:0),0);totals.add(n)}check(!totals.has(72));expansions.push({i,j,counts,totals:[...totals].sort((a,b)=>a-b)})}
check(expansions.length===80);
const centerVisits=route.filter(x=>x===5).length;check(route.length===10&&centerVisits===2);const singleVisit=Array.from({length:9},(_,i)=>i+1);
let compareRoutes={route,centerVisits,assumedNineDay:{total:route.length*9,center:centerVisits*9},ninePalace:{route:singleVisit,total:9*9,center:9},oldConditionalBest:tai.best.overlap};
check(compareRoutes.assumedNineDay.center===18&&compareRoutes.oldConditionalBest===9);
return {scope:"Wuxing Dayi source gives years/periods but no independent dated starting epoch or reset convention; all joint clocks are conditional, t=0 nominal Jiazi, offset=35 first subsequent Jihai. Palace geometry and star renumbering are separate. 80 hypothetical two-branch replacements preserve all seven stars and add 8/9; not historical algorithm. GZ615 route/dwell reused.",checks,offset,periods:{sexagenaryNine:180,fiveEpochNine:900,taiFiveNine:1800},transforms,maxD4,eraBlocks,windows,blocks,continuousMatches:{reset300:match(joint,"continuous","reset300"),reset60:match(joint,"continuous","reset60"),total:1800},yearAnchors,shiftComparison,joint,expansions,compareRoutes};
}
console.log(JSON.stringify(run(...process.argv.slice(2,5).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
