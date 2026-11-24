// P324 exact phase + conditional sunset inequalities
console.log(JSON.stringify((function run(){
const F=720000n,Y=262976040n,M=21262028n,L=19839309n,X=5315507n,N=72698457n,A=N*Y,P=A-A%M,mod=(x,n)=>(x%n+n)%n,assert=(b,s)=>{if(!b)throw Error(s)},J0=BigInt(Math.floor(Date.UTC(960,11,21)/86400000)+2440588),origin=J0-A/F,rad=Math.PI/180;
const jul=(y,m,d)=>{if(m===13){y++;m=1}const a=Math.floor((14-m)/12),b=y+4800-a,c=m+12*a-3;return d+Math.floor((153*c+2)/5)+365*b+Math.floor(b/4)-32083};
const gz=d=>"甲乙丙丁戊己庚辛壬癸"[Number(mod(BigInt(d),10n))]+"子丑寅卯辰巳午未申酉戌亥"[Number(mod(BigInt(d),12n))];
const data={960:"01-31 辛丑,03-01 辛未,03-30 庚子,04-29 庚午,05-28 己亥,06-27 己巳,07-27 己亥,08-25 戊辰,09-24 戊戌,10-23 丁卯,11-22 丁酉,12-21 丙寅",961:"01-20 丙申,02-18 乙丑,03-20 乙未,04-18 甲子,05-17 癸巳,06-16 癸亥,07-16 癸巳,08-14 壬戌,09-13 壬辰,10-13 壬戌,11-11 辛卯,12-11 辛酉,13-09 庚寅",962:"02-08 庚申,03-09 己丑,04-07 戊午,05-07 戊子,06-05 丁巳,07-05 丁亥,08-03 丙辰,09-02 丙戌,10-02 丙辰,10-31 乙酉,11-30 乙卯,12-30 乙酉"};
const sun=(j)=>{const lam=270+360*(j-Number(J0)+.5-Number(A%F)/Number(F))/(Number(Y)/Number(F));const dec=Math.asin(Math.sin(lam*rad)*Math.sin(23.6*rad));return 12+12*Math.acos(-Math.tan(34.8*rad)*Math.tan(dec))/Math.PI};
const round=x=>+x.toFixed(4);
const rows=[];for(let [y,v] of Object.entries(data))for(let [i,e] of v.split(",").entries()){
const [date,g]=e.split(" "),[m,d]=date.split("-").map(Number),J=jul(+y,m,d);assert(gz(J+49)===g,"source date");
const k=BigInt(Math.round((J-Number(origin+P/F))/(Number(M)/Number(F)))),p=P+k*M,j=Number(origin+p/F),f=Number(p%F)/Number(F),shift=J-j;
const ex=+y===961&&i===4;
let sb=sun(j),normal=j+(24*f>sb?1:0),fixed=j+(f>.75?1:0);
const interval=(s0,s1)=>[round((J-1-j)*24+s0-24*f),round((J-j)*24+s1-24*f)];
let phase=mod(p-A,Y),half=Y/2n,lu=mod(p,L),solar={half:phase<half?"盈":"縮",day:Number(phase%half)/Number(F)},lunar={day:Number(lu)/Number(F),limitBeforeSolarCorrection:Number(lu/80000n),remTicks:Number(lu%80000n)};
rows.push({year:+y,label:+y===961?["1","2","3","闰3","4","5","6","7","8","9","10","11","12"][i]:String(i+1),julian:date,J,g,plain:j,shift,hour:round(24*f),sunset:round(sb),fixed:fixed===J,geo:normal===J,geoException:(ex?j:normal)===J,interval18:interval(18,18),intervalGeo:interval(sun(J-1),sun(J)),intervalNoAdvance:[round((J-j)*24-24*f),round((J-j+1)*24-24*f)],solar,lunar});
}
assert(rows.every((r,i)=>i===0||[29,30].includes(r.plain-rows[i-1].plain)),"chronology");
const stats={};for(let y of [960,961,962]){let rr=rows.filter(r=>r.year===y);stats[y]={n:rr.length,plain:rr.filter(r=>r.shift===0).length,fixed:rr.filter(r=>r.fixed).length,geo:rr.filter(r=>r.geo).length,geoException:rr.filter(r=>r.geoException).length,negative:rr.filter(r=>r.shift<0).length,positive:rr.filter(r=>r.shift>0).length,needsGeo:rr.filter(r=>!r.geoException).map(r=>({label:r.label,shift:r.shift,hour:r.hour,sunset:r.sunset,interval:r.intervalGeo}))}}
assert(M-L===1422719n,"lunar difference");
return {lunarPeriod:Number(L)/Number(F),difference:Number(M-L)/Number(F),phaseStep:Number(mod(M,L))/Number(F),stats,rows};
})(),null,2));
