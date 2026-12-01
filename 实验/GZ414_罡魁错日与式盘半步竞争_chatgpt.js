function run(){
const mod=(x,n)=>(x%n+n)%n,B="子丑寅卯辰巳午未申酉戌亥",N="室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危".split(" ");
const obs="室 奎 胃 毕 井 柳 张 角 氐 心 斗 女".split(" ");
const han={w:[16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17,12,9,15,5,5,18,11,26,8,12,10,17],start:[["危",16],["奎",5],["胃",7],["毕",12],["井",16],["柳",9],["张",18],["轸",12],["氐",5],["尾",10],["斗",12],["女",8]],mid:[["室",14],["娄",4],["昴",8],["井",1],["井",31],["张",3],["翼",15],["角",10],["房",5],["箕",7],["牛",1],["危",1]]};
const widths={han:han.w,gan:[20,15,12,15,11,15,15,6,9,29,5,18,13,13,13,16,12,9,17,7,12,9,10,22,9,10,14,9],ruyin:[20,15,11,15,11,15,15,6,9,29,5,18,13,13,13,16,12,11,17,7,11,9,10,22,9,10,14,9]};
const res={};
for(const [k,w] of Object.entries(widths)){
 let cum=[0];for(const a of w)cum.push(cum.at(-1)+a);let L=cum.at(-1);
 const ix=p=>N[cum.slice(1).findIndex(v=>mod(p,L)<v)];
 const models=[["allBranch",0,false],["allYiMinus",-.5,false],["exceptFirstMinus",-.5,true],["exceptFirstPlus",.5,true],["allYiPlus",.5,false]];
 res[k]={L,models:[]};
 for(const [name,h,except] of models){
 let t=obs.map((_,i)=>(i+(except&&i===0?0:h))*L/12);
 const pred=p=>t.map(v=>ix(p+v));const score=r=>r.filter((v,i)=>v===obs[i]).length;
 let edges=[...new Set([0,L,...t.flatMap(v=>cum.slice(0,-1).map(c=>mod(c-v,L)))])].sort((a,b)=>a-b);
 const seg=edges.slice(0,-1).filter((a,i)=>edges[i+1]-a>1e-9).map(a=>{const j=edges.indexOf(a),b=edges[j+1],r=pred((a+b)/2);return {a,b,r,hit:score(r)}});
 let best=Math.max(...seg.map(x=>x.hit));let fixed=pred(13);res[k].models.push({name,best,segments:seg.filter(x=>x.hit===best),fixed,hit:score(fixed)});
 }
}
const cum=[0];han.w.forEach(x=>cum.push(cum.at(-1)+x));const L=cum.at(-1),pos=([n,d])=>cum[N.indexOf(n)]+d-1,at=p=>N[cum.slice(1).findIndex(x=>mod(p,L)<x)];
const mids=han.mid.map(pos);
const direct={allStart:han.start.map(x=>x[0]),allMid:han.mid.map(x=>x[0]),firstMidRestStart:han.start.map((x,i)=>i===0?han.mid[0][0]:x[0]),halfStep:han.mid.map((x,i)=>at(pos(x)-(i===0?0:L/24))),halfAdjacent:han.mid.map((x,i)=>{let p=pos(x),last=mids[mod(i-1,12)];return at(p-(i===0?0:mod(p-last,L)/2))})};
const score=a=>a.filter((v,i)=>v===obs[i]).length;
const gan="巳子未寅酉辰亥午丑申卯戌",kui="亥午丑申卯戌巳子未寅酉辰";
const gk=Array.from({length:12},(_,i)=>{const b=mod(i+2,12),g=mod(5-5*i,12),k=mod(g+6,12);return {m:i+1,g:B[g],k:B[k],obsG:gan[i],obsK:kui[i],buildRelative:[mod(g-b,12),mod(k-b,12)].sort((a,b)=>a-b)}});
const old={yang:"甲寅 乙卯 甲辰 丁巳,己巳 - 丁未,己未 庚申 辛酉 庚戌 癸亥 - 癸丑".split(" "),yin:"庚戌 辛酉 庚申 丁未,己未 - 丁巳,己巳 甲辰 乙卯 甲寅 癸丑 - 癸亥".split(" "),both:"- - - - 丙午 - - - - - 壬子 -".split(" ")};
const full=b=>["壬癸","甲乙","丙丁","庚辛"][mod(Math.floor((b+1)/3),4)][b%2];
const basic=Array.from({length:12},(_,i)=>{let b=mod(i+2,12),y=mod(-b,12),a=b%6===0?[]:[full(b)+B[b]],z=b%6===0?[]:[full(y)+B[y]],both=b%6===0?[full(b)+B[b]]:[];return {m:i+1,base:{yang:a,yin:z,both},obs:Object.fromEntries(Object.entries(old).map(([k,v])=>[k,v[i]==="-"?[]:v[i].split(",")]))}});
const cases=[{y:809,m:5,d:24,g:"己巳",build:"开",obs:"阴错"},{y:821,m:3,d:8,g:"甲辰",obs:"阴错"},{y:834,m:1,d:3,g:"甲寅",obs:"阳错"},{y:834,m:2,d:23,g:"甲辰",starMonth:3,obs:"阳错"},{y:897,m:6,d:25,g:"己巳",build:"开",obs:"阴错",inferred:true},{y:933,m:6,d:24,g:"己巳",build:"开",obs:"阴错",inferred:true},{y:993,m:3,d:20,g:"戊申",obs:"孤辰",inferred:true}];
const caseResults=cases.map(c=>{let m=c.build?mod(B.indexOf(c.g[1])-"建除满平定执破危成收开闭".indexOf(c.build)-2,12)+1:c.starMonth??c.m;let key=c.obs==="阳错"?"yang":"yin";let test=c.obs==="孤辰"?[3,4,9,10].includes(m)&&["戊申","庚申","壬申","己未","辛未","癸未","甲寅","丙寅","戊寅","乙丑","丁丑","己丑"].includes(c.g):basic[m-1].obs[key].includes(c.g);return {...c,monthUsed:m,test}});
const fixedMatches=basic.flatMap(r=>Object.entries(r.base).flatMap(([k,a])=>a.map(g=>({m:r.m,k,g,hit:r.obs[k].includes(g)}))));
const extra=basic.flatMap(r=>Object.entries(r.obs).flatMap(([k,a])=>a.filter(g=>!r.base[k].includes(g)).map(g=>({m:r.m,k,g}))));
return {obs,han,widths,res,direct,directScores:Object.fromEntries(Object.entries(direct).map(([k,v])=>[k,score(v)])),gk,gkMatches:gk.filter(r=>r.g===r.obsG&&r.k===r.obsK).length,basic,fixedMatches,extra,caseResults};
}
console.log(JSON.stringify(run(),null,2));
