// GZ188 exact patch used in V8; only source year list and data export changed.
// Run in Node: node this-file.js (from repository, or this file location)
// Archival CLI not separately run. Original frozen source is read from sibling file.
const patches=[["[0,19,313,166,319,95,241,47,287,62,222,77,128,203,351]","[19,250]"],["annual.push({N,Rp,key,method,mid,anchors:","const samples188=[];if(N===250){for(const [name,start,d,obs,phase,expected] of [[\"二井\",2280303,9,[1,16,30],\"set\",21],[\"五井\",2280391,3,[1,16,30],\"set\",21],[\"七井\",2280479,25,[1,16,30],\"rise\",21],[\"十井\",2280568,18,[2,16,30],\"rise\",21],[\"二斗\",2280303,24,[6,18],\"rise\",7],[\"七斗\",2280479,11,[3,15],\"set\",7],[\"九斗\",2280538,7,[8,20],\"set\",7],[\"十斗\",2280568,4,[3,16],\"set\",7]]){let pts=[];for(let i=0;i<obs.length;i++){let jd=start+d+i-1,dd=jd-2188926-.06,t=dd+frac(dd,dd,phase===\"set\");let p=pp.find(p=>p.a<=t&&t<p.b);if(!p){pts.push({jd,t,missing:true});continue}let x=p.x+(p.y-p.x)*(t-p.a)/(p.b-p.a),s=loc(x),r=loc(coord(t));let a=allShelters.filter(u=>u.i===expected).sort((a,b)=>Math.abs(a.x-x)-Math.abs(b.x-x))[0];pts.push({jd,t,obs:obs[i],i:s.i,local:s.local,white:x,kind:p.kind,phase:p.phase,ref:coord(t),refLocal:r.local,refI:r.i,anchor:s.x,expected,expectedAnchor:a.x,expectedRed:a.r,red:red(t),yellow:H(t),redLocal:red(t)-a.r,expectedLocal:x-a.x,refExpected:coord(t)-a.x});}samples188.push({name,pts});}} annual.push({samples188,N,Rp,key,method,mid,anchors:"],["annual:annual.map(({N,Rp,mid,anchors,bounds,events,missing,dups,timeGap,timeOverlap,backward,extra,errors})=>({N,Rp,mid,anchors,bounds,events,missing,dups,timeGap,timeOverlap,backward,extra,errors}))","annual:annual.map(({samples188,N,Rp,mid,anchors,bounds,events,missing,dups,timeGap,timeOverlap,backward,extra,errors})=>({samples188,N,Rp,mid,anchors,bounds,events,missing,dups,timeGap,timeOverlap,backward,extra,errors}))"],["console.log(JSON.stringify(run(R,rr,V,A,W,B),null,2));","return run(R,rr,V,A,W,B);"]];
function execute(src){for(const [a,b] of patches){if(!src.includes(a))throw Error("missing patch "+a);src=src.replace(a,b)}return new Function(src)();}
function summarize(out){let rows=[];for(const [mode,m] of Object.entries(out)){for(const a of m.annual){let hash=0;for(const [z,t] of a.events){hash=(Math.imul(hash,31)+z)|0;hash=(Math.imul(hash,31)+Math.round((t-a.mid)*1e5))|0}let meta={mode,N:a.N,Rp:a.Rp,n:a.events.length,hash,miss:a.missing,extra:a.extra,gap:a.timeGap,overlap:a.timeOverlap,backward:a.backward};if(a.N!==250){rows.push(meta);continue}let pts=a.samples188.flatMap(s=>s.pts);if(pts.some(p=>p.missing))throw Error("missing point");let models={daily:["expectedLocal","i"],continuous:["refExpected","refI"],red:["redLocal",null]};let stats={};for(const [k,[field,host]] of Object.entries(models)){let e=pts.map(p=>p[field]-p.obs);let bins=pts.map(p=>Math.max(0,p.obs-p[field],p[field]-p.obs-1));let widths=a.samples188.map(s=>{let p=s.pts.map(p=>p[field]-p.obs);return 1-(Math.max(...p)-Math.min(...p))});let count=q=>pts.filter(p=>(!host||p[host]===p.expected)&&q(p)).length;let rmse=x=>Math.sqrt(x.reduce((s,v)=>s+v*v,0)/x.length);stats[k]={floor:count(p=>Math.floor(p[field])===p.obs),round:count(p=>Math.round(p[field])===p.obs),host:host?count(()=>true):null,rmse:rmse(e),binDistance:rmse(bins),localGroups:widths.filter(x=>x>0).length,widths,sharedShiftWidth:1-(Math.max(...e)-Math.min(...e)),relativeRMSE:rmse(a.samples188.flatMap(s=>s.pts.map(p=>(p[field]-p.obs)-(s.pts[0][field]-s.pts[0].obs))))};}rows.push({...meta,stats,samples:a.samples188});}}return rows;}



