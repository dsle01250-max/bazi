// GZ32: enumeration of map candidates. Historical dependence of input graphs is not resolved.
const groups=[["火","孛"],["木","金"],["土","月"],["水","炁"],["计","罗"]];
const yang=new Set(["火","木","土","水","计"]);
const Z=["月","土","火","木","水","计","日","月","罗","炁","金","孛"];
const norm=(a,b)=>[a,b].sort().join("/");
const setOf=(arr)=>new Set(arr.map(([x,y])=>norm(x,y)));
const H=setOf([["月","火"],["孛","水"],["木","炁"],["金","计"],["土","罗"]]);
const opp=setOf(Array.from({length:6},(_,i)=>[Z[i],Z[i+6]]).filter(x=>!x.includes("日")));
const L=setOf(Array.from({length:6},(_,i)=>[Z[i],Z[(13-i)%12]]).filter(x=>!x.includes("日")));
const h=Array.from({length:5},(_,i)=>[i,i+5]),c=Array.from({length:5},(_,i)=>[i,9-i]),std=[[0,6],[1,7],[2,8],[3,9]],adj=Array.from({length:5},(_,i)=>[2*i,2*i+1]);
const score=(p,edges,target)=>edges.reduce((n,[i,j])=>n+Number(target.has(norm(p[i],p[j]))),0);
const actual=["火","孛","木","金","土","月","水","炁","计","罗"];
let rows=[];
for(let r=0;r<5;r++)for(let m=0;m<32;m++){let p=Array.from({length:10},(_,s)=>groups[(Math.floor(s/2)+r)%5][(s%2)^((m>>Math.floor(s/2))&1)]);rows.push({r,m,p,Y:p.every((a,i)=>yang.has(a)===(i%2===0)),H:score(p,h,H),C:score(p,c,opp),std:score(p,std,opp),L:score(p,adj,L),actual:p.every((x,i)=>x===actual[i])})}
const summary=rs=>({n:rs.length,H:rs.filter(x=>x.H===5).length,C:rs.filter(x=>x.C===5).length,HC:rs.filter(x=>x.H===5&&x.C===5).length,maxStd:Math.max(...rs.map(x=>x.std)),stdDist:rs.reduce((a,x)=>(a[x.std]=(a[x.std]||0)+1,a),{}),L:rs.filter(x=>x.L===5).length});
const E={"木":0,"炁":0,"火":1,"罗":1,"土":2,"计":2,"金":3,"水":4,"孛":4,"月":null};
const F=[2,3,4,0,1], lu=[2,3,5,6,5,6,8,9,11,0],P=[2,11,3,10,1,0,4,9,5,8];
const negative=rows.filter(x=>x.Y).map(({r,p})=>{let pairs=F.map((f,i)=>({i,stars:[p[i],p[i+5]],values:[E[p[i]],E[p[i+5]]],f}));return {r,any:pairs.filter(x=>x.values.includes(x.f)).length,both:pairs.filter(x=>x.values.every(y=>y===x.f)).length,first:pairs.filter(x=>x.values[0]===x.f).length,second:pairs.filter(x=>x.values[1]===x.f).length,yang:pairs.filter(x=>E[p[x.i%2===0?x.i:x.i+5]]===x.f).length,lu:p.filter((x,i)=>x===Z[lu[i]]).length,palace:p.filter((x,i)=>x===Z[P[i]]).length,own:p.filter((x,i)=>E[x]===Math.floor(i/2)).length}});
console.log(JSON.stringify({H:[...H],opp:[...opp],L:[...L],all:summary(rows),Y:summary(rows.filter(x=>x.Y)),YH:rows.filter(x=>x.Y&&x.H===5),negative},null,2));
