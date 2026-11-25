// P481L8F2n: node this.js frozen-P481L8E.js frozen-P479B1.js
// V8 core replay actually executed; independent CLI NOT_RUN.
const fs=require('fs');
const injection="\n const four={n:0,by:[0,1,2,3].map(()=>({n:0,same:0,early:0,late:0,mae:0,max:0,ordinary:0,special:0})),delta:{n:0,mae:0,max:0,day:0},literal:{n:0,mae:0,max:0,day:0},old:{n:0,day:0},ordinary:0,special:0};\n const oldMp=mp.map(([x,y])=>[x,eq(x,R(4))?R(965):eq(x,R(5))?R(1104):y]);\n const exactMp=lunarNodes.map((v,i)=>[R(i),R(v)]);\n for(let i=1;i<=3;i++)exactMp.push([mul(anomaly,R(i,4)),R([0,1240,0,-1240][i])]);\n exactMp.push([anomaly,R(0)]);exactMp.sort((a,b)=>cmp(a[0],b[0])<0n?-1:1);\n for(const m of months)for(let q=0;q<4;q++){\n let t=mul(add(R(m.k),R(q,4)),moon),p=mod(t,anomaly),i=Number(fl(p)),f=sub(p,R(i)),special=[6,13,20,27].includes(i),mt=sub(t,R(D0)),s=solarCorrection(mt);\n const a=interp(oldMp,p),b=interp(mp,p),c=interp(exactMp,p);\n let literal=b;\n if(special){let cuts={6:[2701,48,-6],13:[2363,-231,-66],20:[2024,-36,18],27:[1686,165,0]},[cut,r1,r2]=cuts[i],h=R(cut,U);literal=add(R(lunarNodes[i]),add(mul(R(r1),cmp(f,h)<=0n?f:h),cmp(f,h)>0n?mul(R(r2),sub(f,h)):R(0)));}\n const dt=x=>add(mt,div(add(s,x),R(U)));\n const g=four.by[q];g.n++;four.n++;g[special?\"special\":\"ordinary\"]++;four[special?\"special\":\"ordinary\"]++;\n const d=fl(dt(c))-fl(mt);g[d<0n?\"early\":d>0n?\"late\":\"same\"]++;\n let diff=Math.abs(num(sub(c,a)))*1440/3040;g.mae+=diff;g.max=Math.max(g.max,diff);\n four.old.n++;four.old.day+=+(fl(dt(c))!==fl(dt(a)));\n for(let [obj,x] of [[four.delta,b],[four.literal,literal]]){let dd=Math.abs(num(sub(c,x)))*1440/3040;obj.n++;obj.mae+=dd;obj.max=Math.max(obj.max,dd);obj.day+=+(fl(dt(c))!==fl(dt(x)));}\n }\n for(const g of four.by)g.mae/=g.n;for(const g of [four.delta,four.literal])g.mae/=g.n;\n";
function run(orig,src,ins){
 const base=orig.slice(0,orig.lastIndexOf("console.log(JSON.stringify(audit("))+"return audit(source);";
 const rates=[297,259,220,180,139,97,42,-64,-106,-148,-189,-229,-267,-297,-289,-250,-211,-171,-130,-87,-18,73,116,157,198,237,276,165];
 const nodes=[0,297,556,776,956,1095,1192,1234,1170,1064,916,727,498,231,-66,-355,-605,-816,-987,-1117,-1204,-1222,-1149,-1033,-876,-678,-441,-165,0];
 const old=nodes.map((x,i)=>i===4?965:i===5?1104:x);
 const nodeResiduals=nodes.slice(0,28).map((n,i)=>nodes[i+1]-n-rates[i]);
 const oldResiduals=old.slice(0,28).map((n,i)=>old[i+1]-n-rates[i]);
 const code=base.replaceAll("89973","89773").replace("776,965,1104,1192","776,956,1095,1192").replace(" return {events:events.length",ins+"\n return {four,events:events.length");
 const r=new Function("source",code)(src);
 if(r.four.n!==6456||r.events!==795||r.unique!==373||nodeResiduals.some(x=>x!==0))throw Error("regression");
 return {nodeResiduals,oldResiduals,...r};
}
console.log(JSON.stringify(run(fs.readFileSync(process.argv[2],'utf8'),fs.readFileSync(process.argv[3],'utf8'),injection),null,2));
