import {readFileSync} from 'node:fs';
function run(a,b,c){
const mod=(n,m)=>(n%m+m)%m,S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",I=Object.fromEntries(b.sex.map(x=>[x.pillar,x])),start={水:8,火:2,木:11,金:5,土:8},roles=["Y","M","D","H"],coeff=c.stages.at(-1).survivors[0];
function pillar(s,h){return S[mod(s,10)]+B[mod(h,12)]}
function hour(d,h){return pillar(coeff.a*d+coeff.b*h+coeff.c,h)}
function edge(ps){const r=ps.map(p=>I[p]),stage=(i,j)=>mod(r[j].i%12-start[r[i].element],12),out=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(stage(i,j)===4&&stage(j,i)===4&&stage(i,i)!==4&&stage(j,j)!==4)out.push(roles[i]+roles[j]);return out}
const lu=[2,3,5,6,5,6,8,9,11,0];
const cases=a.cases.map(v=>{
const Y=v.ps[0],D=b.sex[mod(v.J+49,60)].pillar,d=S.indexOf(D[0]),y=S.indexOf(Y[0]),lunarDay=v.J-v.N+1,section=Math.floor((lunarDay-1)/3),targetStem=S[section],targetBranch=B[lu[section]],solarMonth=B[mod(Math.floor(mod(v.solar[1]-315,360)/30)+2,12)],m=B.indexOf(solarMonth),solarP=pillar(2*y+m,m),lunarP=pillar(2*y+2,2);
const rows=[];for(const [mode,M] of [["solar",solarP],["lunar",lunarP]])for(let h=0;h<12;h++){const H=hour(d,h),ps=[Y,M,D,H],edges=edge(ps);rows.push({mode,h,H,ps,edges,any:edges.length>0,dh:edges.includes("DH"),literalPair:ps.includes("辛酉")&&ps.includes("癸卯"),civilSelector:H[0]===targetStem||H[1]===targetBranch})}
const summary=["solar","lunar"].map(mode=>{const z=rows.filter(r=>r.mode===mode),sel=k=>z.filter(r=>r[k]).map(r=>r.H);return{mode,any:sel("any"),dh:sel("dh"),literalPair:sel("literalPair"),civilSelector:sel("civilSelector"),both:z.filter(r=>r.any&&r.civilSelector).map(r=>r.H),actual:z.find(r=>r.H===v.ps[3])}});
return{name:v.name,J:v.J,N:v.N,lunarDay,section,targetStem,targetBranch,D,solarP,lunarP,rows,summary};
});
const checks={day:cases.every((v,i)=>v.D===a.cases[i].ps[2]),month:cases.every((v,i)=>v.solarP===a.cases[i].ps[1]&&v.lunarP===a.cases[i].lunarMonth),size:cases.every(v=>v.rows.length===24),regression:cases.every((v,i)=>v.summary[0].actual.edges.join()===a.cases[i].edges.join()),civilInvariant:cases.every(v=>v.summary[0].civilSelector.join()===v.summary[1].civilSelector.join()),dhInvariant:cases.every(v=>v.summary[0].dh.join()===v.summary[1].dh.join()),muMonthEdge:cases[0].summary[0].actual.edges.join()==="MH,DH"&&cases[0].summary[1].actual.edges.join()==="DH",yanAnyChange:cases[1].summary[0].any.join()==="壬子,辛酉"&&cases[1].summary[1].any.join()==="辛酉",textualPair:cases.every(v=>v.summary.every(r=>r.literalPair.join()==="辛酉")),selectorRedundancy:cases.every(v=>v.summary.every(r=>r.civilSelector.join()===r.dh.join()))};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,cases}));return{cases,coeff,checks};
}
const [a,b,c]=["原始证据/GZ940_功侔具名历日与纳音交叉作用域实际输出_chatgpt.json","原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json","原始证据/GZ593_早期时干与禄命反演实际输出_chatgpt.json"].map(p=>JSON.parse(readFileSync(p,'utf8')));console.log(JSON.stringify(run(a,b,c),null,2));
