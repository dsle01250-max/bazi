function audit(){
const cases=[["夕","立秋",135,"gate"],["夕","霜降",210,"gate"],["夕","白露",165,"no"],["夕","立冬",225,"yes"],["晨","启蛰",345,"gate"],["晨","立夏",45,"gate"],["晨","雨水",330,"no"],["晨","小满",60,"yes"]];
const rad=Math.PI/180,C=365.24477611940296;
function Q(l,p,s){let x=l*rad,e=23.7*rad,a=Math.atan2(Math.sin(x)*Math.cos(e),Math.cos(x))/rad,d=Math.asin(Math.sin(e)*Math.sin(x)),H=Math.acos(-Math.tan(p*rad)*Math.tan(d))/rad;return a+s*H}
const wrap=v=>((v+180)%360+360)%360-180;
const rows=cases.flatMap(([side,gas,l,mode])=>[17,24,40,47].map(gap=>{let s=side==="夕"?1:-1;let angle=Math.abs(wrap(Q(l+7.5+s*17*360/C,34.3,s)-Q(l+7.5,34.3,s)));return{side,gas,gap,mode,angle,india:angle>14,linde0:mode==="yes",linde1:mode==="yes"||mode==="gate"&&gap>18&&gap<36,zhang0:false,zhang1:gap>18&&gap<46}}));
const states=rows.flatMap(r=>Array.from({length:16},(_,mask)=>({...r,mask,linde:mask?r.linde1:r.linde0,zhang:mask?r.zhang1:r.zhang0})));
const flips={linde:states.filter(r=>r.linde!==r.linde0).length,zhang:states.filter(r=>r.zhang!==r.zhang0).length,india:0};
const checks={states:states.length===512,pairs:rows.length*15===480,lindeFlips:flips.linde===60,zhangFlips:flips.zhang===240,strictWindow:rows.filter(r=>r.gap===40).every(r=>r.zhang1&&r.linde1===r.linde0),nonGate:rows.filter(r=>r.mode!=="gate").every(r=>r.linde0===r.linde1),gateLowAngle:rows.filter(r=>r.mode==="gate").every(r=>r.angle<14),indiaInvariant:rows.every(r=>states.filter(t=>t.side===r.side&&t.gas===r.gas&&t.gap===r.gap).every(t=>t.india===r.india&&t.angle===r.angle)),finite:rows.every(r=>Number.isFinite(r.angle)),controlNormal:rows.filter(r=>r.mode==="yes").every(r=>r.india&&r.linde0)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"synthetic operator truth table; same-side candidate companion status mask, not physically realizable simultaneous ephemeris; modern nominal seasonal midpoint proxy not historical gas dating; strict interior boundaries; Zhang local quoted rule only, Linde default eligible event, Indian direct fast Mercury threshold; not observed visibility",C,rows,states,paired:480,flips,checks};
}
console.log(JSON.stringify(audit(),null,2));
