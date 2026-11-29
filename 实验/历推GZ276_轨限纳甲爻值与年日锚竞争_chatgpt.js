function experiment(){
const mod=(x,n)=>((x%n)+n)%n;
const F=(y,b)=>mod(2*y+2+mod(b-2,12),10),H=(d,b)=>mod(2*d+b,10);
const names=["坤","震","坎","兑","艮","离","巽","乾"], map=new Map;
for(const [st,b,step,mask] of [[0,0,2,7],[8,0,2,7],[1,7,-2,0],[9,7,-2,0],[6,0,2,1],[7,1,-2,6],[4,2,2,2],[5,3,-2,5],[2,4,2,4],[3,5,-2,3]])for(let j=0;j<6;j++)map.set(st*12+mod(b+step*j,12),(mask>>(j%3))&1);
const bits=(f,s,B)=>B.map(b=>map.get(f(s,b)*12+b)),num=arr=>arr.reduce((a,b,i)=>a+(b<<i),0);
const calc=(y,d,delta,p,f=F,h=H)=>{let t=[p,mod(p+delta,12),mod(p+2*delta,12)],g=t.map(b=>mod(b-delta,12));let u=bits(f,y,t),l=bits(h,d,g);return {u,l,hex:8*num(u)+num(l),st:[t.map(b=>f(y,b)),g.map(b=>h(d,b))],t,g,name:names[num(u)]+names[num(l)]};};
const examples=[[7,3,7,6,"离震"],[0,4,11,3,"兑震"],[0,6,10,6,"乾兑"],[6,3,10,9,"艮兑"],[2,5,7,3,"兑乾"],[9,7,1,4,"坎兑"],[0,6,2,4,"乾艮"]];
let out=examples.map(([y,d,k,p,target])=>({target,...calc(y,d,k,p),swapped:calc(d,y,k,p).name,mouseBoth:calc(y,d,k,p,H,H).name,tigerBoth:calc(y,d,k,p,F,F).name,parity:calc(y,d,k,p).st.map(a=>a.map(s=>1-s%2))}));
let n=0,swap=0,bothMouse=0,bothTiger=0,parity=0,dist=Array(64).fill(0),sameY=0,sameD=0,phases={},mapMatch=0,fhStem=0,diffs=[];
for(let y=0;y<10;y++)for(let b=0;b<12;b++){let same=bits(F,y,[b])[0]===bits(H,y,[b])[0];mapMatch+=+same;fhStem+=+(F(y,b)===H(y,b));if(!same)diffs.push([y,b,F(y,b),H(y,b)]);}
for(let y=0;y<10;y++)for(let d=0;d<10;d++)for(let k=0;k<12;k++)for(let p=0;p<12;p++){let a=calc(y,d,k,p);n++;dist[a.hex]++;swap+=+(a.hex===calc(d,y,k,p).hex);bothMouse+=+(a.hex===calc(y,d,k,p,H,H).hex);bothTiger+=+(a.hex===calc(y,d,k,p,F,F).hex);let q=a.st.map(a=>num(a.map(s=>1-s%2)));parity+=+(a.hex===8*q[0]+q[1]);sameY+=+(a.hex===calc(y+5,d,k,p).hex);sameD+=+(a.hex===calc(y,d+5,k,p).hex);(phases[k]??=new Set).add(a.hex)}
let shi=new Map;for(let p=0;p<8;p++){let v=p*9;[6,1,2,3,4,5,4,3].forEach((s,j)=>{if(j>=1&&j<=5)v^=1<<(j-1);if(j===6)v^=8;if(j===7)v^=7;shi.set(v,s);});}
const years={};for(let a=0;a<6;a++)for(let e of [-1,1]){let hist={};for(let t=0;t<60;t++){let M=mod(a+e*Math.floor(t/10),6),S=mod(a+3-e*t,6);let diff=mod(S-M,6);hist[diff]=(hist[diff]||0)+1;}years[a+":"+e]=hist}
const result={mapSize:map.size,examples:out.map(x=>({...x,shi:shi.get(x.hex),ying:1+mod(shi.get(x.hex)-1+3,6)})),n,swap,bothMouse,bothTiger,parity,sameY,sameD,mapMatch,fhStem,diffs,reachable:dist.filter(Boolean).length,dist,phaseReach:Object.values(phases).map(s=>s.size),shiSize:shi.size,exampleMatches:out.filter(x=>x.target===x.name).length,years:years["0:1"]};
if(result.mapSize!==60||result.exampleMatches!==6||shi.size!==64||result.n!==14400)throw Error(JSON.stringify(result));return result;}
console.log(JSON.stringify(experiment(),null,2));
