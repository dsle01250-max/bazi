function run(){
const mod=(x,n)=>(x%n+n)%n, B=[..."子丑寅卯辰巳午未申酉戌亥"], S=[..."甲乙丙丁戊己庚辛壬癸"], Z=["白羊","金牛","双子","巨蟹","狮子","双女","天秤","天蝎","人马","摩羯","宝瓶","双鱼"];
const annual=[[42,0],[44,2],[45,3],[46,4],[47,5],[48,6],[50,8],[51,9],[52,10],[53,11],[54,0],[55,1],[56,2],[57,3],[58,4],[59,5],[60,6]];
const fit=[];for(let s=0;s<12;s++)for(const d of [-1,1])fit.push({s:Z[s],d,hits:annual.filter(([a,z])=>mod(s+d*(a-1),12)===z).length});
const small=[[50,3],[57,10]].map(([age,b])=>({age,target:B[b],male:S[mod(2+age-1,10)]+B[mod(2+age-1,12)],female:S[mod(8-age+1,10)]+B[mod(8-age+1,12)],maleHit:mod(2+age-1,12)===b,femaleHit:mod(8-age+1,12)===b}));
const major=(age,start,w,d=1)=>age<start?null:mod(11+d*Math.floor((age-start)/w),12);
const phases=[];for(let t=0;t<=60;t++) {const start=t/10;if(major(5,start,10)===11&&major(50,start,10)===3&&major(54,start,10)===4)phases.push(start)}
const widths=[];for(let j=80;j<=120;j++){let w=j/10;if(major(50,5,w)===3&&major(54,5,w)===4)widths.push(w)}
let within=0,fitWithin=0; // consistent integer age intervals [label-1,label), 0.1-year midpoints
for(let p=0;p<10;p++)for(let q=0;q<10;q++)for(let r=0;r<10;r++){let s=4+(p+.5)/10,a=49+(q+.5)/10,b=53+(r+.5)/10;within++;fitWithin+=Number(major(a,s,10)===3&&major(b,s,10)===4)}
const v=[15,8,20,25,19,20,8,15,12,27,30,12], seg=(s,jump)=>{let left=v[s]*12,i=s,step=0,out=[];while(left>0){if(step===12&&jump)i=mod(s+6,12);let w=Math.min(left,v[i]);out.push([Z[i],w]);left-=w;i=mod(i+1,12);step++;}return out};
const vr=v.map((_,s)=>{let a=seg(s,false),b=seg(s,true);return {parent:Z[s],a,b,changed:JSON.stringify(a)!==JSON.stringify(b),firstCycle:211}});
let gate=0,total=0;for(let a=0;a<12;a++)for(let l=0;l<12;l++)for(let r=0;r<12;r++){total++;gate+=Number(r!==a&&[0,3,4,6,8,9].includes(mod(r-l,12)))}
let gateBoth=0,gate1=0,gate2=0;for(let day of [0,1])for(let dark of [0,1])for(let moonHora of [0,1]){let a=day===dark,b=moonHora===dark;gate1+=+a;gate2+=+b;gateBoth+=+(a&&b)}
const counts=[4,3,4,3,4,3,4,3],w=[6,15,8,17,10,19,12,21], sum=a=>a.reduce((s,x)=>s+x,0);
const H=["癸","己癸辛","甲丙戊","乙","戊乙癸","丙戊庚","丁己","己丁乙","庚壬戊","辛","戊辛丁","壬甲"], L=[2,3,5,6,5,6,8,9,11,0], C=s=>mod(s+5,10), W=s=>L[C(s)];
let selfW=[],selfH=[],bothW=0,bothH=0,intersection=0;for(let k=0;k<60;k++){let s=k%10,b=k%12;if(W(s)===b)selfW.push(S[s]+B[b]);if(H[b].includes(S[C(s)]))selfH.push(S[s]+B[b]);for(let j=0;j<60;j++){let t=j%10,c=j%12;let a=W(s)===c&&W(t)===b, h=H[c].includes(S[C(s)])&&H[b].includes(S[C(t)]);bothW+=+a;bothH+=+h;intersection+=+(a&&h)}}
return {annual:{observations:annual.map(([a,z])=>[a,Z[z]]),fit:fit.filter(x=>x.hits===annual.length),fixedScorpio:fit.find(x=>x.s==="天蝎"&&x.d===1)},small,major:{exactFive:{at50:B[major(50,5,10)],at54:B[major(54,5,10)]},phaseGrid0to6:phases,widthGrid8to12:widths,intervalGrid:{within,fitWithin},analytical:"start exact 5, no wrap, w in (9,9.8]; fixed w=10, age5 only as observation, start in (0,4] for age50/54; consistent age-year intervals cannot fit exact entry"},valens:{changed:vr.filter(x=>x.changed).length,gemini:vr[2],rows:vr},ashtottari:{groups:counts,totalSlots:sum(counts),weights:w,totalYears:sum(w),gate:{total,gate},binaryGates:{gate1,gate2,gateBoth,total:8},note:"formal address states, no ephemeris constraints; 46.23 Sanskrit Ashtottari vs English Shodashottari; do not choose OR/AND precedence"},GZ208Backfill:{selfW,selfH,extraH:selfH.filter(x=>!selfW.includes(x)),bothW,bothH,intersection},E5:"OPEN",CI:"NOT_RUN"}
}
console.log(JSON.stringify(run(),null,2));
