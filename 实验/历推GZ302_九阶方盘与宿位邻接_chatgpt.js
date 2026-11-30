// GZ302: V8/Node, geometry and labeled graph, not ephemeris.
function experiment(){
const rows=[
["V:ī","N:Dhanishta","N:Shatabhisha","N:PurvaBhadra","N:UttaraBhadra","N:Revati","N:Ashwini","N:Bharani","V:a"],
["N:Shravana","V:ṝ","L:ga","L:sa","L:da","L:cha","L:la","V:u","N:Krittika"],
["N:Abhijit","L:kha","V:ai","R:Aquarius","R:Pisces","R:Aries","V:ḷ","L:a","N:Rohini"],
["N:UttaraAshadha","L:ja","R:Capricorn","V:aḥ","T:Rikta","V:o","R:Taurus","L:va","N:Mrigashira"],
["N:PurvaAshadha","L:bha","R:Sagittarius","T:Jaya","T:Purna","T:Nanda","R:Gemini","L:ka","N:Ardra"],
["N:Moola","L:ya","R:Scorpio","V:aṃ","T:Bhadra","V:au","R:Cancer","L:ha","N:Punarvasu"],
["N:Jyeshtha","L:na","V:e","R:Libra","R:Virgo","R:Leo","V:ḹ","L:ḍa","N:Pushya"],
["N:Anuradha","V:ṛ","L:ta","L:ra","L:pa","L:ṭa","L:ma","V:ū","N:Ashlesha"],
["V:i","N:Vishakha","N:Swati","N:Chitra","N:Hasta","N:UttaraPhalguni","N:PurvaPhalguni","N:Magha","V:ā"]];
const a=rows.flat(),stars=["Krittika","Rohini","Mrigashira","Ardra","Punarvasu","Pushya","Ashlesha","Magha","PurvaPhalguni","UttaraPhalguni","Hasta","Chitra","Swati","Vishakha","Anuradha","Jyeshtha","Moola","PurvaAshadha","UttaraAshadha","Abhijit","Shravana","Dhanishta","Shatabhisha","PurvaBhadra","UttaraBhadra","Revati","Ashwini","Bharani"];
const types={},inbound=Array(81).fill(0),frontAll=Array(81).fill(0),edgeSets={left:new Set(),right:new Set(),front:new Set()},mod=(x,n)=>(x%n+n)%n;
for(let x of a)types[x[0]]=(types[x[0]]||0)+1;
function ray(r,c,dr,dc){let out=[];for(r+=dr,c+=dc;r>=0&&r<9&&c>=0&&c<9;r+=dr,c+=dc)out.push(r*9+c);return out;}
let records=stars.map((s,i)=>{let id=a.indexOf("N:"+s),r=Math.floor(id/9),c=id%9,dr=r===0?1:r===8?-1:0,dc=c===0?1:c===8?-1:0;let left=ray(r,c,dr-dc,dc+dr),right=ray(r,c,dr+dc,dc-dr),front=ray(r,c,dr,dc);for(let j of [...left,...right])inbound[j]++;for(let j of front)frontAll[j]++;
let targets=[left.at(-1),right.at(-1),front.at(-1)].map(j=>stars.indexOf(a[j].slice(2)));["left","right","front"].forEach((x,k)=>edgeSets[x].add(i+","+targets[k]));return {s,i,id,left:left.map(j=>a[j]),right:right.map(j=>a[j]),front:a[front.at(-1)],frontAll:front.map(j=>a[j]),targets,offsets:targets.map(k=>mod(k-i,28))};});
let distribution={};a.forEach((x,i)=>{let k=x[0]+":"+inbound[i];distribution[k]=(distribution[k]||0)+1});
let offsets=[0,1,2].map(k=>[...new Set(records.map(x=>x.offsets[k]))].sort((a,b)=>a-b));let frontOpp=records.filter(x=>x.offsets[2]===14).length;
let rotations=[];for(let k=0;k<28;k++){let hits=[0,0,0];for(let i=0;i<28;i++){let j=mod(i+k,28);for(let t=0;t<3;t++)hits[t]+=mod(records[i].targets[t]+k,28)===records[j].targets[t];}rotations.push(hits);}
let recips={};for(let x of ["left","right","front"]){recips[x]=[...edgeSets[x]].filter(k=>{let [i,j]=k.split(",");return edgeSets[x].has(j+","+i)}).length;}
let lr=[...edgeSets.left].filter(k=>{let [i,j]=k.split(",");return edgeSets.right.has(j+","+i)}).length;
const T=records.map(x=>x.targets),todo=new Set(T.map((_,i)=>i));let components=[];
while(todo.size){let q=[[...todo][0]],out=[];todo.delete(q[0]);while(q.length){let i=q.shift();out.push(i);for(let j of T[i])if(todo.has(j)){todo.delete(j);q.push(j)}}out.sort((a,b)=>a-b);let perm=null;
if(out.length===8){function back(p,rest){if(perm)return;if(!rest.length){if(p.every((v,i)=>[1,2,4].every(k=>T[v].includes(p[i^k]))))perm=p;return;}for(let j=0;j<rest.length;j++)back([...p,rest[j]],rest.filter((_,k)=>k!==j));}back([],out);}
components.push({vertices:out,cubeLabel:perm,complete4:out.length===4&&out.every(i=>T[i].length===3&&T[i].every(j=>out.includes(j)))});}
const formulas=records.filter(x=>x.targets.every((v,k)=>v===mod(x.i+[13,-1,20][k]-2*(x.i%7),28))).length;
function magic(n){let a=Array(n*n).fill(0),r=0,c=Math.floor(n/2);for(let k=1;k<=n*n;k++){a[r*n+c]=k;let x=mod(r-1,n),y=mod(c+1,n);if(a[x*n+y])r=mod(r+1,n);else{r=x;c=y;}}return a;}
function lineSum(a){let lines=[];for(let r=0;r<9;r++){lines.push(a.slice(r*9,r*9+9).reduce((a,b)=>a+b,0));lines.push(Array.from({length:9},(_,c)=>a[c*9+r]).reduce((a,b)=>a+b,0));}lines.push(Array.from({length:9},(_,r)=>a[r*10]).reduce((a,b)=>a+b,0),Array.from({length:9},(_,r)=>a[r*9+8-r]).reduce((a,b)=>a+b,0));return {all:lines,valid:lines.filter(x=>x===369).length};}
return {rows,types,distribution,records,offsets,frontOpp,rotations,recips,lr,components,formulas,center:{diag:inbound[40],frontAll:frontAll[40]},control:{rowMajor:lineSum(Array.from({length:81},(_,k)=>k+1)),siam:lineSum(magic(9))},inbound,frontAll};}
console.log(JSON.stringify(experiment(),null,2));
