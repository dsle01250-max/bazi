import {readFileSync} from 'node:fs';
function run(a,b,c,d,e){
const mod=(x,n)=>(x%n+n)%n,wrap=x=>mod(x+180,360)-180,r=Math.PI/180,eps=(23+51/60+20/3600)*r,phi=(30+22/60)*r,h=7+1/12;
function geometry(sun,latitude=phi,hour=h){
const l=sun*r,ra=mod(Math.atan2(Math.sin(l)*Math.cos(eps),Math.cos(l))/r,360),ad=Math.asin(Math.tan(latitude)*Math.tan(Math.asin(Math.sin(eps)*Math.sin(l))))/r,day=180+2*ad,theta=ra-day/2+hour*day/12;
const asc=mod(Math.atan2(Math.cos(theta*r),-Math.sin(theta*r)*Math.cos(eps)-Math.tan(latitude)*Math.sin(eps))/r,360),mc=mod(Math.atan2(Math.sin(theta*r)/Math.cos(eps),Math.cos(theta*r))/r,360);
return {ra,ad,day,seasonal:day/12,theta,asc,mc,afterNoonMinutes:(hour-6)*day/12*4};
}
const obs=Object.fromEntries(a.rows.map(([id,s,deg,m])=>[id,30*s+deg+m/60]));obs["交点"]=a.node.sign*30+a.node.degree+a.node.minute/60;
const ht=Object.fromEntries(b.lon.map(x=>[x.id,x.ht/60]));
const state=c.scenarios.find(x=>x.tag==="native_off"&&x.track==="ht");
const generated={"日":state.positions.sun,"月":state.positions.moon,"交点":state.moon.node,...Object.fromEntries(d.check497.map(x=>[x.id,x.pred])),"水":e.regression497.find(x=>x.model==="moving").lon};
function roles(pos,quantized){
const z=mod(quantized?Math.round(pos*60)/60:pos,360),s=Math.floor(z/30),v=(z-s*30)*60,parse=t=>t.split(" ").map(x=>[x[0],+x.slice(1)]),bound=(t,policy)=>{let n=policy==="floorOrdinal"?Math.floor((v+1e-8)/60)*60:v;let acc=0;for(const [k,w] of t){acc+=w*60;if(policy==="floorOrdinal"?n<=acc:n<acc)return k}return null};
return {h:a.dom[s],p:a.A1[s]?bound(parse(a.A1[s]),"halfOpen"):null,e:bound(a.egypt[s],"floorOrdinal"),t:a.trip[s%4].join(""),ex:a.ex[s],fall:a.ex[mod(s+6,12)],n:Math.floor(v/600)+1,f:a.face[s][Math.floor(v/600)],mono:a.cycle[mod(a.cycle.indexOf(a.dom[s])+Math.max(0,Math.ceil((v-1e-8)/60)-1),7)]};
}
const tracks=[["observed_control",Object.fromEntries(b.lon.map(x=>[x.id,x.text/60]))],["jones_table",ht],["model",generated]].map(([name,positions])=>{const g=geometry(positions["日"]),p={...positions,"上升":g.asc,"天顶":g.mc,"福点":mod(g.asc+positions["月"]-positions["日"],360),"灵点":mod(g.asc+positions["日"]-positions["月"],360)};
const rows=Object.entries(p).map(([id,pos])=>({id,pos,obs:obs[id],residual:wrap(pos-obs[id])*60,sign:Math.floor(pos/30),originalSign:Math.floor(obs[id]/30)}));
const score=[false,true].map(quantized=>{const changes=[],mismatches=[];let n=0,match=0,baseline=0;for(const [id,s,deg,m,H,P,E,T,EX,FALL,N,F,MONO] of a.rows){if(!(id in p))continue;const y={h:H,p:P,e:E,t:T,ex:EX,fall:FALL,n:N,f:F,mono:MONO},q=roles(p[id],quantized),o=roles(obs[id],quantized);for(const k of Object.keys(y)){if(k==="t"&&["木","福点"].includes(id)||["ex","fall"].includes(k)&&id==="上升")continue;n++;match+=+(q[k]===y[k]);baseline+=+(o[k]===y[k]);if(q[k]!==y[k])mismatches.push({id,k,pred:q[k],text:y[k]});if(q[k]!==o[k])changes.push({id,k,base:o[k],pred:q[k],text:y[k]})}}return {quantized,n,match,baseline,changes,mismatches}});
return {name,geometry:g,rows,score,allSigns:rows.every(x=>x.sign===x.originalSign),lotInvariant:wrap(p["福点"]+p["灵点"]-2*g.asc)};
});
const controls=[["lowerEgypt",phi,h],["Alexandria31",31*r,h],["sexagesimal7;12",phi,7.2]].map(([id,p,t])=>{const g=geometry(generated["日"],p,t);return {id,latitude:p/r,hour:t,...g,ascResidual:wrap(g.asc-obs["上升"])*60,mcResidual:wrap(g.mc-obs["天顶"])*60}});
const checks={eight:Object.keys(generated).length===8,twelve:tracks.every(t=>t.rows.length===12),lot:tracks.every(t=>Math.abs(t.lotInvariant)<1e-9),signs:tracks.every(t=>t.allSigns),roles:tracks.every(t=>t.score.every(s=>s.n===95&&s.match===93&&s.baseline===93&&s.changes.length===0)),modelUnder3:tracks[2].rows.every(x=>Math.abs(x.residual)<3),timeNegative:Math.abs(controls[2].ascResidual)>60,retainedMismatch:tracks[2].score[0].mismatches.length===2};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,controls,score:tracks[2].score}));
return {tracks,controls,scope:"Assembly from existing generated outputs, common planar geometry with historical parameters; not actual ancient table lookup, no independent new observation; preceding Full Moon and planetary latitude not generated.",checks};
}
const [a,b,c,d,e]=["原始证据/GZ1150_497希腊史盘多层度主双传本与端点复装输入_chatgpt.json","原始证据/GZ1151_497双历同日季节时与托勒密双表及前望复装输入_chatgpt.json","原始证据/GZ1154_双历元均时差独立生成与太阴度主福灵点消费实际输出_chatgpt.json","原始证据/GZ1157_855四星均衡点生成及月龄朔日独立判别实际输出_chatgpt.json","原始证据/GZ1158_水星活动偏心圆与古例497及855三重判别实际输出_chatgpt.json"].map(p=>JSON.parse(readFileSync(p,'utf8')));console.log(JSON.stringify(run(a,b,c,d,e),null,2));
