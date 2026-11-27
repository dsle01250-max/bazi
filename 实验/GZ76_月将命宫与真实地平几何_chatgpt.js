// GZ76: geometry, discrete formula variants, and fixed-offset sensitivity.
// Primary sources: Sanming tonghui 2, Liuren zhinan 1, Xingxue dacheng 6.
// Ideal geometric horizon, no refraction, solar center; apparent solar time.
const mod=(x,n)=>(x%n+n)%n,wrap=x=>mod(x+180,360)-180;
const rad=Math.PI/180,sin=x=>Math.sin(x*rad),cos=x=>Math.cos(x*rad),tan=x=>Math.tan(x*rad),atan2=(y,x)=>Math.atan2(y,x)/rad,asin=x=>Math.asin(x)/rad,acos=x=>Math.acos(x)/rad;
const B=[..."子丑寅卯辰巳午未申酉戌亥"],bin=x=>mod(10-Math.floor(mod(x,360)/30),12);
function geom(l,phi,h,eps=23.44){
 const ra=atan2(sin(l)*cos(eps),cos(l)),dec=asin(sin(l)*sin(eps)),H=30*(h-6),theta=ra+H;
 const A=cos(phi)*cos(theta),D=cos(phi)*sin(theta)*cos(eps)+sin(phi)*sin(eps);
 let asc=mod(atan2(-A,D),360);
 const east=x=>-sin(theta)*cos(x)+cos(theta)*cos(eps)*sin(x);
 if(east(asc)<0)asc=mod(asc+180,360);
 const horizon=A*cos(asc)+D*sin(asc),Hr=-acos(-tan(phi)*tan(dec)),rise=6+Hr/30;
 return {asc,horizon,dec,rise,H,Hr,east:east(asc)}
}
const stats=a=>({n:a.length,mae:a.reduce((s,x)=>s+Math.abs(x),0)/a.length,max:Math.max(...a.map(Math.abs))});
const sample=(phi,offset=0,eps=23.44)=>{
 let rows=[];
 for(let i=0;i<360;i++)for(let h=0;h<12;h++){
  let l=i+.5,g=geom(l,phi,h,eps),m=Math.floor(mod(l-315,360)/30),S=bin(l-offset);
  let asc=bin(g.asc-offset),C=mod(S+3-h,12),A=mod(14-m-h,12),D=mod(15-m-h,12),rbin=Math.floor(mod(g.rise+.5,12)),Cr=mod(S+rbin-h,12);
  const fixed=mod(l+g.H+90,360),riseCorrected=mod(l+g.H-g.Hr,360);
  rows.push({same:C===asc,a:A===asc,b:D===asc,r:Cr===asc,ab:A===C,bb:D===C,err:wrap(fixed-g.asc),errRise:wrap(riseCorrected-g.asc),horizon:g.horizon})
 }
 const ct=k=>rows.filter(r=>r[k]).length;
 return {phi,offset,eps,n:rows.length,fixed:ct("same"),baziA:ct("a"),baziB:ct("b"),riseBin:ct("r"),AvFixed:ct("ab"),BvFixed:ct("bb"),fixedErr:stats(rows.map(x=>x.err)),riseErr:stats(rows.map(x=>x.errRise)),horizonMax:Math.max(...rows.map(x=>Math.abs(x.horizon)))}
};
const seasons=[0,90,180,270].flatMap(l=>[0,20,40,55].map(phi=>{
 const g=geom(l,phi,3),atRise=geom(l,phi,g.rise),hbin=Math.floor(mod(g.rise+.5,12));
 return {l,phi,riseHours:g.rise*2,branch:B[hbin],ascAt6:g.asc,errAt6:wrap(g.asc-l),riseResidual:wrap(atRise.asc-l),riseBinMatch:bin(atRise.asc)===bin(l)}
}));
const models=[0,20,40,55].flatMap(phi=>[0,24].map(o=>sample(phi,o)));
const ideal=sample(0,0,0);
const offsetBridge=[-30,-15,0,15,24,30].map(o=>{let s=sample(0,o);return {offset:o,A:s.AvFixed,B:s.BvFixed,n:s.n}});
const out={models,ideal,seasons,offsetBridge,textExample:{m:2,h:10,A:B[mod(14-2-10,12)],B:B[mod(15-2-10,12)]}};
if(offsetBridge.find(x=>x.offset===-15).A!==4320||offsetBridge.find(x=>x.offset===15).B!==4320||ideal.fixed!==4320||models.some(x=>x.horizonMax>1e-10)||seasons.some(x=>Math.abs(x.riseResidual)>1e-8)||out.textExample.B!=="卯")throw Error("GZ76 regression");
console.log(JSON.stringify(out,null,2));