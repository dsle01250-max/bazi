function run(rows){
const L=["Mars","Venus","Mercury","Moon","Sun","Mercury","Venus","Mars","Jupiter","Saturn","Saturn","Jupiter"],mod=(x,m)=>(x%m+m)%m,z=x=>Math.floor(mod(x,36000)/3000),q=x=>mod(x,3000),part=(x,n)=>Math.floor(q(x)*n/3000);
const models={D1:x=>L[z(x)],D2:x=>["Sun","Moon"][(part(x,2)+z(x)%2)%2],D2_alt:x=>L[mod(z(x)+10*part(x,2),12)],D3:x=>L[mod(z(x)+4*part(x,3),12)],D3_alt:x=>L[mod(z(x)-part(x,3),12)],D9:x=>L[mod(Math.floor(mod(x,36000)*9/3000),12)],D12:x=>L[mod(z(x)+part(x,12),12)],D30:x=>{let a=z(x)%2?[["Venus",5],["Mercury",7],["Jupiter",8],["Saturn",5],["Mars",5]]:[["Mars",5],["Saturn",5],["Jupiter",8],["Mercury",7],["Venus",5]];let v=q(x);for(let [r,w] of a){if(v<w*100)return r;v-=w*100}}};
const scan=pred=>{let arr=[];for(let d=-3000;d<=3000;d++)if(pred(d))arr.push(d);const ranges=[];for(const d of arr){if(!ranges.length||d>ranges.at(-1)[1]+1)ranges.push([d,d]);else ranges.at(-1)[1]=d}return {count:arr.length,ranges}};
const claims=[{...rows[1],claim:"Venus"},rows[2],rows[3]],keep=(r,d)=>z(r.x+d)===r.z;
const result=Object.fromEntries(Object.entries(models).map(([n,f])=>[n,{zero:claims.map(r=>f(r.x)),individual:claims.map(r=>scan(d=>keep(r,d)&&f(r.x+d)===r.claim)),joint1268:scan(d=>claims.slice(1).every(r=>keep(r,d)&&f(r.x+d)===r.claim)),jointAll:scan(d=>claims.every(r=>keep(r,d)&&f(r.x+d)===r.claim)&&keep(rows[0],d))}]));
const all={};for(let x=0;x<36000;x++){const k=Math.floor(x*9/3000);all[k]=(all[k]??0)+1}
const gap=(a,b)=>a.length&&b.length?Math.min(...a.flatMap(([l,h])=>b.map(([i,j])=>Math.max(0,l-j,i-h)))):null;
const gaps=Object.fromEntries(Object.entries(result).map(([n,r])=>[n,gap(r.individual[1].ranges,r.individual[2].ranges)]));
let checks=0;const a=v=>{if(!v)throw Error("assertion "+checks);checks++};
a(Object.keys(all).length===108);a(Object.values(all).every(v=>v===333||v===334));a(Object.values(all).reduce((s,v)=>s+v,0)===36000);a(Array.from({length:12},(_,i)=>models.D3(i*3000)===L[i]).every(Boolean));a(Array.from({length:12},(_,i)=>models.D12(i*3000)===L[i]).every(Boolean));a(Object.values(result).every(r=>r.joint1268.count===0));a(gaps.D9===548);a(gaps.D12===121);a(gaps.D30===681);
return {source:"GZ1028 frozen approximate positions; no new ephemerides",units:"centidegrees",claims,results:result,gaps,checks};
}
const frozen=[{"year":1113,"body":"Moon","x":24508,"z":8},{"year":1113,"body":"Venus","x":30733,"z":10,"face":0},{"year":1268,"body":"Mercury","x":13640,"z":4,"claim":"Mercury"},{"year":1268,"body":"Venus","x":17520,"z":5,"claim":"Jupiter"}];
console.log(JSON.stringify(run(frozen),null,2));
