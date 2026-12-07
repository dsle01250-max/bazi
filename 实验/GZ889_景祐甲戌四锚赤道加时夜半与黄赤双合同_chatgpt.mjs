import fs from 'node:fs';
const paths=[
  "原始证据/GZ830_崇天历原生日躔复算与庆历甲申过宫逆推实际输出_chatgpt.json",
  "原始证据/GZ888_崇天距子距中与昏晓双逆太阳地址及壁宿异文实际输出_chatgpt.json"
];
function run(old,inv){
 const P=old.constants.P,F=+old.constants.F,Y=old.constants.Y,N=97556350n,mod=(x,n)=>(x%n+n)%n,wrap=x=>mod(x+P/2,P)-P/2,checks=[],ok=(x,s)=>{if(!x)throw Error(s);checks.push(s)};
 const starts=old.rw.map((_,i)=>old.rw.slice(0,i).reduce((s,x)=>s+x,0)),rd=mod(starts[3]+7-Number(N*12502n%386806502n)/1059000,P),phase=Number(N*3867940n%635400n)/F,q=P/4;
 const tr=r=>{let x=mod(r-rd,P),k=Math.floor(x/q),t=x%q,z=Math.min(t,q-t);return x+(k%2===0?-1:1)*z*(125-z)/1200};
 const inverse=y=>{y=mod(y,P);let lo=0,hi=P;for(let j=0;j<55;j++){let mid=(lo+hi)/2,x=tr(mod(rd+mid,P));if(x<y)lo=mid;else hi=mid}return mod(rd+(lo+hi)/2,P)};
 const source=[["斗",6.26],["奎",2.5],["井",9.13],["軫",6.01]];
 const rows=source.map(([s,v],j)=>{const i=j*6,k=old.ns.indexOf(s),frac=mod(phase+i*Y/24,1),term=mod(rd+i*Y/24,P),before=mod(term-frac,P),after=mod(term+1-frac,P),naiveRed=mod(starts[k]+v,P),fromYellow=inverse(tr(starts[k])+v),fromYellowAfter=mod(fromYellow+1-frac,P),a=inv.native[i];return {i,term:a.term,source:[s,v],frac,redTerm:term,redBefore:before,redAfter:after,naiveRed,fromYellow,fromYellowAfter,invDawn:a.solarFromDawn,invDusk:a.solarFromDusk,invHuangDusk:a.solarFromSongDusk,errDawn:wrap(a.solarFromDawn-after),errDusk:wrap(a.solarFromDusk-after),errHuang:wrap(a.solarFromSongDusk-after),errYellowTerm:wrap(fromYellow-term),errNaiveTerm:wrap(naiveRed-term),errYellowDawn:wrap(a.solarFromDawn-fromYellowAfter),errYellowDusk:wrap(a.solarFromDusk-fromYellowAfter),shift:1-frac,beforeToAfter:wrap(after-before)}});
 const rms=k=>Math.sqrt(rows.reduce((a,x)=>a+x[k]**2,0)/4);
 const sum={rd,phase,frac:mod(phase,1),rms:Object.fromEntries(["errDawn","errDusk","errHuang","errYellowTerm","errNaiveTerm","errYellowDawn","errYellowDusk"].map(k=>[k,rms(k)])),winter:rows[0]};
 ok(rows.length===4,"four anchors");ok(Math.abs(rd-7.120024546)<.1,"winter epoch red anchor range");ok(rows.every(x=>Math.abs(x.beforeToAfter-1)<1e-8),"native mean red day increment one");ok(rows.every(x=>Math.abs(wrap(x.invDusk-x.invDawn-(inv.native[x.i].nativeRes)))<1e-7),"reuse inverse closure");ok(rows.every(x=>x.shift>0&&x.shift<=1),"following midnight shift");ok(Math.abs(rows[0].errDusk-rows[0].errHuang-4)<1e-8,"winter four-degree variant");ok(rows.every(x=>Math.abs(wrap(tr(x.fromYellow)-(tr(starts[old.ns.indexOf(x.source[0])])+x.source[1])))<1e-8),"conditional yellow inversion closes");
 return {scope:"1034-labelled nominal winter-start cycle; native mean red formula; continuous yellow model only; no absolute civil dates",rows,sum,checks};
}
console.log(JSON.stringify(run(...paths.map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
