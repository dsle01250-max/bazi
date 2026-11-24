// P323 exact integer tick calendar test
console.log(JSON.stringify((function run(){
const F=720000n,Y=262976040n,M=21262028n,Q=10957335n,X=5315507n,base=72698452n,mod=(x,n)=>(x%n+n)%n,gz=x=>"甲乙丙丁戊己庚辛壬癸"[Number(mod(x,10n))]+"子丑寅卯辰巳午未申酉戌亥"[Number(mod(x,12n))],check=(x,s)=>{if(!x)throw Error(s)};
check(24n*Q===Y&&4n*X===M&&base%60n===52n,"internal");
const A=(base+5n)*Y,B=A-A%M;
const j0=BigInt(Math.floor(Date.UTC(960,11,21)/86400000)+2440588),j=j0+mod(A/F-j0-49n+30n,60n)-30n,origin=j-A/F;
const fmt=x=>({date:new Date(Number(origin+x/F-2440588n)*86400000).toISOString().slice(0,10),gz:gz(x/F),fraction:Number(x%F)/Number(F),ticks:Number(x%F)});
const qs=Array.from({length:13},(_,i)=>A+BigInt(2*i)*Q),ms=Array.from({length:15},(_,i)=>B+BigInt(i)*M);
const count=(starts,day)=>starts.slice(0,-1).map((x,i)=>qs.map((q,k)=>({q,k})).filter(({q})=>day?q/F>=x/F&&q/F<starts[i+1]/F:q>=x&&q<starts[i+1]).map(x=>x.k));
const instant=count(ms,false),civil=count(ms,true);
check(instant[6].length===0&&civil[5].length===0,"leap branch");
const hist=["丙申","乙丑","乙未","甲子","癸巳","癸亥","癸巳","壬戌","壬辰","壬戌","辛卯","辛酉","庚寅"];
let comparisons=ms.slice(2,15).map((x,i)=>{let early=gz(x/F),advance=gz(x/F+(x%F>=F*3n/4n?1n:0n));let exception=gz(x/F+(x%F>=F*3n/4n&&i!==4?1n:0n));return {k:i+2,month:[1,2,3,"leap3",4,5,6,7,8,9,10,11,12][i],...fmt(x),hist:hist[i],advance,exception,plain:early===hist[i],advanceHit:advance===hist[i],exceptionHit:exception===hist[i]}});
let alt=[];for(let [a,m] of [[base,M],[base,21262218n],[base+1n,M],[base+1n,21262218n]]){let aa=(a+5n)*Y,bb=aa-aa%m,ss=Array.from({length:15},(_,i)=>bb+BigInt(i)*m),qq=Array.from({length:13},(_,i)=>aa+BigInt(2*i)*Q);let blanks=d=>ss.slice(0,13).map((x,i)=>qq.some(q=>d?q/F>=x/F&&q/F<ss[i+1]/F:q>=x&&q<ss[i+1])?-1:i).filter(x=>x>=0);alt.push({a:String(a),m:String(m),winter956:gz(a*Y/F),winter961:gz(aa/F),runyu:Number(aa%m)/Number(F),emptyInstant:blanks(false),emptyCivil:blanks(true)})}
let p=qs[5],moon=ms[6],gap=moon-p;
return {constants:{F:String(F),Y:String(Y),M:String(M),Q:String(Q),X:String(X)},winter956:{gz:gz(base*Y/F),fraction:Number(base*Y%F)/Number(F)},winter961:fmt(A),runyu:Number(A%M)/Number(F),q5:fmt(p),moon6:fmt(moon),gapSeconds:Number(gap)*86400/Number(F),instant,civil,comparisons,hit:{plain:comparisons.filter(r=>r.plain).length,advance:comparisons.filter(r=>r.advanceHit).length,exception:comparisons.filter(r=>r.exceptionHit).length},alt}
})(),null,2));
