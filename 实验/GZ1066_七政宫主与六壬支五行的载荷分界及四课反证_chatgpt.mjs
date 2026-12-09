const experiment=()=>{
const B=["水","土","木","木","土","火","火","土","金","金","土","水"],P=["土","土","木","火","金","水","日","月","水","金","火","木"],E=["木","火","土","金","水"],n=x=>(x+12)%12;
const rel=(a,b)=>{let i=E.indexOf(a),j=E.indexOf(b);return i<0||j<0?null:["同","生","克","被克","被生"][((j-i)+5)%5]};
const rows=[0,9].map(x=>({upper:3,lower:x,k:n(3-x),star:"火",palace:P[x],branch:B[x],native:rel("火",P[x]),substitution:rel("火",B[x])}));
const valid=P.map((p,x)=>({p,x})).filter(o=>E.includes(o.p));
const stats={same:0,diff:0};for(const {p,x} of valid)for(const e of E)stats[rel(e,p)===rel(e,B[x])?"same":"diff"]++;
const example=(q,root,b)=>q.map((u,i)=>{let l=[null,q[0],b,q[2]][i];return {u,l,branch:rel(B[u],i===0?root:B[l]),palace:rel(P[u],i===0?root:P[l])}});
const historical=example([8,5,7,4],"水",10),song=example([11,8,1,10],"木",4);
const checks=[rows[0].native==="生",rows[1].native==="克",rows[0].substitution==="被克",rows[1].substitution==="克",stats.same+stats.diff===50,stats.diff===35,historical[1].branch==="克",historical[1].palace==="同",song[0].branch==="生",song[0].palace==="同",P.filter(x=>x==="土").length===2&&B.filter(x=>x==="土").length===4];if(checks.some(x=>!x))throw Error("check failed");return {rows,stats,historical,song,checks};
};
console.log(JSON.stringify(experiment(),null,2));
