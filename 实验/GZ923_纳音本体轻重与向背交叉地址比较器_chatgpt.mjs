import fs from 'node:fs';
// Usage: node <script> <GZ614 output> <GZ922 output>
function run(n,old){
 const B="子丑寅卯辰巳午未申酉戌亥",A={木:11,火:2,土:8,金:5,水:8},L=["生","沐浴","冠带","临官","旺","衰","病","死","墓","绝","胎","养"],mod=x=>(x+24)%12;
 const N=new Map(n.sex.map(x=>[x.pillar,x.element])),p=(e,b)=>mod(B.indexOf(b)-A[e]),s=(e,b)=>L[p(e,b)];
 const mass=[["壬申","壬寅"],["癸酉","癸卯"],["庚子","庚午"],["辛丑","辛未"]].map(([a,b])=>({a,b,e:N.get(a),own:[s(N.get(a),a[1]),s(N.get(b),b[1])],delta:mod(p(N.get(b),b[1])-p(N.get(a),a[1])),common:[...B].filter(t=>s(N.get(a),t)===s(N.get(b),t)).length}));
 const fire=old.pairs.filter(x=>x.id==="火制金").map(x=>({a:x.s,b:x.t,own:x.own,cross:x.cross}));
 const windows=[...B].map(b=>({b,fire:s("火",b),gold:s("金",b),broad:[10,11,0,1,2,3,4].includes(p("火",b))&&[7,8,9,10].includes(p("金",b)),strict:p("金",b)===9}));
 const pairs=[["辛卯","癸酉"],["戊午","丙子"],["甲寅","庚午"],["甲寅","辛未"]].map(([a,b])=>({a,b,own:[s(N.get(a),a[1]),s(N.get(b),b[1])],common:[...B].filter(t=>s(N.get(a),t)==="旺"&&s(N.get(b),t)==="旺").length}));
 const ghost=[["庚寅","金","寅","绝"],["庚寅","金","申","临官"],["庚午","木","午","死"],["戊申","木","申","绝"],["庚子","木","子","沐浴"]].map(([host,enemy,at,expected])=>({host,enemy,at,expected,own:s(N.get(host),host[1]),atEnemy:s(enemy,at)}));
 const example=["辛未","壬辰","甲申","甲戌"].map(a=>({a,e:N.get(a),own:s(N.get(a),a[1]),month:s(N.get(a),"辰")}));
 const assertions=[];const check=(k,v)=>{if(!v)throw Error(k);assertions.push(k)};
 check("sameElement",mass.every(x=>N.get(x.a)===N.get(x.b)));check("antipodal",mass.every(x=>x.delta===6));check("commonLosesMass",mass.every(x=>x.common===12));check("ownCluster",mass.every(x=>["临官","旺","衰"].includes(x.own[0])&&["绝","胎","养"].includes(x.own[1])));check("eightPairs",fire.length===8);check("goldCrossBroad",fire.every(x=>["死","墓","绝","胎"].includes(x.cross[1])));check("goldExact2",fire.filter(x=>x.cross[1]==="绝").length===2);check("fittedWindow",windows.filter(x=>x.broad).map(x=>x.b).join("")==="子丑寅卯");check("ownWang",pairs.slice(0,2).every(x=>x.own.every(y=>y==="旺")&&x.common===0));check("weakBroad",pairs.slice(2).every(x=>x.own.every(y=>!["生","临官","旺"].includes(y))));check("enemyAddress",ghost.every(x=>x.atEnemy===x.expected));check("fetalHost",ghost[2].own==="胎");check("lightChart",example.map(x=>x.e).join("")==="土水水火");
 return {scope:"Conditional model, no original unified weights, broad window fitted to prior examples, no actual historical birth validation.",mass,fire,windows,pairs,ghost,example,assertions};
}
console.log(JSON.stringify(run(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
