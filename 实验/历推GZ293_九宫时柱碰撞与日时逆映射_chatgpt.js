// GZ293: candidate rotating-board model, not a facsimile of all historical charts.
const S=["戊","己","庚","辛","壬","癸","丁","丙","乙"],H="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",R=[1,8,3,4,9,2,7,6],w=n=>((n-1)%9+9)%9+1;
function state(k,e,h,host=2){
 const p=n=>n===5?host:n,x=Math.floor(h/10),r=h%10,earth=S.map((v,i)=>[v,w(k+e*i)]),loc=v=>earth.find(z=>z[0]===v)[1],o=loc(S[x]),t=loc(r?H[r]:S[x]),d=w(o+e*r);
 const shift=(a,b)=>(R.indexOf(p(b))-R.indexOf(p(a))+8)%8,ss=shift(o,t),sd=shift(o,d),rot=(a,q)=>R[(R.indexOf(p(a))+q)%8];
 return {k,e,h,x,r,o,t,d,earth,star:Array.from({length:9},(_,i)=>rot(i+1,ss)),door:R.map(a=>rot(a,sd)),heaven:earth.map(([v,a])=>[v,rot(a,ss)]),god:R.map((_,i)=>R[(R.indexOf(p(t))+e*i+8)%8]),pt:p(t),pd:p(d)};
}
const all=host=>[1,-1].flatMap(e=>Array.from({length:9},(_,i)=>Array.from({length:60},(_,h)=>state(i+1,e,h,host))).flat());
const raw=a=>[a.earth,a.o,a.t,a.d,a.star,a.door,a.heaven,a.god],project=a=>[a.earth,a.o,a.pt,a.pd,a.star,a.door,a.heaven,a.god],visible=a=>[a.earth,a.star,a.door,a.heaven,a.god];
function count(rows,fn){const m=new Map();for(const a of rows){const k=JSON.stringify(fn(a));if(!m.has(k))m.set(k,[]);m.get(k).push(a)}const hist={};for(const a of m.values())hist[a.length]=(hist[a.length]||0)+1;return {keys:m.size,hist,examples:[...m.values()].filter(v=>v.length>1).slice(0,3).map(v=>v.map(a=>[a.e,a.k,a.h,a.o,a.t,a.d]))}}
const rows=all(2),anchor=[1,2,3,4,5,6].filter((v,i)=>state(1,1,i*10).o===v).length+[9,8,7,6,5,4].filter((v,i)=>state(9,-1,i*10).o===v).length;
const source=rows.filter(a=>a.e===1&&a.k===1&&a.h<3).map(a=>({h:a.h,o:a.o,t:a.t,d:a.d,yi:a.heaven.find(v=>v[0]==="乙")[1],bing:a.heaven.find(v=>v[0]==="丙")[1],ding:a.heaven.find(v=>v[0]==="丁")[1],rest:a.door[0],birth:a.door[1]}));
const table=[6,5,4,3,2,1,0,9,8,7],times=[];for(let d=0;d<60;d++)for(let b=0;b<12;b++){let h=(12*d+b)%60;times.push({d,b,h,ds:d%10,db:d%12,p:d%2,stemFlag:h%10===(d%10+6)%10,tableFlag:b===table[d%10]})}
function tstats(f){let m=new Map();for(const r of times){let k=JSON.stringify(f(r));if(!m.has(k))m.set(k,[]);m.get(k).push(r)}let sizes={},ambiguousStem=0,ambiguousTable=0;for(const a of m.values()){sizes[a.length]=(sizes[a.length]||0)+1;if(new Set(a.map(r=>r.stemFlag)).size>1)ambiguousStem++;if(new Set(a.map(r=>r.tableFlag)).size>1)ambiguousTable++}return{keys:m.size,preimages:sizes,ambiguousStem,ambiguousTable}}
const dates=[[1596,2,6,1,3,2,"立春"],[1596,2,21,4,2,3,"雨水"],[1596,3,7,6,3,4,"惊蛰"]];
const duplicate=[];for(const [y,m,d,b,n,k,term] of dates){const first=new Date(Date.UTC(y,m-1,d)),second=new Date(+first+15*864e5),D=(Math.round(+first/864e5)+2440588+49)%60,E=(D+15)%60;for(let i=0;i<n;i++){const a=times[12*D+b+i],c=times[12*E+b+i];duplicate.push({term,k,first:first.toISOString().slice(0,10),second:second.toISOString().slice(0,10),d1:H[D%10]+B[D%12],d2:H[E%10]+B[E%12],h1:a.h,h2:c.h,hour:H[a.h%10]+B[a.h%12],equalRaw:JSON.stringify(raw(state(k,1,a.h)))===JSON.stringify(raw(state(k,1,c.h))),table1:a.tableFlag,table2:c.tableFlag,stem1:a.stemFlag,stem2:c.stemFlag})}}
const result={anchorMatches:anchor,source,host2:{raw:count(rows,raw),projected:count(rows,project),visible:count(rows,visible),rawWithJia:count(rows,a=>[raw(a),a.r===0]),projectWithStem:count(rows,a=>[project(a),a.r]),visibleWithStem:count(rows,a=>[visible(a),a.r])},host8:{raw:count(all(8),raw),projected:count(all(8),project),visible:count(all(8),visible)},duplicate,fiveRat:{hour:tstats(r=>r.h),hourParity:tstats(r=>[r.h,r.p]),hourDayStem:tstats(r=>[r.h,r.ds]),hourDayBranch:tstats(r=>[r.h,r.db]),stemCount:times.filter(r=>r.stemFlag).length,tableCount:times.filter(r=>r.tableFlag).length,disagree:times.filter(r=>r.stemFlag!==r.tableFlag).map(r=>[r.d,r.b,r.h])}};

console.log(JSON.stringify(result,null,2));
