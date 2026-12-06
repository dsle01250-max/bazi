import fs from "node:fs";
function experiment(a,b,c){
 const checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)},mod=(n,m)=>(n%m+m)%m,w=n=>1+mod(n-1,9);
 const ring=[1,8,3,4,9,2,7,6],star=["","蓬","芮","冲","辅","禽","心","柱","任","英"],gate=["","休","死","伤","杜",null,"开","惊","生","景"];
 const shift=(p,k)=>ring[mod(ring.indexOf(p)+k,8)],offset=(x,y)=>mod(ring.indexOf(y)-ring.indexOf(x),8);
 const fixed=(K,s,t)=>{const q=Math.floor(t/10),r=t%10,o=w(K+s*q),A=[0,-1,-2,-3,0,1,2,3,4,5];return {t,q,r,o,v:r===0?o:w(K+s*A[r]),vRel:w(o+s*A[r]),d:w(o+s*r),star:star[o],gate:gate[o]}};
 const rows=c.sample.map(r=>({...fixed(1,1,r.i),g:r.han,z:r.z}));
 check("reused GZ799 five day sixty hour address",rows.length===60&&rows.every((r,i)=>r.t===i&&r.g===r.r));
 check("frozen GZ625 and GZ626 raw model consistency",rows.every((r,i)=>r.v===a.rows[i].v0&&r.vRel===a.rows[i].v1&&r.d===a.rows[i].d)&&b.rows.every((r,i)=>{let z=fixed(9,-1,i);return z.v===r.v0&&z.vRel===r.v1&&z.d===r.d}));
 const source=[
 {id:"Y1-JiaZi",K:1,t:0,field:"star",obs:"蓬"},
 {id:"Y1-JiaZi",K:1,t:0,field:"v",obs:1},
 {id:"Y1-YiChou",K:1,t:1,field:"star",obs:"蓬"},
 {id:"Y1-YiChou",K:1,t:1,field:"v",obs:9},
 {id:"Y1-JiaXu",K:1,t:10,field:"star",obs:"芮"},
 {id:"Y7-JiaZi",K:7,t:0,field:"gate",obs:"惊"},
 {id:"Y7-JiaZi",K:7,t:0,field:"d",obs:7},
 {id:"Y7-YiChou",K:7,t:1,field:"gate",obs:"惊"},
 {id:"Y7-YiChou",K:7,t:1,field:"d",obs:8},
 {id:"Y7-JiaXu",K:7,t:10,field:"gate",obs:"生"},
 {id:"Y1-DingMao",K:1,t:3,field:"v",obs:4},
 {id:"Y1-GuiYou",K:1,t:9,field:"d",obs:1},
 {id:"Y1-GuiYou",K:1,t:9,field:"gate",obs:"休"},
 {id:"Y1-GuiYou",K:1,t:9,field:"star",obs:"蓬"},
 {id:"Y1-BingYin",K:1,t:2,field:"v",obs:8}
 ].map(r=>({...r,pred:fixed(r.K,1,r.t)[r.field],relative:r.field==="v"?fixed(r.K,1,r.t).vRel:fixed(r.K,1,r.t)[r.field]}));
 check("14/15 explicit field constraints with DingMao literal exception",source.filter(r=>r.obs===r.pred).length===14&&source.filter(r=>r.obs!==r.pred)[0].id==="Y1-DingMao");
 check("literal samples cannot distinguish old fixed and relative star candidates",source.every(r=>r.pred===r.relative));
 const target=[{t:3,layer:"gate",name:"开",from:6,to:3},{t:3,layer:"gate",name:"生",from:8,to:9},{t:3,layer:"stem",name:"乙",from:9,to:3},{t:3,layer:"stem",name:"丁",from:7,to:9},{t:9,layer:"stem",name:"丙",from:8,to:1}].map(r=>{let s=rows[r.t];const k=offset(s.o,r.layer==="gate"?s.d:s.v);return {...r,k,pred:shift(r.from,k),oneGate:shift(r.from,offset(s.o,s.d)),oneStar:shift(r.from,offset(s.o,s.v)),fly:w(r.from+(r.layer==="gate"?s.d:s.v)-s.o)}});
 check("five placement constraints match separate rim shifts",target.every(r=>r.pred===r.to));
 check("single shift and numeric flying fail",["oneGate","oneStar","fly"].every(k=>target.some(r=>r[k]!==r.to)));
 const fit=[];for(let d of [1,-1])for(let k=0;k<8;k++){const pts=target.filter(r=>r.t===3&&r.layer==="stem");fit.push({d,k,count:pts.filter(r=>ring[mod(d*ring.indexOf(r.from)+k,8)]===r.to).length})}
 check("DingMao two stem sites uniquely determine rim transform",fit.filter(r=>r.count===2).length===1&&fit.find(r=>r.count===2).k===6&&fit.find(r=>r.count===2).d===1);
 const combos=target.filter(r=>r.t===3);let both=[];for(let k=0;k<8;k++)both.push({k,count:combos.filter(r=>shift(r.from,k)===r.to).length});
 check("no common ring rotation for four DingMao placements",Math.max(...both.map(r=>r.count))===2);
 const g9=[{name:"九天",p:4},{name:"九地",p:3},{name:"太阴",p:7},{name:"六合",p:6}].map((r,i)=>({...r,offset:[1,2,-2,-3][i],ringPred:shift(9,[1,2,-2,-3][i]),reverseRingPred:shift(9,[-1,-2,2,3][i]),flyPred:w(9+[1,2,-2,-3][i]),rawDelta:mod(r.p-9,9)}));
 check("four deity offsets uniquely select reverse rim among tested directions and numeric sequence",g9.every(r=>r.reverseRingPred===r.p)&&["ringPred","flyPred"].every(k=>g9.some(r=>r[k]!==r.p)));
 const split=[{t:0,source:"直使天蓬宿",p:1},{t:1,source:"直使天芮宿",p:2}].map(r=>({...r,identity:rows[r.t].o,starLanding:rows[r.t].v,gateLanding:rows[r.t].d}));
 check("two Zhishi star labels agree with gate landing and differ from star landing at second time",split.every(r=>r.p===r.gateLanding)&&split[1].p!==split[1].starLanding);
 return {scope:"Received Taibai explicit hypothetical examples, not dated original charts. Fixed/relative candidates inherited GZ625/626; no new full-table reconstruction. Five pair placements interpreted as heaven stems coupled to star rim and independent gate rim; center unobserved. Literal DingMao value 4 retained. First exploratory deity direction assertion failed; corrected to reverse-rim. No divination efficacy.",checks,ring,rows,source,target,fit,both,g9,split,scores:{literal:source.filter(r=>r.obs===r.pred).length,total:source.length,placements:Object.fromEntries(["pred","oneGate","oneStar","fly"].map(k=>[k,target.filter(r=>r[k]===r.to).length]))}};
}
const a=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ625_阳一局六十时与幻图反射实际输出_chatgpt.json","utf8"));
const b=JSON.parse(fs.readFileSync(process.argv[3]||"原始证据/GZ626_阴九局原表与中心时日实际输出_chatgpt.json","utf8"));
const c=JSON.parse(fs.readFileSync(process.argv[4]||"原始证据/GZ799_周公孔子月时三数降维与太白阴经五日起干实际输出_chatgpt.json","utf8"));
console.log(JSON.stringify(experiment(a,b,c),null,2));
