const r=Math.PI/180,e=23.4392911;
const mod=(x,m)=>((x%m)+m)%m;
const oa=(l,p)=>{let x=l*r;return mod((Math.atan2(Math.sin(x)*Math.cos(e*r),Math.cos(x))-Math.asin(Math.tan(p*r)*Math.tan(Math.asin(Math.sin(e*r)*Math.sin(x)))))/r,360)};
const asc=(o,p)=>{let t=(o-90)*r;return mod(Math.atan2(Math.cos(t),-Math.sin(t)*Math.cos(e*r)-Math.tan(p*r)*Math.sin(e*r))/r,360)};
const table=[273,306,329,321,305,300,313,328,321,289,261,254],t0=[293,317,325,305,283,277,293,317,325,305,283,277];
const sum=x=>x.reduce((a,b)=>a+b,0);
const variants=[];
for(let d of [112500,31*3600+15*60+47])for(let n of [58327,16*3600+12*60+27]){
 let x=306*n/d;variants.push({d,n,x,rounded:Math.round(x),asc:30*(2370-x-1896)/321,roundedAsc:30*(2370-Math.round(x)-1896)/321});
}
let phase=[];
for(let p of [0,11])for(let shift of [0,20,23,24]){
 let t=p===0?t0:table;
 let v=t.map((x,i)=>mod(oa(30*(i+1)+shift,p)-oa(30*i+shift,p),360)*10);
 let errs=t.map((x,i)=>x-v[i]);phase.push({p,shift,mae:sum(errs.map(Math.abs))/12,max:Math.max(...errs.map(Math.abs))});
}
let p0=60-30*58327/112500, a=[];
for(let shift of [0,20,23,24])a.push({shift,asc:mod(asc(oa(p0+shift,11)+237,11)-shift,360)});
let aries=table.map((_,i)=>sum(table.slice(0,i+1)));
let rows=[];
for(let p of [0,11,20,40,55]){
 let vals=[],sol=100/Math.PI*Math.asin(Math.tan(p*r)*Math.tan(e*r));
 for(let i=0;i<360;i++){let l=i+.5,dec=Math.asin(Math.sin(e*r)*Math.sin(l*r))/r;
 let exactDay=50+100/Math.PI*Math.asin(Math.tan(p*r)*Math.tan(dec*r));
 let lin=50+sol*dec/e, src=50+sol*dec*(365.2575/360)/23.9;
 vals.push([Math.abs(lin-exactDay)*14.4,Math.abs(src-exactDay)*14.4]);}
 rows.push({p,sol,mae:[0,1].map(k=>sum(vals.map(v=>v[k]))/360),max:[0,1].map(k=>Math.max(...vals.map(v=>v[k])))});
}
let grid=[];
for(let p of [0,11,20,40,55]){
 let v=[];for(let i=0;i<12;i++){let a=oa(i*30,p),w=mod(oa((i+1)*30,p)-a,360);
 for(let k=1;k<100;k++){let f=k/100;let trueA=asc(a+w*f,p);v.push(Math.abs(mod(trueA-(i*30+30*f)+180,360)-180))}}
 grid.push({p,n:v.length,mae:sum(v)/v.length,max:Math.max(...v)});
}
let surya=[];
for(let eps of [24,e]){let ra=l=>Math.atan2(Math.sin(l*r)*Math.cos(eps*r),Math.cos(l*r))/r;
 let v=[0,30,60].map(l=>(ra(l+30)-ra(l))*60);surya.push({eps,v,errors:v.map((x,i)=>x-[1670,1795,1935][i])});}
if(sum(table)!==3600||sum(t0)!==3600||sum(table.slice(2,8))!==1896||variants.some(x=>x.rounded!==159))throw Error("source closure");
console.log(JSON.stringify({variants,phase,p0,a,aries,rows,grid,surya},null,2));
