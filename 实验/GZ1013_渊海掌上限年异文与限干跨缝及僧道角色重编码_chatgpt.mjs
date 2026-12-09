function experiment(){
 const mod=(x,n)=>(x%n+n)%n,checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 const names=["命","貌","福","官","迁","疾","妻","奴","男","田","兄","财"],base=[30,20,22,30,16,14,22,9,9,9,10,10],six=base.map((x,i)=>i===5?12:x),literal=six.map((x,i)=>[7,8,9].includes(i)?40:x),cum=a=>{let n=0;return a.map(v=>n+=v)},c7=cum(base),c6=cum(six),c20=cum(literal);
 check("P357总量",c7[11]===201);check("六年与20年字面",c6[11]===199&&c20[11]===292);
 const palms=[{id:"SDZJ0626",v:[15,25,36,51,59,67,78,82]},{id:"NGJ8922642210287",v:[15,25,36,51,59,67,78,81]},{id:"XPHH printed99",v:[15,25,36,51,59,67,78,81]}],scores=[];
 for(const p of palms)for(const [model,c] of [["7y",c7],["6y",c6],["6y+literal20",c20]])for(const mode of ["floor","ceil","exact"]){const a=c.slice(0,8).map(v=>mode==="floor"?Math.floor(v/2):mode==="ceil"?Math.ceil(v/2):v/2);scores.push({source:p.id,model,mode,hits:a.filter((v,i)=>v===p.v[i]).length,errors:a.map((v,i)=>v-p.v[i])});}
 check("固定舍位全不合",scores.every(x=>x.hits<8));check("七年累计66/77",c7[5]===132&&c7[6]===154&&c6[5]===130&&c6[6]===152);
 const inferred=palms.map(p=>({id:p.id,integerDiff:p.v.map((x,i)=>x-(p.v[i-1]??0))}));check("口诀暗示疾厄8年",inferred.every(x=>x.integerDiff[5]===8&&x.integerDiff[6]===11));check("七年最佳六项",Math.max(...scores.filter(x=>x.model==="7y").map(x=>x.hits))===6);
 const phase=[];for(let t=0;t<c6[11];t++){let a=c7.findIndex(v=>t<v),b=c6.findIndex(v=>t<v);if(a!==b)phase.push({halfYear:t,seven:names[a],six:names[b]});}check("12半岁分歧",phase.length===12);
 const stem=(y,p)=>mod(2*y+2+mod(p-2,12),10);check("丙子丁丑",stem(0,0)===2&&stem(0,1)===3);
 let walk=[];for(let y=0;y<10;y++)for(let m=0;m<12;m++){let rows=Array.from({length:12},(_,k)=>{let p=mod(m+k,12),f=stem(y,p),continuous=mod(stem(y,m)+k,10);return{k,p,f,continuous,delta:mod(continuous-f,10)}});walk.push({y,m,rows,diff:rows.filter(v=>v.delta).length});}
 let w=walk.flatMap(x=>x.rows);check("1440格660分歧",w.length===1440&&w.filter(v=>v.delta).length===660);check("跨缝差2",w.every(v=>[0,2].includes(v.delta)));
 const normal=["命","财帛","兄弟","田宅","男女","奴仆","妻宫","疾厄","迁移","官禄","福德","相貌"],monk=["命","衣钵","徒弟","本师","小师","人缘","道情","疾厄","游行","师号","福德","相貌"],roles=normal.map((v,i)=>({i,normal:v,monk:monk[i],same:v===monk[i],age:base[mod(-i,12)]/2}));check("8换名",roles.filter(x=>!x.same).length===8);
 const collisions=[];for(let m=0;m<12;m++)for(let B=0;B<12;B++){let hits=0;for(let Y=0;Y<12;Y++)hits+=Number(mod(m+B-Y,12)===mod(m-Y,12));collisions.push({m,B,hits});}check("起子仅子生同",collisions.filter(x=>x.hits===12).length===12&&collisions.every(x=>[0,12].includes(x.hits)));
 return {scope:"Conditional half-year widths, not exact historical dates; literal 四十之半=20 countermodel; 4.5 from star texts. Fixed vs continuous stem, same role addresses, transferred ages hypothetical; same birthday gate and year label for anchor comparison.",names,base,six,literal,c7,c6,c20,palms,inferred,scores,phase,walk,roles,collisions,checks};
}
console.log(JSON.stringify(experiment(),null,2));
