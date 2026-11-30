function experiment(){
 const mod=(x,n)=>(x%n+n)%n;
 function grid(n){
 const m=n-2,N=4*m;let p=[];
 for(let k=1;k<=m;k++)p.push([k,n-1]);
 for(let k=m;k>=1;k--)p.push([n-1,k]);
 for(let k=m;k>=1;k--)p.push([k,0]);
 for(let k=1;k<=m;k++)p.push([0,k]);
 const pos=new Map(p.map((v,i)=>[v.join(),i]));
 let T=p.map(([r,c])=>{let dr=r===0?1:r===n-1?-1:0,dc=c===0?1:c===n-1?-1:0;return [[dr-dc,dc+dr],[dr+dc,dc-dr],[dr,dc]].map(([u,v])=>{let x=r,y=c;while(x+u>=0&&x+u<n&&y+v>=0&&y+v<n){x+=u;y+=v;}return pos.get([x,y].join());});});
 let todo=new Set(p.map((_,i)=>i)),comp=[];
 while(todo.size){let q=[[...todo][0]],a=[];todo.delete(q[0]);while(q.length){let i=q.shift();a.push(i);for(let j of T[i])if(todo.has(j)){todo.delete(j);q.push(j)}}let typ=a.length===4&&a.every(i=>new Set(T[i]).size===3)?"K4":a.length===8?"Q3?":"other";
 if(a.length===8){let root=a[0],dist=new Map([[root,0]]),q=[root];while(q.length){let v=q.shift();for(let j of T[v])if(!dist.has(j)){dist.set(j,dist.get(v)+1);q.push(j)}}let ds=[...dist.values()].sort((a,b)=>a-b);let bip=a.every(i=>T[i].every(j=>dist.get(i)%2!==dist.get(j)%2));typ=bip&&ds.join()==="0,1,1,1,2,2,2,3"?"Q3":"other";}
 comp.push({size:a.length,type:typ,vertices:a.sort((a,b)=>a-b)});}
 let formula=T.filter((v,i)=>v.every((j,k)=>j===mod(i+[2*m-1,-1,3*m-1][k]-2*(i%m),N))).length;
 let phase=T.filter((v,i)=>v[2]===mod(i+2*m,N)).length;
 let sym=[];for(let k=0;k<N;k++){if(T.every((v,i)=>v.every((j,t)=>mod(j+k,N)===T[mod(i+k,N)][t])))sym.push(k);}
 return {n,m,N,T,comp,formula,phase,sym};}
 let all=Array.from({length:15},(_,i)=>grid(i+3));
 let g=all.find(x=>x.n===9),w=[13,10,16,5,5,18,10,24.25,7,11,10,16,18,10,17,12,15,11,16,3,8,30,4,14,7,17,19,19];let total=w.reduce((a,b)=>a+b,0);let c=[],z=0;for(let x of w){c.push((z+x/2)*360/total);z+=x;}let res=[];
 for(let shift=0;shift<28;shift++){let err=[],angles=[];for(let i=0;i<28;i++){let j=g.T[i][2],a=Math.abs(((c[mod(i+shift,28)]-c[mod(j+shift,28)]+540)%360)-180);angles.push(a);err.push(180-a);}res.push({shift,mean:err.reduce((a,b)=>a+b,0)/28,min:Math.min(...angles),max:Math.max(...angles),within5:err.filter(x=>x<=5).length});}
 return {grids:all.map(({T,...x})=>x),widths:w,total,angles:res,uniform:{min:Math.min(...g.T.map((v,i)=>Math.min(mod(v[2]-i,28),mod(i-v[2],28))*360/28)),max:180}};
}
console.log(JSON.stringify(experiment(),null,2));
