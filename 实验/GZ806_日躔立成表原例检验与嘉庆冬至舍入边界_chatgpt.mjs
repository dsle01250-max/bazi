import fs from "node:fs";
function experiment(old){
 const checks=[],ck=(n,v)=>{if(!v)throw Error(n);checks.push(n)},R=Math.PI/180,mod=(a,m)=>(a%m+m)%m,signround=x=>Math.sign(x)*Math.round(Math.abs(x)),micro=x=>Math.round(x*60)/60,c=old.c;
 const w=c.sunRate,p0=c.perigee0*3600,rate=10/60+20/3600+57/216000,inc365=62+57/60+24/3600+43/216000,inc366=63+7/60+45/3600+40/216000;
 const C=m=>{let a=m*R;return (2*Math.atan2(c.offset/c.A*Math.sin(a),1-c.offset/c.A*Math.cos(a))/R+mod(Math.atan2(Math.sin(a)/(c.B/c.A),Math.cos(a))/R-m+180,360)-180)*3600};
 const ra=l=>mod(Math.atan2(Math.cos(c.eps*R)*Math.sin(l*R),Math.cos(l*R))/R,360),dec=l=>Math.abs(Math.asin(Math.sin(c.eps*R)*Math.sin(l*R))/R)*3600,asc=l=>(mod(l-ra(l)+180,360)-180)*240;
 const years=[];let root=micro((1-mod(c.qi,1))*w),P=p0,Pround=p0;
 for(let n=0;n<=74;n++){
  let acc=n*c.year+c.qi,day=Math.floor(acc)-Math.floor(c.qi),next=Math.floor((n+1)*c.year+c.qi)-Math.floor(acc);
  years.push({n,day,next,root,rootDirect:(1-mod(acc,1))*w,P,Pround,yearP:p0+n*c.perigeeYear,dailyP:p0+day*rate,j:mod(Math.floor(acc)+1,60)});
  root=micro(mod(root+next*w,1296000));let d=next===365?inc365:inc366;P+=d;Pround=micro(Pround+d);
 }
 const yr=years[13],target=years[74],observed={root:43*60+2/60,P:8*3600+21*60+11+19/60,j:41};
 ck("Qianlong year root and next-day stem match source",yr.root===observed.root&&yr.j===observed.j);
 ck("Qianlong perigee variants within one arcsecond, preserve residual",["P","Pround","yearP","dailyP"].every(k=>Math.abs(yr[k]-observed.P)<1));
 ck("Jiaqing root recurrence matches direct within micro",Math.abs(target.root-old.yearRoot)<1/60);
 const interp=(a,b,f)=>a+signround((b-a)*f);
 const eq0=Math.round(C(65+10/60)),eq1=Math.round(C(65+20/60)),eqInterp=interp(eq0,eq1,.2);
 ck("source equation-of-center two entries difference and interpolation",eq0===6383&&eq1-eq0===8&&eqInterp===6385);
 const ra0=Math.round(ra(5)*3600),ra1=Math.round(ra(6)*3600),raI=interp(ra0,ra1,.4);
 ck("source right ascension interpolation agrees",ra0===16516&&ra1===19822&&raI===17838);
 const d0=Math.round(dec(231+10/60)),d1=Math.round(dec(231+20/60)),dI=interp(d0,d1,.5);
 ck("source declination interpolation agrees",d0===65102&&d1===65259&&dI===65181);
 const d92={sun:micro(w*92),per:micro(rate*92)},a38=Math.round(asc(38)),e355=Math.round(-C(355)/15);
 ck("source 92-day mean motion and two time correction examples",Math.abs(d92.sun-(90*3600+40*60+46+17/60))<.017&&Math.abs(d92.per-(15+52/60))<.017&&a38===570&&e355===41);
 const grid=Array.from({length:2161},(_,i)=>C(i/6)),rounded=grid.map(signround);
 const tab=m=>{let a=mod(m,360)*6,i=Math.floor(a),f=a-i;return interp(rounded[i],rounded[i+1],f)};
 let max=0,where=0;for(let i=0;i<216000;i++){let m=i/600,e=Math.abs(tab(m)-C(m));if(e>max){max=e;where=m}}
 ck("generated 10 arcminute table error scan below 1.1 arcsec",max<1.1);
 const rows=old.rows.map(r=>{
  let candidates=[];
  for(const k of ["P","Pround","yearP","dailyP"]){
   for(const roundL of ["micro","second","none"]){
    const rounding=roundL==="micro"?micro:roundL==="second"?signround:x=>x;
    function pos(t){let L=rounding(target.root+(t-1)*w),P=rounding(target[k]+(t-1)*rate),M=(L-P)/3600,Ctab=tab(M);return {L,P,M,Ctab,real:L+Ctab}}
    const x=pos(r.x.t),y=pos(r.y.t),t=r.x.t+(r.goal*3600-x.real)/(y.real-x.real),as=signround(asc(r.goal+270)),eq=signround(-x.Ctab/15),use=Math.round(t*86400+as+eq);
    candidates.push({k,roundL,x,y,as,eq,use,delta:use-r.use.total});
   }
  }
  const min=Math.min(...candidates.map(x=>x.use)),max=Math.max(...candidates.map(x=>x.use));
  return {name:r.name,baseline:r.use.total,min,max,candidates};
 });
 ck("all generated table scenarios preserve historic day-hour labels",rows.every((r,i)=>r.candidates.every(x=>Math.floor(x.use/86400)===old.rows[i].use.d&&mod(Math.floor((mod(x.use,86400)+3600)/7200),12)===old.rows[i].use.h)));
 const winter=rows[0],crossing=32400-winter.max,perturb=[];
 for(let dx=-1;dx<=1;dx++)for(let dy=-1;dy<=1;dy++)for(let dt=-1;dt<=1;dt++){let v=winter.candidates[0],t=(0-(v.x.real+dx))/(v.y.real+dy-v.x.real-dx);perturb.push({dx,dy,dt,use:Math.round(t*86400+v.as+v.eq+dt)})}
 ck("explicit one-arcsecond bracket perturbations do not reach Si",perturb.every(r=>r.use<32400));
 return {scope:"Received vol7 textual worked examples, not direct visual inspection of printed tables. Generated grid is derived from frozen GZ805 formula, not a transcription of original table entries. Numerical scenarios only, not a bound on all historical calendar uncertainty. Pround annually rounds, P retains cumulative printed annual increments; all source residuals retained. Modern study Lu Dalong 2003 independently discusses theory, not independent observations. No actual Jiaqing calendar minute acquired.",checks,years,observed,sourceChecks:{eq0,eq1,eqInterp,ra0,ra1,raI,d0,d1,dI,d92,a38,e355},gridScan:{n:216000,max,where},rows,perturb,crossing};
}
const a=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ805_历象考成后编癸卯元日躔与嘉庆三气用时复装实际输出_chatgpt.json","utf8"));
console.log(JSON.stringify(experiment(a),null,2));
