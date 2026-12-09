function experiment(){
 const mod=x=>(x%12+12)%12, S=(M,B,Y,g=0)=>mod(M-Y+B+g), T=(s,m,b,e=0,l=0)=>mod(s-m+b-e+l);
 const checks=[];function check(n,v){if(!v)throw Error(n);checks.push(n)}
 const a=Array.from({length:12},(_,i)=>S(1,11,mod(11+i))),z=[1,0,11,10,9,8,7,6,5,4,3,2];check("大成亥生丑命十二年",a.every((v,i)=>v===z[i]));
 const s=S(2,0,4),months=Array.from({length:12},(_,i)=>T(s,mod(4+i),4));check("集成甲子寅命壬辰小限",s===10);check("集成五月起十二月",months.every((v,i)=>v===mod(10-i)));
 const s2=S(6,6,10),m2=[2,3,4].map(m=>T(s2,m,2));check("大成午生戌年三四五月",s2===2&&m2.join()==="2,1,0");
 let n=0,diff=0,before=0,after=0;for(let bm=0;bm<12;bm++)for(let m=0;m<12;m++)for(const g of m===bm?[0,1]:[Number(m<bm)]){n++;before+=g;after+=1-g;diff+=Number(T(S(1,11,0,g),m,bm)!==T(S(1,11,0),m,bm))}check("生日分裂状态",n===156&&before===78&&after===78&&diff===78);
 const offsets=[];for(let g=0;g<2;g++)for(let l=0;l<12;l++){const v=S(1,11,0,g);offsets.push([v,T(v,2,4,0,l)])}
 const joint=new Set(offsets.map(x=>x.join())),single=new Set(offsets.map(x=>x[1]));check("月限单输出混淆生日与月锚",joint.size===24&&single.size===12);
 let leap=[];for(let l=1;l<=12;l++){let labels=Array.from({length:12},(_,i)=>i);labels.splice(l,0,l-1);let rows=labels.map((m,i)=>({m,ordinal:i,label:T(10,m,0),ordinalResult:T(10,i,0)}));leap.push({afterMonth:l,distinct:rows.filter(x=>x.label!==x.ordinalResult).length})}check("闰月两种计数逐月差",leap.every((x,i)=>x.distinct===12-i));check("闰月差累计",leap.reduce((x,y)=>x+y.distinct,0)===78);
 let gates=[];for(let g=0;g<2;g++)for(let e=0;e<2;e++){let s=S(1,11,0,g);gates.push({g,e,s,t:T(s,2,4,e)})}check("生日与闰序相抵消",gates[0].t===gates[3].t&&new Set(gates.map(x=>x.t)).size===3&&new Set(gates.map(x=>[x.s,x.t].join())).size===4);
 const transitions={month:mod(-1),birthday:mod(-1),both:mod(-2),civilYearBeforeBirthday:0};check("同刻二门控非单步",transitions.both!==transitions.month);check("十二月及一次生日净一宫",mod(-12-1)===11);
 return {scope:"Formal month-label/birthday states, not real calendar samples. g=1 before birthday conditional on current civil-year label; e=1 extra ordinal step after leap insertion; l unknown lunar-anchor offset. Month labels zero-based. No assumption about actual leap birthday or lunar anchor.",a,z,s,months,s2,m2,birthday:{n,before,after,diff},anchor:{joint:joint.size,single:single.size,offsets},leap,gates,transitions,checks};
}
console.log(JSON.stringify(experiment(),null,2));
