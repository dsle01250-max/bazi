// P320 V8 Intl model candidate filtering; not a historical almanac.
console.log(JSON.stringify((function run(){
const mod=(x,n)=>(x%n+n)%n,check=(x,m)=>{if(!x)throw Error(m)};
const f=new Intl.DateTimeFormat("en-u-ca-chinese",{timeZone:"Asia/Shanghai",year:"numeric",month:"numeric",day:"numeric"});
function generate(start,end,firstOnly=false){let rows=[];for(let y=start;y<=end;y+=60){for(let t=Date.UTC(y,0,1,4);t<Date.UTC(y+1,2,1,4);t+=86400000){let p=Object.fromEntries(f.formatToParts(new Date(t)).map(x=>[x.type,x.value]));if(+p.relatedYear!==y||(firstOnly&&p.day!=="1"))continue;let J=Math.floor(t/86400000)+2440588;let r={y,date:new Date(t).toISOString().slice(0,10),m:p.month,d:+p.day,J,D:mod(J+49,60),W:mod(J,7),H:mod(J+11,28),T:mod(J+169,420)};check(mod(r.H-r.W-11,7)===0,"W/H redundancy");rows.push(r)}}return rows}
function groups(rows,keys){let map=new Map();for(let r of rows){let k=keys.map(k=>r[k]).join("|");if(!map.has(k))map.set(k,[]);map.get(k).push(r)}return map}
function stat(rows,keys){let m=groups(rows,keys),hist={};for(let a of m.values())hist[a.length]=(hist[a.length]||0)+1;return {groups:m.size,hist}}
let rows=generate(1205,2165),starts=rows.filter(r=>r.d===1);
const anchors=[[1925,"1","1925-01-24"],[1925,"4","1925-04-23"],[1925,"4bis","1925-05-22"],[1925,"5","1925-06-21"],[1985,"1","1985-02-20"],[1985,"4","1985-05-20"],[1985,"5","1985-06-18"]];for(let [y,m,date] of anchors)check(starts.some(r=>r.y===y&&r.m===m&&r.date===date),"HKO prior anchor");
let keys=[["m","d"],["m","d","D"],["m","d","D","W"],["m","d","D","H"],["m","d","D","W","H"]],summary=Object.fromEntries(keys.map(k=>[k.join("+"),stat(rows,k)]));
check(rows.length===6202&&starts.length===210&&summary["m+d+D"].groups===6202,"17 year regression");
let other=[];for(let y of [1204,1206,1207,1210,1213,1218]){let r=generate(y,2165);let n=groups(r,["m","d","D"]).size;check(n===r.length,"other cycle");other.push({y,n,rows:r.length})}
let long=generate(1025,3005,true),g=groups(long,["m","D"]),dup=[...g.values()].filter(a=>a.length>1),w=groups(long,["m","D","W"]),h=groups(long,["m","D","H"]);check(long.length===419&&g.size===371&&dup.length===48&&w.size===419&&h.size===419,"long regression");
return {short:{days:rows.length,months:starts.length,anchors:anchors.length,summary},other,long:{months:long.length,groups:g.size,duplicates:dup.length,withWeekday:w.size,withMansion:h.size,examples:dup.slice(0,3)},fourth:starts.filter(r=>r.m==="4"||r.m==="4bis")};
})(),null,2));
