// GZ940 conditional historical date and scope experiment
import {readFileSync} from 'node:fs';
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json',import.meta.url),'utf8'));
function solve(old){
 const mod=(x,n)=>(x%n+n)%n,R=old.sex,I=Object.fromEntries(R.map(x=>[x.pillar,x])),B={水:8,火:2,木:11,金:5,土:8},st=(e,b)=>mod(b-B[e],12),stage=["生","败","冠带","临官","旺","衰","病","死","墓","绝","胎","养"],roles=["Y","M","D","H"],jdn=(y,m,d,g)=>{let a=Math.floor((14-m)/12),yy=y+4800-a,mm=m+12*a-3;return d+Math.floor((153*mm+2)/5)+365*yy+Math.floor(yy/4)+(g?-Math.floor(yy/100)+Math.floor(yy/400)-32045:-32083)};
 const cases=[{name:"穆宗",ps:["丁酉","癸卯","癸卯","辛酉"],jul:[1537,3,4],greg:[1537,3,14],newMoon:[1537,2,10],day:23,first:"辛巳"},{name:"严嵩",ps:["庚子","己卯","癸卯","辛酉"],jul:[1480,3,3],greg:[1480,3,12],newMoon:[1480,2,11],day:22,first:"壬午"}].map(c=>{
 let rows=c.ps.map(p=>I[p]),matrix=rows.map(x=>rows.map(y=>st(x.element,y.i%12))),edges=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){if(matrix[i][j]===4&&matrix[j][i]===4&&matrix[i][i]!==4&&matrix[j][j]!==4)edges.push(roles[i]+roles[j])}
 let J=jdn(...c.jul,false),G=jdn(...c.greg,true),N=jdn(...c.newMoon,false),solar=[];for(let hour of [0,12,24]){let T=(J-.5+hour/24-8/24-2451545)/36525,rad=x=>x*Math.PI/180,L=mod(280.46646+36000.76983*T+.0003032*T*T,360),M=mod(357.52911+35999.05029*T-.0001537*T*T,360),C=(1.914602-.004817*T-.000014*T*T)*Math.sin(rad(M))+(.019993-.000101*T)*Math.sin(rad(2*M))+.000289*Math.sin(rad(3*M)),lambda=mod(L+C-.00569-.00478*Math.sin(rad(125.04-1934.136*T)),360);solar.push(lambda)}
 let lunarMonth=R.find(x=>x.i%12===2&&x.i%10===mod(2*(rows[0].i%5)+2,10)).pillar;
 return {...c,J,G,N,computedFirst:R[mod(N+49,60)].pillar,computedDay:R[mod(J+49,60)].pillar,offset:J-N,solar,solarMonth:solar.every(x=>x>=345||x<15)?"卯":"other",lunarMonth,rows:rows.map(x=>({pillar:x.pillar,element:x.element})),matrix:matrix.map(row=>row.map(n=>stage[n])),edges};
 });
 const checks={calendarEqual:cases.every(c=>c.J===c.G),dayMatches:cases.every(c=>c.computedDay==="癸卯"&&c.computedFirst===c.first&&c.offset===c.day-1),solarMonth:cases.every(c=>c.solarMonth==="卯"),lunarDiff:cases.every(c=>c.lunarMonth!==c.ps[1]),yearNotEdge:cases.every(c=>!c.edges.some(e=>e.includes("Y"))),dayHour:cases.every(c=>c.edges.includes("DH")),muAmbiguity:cases[0].edges.join()==="MH,DH",yanUnique:cases[1].edges.join()==="DH"};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,cases}));return {scope:"historical date conversion plus low precision modern apparent Sun proxy, not a Datung historical solar-term recomputation; textual hour conditional; stage edges are candidates not empirical fate",cases,checks};
}
console.log(JSON.stringify(solve(old),null,2));
