// GZ205: frozen GZ198 replay; only export cache, no fit.
const fs=require('fs'),path=require('path');
const base=fs.readFileSync(path.join(__dirname,'GZ198_日月五星四余干支信息接口_chatgpt.js'),'utf8');
const patched=base.replace("const result={moonN:lunarRows.length","const result={allRows:[...cache.entries()],moonN:lunarRows.length").replace("console.log(JSON.stringify(result,null,2));","return result;");
if(patched===base||!patched.includes("allRows:[...cache.entries()]"))throw Error("patch failure");
const raw=Function("require","__dirname",patched)(require,__dirname);
const mod=(x,n)=>(x%n+n)%n,NY=[..."金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"],A=[..."火孛木金土月水气计罗"],B=[..."子丑寅卯辰巳午未申酉戌亥"],sy=[..."日月木火土金水气孛罗计"],starts={木:11,火:2,土:8,金:5,水:8},stems=[11,6,2,9,2,9,5,0,8,3],P=[0,3,4],stage=(b,a,d=1)=>mod(d*(b-a),12),pass=s=>P.includes(s);
const grid=[];for(let k=0;k<60;k++)for(let b=0;b<12;b++){const e=NY[k>>1],s=k%10;grid.push({e,s,b,n:stage(b,starts[e]),alt:stage(b,e==="土"?5:starts[e]),fire:stage(b,e==="土"?2:starts[e]),stem:stage(b,stems[s],s%2?-1:1)})}
const comp=(a,b)=>({sameStage:grid.filter(r=>r[a]===r[b]).length,samePass:grid.filter(r=>pass(r[a])===pass(r[b])).length,bothPass:grid.filter(r=>pass(r[a])&&pass(r[b])).length});
const result={grid:{n:grid.length,alt:comp("n","alt"),fire:comp("n","fire"),stem:comp("n","stem"),byStem:[...Array(10).keys()].map(s=>({s,n:grid.filter(r=>r.s===s&&r.n===r.stem).length}))},samples:[]};
for(const policy of ["fixed","annual"]){let m=new Map(raw.allRows.filter(([key,v])=>key.endsWith("/"+policy)).map(([key,v])=>[v.j,v]));const calc=v=>{let e=NY[v.enc.yi>>1],s=v.enc.yi%10,p=A[s],r=v.arr[sy.indexOf(p)];if(!r)return null;return {j:v.j,enc:v.enc,e,p,b:B[r.b],stage:stage(r.b,starts[e]),ok:pass(stage(r.b,starts[e])),direction:r.direction}};
let pairs=[...m.values()].filter(v=>v.j>=2280273&&v.j<2280657&&m.has(v.j+21900)).map(v=>[v,m.get(v.j+21900)]).filter(([v,w])=>v.enc.pillars===w.enc.pillars).map(([v,w])=>({a:calc(v),b:calc(w),g:v.enc.g===w.enc.g})).filter(r=>r.a&&r.b);
let sameG=pairs.filter(r=>r.g);result.samples.push({policy,baseRows:m.size,sameFour:pairs.length,sameStage:pairs.filter(r=>r.a.stage===r.b.stage).length,changedPass:pairs.filter(r=>r.a.ok!==r.b.ok).length,sameG:sameG.length,sameGChanged:sameG.filter(r=>r.a.ok!==r.b.ok).length,witness:pairs.find(r=>r.g&&r.a.ok!==r.b.ok)??pairs.find(r=>r.a.ok!==r.b.ok)??null,counts:pairs.reduce((a,r)=>(a[Number(r.a.ok)*2+Number(r.b.ok)]++,a),[0,0,0,0])})}
if(result.samples.some(r=>r.sameFour!==201||r.changedPass!==182||r.sameG!==17||r.sameGChanged!==15))throw Error("regression");
console.log(JSON.stringify(result,null,2));