// GZ189: no fitted parameter; factorial changes to original source.
const scenarios=[["B",false,false,false],["K",true,false,false],["L",false,true,false],["M",true,true,false],["Kc",true,false,true],["Mc",true,true,true]];
const obsDays=[22,52,22,51,20,50,19,48,18,47,17,47,16];
const windows=[[22,1],[14,2],[3,2],[14,0],[22,2],[5,1],[11,3],[19,2],[5,0],[17,0],[7,3],[1,3],[21,2]];
function replaceOne(s,a,b){if(s.split(a).length!==2)throw Error("patch not unique: "+a);return s.replace(a,b)}
function variant(src,fixed,precise,cycle){
  src=replaceOne(src,"anchors:ia.map((i,j)=>[i,ats[j]]).filter(([i,t])=>t>=mid-1&&t<mid+Y+1)","anchors:ia.map((i,j)=>[i,ats[j]])");
  if(fixed)src=replaceOne(src,"mid=N*(3652425-cent)/1e4,rWinter=r0+(mod(N*(3652425-cent)+3151075,3652575+cent)-3151075)/1e4","mid=N*3652425/1e4,rWinter=r0+(mod(N*3652425+3151075,3652575"+(cycle?"":"+cent")+")-3151075)/1e4");
  if(precise){
    const hook="const at=i=>{let t=ts0(i),tt=d1(i);";
    const fn=`const lin184=(fn,x)=>{let j=Math.floor(x);return fn(j)+(x-j)*(fn(j+1)-fn(j))};
const solar184=t=>{t=mod(t,Y);let h=Y/2,sgn=t<h?1:-1,x=t%h,ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8,lim=sgn===1?88.909225:93.712025,f=x<=lim?(sgn===1?ps:ns):(sgn===1?ns:ps);return sgn*lin184(f,x<=lim?x:h-x)};
const exactD1=i=>{let t=ts0(i),h=T*12.2/2,q=mod(t+U,T)*12.2,sg=q<h?1:-1,x=q%h,fold=x=>p(Math.min(x,h-x)),j=Math.floor(x),la=sg*lin184(fold,x),delta=sg*(fold(j+1)-fold(j));return t+.082*(solar184(t-mid)-la)/(1.0962375+delta)};
const at=i=>{if(mod(i,4)===0)return exactD1(i);let t=ts0(i),tt=d1(i);`;
    src=replaceOne(src,hook,fn);
  }
  return src;
}
function all(src){let results=[];for(const [scenario,fixed,precise,cycle] of scenarios){const raw=execute(variant(src,fixed,precise,cycle));const rows=summarize(raw);for(const r of rows.filter(r=>r.N===250)){const a=raw[r.mode].annual.find(x=>x.N===250&&x.Rp===r.Rp);
  let lunar=[];for(let j=0;j<13;j++){let i=(j+2)*4;let t=a.anchors.find(x=>x[0]===i)?.[1];if(t===undefined)throw Error("missing anchor "+i);let y=((t+55.06)%60+60)%60,day=obsDays[j],[h,k]=windows[j],lo=day+h/24+k/100,hi=day+h/24+Math.min((k+1)/100,1/24);lunar.push({j:j+1,t,y,lo,hi,ok:y>=lo&&y<hi,distance:Math.max(0,lo-y,y-hi)*1440})}
  const events=a.events.map(([z,t])=>({z,t,jd:2188926+Math.floor(t+.06),h:((t+.06)-Math.floor(t+.06))*24}));
  const coarse=[[2280392,3,7,9],[2280394,4,5,7],[2280396,5,7,9]].map(([jd,modz,lo,hi])=>{const p=events.find(e=>e.jd===jd&&((e.z%12)+12)%12===modz);return {jd,modz,lo,hi,p,date:!!p,hour:!!p&&p.h>=lo&&p.h<hi}});
  results.push({scenario,fixed,precise,cycle,...r,lunar,moonHits:lunar.filter(x=>x.ok).length,coarse,dateHits:coarse.filter(x=>x.date).length,hourHits:coarse.filter(x=>x.hour).length});
}}return results}



