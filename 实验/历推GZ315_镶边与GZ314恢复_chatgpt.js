// Actual V8 experiment; independent Node CLI not run.
function experiment(){
 const sum=a=>a.reduce((s,v)=>s+v,0), R=n=>Array.from({length:n},(_,i)=>i), mod=(a,n)=>(a%n+n)%n;
 const X=[[28,4,3,31,35,10],[36,18,21,24,11,1],[7,23,12,17,22,30],[8,13,26,19,16,29],[5,20,15,14,25,32],[27,33,34,6,2,9]];
 const G=[[6,28,34,2,36,5],[30,18,21,24,11,7],[29,23,12,17,22,8],[10,13,26,19,16,27],[4,20,15,14,25,33],[32,9,3,35,1,31]];
 const K=[[6,28,34,2,36,5],[4,14,24,25,11,33],[30,19,17,16,22,7],[29,15,21,20,18,8],[10,26,12,13,23,27],[32,9,3,35,1,31]];
 const A=[[19,55,13,65,63,1],[61,35,41,47,21,11],[57,45,23,33,43,15],[3,25,51,37,31,69],[5,39,29,27,49,67],[71,17,59,7,9,53]].map(r=>r.map(v=>(v+1)/2));
 const base=[[8,11,14,1],[13,2,7,12],[3,16,9,6],[10,5,4,15]];
 function core(m){return m.slice(1,-1).map(r=>r.slice(1,-1))}
 function d4(m){let n=m.length,r=m,out=[];for(let i=0;i<4;i++){out.push(r,r.map(x=>[...x].reverse()));r=R(n).map(a=>R(n).map(b=>r[n-1-b][a]))}return out}
 function sim(a,b){return a.flat().filter((v,i)=>v===b.flat()[i]).length}
 function stat(m){let n=m.length;let line=[...m,...R(n).map(c=>m.map(r=>r[c])),R(n).map(i=>m[i][i]),R(n).map(i=>m[i][n-1-i])].map(sum);let c=core(m),pairs=[...R(n-2).map(i=>[m[0][i+1],m[n-1][i+1]]),...R(n-2).map(i=>[m[i+1][0],m[i+1][n-1]]),[m[0][0],m[n-1][n-1]],[m[0][n-1],m[n-1][0]]];return {line,unique:new Set(m.flat()).size,core:c,coreLines:[...c,...R(n-2).map(j=>c.map(r=>r[j])),R(n-2).map(i=>c[i][i]),R(n-2).map(i=>c[i][n-3-i])].map(sum),pairSums:pairs.map(sum),coreMatch:Math.max(...d4(base).map(a=>sim(a,c.map(r=>r.map(x=>x-10))))),panDiag:[...R(n).map(k=>sum(R(n).map(i=>m[i][mod(k+i,n)]))),...R(n).map(k=>sum(R(n).map(i=>m[i][mod(k-i,n)])))]}}
 let names={Anxi:X,Giridhara:G,Kharaqi:K,Ayasofya:A};let stats=Object.fromEntries(Object.entries(names).map(([k,v])=>[k,stat(v)]));
 let comparisons=[];for(let [a,x] of Object.entries(names))for(let [b,y] of Object.entries(names))if(a<b){let eq=sim(x,y),cc=sim(core(x),core(y));comparisons.push({a,b,direct:eq,core:cc,border:eq-cc,bestD4:Math.max(...d4(y).map(v=>sim(x,v))),bestCoreD4:Math.max(...d4(core(y)).map(v=>sim(core(x),v)))})}
 let variants=d4(base).map(c=>X.map((r,i)=>r.map((v,j)=>i>0&&i<5&&j>0&&j<5?c[i-1][j-1]+10:v)));
 const three=[[2,9,4],[7,5,3],[6,1,8]];
 const signatures=d4(three).map(m=>{let f=m.flat(),w=sum(m[0]),t=sum(f);return [Math.min(...f),Math.max(...f),Math.min(...f)+Math.max(...f),12,w,t,t+w,2*(t+w)]});
 const C=1296000, bounds=R(27).flatMap(i=>i===20?[[960000,996000],[996000,1011200]]:i===21?[[1011200,1056000]]:[[i*48000,(i+1)*48000]]);
 const cells=bounds.flatMap(([a,b],i)=>R(4).map(j=>({i,j,a:a+(b-a)*j/4,b:a+(b-a)*(j+1)/4})));
 const overlap=(a,b,c,d)=>Math.max(0,Math.min(b,d)-Math.max(a,c));
 let same28=sum(bounds.map(([a,b],i)=>overlap(a,b,i*C/28,(i+1)*C/28))),same112=sum(cells.map((x,k)=>overlap(x.a,x.b,k*C/112,(k+1)*C/112)));
 let opp=sum(cells.map(x=>{let z=mod(x.i-2,28),y=cells[4*mod(mod(Math.floor(z/7)+2,4)*7+6-z%7+2,28)+3-x.j];return sum([-C,0,C].map(k=>overlap(x.a+C/2,x.b+C/2,y.a+k,y.b+k)))}));
 return {recovery314:{bounds,cells,widths:cells.reduce((a,x)=>(a[x.b-x.a]=(a[x.b-x.a]||0)+1,a),{}),same28,same112,opp,signatures,signatureCount:new Set(signatures.map(a=>a.join(","))).size},GZ315:{base,matrices:names,stats,comparisons,variantCount:new Set(variants.map(a=>JSON.stringify(a))).size,variantValid:variants.filter(a=>stat(a).line.every(x=>x===111)).length,variants}};
}
console.log(JSON.stringify(experiment(),null,2));
