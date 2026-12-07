// GZ857 independent research. Replay from repository root with node.
import fs from 'node:fs';
function experiment(old){
 const E="木火土金水",map=Array.from({length:9},(_,i)=>{let z=old.rows.find(x=>x.mewa===i+1);return {n:i+1,t:E.indexOf(z.telement),c:E.indexOf(z.tangPhase),color:z.tcolor}});
 const R=(x,y)=>(y-x+5)%5,P=(x,y)=>[x===2||x===4?"O":"X","OX","OO","XX","OOO"][R(x,y)],net=p=>[...p].reduce((a,c)=>a+(c==="O"?1:-1),0);
 const cells=map.flatMap(z=>Array.from({length:5},(_,x)=>({n:z.n,x,t:R(x,z.t),c:R(x,z.c),pt:P(x,z.t),pc:P(x,z.c),nt:net(P(x,z.t)),nc:net(P(x,z.c))})));
 const pairs=map.flatMap(a=>map.map(b=>({a:a.n,b:b.n,t:R(a.t,b.t),c:R(a.c,b.c),pt:P(a.t,b.t),pc:P(a.c,b.c)})));
 const stat={direct:map.filter(z=>z.t===z.c).length,relation:cells.filter(z=>z.t===z.c).length,pebble:cells.filter(z=>z.pt===z.pc).length,sign:cells.filter(z=>Math.sign(z.nt)===Math.sign(z.nc)).length,reverse:cells.filter(z=>z.nt*z.nc<0).length,pairRel:pairs.filter(z=>z.t===z.c).length,pairPeb:pairs.filter(z=>z.pt===z.pc).length};
 const partitions=[...E].map((e,i)=>({e,t:[...new Set(map.filter(z=>z.c===i).map(z=>E[z.t]))],c:[...new Set(map.filter(z=>z.t===i).map(z=>E[z.c]))]}));
 const checks={sourceT:map.map(z=>E[z.t]).join("")==="金水水木土金火金火",sourceC:map.map(z=>E[z.c]).join("")==="水土木木土金金土火",direct:stat.direct===4,relations:stat.relation===20,pebbles:stat.pebble===20,sign:stat.sign===25&&stat.reverse===10,pairRelations:stat.pairRel===23&&stat.pairPeb===20,nonFactor:partitions.filter(z=>z.t.length>1).length===3&&partitions.filter(z=>z.c.length>1).length===3,example:cells.find(z=>z.n===7&&z.x===1).pt==="X"&&cells.find(z=>z.n===7&&z.x===1).pc==="OO"};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
 return {scope:"Frozen GZ788 number attributes; GZ852 relation and pebble operator; independent synthetic 45/81 addresses, not actual natal charts, no historical frequency. Element substitution only; no claim Chinese systems use Tibetan pebbles.",E,map,cells,pairs,stat,partitions,checks};
}
const old=JSON.parse(fs.readFileSync('原始证据/GZ788_藏历梅瓦180年与纳音生肖可逆编码实际输出_chatgpt.json','utf8'));
console.log(JSON.stringify(experiment(old),null,2));