// GZ190: cross 3 historical phase-operator candidates on each of two non-朔 channels.
const levels=["old","D1","D2"];
function phaseVariant(src,full,quarter){
  src=variant(src,true,true,false);
  src=replaceOne(src,"for(let [Rp,U,E] of [[20.185,13.1904,26.018786],[20.205,13.0205,26.0388]])","for(let [Rp,U,E] of [[20.205,13.0205,26.0388]])");
  src=replaceOne(src,"const exactD1=i=>","const exactD1=(i,sub=0)=>");
  src=replaceOne(src,"/(1.0962375+delta)};","/(1.0962375+delta-sub)};");
  src=replaceOne(src,"if(mod(i,4)===0)return exactD1(i);let t=ts0(i),tt=d1(i);","if(mod(i,4)===0)return exactD1(i);"+(full==="old"?"":"if(mod(i,4)===2)return exactD1(i,"+(full==="D2"?.082:0)+");")+(quarter==="old"?"":"if(mod(i,2)===1)return exactD1(i,"+(quarter==="D2"?.082:0)+");")+"let t=ts0(i),tt=d1(i);");
  src=replaceOne(src,"segments.push({phase,a,b,d,db,t0,t1,physical,curves,ordinary,night:V[idx(d+U)]/1e4,dusk});","segments.push({phase,a,b,d,db,t0,t1,physical,curves,ordinary,night:V[idx(d+U)]/1e4,dusk,y0,y1,dist,extDiff,integerBase,fullDaily,residual,baseCurve,raw,i,j,m,flag,cycles,covered,coordA:coord(a),coordB:coord(b),coordT0:coord(t0),coordT1:coord(t1),solarA:a-mid+solar(a-mid),solarB:b-mid+solar(b-mid),f0,f1});");
  // Export diagnostics through the existing GZ188 output injection; retain all calculation paths.
  src=replaceOne(src,"annual.push({N,Rp,key,method,mid,anchors:","const audit190=[];if(N===250){for(const [name,jd,expected,dusk0] of [['五井',2280395,21,true],['十井',2280587,21,false]]){let dd=jd-2188926-.06,t=dd+frac(dd,dd,dusk0),p=pp.find(p=>p.a<=t&&t<p.b),s=segments.find(s=>s.phase===p.phase),x=p.x+(p.y-p.x)*(t-p.a)/(p.b-p.a),h=allShelters.filter(u=>u.i===expected).sort((a,b)=>Math.abs(a.x-x)-Math.abs(b.x-x))[0],next=allShelters[allShelters.indexOf(h)+1];let l=0;while(l<s.physical.length-2&&s.physical[l+1]<=t)l++;let z=(t-s.physical[l])/(s.physical[l+1]-s.physical[l]),count=l+z,rawSum=(sum(s.fullDaily.slice(0,l))+z*s.fullDaily[l])/1e4,dc=count*s.extDiff,res=s.residual[l]+z*(s.residual[l+1]-s.residual[l]),start=s.coordA-h.x,shift=s.y0-s.coordA,local=x-h.x,continuous=coord(t)-h.x;let roots=[];for(const threshold of [h.x+31,next.x]){const p0=pp.find(q=>q.x<=threshold&&threshold<q.y);roots.push(p0?p0.a+(threshold-p0.x)/(p0.y-p0.x)*(p0.b-p0.a):null)}audit190.push({name,jd,t,local,continuous,ghost:x-next.x,hostWidth:next.x-h.x,redWidth:next.r-h.r,hostStart:h.x,hostRed:h.r,count,rawSum,dc,res,start,shift,closure:local-(start+shift+rawSum+dc+res),roots,backMinutes:roots.map(u=>u===null?null:(t-u)*1440),phase:p.phase,kind:p.kind,segment:s});}}annual.push({audit190,N,Rp,key,method,mid,anchors:");
  // Avoid GZ188's exact annual.push marker conflict by using a marker that its injection still matches.
  src=src.replace("annual.push({audit190,N,Rp,key,method,mid,anchors:","annual.push({N,Rp,key,method,mid,anchors:");
  src=replaceOne(src,"migration,paddedMissing,truth:ev.truthN","audit190,migration,paddedMissing,truth:ev.truthN");
  // export audit in the final map, but preserve expected marker until GZ188 patches have run
  return src;
}
function execute190(src){
  for(const [a,b] of patches){if(!src.includes(a))throw Error("missing patch "+a);src=src.replace(a,b)}
  src=replaceOne(src,"annual:annual.map(({samples188,N,Rp,mid,anchors,bounds,events,missing,dups,timeGap,timeOverlap,backward,extra,errors})=>({samples188,N,Rp,mid,anchors,bounds,events,missing,dups,timeGap,timeOverlap,backward,extra,errors}))","annual:annual.map(({audit190,samples188,N,Rp,mid,anchors,bounds,events,missing,dups,timeGap,timeOverlap,backward,extra,errors})=>({audit190,samples188,N,Rp,mid,anchors,bounds,events,missing,dups,timeGap,timeOverlap,backward,extra,errors}))");
  return new Function(src)();
}
function all190(src){let out=[];for(const full of levels)for(const quarter of levels){let a=execute190(phaseVariant(src,full,quarter)),rows=summarize(a);for(const r of rows.filter(r=>r.N===250)){let q=a[r.mode].annual.find(x=>x.N===250),anchors=q.anchors.filter(([i,t])=>i>=8&&i<=60);
  let moon=anchors.filter(([i,t])=>i%4===0&&i<=56).map(([i,t],j)=>{let y=((t+55.06)%60+60)%60,d=obsDays[j],[h,k]=windows[j];return y>=d+h/24+k/100&&y<d+h/24+Math.min((k+1)/100,1/24)});
  let e=q.events.map(([z,t])=>({z,t,jd:2188926+Math.floor(t+.06),h:((t+.06)-Math.floor(t+.06))*24})),coarse=[[2280392,3,7,9],[2280394,4,5,7],[2280396,5,7,9]].map(([jd,z,lo,hi])=>{let p=e.find(x=>x.jd===jd&&((x.z%12)+12)%12===z);return {jd,z,p:p??null,hit:!!p&&p.h>=lo&&p.h<hi}});
  out.push({full,quarter,...r,anchors,moonHits:moon.filter(Boolean).length,coarse,audit190:q.audit190});}}return out}

const fs=require('fs'),p=require('path');const src=fs.readFileSync(p.join(__dirname,'GZ177_连续差分日率原JS_chatgpt.js'),'utf8');console.log(JSON.stringify(all190(src),null,2));
