// GZ104: same-lodge difference holdout; source-derived model, not blind historical validation.
const names="斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕";
const raw=[["危",6.3468],["室",1.8729],["室",15.2043],["奎",1.3043],["奎",14.1729],["娄",9.31],["胃",8.7157],["昴",6.39],["毕",7.3329],["参",2.1843],["井",5.2557],["井",17.5585],["鬼",0.0927],["柳",9.8581],["张",1.8557]];
const tables={dayan:[23.5,7.5,11.25,10,17.75,17.25,9.75,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75,13,9.5,15.75,5,4.75,17,10.25],meio:[24,7.5,11,10.25,18,17,10,17.5,13,14.5,11,16,1,9,30,3,14,7,19,19,18.5,13,9,16,5,5,17,10]};
const mod=(x,m)=>(x%m+m)%m,Q=x=>{let r=mod(x,248),s=r<124?1:-1,t=r%124;return s*t*(124-t)/700};
const sin=x=>3844/700*Math.sin(2*Math.PI*x/248);
const pairs=raw.flatMap(([s,x],i)=>i&&s===raw[i-1][0]?[{day:i+1,actual:x-raw[i-1][1],m:50+9*(i-1)}]:[]);
const rmse=a=>Math.sqrt(a.reduce((s,x)=>s+x*x,0)/a.length);
const results={};
for(const [k,fn] of Object.entries({quadratic:Q,sine:sin,uniform:x=>0})){let first=pairs[0],v=first.actual-(fn(first.m+9)-fn(first.m));let p=pairs.map(x=>({...x,pred:v+fn(x.m+9)-fn(x.m),error:v+fn(x.m+9)-fn(x.m)-x.actual}));results[k]={v,p,holdout:rmse(p.slice(1).map(x=>x.error))}}
const tableResults=Object.entries(tables).map(([k,w])=>{let a=raw.map(([s,x])=>w.slice(0,names.indexOf(s)).reduce((a,b)=>a+b,0)+x);for(let i=1;i<a.length;i++)while(a[i]<a[i-1])a[i]+=365.25;let v=results.quadratic.v,err=a.map((x,i)=>x-a[0]-(i*v+Q(50+9*i)-Q(50)));return{k,sum:w.reduce((a,b)=>a+b,0),rmse:rmse(err.slice(1)),max:Math.max(...err.map(Math.abs)),err}});
const actual=[17,113,28,41,41,28,113,17],models={"七曜攘灾决":[17,114,27,41.25,41.25,27,114,17],"麟德历":[17.93,114,26,42,42,25,114,17.93],"大衍历":[17.44,112,27,43,43,27,112,17.44],"五纪历":[17.43,114,27,41,41,27,114,17.44],"正元历":[17.95,114,26,42,42,25,114,17.95]};
const jupiter=Object.entries(models).map(([name,a])=>({name,l1:a.reduce((s,x,i)=>s+Math.abs(x-actual[i]),0),rmse:rmse(a.map((x,i)=>x-actual[i])),sum:a.reduce((s,x)=>s+x,0)}));
if(pairs.length!==3||results.quadratic.holdout>=.0001||tableResults.some(x=>x.sum!==365.25)||jupiter[0].l1!==4.5)throw Error("GZ104 regression");
console.log(JSON.stringify({pairs,results,tableResults,jupiter,acc:162/700,period:248/9,nearDiff:248/9-27.5544,amplitude:3844/700},null,2));