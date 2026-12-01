// GZ455: exact modular arithmetic, local corrections, mean-node screening. No full eclipse-contact algorithm.
function run(){
const D=5640n,P=1665525600n,Y=2059974n,J0=1534769543n,J1=1534769546n,T0=1554079740n,T1=1554079704n,scale=10000n,mod=(x,n)=>(x%n+n)%n;
const specs=[[1185,4,892,145,199,-953,518,1,2.33572,"1185-04-16"],[1185,10,-982,90,145,2017,-300,1,5.03336,"1185-10-11"],[1186,4,982,90,145,-2249,178,1,16.70028,"1186-04-06"],[1186,10,-982,90,145,2292,29,3755/5640,17.68867,"1186-09-30"]];
const gz=i=>"甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12];
const rows=specs.map(([y,i,start,rate,next,moonStart,moonRate,split,modern,date])=>{let Q=(52421972n+BigInt(y-1176))*Y*scale,M=Q-Q%P+BigInt(i)*P+P/2n,q=Number(mod(M-Q,Y*scale))/Number(D*scale),t=Number(M%T0)/Number(D*scale),qLen=Number(Y)/Number(D)/24,k=Math.floor(q/qLen),u=q-k*qLen,f=u-Math.floor(u),d=Math.floor(u),sgn=start>0?-1:1,rr=119/1812,center=rate*rr,slope=(next-rate)*rr*rr,first=center-slope*(1/rr-1)/2,solar=start+sgn*(d*first+slope*d*(d-1)/2+f*(first+slope*d)),solarLinear=start+sgn*rate*u/qLen,moon=moonStart+moonRate*(t-Math.floor(t))/split,meanR=Number(M%(D*scale))/10000,meanIndex=Number(M/(D*scale)%60n),total=meanR+solar+moon;
let variants=[J0,J1].map(J=>{let j=Number(M%J)/10000,period=Number(J)/10000,dist=x=>{let a=((x%period)+period)%period;return Math.min(a,Math.abs(a-period/2),period-a)};let raw=dist(j),corrected=dist(j+solar+moon*61/777),linear=dist(j+solarLinear+moon*61/777),classify=x=>x>5460?"none":x<=1900?"total":"partial";return {J:Number(J)/10000,meanNode:j,raw,corrected,linear,rawClass:classify(raw),class:classify(corrected),linearClass:classify(linear),mag:classify(corrected)==="none"?0:Math.min(10,(5460-corrected)/356),uncapped:(5460-corrected)/356}});
return {y,i,date,modern,meanDay:gz(meanIndex),meanR,meanHour:meanR/5640*24,q,k,u,turn:t,turnVariant:Number(M%T1)/Number(D*scale),solar,solarLinear,moon,meanPlusCorrection:total/5640*24,variants}});
return {closure:{J0:Number(P-J0)/10000,J1:Number(P-J1)/10000,printedShuoDiff:13075.6057,T0:Number(P-T0)/10000,T1:Number(P-T1)/10000,printedTurnDiff:11144.586,halfJ0:Number(J0)/20000,halfJ1:Number(J1)/20000,printedHalf:76738.47715},rows};
}
function screening(){
 const D=5640n,P=1665525600n,Y=2059974n,S=10000n,mod=(a,b)=>(a%b+b)%b;
 const jd=(y,m,d)=>{let a=Math.floor((14-m)/12),b=y+4800-a,c=m+12*a-3;return d+Math.floor((153*c+2)/5)+365*b+Math.floor(b/4)-32083};
 const cat=[[1184,5,27,"N"],[1184,10,21,"N"],[1184,11,19,"N"],[1185,4,16,"P"],[1185,10,10,"P"],[1186,4,5,"T"],[1186,9,30,"T"],[1187,3,26,"P"],[1187,9,19,"P"],[1188,2,14,"N"],[1188,3,14,"N"],[1188,8,8,"N"],[1188,9,7,"N"],[1189,2,3,"P"],[1189,7,29,"P"],[1190,1,23,"T"],[1190,7,18,"T"]].map(([y,m,d,c])=>({date:`${y}-${m}-${d}`,j:jd(y,m,d),c}));
 const mm=new Map();for(let y=1184;y<=1191;y++){let Q=(52421972n+BigInt(y-1176))*Y*S,base=Q-Q%P,idx=Number(Q/(D*S)%60n),near=jd(y-1,12,15),winter=near+Number(mod(BigInt(idx-(near+49)%60+30),60n))-30;for(let i=0;i<14;i++){let M=base+BigInt(i)*P+P/2n,j=winter+Number(M/(D*S)-Q/(D*S));if(j<jd(1184,1,1)||j>=jd(1191,1,1))continue;mm.set(String(M),{M,j,y,i})}}
 let rows=[...mm.values()].sort((a,b)=>a.j-b.j).map(({M,j,y,i})=>{let near=cat.filter(v=>Math.abs(v.j-j)<=2);if(near.length>1)throw Error("ambig");let c=near[0]?.c??"-";let v=[1534769543n,1534769546n].map(J=>{let x=Number(M%J)/10000,p=Number(J)/10000,d=Math.min(x,Math.abs(x-p/2),p-x);return {d,cl:d>5460?"-":d<=1900?"T":"P"}});return {j,y,i,cat:near[0]?.date??null,c,v}});
 let score=[0,1].map(k=>{let n=rows.length,tp=0,fp=0,fn=0,tn=0,exact=0;for(let r of rows){let p=r.v[k].cl!=="-",a=["P","T"].includes(r.c);if(p&&a)tp++;else if(p)fp++;else if(a)fn++;else tn++;if(r.v[k].cl===(a?r.c:"-"))exact++}return {n,tp,fp,fn,tn,exact,miss:rows.filter(r=>r.v[k].cl!==( ["P","T"].includes(r.c)?r.c:"-")).map(r=>({y:r.y,i:r.i,j:r.j,cat:r.cat,c:r.c,...r.v[k]}))}});
 return {n:rows.length,matched:rows.filter(x=>x.cat).length,score,rows};
}
const out={local:run(),screen:screening()};
if(out.screen.n!==86||out.screen.score[0].exact!==85||out.screen.score[1].tp!==0||Math.trunc(out.local.rows[1].variants[0].mag*100)!==526)throw Error('regression');
console.log(JSON.stringify(out,null,2));
