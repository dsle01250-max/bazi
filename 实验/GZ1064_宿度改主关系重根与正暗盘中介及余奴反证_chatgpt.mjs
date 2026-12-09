function run(cases){
 const E=["木","火","土","金","水"],mod=(a,b)=>(a%b+b)%b,role=(m,x)=>{let i=E.indexOf(m),j=E.indexOf(x);return i<0||j<0?null:["同类","我生","我克","克我","生我"][mod(j-i,5)]};
 const rows=cases.map(c=>({n:c.n,ds:c.ds,base:c.original,changed:c.target,static:c.palace,comparable:E.includes(c.original)&&E.includes(c.target),relationships:E.map(x=>({x,original:role(c.original,x),changed:role(c.target,x),palace:role(c.palace,x)}))}));
 const pure=rows.filter(c=>c.comparable);const altered=pure.flatMap(c=>c.relationships).filter(q=>q.original!==q.changed).length;
 const route=(s,t,u)=>({source:s,mediator:t,anchor:u,direct:role(u,s),leg1:role(t,s),leg2:role(u,t)});
 const paths=[route("木","火","土"),route("金","水","木"),route("水","火","土"),route("土","木","水")];
 const twins=[{anchor:"火",body:"火",extra:"羅",relation:role("火","火"),differentIdentity:true},{anchor:"木",body:"木",extra:"炁",relation:role("木","木"),differentIdentity:true},{anchor:"土",body:"火",extra:"羅",relation:role("土","火"),differentIdentity:true}];
 const checks=[pure.length===4,altered===20,pure.every(c=>c.relationships.filter(q=>q.changed==="生我").length===1),rows.filter(c=>!c.comparable).length===2,paths[0].direct==="克我"&&paths[0].leg1==="生我"&&paths[0].leg2==="生我",paths[1].direct==="克我"&&paths[1].leg1==="生我"&&paths[1].leg2==="生我",paths[2].leg1==="克我"&&paths[2].leg2==="生我",paths[3].direct==="克我"&&paths[3].leg1==="我克"&&paths[3].leg2==="我生",twins.every(t=>t.differentIdentity)];
 if(!checks.every(Boolean))throw Error(JSON.stringify(checks));return {rows,altered,paths,twins,checks};
}
const cases=[{"n":"危","ds":[1,2,3,4,5],"original":"月","target":"土","palace":"土"},{"n":"斗","ds":[21],"original":"木","target":"土","palace":"土"},{"n":"角","ds":[11,12],"original":"木","target":"金","palace":"金"},{"n":"張","ds":[1,2,3],"original":"月","target":"日","palace":"日"},{"n":"井","ds":[29,30],"original":"木","target":"金","palace":"月"},{"n":"奎","ds":[17,18],"original":"木","target":"金","palace":"火"}];
console.log(JSON.stringify(run(cases),null,2));
