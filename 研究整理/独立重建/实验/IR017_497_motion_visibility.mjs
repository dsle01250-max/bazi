import {readFileSync} from 'node:fs';
function run(s57,s58,a,b){
const f=new Function(s57.slice(s57.indexOf("function run(x)"),s57.indexOf("const yearRows="))+"return {calc,sun};}return run")()(a);
const g=new Function(s58.slice(s58.indexOf("function run(x)"),s58.indexOf("let a=x.worked"))+"return calc;}return run")()(b);
const w=x=>(x%360+360)%360,d=x=>w(x+180)-180,t=a.year497.days;
const target={"土":["逆","留一后","夕",true],"木":["顺","留一前","晨",true],"火":["顺","留一前","晨",true],"金":["顺","留一前","夕",true],"水":["顺","留一前","夕",false]};
const fun=Object.fromEntries([...a.planets.map(p=>[p.id,x=>f.calc(p,x).lon]),["水",x=>g(x).lon]]);
const sun=x=>f.sun(x).true,el=(p,x)=>d(p(x)-sun(x)),rate=(p,x)=>d(p(x+0.01)-p(x-0.01))/0.02;
function roots(fn,lo,hi){let out=[];for(let i=lo;i<hi;i++){let x=i,y=i+1,A=fn(x),B=fn(y);if(A*B<0&&Math.abs(A-B)<180){let s=Math.sign(A);for(let k=0;k<40;k++){let m=(x+y)/2;if(Math.sign(fn(m))===s)x=m;else y=m}let z=(x+y)/2;out.push({day:z,from:A>0?"正":"负",to:B>0?"正":"负",residual:fn(z)})}}return out}
const rows=Object.entries(fun).map(([id,p])=>{let v=rate(p,t),e=el(p,t),st=roots(x=>rate(p,t+x),-400,400),prev=st.filter(r=>r.day<0).at(-1),next=st.find(r=>r.day>0);let motion=v>0?"顺":"逆",stage=motion==="逆"&&prev?.from==="正"?"留一后":motion==="顺"&&next?.from==="正"?"留一前":null,side=e>0?"夕":"晨",threshold=id==="金"?(412+(453-412)*(p(t)-210)/30)/60:id==="水"?12.8:null,visible=threshold===null?null:Math.abs(e)>=threshold;return{id,longitude:p(t),elongation:e,longitudeRateArcmin:v*60,backwardElongationRateArcmin:d(e-el(p,t-1))*60,forwardElongationRateArcmin:d(el(p,t+1)-e)*60,previousStation:prev,nextStation:next,motion,stage,side,literalSide:e>0?"晨":"夕",threshold,visible,target:target[id]}});
let m=rows.find(r=>r.id==="水"),p=fun["水"],delta=m.threshold-m.elongation,linear=delta/(m.backwardElongationRateArcmin/60),forward=delta/(m.forwardElongationRateArcmin/60),wrong=delta/(m.longitudeRateArcmin/60),exact=roots(x=>el(p,t+x)-m.threshold,0,10)[0],opposition=roots(x=>d(fun["土"](t+x)-sun(t+x)-180),-40,0).at(-1);
const scores={motion:rows.filter(r=>r.motion===r.target[0]).length,stage:rows.filter(r=>r.stage===r.target[1]).length,side:rows.filter(r=>r.side===r.target[2]).length,literal:rows.filter(r=>r.literalSide===r.target[2]).length,innerVisibility:rows.filter(r=>r.visible!==null&&r.visible===r.target[3]).length};
const checks={sameTime:t===b.day497,motion:scores.motion===5,stage:scores.stage===5,side:scores.side===5,literalNegative:scores.literal===0,visibility:scores.innerVisibility===2,mercuryRound:Math.round(linear)===4,wrongSpeed:Math.round(wrong)!==4,exactFixed:Math.round(exact.day)===4,outerNull:rows.filter(r=>r.threshold===null).every(r=>r.visible===null)};
return{scope:"reused longitude producers; geometric stations not A17; A18 thresholds conditional; no independent historical observations",t,rows,scores,mercury:{linear,forward,wrong,exact,delta},saturnOpposition:opposition,checks};
}
const paths=["实验/GZ1157_855四星均衡点生成及月龄朔日独立判别_chatgpt.mjs","实验/GZ1158_水星活动偏心圆与古例497及855三重判别_chatgpt.mjs","原始证据/GZ1157_855四星均衡点生成及月龄朔日独立判别输入_chatgpt.json","原始证据/GZ1158_水星活动偏心圆与古例497及855三重判别输入_chatgpt.json"];
const src=paths.map(p=>readFileSync(p,'utf8'));const out=run(src[0],src[1],...src.slice(2).map(JSON.parse));if(!Object.values(out.checks).every(Boolean))process.exitCode=1;console.log(JSON.stringify(out,null,2));
