function run(){
const D=9464n,N=164379n,Y=3456675n,P=1096683n,S=N*Y,C2=6913691n;
const w=S/D,wr=S%D,t0=P-S%P,evening=t0+P-52n*D,t1=evening-2n*D;
const phase2=(2n*S)%C2,solar2=(phase2+2n*t1)%C2,initial2=(solar2+34n*D)%C2;
const months=8361n*N/676n,moon=months*384075n/13006n,mr=months*384075n%13006n;
function jdn(y,m,d){let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083}
const j=jdn(656,11,22),wj=j+Number(w-moon),day=(wr+t1)/D,frac=(wr+t1)%D;
const q=(15+(2068+1/8)/9464),asday=v=>Number(v)/Number(D);
const mSeason=Math.floor(asday(t0)/q),eSeason=Math.floor(asday(evening)/q);
const check={denominator:P===115n*D+594n*14n+7n,yearUnits:Y===365n*D+2315n,anchor:wj===jdn(656,12,18),winterGanzhi:Number(w%60n)===(wj+49)%60,morningSeason:mSeason===6,eveningSeason:eSeason===10,eveningCorrection:evening-t1===2n*D,eventDate:wj+Number(day)===jdn(657,5,29),initialOffset:(initial2-solar2+C2)%C2===34n*D,rateIdentity:P-52n*D===63n*D+594n*14n+7n,degreeScale:2n*D===2n*676n*14n};
if(!Object.values(check).every(Boolean))throw Error(JSON.stringify(check));
return {scope:"戊寅657条件原生整数链；历推64天正朔日锚复用；非独立历史观测验证；连续度坐标从原点虚六起算；未原生舍位或命宿；原生平见而不见仍作后续平相位起算",N:String(N),S:String(S),winterDay:String(w),winterRemainder:String(wr),moon:String(moon),moonRemainder:String(mr),months:String(months),winterDelta:String(w-moon),winterJdn:wj,winterGz:Number(w%60n),q,meanMorningUnits:String(t0),meanMorning:asday(t0),morningSeason:mSeason,meanEveningUnits:String(evening),meanEvening:asday(evening),eveningSeason:eSeason,correctedUnits:String(t1),t1:asday(t1),eventJdn:wj+Number(day),eventFraction:asday(frac),eventGanzhi:(wj+Number(day)+49)%60,phase2:String(phase2),solar2:String(solar2),solarPhase:Number(solar2)/Number(2n*D),initial2:String(initial2),initialPhase:Number(initial2)/Number(2n*D),C:Number(C2)/Number(2n*D),check};
}
console.log(JSON.stringify(run(),null,2));
