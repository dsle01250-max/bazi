// GZ33: actual V8 enumeration of D/Z and the conditional Z constructor.
const d=["土","土","木","火","金","水","日","月","水","金","火","木"],z=["月","土","火","木","水","计","日","月","罗","炁","金","孛"],e={罗:"火",计:"土",孛:"水",炁:"木"},zz=z.map(x=>e[x]??x);
const western=["火","金","水","月","日","水","金","火","木","土","土","木"];
const mod=(x,n=12)=>(x%n+n)%n;
function fits(a,b){let r=[];for(let sign of [1,-1])for(let k=0;k<12;k++)r.push({sign,k,n:a.filter((x,i)=>x===b[mod(sign*i+k)]).length});return r.sort((a,b)=>b.n-a.n)}
const stem=["木","木","火","火","土","土","金","金","水","水"];
const p=stem.map((x,i)=>d.findIndex((v,j)=>v===x&&(i%2===0?j>=1&&j<=5:j===0||j>=8)));
const lu=[2,3,5,6,5,6,8,9,11,0],season=["水","土","木","木","土","火","火","土","金","金","土","水"];
console.log(JSON.stringify({p,fromP:p.map(x=>z[x]),dWestern:fits(d,western),dZ:fits(d,z),dCollapsedZ:fits(d,zz),seasonD:fits(season,d),seasonZ:fits(season,zz),dLu:lu.map((x,i)=>d[x]===stem[i]),reflections:Array.from({length:12},(_,i)=>[i,mod(1-i),d[i],d[mod(1-i)]])}));
function perm(a){if(!a.length)return [[]];return a.flatMap((v,i)=>perm(a.filter((_,j)=>j!==i)).map(p=>[v,...p]))}
const main=["土","火","木","水"],secondary=["计","罗","炁","孛"],all=[];
for(let start of [1,2]){let v=Array(12).fill(null);v[0]=v[7]="月";v[6]="日";main.forEach((x,i)=>v[start+i]=x);let free=v.map((x,i)=>x===null?i:-1).filter(i=>i>=0);for(let rest of perm([...secondary,"金"])){let p=[...v];free.forEach((x,i)=>p[x]=rest[i]);let seq=p.filter(x=>secondary.includes(x));all.push({start,p,ordered:seq.every((x,i)=>x===secondary[i]),fire:(p.indexOf("火")+6)%12===p.indexOf("罗"),wood:(p.indexOf("木")+6)%12===p.indexOf("炁"),soil:p[1]==="土",ji:p[5]==="计",mercury:p[11]==="孛",gold:p[10]==="金",actual:p.every((x,i)=>x===z[i])})}}
let r=all.filter(x=>x.ordered),f=r.filter(x=>x.fire),w=f.filter(x=>x.wood),t=w.filter(x=>x.soil),j=t.filter(x=>x.ji);
console.log(JSON.stringify({base:all.length,ordered:r.length,fire:f.length,bothOpp:w.length,soil:t.length,ji:j.length,mercury:t.filter(x=>x.mercury).length,woodOnly:r.filter(x=>x.wood).length,actual:w.filter(x=>x.actual).length,survivors:w},null,2));
