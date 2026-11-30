// GZ349 formal competing rounding and pitch classification.
function experiment(){
const names=["黄钟","大吕","太簇","夹钟","姑洗","仲吕","蕤宾","林钟","夷则","南吕","无射","应钟"],L43=[81,76,72,68,64,60,57,54,51,48,45,43],L42=[...L43.slice(0,11),42],order=[0,7,2,9,4,11,6,1,8,3,10,5],mult=[2,4,2,4,2,4,4,2,4,2,4],D=2187;
const big=Array(12);big[0]=177147;for(let i=0;i<11;i++)big[order[i+1]]=big[order[i]]*mult[i]/3;
const fn={floor:x=>Math.floor(x),nearest:x=>Math.round(x),ceil:x=>Math.ceil(x)};
const rounding=[];for(const [mode,f] of Object.entries(fn))for(const policy of ["end","each"]){let pred;if(policy==="end")pred=big.map(x=>f(x/D));else{pred=Array(12);pred[0]=81;for(let i=0;i<11;i++)pred[order[i+1]]=f(pred[order[i]]*mult[i]/3)}rounding.push({mode,policy,pred,match43:pred.filter((x,i)=>x===L43[i]).length,known43:pred.filter((x,i)=>i!==8&&x===L43[i]).length,match42:pred.filter((x,i)=>x===L42[i]).length})}
const quant=(N,L,phase)=>{let ds=L.map(x=>Math.abs(x-N)),v=Math.min(...ds);return phase?ds.lastIndexOf(v):ds.indexOf(v)};
const exact=big.map(x=>x/D);
const compare=[];for(let N=42;N<=81;N++){compare.push({N,a43:quant(N,L43,0),p43:quant(N,L43,1),a42:quant(N,L42,0),p42:quant(N,L42,1),exact:quant(N*D,big,0)})}
const changed=compare.filter(r=>r.a43!==r.a42||r.p43!==r.p42);
const diffExact=compare.filter(r=>r.a43!==r.exact||r.p43!==r.exact);
const rows=[];for(let n=0;n<60;n++)for(let x=5;x<=9;x++){let N=3*(18-n%5-n%6+x);rows.push(compare[N-42])}
const gen=[];let num=81n,den=1n;for(let i=0;i<60;i++){let f=Number(num)/Number(den);gen.push({i,slot:(i*7)%12,num:num.toString(),den:den.toString(),v:f,ceil:Math.ceil(f),floor:Math.floor(f),nearest:Math.round(f)});let m=4n*num>=243n*den?2n:4n;num*=m;den*=3n}
const hit44=Object.fromEntries(Object.keys(fn).map(k=>[k,gen.filter(r=>r[k]===44).map(r=>({i:r.i,slot:r.slot,v:r.v}))]));
return {names,L43,L42,order,mult,D,big,exact,rounding,compare,changed,diffExact,formal:{n:rows.length,am43vs42:rows.filter(r=>r.a43!==r.a42).length,pm43vs42:rows.filter(r=>r.p43!==r.p42).length,am43vsExact:rows.filter(r=>r.a43!==r.exact).length,pm43vsExact:rows.filter(r=>r.p43!==r.exact).length},hit44,gen,cycleRatio:gen[12].v/81};
}
console.log(JSON.stringify(experiment(),null,2));
