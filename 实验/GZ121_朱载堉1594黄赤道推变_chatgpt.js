// GZ121: Node.js, frozen P273 table + independently transcribed Zhu 1594 target
const fs=require("fs"),path=require("path");
const src=fs.readFileSync(path.join(__dirname,"P273_元史黄赤道率_周应无拟合及十二次单锚_chatgpt.py"),"utf8");
const arr=k=>JSON.parse(src.match(new RegExp("^"+k+"=(\\[[^\\n]+\\])","m"))[1].replace(/(?<!\d)\.(\d+)/g,"0.$1"));
const red=arr("RED"),yellow=arr("YELLOW"),R=arr("R"),C=365.2575,Q=C/4,X=[...Array.from({length:92},(_,i)=>i),Q],RR=[...R,Q];
const names=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"],zw=[12.74,9.45,16.21,5.42,6.2,17.81,9.58,23.63,6.98,11.25,9.1,16.13,18.44,9.33,17.74,12.23,15.63,10.95,16.35,.05,10.24,31.23,2.13,13.15,6.38,18,20.22,18.68],zr=[...red];zr[10]=8.95;
const bnames=[..."斗女危奎胃毕井柳张轸氐尾"],yr=[3.7685,2.0638,12.6491,1.7363,3.7456,6.8805,8.3494,3.868,15.2606,10.0797,1.1452,3.0115],zh=[3.7796,2.0884,12.8031,1.7367,3.7045,6.8133,8.3611,3.9167,15.4423,10.0642,1.1339,2.9818],za=[4.09375,2.13125,12.26875,1.60625,3.64375,7.18125,9.06875,4.00625,14.84375,9.28125,1.11875,3.15625];
const sum=a=>a.reduce((s,x)=>s+x,0),mod=(x,n)=>((x%n)+n)%n,wrap=(x,n)=>mod(x+n/2,n)-n/2,rms=a=>Math.sqrt(sum(a.map(x=>x*x))/a.length),pre=(w,n)=>sum(w.slice(0,names.indexOf(n))),coord=(w,n,d)=>pre(w,n)+d;
function interp(v,a,b){let k=0;while(k<a.length-2&&v>a[k+1])k++;return b[k]+(v-a[k])*(b[k+1]-b[k])/(a[k+1]-a[k]);}
function trans(r,from,to){let v=mod(r,C),k=Math.min(3,Math.floor(v/Q)),u=v-k*Q;return mod(k*Q+(k%2?Q-interp(Q-u,from,to):interp(u,from,to)),C);}
const y=r=>trans(r,RR,X),rt=y0=>trans(y0,X,RR),dr=313*(C-(365.2425-.0003)),winter=coord(red,"箕",10)-dr;
const srcZ=bnames.map((n,i)=>coord(zw,n,zh[i])),srcY=bnames.map((n,i)=>coord(yellow,n,yr[i])),obsR=bnames.map((n,i)=>coord(zr,n,za[i]));
const mansion=names.map(n=>y(pre(red,n)-winter)),wnew=mansion.map((v,i)=>mod(mansion[(i+1)%28]-v,C)),rel=(v,c)=>v.map(x=>mod(x-v[0],c)*360/c);
const Z=rel(srcZ,365.25),Y=rel(srcY,C),Rproj=rel(obsR.map(x=>y(x-winter)),C),Yred=rel(srcY.map(x=>y(rt(x-coord(yellow,"箕",mod(-y(-10),C)))+dr)),C);
const rows=bnames.map((n,i)=>({n,obs:Z[i],fixed:wrap(Y[i]-Z[i],360),redY:wrap(Yred[i]-Z[i],360),redZ:wrap(Rproj[i]-Z[i],360)}));
const spacing=obsR.map((v,i)=>mod(obsR[(i+1)%12]-v,365.25));
console.log({dr,winter,spacing,widthRMSE:{fixed:rms(yellow.map((x,i)=>x-zw[i])),reproject:rms(wnew.map((x,i)=>x-zw[i]))},rms11:Object.fromEntries(["fixed","redY","redZ"].map(k=>[k,rms(rows.slice(1).map(x=>x[k]))])),rows,maxWidth:Math.max(...wnew.map((x,i)=>Math.abs(x-zw[i])))});
if(!spacing.every(x=>Math.abs(x-30.4375)<1e-9))throw Error("red equal spacing");