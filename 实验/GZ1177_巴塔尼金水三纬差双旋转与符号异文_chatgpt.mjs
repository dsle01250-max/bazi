import {readFileSync} from 'node:fs';
function calculate(latitude){
 const mod=x=>(x%360+360)%360,fold=x=>Math.min(mod(x),360-mod(x)),up=x=>fold(x)<90,sign=x=>x<0?-1:1;
 const lookup=(col,x)=>{let n=fold(x);if(col==="portio"&&n===0)n=180;let e=latitude.find(q=>q.col===col&&q.n===n);if(!e)throw Error(col+" "+x);return e.arcmin};
 const W=c=>lookup("portio",c)/3600;
 function beta(p,c,n,manuscript=false){
  let mer=p==="mer",a=mod(c+(mer?270:90)),b=mod(c+(mer?180:0)),w1=W(a),w2=W(b),I=lookup(p+"_inc",n),O=lookup(p+"_obl",n),f=mer?(up(c)?.9:1.1):1;
  let l1=(up(a)===up(n)?-1:1)*I*w1,l2=(up(b)===(mod(n)<180)?1:-1)*O*f*w2*(manuscript?-1:1),l3=(mer?-45:10)*w2;
  return {p,c,n,a,b,w1,w2,I,O,f,l1,l2,l3,total:l1+l2+l3,manuscript};
 }
 const C=Array.from({length:12},(_,i)=>30*i),N=[6,90,138,180,222,270,354];
 const rows=["ven","mer"].flatMap(p=>C.flatMap(c=>N.map(n=>{let v=beta(p,c,n),m=beta(p,c,n,true);return {...v,manuscriptTotal:m.total,variantDelta:m.total-v.total}})));
 const close=(x,y)=>Math.abs(x-y)<1e-9;
 const pair=rows.map(x=>{let q=beta(x.p,x.c,mod(360-x.n));return {p:x.p,c:x.c,n:x.n,residual:q.total+x.total-2*(x.l1+x.l3)}});
 const centerPair=rows.map(x=>{let q=beta(x.p,mod(x.c+180),x.n);return {p:x.p,c:x.c,n:x.n,residual:q.total+x.total-2*x.l3,expected:x.l2+q.l2}});
 const checks={source150:latitude.length===150,rows168:rows.length===168,weightsBounded:rows.every(x=>x.w1>=0&&x.w1<=1&&x.w2>=0&&x.w2<=1),quarterSwap:rows.every(x=>close(x.w1,W(x.c+90))&&close(x.w2,W(x.c))),nodeZero:rows.filter(x=>x.c%180===90).every(x=>close(x.l2,0)&&close(x.l3,0)),limitZero:rows.filter(x=>x.c%180===0).every(x=>close(x.l1,0)),anomaly90Zero:rows.filter(x=>x.n===90||x.n===270).every(x=>close(x.l1,0)),anomaly180Zero:rows.filter(x=>x.n===180).every(x=>close(x.l2,0)),variantOnlySecond:rows.every(x=>close(x.variantDelta,-2*x.l2)),reflection:pair.every(x=>close(x.residual,0)),venusCenter: centerPair.filter(x=>x.p==="ven").every(x=>close(x.residual,0)),mercuryCenter:centerPair.filter(x=>x.p==="mer").every(x=>close(x.residual,x.expected)),fixedThird:rows.every(x=>x.p==="ven"?x.l3>=0:x.l3<=0)};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 const summary=["ven","mer"].map(p=>{let q=rows.filter(x=>x.p===p);return {p,changed:q.filter(x=>Math.abs(x.variantDelta)>1e-9).length,signChanged:q.filter(x=>x.total*x.manuscriptTotal<0).length,maxVariant:Math.max(...q.map(x=>Math.abs(x.variantDelta))),examples:q.filter(x=>[0,90,180,270].includes(x.c)&&[90,180].includes(x.n))}});
 return {rows,pair,centerPair,checks,summary};
}
const i=JSON.parse(readFileSync(new URL("../原始证据/GZ1177_巴塔尼金水三纬差双旋转与符号异文输入_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(calculate(i.latitude),null,2));
